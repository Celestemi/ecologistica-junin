# Retrospectiva del sprint

**Nombre del Proyecto:** EcoLogística Huancayo  
**Líder del Proyecto:** Nikole Celeste Bastidas Vilca  
**Versión:** 1.0.0  
**Fecha:** 28/11/2026

## ¿Qué aprendimos?

Las pruebas de componentes deben complementarse con navegadores reales: la negociación WebSocket, la selección inicial del vehículo y la conservación del progreso tras recarga presentaban diferencias que solo aparecieron en la integración. Las colas offline requieren transacciones locales y confirmación individual para conservar operaciones simultáneas.

## ¿Qué estamos haciendo bien?

Se conserva la separación entre API, servicios y presentación. Las pruebas utilizan bases descartables y el motor valida la factibilidad antes de publicar un plan. Los resultados ambientales distinguen estimación, línea base comparable y operación realmente registrada.

## ¿Qué podemos hacer mejor?

### Personas

Compartir el procedimiento de arranque, recuperación y demostración entre desarrollo, QA y DevOps para evitar dependencia de un único integrante.

### Relaciones

Revisar conjuntamente los contratos de roles, unidades de combustible y estados de entrega. Registrar formalmente la retroalimentación de los interesados antes de aceptar historias.

### Procesos

Ejecutar los tres navegadores y las pruebas de conectividad antes del cierre de cada incremento. Revisar los cambios mediante Pull Request y vincular la aceptación con los criterios del backlog.

### Herramientas

Mantener dependencias bloqueadas, reportes de cobertura y artefactos de Playwright. Usar el Quality Gate junto con revisión contextual de seguridad y pruebas funcionales.

### Acciones a realizar

Las siguientes acciones se proponen para revisión del equipo; no constituyen acuerdos de una ceremonia celebrada.

| Acción | Responsable propuesto | Plazo | Medida |
|---|---|---|---|
| Revisar el incremento mediante Pull Request | Arquitectura y QA | Antes de la sustentación | Un par aprueba y se resuelven sus observaciones. |
| Provisionar staging con TLS y secretos | DevOps | Antes del ensayo general | Despliegue y salud de API/PostGIS verificados. |
| Aplicar el instrumento SUS | Liderazgo y Frontend | Antes del cierre | Al menos cinco respuestas reales y cálculo reproducible. |
| Ensayar el recorrido técnico | Todos los integrantes | Antes de la evaluación | Flujo completo dentro de diez minutos, sin pérdida de datos. |

[← Volver al README principal](../../../README.md)
