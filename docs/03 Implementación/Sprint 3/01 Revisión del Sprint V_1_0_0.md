# Revisión del sprint

**Nombre del Proyecto:** EcoLogística Huancayo — Optimizador de Rutas Sostenibles para DistriRápido S.A.C.

**Líder del Proyecto:** Nikole Celeste Bastidas Vilca

**Versión documental:** V_1_1_1

**Fecha de consolidación:** 29 de noviembre de 2026

## Historias de Usuario completadas en este Sprint

Las historias tienen criterios técnicos comprobados; no se declara cierre bajo la Definition of Done global sin revisión por un par y staging aceptado. La consolidación incorpora la verificación posterior del incremento.

| Historia | Capacidad | Resultado técnico y límite |
|---|---|---|
| US-010 | Mapa interactivo | Rutas, filtros, agrupación de puntos y secuencias comprobados con API real. La cartografía depende de un proveedor externo. |
| US-011 | Detalle de parada | Cliente, dirección, ETA, ventana, peso, volumen y estado disponibles en mapa y tabla. |
| US-012 | Resiliencia cartográfica | Alternativa tabular operable mediante botones nativos; manejo de error y recuperación verificados. |
| US-013 | Indicadores operativos y ambientales | Filtros y cálculos contrastados con persistencia, incluidas unidades de GNV. No se mide consumo real de transporte. |
| US-014 | Comparación con línea base | Referencia comparable y ausencia de referencia tratadas explícitamente; ahorro negativo permitido. Sin ahorro de campo acreditado. |
| US-015 | Árboles equivalentes | Factor configurable y equivalencia referencial; no representa plantación ni compensación efectuada. |
| EN-004 | Conectividad limitada | Ruta y entrega con comprobante conservadas en IndexedDB; recarga offline, 503, sesión inválida, reautenticación y sincronización idempotente por reconexión WebSocket comprobadas en tres navegadores el 29/11/2026. |

## Demostración del trabajo completado

El recorrido técnico utiliza PostgreSQL/PostGIS aislado y clientes identificados de demostración: publicación de ruta, mapa/tabla y detalle, indicadores, reportes, comprobante y recuperación de conexión. El [informe Playwright del Sprint 4](../Sprint%204/03%20Analisis%20PlayWrigth%20V_1_0_0.md) registra resultados reproducibles del incremento consolidado. No se dispone de acta ni retroalimentación de stakeholders; el recorrido automatizado no sustituye esa reunión.

## Pendientes

Completar revisión por par, despliegue aceptado y demostración del equipo. Validar con datos operativos comparables las metas de distancia y emisiones y los factores ambientales. Completar revisión de accesibilidad con lector de pantalla y aplicar SUS a usuarios reales. Las evaluaciones específicas se presentan en los informes de calidad, OWASP y WCAG, conservando sus límites.

[← Volver al README principal](../../../README.md)
