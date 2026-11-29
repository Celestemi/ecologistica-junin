[Volver al README principal](../../README.md)


# Reporte Final del Proyecto (Final Project Report)

**Proyecto:** EcoLogística Junín / Huancayo. **Fecha de corte:** 28/11/2026. **Fecha de cierre:** no registrada. **Versión:** 1.1.0.

## 1. Descripción General del Proyecto

Plataforma web de rutas sostenibles para el caso académico DistriRápido S.A.C., con flota/pedidos, GA para VRPTW/Green VRP, mapa/tabla, conductor, indicadores y PDF.

## 2. Resumen de Desempeño

### 2.1 Alcance (Predictivo y Adaptativo)

- **Objetivos y criterios de éxito:** acta busca≥15% reducción de distancia frente a secuencia,≥10% CO₂ mensual,≥90% ventanas y MVP≥70% RF-01…07; de acuerdo con el acta de constitución. Predictivo: arquitectura/requisitos/hitos y presupuesto; adaptativo: historias e incrementos con DoD.
- **Evidencia de cumplimiento:** Se verificaron correcciones de autorización, integridad, privacidad e historial, además de publicación de rutas en un entorno de prueba. El escenario sintético de 150 pedidos y 15 vehículos produjo una solución factible; faltan validación operativa y aceptación integral.
- **Variaciones, causas y su impacto:** hay implementación parcial y desalineación documental de Done; faltan módulos/condiciones y evidencia real de aceptación. Cambios de alcance/exenciones aprobadas no disponibles. El crecimiento de código no constituye aprobación de rebaselining.

### 2.2 Calidad

- **Requisitos y criterios de aceptación:** DoD histórica≥80% por capa, análisis sin vulnerabilidades altas/críticas/deuda bloqueante, PR por par, staging automatizado, API actualizada y RF/RNF aceptados.
- **Resultados de verificación y validación:** 229 pruebas backend aprobadas con PostGIS aislado y 99 frontend; 4 pruebas de Service Worker y 75 E2E en tres navegadores sin fallos. Backend: 89.21 % líneas, 73.76 % ramas y 85,94 % combinada; frontend: 82,66 % líneas y 73,88 % ramas. SonarQube: gate aprobado, 83,9 % global y 81,8 % código nuevo. Las pruebas técnicas no sustituyen aceptación del equipo. axe no detectó violaciones en los estados evaluados; faltan lector de pantalla, infraestructura pública y aceptación humana.
- **Requisitos eximidos o variaciones:** no disponibles en registros revisados como exenciones aprobadas. Mantener pendientes explícitos; no excluirlos para obtener un porcentaje favorable.

### 2.3 Cronograma

| Hito / Entrega | Enfoque | Fecha Planificada | Fecha Real | Variación / Impacto |
|---|---|---|---|---|
| Cierre de Inicio / Iteración 1 | Predictivo con preparación adaptativa | Acta: semanas 2/3; fecha calendario aprobada no disponible | No disponible como aceptación real | No calculable en días; artefactos presentes no prueban aprobación. |
| Flota/pedidos/GA — Iteración 2 | Adaptativo | Semana 7; calendario detallado no disponible | No disponible como cierre aceptado | Persisten brechas de datos/DoD. |
| Mapa/KPI/tráfico — Iteración 3 | Adaptativo | Semana 11; calendario detallado no disponible | No disponible como aceptación integral | Las fuentes presentan diferencias sobre el cumplimiento; se requiere conciliación. |
| Optimización avanzada/aceptación/documentación — Iteración 4 | Híbrido | Semana 14; fecha final confirmada no disponible | No disponible; validación de casos ejecutada 17/11/2026 | Cierre bloqueado; el corte de pruebas no es fecha de cierre del proyecto. |

### 2.4 Costo

- **Presupuesto aprobado (y rango de tolerancia):** no disponible como aprobación vigente. Modelo estimado USD 134.400 y 3000 h; acta conserva referencia pendiente de validación local; tolerancia no documentada.
- **Costo final real del proyecto:** no disponible: faltan horas ejecutadas, devengos/soportes/AC y conciliación de obligaciones.
- **Análisis de variaciones e impacto:** no calculable. [EVM](03%20Reporte%20de%20An%C3%A1lisis%20de%20Valor%20Ganado%20-%20EVM%20V_1_0_0.md) presenta las fórmulas y los datos requeridos. Costos logísticos de combustible no son AC del desarrollo.

## 3. Resumen de Riesgos, Incidentes e Impedimentos

| ID / Descripción | Tipo (Riesgo/Incidente/Impedimento) | Impacto Real | Respuesta Aplicada |
|---|---|---|---|
| IMP-010 / entorno de prueba antes no disponible | Impedimento histórico |14 casos B-08 no se habían ejecutado en la validación anterior |Se habilitó un entorno PostGIS aislado y aprobaron los 14 casos. |
| Historial y paginación | Incidente resuelto | Riesgo de perder registros al avanzar por el historial | Cursores y edición verificados; 99 pruebas frontend aprobadas. |
| Autorización e integridad | Defectos resueltos | Riesgo de acceso o cambio fuera del ámbito del usuario | Permisos, revocación, concurrencia y privacidad comprobados; no se reporta explotación sobre datos reales. |
| Factibilidad y SLA | Riesgo operativo | Dependencia de geografía, carga y calidad de datos | Escenario sintético de 150 únicos factibles en 0.4461 s; pipeline dinámico 0.1536 s, sin OSRM. No demuestra rendimiento universal. |
| DEF-14 / registros económicos y aceptación ausentes | Impedimento de gestión |EVM y cierre administrativo no acreditables |Campos no disponibles explícitos; solicitar soportes/aprobación. |

El registro RIE-001 a RIE-010 complementa los riesgos e incidentes resumidos. 

## 4. Evaluación del Éxito y Cierre

- **Satisfacción de los interesados (Stakeholders):** no disponible; faltan encuesta/escala/muestra/fecha y aceptación real. La matriz de interesados no es satisfacción medida.
- **Satisfacción y reconocimiento del equipo:** no disponibles como medición/reunión real; no inferir por resultados de tests o retrospectivas genéricas.
- **Transición operativa y cierre administrativo:** pendientes de aprobación. Se prepararon guía de instalación, recorrido de demostración y comandos reproducibles; falta validación por tercero, receptor/soporte, obligaciones económicas y acta real.
