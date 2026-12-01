# Informe de reducción del impacto ambiental y optimización Green IT

**Proyecto:** EcoLogística Huancayo  
**Versión:** 1.1.1  
**Fecha:** 29 de noviembre de 2026

## 1. Introducción y propósito

El informe evalúa ocho áreas de eficiencia sobre React, TypeScript, Vite, FastAPI, SQLAlchemy y PostgreSQL/PostGIS. Conserva el alcance de la consigna sin trasladar ejemplos MERN al sistema. Se distinguen transferencia observada, estimación ambiental digital y emisiones estimadas de los vehículos de reparto.

## 2. Diagnóstico inicial

La versión de referencia ya disponía de carga diferida, paginación, worker acotado, caché selectiva y Gzip. No corresponde atribuir estas funciones a cambios posteriores. Se identificaron oportunidades en índices de filtrado, CSS cartográfico inicial, tamaño de imagen de backend y robustez offline. No se encontraron banners raster propios que justificaran conversión a AVIF/WebP.

La referencia se reconstruyó desde la versión existente al iniciar la intervención. Ambas variantes usan las mismas dependencias instaladas, Nginx, host y configuración HTTP; se alternaron tres ejecuciones móviles por variante, con perfil nuevo y caché fría. Se evaluó `/ingresar`, sin sesión ni teselas. Los servicios de pruebas y escaneo quedaron inactivos antes de medir. La comparación no representa una pantalla autenticada ni una medición de energía de hardware.

## 3. Detalle técnico de las ocho optimizaciones

### 3.1 Consultas y acceso a datos

Se mantienen proyecciones y carga explícita de relaciones en indicadores, y búsqueda de duplicados restringida a los códigos importados. La migración incorpora índices compuestos de jornada, solución activa y bitácora, además de índice espacial de rutas. `EXPLAIN (ANALYZE, BUFFERS)` sobre datos sintéticos comprueba el plan de filtrado de jornada; un resultado local no demuestra rendimiento con volumen productivo. Se preservan geometría 4326 e integridad referencial. La validación espacial del lote de hasta 150 coordenadas se agrupa en una consulta PostGIS, la importación hace flush del lote y la consulta del área proyecta solo ID/etiqueta; se evita recuperar repetidamente todo el polígono distrital.

### 3.2 Paginación de datos

Se conserva la jornada con límite de 1 a 250 registros y valor predeterminado 100; historiales usan cursor estable. El frontend permite avanzar sin descargar todo el historial. Los datos completos necesarios para optimizar no se confunden con una página visual ni se recortan silenciosamente.

### 3.3 Imágenes y medios

Marca e iconos usan SVG. No se fuerza una conversión raster sin activos aplicables. Los comprobantes del conductor son privados, se cargan bajo demanda y se validan como PNG/JPEG/WebP, con máximo 2 MiB y límite de píxeles. No se incorporan al shell ni a la caché compartida. Las teselas externas quedan fuera del control de formato del proyecto.

### 3.4 Carga diferida y división de código

Se conservan `React.lazy`, `Suspense` y módulos separados para pantallas; el CSS Leaflet se carga con los módulos cartográficos. La precarga offline se restringe a acceso, shell y conductor. La medición considera las solicitudes efectivas y no equipara el tamaño total emitido con la transferencia inicial.

### 3.5 Dependencias y tree shaking

Se conserva la depuración previa de Recharts. Se eliminaron paquetes de sistema GDAL/GEOS/PROJ de la imagen backend porque el runtime Python actual no los requiere; las funciones espaciales de servidor permanecen en PostGIS. Pillow se incorpora por validación real de comprobantes. Las herramientas E2E, Lighthouse y lint quedan en desarrollo. Se mantienen lockfiles y auditorías: npm y pip sin vulnerabilidades conocidas en la ejecución final del 29/11/2026. Lighthouse 13.6.0, chrome-launcher 1.2.1 y puppeteer-core 25.19.0 son herramientas de desarrollo, fuera del runtime entregado.

### 3.6 Reducción de solicitudes y cómputo

Dashboard cancela lecturas obsoletas; WebSocket comunica incidencias sin sondeo continuo. OSRM Table agrupa consultas dentro del presupuesto de cómputo. El worker evita bloquear el event loop y devuelve error recuperable ante saturación. La cola del conductor impide sincronizaciones simultáneas y confirma cada operación sin repetir entregas; recupera automáticamente tras reconectar WebSocket y conserva operaciones al expirar sesión. Los estados de carga reservan espacio en dashboard, pedidos y conductor, reduciendo CLS sin solicitar de nuevo todo el historial.

### 3.7 Caché de recursos

Nginx entrega assets versionados con caché inmutable, HTML/SW con revalidación y API privada sin almacenamiento compartido. El Service Worker versiona solo el shell y no almacena API ni teselas. IndexedDB conserva ruta y operaciones privadas necesarias para el modo conductor; cierre de sesión y cambio de cuenta respetan su ámbito. La recarga offline y sincronización sin duplicados se comprueban en los tres motores de navegador.

### 3.8 Optimización de API y compresión

Gzip se aplica en Nginx a respuestas elegibles; no se atribuye Brotli a una imagen que no lo incluye. Se preservan `Vary`, ETag y límites de payload. Las consultas ordinarias y los procesos del optimizador se evalúan con SLA distintos. El perfil de producción mantiene DB/API en red interna y ejecuta backend sin privilegios de root.

## 4. Comparativa antes/después y evidencia

Referencia histórica de tres corridas frías y corte final del 29/11/2026 con tres corridas por pantalla de Lighthouse 13.6.0, móvil 412 × 823 y throttling simulado predeterminado en Windows/Docker. El ingreso usa perfil nuevo, caché fría y Nginx en ambos cortes; son tandas distintas, no una nueva comparación alternada. La variación `(después−antes)/antes` describe observaciones locales, sin atribuir causalidad estadística.

| Métrica | Antes | Después | Variación |
|---|---:|---:|---:|
| Performance /100 | 100 | 100 | 0,00 % |
| FCP (ms) | 933.5 | 810.0 | -13.23 % |
| LCP (ms) | 960,0 | 810,0 | −15,63 % |
| TBT (ms) | 0.0 | 0.0 | No calculable (base cero) |
| CLS | 0.0000 | 0.0000 | No calculable (base cero) |
| Transferencia (bytes) | 77825 | 65798 | −15,45 % |
| Solicitudes HTTP | 7 | 8 | +14.29 % |
| CO₂e digital modelado (g/visita) | 0,028035 | 0,023702 | −15,45 % |

Las diferencias pequeñas de tiempo son sensibles al ruido del host y no cuentan con intervalo de confianza. Las funciones añadidas pueden aumentar el peso del código. El análisis no garantiza una reducción digital porcentual ni confunde el objetivo ambiental vehicular con el resultado de la página de ingreso.

El LCP intermedio de 1951 ms del corte anterior no se reprodujo de forma estable: las tres corridas finales del ingreso dieron 810 ms simulados. No se atribuye a una causa de código confirmada; Lighthouse distingue tiempo observado de estimación móvil. La referencia inicial de 960 ms permanece como antecedente, sin borrar el corte intermedio.

Medianas de las tres corridas finales por ruta; FCP fue 810 ms en todas. Las pantallas autenticadas emplean sesión real, perfil nuevo/caché fría y fixture con seis pedidos de tres distritos y una entrega. Dashboard y mapa comparten ruta, por lo que cinco rutas cubren seis áreas:

- Ingreso: Performance **100**, Accessibility **100**, LCP **810 ms**, TBT **0 ms**, CLS **0**, **65 798 bytes/8 solicitudes**.
- Dashboard/mapa: **97/100**, LCP **2399 ms**, TBT **46 ms**, CLS **0,0699**, **369 108 bytes/28 solicitudes**.
- Pedidos: **98/100**, LCP **2371 ms**, TBT **18 ms**, CLS **0**, **240 277 bytes/21 solicitudes**.
- Flota: **100/100**, LCP **810 ms**, TBT **0 ms**, CLS **0**, **75 159 bytes/14 solicitudes**.
- Conductor: **97/100**, LCP **1859 ms**, TBT **0 ms**, CLS **0,0942**, **77 688 bytes/12 solicitudes**.

Los pares anteriores son Performance/Accessibility. Una corrida del dashboard obtuvo accesibilidad 96; su mediana fue 100 (100/96/100), sin ocultar esa variación. No hubo solicitudes fallidas. Los bytes del mapa variaron por recursos externos: son medianas de transferencia observada, sin equivalencia con una sesión completa ni huella certificada.

Con las mismas condiciones frías y sesión real, el CLS del dashboard bajó de **0,4821** (una corrida previa) a mediana **0,0699** (tres finales); pedidos, de **0,1825** a **0**. Las reservas de espacio y estados de carga reducen desplazamientos. La comparación de una corrida previa y tres posteriores no proporciona intervalos de confianza ni validación en hardware de campo.

La API ordinaria se mide por separado en el [informe Playwright](../Sprint%204/03%20Analisis%20PlayWrigth%20V_1_0_0.md): 1 128 solicitudes sin errores, ventana de diez minutos y carga concurrente, máximo 115,2933 ms. No existe comparación independiente con el backend anterior, por lo que no se le atribuye un ahorro temporal a esta comparación.

La segunda corrida fría del dashboard detectó contraste de 2,45:1 frente al mínimo 4,5:1 en la nota «Distancia geodésica (cuerda); no es longitud vial», cuando se mostraba la alternativa tabular por indisponibilidad cartográfica (texto text-stone-400 de 11 px). Es un hallazgo técnico pendiente de corrección y nueva evaluación; las otras dos corridas obtuvieron 100 de accesibilidad.

## 5. Impacto ambiental y eficiencia energética

La estimación usa la fórmula didáctica de la consigna, con unidades decimales coherentes: `g CO₂e/visita = bytes transferidos / 10⁹ × 0,815 kWh/GB × 442 g CO₂e/kWh`. La comparación utiliza factores de referencia constantes. La estimación carece de mediciones del centro de datos o de la red eléctrica peruana. El cálculo lineal no constituye implementación certificada de SWDM v4 ni una puntuación SCI. No incluye energía embebida, hardware, intensidad regional ni todas las interacciones de sesión.

La unidad funcional es una navegación fría al ingreso. El peso corresponde a la auditoría de transferencia de Lighthouse. La variación del CO₂e estimado deriva matemáticamente de esos bytes; no demuestra una variación equivalente de energía real. No se proyectan visitas anuales inexistentes ni compensaciones forestales realizadas.

Las emisiones vehiculares se calculan con distancia y factores energéticos del dominio: galones para combustibles líquidos, m³ para GNV y kWh para electricidad. Los factores quedan asociados a la entrega para evitar alterar retrospectivamente los reportes. Los árboles equivalentes son una referencia configurable, no compensación efectuada. Las metas de −15 % de distancia y −10 % de CO₂ requieren escenarios operativos comparables y no se garantizan en todos los casos.

## 6. Evidencias visuales de auditoría

Las 15 corridas finales conservan informes Lighthouse HTML/JSON y resumen por pantalla, obtenidos con `node scripts/audit-browser-performance.mjs` (AUDIT_RUNS=3), API real y perfiles fríos. La [captura Playwright del 29/11/2026](../../recursos/r4/playwright-20261129.png) muestra 87/87 pruebas de integración y no sustituye Lighthouse. La referencia histórica fría y el corte final tienen su propio conjunto de reportes; no se usan las corridas iniciales con caché caliente como comparativa fría.

## 7. Plan de cierre

`green-audit.yml` inicia Docker/API/PostGIS aislados, prepara el fixture, ejecuta LHCI con tres corridas del ingreso y luego tres por cada una de las cinco rutas, con sesión real para las autenticadas. Conserva artefactos durante 14 días y detiene su entorno aunque falle una etapa, sin ocultar errores. LHCI local aprobó Performance ≥80 y Accessibility 100 del ingreso. Se verificaron por lectura CI y Green audit remotas de una versión anterior; falta ejecutar el workflow actualizado. La siguiente validación operativa debe comprobar dispositivo de baja capacidad, energía atribuible e intensidad de carbono identificada; estos resultados no acreditan huella productiva.

## 8. Fuentes y límites de afirmación

La [guía de estándares](02%20Estandares%20Ingenieria%20de%20software%20V_1_0_0.md) relaciona las ocho áreas con calidad de producto y sostenibilidad. [GSF SCI](https://greensoftware.foundation/standards/sci/) requiere límites, energía, intensidad y unidad funcional; [W3C WSG](https://www.w3.org/TR/web-sustainability-guidelines/) orienta prácticas de diseño y operación. Las relaciones propuestas no constituyen certificación.

[← Volver al README principal](../../../README.md)
