# Retrospectiva del sprint

**Nombre del Proyecto:** EcoLogística Huancayo  
**Líder del Proyecto:** Nikole Celeste Bastidas Vilca  
**Versión:** 1.1.1  
**Fecha:** 29/11/2026

## ¿Qué aprendimos?

Las pruebas de componentes deben complementarse con navegadores reales: la negociación WebSocket, la selección inicial del vehículo y la conservación del progreso tras recarga presentaban diferencias que solo aparecieron en la integración. Las colas offline requieren transacciones locales y confirmación individual para conservar operaciones simultáneas. El 29/11/2026 se verificó además recuperación tras caída real del backend y sesión inválida: reconectar WebSocket y reautenticar al mismo conductor no debe perder la cola.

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

Mantener dependencias bloqueadas, reportes de cobertura y artefactos de Playwright. Usar el Quality Gate junto con revisión contextual de seguridad y pruebas funcionales. La verificación del 29/11/2026 confirmó que Coverage.py debe trazar greenlet/thread para SQLAlchemy asíncrono; conservar los umbrales y el JUnit backend separado de los resultados Playwright. Lighthouse requiere sesión real y perfil frío por corrida para evaluar pantallas autenticadas.

### Acciones a realizar

Las siguientes acciones se proponen para revisión del equipo; no constituyen acuerdos de una ceremonia celebrada.

| Acción | Responsable propuesto | Plazo | Medida |
|---|---|---|---|
| Revisar el incremento mediante Pull Request | Arquitectura y QA | Antes de la sustentación | Un par aprueba y se resuelven sus observaciones. |
| Provisionar staging con TLS y secretos | DevOps | Antes del ensayo general | Despliegue y salud de API/PostGIS verificados. |
| Aplicar el instrumento SUS | Liderazgo y Frontend | Antes del cierre | Al menos cinco respuestas reales y cálculo reproducible. |
| Ensayar el recorrido técnico | Todos los integrantes | Antes de la evaluación | Flujo completo dentro de diez minutos, sin pérdida de datos. |

[← Volver al README principal](../../../README.md)
