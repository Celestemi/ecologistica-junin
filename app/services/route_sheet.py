"""Hoja de ruta por vehículo con datos del plan vigente."""

import io
from html import escape
from zoneinfo import ZoneInfo

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

from app.models.enums import TipoParada


def build_route_sheet(details, driver_name: str) -> bytes:
    stream = io.BytesIO()
    styles = getSampleStyleSheet()
    body = styles["BodyText"]
    cell = lambda value: Paragraph(escape(str(value)), body)
    first = details[0]
    def hour(value):
        return value.astimezone(ZoneInfo("America/Lima")).strftime("%H:%M") if value else "Sin datos"
    rows = [[cell(value) for value in ["Orden", "Pedido / cliente", "Dirección", "ETA / ventana", "Carga", "Conformidad"]]]
    for stop in details:
        order = stop.pedido
        if stop.tipo_parada != TipoParada.DELIVERY or order is None:
            continue
        rows.append([cell(stop.secuencia_entrega or stop.secuencia), cell(f"{order.codigo_pedido} / {order.cliente_nombre}"),
            cell(order.direccion_referencia), cell(f"{hour(stop.eta)} / {hour(order.ventana_inicio)}–{hour(order.ventana_fin)}"),
            cell(f"{order.peso_kg:g} kg; {order.volumen_m3 if order.volumen_m3 is not None else 'Sin volumen'} m³"), cell("Firma: __________________")])
    table = Table(rows, colWidths=[35, 140, 170, 120, 90, 180], repeatRows=1)
    table.setStyle(TableStyle([("BACKGROUND", (0,0),(-1,0), colors.HexColor("#dcfce7")),
        ("GRID", (0,0),(-1,-1), .4, colors.lightgrey), ("VALIGN", (0,0),(-1,-1), "TOP"),
        ("TOPPADDING", (0,0),(-1,-1), 8), ("BOTTOMPADDING", (0,0),(-1,-1), 8)]))
    plan = first.solucion
    story = [Paragraph("Hoja de ruta — EcoLogística Huancayo", styles["Title"]),
        cell(f"Jornada: {plan.fecha_operacion} · Vehículo: {first.vehiculo.placa} · Conductor: {driver_name}"),
        cell(f"Plan: {plan.codigo}. Origen y retorno: depósito asignado. Horarios de Lima."),
        cell("ETA y distancias estimadas; confirmar condiciones de tránsito antes del despacho."), Spacer(1, 16), table]
    SimpleDocTemplate(stream, pagesize=landscape(A4), leftMargin=25, rightMargin=25,
        topMargin=25, bottomMargin=25, title="Hoja de ruta", pageCompression=1).build(story)
    return stream.getvalue()
