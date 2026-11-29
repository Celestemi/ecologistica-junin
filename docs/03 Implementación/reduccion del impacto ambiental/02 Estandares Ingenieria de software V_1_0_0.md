# Estándares de ingeniería de software y guía de desarrollo verde

**Proyecto:** EcoLogística Huancayo  
**Versión:** 1.1.0  
**Fecha:** 28 de noviembre de 2026  
**Stack:** React, TypeScript, Vite, FastAPI, SQLAlchemy asíncrono, PostgreSQL/PostGIS

## 1. Propósito y alcance

Relacionar las ocho áreas de eficiencia con calidad de producto, sostenibilidad digital y prácticas verificables. La guía se aplica al stack real; los ejemplos MERN de la consigna no constituyen tecnologías del proyecto. Las mediciones locales y estimaciones de transferencia no equivalen a certificación ambiental ni a medición de energía.

## 2. Relación con los estándares y marcos

### 2.1 ISO/IEC 25010:2023 — modelo de calidad del producto

Se relacionan eficiencia de desempeño, mantenibilidad, fiabilidad, seguridad e interacción con el usuario con presupuestos de carga, modularidad, recuperación offline, permisos y accesibilidad. La relación es una guía de evaluación, no una certificación del producto.

### 2.2 Principios de Green Software Foundation

Se reduce trabajo y transferencia evitables mediante paginación, carga diferida, caché selectiva y cómputo acotado. El proyecto no dispone de medidor energético ni intensidad eléctrica regional/horaria. Por ello no declara una puntuación SCI ni programación consciente de carbono. El indicador digital del informe compañero usa factores didácticos explícitos y bytes observados.

### 2.3 W3C Web Sustainability Guidelines (WSG)

Las prácticas relacionadas incluyen medios adecuados, reducción de transferencia, reutilización de recursos, accesibilidad, privacidad y presupuestos de rendimiento. No se atribuyen números de pautas no contrastados ni conformidad integral con WSG.

## 3. Buenas prácticas de backend y datos

### 3.1 Consultas PostgreSQL/PostGIS y SQLAlchemy

Seleccionar columnas necesarias, cargar relaciones explícitamente y revisar cardinalidad para evitar N+1. Usar límites y orden estable en listados; conservar filtros en SQL. Los índices de jornada, solución activa, bitácora y geometría se aplican mediante migraciones idempotentes. Los planes de consulta sobre datos sintéticos no sustituyen el perfil de producción. No ejecutar restauraciones destructivas de fixtures fuera de bases descartables identificadas.

### 3.2 Cómputo y dependencias de red

Ejecutar el algoritmo genético en worker acotado, incluir preparación OSRM en el presupuesto, agrupar matrices por bloques y tratar timeout/saturación como errores recuperables. Diferenciar distancia vial y geodésica. Preservar factibilidad, asignación única y entregas completadas al reoptimizar. El escenario sintético 150 × 15 no garantiza los mismos tiempos en cualquier distribución geográfica.

### 3.3 API, seguridad y almacenamiento

Mantener RBAC en servidor, respuestas privadas sin caché compartida, validación de payloads y ausencia de trazas sensibles. Respetar unidades de combustible y factores históricos. Conservar transacciones y bloqueo de migraciones. El perfil público exige HTTPS y secretos externos; las comprobaciones locales HTTP no acreditan TLS de producción.

## 4. Buenas prácticas de frontend

Usar `React.lazy`/`Suspense` para módulos secundarios, CSS cartográfico bajo demanda y dependencias justificadas. Cancelar lecturas obsoletas. Versionar assets y Service Worker; no cachear API o teselas. IndexedDB conserva solo datos del ámbito del conductor y operaciones pendientes con identificador estable. No reemplazar la cola completa al confirmar una operación. Mantener etiquetas, foco, controles principales de 48 px y alternativa tabular del mapa.

## 5. Integración continua y calidad

`ci.yml` instala con lockfiles, ejecuta lint, análisis estático, build, auditorías de dependencias/secretos y comprobaciones de SW y enlaces. `tests.yml` integra PostGIS, pytest, Vitest y Playwright en tres navegadores, almacena reportes y puede exigir Sonar. `deploy-production.yml` depende de calidad y pruebas; usa Secrets, copia de seguridad, migraciones y comprobación HTTPS. `green-audit.yml` ejecuta tres mediciones Lighthouse y conserva los informes. No se acredita ejecución remota de estos workflows.

### 5.1 Presupuesto de rendimiento

| Indicador | Criterio | Resultado local y alcance |
|---|---|---|
| Lighthouse Performance | ≥80/100 en ingreso | Mediana 99/100 de tres ejecuciones móviles. |
| Lighthouse Accessibility | 100 en ingreso | Mediana 100/100; no equivale a conformidad WCAG completa. |
| FCP / LCP | Registrar y controlar regresiones | 810.0 / 1951.0 ms, ingreso frío con throttling simulado. |
| TBT / CLS | Registrar y controlar regresiones | 0.0 ms / 0.0000. |
| API ordinaria | Media <500 ms en escenario probado | Diez sondas por navegador; cifras y ventana en informe Playwright. |
| Generación / reoptimización | ≤45 s / ≤30 s | Escenario sintético reproducible, OSRM desactivado; alcance detallado en informe Playwright. |
| CO₂e digital | Método y unidades explícitos | 0.023694 g/visita modelados por transferencia; no energía medida. |

## 6. Matriz de mapeo: estándares, optimizaciones y evidencia

| Área | Calidad de producto relacionada | GSF/WSG relacionado | Evidencia en EcoLogística | Límite |
|---|---|---|---|---|
| Consultas e índices | Eficiencia, mantenibilidad | Menor procesamiento | Proyecciones, filtros e índices migrados; EXPLAIN en datos sintéticos | No carga productiva. |
| Paginación | Eficiencia, capacidad | Entrega de datos necesaria | Jornada e historiales paginados | Perfil con volumen operativo pendiente. |
| Medios | Eficiencia, interacción | Optimización de medios | SVG; comprobantes privados y limitados | No hay banners raster propios que convertir. |
| Carga diferida | Desempeño, modularidad | Menor descarga inicial | Pantallas y CSS cartográfico bajo demanda | La precarga offline consume bytes adicionales. |
| Dependencias | Mantenibilidad, seguridad | Eficiencia de recursos | Runtime/dev separados; imagen sin paquetes geográficos innecesarios | SCA puntual no garantiza ausencia futura de avisos. |
| Solicitudes/cómputo | Desempeño, fiabilidad | Eficiencia energética | AbortController, WebSocket, OSRM Table y worker | No energía medida ni prueba de carga hostil. |
| Caché | Desempeño, seguridad | Reutilización de transferencia | SW versionado, assets inmutables, API privada | Caché fría no representa todas las sesiones. |
| Compresión | Desempeño, capacidad | Eficiencia de red | Gzip, ETag y límites de respuesta | No se atribuye Brotli. |

## 7. Criterios de aceptación para la siguiente revisión

Conservar verificaciones reproducibles sin ocultar fallos, evaluar pantallas autenticadas con cartografía externa y dispositivos lentos, y completar lector de pantalla/zoom. Para afirmar huella de operación se necesitan energía atribuible, intensidad de carbono identificada y unidad funcional acordada. La aceptación del equipo, revisión por par y despliegue público requieren registros reales. Los resultados de transporte y software deben mantenerse separados.

## 8. Referencias

- [ISO/IEC 25010:2023](https://www.iso.org/standard/78176.html).
- [Green Software Foundation — SCI](https://greensoftware.foundation/standards/sci/).
- [W3C Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/).
- [Informe de reducción del impacto ambiental](01%20Informe%20de%20reduccion%20del%20impacto%20ambiental%20V_1_0_0.md).

[← Volver al README principal](../../../README.md)
