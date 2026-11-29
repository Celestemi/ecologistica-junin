"""Endpoints de pedidos, flota y optimización de rutas.

`POST /optimizar-rutas` lee los pedidos pendientes y la flota activa, corre el
algoritmo genético y persiste `soluciones_ruta` junto con `rutas_detalle`.
La respuesta es un FeatureCollection listo para Leaflet. Los Quinuales salen
de `CO2 evitado (kg) / 12`.
"""

from __future__ import annotations

import io
import logging
from datetime import date, datetime, time, timedelta
from uuid import uuid4
from zoneinfo import ZoneInfo

from fastapi import APIRouter, Depends, FastAPI, HTTPException, Query, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse, StreamingResponse
from geoalchemy2.elements import WKTElement
from sqlalchemy import func, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import load_only, selectinload
from starlette.requests import Request

from app.api.deps import require_roles
from app.core.config import get_settings
from app.core.database import get_db
from app.core.emissions import quinual_equivalent
from app.core.geo import geometry_to_geojson, linestring_wkt, point_wkt
from app.models.domain import Deposito, Pedido, RutaDetalle, SolucionRuta, Vehiculo
from app.models.enums import (
    EstadoEta,
    EstadoOperativoVehiculo,
    EstadoPedido,
    EstadoSolucion,
    EstadoUbicacion,
    RolUsuario,
    TipoParada,
)
from app.schemas.logistics import (
    DepositoRead,
    OptimizedRouteResponse,
    ActiveRouteRead,
    DeliveryConfirmationRequest,
    DriverStopRead,
    PublicTrackingRead,
    TrackingRead,
    PedidoCreateRequest,
    PedidoRead,
    PedidoLocationUpdate,
    PedidoWindowUpdate,
    PedidoVehicleUpdate,
    RouteOptimizationGeoJSON,
    ExclusionPlacaMetadata,
    RouteOptimizationMetadata,
    OperationalIndicatorsRead,
    VehiculoRead,
    _feature_collection,
    _road_coordinate_chains,
)
from app.services.driver_assignment import assigned_vehicle
from app.services.rbac import DENY_ROLE, DESK_READ, MAP_READ, ORDER_WRITE
from app.services.tracking_tokens import (
    approximate_coordinate,
    delivery_zone_hint,
    is_tracking_token,
    new_tracking_token,
)
from app.services.access import OPTIMIZAR_DENEGADO, OPTIMIZAR_RUTAS, REPORTE_DENEGADO, record
from app.services.geocode import MSG_OUT_OF_AREA, default_altitude
from app.services.order_import import ensure_jornada
from app.services.order_location import (
    apply_geocoded_point,
    assert_location_editable,
    assert_valley_bounds,
)
from app.services.operating_area import point_in_operating_area
from app.services.order_window import assert_window_editable, normalize_delivery_window
from app.services.genetic_solver import (
    SERVICE_MINUTES,
    RouteSolution,
    StopItinerary,
    solve_vrptw,
)
from app.services.route_constraints import (
    PUBLICATION_VEHICLE_IDS,
    PublicationRejected,
    PublicationValidation,
    precheck_fleet_capacity,
    validate_for_publication,
)
from app.services.optimizer_runtime import (
    OptimizerBusyError,
    optimization_time_budget_seconds,
    resolve_ga_parameters,
    run_optimizer_in_worker,
)
from app.services.routing_matrix import prepare_osrm_routing
from app.services.sequence_eta import recalculate_solution_etas
from app.services.plate_restriction import (
    ExclusionPlaca,
    filter_vehicles_for_planning,
    load_config,
    regla_aplicable,
)
from app.models.identity import Usuario
from app.services.pdf_generator import build_sustainability_pdf, load_sustainability_report
from app.services.operational_indicators import summarize_indicators

logger = logging.getLogger("ecologistica.api")
LIMA = ZoneInfo("America/Lima")

API_DESCRIPTION = """
API del MVP de EcoLogística Huancayo.

Optimiza el reparto de última milla en el valle del Mantaro con un algoritmo
genético VRPTW. El mapa recibe un GeoJSON y estos indicadores:

- distancia total (km)
- CO2 de la ruta optimizada y de un FIFO de referencia
- CO2 evitado
- árboles Quinual equivalentes, con la relación **1 Quinual = 12 kg CO2/año**

Las coordenadas se guardan en WGS84 (EPSG:4326). El centro de la operación es
la Plaza Constitución.
""".strip()

OPENAPI_TAGS = [
    {
        "name": "pedidos",
        "description": "Pedidos pendientes de última milla y alta de nuevas entregas.",
    },
    {
        "name": "vehiculos",
        "description": "Flota activa disponible para el reparto.",
    },
    {
        "name": "depositos",
        "description": "Puntos de acopio que originan las rutas.",
    },
    {
        "name": "optimizacion",
        "description": "Corrida del algoritmo genético y capa GeoJSON para el mapa.",
    },
    {
        "name": "reportes",
        "description": "Informes descargables de sostenibilidad y costo de la flota.",
    },
    {
        "name": "sistema",
        "description": "Salud del proceso y de PostGIS.",
    },
    {
        "name": "acceso",
        "description": "Ingreso, roles y bitácora. El cliente final no usa esta puerta.",
    },
    {
        "name": "jornada",
        "description": "Consulta de jornada e importación masiva CSV/Excel (RF-004).",
    },
    {
        "name": "restricciones-placa",
        "description": "Parametrización RN-002 (validación normativa pendiente por defecto).",
    },
]

router = APIRouter(prefix="/api/v1")


@router.get(
    "/pedidos",
    response_model=list[PedidoRead],
    tags=["pedidos"],
    summary="Listar pedidos pendientes",
    responses={401: {"description": "No hay sesión."}, 403: {"description": "Rol no autorizado."}},
)
async def list_pending_orders(
    fecha: date | None = None,
    session: AsyncSession = Depends(get_db),
    _: Usuario = Depends(
        require_roles(*DESK_READ, accion="pedidos_denegado", detail=DENY_ROLE),
    ),
) -> list[Pedido]:
    """Devuelve los pedidos en estado pendiente, del más urgente al más tardío."""
    query = select(Pedido).where(Pedido.estado == EstadoPedido.PENDING)
    if fecha is not None:
        start = datetime.combine(fecha, time.min, tzinfo=LIMA)
        query = query.where(Pedido.ventana_inicio >= start, Pedido.ventana_inicio < start + timedelta(days=1))
    result = await session.scalars(query.order_by(Pedido.ventana_inicio, Pedido.id))
    return list(result.all())


@router.post(
    "/pedidos",
    response_model=PedidoRead,
    status_code=status.HTTP_201_CREATED,
    tags=["pedidos"],
    summary="Crear un pedido",
    responses={400: {"description": "Datos inválidos o código de pedido duplicado."}},
)
async def create_order(
    payload: PedidoCreateRequest,
    session: AsyncSession = Depends(get_db),
    actor: Usuario = Depends(
        require_roles(
            *ORDER_WRITE,
            accion="importar_denegado",
            detail="Solo el operador o el administrador pueden cargar pedidos.",
        )
    ),
) -> Pedido:
    """Crea un pedido. `lat`/`lon` se convierten a un Point PostGIS (SRID 4326)."""
    duplicate = await session.scalar(
        select(Pedido.id).where(Pedido.codigo_pedido == payload.codigo_pedido)
    )
    if duplicate is not None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Ya existe un pedido con el código {payload.codigo_pedido}.",
        )
    try:
        start, end = normalize_delivery_window(payload.ventana_inicio, payload.ventana_fin)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc
    if payload.fecha is not None and (start.date() != payload.fecha or end.date() != payload.fecha):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="La ventana no cae en la jornada indicada.",
        )
    assert_valley_bounds(payload.lat, payload.lon)
    if not await point_in_operating_area(session, payload.lon, payload.lat):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=MSG_OUT_OF_AREA,
        )
    altitude = default_altitude(payload.altitud_msnm)
    order = Pedido(
        codigo_pedido=payload.codigo_pedido,
        cliente_nombre=payload.cliente_nombre,
        direccion_referencia=payload.direccion_referencia,
        ubicacion=point_wkt(payload.lon, payload.lat),
        altitud_msnm=altitude,
        peso_kg=payload.peso_kg,
        volumen_m3=payload.volumen_m3,
        ventana_inicio=start,
        ventana_fin=end,
        estado=EstadoPedido.PENDING,
        estado_ubicacion=EstadoUbicacion.GEOCODIFICADO,
        token_seguimiento=new_tracking_token(),
    )
    if payload.fecha is not None:
        jornada = await ensure_jornada(session, payload.fecha)
        order.jornada_id = jornada.id
    session.add(order)
    await record(
        session,
        correo=actor.correo,
        accion="importar_pedidos",
        detalle=f"Alta de {order.codigo_pedido}.",
        usuario=actor,
    )
    await session.commit()
    await session.refresh(order)
    return order


@router.patch(
    "/pedidos/{pedido_id}",
    response_model=PedidoRead,
    tags=["pedidos"],
    summary="Actualizar ventana horaria de un pedido",
    responses={
        400: {"description": "Ventana horaria inválida."},
        404: {"description": "Pedido no encontrado."},
        409: {"description": "El pedido no admite cambios de ventana."},
    },
)
async def update_order_window(
    pedido_id: int,
    payload: PedidoWindowUpdate,
    session: AsyncSession = Depends(get_db),
    actor: Usuario = Depends(
        require_roles(
            *ORDER_WRITE,
            accion="importar_denegado",
            detail="Solo el operador o el administrador pueden modificar pedidos.",
        )
    ),
) -> Pedido:
    order = await session.get(Pedido, pedido_id)
    if order is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"No existe el pedido {pedido_id}.",
        )
    assert_window_editable(order)
    try:
        start, end = normalize_delivery_window(payload.ventana_inicio, payload.ventana_fin)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc
    order.ventana_inicio = start
    order.ventana_fin = end
    await record(
        session,
        correo=actor.correo,
        accion="importar_pedidos",
        detalle=f"Ventana actualizada para {order.codigo_pedido}.",
        usuario=actor,
    )
    await session.commit()
    await session.refresh(order)
    return order


@router.patch(
    "/pedidos/{pedido_id}/ubicacion",
    response_model=PedidoRead,
    tags=["pedidos"],
    summary="Corregir la ubicación geográfica de un pedido",
    responses={
        400: {"description": "Coordenadas inválidas o fuera del ámbito."},
        404: {"description": "Pedido no encontrado."},
        409: {"description": "El pedido no admite cambios de ubicación."},
    },
)
async def update_order_location(
    pedido_id: int,
    payload: PedidoLocationUpdate,
    session: AsyncSession = Depends(get_db),
    actor: Usuario = Depends(
        require_roles(
            *ORDER_WRITE,
            accion="importar_denegado",
            detail="Solo el operador o el administrador pueden modificar pedidos.",
        )
    ),
) -> Pedido:
    order = await session.get(Pedido, pedido_id)
    if order is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"No existe el pedido {pedido_id}.",
        )
    assert_location_editable(order)
    assert_valley_bounds(payload.lat, payload.lon)
    if not await point_in_operating_area(session, payload.lon, payload.lat):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=MSG_OUT_OF_AREA,
        )
    altitude = default_altitude(payload.altitud_msnm)
    apply_geocoded_point(
        order,
        lon=payload.lon,
        lat=payload.lat,
        altitud_msnm=altitude,
        ubicacion_wkt=point_wkt(payload.lon, payload.lat),
    )
    await record(
        session,
        correo=actor.correo,
        accion="importar_pedidos",
        detalle=f"Ubicación corregida para {order.codigo_pedido}.",
        usuario=actor,
    )
    await session.commit()
    await session.refresh(order)
    return order


@router.patch("/pedidos/{pedido_id}/vehiculo", response_model=PedidoRead, tags=["pedidos"])
async def assign_order_vehicle(
    pedido_id: int,
    payload: PedidoVehicleUpdate,
    session: AsyncSession = Depends(get_db),
    actor: Usuario = Depends(require_roles(*ORDER_WRITE, accion="asignacion_denegada", detail=DENY_ROLE)),
) -> Pedido:
    from app.services.active_plan import lock_route_state

    await lock_route_state(session)
    order = await session.get(Pedido, pedido_id, with_for_update=True)
    if order is None:
        raise HTTPException(status_code=404, detail="No existe el pedido.")
    if order.estado != EstadoPedido.PENDING:
        raise HTTPException(status_code=409, detail="Solo se pueden asignar vehículos a pedidos pendientes de ruta.")
    if payload.vehiculo_asignado_id is not None:
        vehicle = await session.get(Vehiculo, payload.vehiculo_asignado_id, with_for_update=True)
        if vehicle is None:
            raise HTTPException(status_code=404, detail="No existe el vehículo.")
        if vehicle.estado_operativo != EstadoOperativoVehiculo.ACTIVO or not vehicle.activo:
            raise HTTPException(status_code=409, detail="El vehículo debe estar activo para recibir pedidos.")
        depot = await _require_depot(session)
        if vehicle.deposito_id != depot.id:
            raise HTTPException(status_code=409, detail="El vehículo no pertenece al depósito de planificación.")
        if order.peso_kg > vehicle.capacidad_kg or (
            order.volumen_m3 is not None and order.volumen_m3 > vehicle.capacidad_m3
        ):
            raise HTTPException(status_code=409, detail="El pedido supera la capacidad del vehículo seleccionado.")
        config = await load_config(session)
        allowed, exclusions = filter_vehicles_for_planning([vehicle], _as_lima(order.ventana_inicio).date(), config)
        if not allowed:
            raise HTTPException(status_code=409, detail=exclusions[0].motivo)
    order.vehiculo_asignado_id = payload.vehiculo_asignado_id
    await record(session, correo=actor.correo, accion="asignar_pedido_vehiculo",
                 detalle=f"Pedido {order.codigo_pedido}: vehículo {payload.vehiculo_asignado_id or 'automático'}.", usuario=actor)
    await session.commit()
    await session.refresh(order)
    return order


@router.get(
    "/vehiculos",
    response_model=list[VehiculoRead],
    tags=["vehiculos"],
    summary="Listar la flota disponible",
    responses={401: {"description": "No hay sesión."}, 403: {"description": "Rol no autorizado."}},
)
async def list_vehicles(
    todos: bool = False,
    session: AsyncSession = Depends(get_db),
    actor: Usuario = Depends(require_roles(*MAP_READ, accion="flota_denegada", detail=DENY_ROLE)),
) -> list[Vehiculo]:
    """Devuelve los vehículos activos, ordenados por placa."""
    query = select(Vehiculo)
    if actor.rol == RolUsuario.CONDUCTOR:
        vehicle = await assigned_vehicle(session, actor.id)
        return [vehicle] if vehicle is not None else []
    if not todos:
        query = query.where(Vehiculo.estado_operativo == EstadoOperativoVehiculo.ACTIVO)
    result = await session.scalars(query.order_by(Vehiculo.placa, Vehiculo.id))
    return list(result.all())


@router.get(
    "/depositos",
    response_model=list[DepositoRead],
    tags=["depositos"],
    summary="Listar depósitos",
    responses={401: {"description": "No hay sesión."}, 403: {"description": "Rol no autorizado."}},
)
async def list_depots(
    session: AsyncSession = Depends(get_db),
    _: Usuario = Depends(require_roles(*MAP_READ, accion="deposito_denegado", detail=DENY_ROLE)),
) -> list[Deposito]:
    """Devuelve los depósitos con su punto PostGIS, para el marcador del mapa."""
    result = await session.scalars(select(Deposito).order_by(Deposito.id))
    return list(result.all())


@router.get(
    "/reportes/sostenibilidad/pdf",
    tags=["reportes"],
    summary="Descargar el informe de sostenibilidad en PDF",
    responses={
        200: {"content": {"application/pdf": {}}, "description": "PDF del periodo."},
        400: {"description": "El rango de fechas está invertido."},
        401: {"description": "No hay sesión."},
        403: {"description": "El rol no puede descargar el informe."},
    },
)
async def sustainability_pdf(
    fecha_inicio: date | None = None,
    fecha_fin: date | None = None,
    placa: str | None = None,
    session: AsyncSession = Depends(get_db),
    _: Usuario = Depends(
        require_roles(
            RolUsuario.ADMIN,
            RolUsuario.OPERADOR,
            RolUsuario.GERENTE,
            RolUsuario.AUDITOR,
            accion=REPORTE_DENEGADO,
            detail="Tu rol no puede descargar el informe de sostenibilidad.",
        )
    ),
) -> StreamingResponse:
    """Emite el informe ISO 14083 del periodo como archivo PDF."""
    try:
        report = await load_sustainability_report(session, fecha_inicio, fecha_fin, placa)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc
    pdf = build_sustainability_pdf(report)
    filename = f"sostenibilidad-{report.period_start:%Y%m%d}-{report.period_end:%Y%m%d}.pdf"
    return StreamingResponse(
        io.BytesIO(pdf),
        media_type="application/pdf",
        headers={
            "Content-Disposition": f'attachment; filename="{filename}"',
            "Content-Length": str(len(pdf)),
        },
    )


@router.get('/reportes/sostenibilidad/csv', tags=['reportes'])
async def sustainability_csv(
    fecha_inicio: date | None = None, fecha_fin: date | None = None,
    placa: str | None = None,
    session: AsyncSession = Depends(get_db),
    _: Usuario = Depends(require_roles(RolUsuario.ADMIN, RolUsuario.OPERADOR, RolUsuario.GERENTE,
        RolUsuario.AUDITOR, accion=REPORTE_DENEGADO, detail='Tu rol no puede descargar el informe.')),
) -> StreamingResponse:
    import csv
    from app.services.energy_accounting import FACTOR_VERSION
    try:
        report = await load_sustainability_report(session, fecha_inicio, fecha_fin, placa)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    if not report.deliveries:
        raise HTTPException(status_code=404, detail="No hay entregas registradas para los filtros seleccionados.")
    buffer = io.StringIO(newline='')
    writer = csv.writer(buffer)
    writer.writerow(['pedido','fecha_entrega','placa','distancia_estimada_km','co2_estimado_g',
                     'version_plan','version_factores','base','consumo_estimado_gal','consumo_estimado_m3','consumo_estimado_kwh'])
    def cell(value):
        text = str(value)
        return "'" + text if text.lstrip().startswith(('=', '+', '-', '@')) or text.startswith(('\t','\r')) else text
    for row in report.deliveries:
        writer.writerow([cell(row.code), row.completed_on.isoformat(), cell(row.plate),
                         row.distance_km, row.co2_g, row.version_plan, FACTOR_VERSION,
                         'estimacion_del_plan_al_confirmar_entrega',row.gallons,row.cubic_meters,row.kwh])
    content = buffer.getvalue().encode('utf-8-sig')
    return StreamingResponse(io.BytesIO(content), media_type='text/csv; charset=utf-8',
        headers={'Content-Disposition':f'attachment; filename="sostenibilidad-{report.period_start}-{report.period_end}.csv"',
                 'X-Records':str(len(report.deliveries))})


@router.get("/rutas/hoja/pdf", tags=["reportes"], summary="Hoja de ruta por vehículo y jornada")
async def route_sheet_pdf(placa: str, fecha: date,
    session: AsyncSession = Depends(get_db),
    actor: Usuario = Depends(require_roles(*MAP_READ, accion=REPORTE_DENEGADO, detail=DENY_ROLE))):
    from app.models.operations import AsignacionConductor
    from app.services.route_sheet import build_route_sheet
    await _enforce_vehicle_scope(session, actor, placa)
    groups = await _fleet_groups(session, operation_day=fecha)
    details = next((group for group in groups if group and group[0].vehiculo.placa == placa), None)
    if not details:
        raise HTTPException(status_code=404, detail="No hay una ruta vigente para ese vehículo y fecha.")
    driver = await session.scalar(select(Usuario.nombre).join(AsignacionConductor, AsignacionConductor.usuario_id == Usuario.id)
        .where(AsignacionConductor.vehiculo_id == details[0].vehiculo_id, AsignacionConductor.activa.is_(True),
            Usuario.activo.is_(True), Usuario.rol == RolUsuario.CONDUCTOR))
    if not driver:
        raise HTTPException(status_code=409, detail="Asigna un conductor activo antes de exportar la hoja de ruta.")
    content = build_route_sheet(details, driver)
    return StreamingResponse(io.BytesIO(content), media_type="application/pdf",
        headers={"Content-Disposition": 'attachment; filename="hoja-ruta.pdf"'})


@router.get("/pedidos/{codigo_pedido}/comprobante", tags=["reportes"])
async def delivery_proof(codigo_pedido: str, session: AsyncSession = Depends(get_db),
    actor: Usuario = Depends(require_roles(*MAP_READ, accion=REPORTE_DENEGADO, detail=DENY_ROLE))):
    from fastapi.responses import Response
    from app.models.operations import ComprobanteEntrega
    order = await session.scalar(select(Pedido).where(Pedido.codigo_pedido == codigo_pedido))
    if order is None:
        raise HTTPException(status_code=404, detail="No existe el comprobante.")
    proof = await session.get(ComprobanteEntrega, order.id)
    if proof is None:
        raise HTTPException(status_code=404, detail="No existe el comprobante.")
    if actor.rol == RolUsuario.CONDUCTOR and proof.usuario_id != actor.id:
        raise HTTPException(status_code=403, detail=DENY_ROLE)
    return Response(proof.contenido, media_type=proof.media_type,
        headers={"Content-Disposition": 'attachment; filename="comprobante"'})


@router.get(
    "/rutas/activas",
    response_model=ActiveRouteRead,
    tags=["optimizacion"],
    summary="Leer la ruta activa para el conductor",
    responses={
        401: {"description": "No hay sesión."},
        403: {"description": "Rol no autorizado o vehículo ajeno."},
        404: {"description": "Todavía no hay una solución calculada."},
    },
)
async def active_route(
    placa: str | None = None,
    session: AsyncSession = Depends(get_db),
    actor: Usuario = Depends(require_roles(*MAP_READ, accion="ruta_denegada", detail=DENY_ROLE)),
) -> ActiveRouteRead:
    """Devuelve las paradas vigentes de cada vehículo, aunque un recálculo sea más nuevo."""
    placa = await _enforce_vehicle_scope(session, actor, placa)
    grouped = await _fleet_groups(session, include_completed=True)
    if placa is not None:
        grouped = [details for details in grouped if details and details[0].vehiculo.placa == placa]
    if not grouped:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No hay una ruta activa." if placa is None else f"La placa {placa} no tiene paradas en la ruta activa.",
        )
    details = sorted(
        (detail for group in grouped for detail in group),
        key=lambda detail: (detail.vehiculo.placa, detail.secuencia),
    )
    newest = max(grouped, key=lambda group: group[0].solucion_id)
    return ActiveRouteRead(
        codigo=newest[0].solucion.codigo,
        fecha_operacion=newest[0].solucion.fecha_operacion,
        paradas=[_driver_stop(detail) for detail in details],
    )


@router.post("/pedidos/{codigo_pedido}/entrega", response_model=PedidoRead, tags=["pedidos"])
async def confirm_delivery(
    codigo_pedido: str,
    body: DeliveryConfirmationRequest,
    session: AsyncSession = Depends(get_db),
    actor: Usuario = Depends(require_roles(RolUsuario.CONDUCTOR, accion="entrega_denegada", detail=DENY_ROLE)),
) -> Pedido:
    """Confirma una entrega de la ruta asignada.

    La transición a ``delivered`` es idempotente: reintentar la misma operación
    (por ejemplo, después de perder la respuesta móvil) devuelve el pedido ya
    entregado y nunca crea una segunda entrega.
    """
    from app.services.active_plan import lock_route_state, require_current_order_vehicle
    from app.services.order_lifecycle import require_transition

    await lock_route_state(session)
    from app.services.tokens import session_is_current
    current_actor = await session.scalar(select(Usuario).where(Usuario.id == actor.id).with_for_update().execution_options(populate_existing=True))
    if current_actor is None or current_actor.rol != RolUsuario.CONDUCTOR or not await session_is_current(session, session.info['access_payload'], current_actor):
        raise HTTPException(status_code=403, detail='La sesión ya no permite confirmar entregas.')
    vehicle = await assigned_vehicle(session, actor.id, lock=True)
    if vehicle is None:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="No tienes un vehículo asignado.")
    order = await session.scalar(select(Pedido).where(Pedido.codigo_pedido == codigo_pedido).with_for_update())
    if order is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No existe el pedido.")
    from app.services.delivery_events import delivery_events, event_payload
    events = await delivery_events(session)
    event = events.get(order.id)
    if any(item['op'] == body.operation_id and identifier != order.id for identifier, item in events.items()):
        raise HTTPException(status_code=409, detail='El identificador de operación ya pertenece a otra entrega.')
    if event is not None and order.estado == EstadoPedido.DELIVERED:
        if event['actor_id'] != actor.id or event['op'] != body.operation_id:
            raise HTTPException(status_code=409, detail='La entrega ya fue confirmada con otra operación.')
        return order  # mismo actor/operación: sin nueva mutación incluso tras un recálculo
    try:
        await require_current_order_vehicle(session, order, vehicle.id)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=str(exc)) from exc
    if order.estado == EstadoPedido.DELIVERED:
        return order
    try:
        require_transition(order, EstadoPedido.DELIVERED)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(exc)) from exc
    order.estado = EstadoPedido.DELIVERED
    from app.services.active_plan import current_order_detail
    detail = await current_order_detail(session, order, vehicle.id)
    received = datetime.now(LIMA)
    if body.delivered_at > received + timedelta(minutes=5):
        raise HTTPException(status_code=400, detail='La hora de entrega está en el futuro; revisa el reloj del dispositivo.')
    evidence = event_payload(order, body, vehicle.id, detail.solucion_id, received)
    if body.comprobante_data_url is not None:
        from app.models.operations import ComprobanteEntrega
        from app.services.delivery_proof import decode_proof
        media_type, content = decode_proof(body.comprobante_data_url)
        session.add(ComprobanteEntrega(pedido_id=order.id, usuario_id=actor.id,
            operation_id=body.operation_id, media_type=media_type, contenido=content))
    await record(session, correo=actor.correo, accion="entrega_confirmada", detalle=evidence, usuario=actor)
    await session.commit()
    await session.refresh(order)
    from app.services.realtime_router import manager
    await manager.publish({'type':'order_status','order_code':order.codigo_pedido,
        'estado':EstadoPedido.DELIVERED.value}, driver_id=vehicle.placa, order_codes=[order.codigo_pedido])
    return order


@router.get(
    "/rutas/mapa",
    response_model=RouteOptimizationGeoJSON,
    tags=["optimizacion"],
    summary="Mapa vigente de toda la flota",
    responses={
        401: {"description": "No hay sesión."},
        403: {"description": "Rol no autorizado."},
        404: {"description": "Todavía no hay una solución calculada."},
    },
)
async def fleet_map(
    fecha: date | None = None,
    session: AsyncSession = Depends(get_db),
    actor: Usuario = Depends(require_roles(*MAP_READ, accion="ruta_denegada", detail=DENY_ROLE)),
) -> RouteOptimizationGeoJSON:
    """GeoJSON de la última ruta de cada vehículo. Un recálculo no borra al resto."""
    scoped_plate = await _enforce_vehicle_scope(session, actor, None)
    grouped = await _fleet_groups(session, operation_day=fecha)
    if scoped_plate is not None:
        grouped = [details for details in grouped if details and details[0].vehiculo.placa == scoped_plate]
    if not grouped:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No hay una ruta activa.")
    details = [detail for group in grouped for detail in group]
    anchor = max((group[0].solucion for group in grouped), key=lambda item: item.id)
    deliveries = [detail for detail in details if detail.tipo_parada == TipoParada.DELIVERY]
    plates = {detail.vehiculo.placa for detail in details}
    road_geometry = _details_have_road_geometry(details)
    metadata = RouteOptimizationMetadata(
        advertencias=list((anchor.metadatos_ga or {}).get("advertencias", [])),
        id=anchor.id,
        codigo=anchor.codigo,
        fecha_operacion=anchor.fecha_operacion,
        distancia_total_km=sum(detail.distancia_tramo_km for detail in details),
        duracion_total_min=sum(detail.tiempo_viaje_min for detail in details),
        co2_estimado_kg=anchor.co2_estimado_kg,
        co2_referencia_kg=anchor.co2_referencia_kg,
        co2_evitado_kg=anchor.co2_evitado_kg,
        arboles_quinual_eq=anchor.arboles_quinual_eq,
        quinual_kg_co2_por_ano=get_settings().quinual_kg_co2_per_year,
        fitness=anchor.fitness,
        estado=anchor.estado,
        feasible=all(
            group[0].vehiculo_id in (group[0].solucion.metadatos_ga or {}).get(PUBLICATION_VEHICLE_IDS, [])
            for group in grouped
        ),
        pedidos=len(deliveries),
        vehiculos_usados=len(plates),
        geometria_vial_disponible=road_geometry,
        nota_distancia=_distance_note_for_fleet_map(road_geometry),
    )
    return RouteOptimizationGeoJSON(features=_feature_collection(details).features, metadata=metadata)


@router.get("/indicadores", response_model=OperationalIndicatorsRead, tags=["optimizacion"], summary="Consolidar indicadores operativos y ambientales")
async def operational_indicators(
    fecha_inicio: date = Query(...), fecha_fin: date = Query(...),
    session: AsyncSession = Depends(get_db),
    _: Usuario = Depends(require_roles(*MAP_READ, accion="ruta_denegada", detail=DENY_ROLE)),
) -> OperationalIndicatorsRead:
    if fecha_fin < fecha_inicio:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="La fecha final debe ser posterior o igual a la inicial.")
    result = await session.scalars(
        select(SolucionRuta)
        .where(SolucionRuta.fecha_operacion.between(fecha_inicio, fecha_fin))
        .options(
            load_only(
                SolucionRuta.id,
                SolucionRuta.estado,
                SolucionRuta.fecha_operacion,
                SolucionRuta.distancia_total_km,
                SolucionRuta.duracion_total_min,
                SolucionRuta.co2_estimado_kg,
                SolucionRuta.co2_evitado_kg,
                SolucionRuta.metadatos_ga,
            ),
            selectinload(SolucionRuta.detalles)
            .load_only(RutaDetalle.id, RutaDetalle.solucion_id, RutaDetalle.vehiculo_id,
                       RutaDetalle.tipo_parada, RutaDetalle.distancia_tramo_km, RutaDetalle.co2_tramo_g)
            .selectinload(RutaDetalle.vehiculo)
            .load_only(Vehiculo.id, Vehiculo.rendimiento_km_gal, Vehiculo.tipo_combustible),
        )
        .order_by(SolucionRuta.fecha_operacion, SolucionRuta.id)
    )
    return OperationalIndicatorsRead.model_validate(summarize_indicators(result.all(), fecha_inicio, fecha_fin).__dict__)


@router.get(
    "/seguimiento/publico/{token}",
    response_model=PublicTrackingRead,
    tags=["pedidos"],
    summary="Seguimiento público con token opaco",
    responses={404: {"description": "Enlace de seguimiento inválido."}},
)
async def track_order_public(token: str, session: AsyncSession = Depends(get_db)) -> PublicTrackingRead:
    """Canal del cliente final: datos minimizados, sin identificadores predecibles."""
    if not is_tracking_token(token):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Enlace de seguimiento inválido.")
    order = await session.scalar(select(Pedido).where(Pedido.token_seguimiento == token))
    if order is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Enlace de seguimiento inválido.")
    solution = await _latest_solution_for_order(session, order.id)
    return _public_tracking_read(order, solution)


@router.get(
    "/seguimiento/{codigo_pedido}",
    response_model=TrackingRead,
    tags=["pedidos"],
    summary="Seguimiento interno por código de pedido",
    responses={
        401: {"description": "No hay sesión."},
        403: {"description": "Rol no autorizado."},
        404: {"description": "No existe ese código de pedido."},
    },
)
async def track_order(
    codigo_pedido: str,
    session: AsyncSession = Depends(get_db),
    _: Usuario = Depends(require_roles(*DESK_READ, accion="seguimiento_denegado", detail=DENY_ROLE)),
) -> TrackingRead:
    """Detalle completo para personal autorizado."""
    order = await session.scalar(select(Pedido).where(Pedido.codigo_pedido == codigo_pedido))
    if order is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"No existe el pedido {codigo_pedido}.",
        )
    solution = await _latest_solution_for_order(session, order.id)
    return _tracking_read(order, solution)


@router.post(
    "/optimizar-rutas",
    response_model=RouteOptimizationGeoJSON,
    status_code=status.HTTP_201_CREATED,
    tags=["optimizacion"],
    summary="Optimizar las rutas del día",
    responses={
        400: {"description": "La corrida no pudo interpretarse."},
        401: {"description": "No hay sesión."},
        403: {"description": "El rol no puede ejecutar la optimización."},
        404: {"description": "Falta depósito, flota activa o pedidos pendientes."},
        409: {"description": "No existe plan factible con la flota y restricciones duras."},
    },
)
async def optimize_routes(
    session: AsyncSession = Depends(get_db),
    actor: Usuario = Depends(
        require_roles(
            RolUsuario.OPERADOR,
            accion=OPTIMIZAR_DENEGADO,
            detail="Solo el operador de logística puede ejecutar la optimización.",
        )
    ),
    fecha: date | None = Query(
        None,
        description="Jornada operativa (fecha) a optimizar. Por defecto, la más antigua con pedidos pendientes.",
    ),
) -> RouteOptimizationGeoJSON:
    """Corre el GA, guarda la solución y responde con el mapa y los KPIs."""
    from app.services.active_plan import lock_route_state
    await lock_route_state(session)
    depot = await _require_depot(session)
    vehicles = await _require_vehicles(session, depot.id)
    orders = await _require_pending_orders(session, operation_day=fecha)
    planning_day = min(_as_lima(order.ventana_inicio) for order in orders).date()
    # Una optimización inicial no puede sustituir silenciosamente entregas activas.
    # Los pedidos nuevos de una ruta en marcha entran por inserción/reoptimización.
    from app.services.active_plan import ACTIVE_STATES
    latest = select(func.max(SolucionRuta.id)).where(SolucionRuta.fecha_operacion == planning_day,
        SolucionRuta.estado.in_(ACTIVE_STATES)).scalar_subquery()
    active_count = await session.scalar(select(func.count()).select_from(RutaDetalle).join(Pedido).where(
        RutaDetalle.solucion_id == latest, Pedido.estado.in_((EstadoPedido.ASSIGNED, EstadoPedido.IN_TRANSIT))))
    if active_count:
        raise HTTPException(status_code=409, detail='Ya existe una ruta activa para esta jornada. Usa inserción/reoptimización para conservar sus entregas.')
    await ensure_jornada(session, planning_day)
    plate_config = await load_config(session)
    vehicles, plate_exclusions = filter_vehicles_for_planning(vehicles, planning_day, plate_config)
    if not vehicles:
        reason = (
            plate_exclusions[0].motivo
            if plate_exclusions
            else "No hay vehículos activos disponibles para la planificación."
        )
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=reason,
        )
    fleet_check = precheck_fleet_capacity(orders, vehicles)
    if get_settings().app_environment != "demo" and any(order.volumen_m3 is None for order in orders):
        raise HTTPException(status_code=409, detail="Completa el volumen de todos los pedidos antes de publicar una planificación.")
    if not fleet_check.feasible:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=fleet_check.as_detail(),
        )
    try:
        generations, population_size = resolve_ga_parameters(len(orders), len(vehicles))
        distance_adjuster, routing_cache = prepare_osrm_routing()
        solved = await run_optimizer_in_worker(
            solve_vrptw,
            orders,
            vehicles,
            depot,
            generations=generations,
            population_size=population_size,
            seed=get_settings().optimizer_seed,
            distance_adjuster=distance_adjuster,
            routing_cache=routing_cache,
            time_budget_seconds=optimization_time_budget_seconds(),
        )
    except OptimizerBusyError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=str(exc),
            headers={"Retry-After": "2"},
        ) from exc
    except TimeoutError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Se agotó el presupuesto configurado al preparar las distancias. Intenta nuevamente.",
            headers={"Retry-After": "2"},
        ) from exc
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc

    publication = validate_for_publication(
        solved,
        orders,
        vehicles,
        service_minutes=SERVICE_MINUTES,
    )
    if not publication.ok:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=publication.as_detail(),
        )

    solution = _persist_solution(
        session,
        depot,
        orders,
        vehicles,
        solved,
        publication=publication,
        plate_exclusions=plate_exclusions,
        plate_rule_active=regla_aplicable(plate_config),
    )
    from app.services.active_plan import activate_snapshot
    await activate_snapshot(session, solution)
    await record(
        session,
        correo=actor.correo,
        accion=OPTIMIZAR_RUTAS,
        detalle=f"Solución {solution.codigo}.",
        usuario=actor,
    )
    await session.commit()
    geojson = OptimizedRouteResponse.from_solution(solution).geojson
    unassigned_codes = [
        order.codigo_pedido
        for order in orders
        if order.id in solved.unassigned_order_ids
    ]
    return RouteOptimizationGeoJSON(
        features=geojson.features,
        metadata=_metadata(
            solution,
            solved,
            len(orders),
            unassigned_codes=unassigned_codes,
            plate_exclusions=plate_exclusions,
            plate_rule_active=regla_aplicable(plate_config),
        ),
    )


@router.post(
    "/soluciones/{solution_id}/recalcular-etas",
    response_model=OptimizedRouteResponse,
    tags=["optimizacion"],
    summary="Recalcular ETA sobre la secuencia publicada",
    responses={
        401: {"description": "No hay sesión."},
        403: {"description": "El rol no puede recalcular."},
        404: {"description": "Solución inexistente."},
    },
)
async def recalculate_route_etas(
    solution_id: int,
    session: AsyncSession = Depends(get_db),
    _: Usuario = Depends(
        require_roles(
            RolUsuario.OPERADOR,
            accion=OPTIMIZAR_DENEGADO,
            detail="Solo el operador puede recalcular ETAs.",
        )
    ),
) -> OptimizedRouteResponse:
    """RF-009 feliz: misma secuencia, nuevos tiempos; no altera entregas completadas."""
    try:
        solution = await recalculate_solution_etas(session, solution_id)
    except OptimizerBusyError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=str(exc),
            headers={"Retry-After": "2"},
        ) from exc
    except TimeoutError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Se agotó el presupuesto al preparar las distancias de ruta. Intenta nuevamente.",
            headers={"Retry-After": "2"},
        ) from exc
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc
    # El recálculo de ETA no pasa por la política de publicación de un plan nuevo.
    # No conservar una acreditación anterior sobre tiempos que acaban de cambiar.
    solution.metadatos_ga = {**(solution.metadatos_ga or {}), PUBLICATION_VEHICLE_IDS: []}
    await session.commit()
    loaded = await session.scalar(
        select(SolucionRuta)
        .where(SolucionRuta.id == solution.id)
        .options(
            selectinload(SolucionRuta.detalles).selectinload(RutaDetalle.vehiculo),
            selectinload(SolucionRuta.detalles).selectinload(RutaDetalle.pedido),
        )
    )
    assert loaded is not None
    return OptimizedRouteResponse.from_solution(loaded)


def register_exception_handlers(app: FastAPI) -> None:
    """Traduce validaciones a HTTP 400 y oculta los errores no previstos."""

    @app.exception_handler(RequestValidationError)
    async def invalid_request(request: Request, exc: RequestValidationError) -> JSONResponse:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={
                "detail": "La solicitud no es válida.",
                "errors": [_public_error(error) for error in exc.errors()],
            },
        )

    @app.exception_handler(IntegrityError)
    async def integrity_conflict(request: Request, exc: IntegrityError) -> JSONResponse:
        logger.info("Conflicto de integridad en %s", request.url.path)
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={"detail": "El registro entra en conflicto con datos ya guardados."},
        )

    @app.exception_handler(Exception)
    async def unexpected(request: Request, exc: Exception) -> JSONResponse:
        if isinstance(exc, HTTPException):
            raise exc
        logger.exception("Error no controlado en %s", request.url.path)
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={"detail": "Error interno al procesar la solicitud."},
        )


async def _require_depot(session: AsyncSession) -> Deposito:
    depot = await session.scalar(select(Deposito).order_by(Deposito.id).limit(1))
    if depot is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No hay un depósito configurado.",
        )
    return depot


async def _require_vehicles(session: AsyncSession, depot_id: int) -> list[Vehiculo]:
    result = await session.scalars(
        select(Vehiculo)
        .where(
            Vehiculo.estado_operativo == EstadoOperativoVehiculo.ACTIVO,
            Vehiculo.deposito_id == depot_id,
        )
        .order_by(Vehiculo.id)
    )
    vehicles = list(result.all())
    if get_settings().app_environment != "demo":
        from app.models.operations import AsignacionConductor
        assigned = set(await session.scalars(select(AsignacionConductor.vehiculo_id).join(Usuario,
            Usuario.id == AsignacionConductor.usuario_id).where(AsignacionConductor.activa.is_(True),
                Usuario.activo.is_(True), Usuario.rol == RolUsuario.CONDUCTOR)))
        vehicles = [vehicle for vehicle in vehicles if vehicle.id in assigned and vehicle.activo]
    if not vehicles:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No hay vehículos activos en el depósito.",
        )
    return vehicles


_CLOSED_ORDERS = {EstadoPedido.DELIVERED, EstadoPedido.CANCELLED, EstadoPedido.INCIDENT}


def _open_stop(detail: RutaDetalle) -> bool:
    """Una parada de depósito sigue. Un pedido cerrado ya no se dibuja ni se reparte."""
    if detail.pedido is None:
        return True
    return detail.pedido.estado not in _CLOSED_ORDERS


async def _fleet_groups(session: AsyncSession, *, operation_day: date | None = None, include_completed: bool = False) -> list[list[RutaDetalle]]:
    """Última secuencia útil de cada vehículo, de la solución más reciente que aún la tenga."""
    query = select(SolucionRuta)
    if operation_day is not None:
        query = query.where(SolucionRuta.fecha_operacion == operation_day)
    solutions = list(
        (
            await session.scalars(
                query
                .options(
                    selectinload(SolucionRuta.detalles).selectinload(RutaDetalle.vehiculo),
                    selectinload(SolucionRuta.detalles).selectinload(RutaDetalle.pedido),
                )
                .order_by(SolucionRuta.id.desc())
            )
        ).all()
    )
    chosen: dict[int, list[RutaDetalle]] = {}
    from app.services.active_plan import latest_snapshots
    for solution in sorted(latest_snapshots(solutions), key=lambda plan: plan.id, reverse=True):
        grouped: dict[int, list[RutaDetalle]] = {}
        for detail in solution.detalles:
            detail.solucion = solution
            grouped.setdefault(detail.vehiculo_id, []).append(detail)
        for vehicle_id, details in grouped.items():
            if vehicle_id in chosen:
                continue
            usable = [detail for detail in details if _open_stop(detail) or
                (include_completed and detail.pedido is not None and detail.pedido.estado == EstadoPedido.DELIVERED)]
            if any(detail.tipo_parada == TipoParada.DELIVERY for detail in usable):
                chosen[vehicle_id] = sorted(usable, key=lambda item: item.secuencia)
    return list(chosen.values())


async def retain_other_vehicles(session: AsyncSession, new_solution: SolucionRuta, vehicle_id: int) -> None:
    """Copia al resto de la flota dentro del recálculo para que el mapa no pierda sus pedidos."""
    await session.flush()
    previous = await session.scalar(
        select(SolucionRuta)
        .where(SolucionRuta.id != new_solution.id)
        .where(SolucionRuta.fecha_operacion == new_solution.fecha_operacion)
        .options(selectinload(SolucionRuta.detalles).selectinload(RutaDetalle.pedido))
        .order_by(SolucionRuta.id.desc())
        .limit(1)
    )
    if previous is None:
        return
    extra_km = 0.0
    extra_min = 0.0
    validated = set((new_solution.metadatos_ga or {}).get(PUBLICATION_VEHICLE_IDS, []))
    previous_validated = set((previous.metadatos_ga or {}).get(PUBLICATION_VEHICLE_IDS, []))
    for detail in previous.detalles:
        if detail.vehiculo_id == vehicle_id or not _open_stop(detail):
            continue
        longitude, latitude = geometry_to_geojson(detail.ubicacion)["coordinates"][:2]
        session.add(
            RutaDetalle(
                solucion_id=new_solution.id,
                vehiculo_id=detail.vehiculo_id,
                pedido_id=detail.pedido_id,
                secuencia=detail.secuencia,
                tipo_parada=detail.tipo_parada,
                ubicacion=point_wkt(float(longitude), float(latitude)),
                altitud_msnm=detail.altitud_msnm,
                distancia_tramo_km=detail.distancia_tramo_km,
                desnivel_m=detail.desnivel_m,
                pendiente_pct=detail.pendiente_pct,
                tiempo_viaje_min=detail.tiempo_viaje_min,
                eta=detail.eta,
                estado_eta=detail.estado_eta,
                minutos_espera_ventana=detail.minutos_espera_ventana,
                minutos_tarde_ventana=detail.minutos_tarde_ventana,
                secuencia_entrega=detail.secuencia_entrega,
                modelo_distancia=detail.modelo_distancia,
                geometria_tramo=detail.geometria_tramo,
                co2_tramo_g=detail.co2_tramo_g,
            )
        )
        extra_km += detail.distancia_tramo_km
        extra_min += detail.tiempo_viaje_min
        if detail.vehiculo_id in previous_validated:
            validated.add(detail.vehiculo_id)
    new_solution.metadatos_ga = {**(new_solution.metadatos_ga or {}), PUBLICATION_VEHICLE_IDS: sorted(validated),
        'factores_vehiculos': {**(previous.metadatos_ga or {}).get('factores_vehiculos', {}),
            **(new_solution.metadatos_ga or {}).get('factores_vehiculos', {})},
        # Falta una referencia independiente por vehículo para conciliar el ahorro.
        'referencia_comparable': False if extra_km > 0 else (new_solution.metadatos_ga or {}).get('referencia_comparable', True),
    }
    new_solution.distancia_total_km += extra_km
    new_solution.duracion_total_min += extra_min
    new_solution.co2_estimado_kg += sum(detail.co2_tramo_g for detail in previous.detalles
        if detail.vehiculo_id != vehicle_id and _open_stop(detail)) / 1000.0
    new_solution.co2_referencia_kg = max(new_solution.co2_referencia_kg, previous.co2_referencia_kg)
    new_solution.co2_evitado_kg = max(new_solution.co2_evitado_kg, previous.co2_evitado_kg)
    new_solution.arboles_quinual_eq = max(new_solution.arboles_quinual_eq, previous.arboles_quinual_eq)


async def _require_pending_orders(
    session: AsyncSession,
    *,
    operation_day: date | None = None,
) -> list[Pedido]:
    pending_filters = (
        Pedido.estado == EstadoPedido.PENDING,
        Pedido.estado_ubicacion == EstadoUbicacion.GEOCODIFICADO,
        Pedido.ubicacion.isnot(None),
    )
    if operation_day is None:
        earliest = await session.scalar(select(func.min(Pedido.ventana_inicio)).where(*pending_filters))
        if earliest is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="No hay pedidos pendientes para optimizar.",
            )
        operation_day = _as_lima(earliest).date()
    day_start = datetime.combine(operation_day, time.min, tzinfo=LIMA)
    day_end = day_start + timedelta(days=1)
    result = await session.scalars(
        select(Pedido)
        .where(
            *pending_filters,
            Pedido.ventana_inicio >= day_start,
            Pedido.ventana_inicio < day_end,
        )
        .order_by(Pedido.ventana_inicio, Pedido.id)
    )
    orders = list(result.all())
    if not orders:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"No hay pedidos pendientes geocodificados para la jornada {operation_day.isoformat()}.",
        )
    from app.services.operating_area import points_in_operating_area
    coordinates = [geometry_to_geojson(order.ubicacion)["coordinates"] for order in orders]
    covered = await points_in_operating_area(session, [(point[0], point[1]) for point in coordinates])
    outside = [order.codigo_pedido for order, inside in zip(orders, covered) if not inside]
    if outside:
        raise HTTPException(status_code=409, detail=
            "Corrige las ubicaciones fuera del ámbito de Huancayo, El Tambo y Chilca antes de planificar: "
            + ", ".join(outside))
    return orders


def _persist_solution(
    session: AsyncSession,
    depot: Deposito,
    orders: list[Pedido],
    vehicles: list[Vehiculo],
    solved: RouteSolution,
    *,
    publication: PublicationValidation,
    plate_exclusions: list[ExclusionPlaca] | None = None,
    plate_rule_active: bool = False,
) -> SolucionRuta:
    if not publication.ok:
        raise PublicationRejected(publication.as_detail())
    avoided_kg = max(0.0, solved.co2_saved_kg)
    factor = get_settings().quinual_kg_co2_per_year
    operation_day = min(_as_lima(order.ventana_inicio) for order in orders).date()
    solution = SolucionRuta(
        codigo=_solution_code(operation_day),
        deposito_id=depot.id,
        fecha_operacion=operation_day,
        distancia_total_km=solved.distance_km,
        duracion_total_min=solved.duration_minutes,
        co2_estimado_kg=solved.co2_kg,
        co2_referencia_kg=solved.fifo_co2_kg,
        co2_evitado_kg=avoided_kg,
        arboles_quinual_eq=quinual_equivalent(avoided_kg),
        fitness=solved.fitness,
        estado=EstadoSolucion.COMPUTED,
        metadatos_ga={
            "advertencias": ["Volumen sin registrar: la capacidad volumétrica solo se verificó para los pedidos que declaran ese dato."] if any(order.volumen_m3 is None for order in orders) else [],
            **solved.metadata(),
            'factores_vehiculos': {str(vehicle.id): {
                'tipo_combustible': vehicle.tipo_combustible.value,
                'rendimiento_km_gal': vehicle.rendimiento_km_gal,
                'rendimiento_km_m3': getattr(vehicle, 'rendimiento_km_m3', None),
                'emision_base_co2_g_km': vehicle.emision_base_co2_g_km,
                'factor_penalizacion_pendiente': vehicle.factor_penalizacion_pendiente,
            } for vehicle in vehicles if vehicle.tipo_combustible is not None},
            'version_factores_energia': 'supuestos-pdf-legacy-v1',
            PUBLICATION_VEHICLE_IDS: [itinerary.vehicle_id for itinerary in solved.itineraries if itinerary.stops],
            "quinual_kg_co2_por_ano": factor,
            "jornada_max_min": get_settings().max_shift_minutes,
            "jornada_normativa_validada": get_settings().shift_limit_normative_validated,
            "restriccion_placa_aplicada": plate_rule_active,
            "exclusiones_placa": [
                {
                    "placa": item.placa,
                    "ultimo_digito": item.ultimo_digito,
                    "motivo": item.motivo,
                }
                for item in (plate_exclusions or [])
            ],
        },
    )
    session.add(solution)
    vehicles_by_id = {vehicle.id: vehicle for vehicle in vehicles}
    orders_by_id = {order.id: order for order in orders}
    for itinerary in solved.itineraries:
        previous: tuple[float, float] | None = None
        for stop in itinerary.stops:
            detail = _detail_from_stop(itinerary.vehicle_id, stop, previous)
            detail.vehiculo = vehicles_by_id[itinerary.vehicle_id]
            if stop.order_id is not None:
                order = orders_by_id[stop.order_id]
                from app.services.order_lifecycle import require_transition
                require_transition(order, EstadoPedido.ASSIGNED, allow_same=True)
                detail.pedido = order
                order.estado = EstadoPedido.ASSIGNED
            solution.detalles.append(detail)
            previous = (stop.longitude, stop.latitude)
    return solution


async def _latest_solution_for_order(session: AsyncSession, order_id: int) -> SolucionRuta | None:
    from app.services.active_plan import current_order_detail
    order = await session.get(Pedido, order_id)
    if order is None:
        return None
    detail = await current_order_detail(session, order)
    if detail is None:
        return None
    return await session.scalar(
        select(SolucionRuta)
        .where(SolucionRuta.id == detail.solucion_id)
        .options(
            selectinload(SolucionRuta.detalles).selectinload(RutaDetalle.vehiculo),
            selectinload(SolucionRuta.detalles).selectinload(RutaDetalle.pedido),
        )
        .order_by(SolucionRuta.id.desc())
        .limit(1)
    )


async def _enforce_vehicle_scope(
    session: AsyncSession,
    actor: Usuario,
    placa: str | None,
) -> str | None:
    if actor.rol != RolUsuario.CONDUCTOR:
        return placa
    vehicle = await assigned_vehicle(session, actor.id)
    if vehicle is None:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="No tienes un vehículo asignado para consultar rutas.",
        )
    if placa is not None and placa != vehicle.placa:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Solo puedes consultar la ruta de tu vehículo asignado.",
        )
    return vehicle.placa


def _public_tracking_read(order: Pedido, solution: SolucionRuta | None) -> PublicTrackingRead:
    full = _tracking_read(order, solution)
    return PublicTrackingRead(
        estado=full.estado,
        zona_entrega=delivery_zone_hint(order.direccion_referencia),
        lat_aprox=approximate_coordinate(full.lat),
        lon_aprox=approximate_coordinate(full.lon),
        ventana_inicio=full.ventana_inicio,
        ventana_fin=full.ventana_fin,
        eta=full.eta,
        paradas_previas=full.paradas_previas,
        co2_evitado_kg=full.co2_evitado_kg,
    )


def _tracking_read(order: Pedido, solution: SolucionRuta | None) -> TrackingRead:
    if order.ubicacion is None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"El pedido {order.codigo_pedido} aún no tiene ubicación geográfica.",
        )
    longitude, latitude = geometry_to_geojson(order.ubicacion)["coordinates"][:2]
    detail = None
    if solution is not None:
        detail = next(
            (
                item
                for item in solution.detalles
                if item.pedido_id == order.id and item.tipo_parada == TipoParada.DELIVERY
            ),
            None,
        )
    previous = 0
    avoided_kg = 0.0
    distance_km = 0.0
    co2_g = 0.0
    plate = None
    eta = None
    route_code = None
    if detail is not None and solution is not None:
        route_code = solution.codigo
        plate = detail.vehiculo.placa
        eta = detail.eta
        distance_km = detail.distancia_tramo_km
        co2_g = detail.co2_tramo_g
        previous = sum(
            1
            for item in solution.detalles
            if item.vehiculo_id == detail.vehiculo_id
            and item.tipo_parada == TipoParada.DELIVERY
            and item.secuencia < detail.secuencia
            and item.pedido is not None
            and item.pedido.estado not in {EstadoPedido.DELIVERED, EstadoPedido.CANCELLED}
        )
        delivery_km = sum(
            item.distancia_tramo_km
            for item in solution.detalles
            if item.tipo_parada == TipoParada.DELIVERY and item.distancia_tramo_km > 0
        )
        if delivery_km > 0:
            avoided_kg = solution.co2_evitado_kg * (distance_km / delivery_km)
    return TrackingRead(
        codigo_pedido=order.codigo_pedido,
        token_seguimiento=order.token_seguimiento,
        cliente_nombre=order.cliente_nombre,
        direccion_referencia=order.direccion_referencia,
        estado=order.estado,
        lat=float(latitude),
        lon=float(longitude),
        ventana_inicio=order.ventana_inicio,
        ventana_fin=order.ventana_fin,
        eta=eta,
        paradas_previas=previous,
        distancia_km=distance_km,
        co2_tramo_g=co2_g,
        co2_evitado_kg=avoided_kg,
        placa=plate,
        codigo_ruta=route_code,
    )


def _driver_stop(detail: RutaDetalle) -> DriverStopRead:
    order = detail.pedido
    longitude, latitude = geometry_to_geojson(detail.ubicacion)["coordinates"][:2]
    return DriverStopRead(
        secuencia=detail.secuencia,
        tipo_parada=detail.tipo_parada,
        vehiculo_id=detail.vehiculo_id,
        placa=detail.vehiculo.placa,
        codigo_pedido=order.codigo_pedido if order is not None else None,
        estado=order.estado if order is not None else None,
        volumen_m3=order.volumen_m3 if order is not None else None,
        cliente_nombre=order.cliente_nombre if order is not None else None,
        direccion_referencia=order.direccion_referencia if order is not None else None,
        peso_kg=order.peso_kg if order is not None else None,
        ventana_inicio=order.ventana_inicio if order is not None else None,
        ventana_fin=order.ventana_fin if order is not None else None,
        lat=float(latitude),
        lon=float(longitude),
        eta=detail.eta,
        estado_eta=EstadoEta(detail.estado_eta) if detail.estado_eta else None,
        minutos_espera_ventana=detail.minutos_espera_ventana,
        minutos_tarde_ventana=detail.minutos_tarde_ventana,
        secuencia_entrega=detail.secuencia_entrega,
        modelo_distancia=detail.modelo_distancia,
        co2_tramo_g=detail.co2_tramo_g,
    )


def _detail_from_stop(
    vehicle_id: int,
    stop: StopItinerary,
    previous: tuple[float, float] | None,
) -> RutaDetalle:
    line = None
    if stop.leg_coordinates and len(stop.leg_coordinates) >= 2:
        line = linestring_wkt(stop.leg_coordinates)
    elif previous is not None and stop.distance_km > 0:
        # Sin geometría OSRM: no persistir cuerda recta como si fuera calle.
        line = None
    distance_m = stop.distance_km * 1000.0
    slope = (stop.elevation_delta_m / distance_m) * 100.0 if distance_m > 0 else 0.0
    return RutaDetalle(
        vehiculo_id=vehicle_id,
        pedido_id=stop.order_id,
        secuencia=stop.sequence,
        tipo_parada=stop.stop_type,
        ubicacion=point_wkt(stop.longitude, stop.latitude),
        altitud_msnm=stop.altitude_m,
        distancia_tramo_km=stop.distance_km,
        desnivel_m=stop.elevation_delta_m,
        pendiente_pct=slope,
        tiempo_viaje_min=stop.travel_minutes,
        eta=stop.eta,
        estado_eta=stop.eta_estado.value,
        minutos_espera_ventana=stop.wait_minutes,
        minutos_tarde_ventana=stop.late_minutes,
        secuencia_entrega=stop.delivery_index,
        modelo_distancia=stop.distance_model.value,
        co2_tramo_g=stop.co2_grams,
        geometria_tramo=line,
    )


def _metadata(
    solution: SolucionRuta,
    solved: RouteSolution,
    order_count: int,
    *,
    unassigned_codes: list[str] | None = None,
    plate_exclusions: list[ExclusionPlaca] | None = None,
    plate_rule_active: bool = False,
) -> RouteOptimizationMetadata:
    used = sum(1 for itinerary in solved.itineraries if itinerary.stops)
    return RouteOptimizationMetadata(
        advertencias=list((solution.metadatos_ga or {}).get("advertencias", [])),
        id=solution.id,
        codigo=solution.codigo,
        fecha_operacion=solution.fecha_operacion,
        distancia_total_km=solution.distancia_total_km,
        duracion_total_min=solution.duracion_total_min,
        co2_estimado_kg=solution.co2_estimado_kg,
        co2_referencia_kg=solution.co2_referencia_kg,
        co2_evitado_kg=solution.co2_evitado_kg,
        arboles_quinual_eq=solution.arboles_quinual_eq,
        quinual_kg_co2_por_ano=get_settings().quinual_kg_co2_per_year,
        fitness=solution.fitness,
        estado=solution.estado,
        feasible=solved.feasible,
        pedidos=order_count,
        vehiculos_usados=used,
        restriccion_placa_aplicada=plate_rule_active,
        exclusiones_placa=[
            ExclusionPlacaMetadata(
                placa=item.placa,
                ultimo_digito=item.ultimo_digito,
                motivo=item.motivo,
            )
            for item in (plate_exclusions or [])
        ],
        linea_base_secuencial_km=solved.sequential_baseline_distance_km,
        linea_base_secuencial_co2_kg=solved.sequential_baseline_co2_kg,
        linea_base_fifo_co2_kg=solved.fifo_co2_kg,
        linea_base_fifo_km=solved.fifo_distance_km,
        ahorro_distancia_pct_vs_secuencial=solved.savings_distance_pct_vs_sequential,
        ahorro_co2_pct_vs_secuencial=solved.savings_co2_pct_vs_sequential,
        rn008_meta_distancia_cumplida=solved.rn008_distance_goal_met,
        rn008_meta_co2_cumplida=solved.rn008_co2_goal_met,
        pedidos_sin_asignar=list(unassigned_codes or []),
        solver_elapsed_seconds=solved.solver_elapsed_seconds,
        ga_elapsed_seconds=solved.ga_elapsed_seconds,
        optimizer_stop_reason=solved.stop_reason,
        jornada_max_min=get_settings().max_shift_minutes,
        jornada_normativa_validada=get_settings().shift_limit_normative_validated,
        geometria_vial_disponible=_solution_has_road_geometry(solution),
        nota_distancia=_distance_note_for_solution(solution),
    )


def _details_have_road_geometry(details: list[RutaDetalle]) -> bool:
    return bool(_road_coordinate_chains(sorted(details, key=lambda item: item.secuencia)))


def _solution_has_road_geometry(solution: SolucionRuta) -> bool:
    return _details_have_road_geometry(list(solution.detalles))


def _distance_note_for_fleet_map(road_geometry: bool) -> str:
    settings = get_settings()
    if (settings.osrm_base_url or "").strip():
        if road_geometry:
            return (
                "Distancias, ETAs y trazado del mapa usan la red vial OpenStreetMap vía OSRM "
                "(perfil driving, sin tráfico en vivo)."
            )
        return (
            "OSRM está configurado pero no devolvió geometría vial para esta corrida. "
            "El mapa muestra las paradas sin trazado entre ellas; revise OSRM_BASE_URL o la conectividad."
        )
    return (
        "Configure OSRM_BASE_URL para distancias y trazado sobre calles. "
        "Sin OSRM, el optimizador usa Haversine (cuerda geodésica), no longitud vial."
    )


def _distance_note_for_solution(solution: SolucionRuta) -> str:
    settings = get_settings()
    if (settings.osrm_base_url or "").strip():
        if _solution_has_road_geometry(solution):
            return (
                "Distancias, ETAs y trazado del mapa usan la red vial OpenStreetMap vía OSRM "
                "(perfil driving, sin tráfico en vivo)."
            )
        return (
            "OSRM está configurado pero no devolvió geometría vial para esta corrida. "
            "El mapa muestra las paradas sin trazado entre ellas; revise OSRM_BASE_URL o la conectividad."
        )
    return (
        "Configure OSRM_BASE_URL para distancias y trazado sobre calles. "
        "Sin OSRM, el optimizador usa Haversine (cuerda geodésica), no longitud vial."
    )


def _solution_code(operation_day: date) -> str:
    return f"SOL-{operation_day:%Y%m%d}-{uuid4().hex[:6].upper()}"


def _as_lima(value: datetime) -> datetime:
    if value.tzinfo is None:
        return value.replace(tzinfo=LIMA)
    return value.astimezone(LIMA)


def _public_error(error: dict) -> dict[str, object]:
    return {
        "loc": [str(part) for part in error.get("loc", [])],
        "msg": str(error.get("msg", "")),
        "type": str(error.get("type", "")),
    }
