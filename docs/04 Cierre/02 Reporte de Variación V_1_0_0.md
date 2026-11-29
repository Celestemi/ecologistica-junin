[Volver al README principal](../../README.md)


# Reporte de Variación (Variance Report)


**Proyecto:** EcoLogística Junín / Huancayo. **Periodo Reportado:** validación del 28/11/2026 **Fecha de Corte:** 28/11/2026 **Versión:** 1.1.0.


## 1. Variación de Cronograma

| Métrica / Aspecto | Detalle |
|---|---|
| Resultados Planificados | Acta: iteraciones terminan semanas 3/7/11/14; MVP y cierre con pruebas/documentación/sustentación. No se dispone de fechas/calendario detallado y baseline aprobada de dependencias. |
| Resultados Reales | Correcciones de autorización, integridad, privacidad y paginación, con pruebas técnicas ejecutadas; aceptación global, SLA representativo, datos económicos y cierre pendientes. No se imputa fecha real de cierre. |
| Variación Obtenida | No calculable en días con evidencia actual: faltan fechas planificadas/reales y calendario aplicable. Se identifica una diferencia de estado sin cuantificación temporal. |
| Causa Raíz | Restricción previa de infraestructura se resolvió; persisten brechas técnicas/aceptación y falta de trazabilidad temporal. El peso de cada causa sobre el plazo no está registrado. |
| Respuesta Planificada | Actualizar cronograma/aceptación con fechas reales, estimar capacidad y registrar cambios aprobados; corregir bloqueantes antes de ensayo final. Responsable/fecha por confirmar. |

## 2. Variación de Costo

| Métrica / Aspecto | Detalle |
|---|---|
| Resultados Planificados | Modelo estimado: USD 120.000 subtotal+USD 14.400 contingencia=USD 134.400; 3000 h asignadas. Acta mantiene referencias históricas pendientes de validación local. No se acredita BAC aprobado ni distribución por periodo. |
| Resultados Reales | No disponibles en los registros revisados: faltan horas ejecutadas, tarifas efectivas, facturas/devengos, AC por paquete/periodo y usos de reserva. |
| Variación Obtenida | No calculable con evidencia actual. No usar presupuesto como AC ni costo de combustible del producto como costo del desarrollo. |
| Causa Raíz | No existe soporte suficiente para atribuir variación de costo a horas/recursos. La ausencia de registro es una brecha de control, no evidencia de sobrecosto cero. |
| Respuesta Planificada | Conciliar presupuesto/aprobación, costos incurridos y periodos; conservar soportes/historia y rebaselining si fue aprobado. Registrar las horas efectivas con soporte. |

## 3. Variación de Calidad

| Métrica / Aspecto | Detalle |
|---|---|
| Resultados Planificados (Métricas/Criterios) | DoD: pruebas/cobertura≥80% backend/frontend,0 vulnerabilidades altas/críticas y deuda bloqueante tras análisis, revisión de par, staging automatizado y API actualizada. RF/RNF exigen además aceptación por flujo. |
| Resultados Reales (Defectos/Pruebas) | 229 pruebas backend aprobadas con PostGIS aislado y 99 frontend; 4 pruebas de Service Worker y 75 E2E en tres navegadores sin fallos. Backend: 89.21 % líneas, 73.76 % ramas y 85,94 % combinada; frontend: 82,66 % líneas y 73,88 % ramas. SonarQube: gate aprobado, 83,9 % global y 81,8 % código nuevo. Las pruebas técnicas no sustituyen aceptación del equipo. |
| Variación Obtenida | Frente al umbral 80 %: backend líneas +9,21 pp, combinado +5,94 pp; frontend líneas +2,66 pp. Las diferencias de alcance y denominador limitan la comparación entre mediciones. |
| Causa Raíz | El fallo anterior de historial era expectativa (1) frente al contrato paginado (1,21); corregido conservando mantenimiento/edición y agregando continuación sin duplicados. Los defectos de mayor prioridad requerían correcciones de autorización, estados finales y privacidad. |
| Respuesta Planificada | Mantener regresiones y gates explícitos (80 % combinado backend, 80 % líneas frontend); verificar campos/alcance pendientes, factores, entorno, revisión humana y aceptación. La aceptación global requiere completar estas condiciones. |
