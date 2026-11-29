# Informe de reducción del impacto ambiental y optimización Green IT

**Proyecto:** EcoLogística Huancayo  
**Versión:** 1.1.0  
**Fecha:** 28 de noviembre de 2026

## 1. Introducción y propósito

El informe evalúa ocho áreas de eficiencia sobre React, TypeScript, Vite, FastAPI, SQLAlchemy y PostgreSQL/PostGIS. Conserva el alcance de la consigna sin trasladar ejemplos MERN al sistema. Se distinguen transferencia observada, estimación ambiental digital y emisiones estimadas de los vehículos de reparto.

## 2. Diagnóstico inicial

La versión de referencia ya disponía de carga diferida, paginación, worker acotado, caché selectiva y Gzip. No corresponde atribuir estas funciones a cambios posteriores. Se identificaron oportunidades en índices de filtrado, CSS cartográfico inicial, tamaño de imagen de backend y robustez offline. No se encontraron banners raster propios que justificaran conversión a AVIF/WebP.

La referencia se reconstruyó desde la versión existente al iniciar la intervención. Ambas variantes usan las mismas dependencias instaladas, Nginx, host y configuración HTTP; se alternaron tres ejecuciones móviles por variante, con perfil nuevo y caché fría. Se evaluó `/ingresar`, sin sesión ni teselas. Los servicios de pruebas y escaneo quedaron inactivos antes de medir. La comparación no representa una pantalla autenticada ni una medición de energía de hardware.

## 3. Detalle técnico de las ocho optimizaciones

### 3.1 Consultas y acceso a datos

Se mantienen proyecciones y carga explícita de relaciones en indicadores, y búsqueda de duplicados restringida a los códigos importados. La migración incorpora índices compuestos de jornada, solución activa y bitácora, además de índice espacial de rutas. `EXPLAIN (ANALYZE, BUFFERS)` sobre datos sintéticos comprueba el plan de filtrado de jornada; un resultado local no demuestra rendimiento con volumen productivo. Se preservan geometría 4326 e integridad referencial.

### 3.2 Paginación de datos

Se conserva la jornada con límite de 1 a 250 registros y valor predeterminado 100; historiales usan cursor estable. El frontend permite avanzar sin descargar todo el historial. Los datos completos necesarios para optimizar no se confunden con una página visual ni se recortan silenciosamente.

### 3.3 Imágenes y medios

Marca e iconos usan SVG. No se fuerza una conversión raster sin activos aplicables. Los comprobantes del conductor son privados, se cargan bajo demanda y se validan como PNG/JPEG/WebP, con máximo 2 MiB y límite de píxeles. No se incorporan al shell ni a la caché compartida. Las teselas externas quedan fuera del control de formato del proyecto.

### 3.4 Carga diferida y división de código

Se conservan `React.lazy`, `Suspense` y módulos separados para pantallas; el CSS Leaflet se carga con los módulos cartográficos. La precarga offline se restringe a acceso, shell y conductor. La medición considera las solicitudes efectivas y no equipara el tamaño total emitido con la transferencia inicial.

### 3.5 Dependencias y tree shaking

Se conserva la depuración previa de Recharts. Se eliminaron paquetes de sistema GDAL/GEOS/PROJ de la imagen backend porque el runtime Python actual no los requiere; las funciones espaciales de servidor permanecen en PostGIS. Pillow se incorpora por validación real de comprobantes. Las herramientas E2E, Lighthouse y lint quedan en desarrollo. Se mantienen lockfiles y auditorías de dependencias.

### 3.6 Reducción de solicitudes y cómputo

Dashboard cancela lecturas obsoletas; WebSocket comunica incidencias sin sondeo continuo. OSRM Table agrupa consultas dentro del presupuesto de cómputo. El worker evita bloquear el event loop y devuelve error recuperable ante saturación. La cola del conductor impide sincronizaciones simultáneas y confirma cada operación sin repetir entregas.

### 3.7 Caché de recursos

Nginx entrega assets versionados con caché inmutable, HTML/SW con revalidación y API privada sin almacenamiento compartido. El Service Worker versiona solo el shell y no almacena API ni teselas. IndexedDB conserva ruta y operaciones privadas necesarias para el modo conductor; cierre de sesión y cambio de cuenta respetan su ámbito. La recarga offline y sincronización sin duplicados se comprueban en los tres motores de navegador.

### 3.8 Optimización de API y compresión

Gzip se aplica en Nginx a respuestas elegibles; no se atribuye Brotli a una imagen que no lo incluye. Se preservan `Vary`, ETag y límites de payload. Las consultas ordinarias y los procesos del optimizador se evalúan con SLA distintos. El perfil de producción mantiene DB/API en red interna y ejecuta backend sin privilegios de root.

## 4. Comparativa antes/después y evidencia

Medianas de tres ejecuciones de Lighthouse 13.6.0, emulación móvil y throttling simulado predeterminado, en el mismo host Windows/Docker. La columna variación expresa `(después−antes)/antes`; un aumento de latencia o bytes es una regresión observada, no un ahorro.

| Métrica | Antes | Después | Variación |
|---|---:|---:|---:|
| Performance /100 | 100 | 99 | -1.00 % |
| FCP (ms) | 933.5 | 810.0 | -13.23 % |
| LCP (ms) | 960.0 | 1951.0 | +103.23 % |
| TBT (ms) | 0.0 | 0.0 | No calculable (base cero) |
| CLS | 0.0000 | 0.0000 | No calculable (base cero) |
| Transferencia (bytes) | 77825 | 65775 | -15.48 % |
| Solicitudes HTTP | 7 | 8 | +14.29 % |
| CO₂e digital modelado (g/visita) | 0.028035 | 0.023694 | -15.48 % |

Las diferencias pequeñas de tiempo son sensibles al ruido del host y no cuentan con intervalo de confianza. Las funciones añadidas pueden aumentar el peso del código. El análisis no garantiza una reducción digital porcentual ni confunde el objetivo ambiental vehicular con el resultado de la página de ingreso.

La API ordinaria se mide por separado en el [informe Playwright](../Sprint%204/03%20Analisis%20PlayWrigth%20V_1_0_0.md), con diez consultas de salud PostGIS por navegador. No existe una comparación temporal independiente del backend anterior; las dos variantes frontend usan el mismo servicio API, por lo que no se atribuye un ahorro de API a esta comparación.

## 5. Impacto ambiental y eficiencia energética

La estimación usa la fórmula didáctica de la consigna, con unidades decimales coherentes: `g CO₂e/visita = bytes transferidos / 10⁹ × 0,815 kWh/GB × 442 g CO₂e/kWh`. Los factores son supuestos fijos de comparación, no mediciones del centro de datos ni de la red eléctrica peruana. El cálculo lineal no constituye implementación certificada de SWDM v4 ni una puntuación SCI. No incluye energía embebida, hardware, intensidad regional ni todas las interacciones de sesión.

La unidad funcional es una navegación fría al ingreso. El peso corresponde a la auditoría de transferencia de Lighthouse. La variación del CO₂e estimado deriva matemáticamente de esos bytes; no demuestra una variación equivalente de energía real. No se proyectan visitas anuales inexistentes ni compensaciones forestales realizadas.

Las emisiones vehiculares se calculan con distancia y factores energéticos del dominio: galones para combustibles líquidos, m³ para GNV y kWh para electricidad. Los factores quedan asociados a la entrega para evitar alterar retrospectivamente los reportes. Los árboles equivalentes son una referencia configurable, no compensación efectuada. Las metas de −15 % de distancia y −10 % de CO₂ requieren escenarios operativos comparables y no se garantizan en todos los casos.

## 6. Evidencias visuales de auditoría

Los seis informes Lighthouse HTML/JSON se conservan como artefactos locales y son reproducibles con el CLI instalado y las dos variantes servidas por Nginx. La [captura del reporte Playwright](../../recursos/r4/playwright-20261128.png) muestra el resultado de la suite de integración; no sustituye los informes Lighthouse. CI almacena los informes de sus propias ejecuciones, sin atribuirle una ejecución remota no realizada.

## 7. Plan de cierre

Mantener tres mediciones móviles comparables en `green-audit.yml`, con Performance ≥80 y Accessibility 100 como presupuestos de regresión del ingreso. El workflow no oculta fallos. La siguiente validación operativa debe incluir pantallas autenticadas, cartografía externa y dispositivo de baja capacidad, además de energía atribuible e intensidad de carbono identificada. Los resultados locales no acreditan huella de producción.

## 8. Fuentes y límites de afirmación

La [guía de estándares](02%20Estandares%20Ingenieria%20de%20software%20V_1_0_0.md) relaciona las ocho áreas con calidad de producto y sostenibilidad. [GSF SCI](https://greensoftware.foundation/standards/sci/) requiere límites, energía, intensidad y unidad funcional; [W3C WSG](https://www.w3.org/TR/web-sustainability-guidelines/) orienta prácticas de diseño y operación. Las relaciones propuestas no constituyen certificación.

[← Volver al README principal](../../../README.md)
