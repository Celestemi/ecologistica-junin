"""Ámbito distrital referencial, actualización no destructiva y validación masiva."""

import json

import pytest
from shapely.geometry import shape
from sqlalchemy import event, select, text

from app.core.database import async_session_factory, engine
from app.models.operations import AreaOperacion
from app.services.operating_area import (
    _BUNDLED, _load_multipolygon_wkt, ensure_operating_area,
    point_in_operating_area, points_in_operating_area,
    ensure_operating_area_on_connection,
)


def test_bundled_districts_have_institutional_source_and_wgs84():
    data = json.loads(_BUNDLED.read_text(encoding="utf-8"))
    assert {f["properties"]["UBIGEO"] for f in data["features"]} == {"120101", "120107", "120114"}
    assert data["properties"]["srid"] == 4326 and "idep.gob.pe" in data["properties"]["source_url"]
    for feature in data["features"]:
        assert shape(feature["geometry"]).is_valid


@pytest.mark.parametrize("geometry", [
    {"type":"Point","coordinates":[-75.2,-12.05]},
    {"type":"Polygon","coordinates":[[[0,0],[1,1],[1,0],[0,1],[0,0]]]},
    {"type":"Polygon","coordinates":[[[1000,0],[1001,0],[1001,1],[1000,0]]]},
])
def test_configured_area_rejects_invalid_geometry(tmp_path, geometry):
    target = tmp_path / "invalid.geojson"
    target.write_text(json.dumps(geometry),encoding="utf-8")
    with pytest.raises(ValueError):
        _load_multipolygon_wkt(target)


async def test_district_points_and_neighbour_are_distinguished(client):
    # El Tambo, Huancayo, Chilca; Pilcomayo está dentro del antiguo rectángulo.
    points = [(-75.216,-12.038),(-75.20486,-12.06513),(-75.205,-12.087),(-75.25,-12.065)]
    async with async_session_factory() as session:
        assert await points_in_operating_area(session, points) == [True,True,True,False]
        feature = json.loads(_BUNDLED.read_text(encoding="utf-8"))["features"][0]
        boundary = shape(feature["geometry"]).exterior.coords[0]
        assert await point_in_operating_area(session, *boundary)


async def test_only_legacy_provisional_area_is_replaced(client):
    async with async_session_factory() as session:
        area = await session.scalar(select(AreaOperacion))
        area.etiqueta = "Sobre operativo provisional (desarrollo)."
        await session.flush()
        await ensure_operating_area(session)
        assert "INEI/IGN" in area.etiqueta
        area.etiqueta = "Ámbito personalizado validado"
        before = str(area.geom)
        await ensure_operating_area(session)
        assert area.etiqueta == "Ámbito personalizado validado" and str(area.geom) == before


async def test_150_imported_points_use_one_spatial_query(client):
    from tests.helpers import login_headers
    headers = await login_headers(client,"operador@distrirapido.pe","Operador.2026")
    statements=[]
    def capture(conn,cursor,statement,params,context,many):
        if "ST_Covers" in statement: statements.append(statement)
    event.listen(engine.sync_engine,"before_cursor_execute",capture)
    try:
        rows="codigo,cliente,direccion,peso_kg,volumen_m3,hora_inicio,hora_fin,lat,lon\n"+"\n".join(
            f"BULK-{i:03},Cliente de prueba,Huancayo,8,0.1,08:00,18:00,-12.06513,-75.20486" for i in range(150))
        response=await client.post("/api/v1/jornadas/2026-11-27/importar",headers=headers,json={"csv":rows})
        assert response.status_code == 200 and response.json()["aceptados"] == 150
        assert all(row["pedido_id"] for row in response.json()["filas"])
        assert len(statements) == 1
    finally:
        event.remove(engine.sync_engine,"before_cursor_execute",capture)


async def test_startup_upgrades_only_provisional_geometry_without_changing_orders(client):
    async with engine.begin() as conn:
        before=await conn.scalar(text("SELECT count(*) FROM pedidos"))
        await conn.execute(text("UPDATE area_operacion SET etiqueta='Sobre operativo provisional (desarrollo).', "
            "geom=ST_Multi(ST_MakeEnvelope(-75.265,-12.115,-75.165,-12.015,4326))"))
        await ensure_operating_area_on_connection(conn)
        await ensure_operating_area_on_connection(conn)
        assert await conn.scalar(text("SELECT count(*) FROM pedidos")) == before
        assert not await conn.scalar(text("SELECT ST_Covers(geom,ST_SetSRID(ST_Point(-75.25,-12.065),4326)) FROM area_operacion"))
        assert "INEI/IGN" in await conn.scalar(text("SELECT etiqueta FROM area_operacion"))


async def test_legacy_point_outside_new_districts_requires_correction_before_planning(client):
    from tests.helpers import login_headers
    async with engine.begin() as conn:
        await conn.execute(text("UPDATE pedidos SET ubicacion=ST_SetSRID(ST_Point(-75.25,-12.065),4326) WHERE codigo_pedido='PED-001'"))
    auth=await login_headers(client,"operador@distrirapido.pe","Operador.2026")
    response=await client.post("/api/v1/optimizar-rutas?fecha=2026-10-06",headers=auth)
    assert response.status_code==409 and "PED-001" in response.json()["detail"]
    async with engine.connect() as conn:
        assert await conn.scalar(text("SELECT count(*) FROM pedidos"))==5
        assert await conn.scalar(text("SELECT count(*) FROM soluciones_ruta"))==0
