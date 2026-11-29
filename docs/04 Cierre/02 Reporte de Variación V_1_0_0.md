[Volver al README principal](../../README.md)


# Reporte de Variación (Variance Report)


**Proyecto:** EcoLogística Junín / Huancayo. **Periodo Reportado:** validación del 29/11/2026 **Fecha de Corte:** 29/11/2026 **Versión:** 1.1.1.


## 1. Variación de Cronograma

| Métrica / Aspecto | Detalle |
|---|---|
| Resultados Planificados | Acta: iteraciones terminan semanas 3/7/11/14; MVP y cierre con pruebas/documentación/sustentación. No se dispone de fechas/calendario detallado y baseline aprobada de dependencias. |
| Resultados Reales | Correcciones de autorización, integridad, privacidad y paginación, con pruebas técnicas ejecutadas; tres escenarios sintéticos 150 × 15 factibles y recuperación/persistencia verificadas al 29/11/2026; aceptación global, pipeline remoto con los últimos cambios, TLS/secretos, lector manual, datos económicos y cierre pendientes. No se imputa fecha real de cierre. |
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
| Resultados Reales (Defectos/Pruebas) | 250 casos backend aprobados tanto en Linux/Python 3.11.18 como en Windows/Python 3.14.8 (la misma suite, no 500 casos distintos); 101 frontend, 4 Service Worker y 87/87 E2E (29 por Chromium, Firefox y WebKit), sin fallos ni omisiones. Backend Linux: 90,77 % líneas, 75,87 % ramas y 87,68 % combinada; Windows: 90,46 % líneas, 76,01 % ramas y 87,38 % combinada. Frontend: 83,36 % líneas y 74,32 % ramas. SonarQube: gate aprobado, 85,2 % global y 87,0 % código nuevo. Las pruebas técnicas no sustituyen la aceptación del equipo. |
| Variación Obtenida | Frente al umbral 80 %: backend Linux líneas +10,77 pp y combinada +7,68 pp; Windows líneas +10,46 pp y combinada +7,38 pp; frontend líneas +3,36 pp. Las diferencias de alcance y denominador limitan la comparación entre mediciones. |
| Causa Raíz | El fallo anterior de historial era expectativa (1) frente al contrato paginado (1,21); corregido conservando mantenimiento/edición y agregando continuación sin duplicados. Los defectos de mayor prioridad requerían correcciones de autorización, estados finales y privacidad. El trazado incompleto de greenlet omitía líneas tras consultas SQLAlchemy en Linux: se corrigió la configuración sin bajar umbrales ni excluir código. Se verificaron también importación espacial por lote, recuperación de cola y estabilidad visual. |
| Respuesta Planificada | Mantener regresiones y gates explícitos (80 % combinado backend, 80 % líneas frontend); verificar campos/alcance pendientes, factores, entorno, revisión humana y aceptación. La aceptación global requiere completar estas condiciones. |
