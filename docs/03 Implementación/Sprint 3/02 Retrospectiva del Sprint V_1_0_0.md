# Retrospectiva del sprint


**Versión documental:** V_1_1_1

**Nombre del Proyecto:** EcoLogística Huancayo — Optimizador de Rutas Sostenibles para DistriRápido S.A.C.

**Líder del Proyecto:** Nikole Celeste Bastidas Vilca (Project Manager)

## Resultado del sprint

Se implementaron capacidades de mapa, consulta de paradas, vista tabular e indicadores. La revisión del sprint registra comprobaciones técnicas y condiciones de aceptación pendientes, con resultados históricos conservados. La verificación posterior del 29/11/2026 confirmó offline, recuperación 503 y sesión inválida, teclado, árbol accesible y reflow equivalente 200/400 %; continúan la validación operativa comparable y el lector de pantalla manual.

## ¿Qué se logró?

- Se consolidó la visualización y el análisis de rutas en mapa interactivo.
- Se validó la consulta de detalle por parada y la navegación entre elementos de la ruta.
- Se incorporó la vista alternativa tabular para escenarios de degradación o fallas del mapa.
- Se integraron los KPIs operativos y ambientales con cálculo y presentación de resultados coherentes.
- Se verificó la comparación contra línea base y la proyección de árboles equivalentes.
- Se implementó la persistencia offline y la sincronización de entregas con manejo de idempotencia.
- Se dejó evidencia de validación automatizada y de revisión de calidad aplicando buenas prácticas de seguridad y accesibilidad.

## ¿Qué aprendimos?

- La entrega del sprint fue posible gracias a la validación continua y a la integración entre backend, frontend y pruebas automatizadas.
- La trazabilidad entre requisitos, implementación y pruebas permite identificar avances y condiciones pendientes de aceptación.
- Los ajustes funcionales y de experiencia de usuario fueron incorporados de forma consistente con la intención del producto.
- La mejora continua requiere registrar acciones, responsables y criterios de aceptación.

| Aprendizaje propuesto | Acción | Responsable por rol | Fecha objetivo |
|---|---|---|---|
| El mapa debe mostrar el estado operativo completo | Validar ruta publicada junto a pedidos nuevos y pendientes. | Frontend + QA | 24/11/2026 |
| Persistencia e interacción requieren el mismo contrato | Revisar alta, edición, reapertura y error recuperable. | Backend + Frontend | 24/11/2026 |
| Un gate parcial no acredita accesibilidad integral | Evaluar contraste, teclado, lector y zoom con estado realista. | QA | 25/11/2026 |
| El equipo necesita cierre visible de tareas | Usar matriz con evidencia y revisor antes de Terminado. | PM + QA | 27/11/2026 |

Se propone medir en la próxima revisión tareas completadas sin ayuda, errores y percepción 1–5. La medición y los acuerdos se registrarán al realizar la revisión.


## ¿Qué seguimos mejorando?

- Continuar reforzando la automatización de pruebas end-to-end para escenarios críticos.
- Mantener la revisión de accesibilidad y seguridad como parte del flujo de desarrollo.
- Documentar y reforzar la mejora de procesos para siguientes iteraciones.
- Consolidar métricas de operación y seguimiento para futuras entregas.

Al 29/11/2026 se verificaron reservas de espacio en dashboard/pedidos/conductor: CLS del dashboard pasó de 0,4821 en una corrida fría a mediana 0,0699 en tres; pedidos, de 0,1825 a 0. Las condiciones fueron Lighthouse móvil con sesión real y caché fría; no es una medición estadística de campo. La siguiente etapa requiere pipeline remoto de los últimos cambios, TLS/secretos definitivos, lector de pantalla manual y aceptación de las capacidades implementadas.

[← Volver al README principal](../../../README.md)
