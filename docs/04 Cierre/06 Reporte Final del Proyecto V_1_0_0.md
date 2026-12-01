[Volver al README principal](../../README.md)

# Reporte Final del Proyecto (Final Project Report)

- **Proyecto:** EcoLogística Junín — EcoLogística Huancayo.
- **Organización beneficiaria del caso académico:** DistriRápido S.A.C.
- **Curso:** Taller de Proyectos 2.
- **Periodo:** Evaluación final y cierre del proyecto — Semana 16.
- **Enfoque de gestión:** Híbrido — Predictivo y Adaptativo.
- **Fecha de corte técnico:** 29/11/2026.
- **Fecha de corte presupuestario referencial:** 30/11/2026.
- **Responsable de gestión:** Project Manager.
- **Versión:** 1.1.1.
- **Estado del documento:** Finalizado y revisado.

## 0. Resumen ejecutivo

El proyecto EcoLogística Junín tiene como propósito desarrollar una plataforma tecnológica orientada a optimizar las operaciones logísticas de última milla, considerando criterios de eficiencia operativa, planificación de rutas y sostenibilidad ambiental en Huancayo, El Tambo y Chilca.

La solución integra funcionalidades de gestión de flotas, administración de pedidos, optimización de rutas, seguimiento de entregas, gestión de conductores, indicadores operativos y generación de reportes.

Durante la ejecución se aplicó un enfoque híbrido de gestión, combinando prácticas predictivas para la planificación del alcance, cronograma, presupuesto y riesgos, con prácticas adaptativas basadas en Scrum para el desarrollo incremental del producto.

Los resultados técnicos obtenidos se encuentran respaldados por pruebas automatizadas, análisis de cobertura, validaciones de integración, escenarios sintéticos de optimización y pruebas de rendimiento local.

| Indicador ejecutivo | Resultado |
|---|---|
| Pruebas backend | 250/250 aprobadas |
| Pruebas frontend | 101/101 aprobadas |
| Pruebas Service Worker | 4/4 aprobadas |
| Pruebas E2E | 87/87 aprobadas |
| Resultados aprobados por categoría | 442 |
| Cobertura combinada backend Linux | 87,68 % |
| Cobertura de líneas frontend | 83,36 % |
| Quality Gate SonarQube | Aprobado |
| Escenarios sintéticos de optimización | 3 factibles |
| Tiempo máximo observado de generación de rutas — Linux | 5,3258 segundos |
| Disponibilidad observada en prueba local | 100 % |
| Presupuesto referencial | USD 134.400,00 |
| Avance planificado / ganado simulado | 100,00 % / 98,00 % |
| Costo acumulado simulado / proyección final | USD 130.000,00 / USD 132.707,21 |
| Cumplimiento ágil simulado | 77 de 94 SP (81,91 %) y 20 de 25 actividades (80,00 %) |
| Satisfacción y Mood Chart final (ejemplos ilustrativos) | 90,00 % / 4,00 de 5 |
| Documentos de cierre elaborados | 7/7 |
| Revisión documental | Completada |
| Aceptación integral del producto | No acreditada formalmente |

El proyecto presenta un desempeño técnico favorable dentro de los escenarios evaluados. Las limitaciones relacionadas con la validación operativa de campo, conciliación económica, aceptación formal y despliegue productivo se encuentran identificadas y documentadas.

La documentación correspondiente a la evaluación final y cierre del proyecto de la semana 16 se encuentra finalizada, consolidada y revisada.

**Estado documental: Finalizado.**

**Estado técnico: Favorable dentro de los escenarios evaluados.**

**Semáforo de gestión:** 🟡 Estado general y cronograma; 🟢 costos del escenario simulado; ⚪ costos reales sin acreditar.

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

El Acta de Constitución establece las metas de distancia, CO₂, ventanas horarias y cobertura del MVP. La tabla explicita los supuestos del ejercicio y conserva los resultados de las pruebas sintéticas como evidencia técnica diferenciada.

| Indicador | Línea base o referencia | Meta | Resultado simulado y fórmula | Interpretación y cumplimiento |
| --- | --- | --- | --- | --- |
| Reducción de distancia | 300 km/jornada en ruta secuencial | ≥15 % | 249 km/jornada; (300 − 249) / 300 × 100 = 17,00 % | Cumple en el escenario, con 51 km menos por jornada. |
| Reducción mensual de CO₂ vehicular | 600 L de diésel en 20 jornadas; 1.618,32 kg de CO₂ | ≥10 % | 498 L; 1.343,20 kg de CO₂. (600 − 498) / 600 × 100 = 17,00 % con el mismo factor | Cumple en el mes simulado. Reducción de 275,11 kg calculada antes de redondear. |
| Cobertura funcional del MVP | 0 de 7 agrupadores como punto de partida del modelo | ≥70 % | 5 de 7 agrupadores completos en el ejercicio; 5 / 7 × 100 ≈ 71,43 % | Cumple según la regla referencial de peso igual. Aceptación formal sin acreditar. |
| Cumplimiento de ventanas horarias | 78,00 % de puntualidad supuesto en el Acta (22,00 % fuera de ventana) | ≥90 % | 141 de 150 entregas puntuales; 141 / 150 × 100 = 94,00 % | Cumple en el ejemplo del Tablero. Brecha favorable de 4,00 pp respecto a la meta. |
| Satisfacción de interesados | 80,00 % de favorabilidad como referencia del escenario | ≥80,00 % (umbral del ejercicio) | 9 valoraciones favorables de 10 en el ejemplo ilustrativo; 9 / 10 × 100 = 90,00 % | Cumple en el ejemplo. Medición y criterio de aceptación formal sin acreditar. |
| Percepción del equipo · Mood Chart | 2,75/5 en el Sprint 1 ilustrativo (55,00 % de la escala) | ≥4,00/5 (umbral del ejercicio) | Final de 4,00/5; 4 / 5 × 100 = 80,00 % de la escala | Alcanza el umbral del ejercicio. Mejora de 1,25 puntos en la escala de 1 a 5. |

Para el ejemplo ambiental se mantiene la jornada del Acta con 300 km y 30 L de diésel en la línea base, y 249 km en la variante optimizada. Se supone el mismo rendimiento de 10 km/L para ambas rutas y 20 jornadas comparables al mes, con igual demanda, flota y condiciones. El consumo optimizado es 24,90 L por jornada. La metodología vehicular de RN-006 convierte litros a galones y aplica 10,21 kg de CO₂ por galón de diésel.

$$CO_{2,\ mes} = \frac{Litros\ por\ jornada \times Jornadas}{3.78541\ L/gal}\times 10.21\ kg\ CO_2/gal$$

Los cálculos usan los valores sin redondear. La comparación se refiere al CO₂ vehicular. La estimación de CO₂e digital por transferencia de datos corresponde a otra unidad funcional.

El Acta también ilustra la puntualidad con una muestra de 1.500 entregas y un resultado objetivo del 92,00 %. El 94,00 % del Tablero corresponde al ejemplo independiente de 150 entregas y se compara con la meta del 90,00 %. Para el MVP, los siete agrupadores del Acta conservan la trazabilidad MRF-01 a MRF-07. El umbral equivale a completar al menos cinco agrupadores de igual peso, con todas las condiciones de cada uno dentro del ejercicio.

[Acta de Constitución](../01%20Inicio/02.%20Acta%20de%20constituci%C3%B3n%20V_1_0_0.md) · [Reglas de negocio RN-006 y RN-008](../01%20Inicio/09.%20Reglas%20de%20negocio%20V_1_0_4.md) · [Informe de reducción del impacto ambiental](../03%20Implementaci%C3%B3n/reduccion%20del%20impacto%20ambiental/01%20Informe%20de%20reduccion%20del%20impacto%20ambiental%20V_1_0_0.md)

#### 2.1.2. Evidencia de cumplimiento funcional

| Componente | Evidencia disponible | Resultado |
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
| Aceptación integral | Evidencias técnicas de RF/RNF. | Aceptación formal no acreditada |

**Desempeño adaptativo del escenario académico**

| Sprint | SP comprometidos | SP completados / velocidad | Actividades comprometidas | Actividades completadas / Throughput | Cumplimiento SP | Cumplimiento por actividades | WIP cierre / máximo | Cycle Time medio (días) | Lead Time medio (días) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 20 | 17 | 6 | 5 | 85,00 % | 83,33 % | 1 / 3 | 1,80 | 3,60 |
| 2 | 34 | 26 | 5 | 4 | 76,47 % | 80,00 % | 1 / 4 | 2,75 | 4,25 |
| 3 | 20 | 16 | 6 | 4 | 80,00 % | 66,67 % | 1 / 4 | 2,50 | 4,00 |
| 4 | 20 | 18 | 8 | 7 | 90,00 % | 87,50 % | 1 / 4 | 1,71 | 4,00 |
| Consolidado | 94 | 77 | 25 | 20 | 81,91 % | 80,00 % | No aplica | 2,10 | 3,95 |

El cumplimiento global se calcula como 77 / 94 × 100 ≈ 81,91 % por SP y 20 / 25 × 100 = 80,00 % por actividades. La velocidad promedio es 77 / 4 = 19,25 SP por sprint y el Throughput promedio es 20 / 4 = 5 actividades por sprint. El WIP cuenta actividades iniciadas y pendientes. Los tiempos se promedian sobre actividades completadas y se expresan en días calendario. El consolidado usa las 20 actividades terminadas como denominador. Los WIP de cohortes y fechas diferentes se reportan por sprint.

Los cortes documentales de los sprints 1 y 2 registran 20 y 34 SP comprometidos, respectivamente, y 0 SP en Done en cada corte. Las cifras simuladas proceden del escenario de 25 actividades de los Tableros Híbridos y los Radiadores.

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

**Figura 1. Tiempo máximo observado en Linux frente al límite establecido**

```mermaid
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

| Indicador | Límite | Tiempo máximo observado | Margen porcentual respecto al límite |
|---|---:|---:|---:|
| Generación | 45 s | 5,3258 s | 88,16 % |
| Reoptimización | 30 s | 5,4984 s | 81,67 % |

Los tiempos de la tabla corresponden a Linux y cumplen los límites establecidos. En las tres comparaciones sintéticas documentadas, las reducciones observadas fueron de 27,2137 % a 38,8260 % en distancia y de 27,2018 % a 38,7933 % en CO₂ estimado. Las líneas base secuenciales por escenario fueron 432,5683, 433,5788 y 396,3366 km. [Análisis del Sprint 4](../03%20Implementaci%C3%B3n/Sprint%204/03%20Analisis%20PlayWrigth%20V_1_0_0.md)

Las mediciones se realizaron utilizando API ASGI, worker y PostGIS, con cobertura habilitada, OSRM desactivado y distancia geodésica.

Por tanto, los resultados no representan condiciones reales de tráfico ni acreditan la latencia WebSocket bajo una carga de 150 pedidos.

#### 2.1.4. Variaciones, causas e impacto

No se dispone de evidencia de cambios formalmente aprobados sobre la línea base del alcance ni de exenciones autorizadas.

El análisis final identifica las siguientes diferencias entre los criterios originales y las evidencias disponibles:

| Criterio | Situación identificada | Impacto |
|---|---|---|
| TLS público | Configuración productiva no acreditada. | Limita la preparación para producción. |
| Staging automatizado | Últimos cambios sin validación remota acreditada. | Limita la acreditación del despliegue. |
| Revisión por pares | Evidencia integral insuficiente. | Limita la acreditación completa del DoD. |
| Aceptación RF/RNF | Aprobación formal no registrada. | Restringe la acreditación integral del alcance. |
| EN-002 | Implementación mediante worker propio. | No acredita el contrato original Celery/Redis. |
| Tráfico en tiempo real | OSRM no proporciona tráfico en vivo por sí mismo. | Limita la validación del criterio operativo. |
| Accesibilidad manual | Sin evidencia de pruebas con lector de pantalla. | Limita la conformidad integral. |

El requisito EN-002 presenta una diferencia técnica respecto al contrato original Celery/Redis con identificación de tarea mediante respuesta HTTP en menos de un segundo.

La implementación de una alternativa técnica no constituye automáticamente una modificación aprobada del requisito.

El crecimiento del código o la incorporación de nuevas funcionalidades tampoco constituye evidencia de rebaselining aprobado.

Las diferencias identificadas se encuentran documentadas como limitaciones y riesgos residuales del producto.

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
| **Total reportado** | **442** | **0** | **0** |

Las 250 pruebas backend corresponden a la misma suite ejecutada en Linux/Python 3.11.18 y Windows/Python 3.14.8.

Las pruebas E2E comprenden 29 casos ejecutados en Chromium, Firefox y WebKit.

El total de 442 corresponde a la suma de los resultados reportados por categoría y no necesariamente a 442 escenarios funcionales únicos.

**Figura 2. Distribución de resultados de pruebas aprobadas**

```mermaid
pie showData
    title Resultados de pruebas aprobadas
    "Backend" : 250
    "Frontend" : 101
    "Service Worker" : 4
    "E2E" : 87
```

La tasa de aprobación dentro de los resultados reportados corresponde al 100 %.

$$Tasa\ de\ aprobacion = \frac{442}{442}\times100 = 100\%$$

#### 2.2.3. Cobertura de código

| Componente | Líneas | Ramas | Combinada |
|---|---:|---:|---:|
| Backend Linux | 90,77 % | 75,87 % | 87,68 % |
| Backend Windows | 90,46 % | 76,01 % | 87,38 % |
| Frontend | 83,36 % | 74,32 % | No aplicable |

**Figura 3. Cumplimiento de los umbrales principales de cobertura**

```mermaid
xychart-beta
    title "Cobertura frente al umbral establecido"
    x-axis ["Backend Linux", "Backend Windows", "Frontend"]
    y-axis "Cobertura (%)" 0 --> 100
    bar [87.68, 87.38, 83.36]
    line [80, 80, 80]
```

| Indicador principal | Meta | Resultado | Diferencia |
|---|---:|---:|---:|
| Backend Linux — combinada | 80 % | 87,68 % | +7,68 pp |
| Backend Windows — combinada | 80 % | 87,38 % | +7,38 pp |
| Frontend — líneas | 80 % | 83,36 % | +3,36 pp |

Los indicadores principales de cobertura combinada del backend y cobertura de líneas del frontend superan el umbral establecido del 80 %.

La cobertura de ramas se presenta de manera diferenciada y no debe confundirse con los indicadores principales utilizados en la comparación.

#### 2.2.4. Calidad y seguridad mediante análisis estático

| Indicador | Resultado |
|---|---|
| Quality Gate SonarQube | Aprobado |
| Cobertura global SonarQube | 85,2 % |
| Cobertura de código nuevo | 87,0 % |
| Vulnerabilidades conocidas reportadas por npm/pip | 0 |
| Hallazgos medios y altos de Bandit | 0 |
| Avisos de seguridad contextuales SonarQube | 10 sin resolución acreditada |
| Regiones enfocables observadas | 2 |

Los resultados corresponden a las herramientas, configuraciones y versiones evaluadas.

La aprobación del Quality Gate no constituye por sí sola una certificación de seguridad integral ni de cumplimiento completo de OWASP Top 10.

Los hallazgos residuales se incorporan como recomendaciones para el mantenimiento y evolución del producto.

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

$$Disponibilidad\ observada = \frac{960}{960}\times100 = 100\%$$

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
| Prueba manual con lector de pantalla | Sin evidencia de ejecución |

La corrida de accesibilidad del dashboard con resultado de 96 se relaciona con el contraste residual de la nota geodésica en la vista alternativa.

Las pruebas automatizadas no acreditan por sí solas la conformidad integral con WCAG.

Los resultados obtenidos constituyen una base favorable para la continuidad de las mejoras de accesibilidad.

#### 2.2.7. Evaluación referencial de estándares de calidad

| Referencia | Aspectos evaluados | Resultado |
|---|---|---|
| ISO/IEC 25010 | Adecuación funcional, eficiencia de desempeño, seguridad, fiabilidad y aspectos de interacción. | Evidencias técnicas documentadas dentro del alcance evaluado. |
| OWASP Top 10 | Autorización, sesiones, privacidad y controles de seguridad. | Validaciones técnicas parciales. |
| W3C/WCAG | Navegación, contraste, accesibilidad y reflow. | Validaciones automatizadas favorables. |
| Green Software | Optimización de recorridos y criterios de sostenibilidad. | Criterios incorporados en el diseño de la solución. |

La relación con estos estándares constituye una evaluación referencial y no una certificación formal del producto.

#### 2.2.8. Requisitos eximidos o variaciones

No se dispone de registros que acrediten exenciones formalmente aprobadas.

Los requisitos cuya aceptación integral no se encuentra acreditada permanecen identificados dentro de la trazabilidad del proyecto.

La documentación final conserva estas diferencias como parte del análisis de resultados, limitaciones y recomendaciones para la evolución del producto.

### 2.3. Cronograma

#### 2.3.1. Comparación de hitos planificados y reales

| Hito / Entrega | Enfoque | Fecha planificada de referencia | Fecha de finalización simulada | Variación simulada | Situación documentada |
|---|---|---|---|---:|---|
| Iteración 1 | Predictivo con preparación adaptativa | 14/09/2026 (semana 3) | 16/09/2026 | +2 días | Documentación de inicio e iteración. |
| Iteración 2 | Adaptativo | 12/10/2026 (semana 7) | 15/10/2026 | +3 días | Funcionalidades verificadas al 29/11/2026. |
| Iteración 3 | Adaptativo | 09/11/2026 (semana 11) | 12/11/2026 | +3 días | Evidencias técnicas disponibles al 29/11/2026. |
| Iteración 4 | Híbrido | 30/11/2026 (semana 14) | 02/12/2026 | +2 días | Resultados técnicos de la validación local del 29/11/2026. |
| Evaluación final y sustentación | Híbrido | 15/12/2026 (referencia simulada) | 16/12/2026 | +1 día | Entregables preparados para la evaluación. |
| Cierre documental | Predictivo | 14/12/2026 (semana 16, referencia simulada) | 14/12/2026 | 0 días | Siete informes elaborados y revisados. |
| Cierre administrativo formal | Predictivo | Según aprobación final | — | — | Acta de aceptación sin acreditar. |

#### 2.3.2. Análisis del desempeño temporal

Las desviaciones simuladas se calculan en días calendario restando la fecha planificada de la fecha simulada. Las fechas de validación técnica conservan su alcance documental. La cuantificación del atraso histórico y de la ruta crítica requiere fechas reales y dependencias verificables.

El cronograma permanece en amarillo. El SPI simulado de 0,98 supera el umbral de alerta de 0,95 y refleja una brecha de 2,00 puntos porcentuales entre el avance ganado y el planificado. Las variaciones por fecha se calculan por separado. [Reporte de Variación](02%20Reporte%20de%20Variaci%C3%B3n%20V_1_0_0.md)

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

**Figura 4. Distribución del presupuesto referencial**

```mermaid
pie showData
    title Presupuesto referencial del proyecto
    "Recursos humanos" : 105000
    "Herramientas y licencias" : 4200
    "Infraestructura cloud" : 10800
    "Contingencia" : 14400
```

El modelo presupuestario contempla 3.000 horas planificadas y un tipo de cambio histórico de S/ 3,72 por dólar.

| Indicador | Resultado referencial |
|---|---:|
| Presupuesto en dólares | USD 134.400 |
| Equivalencia histórica en soles | S/ 499.968 |
| Horas planificadas | 3.000 h |
| Tarifa media referencial de recursos humanos | USD 35/h |
| Tolerancia presupuestaria de referencia (±5 %) | USD 6.720 |
| Límite inferior referencial | USD 127.680 |
| Límite superior referencial | USD 141.120 |

El presupuesto y la tolerancia constituyen referencias del ejercicio académico y no representan una línea base económica formalmente aprobada.

#### 2.4.2. Desempeño económico

El BAC y el PV son referenciales. El EV, el AC y sus indicadores corresponden al escenario simulado. El EAC proyecta el costo de cierre.

| Indicador al 30/11/2026 | Resultado |
| --- | --- |
| BAC referencial | USD 134.400,00 |
| PV acumulado | USD 134.400,00 |
| EV | USD 131.712,00 |
| AC acumulado | USD 130.000,00 |
| SV | −USD 2.688,00 |
| CV | +USD 1.712,00 |
| SPI | 0,98 |
| CPI | 1,01 |
| CSI | 0,9929 |
| Avance planificado | 100,00 % |
| Avance ganado | 98,00 % |
| Presupuesto consumido | 96,73 % |
| EAC seleccionado · Fórmula 3 | USD 132.707,21 |
| ETC | USD 2.707,21 |
| VAC | +USD 1.692,79 |
| TCPI respecto al BAC | 0,61 |
| Reserva inicial | USD 14.400,00 |
| Reserva consumida bajo el supuesto académico | USD 10.000,00 (69,44 %) |
| Reserva disponible bajo el supuesto académico | USD 4.400,00 |
| Costo final real | Sin registros consolidados |

Los valores derivados del EV y AC corresponden al escenario académico del EVM. El AC acumula USD 130.000,00 al corte. El EAC proyecta USD 132.707,21 a la conclusión e incorpora un ETC de USD 2.707,21. La VAC representa la diferencia entre el BAC y esa proyección.

#### 2.4.3. Análisis de variaciones e impacto

El SV de −USD 2.688,00 refleja rezago valorizado y el CV de +USD 1.712,00 indica eficiencia favorable en el escenario. El gasto simulado del último periodo fue de USD 19.500,00. El EAC se mantiene dentro de la tolerancia referencial de ±5 % del BAC y la proyección queda USD 1.692,79 por debajo del presupuesto. Los costos simulados se clasifican en verde. Los costos reales se mantienen en gris por falta de registros consolidados de horas, gastos y obligaciones.

La estimación de contingencia aplica el supuesto de imputar primero los USD 120.000,00 de costos base. El consumo simulado asciende a USD 10.000,00 y la reserva disponible es USD 4.400,00. La acreditación del consumo real requiere registros por partida. Los costos logísticos de combustible pertenecen al análisis operativo del producto.

**Fuentes:**

- [Presupuesto del proyecto](../02%20Planificacion/04_presupuesto_del_proyecto_v_1_0_0.md).
- [Reporte de Análisis de Valor Ganado — EVM](03%20Reporte%20de%20An%C3%A1lisis%20de%20Valor%20Ganado%20-%20EVM%20V_1_0_0.md).

## 3. Resumen de Riesgos, Incidentes e Impedimentos

### 3.1. Consolidación de riesgos e incidentes

| ID / Descripción | Tipo | Impacto real o potencial | Respuesta aplicada | Resultado |
|---|---|---|---|---|
| IMP-010 — Entorno de prueba no disponible | Impedimento histórico | Impedía ejecutar 14 casos B-08. | Habilitación de entorno PostGIS aislado. | Resuelto técnicamente |
| Historial y paginación | Incidente | Riesgo de pérdida u omisión de registros. | Corrección de cursores, edición y continuidad. | Corregido |
| Autorización e integridad | Defecto | Riesgo de operaciones fuera del ámbito autorizado. | Ajustes de permisos, revocación y concurrencia. | Corregido en escenarios evaluados |
| Privacidad | Defecto | Riesgo de exposición de información. | Ajustes de acceso y tratamiento de comprobantes. | Corregido en escenarios evaluados |
| Factibilidad y SLA | Riesgo operativo | Dependencia de carga, geografía y calidad de datos. | Validación de tres escenarios sintéticos. | Parcialmente mitigado |
| DEF-14 — Registros económicos y aceptación ausentes | Impedimento de gestión | Limita la acreditación de EVM y cierre administrativo. | Identificación y documentación de las limitaciones. | Riesgo residual |
| Seguridad contextual | Riesgo residual | Diez avisos sin resolución acreditada. | Análisis estático y pruebas de seguridad. | Riesgo residual documentado |
| Accesibilidad integral | Riesgo residual | Contraste y lector de pantalla. | Pruebas automatizadas y correcciones visuales. | Riesgo residual documentado |
| Despliegue público | Riesgo técnico | TLS, secretos y validación remota. | Preparación de documentación y entorno local. | Riesgo residual documentado |

El registro RIE-001 a RIE-010 complementa los riesgos e incidentes resumidos.

Los riesgos adicionales se presentan descriptivamente, sin asignar identificadores oficiales no acreditados.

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

### 3.3. Riesgos residuales y continuidad del producto

| Riesgo residual | Recomendación de continuidad | Área de referencia |
|---|---|---|
| Ausencia de aceptación integral | Formalizar la aceptación mediante la matriz RF/RNF. | Gestión del proyecto |
| Validación operativa limitada | Ejecutar escenarios representativos de operación real. | Equipo técnico |
| Seguridad contextual | Evaluar los avisos de seguridad y documentar resultados. | Desarrollo y seguridad |
| Accesibilidad manual | Incorporar pruebas con lector de pantalla. | Frontend y QA |
| Infraestructura pública | Validar TLS, secretos y despliegue remoto. | DevOps |
| Información económica incompleta | Mantener registros de costos, horas y obligaciones. | Gestión del proyecto |
| Recuperación ante desastres | Definir procedimientos de respaldo y restauración. | Infraestructura |

Las áreas identificadas constituyen referencias funcionales para la continuidad y evolución del producto.

No representan asignaciones formalmente aceptadas por un equipo receptor.

## 4. Evaluación del Éxito y Cierre

### 4.1. Evaluación del cumplimiento de objetivos

| Dimensión | Evaluación final | Resultado |
|---|---|---|
| Alcance funcional | Componentes principales verificados técnicamente. Cobertura de 5/7 agrupadores en el ejercicio. | 71,43 % en la simulación; aceptación formal sin acreditar. |
| Optimización de rutas | Tres escenarios sintéticos factibles y tiempos inferiores al límite. | Cumple en escenarios evaluados |
| Calidad del software | Umbrales principales de cobertura superados. | Cumple en indicadores evaluados |
| Seguridad | Controles técnicos verificados y riesgos residuales identificados. | Cumplimiento parcial acreditado |
| Accesibilidad | Validaciones automatizadas favorables. | Cumplimiento parcial acreditado |
| Sostenibilidad ambiental | Reducción simulada de 17,00 % en distancia y CO₂ mensual. | Cumple las metas dentro del escenario. Impacto de campo sin acreditar. |
| Ventanas horarias | 141 de 150 entregas a tiempo en el ejercicio. | 94,00 %. Cumple en la simulación. |
| Cronograma | SPI simulado de 0,98 y diferencias de 0 a 3 días según las fechas del ejercicio. | 🟡 Amarillo. Atraso histórico sin acreditar. |
| Presupuesto | CPI simulado de 1,01 y EAC proyectado dentro de tolerancia. | 🟢 Costos simulados. ⚪ Costos reales sin acreditar. |
| Desempeño adaptativo | 77 de 94 SP y 20 de 25 actividades completadas en el ejercicio. | 81,91 % por SP y 80,00 % por actividades. |
| Satisfacción de interesados | 9 de 10 valoraciones favorables en el ejemplo ilustrativo. | 90,00 % en el ejercicio. Medición real sin acreditar. |
| Percepción del equipo | Mood Chart ilustrativo de 2,75/5 a 4,00/5. | +1,25 puntos. Medición real sin acreditar. |
| Documentación de cierre | Siete informes elaborados y revisados. | Finalizado |
| Cierre administrativo formal | Acta de aceptación pendiente de acreditación. | Pendiente de acreditación formal |

La evaluación distingue el éxito técnico de los escenarios evaluados del éxito integral del proyecto.

No se establece un porcentaje global de éxito debido a la ausencia de una metodología aprobada de ponderación y aceptación de los objetivos.

El cumplimiento documental de los siete informes de cierre corresponde al 100 % de los documentos requeridos.

$$Cumplimiento\ documental = \frac{7}{7}\times100 = 100\%$$

Este porcentaje corresponde exclusivamente a la elaboración y revisión de los informes, no al cumplimiento integral de todos los objetivos del proyecto.

### 4.2. Satisfacción de los interesados (Stakeholders)

La satisfacción de los interesados constituye un indicador relevante para determinar la percepción de utilidad, calidad y cumplimiento de expectativas del producto.

El análisis final identifica que no se dispone de resultados de encuestas, entrevistas de aceptación ni registros consolidados de satisfacción.

Como aporte metodológico para la evaluación de la experiencia de los interesados se incorpora el siguiente instrumento:

| Criterio de evaluación | Escala de referencia |
|---|---|
| Facilidad de uso de la plataforma | 1–5 |
| Utilidad de las funcionalidades | 1–5 |
| Calidad de la información presentada | 1–5 |
| Rendimiento percibido | 1–5 |
| Adecuación a las necesidades logísticas | 1–5 |
| Satisfacción general | 1–5 |

Escala de valoración:

- 1: Muy insatisfecho.
- 2: Insatisfecho.
- 3: Neutral.
- 4: Satisfecho.
- 5: Muy satisfecho.

El índice de satisfacción normalizado respecto al puntaje máximo se define mediante:

$$Indice = \frac{\sum Puntajes\ obtenidos}{Puntaje\ maximo\ posible}\times100$$

El ejemplo de los Tableros Híbridos usa nueve valoraciones favorables entre diez registros ilustrativos. La proporción del 90,00 % corresponde a una tasa binaria y se evalúa frente al umbral académico de 80,00 %. El índice de puntajes de la escala 1–5 queda definido para una futura aplicación del instrumento.

La ausencia de mediciones históricas se registra como una limitación del análisis y una oportunidad de mejora para futuros proyectos.

### 4.3. Satisfacción y reconocimiento del equipo

Durante la ejecución se desarrollaron actividades relacionadas con planificación, diseño, implementación, integración, pruebas y documentación.

El reporte final reconoce las contribuciones funcionales asociadas al desarrollo del proyecto:

| Área de contribución | Aporte al proyecto |
|---|---|
| Gestión del proyecto | Coordinación, seguimiento y consolidación documental. |
| Desarrollo backend | Implementación de servicios, reglas de negocio e integridad de datos. |
| Desarrollo frontend | Implementación de interfaces y experiencia de usuario. |
| Optimización | Desarrollo y validación de mecanismos de generación de rutas. |
| Calidad | Ejecución de pruebas y corrección de defectos. |
| Infraestructura | Preparación de entornos y soporte de integración. |
| Documentación | Elaboración de evidencias y entregables. |

Las contribuciones descritas corresponden a áreas funcionales identificadas en el desarrollo del producto.

El reconocimiento individual debe sustentarse en las contribuciones efectivamente acreditadas.

Los Radiadores presentan los siguientes valores ilustrativos de percepción del equipo. La medición histórica y la ceremonia formal de reconocimiento permanecen sin acreditar.

| Sprint 1 | Sprint 2 | Sprint 3 | Evaluación final | Variación inicial a final |
|---:|---:|---:|---:|---:|
| 2,75/5 | 2,50/5 | 3,50/5 | 4,00/5 | +1,25 puntos |

La evaluación documental de estas contribuciones se encuentra consolidada en el presente informe y en el Reporte Final de Lecciones Aprendidas.

### 4.4. Transición operativa

La transición operativa tiene como finalidad facilitar la instalación, utilización, mantenimiento y continuidad de la solución tecnológica.

| Entregable de transición | Resultado final documentado |
|---|---|
| Código fuente del proyecto | Disponible en el repositorio. |
| Guía de instalación | Elaborada. |
| Comandos de ejecución | Documentados. |
| Recorrido de demostración | Preparado. |
| Evidencias de pruebas | Identificadas en los registros técnicos disponibles. |
| Validación de instalación por un tercero | No acreditada. |
| Configuración definitiva de producción | No acreditada. |
| Responsable receptor del producto | Sin designación formal registrada. |
| Responsable de soporte y mantenimiento | Sin designación formal registrada. |
| Aceptación de la transferencia | Sin acta formal acreditada. |

Los materiales de transición disponibles proporcionan una base para la instalación, ejecución y mantenimiento del producto.

Las limitaciones relacionadas con la transferencia formal y el despliegue productivo se encuentran identificadas como condiciones para una futura implementación operativa.

### 4.5. Cierre administrativo y documental

El cierre documental comprende la consolidación, revisión y organización de los entregables correspondientes a la evaluación final del proyecto.

#### 4.5.1. Consolidación de los documentos de cierre

| N.º | Entregable | Estado de elaboración | Estado de revisión |
|---:|---|---|---|
| 01 | Reporte de Estado | Finalizado | Revisado |
| 02 | Reporte de Variación | Finalizado | Revisado |
| 03 | Reporte de Análisis de Valor Ganado — EVM | Finalizado | Revisado |
| 04 | Tableros de Control Híbridos | Finalizado | Revisado |
| 05 | Radiadores de Información | Finalizado | Revisado |
| 06 | Reporte Final del Proyecto | Finalizado | Revisado |
| 07 | Reporte Final de Lecciones Aprendidas | Finalizado | Revisado |
| **Total** | **7 documentos** | **7/7** | **7/7** |

Los siete documentos correspondientes al cierre del proyecto se encuentran elaborados, consolidados y revisados.

**Figura 5. Cumplimiento documental del cierre**

```mermaid
pie showData
    title Documentos de cierre elaborados
    "Documentos finalizados" : 7
```

| Indicador documental | Resultado |
|---|---:|
| Documentos requeridos | 7 |
| Documentos elaborados | 7 |
| Documentos revisados | 7 |
| Documentos en elaboración | 0 |
| Documentos sin revisión | 0 |
| Cumplimiento documental | 100 % |

#### 4.5.2. Consolidación de actividades de cierre

| Actividad | Resultado documentado |
|---|---|
| Elaboración de informes de cierre | Completada |
| Revisión de informes de cierre | Completada |
| Consolidación de resultados técnicos | Completada dentro del alcance evaluado |
| Identificación de riesgos residuales | Documentada |
| Consolidación de lecciones aprendidas | Completada |
| Trazabilidad entre documentos de cierre | Incorporada mediante enlaces relativos |
| Código fuente | Disponible en el repositorio |
| Documentación de instalación | Elaborada |
| Preparación de recorrido de demostración | Documentada |
| Verificación definitiva del README principal | Sin evidencia adicional de verificación |
| Video final del proyecto | Sin evidencia de entrega definitiva en este informe |
| Sustentación académica | Sin registro de evaluación al corte |
| Conciliación económica | No acreditada mediante registros reales |
| Aceptación formal del producto | No acreditada mediante acta |
| Transferencia operativa | Sin aceptación formal registrada |
| Acta de cierre administrativo | Sin aprobación formal acreditada |

La finalización documental no equivale automáticamente a la aceptación contractual, operativa o administrativa del producto.

El estado de los informes corresponde a su versión definitiva revisada para la evaluación académica de la semana 16.

### 4.6. Criterios de cierre y continuidad

El análisis final consolida los criterios de cierre aplicables al proyecto.

| Criterio | Resultado |
|---|---|
| Elaboración de los siete documentos de cierre | Cumplido |
| Revisión documental | Cumplido |
| Consolidación de resultados técnicos | Cumplido dentro del alcance evaluado |
| Identificación de riesgos e impedimentos | Documentado |
| Consolidación de lecciones aprendidas | Cumplido |
| Disponibilidad del código fuente | Documentada |
| Documentación de instalación y ejecución | Elaborada |
| Trazabilidad integral de aceptación RF/RNF | Acreditación parcial |
| Conciliación económica | Sin registros suficientes |
| Satisfacción de interesados | 90,00 % en el ejemplo ilustrativo. Evaluación real sin acreditar. |
| Aceptación del incremento final | Sin aprobación formal acreditada |
| Aprobación del acta de cierre administrativo | Sin evidencia formal |

Los criterios no acreditados constituyen limitaciones de gestión y condiciones de continuidad operativa, no actividades inconclusas de elaboración de los siete informes.

### 4.7. Registro final de situación del proyecto

| Campo | Información |
|---|---|
| Proyecto | EcoLogística Junín — EcoLogística Huancayo |
| Producto | Plataforma web de optimización logística sostenible |
| Organización del caso académico | DistriRápido S.A.C. |
| Periodo académico | Semana 16 — Evaluación final y cierre |
| Fecha de corte técnico | 29/11/2026 |
| Fecha de corte presupuestario referencial | 30/11/2026 |
| Estado de elaboración documental | Finalizado |
| Estado de revisión documental | Completado |
| Entregables documentales | 7/7 |
| Estado de validación técnica | Favorable dentro de los escenarios evaluados |
| Estado general y cronograma | 🟡 Amarillo |
| Costos | 🟢 Escenario simulado / ⚪ desempeño real sin acreditar |
| Estado de aceptación formal | Sin acta acreditada |
| Fecha de aceptación formal | No registrada |
| Fecha de cierre administrativo formal | No registrada |
| Observaciones | Limitaciones operativas, económicas y administrativas documentadas. |

El presente registro consolida la situación final documentada del proyecto y no reemplaza un acta formalmente aprobada.

## 5. Contribución a las Competencias del Proyecto

La ejecución del proyecto proporciona evidencias relacionadas con las competencias desarrolladas durante el curso Taller de Proyectos 2.

| Competencia | Evidencia relacionada | Contribución del proyecto |
|---|---|---|
| Competencia 2 — Aprendizaje experiencial y colaborativo | Desarrollo incremental, integración de componentes y resolución de impedimentos. | Aplicación práctica de conocimientos y colaboración técnica. |
| Competencia 3 — Perspectiva glocal | Aplicación de una solución tecnológica al contexto logístico de Huancayo, El Tambo y Chilca. | Adaptación de tecnologías de optimización a una problemática local. |
| Competencia 4 — Comunicación | Documentación técnica, informes de gestión y preparación de la demostración. | Comunicación estructurada de resultados y evidencias. |
| Competencia 9 — Sostenibilidad | Incorporación de criterios de Green VRP y optimización de recorridos. | Diseño orientado a la eficiencia logística y reducción potencial del impacto ambiental. |
| Competencia 12 — Diseño de soluciones | Implementación de una plataforma tecnológica con optimización, gestión y seguimiento logístico. | Integración de componentes tecnológicos para atender una problemática de ingeniería. |

La relación presentada identifica evidencias del desarrollo del proyecto asociadas a las competencias evaluadas.

La calificación y acreditación definitiva corresponden al docente evaluador.

## 6. Trazabilidad Documental

| Documento | Información relacionada |
|---|---|
| [Reporte de Estado](01%20Reporte%20de%20Estado%20V_1_0_0.md) | Estado general, alcance, riesgos y resultados técnicos. |
| [Reporte de Variación](02%20Reporte%20de%20Variaci%C3%B3n%20V_1_0_0.md) | Comparación de resultados planificados y reales. |
| [Reporte EVM](03%20Reporte%20de%20An%C3%A1lisis%20de%20Valor%20Ganado%20-%20EVM%20V_1_0_0.md) | Presupuesto y desempeño económico. |
| [Tableros de Control Híbridos](04%20Tableros%20de%20Control%20-%20H%C3%ADbridos%20V_1_0_0.md) | Indicadores ejecutivos y gráficos de desempeño. |
| [Radiadores de Información](05%20Radiadores%20de%20Informaci%C3%B3n%20V_1_0_0.md) | Seguimiento adaptativo y mejora continua. |
| [Reporte Final de Lecciones Aprendidas](07%20Reporte%20Final%20de%20Lecciones%20Aprendidas%20V_1_0_0.md) | Experiencias y recomendaciones para futuros proyectos. |
| [Presupuesto del proyecto](../02%20Planificacion/04_presupuesto_del_proyecto_v_1_0_0.md) | Modelo presupuestario referencial. |
| [README principal](../../README.md) | Información general y acceso al repositorio documental. |

La trazabilidad documental permite relacionar los resultados técnicos, indicadores de gestión, riesgos, variaciones y aprendizajes obtenidos durante la ejecución.

## 7. Conclusiones Finales

1. El proyecto EcoLogística Junín permitió desarrollar una plataforma tecnológica orientada a la optimización de operaciones logísticas de última milla, incorporando funcionalidades de gestión de flotas, pedidos, rutas, entregas e indicadores.

2. La aplicación de un enfoque híbrido permitió combinar prácticas de planificación predictiva con mecanismos adaptativos de desarrollo incremental y validación técnica.

3. Los resultados de optimización evidencian la factibilidad de los tres escenarios sintéticos evaluados, con 150 pedidos y 15 vehículos por escenario.

4. En Linux, el tiempo máximo observado de generación de rutas fue de 5,3258 segundos frente a un límite de 45 segundos, mientras que la reoptimización alcanzó un máximo de 5,4984 segundos frente a un límite de 30 segundos.

5. Las pruebas automatizadas reportaron 442 resultados aprobados contabilizados por categoría, sin fallos ni omisiones, dentro de las suites evaluadas.

6. Los indicadores principales de cobertura superaron el umbral del 80 %, alcanzando una cobertura combinada de 87,68 % en backend Linux, 87,38 % en backend Windows y una cobertura de líneas de 83,36 % en frontend.

7. La aprobación del Quality Gate de SonarQube y los resultados de las herramientas de análisis estático evidencian prácticas favorables de aseguramiento de calidad dentro del alcance evaluado.

8. Las pruebas de rendimiento local registraron 1.128 solicitudes sin errores y un tiempo máximo de respuesta de 115,2933 ms, bajo las condiciones específicas de la evaluación.

9. Las pruebas de persistencia y recuperación permitieron verificar la conservación de información y la sincronización automática de entregas después de reinicios de los componentes evaluados.

10. La incorporación de criterios de Green VRP constituye un aporte al diseño de soluciones tecnológicas orientadas a la sostenibilidad logística, aunque el impacto ambiental real requiere evidencia operativa.

11. Los resultados técnicos favorables no acreditan automáticamente el cumplimiento integral de los objetivos ambientales, la aceptación de todos los requisitos ni la preparación definitiva para producción.

12. El escenario económico registra USD 130.000,00 de AC acumulado y proyecta un costo final de USD 132.707,21. La VAC favorable es de USD 1.692,79. Los costos reales siguen sin acreditarse.

13. Los riesgos, incidentes, impedimentos y limitaciones identificados se encuentran consolidados como parte de los resultados finales y recomendaciones de continuidad.

14. El escenario ágil alcanza 81,91 % de cumplimiento por SP y 80,00 % por actividades. En los instrumentos de evaluación se presentan dos resultados ilustrativos: 4,00/5 en el Mood Chart final y 90,00 % de satisfacción.

15. Los siete documentos correspondientes a la evaluación final y cierre del proyecto se encuentran elaborados, consolidados y revisados, alcanzando un cumplimiento documental del 100 %.

16. El Reporte Final del Proyecto constituye un entregable definitivo que consolida el desempeño técnico, los resultados de gestión, las limitaciones identificadas y las recomendaciones para la continuidad de EcoLogística Junín.

## 8. Recomendaciones

Las siguientes recomendaciones se derivan de los resultados finales y se orientan a la continuidad operativa, mantenimiento, escalabilidad y evolución del producto.

| Área | Recomendación |
|---|---|
| Alcance | Formalizar la aceptación de requisitos funcionales y no funcionales en futuras implementaciones. |
| Operación | Validar la solución en condiciones operativas representativas. |
| Sostenibilidad | Medir distancia y consumo por combustible en jornadas comparables y consolidar CO₂ mensual con los factores de RN-006. |
| Optimización | Evaluar el cumplimiento de ventanas horarias en escenarios de campo. |
| Accesibilidad | Incorporar pruebas manuales con lectores de pantalla y controles de contraste. |
| Seguridad | Evaluar los avisos contextuales identificados por las herramientas de análisis estático. |
| Infraestructura | Fortalecer la configuración productiva, TLS, gestión de secretos y despliegue remoto. |
| Calidad | Mantener las pruebas automatizadas, regresiones y umbrales de cobertura. |
| Gestión económica | Registrar horas ejecutadas, costos reales y valor ganado durante la ejecución de futuros proyectos. |
| Gestión adaptativa | Conservar transiciones fechadas en Jira y registrar las mediciones de percepción del equipo y satisfacción de interesados. |
| Continuidad | Establecer procedimientos de soporte, mantenimiento y recuperación ante desastres. |
| Transferencia | Formalizar la recepción del producto mediante mecanismos de aceptación documentados. |
| Gestión del conocimiento | Aplicar las lecciones aprendidas en futuros proyectos tecnológicos. |

Estas recomendaciones constituyen oportunidades de evolución del producto y mejora de la gestión de futuros proyectos.

No representan actividades de elaboración o revisión documental inconclusas.

---

[Volver al README principal](../../README.md)
