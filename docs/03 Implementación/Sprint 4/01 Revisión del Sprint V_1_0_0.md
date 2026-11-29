# Revisión del sprint

**Nombre del Proyecto:** EcoLogística Huancayo  
**Líder del Proyecto:** Nikole Celeste Bastidas Vilca  
**Versión:** 1.0.0  
**Fecha:** 28/11/2026

## Historias de Usuario completadas en este Sprint

Ninguna historia se declara cerrada bajo la Definition of Done global: todavía se requieren revisión por un par y despliegue verificado en staging. Los criterios técnicos del incremento se relacionan con las siguientes historias del backlog:

| Historia | Requisito | Comportamiento del incremento |
|---|---|---|
| US-016 | RF-016 | Hoja PDF por vehículo y jornada, conductor asignado, secuencia, datos de entrega y espacio para conformidad. |
| US-017 | RF-017 | Exportación CSV de entregas con versión del plan y factores. |
| US-018 | RF-018 | Incidentes por WebSocket y redistribución de pendientes ante avería; conservación de entregas completadas e historial. |
| EN-003 | RNF-003 | Autorización en API, revocación de sesiones, aislamiento del conductor y validación de comprobantes privados. |
| EN-004 | RNF-004 | Registro local de entrega y comprobante, recarga sin conexión y sincronización idempotente. |
| EN-005 | RNF-005 | Navegación por teclado, controles principales de 48 px y agrupación de puntos cercanos. |

La autenticación, asignación de conductor y confirmación de entrega son capacidades transversales; se trazan con RNF-003, RF-008 y la historia HU-04 del documento de usuarios, sin renumerar los RF existentes.

## Demostración del trabajo completado

El recorrido técnico utiliza datos identificados de demostración y PostgreSQL/PostGIS aislado: ingreso, flota, importación CSV/Excel, planificación, mapa y tabla, entrega con comprobante, desconexión, sincronización, avería, reasignación y reportes. La evidencia reproducible corresponde a la suite `e2e/logistics.spec.ts` y a los resultados descritos en el [análisis Playwright](03%20Analisis%20PlayWrigth%20V_1_0_0.md).

No se dispone de acta de demostración ante stakeholders ni de retroalimentación aprobada. La ejecución técnica no sustituye la Sprint Review del equipo.

## Pendientes

- Revisión por un par mediante Pull Request y validación de la Definition of Done.
- Configuración de infraestructura y secretos de staging/producción, certificados y prueba pública de recuperación.
- Validación de límites distritales, factores ambientales y restricciones normativas.
- Aplicación de SUS a cinco o más usuarios y registro de aceptación del producto.
- Sustentación cronometrada y evidencia audiovisual del equipo.

[← Volver al README principal](../../../README.md)
