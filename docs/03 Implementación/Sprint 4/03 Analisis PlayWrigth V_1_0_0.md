# Análisis de Playwright

**Proyecto:** EcoLogística Huancayo  
**Versión:** 1.1.0  
**Fecha:** 28/11/2026

## 1. Entorno y configuración

`playwright.config.ts` ejecuta Chromium, Firefox y WebKit con un trabajador, sin reintentos, zona America/Lima y datos reproducibles. La ejecución final utiliza frontend Nginx, API FastAPI en Python 3.11 y PostgreSQL 15/PostGIS 3.4 mediante `docker-compose.test.yml`, con URL local `http://127.0.0.1:18080`. No es un despliegue público. La configuración también permite Vite Preview/Uvicorn para desarrollo.

La suite está en `e2e/logistics.spec.ts`. Antes de cada caso, `scripts/e2e_database.py` restablece exclusivamente `ecologistica_e2e`, con comprobación del nombre y de autorización de entorno descartable. No interviene la base de operación. El comando de la ejecución Docker es `npm run e2e`, con `E2E_BASE_URL` y `E2E_DATABASE_URL` de ese entorno, después de instalar los tres motores con Playwright.

## 2. Casos de negocio y resultados

| Navegador | Casos ejecutados | Aprobados | Fallos | Omitidos | Éxito |
|---|---:|---:|---:|---:|---:|
| Chromium | 25 | 25 | 0 | 0 | 100 % |
| Firefox | 25 | 25 | 0 | 0 | 100 % |
| WebKit | 25 | 25 | 0 | 0 | 100 % |
| Total | 75 | 75 | 0 | 0 | 100 % |

La ejecución duró 203.10 segundos, sin casos inestables ni reintentos. Los casos 01–03 cubren credenciales, bloqueo y roles; 04–05 flota y duplicados; 06–08 CSV/Excel y datos inválidos; 09–12 optimización, capacidad, ventanas, mapa y tabla; 13–15 indicadores y PDF/CSV; 16–17 incidente WebSocket y cancelación; 18–20 comprobante, offline y recuperación de red; 21 accesibilidad móvil y foco; 22 cierre de sesión; 23 avería, entrega, reasignación y hoja PDF; 24 axe en varias pantallas; 25 navegación y salud de API.

Los flujos de negocio usan API y PostGIS reales. Solo los errores de transporte se inducen en la red del navegador. La entrega incluye una imagen de prueba válida y comprueba persistencia. La desconexión conserva operación y comprobante en IndexedDB; la recarga y reconexión terminan sin duplicar entregas.

El reporte HTML se genera en `playwright-report/index.html`; el JSON y adjuntos se guardan en `test-results/`. Capturas, vídeo y trazas se conservan ante fallo, sin eliminar casos. Los workflows almacenan estos resultados como artefactos. La siguiente imagen corresponde al reporte completo ejecutado:

![Reporte Playwright de 75 pruebas aprobadas](../../recursos/r4/playwright-20261128.png)

## 3. Rendimiento y monitoreo

Navegación autenticada de despacho y diez sondas consecutivas a `/health/db` por navegador, sin throttling artificial de Playwright. Los tiempos son locales; el redondeo del navegador puede producir TTFB de cero. La observación de LCP espera su entrada cuando el motor ofrece la API.

| Navegador | TTFB ms | FCP ms | LCP ms | Load ms | API media ms | Salud |
|---|---:|---:|---:|---:|---:|---|
| chromium | 4.0 | 60.0 | 60.0 | 15.9 | 6.93 | 10/10 HTTP 200 |
| firefox | 0.0 | 74.0 | 160.0 | 106.0 | 4.98 | 10/10 HTTP 200 |
| webkit | 1.0 | 109.0 | 240.0 | 46.0 | 4.51 | 10/10 HTTP 200 |

Las medias de API quedaron por debajo de 500 ms en este escenario ordinario. No equivalen a p95, prueba de carga concurrente ni tiempo del optimizador. Lighthouse móvil del ingreso se evalúa separadamente con throttling y tres repeticiones por variante en el [informe Green IT](../reduccion%20del%20impacto%20ambiental/01%20Informe%20de%20reduccion%20del%20impacto%20ambiental%20V_1_0_0.md).

El escenario sintético de 150 pedidos y 15 vehículos produjo 150 asignaciones únicas y factibles en 0.4461 s, mediante API ASGI, worker y PostGIS aislado. Usa semilla controlada, capacidades de 80 kg/1 m³, diez pedidos por grupo y testigo independiente de 63,2 minutos frente a ventana de 480 minutos. El pipeline dinámico medido tardó 0.1536 s. Este último mide función, worker y persistencia; no latencia WebSocket viva con 150 pedidos. OSRM está desactivado y la cuadrícula es compacta; no demuestra SLA universal con tráfico o geografía operativa. Las incidencias reales de navegador se comprueban en los casos 16, 17 y 23, con conservación de entregas completadas.

## 4. Disponibilidad y resiliencia

Las 30 sondas recibieron HTTP 200: 100 % de disponibilidad exclusivamente durante sus ventanas de observación. Intervalos ISO UTC: chromium: 2026-11-29T01:17:41.131Z a 2026-11-29T01:17:41.200Z; firefox: 2026-11-29T01:18:50.507Z a 2026-11-29T01:18:50.557Z; webkit: 2026-11-29T01:20:09.470Z a 2026-11-29T01:20:09.515Z. No se extrapola esa fracción de segundo a disponibilidad diaria ni anual.

Se verifican errores HTTP visibles, desconexión/recarga/reconexión, autenticación expirada o revocada, WebSocket y sincronización idempotente. `/health` comprueba proceso y `/health/db` consulta PostGIS. Tras un flujo integrado se reiniciaron backend y frontend: permanecieron ocho pedidos, dos planes y un comprobante, con huellas de contenido iguales; la API recuperó la ruta del conductor. No se reinició la base descartable, cuyo almacenamiento temporal tiene un propósito distinto del volumen productivo.

Swagger/OpenAPI se comprobó en navegador a través de Nginx: documento HTTP 200 e interfaz renderizada sin errores JavaScript; la documentación pública permanece deshabilitada en producción. No se acredita despliegue remoto, disponibilidad externa, aceptación por stakeholders ni revisión por un par.

[← Volver al README principal](../../../README.md)
