[Volver al README principal](../../README.md)


# Reporte Final del Proyecto (Final Project Report)

**Proyecto:** EcoLogística Junín / Huancayo. **Fecha de corte:** 29/11/2026. **Fecha de cierre:** no registrada. **Versión:** 1.1.1.

## 1. Descripción General del Proyecto

Plataforma web de rutas sostenibles para el caso académico DistriRápido S.A.C., con flota/pedidos, GA para VRPTW/Green VRP, mapa/tabla, conductor, indicadores y PDF.

## 2. Resumen de Desempeño

### 2.1 Alcance (Predictivo y Adaptativo)

- **Objetivos y criterios de éxito:** acta busca≥15% reducción de distancia frente a secuencia,≥10% CO₂ mensual,≥90% ventanas y MVP≥70% de los siete agrupadores del acta (RF-01…07, trazados como MRF-01…07); de acuerdo con el acta de constitución. Predictivo: arquitectura/requisitos/hitos y presupuesto; adaptativo: historias e incrementos con DoD.
- **Evidencia de cumplimiento:** Se verificaron correcciones de autorización, integridad, privacidad e historial, además de publicación de rutas en un entorno de prueba. Los tres escenarios sintéticos de 150 pedidos y 15 vehículos resultaron factibles, con 150 asignaciones únicas y validación previa a publicación: generación Linux de 3,8362–5,3258 s (límite 45 s) y reoptimización de 3,8243–5,4984 s (límite 30 s). Se midieron API ASGI, worker y PostGIS con cobertura habilitada, OSRM desactivado y distancia geodésica; no representan tráfico real ni latencia WebSocket con 150 pedidos. Se verificaron además flota, pedidos, seguimiento, reportes, permisos, migraciones y recuperación offline/expiración. Faltan validación operativa y aceptación integral.
- **Variaciones, causas y su impacto:** el alcance funcional descrito tiene comprobaciones locales; los criterios originales que exigen TLS público, staging, revisión por par y aceptación no se acreditan con las pruebas locales. EN-002 usa worker propio y no demuestra el contrato Celery/Redis con ID de tarea HTTP en menos de un segundo. Cambios de alcance/exenciones aprobadas no disponibles. El crecimiento de código no constituye aprobación de rebaselining.

### 2.2 Calidad

- **Requisitos y criterios de aceptación:** DoD histórica≥80% por capa, análisis sin vulnerabilidades altas/críticas/deuda bloqueante, PR por par, staging automatizado, API actualizada y RF/RNF aceptados.
- **Resultados de verificación y validación:** 250 casos backend aprobados tanto en Linux/Python 3.11.18 como en Windows/Python 3.14.8 (la misma suite, no 500 casos distintos); 101 frontend, 4 Service Worker y 87/87 E2E (29 por Chromium, Firefox y WebKit), sin fallos ni omisiones. Backend Linux: 90,77 % líneas, 75,87 % ramas y 87,68 % combinada; Windows: 90,46 % líneas, 76,01 % ramas y 87,38 % combinada. Frontend: 83,36 % líneas y 74,32 % ramas. SonarQube: gate aprobado, 85,2 % global y 87,0 % código nuevo. Las pruebas técnicas no sustituyen la aceptación del equipo. axe no detectó violaciones en los estados evaluados; teclado, árbol accesible y reflow equivalente 200/400 % se comprobaron en tres navegadores; faltan lector manual, infraestructura pública y aceptación humana. npm/pip sin vulnerabilidades conocidas y Bandit sin medias/altas. Permanecen abiertos diez avisos Sonar de seguridad contextuales y dos regiones enfocables. Se observaron 600,0064 s, con 960 sondas a ocho endpoints de negocio cada cinco segundos, 160 solicitudes de carga con concurrencia ocho y ocho precondiciones: 1 128 solicitudes, cero errores y máximo de 115,2933 ms. El 100 % corresponde solo a esta muestra local, sin extrapolación diaria o anual. Lighthouse: medianas Performance 97–100 y Accessibility 100 por pantalla, con una corrida dashboard de 96 por contraste 2,45:1 en la nota geodésica de la vista alternativa, pendiente de corrección; ingreso LCP 810 ms.
- **Requisitos eximidos o variaciones:** no disponibles en registros revisados como exenciones aprobadas. Mantener pendientes explícitos; no excluirlos para obtener un porcentaje favorable.

### 2.3 Cronograma

| Hito / Entrega | Enfoque | Fecha Planificada | Fecha Real | Variación / Impacto |
|---|---|---|---|---|
| Cierre de Inicio / Iteración 1 | Predictivo con preparación adaptativa | Acta: semanas 2/3; fecha calendario aprobada no disponible | No disponible como aceptación real | No calculable en días; artefactos presentes no prueban aprobación. |
| Flota/pedidos/GA — Iteración 2 | Adaptativo | Semana 7; calendario detallado no disponible | No disponible como cierre aceptado | Flota/pedidos/GA verificados posteriormente al 29/11/2026; DoD externa pendiente. |
| Mapa/KPI/tráfico — Iteración 3 | Adaptativo | Semana 11; calendario detallado no disponible | No disponible como aceptación integral | Mapa, KPIs y alternativa tabular verificados posteriormente; el proveedor OSRM no aporta tráfico en vivo. |
| Optimización avanzada/aceptación/documentación — Iteración 4 | Híbrido | Semana 14; fecha final confirmada no disponible | No disponible; verificación final local ejecutada 29/11/2026 | Cierre bloqueado; el corte de pruebas no es fecha de cierre del proyecto. |

### 2.4 Costo

- **Presupuesto aprobado (y rango de tolerancia):** no disponible como aprobación vigente. Modelo estimado USD 134.400 y 3000 h; acta conserva referencia pendiente de validación local; tolerancia no documentada.
- **Costo final real del proyecto:** no disponible: faltan horas ejecutadas, devengos/soportes/AC y conciliación de obligaciones.
- **Análisis de variaciones e impacto:** no calculable. [EVM](03%20Reporte%20de%20An%C3%A1lisis%20de%20Valor%20Ganado%20-%20EVM%20V_1_0_0.md) presenta las fórmulas y los datos requeridos. Costos logísticos de combustible no son AC del desarrollo.

## 3. Resumen de Riesgos, Incidentes e Impedimentos

| ID / Descripción | Tipo (Riesgo/Incidente/Impedimento) | Impacto Real | Respuesta Aplicada |
|---|---|---|---|
| IMP-010 / entorno de prueba antes no disponible | Impedimento histórico |14 casos B-08 no se habían ejecutado en la validación anterior |Se habilitó un entorno PostGIS aislado y aprobaron los 14 casos. |
| Historial y paginación | Incidente resuelto | Riesgo de perder registros al avanzar por el historial | Cursores y edición verificados; 101 pruebas frontend aprobadas. Reservas de espacio reducen saltos visuales y estados de carga evitan falsos vacíos. |
| Autorización e integridad | Defectos resueltos | Riesgo de acceso o cambio fuera del ámbito del usuario | Permisos, revocación, concurrencia y privacidad comprobados; no se reporta explotación sobre datos reales. |
| Factibilidad y SLA | Riesgo operativo | Dependencia de geografía, carga y calidad de datos | Los tres escenarios sintéticos de 150 pedidos y 15 vehículos resultaron factibles, con 150 asignaciones únicas y validación previa a publicación: generación Linux de 3,8362–5,3258 s (límite 45 s) y reoptimización de 3,8243–5,4984 s (límite 30 s). Se midieron API ASGI, worker y PostGIS con cobertura habilitada, OSRM desactivado y distancia geodésica; no representan tráfico real ni latencia WebSocket con 150 pedidos. |
| DEF-14 / registros económicos y aceptación ausentes | Impedimento de gestión |EVM y cierre administrativo no acreditables |Campos no disponibles explícitos; solicitar soportes/aprobación. |

El 29/11/2026 se verificaron desde base vacía 13 migraciones idempotentes y coincidencia de las 15 tablas de dominio. Tras reiniciar API/frontend permanecieron 11 pedidos, un plan y un comprobante con huellas idénticas; otra entrega se sincronizó automáticamente en 3 697,7072 ms desde el inicio del arranque, sin duplicidad. El ámbito predeterminado utiliza polígonos distritales referenciales de Huancayo (120101), Chilca (120107) y El Tambo (120114), obtenidos de la capa institucional IGN/IDEP con fuente INEI, en WGS84/SRID 4326. PostGIS aplica ST_Covers, incluidos los bordes. La procedencia institucional no acredita demarcación legal ni restricciones municipales de circulación. La corrección thread/greenlet resolvió el trazado de cobertura async; la base temporal no se reinició ni destruyó. Las pruebas no acreditan recuperación de un volumen perdido.

El registro RIE-001 a RIE-010 complementa los riesgos e incidentes resumidos. 

## 4. Evaluación del Éxito y Cierre

- **Satisfacción de los interesados (Stakeholders):** no disponible; faltan encuesta/escala/muestra/fecha y aceptación real. La matriz de interesados no es satisfacción medida.
- **Satisfacción y reconocimiento del equipo:** no disponibles como medición/reunión real; no inferir por resultados de tests o retrospectivas genéricas.
- **Transición operativa y cierre administrativo:** pendientes de aprobación. Se prepararon guía de instalación, recorrido de demostración y comandos reproducibles; falta validación por tercero, receptor/soporte, obligaciones económicas y acta real.
