"""150 pedidos sintéticos estratificados en los tres distritos; sin metas forzadas."""

from datetime import datetime, timedelta
import json
import random
from time import perf_counter
from zoneinfo import ZoneInfo

import pytest
from sqlalchemy import select

from app.core.database import async_session_factory
from app.models.domain import Pedido, Vehiculo, SolucionRuta, RutaDetalle
from app.models.enums import RolUsuario, TipoCombustible
from app.models.identity import Usuario
from app.models.operations import AsignacionConductor
from tests.helpers import login_headers


@pytest.mark.parametrize("seed", [42,901001,20261128])
async def test_representative_three_districts_150x15(client, seed, monkeypatch, record_property):
    from app.api.v1 import incidents
    from app.core.config import get_settings
    rng=random.Random(seed)
    day=(datetime.now(ZoneInfo("America/Lima"))+timedelta(days=1)).date()
    auth=await login_headers(client,"operador@distrirapido.pe","Operador.2026")
    async with async_session_factory() as session:
        old=list(await session.scalars(select(Vehiculo)))
        for vehicle in old: vehicle.activo=False
        template=await session.scalar(select(Usuario).where(Usuario.rol==RolUsuario.CONDUCTOR))
        for i in range(15):
            vehicle=Vehiculo(deposito_id=1,placa=f"TR-{i:03}",modelo="Prueba representativa",capacidad_kg=100,
                capacidad_m3=1.5,tipo_combustible=TipoCombustible.DIESEL,rendimiento_km_gal=15,
                emision_base_co2_g_km=200,factor_penalizacion_pendiente=.04,activo=True)
            driver=Usuario(nombre=f"Conductor de prueba {i}",correo=f"representativo-{i}@example.test",
                rol=RolUsuario.CONDUCTOR,clave_hash=template.clave_hash,activo=True)
            session.add_all([vehicle,driver]);await session.flush()
            session.add(AsignacionConductor(usuario_id=driver.id,vehiculo_id=vehicle.id,activa=True))
        await session.commit()
    centers=[(-75.216,-12.038),(-75.20486,-12.06513),(-75.205,-12.087)]
    points=[(centers[i%3][0]+rng.uniform(-.002,.002),centers[i%3][1]+rng.uniform(-.002,.002)) for i in range(150)]
    rng.shuffle(points)
    rows="codigo,cliente,direccion,peso_kg,volumen_m3,hora_inicio,hora_fin,lat,lon,altitud\n"+"\n".join(
        f"REP-{i:03},Cliente sintético,Prueba de tres distritos,8,0.1,08:00,18:00,{lat},{lon},3270" for i,(lon,lat) in enumerate(points))
    imported=await client.post(f"/api/v1/jornadas/{day}/importar",headers=auth,json={"csv":rows})
    assert imported.status_code==200 and imported.json()["aceptados"]==150, imported.text
    # Producción exige tanto volumen como conductor activo; no se relaja esa condición.
    monkeypatch.setattr(get_settings(),"app_environment","production")
    start=perf_counter()
    response=await client.post(f"/api/v1/optimizar-rutas?fecha={day}",headers=auth)
    elapsed=perf_counter()-start
    assert response.status_code==201, response.text
    metadata=response.json()["metadata"]
    assert metadata["feasible"] and metadata["pedidos"]==150 and elapsed<=45
    async with async_session_factory() as session:
        solution=await session.get(SolucionRuta,metadata["id"])
        stops=list(await session.scalars(select(RutaDetalle).where(RutaDetalle.solucion_id==solution.id,RutaDetalle.pedido_id.isnot(None))))
        assert len(stops)==len({s.pedido_id for s in stops})==150
        failed_vehicle=stops[0].vehiculo_id
        saved_metadata=solution.metadatos_ga
    # Reloj de escenario: comienzo de la jornada futura, sin modificar el solver.
    class ScenarioClock(datetime):
        @classmethod
        def now(cls,tz=None):
            return datetime.combine(day,datetime.min.time(),ZoneInfo("America/Lima")).replace(hour=8).astimezone(tz)
    monkeypatch.setattr(incidents,"datetime",ScenarioClock)
    start=perf_counter()
    rerouted=await client.post("/api/v1/incidentes/averia",headers=auth,
        json={"vehiculo_id":failed_vehicle,"fecha":str(day),"motivo":"Avería del escenario sintético"})
    dynamic=perf_counter()-start
    assert rerouted.status_code==200 and dynamic<=30, rerouted.text
    async with async_session_factory() as session:
        reassigned=list(await session.scalars(select(RutaDetalle.pedido_id).where(
            RutaDetalle.solucion_id==rerouted.json()["plan_id"],RutaDetalle.pedido_id.isnot(None))))
        assert len(reassigned)==len(set(reassigned))==150
    record_property("representative_benchmark",json.dumps({"seed":seed,"orders":150,"vehicles":15,
        "districts":["El Tambo","Huancayo","Chilca"],"generation_seconds":elapsed,"reoptimization_seconds":dynamic,
        "same_orders_fleet_windows_baseline":True,"distance_model":"geodesic","osrm":False,
        "baseline_km":saved_metadata.get("linea_base_secuencial_km"),
        "distance_savings_pct":saved_metadata.get("ahorro_distancia_pct_vs_secuencial"),
        "co2_savings_pct":saved_metadata.get("ahorro_co2_pct_vs_secuencial"),
        "scope":"API ASGI + worker + PostGIS; reloj controlado al comienzo de jornada; datos urbanos sintéticos, no tráfico medido"}))
