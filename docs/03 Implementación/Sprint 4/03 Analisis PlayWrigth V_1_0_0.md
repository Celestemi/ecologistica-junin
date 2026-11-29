# Análisis de Playwright

**Proyecto:** EcoLogística Huancayo  
**Versión:** 1.1.1  
**Fecha:** 29/11/2026

## 1. Entorno y configuración

`playwright.config.ts` ejecuta Chromium, Firefox y WebKit con un trabajador, sin reintentos, zona America/Lima y datos reproducibles. La ejecución final utiliza frontend Nginx, API FastAPI en Python 3.11 y PostgreSQL 15/PostGIS 3.4 mediante `docker-compose.test.yml`, con URL local `http://127.0.0.1:18080`. No es un despliegue público. La configuración también permite Vite Preview/Uvicorn para desarrollo.

Las suites están en `e2e/logistics.spec.ts` y `e2e/technical.spec.ts`, con utilidades compartidas en `e2e/fixtures.ts`. Antes de cada caso, `scripts/e2e_database.py` restablece exclusivamente `ecologistica_e2e`, con comprobación del nombre y de autorización de entorno descartable. No interviene la base de operación. El comando de la ejecución Docker es `npm run e2e`, con `E2E_BASE_URL` y `E2E_DATABASE_URL` de ese entorno, después de instalar los tres motores con Playwright.

## 2. Casos de negocio y resultados

| Navegador | Casos ejecutados | Aprobados | Fallos | Omitidos | Éxito |
|---|---:|---:|---:|---:|---:|
| Chromium | 29 | 29 | 0 | 0 | 100 % |
| Firefox | 29 | 29 | 0 | 0 | 100 % |
| WebKit | 29 | 29 | 0 | 0 | 100 % |
| Total | 87 | 87 | 0 | 0 | 100 % |

La ejecución comenzó el 29/11/2026 a las 00:05:09, America/Lima, y duró 266,4381 segundos, sin casos inestables ni reintentos. Los casos 01–03 cubren credenciales, bloqueo y roles; 04–05 flota y duplicados; 06–08 CSV/Excel y datos inválidos; 09–12 optimización, capacidad, ventanas, mapa y tabla; 13–15 indicadores y PDF/CSV; 16–17 incidente WebSocket y cancelación; 18–20 comprobante, offline y recuperación de red; 21 accesibilidad móvil y foco; 22 cierre de sesión; 23 avería, entrega, reasignación y hoja PDF; 24 axe en varias pantallas; 25 navegación y salud de API; 26 reflow a 640/320 px CSS (equivalente a 200/400 % sobre 1280 px); 27 error 503 y reconexión WebSocket con sincronización automática; 28 JWT inválido, conservación de entrega y reautenticación; 29 teclado de ingreso/tabla, árbol accesible y axe.

Los flujos de negocio usan API y PostGIS reales. Solo los errores de transporte se inducen en la red del navegador. La entrega incluye una imagen de prueba válida y comprueba persistencia. La desconexión conserva operación y comprobante en IndexedDB; la recarga y reconexión terminan sin duplicar entregas.

El reporte HTML se genera en `playwright-report/index.html`; el JSON final está en `test-results/results.json` y los adjuntos Playwright en `test-results/playwright/`. Esta separación conserva el JUnit backend al ejecutar E2E. Capturas, vídeo y trazas se conservan ante fallo, sin eliminar casos. Los workflows almacenan estos resultados como artefactos. La siguiente imagen corresponde al reporte completo ejecutado:

![Reporte Playwright del 29/11/2026: 87 pruebas aprobadas](../../recursos/r4/playwright-20261129.png)

## 3. Rendimiento y monitoreo

Navegación autenticada de despacho y diez sondas consecutivas a `/health/db` por navegador, sin throttling artificial de Playwright. Los tiempos son locales; el redondeo del navegador puede producir TTFB de cero. La observación de LCP espera su entrada cuando el motor ofrece la API.

| Navegador | TTFB ms | FCP ms | LCP ms | Load ms | API media ms | Salud |
|---|---:|---:|---:|---:|---:|---|
| chromium | 2,4 | 48,0 | 48,0 | 12,6 | 5,14 | 10/10 HTTP 200 |
| firefox | 0,0 | 63,0 | 109,0 | 85,0 | 5,06 | 10/10 HTTP 200 |
| webkit | 1,0 | 68,0 | 68,0 | 34,0 | 4,96 | 10/10 HTTP 200 |

Las medias de API quedaron por debajo de 500 ms en este escenario ordinario. No equivalen a p95, prueba de carga concurrente ni tiempo del optimizador. Lighthouse móvil se evalúa por separado con throttling, perfil frío, sesión real para pantallas autenticadas y tres corridas por ruta en el [informe Green IT](../reduccion%20del%20impacto%20ambiental/01%20Informe%20de%20reduccion%20del%20impacto%20ambiental%20V_1_0_0.md).

Los escenarios representativos de `test_representative_routes.py` distribuyen 50 pedidos en cada distrito, con posiciones sintéticas perturbadas ±0,002 grados y orden barajado; cada uno pesa 8 kg y ocupa 0,1 m³. Se utilizan 15 vehículos/conductores activos, capacidad individual de 100 kg/1,5 m³, ventanas 08:00–18:00, servicio de cinco minutos, jornada máxima 480 minutos y retorno al depósito. El reloj se controla al inicio de una jornada futura; se valida factibilidad y unicidad antes de publicar. Los tiempos incluyen API ASGI, worker y PostGIS, con cobertura habilitada y OSRM desactivado (distancia geodésica), sin tráfico medido ni WebSocket vivo de 150 pedidos.

- Semilla 42: generación/reoptimización Linux **5,3258/5,2726 s**; Windows **5,4010/5,4342 s**. Línea base secuencial 432,5683 km; ahorro de distancia **36,0173 %** y CO₂ estimado **35,9945 %**.
- Semilla 901001: Linux **5,1989/3,8243 s**; Windows **5,3235/3,7036 s**. Base 433,5788 km; ahorro **38,8260 %** y **38,7933 %**, respectivamente.
- Semilla 20261128: Linux **3,8362/5,4984 s**; Windows **5,1798/7,8388 s**. Base 396,3366 km; ahorro **27,2137 %** y **27,2018 %**.

En los tres escenarios se obtuvieron 150 asignaciones únicas factibles, generación ≤45 s y reoptimización ≤30 s, con mismos pedidos, flota y ventanas para comparar la línea base. Las cifras provienen de las propiedades `representative_benchmark` de los JUnit finales Linux/Windows; no son ahorros de campo. El antiguo caso compacto de 0,4461/0,1536 s corresponde a otra distribución y no se usa como resultado representativo actual.

El cliente OSRM se validó por separado contra el proveedor público en dos puntos: 2,2373 km, 5,035 min y 48 vértices coincidentes con su geometría. No es la fuente de los tres escenarios sintéticos ni una prueba de tráfico en vivo. Lighthouse evaluó cinco rutas que cubren seis áreas (dashboard/mapa comparten pantalla), con tres corridas por ruta y medianas Performance 97–100 y Accessibility 100; una corrida del dashboard señaló contraste insuficiente de la nota geodésica en la alternativa tabular (2,45:1), pendiente de corrección. El [informe Green IT](../reduccion%20del%20impacto%20ambiental/01%20Informe%20de%20reduccion%20del%20impacto%20ambiental%20V_1_0_0.md) contiene métricas y dispersión.

## 4. Disponibilidad y resiliencia

La observación de negocio se realizó del **28/11/2026 23:12:15 al 23:22:15, America/Lima**: ventana de 600,0064 s, Nginx/API/PostGIS reales y datos de demostración (cinco pedidos semilla y un plan). Ocho endpoints se consultaron cada cinco segundos: 960 sondas; se añadieron 160 solicitudes con concurrencia ocho y ocho precondiciones, para **1 128 solicitudes sin errores** y máximo **115,2933 ms** (115 ms redondeados). La disponibilidad muestreada fue 100 % en esta ventana, sin extrapolación anual. La carga ordinaria no usa los 150 pedidos del benchmark del optimizador.

Resultados de la fase concurrente, ocho endpoints con cero errores:

- `/api/v1/flota`: 20 solicitudes, media 33,90 ms, p95 52,78 ms, máximo 97,27 ms.
- `/api/v1/jornadas/2026-10-06`: 20 solicitudes, media 30,57 ms, p95 54,56 ms, máximo 58,31 ms.
- `/api/v1/rutas/mapa?fecha=2026-10-06`: 20 solicitudes, media 36,32 ms, p95 56,89 ms, máximo 61,73 ms.
- `/api/v1/auth/yo`: 20 solicitudes, media 28,51 ms, p95 44,55 ms, máximo 44,71 ms.
- `/api/v1/rutas/activas`: 20 solicitudes, media 40,42 ms, p95 61,54 ms, máximo 115,29 ms.
- `/api/v1/depositos`: 20 solicitudes, media 31,95 ms, p95 53,88 ms, máximo 71,32 ms.
- `/api/v1/conductores`: 20 solicitudes, media 30,02 ms, p95 48,04 ms, máximo 57,52 ms.
- `/api/v1/indicadores?fecha_inicio=2026-10-06&fecha_fin=2026-10-06`: 20 solicitudes, media 38,14 ms, p95 64,64 ms, máximo 96,42 ms.

Las sondas de salud adicionales del caso E2E 25 fueron 10/10 por navegador (30/30), en ventanas UTC 2026-11-29T05:06:07.357Z–05:06:07.409Z, 05:07:31.257Z–05:07:31.307Z y 05:09:12.726Z–05:09:12.776Z para Chromium, Firefox y WebKit. Son observaciones breves separadas y no se suman a las 1 128 solicitudes de negocio.

La cola IndexedDB conserva entrega y comprobante ante desconexión, error 503 y sesión inválida; reautenticar al mismo conductor permite sincronizar sin duplicados. La reconexión WebSocket reintenta automáticamente operaciones tras recuperar el backend, aun si el navegador siguió online. El cierre explícito de sesión conserva su política de limpieza de datos privados.

En un stack aislado se reiniciaron backend y frontend: se conservaron **11 pedidos, un plan y un comprobante**, con huellas de contenido idénticas. Se detuvo realmente el backend manteniendo online el navegador, se registró otra entrega con comprobante y se recuperó automáticamente por WebSocket en **3 697,7072 ms** desde el inicio del arranque; quedaron dos comprobantes, sin duplicidad, y el progreso persistió tras recarga. La base temporal no se reinició ni destruyó; no es una prueba de recuperación de un volumen perdido.

La base vacía admitió dos ejecuciones de init_db, 13 migraciones y cero cuentas/pedidos demo. Las 15 tablas de dominio coinciden con modelos en columnas, tipos, claves, nulabilidad y unicidad; geometrías en SRID 4326. Las pruebas API incluyen intentos concurrentes de acceso, unicidad, edición/entrega y conflictos sin publicación parcial.

Swagger/OpenAPI se comprobó a través de Nginx, HTTP 200 e interfaz renderizada sin errores; en producción la documentación pública permanece deshabilitada. La plantilla Nginx TLS pasó sintaxis con certificado autofirmado de prueba. Se verificaron por lectura ejecuciones remotas anteriores: CI y Green audit aprobadas; deploy falló en pruebas y el trabajo de despliegue quedó omitido. Esto no acredita los últimos cambios ni producción: quedan Actions de la candidata, TLS/secretos definitivos y lector de pantalla manual; la aceptación por stakeholders y la revisión por par requieren registros propios.

[← Volver al README principal](../../../README.md)
