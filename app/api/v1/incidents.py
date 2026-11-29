"""Reasignación de pendientes ante avería, con snapshots e historial durables."""

from datetime import date, datetime
from zoneinfo import ZoneInfo

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.api.deps import require_roles
from app.core.database import get_db
from app.models.domain import Pedido, RutaDetalle, SolucionRuta, Vehiculo
from app.models.enums import EstadoOperativoVehiculo, EstadoPedido, RolUsuario
from app.models.identity import Usuario
from app.services.access import record
from app.services.active_plan import ACTIVE_STATES, activate_snapshot, lock_route_state
from app.services.genetic_solver import SERVICE_MINUTES, solve_vrptw
from app.services.optimizer_runtime import OptimizerBusyError, run_optimizer_in_worker
from app.services.route_constraints import precheck_fleet_capacity, validate_for_publication
from app.services.vehicle_state import apply_operational_state

router = APIRouter(prefix="/api/v1", tags=["incidentes"])


class BreakdownRequest(BaseModel):
    vehiculo_id: int = Field(gt=0)
    fecha: date
    motivo: str = Field(min_length=5, max_length=200)


@router.post("/incidentes/averia", summary="Redistribuir pendientes ante avería de un vehículo")
async def breakdown(body: BreakdownRequest, session: AsyncSession = Depends(get_db),
    actor: Usuario = Depends(require_roles(RolUsuario.OPERADOR, accion="incidente_denegado", detail="Solo el operador gestiona averías."))):
    from app.api.v1.routes import _persist_solution, _require_depot
    from app.services.plate_restriction import filter_vehicles_for_planning, load_config
    from app.services.realtime_router import manager
    await lock_route_state(session)
    previous = await session.scalar(select(SolucionRuta).where(SolucionRuta.fecha_operacion == body.fecha,
        SolucionRuta.estado.in_(ACTIVE_STATES)).options(selectinload(SolucionRuta.detalles).selectinload(RutaDetalle.pedido))
        .order_by(SolucionRuta.id.desc()).limit(1))
    vehicle = await session.get(Vehiculo, body.vehiculo_id)
    if previous is None or vehicle is None or not any(stop.vehiculo_id == vehicle.id for stop in previous.detalles):
        raise HTTPException(status_code=404, detail="El vehículo no tiene una planificación vigente en esa jornada.")
    depot = await _require_depot(session)
    pending = [stop.pedido for stop in previous.detalles if stop.pedido is not None
        and stop.pedido.estado in (EstadoPedido.ASSIGNED, EstadoPedido.IN_TRANSIT)]
    now = datetime.now(ZoneInfo("America/Lima"))
    pending.sort(key=lambda order: (order.ventana_fin > now.replace(microsecond=0), order.ventana_fin, order.id))
    fleet = list(await session.scalars(select(Vehiculo).where(Vehiculo.deposito_id == depot.id,
        Vehiculo.id != vehicle.id, Vehiculo.estado_operativo == EstadoOperativoVehiculo.ACTIVO, Vehiculo.activo.is_(True))))
    eligible, exclusions = filter_vehicles_for_planning(fleet, body.fecha, await load_config(session))
    from app.core.config import get_settings
    if get_settings().app_environment != "demo":
        from app.models.operations import AsignacionConductor
        drivers = set(await session.scalars(select(AsignacionConductor.vehiculo_id).join(Usuario,
            Usuario.id == AsignacionConductor.usuario_id).where(AsignacionConductor.activa.is_(True),
            Usuario.activo.is_(True), Usuario.rol == RolUsuario.CONDUCTOR)))
        eligible = [item for item in eligible if item.id in drivers]
    # La avería libera únicamente la asignación del vehículo afectado.
    for order in pending:
        if order.vehiculo_asignado_id == vehicle.id:
            order.vehiculo_asignado_id = None
    check = precheck_fleet_capacity(pending, eligible)
    failure = None
    solved = None
    if pending and not check.feasible:
        failure = check.as_detail()
    elif pending:
        try:
            solved = await run_optimizer_in_worker(solve_vrptw, pending, eligible, depot,
                generations=40, population_size=20, time_budget_seconds=28,
                departure_not_before=now, seed=42)
        except OptimizerBusyError as exc:
            raise HTTPException(status_code=409, detail=str(exc)) from exc
        publication = validate_for_publication(solved, pending, eligible, service_minutes=SERVICE_MINUTES)
        if not publication.ok:
            failure = publication.as_detail()
    session.add(apply_operational_state(vehicle, EstadoOperativoVehiculo.MANTENIMIENTO, correo=actor.correo, motivo=body.motivo))
    if failure is not None:
        await record(session, correo=actor.correo, usuario=actor, accion="averia_sin_solucion",
            detalle=f"Vehículo {vehicle.id}; jornada {body.fecha}; {body.motivo}")
        await session.commit()
        raise HTTPException(status_code=409, detail={"mensaje": "Avería registrada. No existe una redistribución factible; se requiere intervención del operador.", "causa": failure})
    if solved is None:
        await record(session, correo=actor.correo, usuario=actor, accion="averia_sin_pendientes", detalle=f"Vehículo {vehicle.id}; {body.motivo}")
        await session.commit()
        return {"mensaje": "Avería registrada; no quedan pedidos pendientes.", "plan_id": previous.id}
    persisted = _persist_solution(session, depot, pending, eligible, solved, publication=publication, plate_exclusions=exclusions)
    # Se copian los tramos ejecutados sin cambiar su evidencia ni su hora real.
    completed = [stop for stop in previous.detalles if stop.pedido is not None and stop.pedido.estado == EstadoPedido.DELIVERED]
    offsets = {}
    for stop in completed:
        offsets[stop.vehiculo_id] = offsets.get(stop.vehiculo_id, 0) + 1
    for stop in persisted.detalles:
        stop.secuencia += offsets.get(stop.vehiculo_id, 0)
    for index, stop in enumerate(completed):
        values = {column.name: getattr(stop, column.name) for column in RutaDetalle.__table__.columns
            if column.name not in {"id", "solucion_id", "secuencia"}}
        values["secuencia"] = sum(1 for prior in completed[:index] if prior.vehiculo_id == stop.vehiculo_id)
        persisted.detalles.append(RutaDetalle(**values))
        persisted.distancia_total_km += stop.distancia_tramo_km
        persisted.duracion_total_min += stop.tiempo_viaje_min + SERVICE_MINUTES
        persisted.co2_estimado_kg += stop.co2_tramo_g / 1000
    persisted.metadatos_ga = {**persisted.metadatos_ga, "referencia_comparable": False,
        "incidente": "averia", "plan_anterior": previous.id,
        "pedidos_urgentes": [order.id for order in pending if (order.ventana_fin - now).total_seconds() < 7200]}
    await activate_snapshot(session, persisted)
    await record(session, correo=actor.correo, usuario=actor, accion="averia_reoptimizada",
        detalle=f"Vehículo {vehicle.id}; plan {previous.id} → {persisted.id}; {body.motivo}")
    await session.commit()
    await manager.publish({"type": "route_update", "reason": "averia", "plan_id": persisted.id})
    return {"mensaje": "Avería registrada y pedidos pendientes redistribuidos.", "plan_id": persisted.id,
        "pedidos_reasignados": len(pending), "entregas_conservadas": len(completed)}
