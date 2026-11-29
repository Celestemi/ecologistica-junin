"""Observación local reproducible de endpoints de negocio; no altera datos."""

import argparse
import asyncio
from collections import defaultdict
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import statistics
from time import perf_counter
from urllib.parse import urlsplit

import httpx


async def measure(args):
    if urlsplit(args.url).hostname not in {"localhost", "127.0.0.1", "::1"}:
        raise ValueError("La medición está limitada a un entorno local de pruebas.")
    paths = ["/api/v1/flota", f"/api/v1/jornadas/{args.day}",
        f"/api/v1/indicadores?fecha_inicio={args.day}&fecha_fin={args.day}",
        "/api/v1/rutas/activas", f"/api/v1/rutas/mapa?fecha={args.day}",
        "/api/v1/conductores", "/api/v1/depositos", "/api/v1/auth/yo"]
    destination = Path(args.output)
    destination.parent.mkdir(parents=True, exist_ok=True)
    samples = []
    async with httpx.AsyncClient(base_url=args.url, timeout=5) as client:
        response = await client.post("/api/v1/auth/ingresar", json={
            "correo": os.environ.get("BENCHMARK_EMAIL", "operador@distrirapido.pe"),
            "clave": os.environ.get("BENCHMARK_PASSWORD", "Operador.2026")})
        response.raise_for_status()
        headers = {"Authorization": "Bearer " + response.json()["access_token"]}
        semaphore = asyncio.Semaphore(args.concurrency)

        async def read(path, phase):
            async with semaphore:
                begin = perf_counter()
                try:
                    result = await client.get(path, headers=headers)
                    status, size = result.status_code, len(result.content)
                except httpx.HTTPError:
                    status, size = 0, 0
                item = {"path": path, "phase": phase, "status": status, "bytes": size,
                    "duration_ms": (perf_counter() - begin) * 1000,
                    "at": datetime.now(timezone.utc).isoformat()}
                samples.append(item)
                return item

        # La precondición impide reportar como carga válida un 404 por falta de plan.
        preconditions = await asyncio.gather(*(read(path, "precondition") for path in paths))
        if any(item["status"] != 200 for item in preconditions):
            raise RuntimeError(f"Endpoints sin preparar: {[(x['path'],x['status']) for x in preconditions]}")
        started = datetime.now(timezone.utc).isoformat()
        begin = perf_counter()
        while perf_counter() - begin < args.seconds:
            cycle = perf_counter()
            await asyncio.gather(*(read(path, "availability") for path in paths))
            destination.with_suffix(".progress.json").write_text(json.dumps({"elapsed_seconds": perf_counter()-begin,
                "samples": len(samples), "errors": sum(x["status"] != 200 for x in samples)}), encoding="utf-8")
            await asyncio.sleep(min(max(0, args.interval-(perf_counter()-cycle)), max(0, args.seconds-(perf_counter()-begin))))
        duration = perf_counter()-begin
        await asyncio.gather(*(read(paths[i % len(paths)], "load") for i in range(args.requests)))
    groups = defaultdict(list)
    for item in samples:
        groups[(item["phase"],item["path"])].append(item)
    summaries = []
    for (phase,path), rows in groups.items():
        times = sorted(x["duration_ms"] for x in rows)
        summaries.append({"phase": phase, "path": path, "requests": len(rows),
            "errors": sum(x["status"] != 200 for x in rows), "mean_ms": statistics.mean(times),
            "p50_ms": statistics.median(times), "p95_ms": times[max(0, int(len(times)*.95)-1)], "max_ms": max(times)})
    observed = [x for x in samples if x["phase"] == "availability"]
    report = {"start_utc":started,"end_utc":datetime.now(timezone.utc).isoformat(),
        "observed_seconds":duration,"interval_seconds":args.interval,"concurrency":args.concurrency,
        "availability_pct":100*sum(x["status"]==200 for x in observed)/len(observed),
        "summaries":summaries,"samples":samples,
        "limits":"HTTP local mediante Nginx, API y PostGIS; disponibilidad muestreada en la ventana indicada, sin extrapolación anual. No incluye SLA del optimizador."}
    destination.write_text(json.dumps(report,indent=2),encoding="utf-8")
    print(json.dumps({key:value for key,value in report.items() if key not in {"samples","summaries"}}))
    return 1 if any(x["status"] != 200 for x in samples) else 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", default="http://127.0.0.1:18082")
    parser.add_argument("--day", default="2026-10-06")
    parser.add_argument("--seconds", type=float, default=600)
    parser.add_argument("--interval", type=float, default=5)
    parser.add_argument("--concurrency", type=int, default=8)
    parser.add_argument("--requests", type=int, default=160)
    parser.add_argument("--output", default=".runtime/business-api.json")
    args = parser.parse_args()
    if args.seconds <= 0 or args.interval <= 0 or not 1 <= args.concurrency <= 32:
        parser.error("Duración/intervalo positivos y concurrencia de 1 a 32.")
    raise SystemExit(asyncio.run(measure(args)))
