"""Contratos HTTP de hojas de ruta y administración de cuentas/asignaciones."""

import base64
import re
from types import SimpleNamespace
import zlib

import pytest

from app.models.enums import TipoParada
from app.services.route_sheet import build_route_sheet
from tests.helpers import login_headers


def pdf_text(content):
    blocks=[]
    for stream in re.findall(rb"stream\r?\n(.*?)endstream",content,re.S):
        try: blocks.append(zlib.decompress(base64.a85decode(stream.strip(),adobe=True)).decode("latin1"))
        except (ValueError,zlib.error): continue
    return " ".join(re.findall(r"\(((?:\\.|[^\\)])*)\)", "\n".join(blocks)))


@pytest.fixture
async def sheet_case(client):
    operator=await login_headers(client,"operador@distrirapido.pe","Operador.2026")
    driver=await login_headers(client,"conductor@distrirapido.pe","Conductor.2026")
    day="2026-11-27"
    rows="codigo,cliente,direccion,peso_kg,volumen_m3,hora_inicio,hora_fin,lat,lon\n"+"\n".join(
        f"SHEET-{i},Cliente de hoja {i},Punto sintético,10,0.1,08:00,18:00,{lat},{lon}"
        for i,(lat,lon) in enumerate([(-12.038,-75.216),(-12.06513,-75.20486),(-12.087,-75.205)]))
    imported=await client.post(f"/api/v1/jornadas/{day}/importar",headers=operator,json={"csv":rows})
    assert imported.json()["aceptados"]==3
    for row in imported.json()["filas"]:
        assigned=await client.patch(f"/api/v1/pedidos/{row['pedido_id']}/vehiculo",headers=operator,json={"vehiculo_asignado_id":1})
        assert assigned.status_code==200
    plan=await client.post(f"/api/v1/optimizar-rutas?fecha={day}",headers=operator)
    assert plan.status_code==201,plan.text
    return client,operator,driver,day


async def test_route_sheet_contains_vehicle_driver_orders_and_conformity(sheet_case):
    client,operator,driver,day=sheet_case
    for auth in [operator,driver,await login_headers(client,"auditor@distrirapido.pe","Auditor.2026")]:
        response=await client.get("/api/v1/rutas/hoja/pdf",headers=auth,params={"fecha":day,"placa":"W4U-158"})
        assert response.status_code==200 and response.headers["content-type"]=="application/pdf"
        assert "attachment" in response.headers["content-disposition"]
        assert response.content.startswith(b"%PDF-") and response.content.rstrip().endswith(b"%%EOF")
        text=pdf_text(response.content)
        assert "W4U-158" in text and "Pedro" in text and "Firma:" in text
        assert all(f"SHEET-{i}" in text for i in range(3))


async def test_route_sheet_rejects_foreign_vehicle_missing_plan_and_unassigned_driver(sheet_case):
    client,operator,driver,day=sheet_case
    endpoint="/api/v1/rutas/hoja/pdf"
    assert (await client.get(endpoint,params={"fecha":day,"placa":"W4U-158"})).status_code==401
    assert (await client.get(endpoint,headers=driver,params={"fecha":day,"placa":"E7M-304"})).status_code==403
    assert (await client.get(endpoint,headers=operator,params={"fecha":day,"placa":"NO-EXISTE"})).status_code==404
    account=(await client.get("/api/v1/conductores",headers=operator)).json()[0]
    assert (await client.patch(f"/api/v1/conductores/{account['id']}/vehiculo",headers=operator,json={"vehiculo_id":None})).status_code==200
    assert (await client.get(endpoint,headers=operator,params={"fecha":day,"placa":"W4U-158"})).status_code==409


def test_route_sheet_prints_missing_eta_and_volume_explicitly():
    plan=SimpleNamespace(fecha_operacion="2026-11-27",codigo="PLAN-PRUEBA")
    vehicle=SimpleNamespace(placa="QA-001")
    depot=SimpleNamespace(tipo_parada=TipoParada.DEPOT_START,pedido=None,solucion=plan,vehiculo=vehicle)
    order=SimpleNamespace(codigo_pedido="NO-ETA",cliente_nombre="Cliente de prueba",direccion_referencia="Punto",
        peso_kg=10,volumen_m3=None,ventana_inicio=None,ventana_fin=None)
    stop=SimpleNamespace(tipo_parada=TipoParada.DELIVERY,pedido=order,secuencia_entrega=None,secuencia=1,eta=None)
    text=pdf_text(build_route_sheet([depot,stop],"Conductor de prueba"))
    assert "Sin datos" in text and "Sin volumen" in text and "NO-ETA" in text


async def test_account_listing_self_protection_and_missing_account(client):
    admin=await login_headers(client,"admin@distrirapido.pe","Admin.2026")
    auditor=await login_headers(client,"auditor@distrirapido.pe","Auditor.2026")
    operator=await login_headers(client,"operador@distrirapido.pe","Operador.2026")
    own=(await client.get("/api/v1/auth/yo",headers=admin)).json()
    for auth in [admin,auditor]:
        response=await client.get("/api/v1/usuarios",headers=auth)
        assert response.status_code==200 and "clave_hash" not in response.text
    assert (await client.get("/api/v1/usuarios",headers=operator)).status_code==403
    assert (await client.patch(f"/api/v1/usuarios/{own['id']}",headers=admin,json={"rol":"conductor"})).status_code==409
    assert (await client.patch(f"/api/v1/usuarios/{own['id']}",headers=admin,json={"activo":False})).status_code==409
    assert (await client.patch("/api/v1/usuarios/999999",headers=admin,json={"activo":False})).status_code==404


async def test_password_and_role_changes_revoke_old_session_and_assignment(client):
    admin=await login_headers(client,"admin@distrirapido.pe","Admin.2026")
    before=await login_headers(client,"conductor@distrirapido.pe","Conductor.2026")
    driver=(await client.get("/api/v1/conductores",headers=admin)).json()[0]
    endpoint=f"/api/v1/usuarios/{driver['id']}"
    assert (await client.patch(endpoint,headers=admin,json={"clave":"á"*40})).status_code==400
    saved=await client.patch(endpoint,headers=admin,json={"rol":"gerente","clave":"CambioSeguro.2026"})
    assert saved.status_code==200 and "clave_hash" not in saved.text
    assert (await client.get("/api/v1/auth/yo",headers=before)).status_code==401
    new=await login_headers(client,"conductor@distrirapido.pe","CambioSeguro.2026")
    assert (await client.get("/api/v1/auth/yo",headers=new)).json()["rol"]=="gerente"
    assert not any(row["id"]==driver["id"] for row in (await client.get("/api/v1/conductores",headers=admin)).json())


async def test_driver_assignment_rejects_busy_unavailable_and_non_driver_accounts(client):
    admin=await login_headers(client,"admin@distrirapido.pe","Admin.2026")
    created=await client.post("/api/v1/usuarios",headers=admin,json={"nombre":"Otro conductor de prueba",
        "correo":"otro-conductor@example.test","clave":"ConductorPrueba.2026","rol":"conductor"})
    assert created.status_code==201
    endpoint=f"/api/v1/conductores/{created.json()['id']}/vehiculo"
    assert (await client.patch(endpoint,headers=admin,json={"vehiculo_id":1})).status_code==409
    assert (await client.patch(endpoint,headers=admin,json={"vehiculo_id":999999})).status_code==400
    assert (await client.patch("/api/v1/conductores/999999/vehiculo",headers=admin,json={"vehiculo_id":2})).status_code==400
    assert (await client.patch("/api/v1/flota/2",headers=admin,json={"estado_operativo":"mantenimiento","motivo":"Mantenimiento de prueba"})).status_code==200
    assert (await client.patch(endpoint,headers=admin,json={"vehiculo_id":2})).status_code==400
