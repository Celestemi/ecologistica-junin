# 02. Registro de Impedimentos — Sprint 2 V_1_0_0.md


**Nombre del Proyecto:** EcoLogística Huancayo — Optimizador de Rutas Sostenibles para DistriRápido S.A.C.

**Líder del Proyecto:** Nikole Celeste Bastidas Vilca (Project Manager)

**Ámbito:** Impedimentos **nuevos o reabiertos** con impacto en el cierre del Sprint 2 (2026-10-26). Los registros **IMP-001 a IMP-009** del Sprint 1 permanecen en [02_registro_de_impedimentos_v_1_0_1.md](../Sprint%201/02_registro_de_impedimentos_v_1_0_1.md) **sin modificación retrospectiva**.

---

| Impedimento # | Fecha de Registro | Descripción del Impedimento así como el Impacto en el Proyecto | Prioridad | Reportado por | Fecha tope de Resolución | Estado | Fecha de Resolución | Resolución/Comentarios |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **IMP-009** | 26/10/2026 | *(Heredado Sprint 1)* Brecha DoD: cobertura, Sonar, PR, staging. **Impacto Sprint 2:** las historias US-005…EN-001 no pueden declararse *Done* aunque el código esté escrito. | Alta | Verificación QA | 15/11/2026 | Parcialmente resuelto | — | Al 29/11/2026 están verificados localmente suites, cobertura y Sonar. Persisten revisión por par, Actions con los últimos cambios y staging aceptado; ver registro Sprint 1. |
| **IMP-004** | 02/09/2026 | *(Reapertura documental)* SLA RNF-001 sobre **OR-Tools** vs **GA actual**. **Impacto Sprint 2:** tiempo solver ≤ 45 s **cumple** en benchmark; criterio “solución válida” 150×15 **no** cumple de forma sistemática en dataset sintético. | Crítica | Verificación técnica | 30/11/2026 | Resuelto técnicamente en escenarios definidos | 29/11/2026 | Los tres escenarios sintéticos de 150 pedidos y 15 vehículos resultaron factibles, con 150 asignaciones únicas y validación previa a publicación: generación Linux de 3,8362–5,3258 s (límite 45 s) y reoptimización de 3,8243–5,4984 s (límite 30 s). Se midieron API ASGI, worker y PostGIS con cobertura habilitada, OSRM desactivado y distancia geodésica; no representan tráfico real ni latencia WebSocket con 150 pedidos. |
| **IMP-010** | 26/10/2026 | **Entorno PostGIS no disponible** en verificación local (Docker Desktop detenido; `ConnectionRefused` en `localhost:5433`). **Impacto:** 13 tests Sprint 2 y suite E2E (~58+ setups) no ejecutados; no hay evidencia de regresión Sprint 1 en la misma sesión. | Alta | Verificación QA | 10/11/2026 | Resuelto | 29/11/2026 | PostGIS aislado operativo; suite completa de 250 casos backend aprobada en Linux y Windows, y 87/87 E2E con API real. La fecha identifica la comprobación final posterior, no una ejecución de octubre. |
| **IMP-011** | 26/10/2026 | **Dos pruebas unitarias en rojo** en corrida focal: `test_precheck_volume_exact_and_over`, `test_infeasible_windows_not_marked_feasible`. **Impacto:** señal de calidad ambigua en CI si no se corrigen fixtures; no demuestra por sí solo fallo de producción (primer caso: escenario del test inconsistente). | Media | Verificación QA | 15/11/2026 | Resuelto | 29/11/2026 | Los casos de volumen exacto/exceso y ventanas imposibles pasan en la suite final de 250; fixtures coherentes y rechazo de publicación sin persistencia parcial. |
| **IMP-012** | 26/10/2026 | **Cobertura backend ~50 %** y frontend **sin medición** en verificación Sprint 2. **Impacto:** incumplimiento DoD §2.1; capa API (`routes.py`) con cobertura baja. | Alta | Verificación QA | 30/11/2026 | Resuelto localmente | 29/11/2026 | Cobertura backend combinada 87,68 % Linux y 87,38 % Windows; frontend líneas 83,36 %. Trazado thread/greenlet corrige la medición de SQLAlchemy async sin bajar el gate de 80 % ni excluir código productivo. |
| **IMP-013** | 26/10/2026 | **SonarQube / CodeQL no ejecutados** (job Sonar condicionado a `SONAR_ENABLED`; sin workflow CodeQL). **Impacto:** DoD §2.2 sin evidencia; no afirmar 0 vulnerabilidades críticas/altas. | Media | Verificación QA | 30/11/2026 | Resuelto localmente; ejecución remota pendiente | 29/11/2026 | Sonar gate OK, cero bugs, diez avisos contextuales abiertos (nueve PRNG y uno HTTP demo), dos regiones enfocables, cero hotspots. npm/pip sin vulnerabilidades conocidas; Bandit sin medias/altas. Los últimos cambios aún requieren pipeline remoto. |
| **IMP-005** | 03/09/2026 | *(Referencia)* RN-002 / RN-003 pendientes de validación normativa. **Impacto Sprint 2:** jornada 8 h se aplica en producto (US-008) aunque RN-003 siga marcada normativamente pendiente (decisión **D-04** del plan). | Media | PM / Legal | 12/09/2026 | Pendiente de Validación | — | Sin cambio; ver Sprint 1. |
| **IMP-006** | 04/09/2026 | *(Actualización de estado producto)* Geocodificación OSM imprecisa en periurbano. **Impacto Sprint 2:** US-005 mitiga con hitos, pin manual y `pendiente_validacion`; polígono distrital oficial (**D-05**) pendiente al corte histórico de octubre; ver resolución posterior en esta fila. | Alta | Data / Backend | 15/12/2026 | Mitigado técnicamente | 29/11/2026 | US-005 verificada: GeoJSON IGN/IDEP con fuente INEI para tres distritos en 4326; ST_Covers y bloqueo de puntos antiguos ajenos al ámbito. Precisión catastral y alcance legal no acreditados. |

---

| Referencia | Responsable propuesto | Acción | Fecha objetivo propuesta | Salida requerida |
|---|---|---|---|---|
| IMP-004 | Backend + QA | Benchmark con testigo y casos imposibles. | 25/11/2026 | Tiempo, factibilidad y fuente de matriz registrados. |
| IMP-010 | DevOps | Preparar PostGIS aislado y repetir integración. | 23/11/2026 | Reporte de ejecución, versión y limpieza. |
| IMP-011 | QA + Backend | Revisar fixtures y resultado esperado de ambos casos. | 24/11/2026 | Casos consistentes y resultado reproducible. |
| IMP-012 | QA | Medir cobertura con misma configuración por capa. | 25/11/2026 | Denominadores y gate explícitos; resolver brechas sin excluir código para mejorar cifra. |
| IMP-013 | DevOps + QA | Ejecutar análisis estático/SCA y revisión. | 25/11/2026 | Exportación fechada; hallazgos y decisión de tratamiento. |
| IMP-005/006 | PM + Backend | Mantener restricción normativa condicionada y validar coordenadas. | 20/11/2026 para preparar datos | Fuente registrada o parámetro desactivado; ubicación confirmada. |

Las fechas objetivo son propuestas históricas. Las resoluciones del 29/11/2026 se apoyan en la verificación posterior; no cambian los resultados del sprint al 26/10. IMP-005 continúa condicionado normativamente e IMP-009 requiere condiciones externas de aceptación.


## Observaciones sobre la Gestión de Impedimentos (Sprint 2)

1. **IMP-010** bloqueó históricamente los criterios API/PostGIS; la verificación posterior del 29/11/2026 resolvió ese bloqueo.
2. **IMP-004** debe leerse junto con **EN-001**: cumplir el reloj no sustituye “solución válida” ni publicación sin pasar US-008.
3. Las resoluciones posteriores se contrastan con el [análisis Playwright del Sprint 4](../Sprint%204/03%20Analisis%20PlayWrigth%20V_1_0_0.md) y el [informe de calidad](../Sprint%203/03%20Calidad%20de%20c%C3%B3digo%20V_1_0_0.md).

---


[← Volver al README](../../../README.md) · [Informe Sprint 2](01_informe_de_estado_del_proyecto_v_1_0_0.md)
