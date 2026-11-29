import { useState } from "react";
import { reportBreakdown } from "../api";
import type { Vehicle } from "../types";

export function BreakdownForm({ vehicles, day, onSaved }: { vehicles: Vehicle[]; day: string; onSaved: () => void }) {
  const [vehicleId, setVehicleId] = useState("");
  const [reason, setReason] = useState("");
  const [busy, setBusy] = useState(false);
  const [message, setMessage] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);
  return <details className="border-b border-stone-200 bg-white p-4">
    <summary className="cursor-pointer font-semibold">Registrar avería y redistribuir pendientes</summary>
    <form className="mt-3 flex flex-wrap items-end gap-3" onSubmit={(event) => {
      event.preventDefault(); setBusy(true); setError(null); setMessage(null);
      void reportBreakdown(Number(vehicleId), day, reason).then((result) => { setMessage(result.mensaje); onSaved(); })
        .catch((failure: unknown) => { setError(failure instanceof Error ? failure.message : "No se pudo registrar la avería."); onSaved(); })
        .finally(() => setBusy(false));
    }}>
      <label className="text-sm">Vehículo averiado<select required value={vehicleId} disabled={busy} onChange={(event) => setVehicleId(event.target.value)} className="ml-2 rounded border p-2">
        <option value="">Seleccionar</option>{vehicles.filter((vehicle) => vehicle.activo).map((vehicle) => <option key={vehicle.id} value={vehicle.id}>{vehicle.placa}</option>)}
      </select></label>
      <label className="text-sm">Motivo de avería<input required minLength={5} maxLength={200} className="ml-2 rounded border p-2" value={reason} disabled={busy} onChange={(event) => setReason(event.target.value)} /></label>
      <button type="submit" disabled={busy} className="rounded bg-orange-800 px-4 text-sm font-semibold text-white">{busy ? "Redistribuyendo…" : "Registrar y reoptimizar"}</button>
    </form>
    <p className="mt-2 text-sm text-stone-600">La unidad pasa a mantenimiento. Confirma con el equipo el traslado de la carga pendiente al depósito antes de ejecutar el nuevo recorrido.</p>
    {message ? <p role="status" className="mt-2 text-emerald-900">{message}</p> : null}
    {error ? <p role="alert" className="mt-2 text-rose-800">{error}</p> : null}
  </details>;
}
