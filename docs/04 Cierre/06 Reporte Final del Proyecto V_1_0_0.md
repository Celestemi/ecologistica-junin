[Volver al README principal](../../README.md)

# Reporte Final del Proyecto (Final Project Report)

- **Proyecto:** EcoLogística Junín — EcoLogística Huancayo.
- **Organización beneficiaria del caso académico:** DistriRápido S.A.C.
- **Curso:** Taller de Proyectos 2.
- **Periodo:** Evaluación final y cierre del proyecto — Semana 16.
- **Enfoque de gestión:** Híbrido — Predictivo y Adaptativo.
- **Fecha de corte técnico:** 29/11/2026.
- **Fecha de corte presupuestario referencial:** 30/11/2026.
- **Fecha de cierre formal:** Pendiente de registro y aprobación.
- **Versión:** 1.1.1.

## 0. Resumen ejecutivo

El proyecto EcoLogística Junín tiene como propósito desarrollar una plataforma tecnológica orientada a optimizar las operaciones logísticas de última milla, considerando criterios de eficiencia operativa, planificación de rutas y sostenibilidad ambiental en Huancayo, El Tambo y Chilca.

La solución integra funcionalidades de gestión de flotas, administración de pedidos, optimización de rutas, seguimiento de entregas, gestión de conductores, indicadores operativos y generación de reportes.

Durante la ejecución se aplicó un enfoque híbrido de gestión, combinando prácticas predictivas para la planificación del alcance, cronograma, presupuesto y riesgos, con prácticas adaptativas basadas en Scrum para el desarrollo incremental del producto.

Al corte evaluado, se dispone de resultados técnicos favorables respaldados por pruebas automatizadas, análisis de cobertura, validaciones de integración, escenarios sintéticos de optimización y pruebas de rendimiento local.

| Indicador ejecutivo | Resultado |
|---|---|
| Pruebas backend | 250/250 aprobadas |
| Pruebas frontend | 101/101 aprobadas |
| Pruebas Service Worker | 4/4 aprobadas |
| Pruebas E2E | 87/87 aprobadas |
| Cobertura combinada backend Linux | 87,68 % |
| Cobertura de líneas frontend | 83,36 % |
| Quality Gate SonarQube | Aprobado |
| Escenarios sintéticos de optimización | 3 factibles |
| Tiempo máximo observado de generación de rutas | 5,3258 segundos |
| Disponibilidad observada en prueba local | 100 % |
| Presupuesto referencial | USD 134.400 |
| Aceptación integral | Pendiente |
| Cierre administrativo | Pendiente |

El proyecto presenta un desempeño técnico favorable dentro de los escenarios evaluados. No obstante, permanecen pendientes la aceptación integral, la validación operativa de campo, la conciliación económica y la formalización del cierre administrativo.

**Estado general: Amarillo — producto técnicamente validado en los escenarios documentados, con cierre formal pendiente.**

## 1. Descripción General del Proyecto

### 1.1. Contexto y problemática

Las operaciones logísticas de última milla requieren una adecuada planificación de vehículos, pedidos, capacidades, horarios y recorridos de distribución.

Una planificación ineficiente puede incrementar las distancias recorridas, el consumo de combustible, los costos operativos y las emisiones de dióxido de carbono, además de afectar el cumplimiento de los horarios de entrega.

EcoLogística Junín aborda esta problemática mediante una plataforma web que incorpora mecanismos de optimización de rutas y herramientas de seguimiento operativo para el caso académico DistriRápido S.A.C.

### 1.2. Solución desarrollada

La solución tecnológica integra algoritmos genéticos (GA) aplicados al problema de enrutamiento de vehículos con ventanas de tiempo (VRPTW) y criterios de Green Vehicle Routing Problem (Green VRP).

La plataforma comprende los siguientes componentes funcionales:

| Componente | Descripción |
|---|---|
| Gestión de flota | Administración de vehículos y capacidades. |
| Gestión de pedidos | Registro, importación y administración de solicitudes de entrega. |
| Optimización de rutas | Generación de recorridos considerando restricciones operativas. |
| Reoptimización | Ajuste de rutas ante cambios en las condiciones de operación. |
| Visualización geográfica | Representación de rutas mediante mapas y alternativas tabulares. |
| Gestión de conductores | Acceso a información y funcionalidades asociadas a las entregas. |
| Seguimiento | Consulta del estado de pedidos y operaciones. |
| Indicadores logísticos | Evaluación de variables de desempeño y sostenibilidad. |
| Reportes | Generación de información consolidada y documentos PDF. |
| Seguridad | Gestión de usuarios, sesiones, permisos y controles de acceso. |

### 1.3. Ámbito geográfico

El ámbito predeterminado de la plataforma comprende los siguientes distritos:

| Distrito | Código UBIGEO |
|---|---|
| Huancayo | 120101 |
| Chilca | 120107 |
| El Tambo | 120114 |

La delimitación utiliza polígonos distritales referenciales procedentes de la capa institucional IGN/IDEP con fuente INEI, bajo el sistema de referencia WGS84/SRID 4326.

La validación espacial se realiza mediante PostGIS utilizando la operación ST_Covers, incluyendo los puntos ubicados en los bordes de los polígonos.

La procedencia institucional de la información geográfica no acredita por sí sola una demarcación legal definitiva ni la incorporación de restricciones municipales de circulación.

### 1.4. Enfoque de gestión del proyecto

El proyecto utiliza un enfoque híbrido que integra prácticas predictivas y adaptativas.

| Enfoque predictivo | Enfoque adaptativo |
|---|---|
| Acta de Constitución del Proyecto. | Product Backlog. |
| Definición del alcance y requisitos. | Historias de usuario. |
| Planificación del cronograma. | Sprint Planning. |
| Presupuesto referencial. | Desarrollo incremental. |
| Gestión de riesgos. | Revisión de incrementos. |
| Control de variaciones. | Pruebas y retroalimentación. |
| Gestión del valor ganado. | Radiadores de información. |
| Cierre administrativo. | Retrospectivas y mejora continua. |

La combinación de ambos enfoques permite establecer objetivos y restricciones de planificación, manteniendo flexibilidad durante el desarrollo y validación de la solución.

## 2. Resumen de Desempeño

### 2.1. Alcance (Predictivo y Adaptativo)

#### 2.1.1. Objetivos y criterios de éxito

De acuerdo con los criterios establecidos en el Acta de Constitución, el proyecto contempla los siguientes objetivos:

| Indicador | Meta establecida | Estado al corte |
|---|---|---|
| Reducción de distancia recorrida frente a secuencia de referencia | ≥15 % | Pendiente de consolidación comparativa. |
| Reducción mensual de emisiones de CO₂ | ≥10 % | Pendiente de validación operativa. |
| Cumplimiento de ventanas horarias | ≥90 % | Pendiente de consolidación del indicador. |
| Cobertura del MVP respecto a los siete agrupadores funcionales | ≥70 % | Pendiente de aceptación valorizada por agrupador. |
| Tiempo de generación de rutas | ≤45 segundos | Cumple en escenarios sintéticos evaluados. |
| Tiempo de reoptimización | ≤30 segundos | Cumple en escenarios sintéticos evaluados. |

Los siete agrupadores funcionales del Acta de Constitución se identifican como RF-01 a RF-07 y mantienen trazabilidad mediante MRF-01 a MRF-07.

La existencia de funcionalidades implementadas no acredita automáticamente el cumplimiento del porcentaje mínimo de aceptación del MVP.

#### 2.1.2. Evidencia de cumplimiento funcional

| Componente | Evidencia disponible | Estado |
|---|---|---|
| Flota | Operaciones verificadas mediante API y base de datos. | Verificado técnicamente |
| Pedidos | Registro, importación por lote y validación espacial. | Verificado técnicamente |
| Optimización | Tres escenarios sintéticos factibles. | Verificado técnicamente |
| Reoptimización | Tiempos inferiores al límite establecido. | Verificado técnicamente |
| Publicación de rutas | Pruebas de integridad y validación previa. | Verificado técnicamente |
| Seguimiento | Flujos de consulta y persistencia comprobados. | Verificado técnicamente |
| Reportes | Funcionalidades verificadas. | Verificado técnicamente |
| Permisos | Controles de autorización y privacidad evaluados. | Verificado técnicamente |
| Recuperación offline | Sincronización y recuperación de sesión comprobadas. | Verificado técnicamente |
| Aceptación integral | Requiere revisión y aprobación de RF/RNF. | Pendiente |

#### 2.1.3. Resultados de optimización de rutas

Se evaluaron tres escenarios sintéticos, cada uno compuesto por 150 pedidos y 15 vehículos.

| Indicador | Resultado |
|---|---:|
| Escenarios evaluados | 3 |
| Pedidos por escenario | 150 |
| Vehículos por escenario | 15 |
| Escenarios factibles | 3/3 |
| Asignaciones únicas por escenario | 150 |
| Tiempo mínimo de generación | 3,8362 s |
| Tiempo máximo de generación | 5,3258 s |
| Límite de generación | 45 s |
| Tiempo mínimo de reoptimización | 3,8243 s |
| Tiempo máximo de reoptimización | 5,4984 s |
| Límite de reoptimización | 30 s |

**Figura 1. Tiempo máximo observado frente al límite establecido**

```mermaid id="f5v8tq"
xychart-beta
    title "Desempeno de optimizacion de rutas"
    x-axis ["Generacion", "Reoptimizacion"]
    y-axis "Tiempo (segundos)" 0 --> 50
    bar [5.3258, 5.4984]
    bar [45, 30]
```

La primera serie representa los tiempos máximos observados y la segunda los límites establecidos.

Margen respecto al límite de generación:

$$Margen = 45 - 5.3258 = 39.6742\ segundos$$

Margen respecto al límite de reoptimización:

$$Margen = 30 - 5.4984 = 24.5016\ segundos$$

Los resultados evidencian tiempos inferiores a los límites establecidos dentro de los escenarios sintéticos evaluados.

Las mediciones se realizaron utilizando API ASGI, worker y PostGIS, con cobertura habilitada, OSRM desactivado y distancia geodésica.

Por tanto, los resultados no representan condiciones reales de tráfico ni acreditan la latencia WebSocket bajo una carga de 150 pedidos.

#### 2.1.4. Variaciones, causas e impacto

No se dispone de evidencia de cambios formalmente aprobados sobre la línea base del alcance ni de exenciones autorizadas.

Se identifican las siguientes diferencias entre los criterios originales y las evidencias disponibles:

| Criterio | Situación identificada | Impacto |
|---|---|---|
| TLS público | Configuración definitiva pendiente. | Limita la preparación para producción. |
| Staging automatizado | Requiere verificar los últimos cambios en el entorno remoto. | Limita la acreditación del despliegue. |
| Revisión por pares | Evidencia integral pendiente de consolidación. | Limita la acreditación completa del DoD. |
| Aceptación RF/RNF | Pendiente de aprobación formal. | Impide cerrar integralmente el alcance. |
| EN-002 | Implementación mediante worker propio. | No acredita el contrato original Celery/Redis. |
| Tráfico en tiempo real | OSRM no proporciona tráfico en vivo por sí mismo. | Limita la validación del criterio operativo. |
| Accesibilidad manual | Pruebas con lector de pantalla pendientes. | Limita la conformidad integral. |

El requisito EN-002 mantiene pendiente la demostración del contrato Celery/Redis con identificación de tarea mediante respuesta HTTP en menos de un segundo.

La implementación de una alternativa técnica no constituye automáticamente una modificación aprobada del requisito.

El crecimiento del código o la incorporación de nuevas funcionalidades tampoco constituye evidencia de rebaselining aprobado.

### 2.2. Calidad

#### 2.2.1. Requisitos y criterios de aceptación

La Definition of Done histórica contempla los siguientes criterios:

- Cobertura mínima del 80 % en las capas evaluadas.
- Ausencia de vulnerabilidades altas o críticas dentro del alcance analizado.
- Ausencia de deuda técnica bloqueante según los criterios configurados.
- Revisión por pares.
- Staging automatizado.
- Documentación actualizada de la API.
- Validación de requisitos funcionales y no funcionales.
- Aceptación de los incrementos correspondientes.

#### 2.2.2. Resultados de verificación y validación

| Tipo de prueba | Aprobadas | Fallidas | Omitidas |
|---|---:|---:|---:|
| Backend | 250 | 0 | 0 |
| Frontend | 101 | 0 | 0 |
| Service Worker | 4 | 0 | 0 |
| E2E | 87 | 0 | 0 |
| Total reportado | 442 | 0 | 0 |

Las 250 pruebas backend corresponden a la misma suite ejecutada en Linux/Python 3.11.18 y Windows/Python 3.14.8.

Las pruebas E2E comprenden 29 casos ejecutados en Chromium, Firefox y WebKit.

El total de 442 corresponde a la suma de los resultados reportados por categoría y no necesariamente a 442 escenarios funcionales únicos.

#### 2.2.3. Cobertura de código

| Componente | Líneas | Ramas | Combinada |
|---|---:|---:|---:|
| Backend Linux | 90,77 % | 75,87 % | 87,68 % |
| Backend Windows | 90,46 % | 76,01 % | 87,38 % |
| Frontend | 83,36 % | 74,32 % | No aplicable |

**Figura 2. Cumplimiento de los umbrales principales de cobertura**

```mermaid id="j8mx2w"
xychart-beta
    title "Cobertura frente al umbral establecido"
    x-axis ["Backend Linux", "Backend Windows", "Frontend"]
    y-axis "Cobertura (%)" 0 --> 100
    bar [87.68, 87.38, 83.36]
    line [80, 80, 80]
```

Los indicadores principales de cobertura combinada del backend y cobertura de líneas del frontend superan el umbral establecido del 80 %.

#### 2.2.4. Calidad y seguridad mediante análisis estático

| Indicador | Resultado |
|---|---|
| Quality Gate SonarQube | Aprobado |
| Cobertura global SonarQube | 85,2 % |
| Cobertura de código nuevo | 87,0 % |
| Vulnerabilidades conocidas reportadas por npm/pip | 0 |
| Hallazgos medios y altos de Bandit | 0 |
| Avisos de seguridad contextuales SonarQube | 10 pendientes |
| Regiones enfocables pendientes | 2 |

Los resultados corresponden a las herramientas, configuraciones y versiones evaluadas.

La aprobación del Quality Gate no constituye por sí sola una certificación de seguridad integral ni de cumplimiento completo de OWASP Top 10.

#### 2.2.5. Rendimiento y disponibilidad

| Indicador | Resultado observado |
|---|---:|
| Duración de la observación | 600,0064 segundos |
| Endpoints de negocio evaluados | 8 |
| Sondas de disponibilidad | 960 |
| Solicitudes de carga | 160 |
| Solicitudes de precondición | 8 |
| Solicitudes totales | 1.128 |
| Errores registrados | 0 |
| Disponibilidad observada | 100 % |
| Tiempo máximo de respuesta | 115,2933 ms |
| Concurrencia durante prueba de carga | 8 |
| LCP de ingreso | 810 ms |

Los resultados evidencian estabilidad durante la ejecución local evaluada.

La disponibilidad observada del 100 % corresponde exclusivamente a una muestra de aproximadamente diez minutos y no debe extrapolarse a periodos diarios, mensuales o anuales.

#### 2.2.6. Accesibilidad y experiencia de usuario

| Indicador | Resultado |
|---|---|
| Lighthouse Performance — medianas | 97–100 |
| Lighthouse Accessibility — medianas | 100 |
| Lighthouse Accessibility — corrida dashboard | 96 |
| Violaciones axe en estados evaluados | 0 detectadas |
| Navegación mediante teclado | Verificada |
| Árbol de accesibilidad | Verificado |
| Reflow equivalente al 200 % y 400 % | Verificado |
| Navegadores evaluados | Chromium, Firefox y WebKit |
| Contraste residual de nota geodésica | 2,45:1 |
| Prueba manual con lector de pantalla | Pendiente |

La corrida de accesibilidad del dashboard con resultado de 96 se relaciona con el contraste residual de la nota geodésica en la vista alternativa.

Las pruebas automatizadas no acreditan por sí solas la conformidad integral con WCAG.

#### 2.2.7. Evaluación referencial de estándares de calidad

| Referencia | Aspectos evaluados | Situación |
|---|---|---|
| ISO/IEC 25010 | Adecuación funcional, eficiencia de desempeño, seguridad, fiabilidad y aspectos de interacción. | Evidencia técnica parcial. |
| OWASP Top 10 | Autorización, sesiones, privacidad y controles de seguridad. | Validaciones parciales; revisión integral pendiente. |
| W3C/WCAG | Navegación, contraste, accesibilidad y reflow. | Validaciones automatizadas favorables; pruebas manuales pendientes. |
| Green Software | Optimización de recorridos y criterios de sostenibilidad. | Resultados ambientales operativos pendientes de consolidación. |

La relación con estos estándares constituye una evaluación referencial y no una certificación formal del producto.

#### 2.2.8. Requisitos eximidos o variaciones

No se dispone de registros que acrediten exenciones formalmente aprobadas.

Los requisitos pendientes deberán mantenerse dentro de la matriz de trazabilidad y aceptación hasta contar con evidencia suficiente o una modificación formalmente autorizada.

### 2.3. Cronograma

#### 2.3.1. Comparación de hitos planificados y reales

| Hito / Entrega | Enfoque | Fecha planificada | Fecha real acreditada | Variación / Impacto |
|---|---|---|---|---|
| Cierre de inicio e Iteración 1 | Predictivo con preparación adaptativa | Semanas 2/3 | No disponible como aceptación formal | No calculable en días. |
| Flota, pedidos y algoritmo genético — Iteración 2 | Adaptativo | Semana 7 | Funcionalidades verificadas al 29/11/2026 | Fecha real de cierre no acreditada. |
| Mapa, KPIs y tráfico — Iteración 3 | Adaptativo | Semana 11 | Evidencias técnicas disponibles al 29/11/2026 | Validación operativa pendiente. |
| Optimización avanzada y documentación — Iteración 4 | Híbrido | Semana 14 | Validación local del 29/11/2026 | Aceptación integral pendiente. |
| Evaluación final y sustentación | Híbrido | Semana académica 16 | Pendiente de ejecución y registro | No determinada. |
| Cierre administrativo | Predictivo | Según aprobación final | No registrada | Pendiente de formalización. |

Las fechas de validación técnica no deben utilizarse como sustitutos de las fechas reales de aceptación o cierre.

#### 2.3.2. Análisis del desempeño temporal

El proyecto dispone de resultados técnicos correspondientes a los principales componentes funcionales.

Sin embargo, la ausencia de fechas reales consolidadas, dependencias y una línea base detallada impide determinar cuantitativamente:

- Días de adelanto o atraso.
- Desviaciones por actividad.
- Impacto sobre la ruta crítica.
- Cumplimiento temporal definitivo.
- Índice de desempeño del cronograma (SPI).

El análisis detallado se desarrolla en el [Reporte de Variación](02%20Reporte%20de%20Variaci%C3%B3n%20V_1_0_0.md).

### 2.4. Costo

#### 2.4.1. Presupuesto referencial

| Componente | Presupuesto estimado (USD) |
|---|---:|
| Recursos humanos | 105.000,00 |
| Herramientas y licencias | 4.200,00 |
| Infraestructura cloud | 10.800,00 |
| Subtotal | 120.000,00 |
| Reserva de contingencia (12 %) | 14.400,00 |
| **BAC referencial** | **134.400,00** |

El modelo presupuestario contempla 3.000 horas planificadas y un tipo de cambio histórico de S/ 3,72 por dólar.

| Indicador | Resultado referencial |
|---|---:|
| Presupuesto en dólares | USD 134.400 |
| Equivalencia histórica en soles | S/ 499.968 |
| Horas planificadas | 3.000 h |
| Tarifa media referencial de recursos humanos | USD 35/h |
| Tolerancia presupuestaria propuesta (±5 %) | USD 6.720 |
| Límite inferior referencial | USD 127.680 |
| Límite superior referencial | USD 141.120 |

El presupuesto y la tolerancia constituyen referencias del ejercicio académico y requieren validación antes de considerarse una línea base formalmente aprobada.

#### 2.4.2. Desempeño económico

| Indicador | Resultado |
|---|---|
| BAC referencial | USD 134.400 |
| PV acumulado referencial al 30/11/2026 | USD 134.400 |
| Avance planificado referencial | 100 % |
| Valor ganado (EV) | No disponible |
| Costo real (AC) | No disponible |
| Variación del cronograma (SV) | No calculable |
| Variación del costo (CV) | No calculable |
| SPI | No calculable |
| CPI | No calculable |
| Estimación a la conclusión (EAC) | No calculable |
| Costo final real | No disponible |
| Consumo de contingencia | No acreditado |

#### 2.4.3. Análisis de variaciones e impacto

La ausencia de registros consolidados de horas ejecutadas, tarifas efectivas, gastos, devengos y obligaciones económicas impide determinar el costo final real del proyecto.

No se puede acreditar cuantitativamente ahorro, sobrecosto ni eficiencia económica.

Los costos logísticos de combustible calculados por el producto corresponden a indicadores operativos y no constituyen costos reales de desarrollo.

**Fuentes:**

- [Presupuesto del proyecto](../02%20Planificacion/04_presupuesto_del_proyecto_v_1_0_0.md).
- [Reporte de Análisis de Valor Ganado — EVM](03%20Reporte%20de%20An%C3%A1lisis%20de%20Valor%20Ganado%20-%20EVM%20V_1_0_0.md).

## 3. Resumen de Riesgos, Incidentes e Impedimentos

### 3.1. Consolidación de riesgos e incidentes

| ID / Descripción | Tipo | Impacto real o potencial | Respuesta aplicada | Estado |
|---|---|---|---|---|
| IMP-010 — Entorno de prueba no disponible | Impedimento histórico | Impedía ejecutar 14 casos B-08. | Habilitación de entorno PostGIS aislado. | Resuelto técnicamente |
| Historial y paginación | Incidente | Riesgo de pérdida u omisión de registros. | Corrección de cursores, edición y continuidad. | Corregido |
| Autorización e integridad | Defecto | Riesgo de operaciones fuera del ámbito autorizado. | Ajustes de permisos, revocación y concurrencia. | Corregido en escenarios evaluados |
| Privacidad | Defecto | Riesgo de exposición de información. | Ajustes de acceso y tratamiento de comprobantes. | Corregido en escenarios evaluados |
| Factibilidad y SLA | Riesgo operativo | Dependencia de carga, geografía y calidad de datos. | Validación de tres escenarios sintéticos. | Parcialmente mitigado |
| DEF-14 — Registros económicos y aceptación ausentes | Impedimento de gestión | Impide acreditar EVM y cierre administrativo. | Identificación explícita de información faltante. | Abierto |
| Seguridad contextual | Riesgo residual | Diez avisos pendientes de revisión. | Análisis estático y pruebas de seguridad. | Abierto |
| Accesibilidad integral | Riesgo residual | Contraste y lector de pantalla pendientes. | Pruebas automatizadas y correcciones visuales. | Abierto |
| Despliegue público | Riesgo técnico | TLS, secretos y validación remota pendientes. | Preparación de documentación y entorno local. | Abierto |

Los identificadores adicionales no formalizados deberán conciliarse con el registro oficial de riesgos antes de incorporarlos como nuevos registros.

El registro RIE-001 a RIE-010 complementa los riesgos e incidentes resumidos.

### 3.2. Recuperación, persistencia e integridad de datos

Durante la validación del 29/11/2026 se verificaron los siguientes resultados:

| Indicador | Resultado |
|---|---|
| Migraciones ejecutadas desde base vacía | 13 |
| Comportamiento de migraciones | Idempotente |
| Tablas de dominio verificadas | 15 |
| Pedidos persistentes tras reinicio | 11 |
| Planes persistentes | 1 |
| Comprobantes persistentes | 1 |
| Integridad mediante huellas | Coincidencia verificada |
| Sincronización automática de entrega | Verificada |
| Tiempo de sincronización observado | 3.697,7072 ms |
| Duplicidad en sincronización | No observada |

Las pruebas permitieron verificar la persistencia de información después del reinicio de la API y el frontend.

La corrección de configuración thread/greenlet permitió resolver el trazado incompleto de cobertura durante operaciones asíncronas.

La base temporal no fue reiniciada ni destruida durante dicha corrección.

Los resultados no acreditan recuperación ante pérdida completa de un volumen de almacenamiento ni constituyen una prueba integral de recuperación ante desastres.

### 3.3. Riesgos residuales y transferencia

| Riesgo residual | Acción propuesta | Responsable propuesto |
|---|---|---|
| Ausencia de aceptación integral | Consolidar matriz RF/RNF y formalizar aprobación. | Project Manager |
| Validación operativa incompleta | Ejecutar escenarios representativos de operación real. | Equipo técnico |
| Seguridad contextual | Revisar avisos pendientes y documentar resultados. | Equipo técnico |
| Accesibilidad manual | Ejecutar pruebas con lector de pantalla. | Equipo frontend |
| Infraestructura pública | Validar TLS, secretos y despliegue remoto. | DevOps y equipo técnico |
| Información económica incompleta | Conciliar costos, horas y obligaciones. | Project Manager |
| Recuperación ante desastres | Definir y validar procedimientos de respaldo y restauración. | Equipo técnico |

Los responsables constituyen propuestas que requieren confirmación antes de formalizar la transferencia.

## 4. Evaluación del Éxito y Cierre

### 4.1. Evaluación del cumplimiento de objetivos

| Dimensión | Evaluación al corte | Estado |
|---|---|---|
| Alcance funcional | Componentes principales verificados técnicamente. | Parcialmente acreditado |
| Optimización de rutas | Tres escenarios sintéticos factibles y tiempos inferiores al límite. | Cumple en escenarios evaluados |
| Calidad del software | Umbrales principales de cobertura superados. | Cumple en indicadores evaluados |
| Seguridad | Controles técnicos verificados con avisos contextuales pendientes. | Parcial |
| Accesibilidad | Validaciones automatizadas favorables. | Parcial |
| Sostenibilidad ambiental | Ahorros operativos mensuales pendientes de acreditación. | No determinado |
| Cronograma | Fechas reales de aceptación no consolidadas. | No determinado |
| Presupuesto | Modelo referencial disponible; costo real pendiente. | No determinado |
| Satisfacción de interesados | Sin medición registrada. | Pendiente |
| Cierre administrativo | Sin acta de aceptación formal. | Pendiente |

La evaluación distingue el éxito técnico de los escenarios evaluados del éxito integral del proyecto.

No se establece un porcentaje global de éxito debido a la ausencia de una metodología aprobada de ponderación y aceptación de los objetivos.

### 4.2. Satisfacción de los interesados (Stakeholders)

La satisfacción de los interesados constituye un indicador relevante para determinar la percepción de utilidad, calidad y cumplimiento de expectativas del producto.

No se dispone de resultados de encuestas, entrevistas de aceptación ni registros consolidados de satisfacción.

Se propone aplicar el siguiente instrumento:

| Criterio de evaluación | Escala propuesta |
|---|---|
| Facilidad de uso de la plataforma | 1–5 |
| Utilidad de las funcionalidades | 1–5 |
| Calidad de la información presentada | 1–5 |
| Rendimiento percibido | 1–5 |
| Adecuación a las necesidades logísticas | 1–5 |
| Satisfacción general | 1–5 |

Escala propuesta:

- 1: Muy insatisfecho.
- 2: Insatisfecho.
- 3: Neutral.
- 4: Satisfecho.
- 5: Muy satisfecho.

El índice de satisfacción normalizado respecto al puntaje máximo podrá calcularse mediante:

$$Indice = \frac{\sum Puntajes\ obtenidos}{Puntaje\ maximo\ posible} \times 100$$

Los resultados deberán incluir fecha de aplicación, número de participantes, criterios evaluados y observaciones.

La matriz de interesados identifica participantes y necesidades, pero no constituye una medición de satisfacción.

### 4.3. Satisfacción y reconocimiento del equipo

Durante la ejecución se desarrollaron actividades relacionadas con planificación, diseño, implementación, integración, pruebas y documentación.

Se propone reconocer las contribuciones del equipo en las siguientes áreas:

| Área de contribución | Reconocimiento propuesto |
|---|---|
| Gestión del proyecto | Coordinación, seguimiento y consolidación documental. |
| Desarrollo backend | Implementación de servicios, reglas de negocio e integridad de datos. |
| Desarrollo frontend | Implementación de interfaces y experiencia de usuario. |
| Optimización | Desarrollo y validación de mecanismos de generación de rutas. |
| Calidad | Ejecución de pruebas y corrección de defectos. |
| Infraestructura | Preparación de entornos y soporte de integración. |
| Documentación | Elaboración de evidencias y entregables. |

La asignación individual de reconocimientos deberá realizarse de acuerdo con las contribuciones efectivamente acreditadas.

No se dispone de una medición real de satisfacción del equipo ni de evidencia de una ceremonia formal de reconocimiento.

### 4.4. Transición operativa

La transición operativa tiene como finalidad facilitar la instalación, utilización, mantenimiento y continuidad de la solución tecnológica.

| Entregable de transición | Situación al corte |
|---|---|
| Código fuente del proyecto | Disponible en el repositorio. |
| Guía de instalación | Preparada. |
| Comandos de ejecución | Documentados. |
| Recorrido de demostración | Preparado. |
| Evidencias de pruebas | Disponibles parcialmente en los registros técnicos. |
| Validación de instalación por un tercero | Pendiente. |
| Configuración definitiva de producción | Pendiente. |
| Responsable receptor del producto | Pendiente de confirmación. |
| Responsable de soporte y mantenimiento | Pendiente de confirmación. |
| Aceptación de la transferencia | Pendiente. |

### 4.5. Cierre administrativo

El cierre administrativo comprende la verificación de entregables, aceptación formal, conciliación de obligaciones y conservación de las evidencias del proyecto.

| Actividad de cierre | Estado al corte |
|---|---|
| Consolidación del Reporte de Estado | En revisión |
| Consolidación del Reporte de Variación | En revisión |
| Consolidación del Reporte EVM | Parcial |
| Consolidación de Tableros de Control Híbridos | Parcial |
| Consolidación de Radiadores de Información | Parcial |
| Elaboración del Reporte Final del Proyecto | En revisión |
| Elaboración del Reporte Final de Lecciones Aprendidas | Pendiente de consolidación |
| Actualización de enlaces del README | Pendiente de verificación |
| Consolidación del video del proyecto | Pendiente de verificación |
| Ensayo de sustentación | Pendiente de acreditación |
| Conciliación económica | Pendiente |
| Aceptación formal del producto | Pendiente |
| Transferencia operativa | Pendiente |
| Acta de cierre | Pendiente |

El estado de los documentos corresponde a la información disponible durante la preparación del cierre y deberá actualizarse después de su revisión definitiva.

### 4.6. Criterios propuestos para formalizar el cierre

Para declarar formalmente concluido el proyecto se propone verificar las siguientes condiciones:

- Consolidación de los siete documentos de cierre.
- Validación de la trazabilidad entre requisitos y evidencias.
- Revisión de los riesgos e impedimentos abiertos.
- Aceptación del incremento final.
- Registro de requisitos pendientes o exenciones aprobadas.
- Conciliación de costos y obligaciones.
- Validación de la documentación de instalación y operación.
- Entrega del código fuente y documentación.
- Registro de satisfacción de los interesados.
- Consolidación de las lecciones aprendidas.
- Aprobación del acta de cierre.

### 4.7. Registro propuesto de aceptación y cierre

| Campo | Información |
|---|---|
| Proyecto | EcoLogística Junín — EcoLogística Huancayo |
| Producto | Plataforma web de optimización logística sostenible |
| Organización del caso académico | DistriRápido S.A.C. |
| Estado de aceptación | Pendiente de aprobación |
| Fecha de aceptación | No registrada |
| Fecha de cierre | No registrada |
| Responsable de aprobación | Pendiente de confirmación |
| Observaciones | Validaciones operativas, económicas y administrativas pendientes. |

Este registro constituye una estructura preparatoria y no reemplaza un acta formalmente aprobada.

## 5. Contribución a las Competencias del Proyecto

La ejecución del proyecto proporciona evidencias relacionadas con las competencias desarrolladas durante el curso Taller de Proyectos 2.

| Competencia | Evidencia relacionada |
|---|---|
| Competencia 2 — Aprendizaje experiencial y colaborativo | Desarrollo incremental, integración de componentes y resolución de impedimentos. |
| Competencia 3 — Perspectiva glocal | Aplicación de una solución tecnológica al contexto logístico de Huancayo, El Tambo y Chilca. |
| Competencia 4 — Comunicación | Documentación técnica, informes de gestión y preparación de la demostración. |
| Competencia 9 — Sostenibilidad | Incorporación de criterios de Green VRP y optimización de recorridos. |
| Competencia 12 — Diseño de soluciones | Implementación de una plataforma tecnológica con optimización, gestión y seguimiento logístico. |

La relación presentada identifica evidencias potenciales para la evaluación de competencias. La calificación y acreditación definitiva corresponden al docente evaluador.

## 6. Trazabilidad Documental

| Documento | Información relacionada |
|---|---|
| [Reporte de Estado](01%20Reporte%20de%20Estado%20V_1_0_0.md) | Estado general, alcance, riesgos y pendientes. |
| [Reporte de Variación](02%20Reporte%20de%20Variaci%C3%B3n%20V_1_0_0.md) | Comparación de resultados planificados y reales. |
| [Reporte EVM](03%20Reporte%20de%20An%C3%A1lisis%20de%20Valor%20Ganado%20-%20EVM%20V_1_0_0.md) | Presupuesto y desempeño económico. |
| [Tableros de Control Híbridos](04%20Tableros%20de%20Control%20-%20H%C3%ADbridos%20V_1_0_0.md) | Indicadores ejecutivos y gráficos de desempeño. |
| [Radiadores de Información](05%20Radiadores%20de%20Informaci%C3%B3n%20V_1_0_0.md) | Seguimiento adaptativo y mejora continua. |
| [Reporte Final de Lecciones Aprendidas](07%20Reporte%20Final%20de%20Lecciones%20Aprendidas%20V_1_0_0.md) | Experiencias y recomendaciones para futuros proyectos. |

## 7. Conclusiones Finales

1. El proyecto EcoLogística Junín permitió desarrollar una plataforma tecnológica orientada a la optimización de operaciones logísticas de última milla, incorporando funcionalidades de gestión de flotas, pedidos, rutas, entregas e indicadores.

2. La aplicación de un enfoque híbrido permitió combinar prácticas de planificación predictiva con mecanismos adaptativos de desarrollo incremental y validación técnica.

3. Los resultados de optimización evidencian la factibilidad de los tres escenarios sintéticos evaluados, con 150 pedidos y 15 vehículos por escenario, obteniendo tiempos máximos de generación y reoptimización inferiores a los límites establecidos.

4. Las pruebas automatizadas reportaron 442 resultados aprobados contabilizados por categoría, sin fallos ni omisiones, dentro de las suites evaluadas.

5. Los indicadores principales de cobertura superaron el umbral del 80 %, alcanzando una cobertura combinada de 87,68 % en backend Linux, 87,38 % en backend Windows y una cobertura de líneas de 83,36 % en frontend.

6. Las pruebas de rendimiento local registraron 1.128 solicitudes sin errores y un tiempo máximo de respuesta de 115,2933 ms, bajo las condiciones específicas de la evaluación.

7. Los resultados técnicos favorables no acreditan automáticamente el cumplimiento integral de los objetivos ambientales, la aceptación de todos los requisitos ni la preparación definitiva para producción.

8. El presupuesto referencial de USD 134.400 constituye una base para el análisis académico; sin embargo, la ausencia de registros de costos reales y valor ganado impide determinar el desempeño económico definitivo.

9. La formalización del cierre requiere completar las validaciones operativas, consolidar las evidencias de gestión, medir la satisfacción de los interesados y registrar la aceptación del producto.

10. Las experiencias obtenidas durante el desarrollo constituyen una base para fortalecer la gestión de proyectos tecnológicos, la calidad del software, la trazabilidad documental y la mejora continua.

## 8. Recomendaciones

- Completar la aceptación integral de los requisitos funcionales y no funcionales.
- Validar la solución en condiciones operativas representativas.
- Consolidar los indicadores de reducción de distancia y emisiones de CO₂.
- Verificar el cumplimiento de ventanas horarias mediante datos comparables.
- Completar las pruebas manuales de accesibilidad.
- Revisar los avisos de seguridad contextuales pendientes.
- Validar la configuración definitiva de infraestructura pública.
- Mantener las pruebas automatizadas y los umbrales de cobertura.
- Consolidar los registros económicos y actualizar los indicadores EVM.
- Formalizar la transferencia operativa y el cierre administrativo.
- Documentar las lecciones aprendidas para futuros proyectos tecnológicos.

---

[Volver al README principal](../../README.md)
