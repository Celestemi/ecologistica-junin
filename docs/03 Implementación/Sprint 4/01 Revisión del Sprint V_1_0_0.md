# Revisión del sprint

**Nombre del Proyecto:** EcoLogística Huancayo  
**Líder del Proyecto:** Nikole Celeste Bastidas Vilca  
**Versión:** 1.1.1  
**Fecha:** 29/11/2026

## Historias de Usuario completadas en este Sprint

Ninguna historia se declara cerrada bajo la Definition of Done global: todavía se requieren revisión por un par y despliegue verificado en staging. Los criterios técnicos del incremento se relacionan con las siguientes historias del backlog:

| Historia | Requisito | Comportamiento del incremento |
|---|---|---|
| US-016 | RF-016 | Hoja PDF por vehículo y jornada, conductor asignado, secuencia, datos de entrega y espacio para conformidad. |
| US-017 | RF-017 | Exportación CSV de entregas con versión del plan y factores. |
| US-018 | RF-018 | Incidentes por WebSocket y redistribución de pendientes ante avería; conservación de entregas completadas e historial. |
| EN-003 | RNF-003 | Autorización en API, revocación de sesiones, aislamiento del conductor y validación de comprobantes privados. |
| EN-004 | RNF-004 | Registro local de entrega y comprobante; recarga offline, recuperación 503/WebSocket y reautenticación tras JWT inválido, sin perder ni duplicar operaciones. |
| EN-005 | RNF-005 | Teclado, foco y árbol accesible, controles principales de 48 px, reflow equivalente 200/400 % y contraste corregido; lector manual pendiente. |

La autenticación, asignación de conductor y confirmación de entrega son capacidades transversales; se trazan con RNF-003, RF-008 y la historia HU-04 del documento de usuarios, sin renumerar los RF existentes.

## Demostración del trabajo completado

El recorrido técnico utiliza datos identificados de demostración y PostgreSQL/PostGIS aislado: ingreso, flota, importación CSV/Excel, planificación, mapa y tabla, entrega con comprobante, desconexión, sincronización, avería, reasignación y reportes. La evidencia reproducible corresponde a las suites `e2e/logistics.spec.ts` y `e2e/technical.spec.ts` (87/87 casos, 29 por navegador) y a los resultados descritos en el [análisis Playwright](03%20Analisis%20PlayWrigth%20V_1_0_0.md).

No se dispone de acta de demostración ante stakeholders ni de retroalimentación aprobada. La ejecución técnica no sustituye la Sprint Review del equipo.

Los tres escenarios sintéticos de 150 pedidos y 15 vehículos resultaron factibles, con 150 asignaciones únicas y validación previa a publicación: generación Linux de 3,8362–5,3258 s (límite 45 s) y reoptimización de 3,8243–5,4984 s (límite 30 s). Se midieron API ASGI, worker y PostGIS con cobertura habilitada, OSRM desactivado y distancia geodésica; no representan tráfico real ni latencia WebSocket con 150 pedidos. Se observaron 600,0064 s, con 960 sondas a ocho endpoints de negocio cada cinco segundos, 160 solicitudes de carga con concurrencia ocho y ocho precondiciones: 1 128 solicitudes, cero errores y máximo de 115,2933 ms. El 100 % corresponde solo a esta muestra local, sin extrapolación diaria o anual. La persistencia tras reinicio conservó 11 pedidos, un plan y un comprobante; una entrega adicional se recuperó automáticamente sin duplicidad en 3,70 s. Estas verificaciones posteriores no constituyen la ceremonia de revisión del equipo.

## Pendientes

- Corregir y reevaluar el contraste de la nota geodésica en la alternativa tabular (Lighthouse observó 2,45:1).

- Ejecutar GitHub Actions con los últimos cambios y completar la validación manual mediante lector de pantalla.

- Revisión por un par mediante Pull Request y validación de la Definition of Done.
- Configuración de infraestructura y secretos de staging/producción, certificados y prueba pública de recuperación.
- La incorporación y comprobación técnica de polígonos distritales referenciales quedó completada el 29/11/2026; factores ambientales, precisión operativa y restricciones normativas requieren validación externa.
- Aplicación de SUS a cinco o más usuarios y registro de aceptación del producto.
- Sustentación cronometrada y evidencia audiovisual del equipo.

[← Volver al README principal](../../../README.md)
