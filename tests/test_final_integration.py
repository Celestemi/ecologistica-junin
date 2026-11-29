"""Regresiones de permisos, comprobantes, exportación y averías con PostGIS real."""

import base64
import io
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

import pytest
from PIL import Image
from sqlalchemy import select

from app.core.database import async_session_factory
from app.models.domain import Pedido, RutaDetalle, SolucionRuta, Vehiculo
from app.models.operations import AsignacionConductor, ComprobanteEntrega
from app.services.delivery_proof import decode_proof
from tests.helpers import login_headers
from tests.test_post_audit_security import reassigned_case


def png():
    buffer = io.BytesIO()
    Image.new("RGB", (2, 2), "white").save(buffer, format="PNG")
    return "data:image/png;base64," + base64.b64encode(buffer.getvalue()).decode()


def test_proof_rejects_active_content_corruption_and_oversize():
    assert decode_proof(png())[0] == "image/png"
    for value in ("data:image/svg+xml;base64,PHN2Zz4=", "data:image/png;base64,bm90LWFuLWltYWdl", "file:///tmp/a"):
        with pytest.raises(ValueError):
            decode_proof(value)
    with pytest.raises(ValueError):
        decode_proof("data:image/png;base64," + base64.b64encode(b"a" * (2 * 1024 * 1024 + 1)).decode())


def test_gnv_is_not_counted_as_liquid_gallons():
    from app.services.energy_accounting import estimate_energy, vehicle_factors
    from types import SimpleNamespace
    gas = SimpleNamespace(id=1, tipo_combustible="gnv", rendimiento_km_m3=10, rendimiento_km_gal=1)
    fuel, efficiency = vehicle_factors(SimpleNamespace(metadatos_ga={}), gas)
    result = estimate_energy(fuel, 50, 13750, efficiency)
    assert result.cubic_meters == 5 and result.gallons is None and result.kwh is None


async def test_swagger_uses_a_response_nonce_without_relaxing_business_csp(client):
    docs = await client.get("/docs")
    assert docs.status_code == 200
    policy = docs.headers["content-security-policy"]
    nonce = policy.split("'nonce-")[1].split("'")[0]
    assert f'nonce="{nonce}"' in docs.text
    health = await client.get("/health")
    assert health.headers["content-security-policy"] == "default-src 'none'; frame-ancestors 'none'"


def test_public_security_rejects_http_origins_and_weak_password_cost():
    from app.core.config import Settings
    from app.core.security_boot import validate_security_settings
    values = dict(_env_file=None, app_environment="production", secret_key="x" * 40,
        allow_demo_accounts=False, cors_origins="https://ecologistica.example.test", auth_bcrypt_rounds=12)
    validate_security_settings(Settings(**values))
    with pytest.raises(RuntimeError, match="CORS_ORIGINS"):
        validate_security_settings(Settings(**{**values, "cors_origins": "http://public.example.test"}))
    with pytest.raises(RuntimeError, match="AUTH_BCRYPT_ROUNDS"):
        validate_security_settings(Settings(**{**values, "auth_bcrypt_rounds": 4}))


async def test_https_health_probe_and_demo_visibility(client, monkeypatch):
    import app.main as main
    from app.core.config import get_settings
    settings = get_settings()
    monkeypatch.setattr(settings, "force_https", True)
    assert (await client.get("/health")).status_code == 200
    assert (await client.get("/api/v1/sistema/configuracion")).status_code == 308
    config = await client.get("/api/v1/sistema/configuracion", headers={"X-Forwarded-Proto": "https"})
    assert config.json()["cuentas_demo"] is True
    monkeypatch.setattr(main.settings, "allow_demo_accounts", False)
    assert (await client.get("/api/v1/sistema/configuracion", headers={"X-Forwarded-Proto": "https"})).json()["cuentas_demo"] is False


async def test_public_planning_requires_volume_and_assigned_drivers(client, monkeypatch):
    from app.core.config import get_settings
    from app.api.v1.routes import _require_vehicles
    auth = await login_headers(client, "operador@distrirapido.pe", "Operador.2026")
    monkeypatch.setattr(get_settings(), "app_environment", "production")
    async with async_session_factory() as session:
        assert [vehicle.id for vehicle in await _require_vehicles(session, 1)] == [1]
    refused = await client.post("/api/v1/optimizar-rutas?fecha=2026-10-06", headers=auth)
    assert refused.status_code == 409 and "volumen" in refused.json()["detail"]


async def test_filtered_reports_have_energy_units_and_private_proof(reassigned_case):
    from app.models.domain import Vehiculo
    case = reassigned_case
    async with async_session_factory() as session:
        assignment = await session.get(AsignacionConductor, case.assignment_id)
        assignment.vehiculo_id = case.new_vehicle
        plate = (await session.get(Vehiculo, case.new_vehicle)).placa
        await session.commit()
    now = datetime.now(ZoneInfo("America/Lima"))
    delivered = await case.client.post(f"/api/v1/pedidos/{case.code}/entrega", headers=case.headers,
        json={"operation_id": "filtered-proof-00001", "delivered_at": now.isoformat(), "comprobante_data_url": png()})
    assert delivered.status_code == 200, delivered.text
    proof = await case.client.get(f"/api/v1/pedidos/{case.code}/comprobante", headers=case.headers)
    assert proof.status_code == 200 and proof.content == decode_proof(png())[1]
    assert (await case.client.get(f"/api/v1/pedidos/{case.code}/comprobante")).status_code == 401
    manager = await login_headers(case.client, "gerente@distrirapido.pe", "Gerente.2026")
    params = {"fecha_inicio": "2026-10-01", "fecha_fin": str(now.date()), "placa": plate}
    csv = await case.client.get("/api/v1/reportes/sostenibilidad/csv", headers=manager, params=params)
    assert csv.status_code == 200 and "consumo_estimado_m3" in csv.text and case.code in csv.text
    pdf = await case.client.get("/api/v1/reportes/sostenibilidad/pdf", headers=manager, params=params)
    assert pdf.status_code == 200 and pdf.content.startswith(b"%PDF-")
    params["placa"] = "NO-EXISTE"
    assert (await case.client.get("/api/v1/reportes/sostenibilidad/csv", headers=manager, params=params)).status_code == 404


async def test_driver_fleet_scope_and_assignment_permissions(client):
    admin = await login_headers(client, "admin@distrirapido.pe", "Admin.2026")
    auditor = await login_headers(client, "auditor@distrirapido.pe", "Auditor.2026")
    driver = await login_headers(client, "conductor@distrirapido.pe", "Conductor.2026")
    staff = (await client.get("/api/v1/conductores", headers=admin)).json()
    identifier = staff[0]["id"]
    assert (await client.patch(f"/api/v1/conductores/{identifier}/vehiculo", headers=auditor, json={"vehiculo_id": 2})).status_code == 403
    saved = await client.patch(f"/api/v1/conductores/{identifier}/vehiculo", headers=admin, json={"vehiculo_id": 2})
    assert saved.status_code == 200, saved.text
    fleet = await client.get("/api/v1/vehiculos?todos=true", headers=driver)
    assert [vehicle["id"] for vehicle in fleet.json()] == [2]
    assert (await client.get("/api/v1/rutas/activas?placa=W4U-158", headers=driver)).status_code == 403


async def test_accounts_revoke_changed_profiles_and_reject_duplicates(client):
    admin = await login_headers(client, "admin@distrirapido.pe", "Admin.2026")
    body = {"nombre": "Cuenta de prueba", "correo": "regresion-final@example.test", "clave": "CuentaDePrueba.2026", "rol": "operador"}
    created = await client.post("/api/v1/usuarios", headers=admin, json=body)
    assert created.status_code == 201, created.text
    assert "clave_hash" not in created.text
    assert (await client.post("/api/v1/usuarios", headers=admin, json=body)).status_code == 409
    token = await login_headers(client, body["correo"], body["clave"])
    assert (await client.patch(f"/api/v1/usuarios/{created.json()['id']}", headers=admin, json={"activo": False})).status_code == 200
    assert (await client.get("/api/v1/auth/yo", headers=token)).status_code == 401


async def test_delivery_proof_is_durable_and_retry_does_not_duplicate(reassigned_case):
    case = reassigned_case
    async with async_session_factory() as session:
        assignment = await session.get(AsignacionConductor, case.assignment_id)
        assignment.vehiculo_id = case.new_vehicle
        await session.commit()
    payload = {"operation_id": "proof-regression-00001", "delivered_at": datetime.now(ZoneInfo("America/Lima")).isoformat(), "comprobante_data_url": png()}
    for _ in range(2):
        response = await case.client.post(f"/api/v1/pedidos/{case.code}/entrega", headers=case.headers, json=payload)
        assert response.status_code == 200, response.text
    async with async_session_factory() as session:
        proof = await session.get(ComprobanteEntrega, case.order_id)
        assert proof and proof.media_type == "image/png" and proof.usuario_id == case.actor_id
        assert proof.contenido == decode_proof(payload["comprobante_data_url"])[1]


@pytest.mark.parametrize("environment", ["demo", "production"])
@pytest.mark.parametrize("after_deadline", [False, True])
async def test_breakdown_reassigns_only_pending_and_preserves_deliveries(client, monkeypatch, environment, after_deadline):
    from app.api.v1 import incidents
    auth = await login_headers(client, "operador@distrirapido.pe", "Operador.2026")
    day = datetime.now(ZoneInfo("America/Lima")).date()
    class ScenarioClock(datetime):
        @classmethod
        def now(cls, tz=None):
            instant=datetime.combine(day,datetime.min.time(),ZoneInfo("America/Lima"))
            instant=instant+timedelta(days=1) if after_deadline else instant.replace(hour=8)
            return instant.astimezone(tz)
    monkeypatch.setattr(incidents,"datetime",ScenarioClock)
    rows = "codigo,cliente,direccion,peso_kg,volumen_m3,hora_inicio,hora_fin,lat,lon,altitud\n" + "\n".join(
        f"BREAK-{i},Cliente avería,El Tambo,10,0.1,00:00,23:59,-12.052,-75.212,3250" for i in range(3))
    imported = await client.post(f"/api/v1/jornadas/{day}/importar", headers=auth, json={"csv": rows})
    assert imported.status_code == 200
    async with async_session_factory() as session:
        orders = list(await session.scalars(select(Pedido).where(Pedido.codigo_pedido.like("BREAK-%")).order_by(Pedido.id)))
        for order in orders:
            order.vehiculo_asignado_id = 1
        await session.commit()
    planned = await client.post(f"/api/v1/optimizar-rutas?fecha={day}", headers=auth)
    assert planned.status_code == 201, planned.text
    driver = await login_headers(client, "conductor@distrirapido.pe", "Conductor.2026")
    delivered = await client.post("/api/v1/pedidos/BREAK-0/entrega", headers=driver,
        json={"operation_id": "breakdown-delivered-01", "delivered_at": datetime.now(ZoneInfo("America/Lima")).isoformat()})
    assert delivered.status_code == 200, delivered.text
    if environment == "production":
        from app.core.config import get_settings
        monkeypatch.setattr(get_settings(), "app_environment", environment)
        async with async_session_factory() as session:
            assignment = await session.scalar(select(AsignacionConductor).where(AsignacionConductor.activa.is_(True)))
            assignment.vehiculo_id = 2
            await session.commit()
    response = await client.post("/api/v1/incidentes/averia", headers=auth, json={"vehiculo_id": 1, "fecha": str(day), "motivo": "Avería de demostración"})
    if after_deadline:
        assert response.status_code == 409 and "redistribución factible" in response.json()["detail"]["mensaje"]
        async with async_session_factory() as session:
            assert (await session.get(Pedido, delivered.json()["id"])).estado.value == "delivered"
            assert (await session.get(Vehiculo,1)).estado_operativo.value == "mantenimiento"
        return
    assert response.status_code == 200, response.text
    assert response.json()["pedidos_reasignados"] == 2
    assert response.json()["entregas_conservadas"] == 1
    async with async_session_factory() as session:
        plan = await session.get(SolucionRuta, response.json()["plan_id"])
        stops = list(await session.scalars(select(RutaDetalle).where(RutaDetalle.solucion_id == plan.id, RutaDetalle.pedido_id.isnot(None))))
        assert len(stops) == len({stop.pedido_id for stop in stops}) == 3
        if environment == "production":
            assert {stop.vehiculo_id for stop in stops if stop.pedido_id != delivered.json()["id"]} == {2}
        assert (await session.get(Pedido, delivered.json()["id"])).estado.value == "delivered"
        assert (await session.get(Vehiculo, 1)).estado_operativo.value == "mantenimiento"
