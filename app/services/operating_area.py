"""Validación del ámbito Huancayo, El Tambo y Chilca con PostGIS (RF-005)."""

from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path

from geoalchemy2.elements import WKTElement
from shapely.geometry import mapping, shape
from shapely.geometry.base import BaseGeometry
from sqlalchemy import select, text
from sqlalchemy.ext.asyncio import AsyncConnection, AsyncSession
from sqlalchemy.orm import load_only

from app.core.config import get_settings
from app.models.operations import AreaOperacion

_BUNDLED = Path(__file__).resolve().parent.parent / "data" / "operating_area_districts.geojson"
_DEFAULT_LABEL = (
    "Límites distritales referenciales INEI/IGN: Huancayo, El Tambo y Chilca. "
    "UBIGEO 120101, 120114, 120107; WGS84."
)


def operating_area_geojson_path() -> Path:
    configured = (get_settings().operating_area_geojson_path or "").strip()
    if configured:
        return Path(configured)
    return _BUNDLED


@lru_cache
def _load_multipolygon_wkt(path: Path) -> tuple[str, str]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    geometries: list[BaseGeometry] = []
    if payload.get("type") == "FeatureCollection":
        for feature in payload.get("features", []):
            geometries.append(shape(feature["geometry"]))
    elif payload.get("type") == "Feature":
        geometries.append(shape(payload["geometry"]))
    else:
        geometries.append(shape(payload))
    if not geometries:
        raise ValueError(f"El GeoJSON de ámbito operativo está vacío: {path}")
    for geometry in geometries:
        if geometry.geom_type not in {"Polygon", "MultiPolygon"} or geometry.is_empty or not geometry.is_valid:
            raise ValueError("El ámbito operativo requiere polígonos válidos y no vacíos.")
        west, south, east, north = geometry.bounds
        if not (-180 <= west <= east <= 180 and -90 <= south <= north <= 90):
            raise ValueError("El ámbito operativo requiere coordenadas WGS84 en grados.")
    merged = geometries[0]
    for item in geometries[1:]:
        merged = merged.union(item)
    if merged.geom_type == "Polygon":
        merged = shape({"type": "MultiPolygon", "coordinates": [mapping(merged)["coordinates"]]})
    wkt = merged.wkt
    label = _DEFAULT_LABEL
    if path != _BUNDLED:
        label = f"Ámbito cargado desde {path.name}."
    return wkt, label


def operating_area_wkt_element() -> WKTElement:
    wkt, _ = _load_multipolygon_wkt(operating_area_geojson_path())
    return WKTElement(wkt, srid=get_settings().storage_srid)


async def ensure_operating_area(session: AsyncSession) -> None:
    """Conserva ámbitos personalizados y sustituye solo el antiguo sobre provisional."""
    existing = await session.scalar(select(AreaOperacion).options(load_only(AreaOperacion.id, AreaOperacion.etiqueta))
        .order_by(AreaOperacion.id).limit(1))
    if existing is not None and not existing.etiqueta.startswith("Sobre operativo provisional"):
        return
    wkt, label = _load_multipolygon_wkt(operating_area_geojson_path())
    if existing is not None:
        existing.etiqueta = label
        existing.geom = WKTElement(wkt, srid=get_settings().storage_srid)
        await session.flush()
        return
    session.add(
        AreaOperacion(
            id=1,
            etiqueta=label,
            geom=WKTElement(wkt, srid=get_settings().storage_srid),
        )
    )
    await session.flush()


async def point_in_operating_area(session: AsyncSession, lon: float, lat: float) -> bool:
    """Incluye el borde exterior del ámbito configurado (ST_Covers)."""
    return (await points_in_operating_area(session, [(lon, lat)]))[0]


async def points_in_operating_area(session: AsyncSession, points: list[tuple[float, float]]) -> list[bool]:
    """Valida un lote con una consulta PostGIS, conservando el orden de entrada."""
    if not points:
        return []
    await ensure_operating_area(session)
    result = await session.scalars(text(
        "SELECT EXISTS (SELECT 1 FROM area_operacion a WHERE "
        "ST_Covers(a.geom, ST_SetSRID(ST_MakePoint(p.lon,p.lat), :srid))) "
        "FROM unnest(CAST(:lons AS double precision[]), CAST(:lats AS double precision[])) "
        "WITH ORDINALITY AS p(lon,lat,n) ORDER BY p.n"
    ), {"lons": [p[0] for p in points], "lats": [p[1] for p in points], "srid": get_settings().storage_srid})
    return [bool(value) for value in result]


async def ensure_operating_area_on_connection(connection: AsyncConnection) -> None:
    row = (await connection.execute(text("SELECT id,etiqueta FROM area_operacion ORDER BY id LIMIT 1"))).first()
    if row is not None and not row.etiqueta.startswith("Sobre operativo provisional"):
        return
    wkt, label = _load_multipolygon_wkt(operating_area_geojson_path())
    srid = get_settings().storage_srid
    if row is not None:
        await connection.execute(text("UPDATE area_operacion SET etiqueta=:label, geom=ST_SetSRID(ST_GeomFromText(:wkt),:srid) WHERE id=:id"),
            {"label":label,"wkt":wkt,"srid":srid,"id":row.id})
        return
    await connection.execute(
        text(
            "INSERT INTO area_operacion (id, etiqueta, geom) "
            "VALUES (1, :label, ST_SetSRID(ST_GeomFromText(:wkt), :srid))"
        ),
        {"label": label, "wkt": wkt, "srid": srid},
    )
