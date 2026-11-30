[Volver al README principal](../../README.md)

# Reporte Final de Lecciones Aprendidas (Final Lessons Learned Report)

- **Proyecto:** EcoLogística Junín — EcoLogística Huancayo.
- **Organización beneficiaria del caso académico:** DistriRápido S.A.C.
- **Curso:** Taller de Proyectos 2.
- **Periodo:** Evaluación final y cierre del proyecto — Semana 16.
- **Enfoque de gestión:** Híbrido — Predictivo y Adaptativo.
- **Fecha de corte técnico:** 29/11/2026.
- **Fecha de corte documental:** 30/11/2026.
- **Responsable de gestión:** Project Manager.
- **Versión:** 1.1.1.
- **Estado del documento:** Finalizado y revisado.

**Fuentes:** Retrospectivas de Sprint 1, Sprint 2 y Sprint 3, informe de calidad, análisis Playwright del Sprint 4, registros de riesgos e impedimentos y resultados de la validación técnica local del 29/11/2026.

Las lecciones identificadas se fundamentan en las evidencias documentales y técnicas disponibles. Las recomendaciones consolidadas constituyen oportunidades de mejora aplicables a futuros proyectos y a la evolución del producto.

## 0. Resumen ejecutivo

El presente Reporte Final de Lecciones Aprendidas consolida las experiencias obtenidas durante la planificación, ejecución, seguimiento, validación técnica y cierre documental del proyecto EcoLogística Junín.

La aplicación de un enfoque híbrido permitió identificar prácticas efectivas y oportunidades de mejora relacionadas con la gestión predictiva, el desarrollo adaptativo, el aseguramiento de calidad, la optimización logística y la sostenibilidad ambiental.

| Indicador | Resultado |
|---|---:|
| Categorías principales de gestión analizadas | 8 |
| Lecciones aprendidas consolidadas | 15 |
| Lecciones de prioridad alta | 13 |
| Lecciones de prioridad media | 2 |
| Acciones de mejora continua | 12 |
| Activos de conocimiento identificados | 10 |
| Resultados aprobados de pruebas por categoría | 442 |
| Escenarios sintéticos de optimización factibles | 3/3 |
| Documentos de cierre finalizados y revisados | 7/7 |
| Estado del presente reporte | Finalizado |

Los principales aprendizajes se relacionan con la necesidad de mantener una adecuada trazabilidad de requisitos, registrar información económica desde el inicio, preparar entornos reproducibles, fortalecer las pruebas automatizadas y diferenciar los resultados técnicos de la aceptación formal del producto.

La documentación consolidada constituye un activo de conocimiento reutilizable para futuros proyectos tecnológicos.

### 0.1. Introducción

La gestión de lecciones aprendidas constituye un componente fundamental del cierre de proyectos, debido a que permite transformar las experiencias obtenidas durante la planificación, ejecución, seguimiento y validación en conocimiento reutilizable.

En EcoLogística Junín, la aplicación de un enfoque híbrido permitió identificar aprendizajes relacionados con la gestión del alcance, planificación temporal, estimación de recursos, desarrollo incremental, aseguramiento de calidad, sostenibilidad y coordinación del equipo.

El presente reporte consolida las prácticas efectivas, dificultades identificadas y recomendaciones destinadas a fortalecer la ejecución de futuros proyectos de desarrollo de software.

### 0.2. Objetivos del reporte

- Identificar las prácticas que contribuyeron favorablemente al desarrollo del proyecto.
- Analizar las dificultades técnicas y de gestión.
- Documentar las causas y consecuencias de los problemas identificados.
- Establecer recomendaciones para futuros equipos.
- Promover la mejora continua y transferencia de conocimiento.
- Fortalecer la trazabilidad entre planificación, ejecución, validación y aceptación.
- Conservar las experiencias obtenidas como activos de conocimiento del proyecto.

## 1. Matriz Consolidada de Aprendizajes

| Categoría de gestión | Prácticas efectivas — Qué mantener | Oportunidades de mejora — Qué evitar o ajustar | Recomendaciones para futuros equipos |
|---|---|---|---|
| Desempeño del equipo | Separación entre implementación y verificación; identificación de responsabilidades técnicas y necesidades de QA/DevOps. | Ausencia de registros completos de participación, satisfacción y acuerdos de ceremonias. | Definir responsables, registrar acuerdos, realizar seguimiento de compromisos y aplicar encuestas periódicas. |
| Evolución y control del alcance | Conservación del catálogo de requisitos y vinculación del incremento B-08 con criterios concretos. | Diferencias entre numeraciones RF y estados Done sin aceptación acreditada. | Mantener una matriz única de trazabilidad RF/RNF, US/EN, pruebas, resultados y aceptación. |
| Cronograma híbrido | Organización de hitos por iteraciones y dependencias técnicas. | Ausencia de fechas reales consolidadas, dependencias y calendario aprobado. | Establecer una línea base temporal y registrar fechas reales, desviaciones y aceptación. |
| Presupuesto y costos | Desglose referencial de recursos humanos, herramientas, infraestructura, contingencia y distribución temporal del PV referencial. | Ausencia de BAC y PV formalmente aprobados, EV valorizado y AC sustentado. | Aprobar el presupuesto y registrar horas, costos y obligaciones por paquete de trabajo desde el inicio. |
| Técnicas de estimación | Utilización de Story Points y estimaciones de horas por rol. | Diferencias entre registros de Story Points sin conciliación; ausencia de velocidad histórica acreditada. | Estimar utilizando datos históricos comparables, capacidad real y trabajo aceptado. |
| Aseguramiento de calidad | Pruebas automatizadas, regresiones, entornos aislados y umbrales de cobertura explícitos. | Validaciones locales insuficientes para acreditar aceptación integral, seguridad pública y disponibilidad operativa. | Implementar pruebas reproducibles, integración continua y criterios de aceptación verificables. |
| Involucramiento de interesados | Identificación de interesados y criterios de revisión. | Ausencia de encuestas, aceptación formal y participación acreditada de usuarios objetivo. | Definir responsables de aceptación y registrar evaluaciones, demostraciones y satisfacción. |
| Riesgos, incidentes e impedimentos | Registro de impedimentos y corrección de defectos mediante pruebas de regresión. | Validación operativa limitada y riesgos residuales de infraestructura, accesibilidad y recuperación. | Mantener registros actualizados, responsables, fechas y evidencias de cierre. |

## 2. Desarrollo de las Lecciones Aprendidas

### 2.1. Desempeño del equipo

**Experiencia identificada:**

La ejecución del proyecto requirió coordinar actividades de planificación, desarrollo backend, desarrollo frontend, optimización, infraestructura, pruebas y documentación.

Las retrospectivas disponibles reconocen la necesidad de separar la implementación de funcionalidades de su correspondiente verificación.

**Prácticas efectivas:**

- Distribución de responsabilidades técnicas.
- Identificación de necesidades de aseguramiento de calidad.
- Corrección de defectos mediante pruebas reproducibles.
- Documentación de resultados técnicos.
- Coordinación entre componentes del sistema.

**Oportunidades de mejora:**

- Registrar la participación efectiva de los integrantes.
- Formalizar los acuerdos de las reuniones.
- Identificar responsables y fechas de cumplimiento.
- Medir periódicamente la percepción del equipo.
- Diferenciar las recomendaciones de los compromisos formalmente aprobados.

**Lección aprendida:**

La coordinación técnica debe complementarse con mecanismos formales de seguimiento, comunicación y registro de responsabilidades.

**Recomendación:**

Implementar desde el inicio una matriz de responsabilidades y un registro de acuerdos, impedimentos y compromisos por sprint.

### 2.2. Evolución y control del alcance

**Experiencia identificada:**

El proyecto combina requisitos definidos mediante planificación predictiva con historias de usuario desarrolladas de manera incremental.

La coexistencia de distintas numeraciones de requisitos y estados de implementación dificulta determinar el cumplimiento integral del alcance.

**Prácticas efectivas:**

- Conservación del catálogo de requisitos.
- Identificación de agrupadores funcionales.
- Vinculación de pruebas con criterios específicos.
- Validación de funcionalidades mediante escenarios reproducibles.

**Oportunidades de mejora:**

- Unificar las referencias de requisitos.
- Registrar modificaciones aprobadas del alcance.
- Diferenciar implementación, verificación y aceptación.
- Evitar declarar requisitos completados únicamente por la existencia de código.

**Lección aprendida:**

Una funcionalidad implementada y técnicamente verificada no equivale necesariamente a un requisito formalmente aceptado.

**Recomendación:**

Mantener una matriz de trazabilidad que incluya la siguiente estructura:

| Elemento | Información requerida |
|---|---|
| RF/RNF | Identificador del requisito. |
| US/EN | Historia de usuario o elemento técnico relacionado. |
| Criterio de aceptación | Condición verificable. |
| Caso de prueba | Identificador de la prueba. |
| Resultado | Resultado de la verificación. |
| Evidencia | Reporte, captura o registro técnico. |
| Aceptante | Responsable de aprobar el requisito. |
| Fecha | Fecha de verificación y aceptación. |

**Figura 1. Flujo de trazabilidad recomendado**

```mermaid
flowchart LR
    A[Requisito RF/RNF] --> B[Historia de usuario]
    B --> C[Implementacion]
    C --> D[Caso de prueba]
    D --> E[Evidencia tecnica]
    E --> F[Aceptacion formal]
    F --> G[Cierre del requisito]
```

### 2.3. Desempeño e integración del cronograma híbrido

**Experiencia identificada:**

La planificación estableció hitos asociados a las semanas 3, 7, 11 y 14, permitiendo organizar el desarrollo por iteraciones.

Sin embargo, la ausencia de fechas reales consolidadas y dependencias aprobadas limita la evaluación cuantitativa del desempeño temporal.

**Prácticas efectivas:**

- Organización del trabajo por iteraciones.
- Identificación de entregables progresivos.
- Priorización de funcionalidades.
- Resolución de dependencias técnicas.

**Oportunidades de mejora:**

- Definir fechas planificadas y reales.
- Identificar actividades predecesoras y sucesoras.
- Registrar impedimentos y su impacto temporal.
- Actualizar los cronogramas sin eliminar la línea base original.
- Utilizar capturas y reportes correspondientes al periodo evaluado.

**Lección aprendida:**

La planificación por semanas orienta el desarrollo, pero no reemplaza un cronograma detallado que permita calcular desviaciones y analizar la ruta crítica.

**Recomendación:**

Integrar el cronograma predictivo con los registros de sprint, manteniendo fechas de inicio, finalización, verificación y aceptación.

### 2.4. Gestión del presupuesto y costos

**Experiencia identificada:**

El modelo presupuestario del proyecto contempla recursos humanos, herramientas, infraestructura cloud y una reserva de contingencia.

| Concepto | Importe referencial |
|---|---:|
| Recursos humanos | USD 105.000 |
| Herramientas y licencias | USD 4.200 |
| Infraestructura cloud | USD 10.800 |
| Subtotal estimado | USD 120.000 |
| Reserva de contingencia (12 %) | USD 14.400 |
| Presupuesto total estimado | USD 134.400 |
| Horas planificadas | 3.000 h |
| PV acumulado referencial al 30/11/2026 | USD 134.400 |
| Costo real acreditado | No disponible |
| Valor ganado acreditado | No disponible |

El presupuesto constituye una estimación académica y no acredita por sí mismo una línea base formalmente aprobada.

**Figura 2. Distribución del presupuesto referencial**

```mermaid
pie showData
    title Distribucion del presupuesto referencial
    "Recursos humanos" : 105000
    "Herramientas y licencias" : 4200
    "Infraestructura cloud" : 10800
    "Contingencia" : 14400
```

**Prácticas efectivas:**

- Desglose de componentes presupuestarios.
- Identificación de recursos y herramientas.
- Consideración de una reserva de contingencia.
- Documentación de supuestos de estimación.
- Distribución temporal del valor planificado referencial.

**Oportunidades de mejora:**

- Aprobar formalmente el presupuesto.
- Vincular el presupuesto con paquetes de trabajo y periodos.
- Registrar horas efectivamente ejecutadas.
- Consolidar costos reales y obligaciones.
- Registrar el uso autorizado de contingencias.

**Lección aprendida:**

La elaboración de un presupuesto inicial no garantiza el control económico del proyecto. La gestión de costos requiere información periódica, verificable y comparable.

**Recomendación:**

Implementar el seguimiento de los siguientes indicadores desde el inicio:

| Indicador | Información necesaria |
|---|---|
| BAC | Presupuesto aprobado. |
| PV | Presupuesto del trabajo planificado. |
| EV | Valor presupuestado del trabajo realizado según criterios establecidos. |
| AC | Costo real del trabajo ejecutado. |
| CPI | Eficiencia del costo. |
| SPI | Desempeño del cronograma. |
| EAC | Estimación del costo a la conclusión. |

No deben utilizarse los costos logísticos calculados por el producto como sustitutos del costo real de desarrollo del software.

La ausencia de información económica real constituye una limitación histórica documentada en el Reporte de Análisis de Valor Ganado — EVM.

### 2.5. Técnicas de estimación

**Experiencia identificada:**

El proyecto utiliza Story Points para estimar elementos del backlog y horas por rol para elaborar estimaciones de recursos.

Los registros disponibles presentan valores de 20 y 34 Story Points en actas de sprint, así como referencias de 39, 47 y 34 Story Points en capturas relacionadas.

Estos valores no constituyen una serie histórica conciliada.

**Prácticas efectivas:**

- Utilización de unidades de estimación explícitas.
- Identificación de esfuerzos por rol.
- Organización del trabajo mediante historias de usuario.
- Consideración de complejidad y recursos.

**Oportunidades de mejora:**

- Registrar el compromiso inicial de cada sprint.
- Consolidar los Story Points efectivamente aceptados.
- Medir la capacidad real del equipo.
- Diferenciar esfuerzo estimado, duración y costo.
- Evitar conversiones automáticas entre Story Points, horas y dinero.

**Lección aprendida:**

Las estimaciones mejoran cuando se sustentan en datos históricos comparables y en la capacidad efectiva del equipo.

**Recomendación:**

Mantener un registro de estimaciones por sprint que permita comparar el trabajo comprometido, completado, aceptado y modificado.

### 2.6. Procesos de aseguramiento de calidad

**Experiencia identificada:**

La aplicación de pruebas automatizadas, análisis estático y validaciones reproducibles permitió identificar y corregir defectos relacionados con autorización, integridad, privacidad, paginación y persistencia.

#### 2.6.1. Resultados técnicos consolidados

| Indicador | Resultado |
|---|---:|
| Pruebas backend | 250/250 |
| Pruebas frontend | 101/101 |
| Pruebas Service Worker | 4/4 |
| Pruebas E2E | 87/87 |
| Resultados aprobados contabilizados por categoría | 442 |
| Fallos reportados | 0 |
| Cobertura combinada backend Linux | 87,68 % |
| Cobertura combinada backend Windows | 87,38 % |
| Cobertura de líneas frontend | 83,36 % |
| Cobertura global SonarQube | 85,2 % |
| Cobertura de código nuevo | 87,0 % |
| Quality Gate SonarQube | Aprobado |

Las pruebas backend corresponden a la misma suite de 250 casos ejecutada en Linux y Windows.

Las pruebas E2E corresponden a 29 casos ejecutados en tres navegadores. El total de 442 no representa necesariamente escenarios funcionales únicos.

**Figura 3. Distribución de resultados aprobados**

```mermaid
pie showData
    title Resultados de pruebas por categoria
    "Backend" : 250
    "Frontend" : 101
    "Service Worker" : 4
    "E2E" : 87
```

**Figura 4. Cobertura de código frente al umbral principal**

```mermaid
xychart-beta
    title "Resultados de cobertura"
    x-axis ["Backend Linux", "Backend Windows", "Frontend", "SonarQube"]
    y-axis "Cobertura (%)" 0 --> 100
    bar [87.68, 87.38, 83.36, 85.2]
    line [80, 80, 80, 80]
```

Los indicadores principales superan el umbral de referencia del 80 %, considerando las diferencias entre cobertura combinada, cobertura de líneas y cobertura global.

#### 2.6.2. Prácticas efectivas

- Ejecución de pruebas de regresión.
- Utilización de bases de datos PostGIS aisladas.
- Validación en diferentes sistemas operativos.
- Ejecución de pruebas E2E en Chromium, Firefox y WebKit.
- Conservación de umbrales de cobertura.
- Corrección de dependencias vulnerables.
- Verificación de autorización, privacidad e integridad.
- Validación de recuperación y persistencia.

#### 2.6.3. Aprendizajes técnicos específicos

| Hallazgo | Aprendizaje | Recomendación |
|---|---|---|
| Entorno PostGIS inicialmente no disponible | La infraestructura de pruebas condiciona la calidad de la validación. | Preparar entornos reproducibles desde las primeras iteraciones. |
| Historial paginado | Las pruebas deben respetar el contrato funcional del servicio. | Validar continuidad, cursores, edición y ausencia de duplicados. |
| Autorización e integridad | Los flujos exitosos no son suficientes para evaluar seguridad. | Incorporar pruebas negativas y escenarios de acceso no autorizado. |
| Cobertura incompleta por greenlet | La configuración de instrumentación puede afectar los resultados de cobertura. | Verificar el trazado thread/greenlet en operaciones SQLAlchemy async. |
| Diferencias entre sistemas operativos | Las métricas pueden variar según el entorno de ejecución. | Registrar versiones, configuración y resultados por entorno. |
| Factibilidad de rutas | Un tiempo de ejecución reducido no garantiza una solución factible. | Validar restricciones, asignaciones únicas y factibilidad antes de publicar. |
| Recuperación offline | La persistencia requiere comprobar reconexión y expiración de sesión. | Evaluar sincronización, duplicidad y conservación de operaciones. |
| Accesibilidad | Las herramientas automatizadas no detectan todas las barreras. | Complementar axe y Lighthouse con pruebas manuales. |
| Disponibilidad | Una prueba local de corta duración no acredita disponibilidad anual. | Realizar monitoreo operativo durante periodos representativos. |
| Seguridad pública | Un análisis estático favorable no garantiza una infraestructura segura. | Validar TLS, secretos, configuración y despliegue remoto. |

**Lección aprendida:**

La calidad del software debe evaluarse mediante evidencias complementarias de funcionalidad, seguridad, rendimiento, accesibilidad, integración y aceptación.

**Recomendación:**

Establecer una estrategia de calidad desde el inicio del proyecto, con pruebas automatizadas, criterios de aceptación y controles de integración continua.

### 2.7. Involucramiento de interesados (Stakeholders)

**Experiencia identificada:**

El proyecto dispone de una matriz de interesados y criterios para organizar las actividades de revisión.

El análisis final identifica la ausencia de registros suficientes de aceptación formal, encuestas de satisfacción o participación acreditada de usuarios objetivo.

**Prácticas efectivas:**

- Identificación de interesados.
- Definición de necesidades funcionales.
- Preparación de demostraciones.
- Documentación de resultados técnicos.

**Oportunidades de mejora:**

- Definir responsables de aceptación.
- Involucrar usuarios objetivo durante las iteraciones.
- Registrar observaciones y decisiones.
- Medir satisfacción mediante instrumentos estructurados.
- Formalizar la aprobación de entregables.

**Lección aprendida:**

El éxito técnico de una solución no garantiza automáticamente que el producto satisfaga las expectativas de sus usuarios e interesados.

**Recomendación:**

Realizar revisiones periódicas del producto con los interesados, registrando participantes, observaciones, criterios de aceptación y compromisos.

### 2.8. Gestión de riesgos, incidentes e impedimentos

**Experiencia identificada:**

Durante la ejecución se identificaron impedimentos relacionados con infraestructura, autorización, integridad, privacidad, factibilidad y ausencia de registros de gestión.

La resolución de diversos defectos mediante pruebas de regresión permitió mejorar la confiabilidad de los componentes evaluados.

| Riesgo o impedimento | Respuesta aplicada | Lección aprendida |
|---|---|---|
| IMP-010 — Entorno de prueba no disponible | Habilitación de entorno PostGIS aislado y aprobación de 14 casos B-08. | Preparar dependencias e infraestructura anticipadamente. |
| Autorización e integridad | Correcciones y pruebas de regresión. | Incorporar escenarios negativos desde el diseño. |
| Privacidad | Validación de controles de acceso. | Proteger los datos y comprobantes mediante reglas verificables. |
| Factibilidad de rutas | Evaluación de tres escenarios sintéticos. | Verificar restricciones antes de publicar soluciones. |
| Recuperación offline | Pruebas de reconexión, persistencia y sincronización. | Evaluar escenarios de interrupción y recuperación. |
| Ámbito geográfico | Validación mediante polígonos distritales referenciales. | Documentar procedencia y limitaciones de los datos espaciales. |
| DEF-14 — Registros económicos y aceptación ausentes | Identificación y documentación de las limitaciones. | Mantener registros económicos y de aceptación desde el inicio. |
| Infraestructura pública | Preparación de documentación técnica. | Validar TLS, secretos y despliegue antes de declarar preparación operativa. |

**Lección aprendida:**

La gestión de riesgos requiere seguimiento continuo, responsables definidos y evidencia verificable de las respuestas aplicadas.

**Recomendación:**

Mantener un registro actualizado que relacione cada riesgo o impedimento con su impacto, respuesta, responsable, fecha y evidencia de cierre.

## 3. Lecciones Aprendidas sobre Sostenibilidad y Optimización

### 3.1. Optimización logística

La utilización de algoritmos genéticos para VRPTW y Green VRP permitió evaluar escenarios sintéticos con restricciones de capacidad, asignación y generación de rutas.

| Indicador | Resultado observado |
|---|---:|
| Escenarios sintéticos evaluados | 3 |
| Pedidos por escenario | 150 |
| Vehículos por escenario | 15 |
| Escenarios factibles | 3/3 |
| Tiempo máximo de generación | 5,3258 s |
| Límite de generación | 45 s |
| Tiempo máximo de reoptimización | 5,4984 s |
| Límite de reoptimización | 30 s |

**Figura 5. Comparación de tiempos de optimización**

```mermaid
xychart-beta
    title "Tiempo observado frente al limite"
    x-axis ["Generacion", "Reoptimizacion"]
    y-axis "Tiempo (segundos)" 0 --> 50
    bar [5.3258, 5.4984]
    bar [45, 30]
```

La primera serie representa los tiempos máximos observados y la segunda los límites establecidos.

**Lección aprendida:**

La evaluación de algoritmos de optimización debe considerar simultáneamente el rendimiento computacional y la factibilidad de las soluciones obtenidas.

### 3.2. Sostenibilidad ambiental

El proyecto incorpora criterios orientados a reducir recorridos y emisiones mediante la optimización logística.

Los objetivos de reducción de distancia y emisiones mensuales requieren validación mediante datos comparables y representativos de la operación.

| Indicador | Meta del proyecto | Aprendizaje consolidado |
|---|---|---|
| Reducción de distancia | ≥15 % | Requiere una secuencia de referencia comparable. |
| Reducción de emisiones de CO₂ | ≥10 % mensual | Requiere datos operativos y factores de emisión documentados. |
| Cumplimiento de ventanas horarias | ≥90 % | Requiere registros representativos de entregas. |
| Generación de rutas | ≤45 segundos | Cumplimiento acreditado en escenarios sintéticos evaluados. |
| Reoptimización | ≤30 segundos | Cumplimiento acreditado en escenarios sintéticos evaluados. |

**Lección aprendida:**

La incorporación de criterios ambientales en un algoritmo no acredita automáticamente una reducción efectiva de emisiones en condiciones reales.

**Recomendación:**

Establecer una línea base operativa que permita comparar:

- Distancia recorrida antes y después de la optimización.
- Consumo estimado o medido de combustible.
- Factores de emisión utilizados.
- Emisiones de CO₂.
- Cumplimiento de ventanas horarias.
- Condiciones de carga y operación.

Los resultados sintéticos deben mantenerse diferenciados de los resultados operativos de campo.

## 4. Consolidación y Priorización de Lecciones Aprendidas

La siguiente matriz consolida los aprendizajes identificados durante la ejecución del proyecto, considerando su importancia para futuros proyectos tecnológicos.

| ID | Lección aprendida | Categoría | Prioridad de referencia |
|---|---|---|---|
| LA-01 | Formalizar responsabilidades y acuerdos del equipo. | Equipo | Alta |
| LA-02 | Diferenciar implementación, verificación y aceptación. | Alcance | Alta |
| LA-03 | Mantener una matriz única de trazabilidad. | Alcance | Alta |
| LA-04 | Registrar fechas reales y dependencias. | Cronograma | Alta |
| LA-05 | Consolidar costos y horas desde el inicio. | Presupuesto | Alta |
| LA-06 | Utilizar estimaciones históricas comparables. | Estimación | Media |
| LA-07 | Preparar entornos de prueba reproducibles. | Calidad | Alta |
| LA-08 | Incorporar pruebas negativas y regresiones. | Calidad | Alta |
| LA-09 | Complementar accesibilidad automatizada con pruebas manuales. | Calidad | Alta |
| LA-10 | Registrar aceptación y satisfacción de interesados. | Stakeholders | Alta |
| LA-11 | Mantener evidencia de las respuestas a riesgos. | Riesgos | Alta |
| LA-12 | Validar factibilidad además del rendimiento. | Optimización | Alta |
| LA-13 | Medir sostenibilidad con datos operativos comparables. | Sostenibilidad | Alta |
| LA-14 | Mantener radiadores de información actualizados. | Gestión ágil | Media |
| LA-15 | Formalizar transferencia y cierre administrativo. | Cierre | Alta |

### 4.1. Distribución de prioridades

| Prioridad | Cantidad | Porcentaje |
|---|---:|---:|
| Alta | 13 | 86,67 % |
| Media | 2 | 13,33 % |
| Baja | 0 | 0,00 % |
| **Total** | **15** | **100 %** |

**Figura 6. Distribución de lecciones aprendidas por prioridad**

```mermaid
pie showData
    title Prioridad de las lecciones aprendidas
    "Alta" : 13
    "Media" : 2
```

La concentración de aprendizajes de prioridad alta evidencia la importancia de fortalecer la trazabilidad, el aseguramiento de calidad, la gestión económica y la aceptación formal en futuros proyectos.

La clasificación corresponde al análisis documental consolidado y constituye una referencia para orientar la mejora continua.

## 5. Consolidación Final de Retrospectivas

### 5.1. Análisis de retrospectivas y experiencias

El análisis final integra las experiencias identificadas en las retrospectivas disponibles de Sprint 1, Sprint 2 y Sprint 3, complementadas con los resultados técnicos y de calidad correspondientes al Sprint 4.

La consolidación documental permite identificar prácticas efectivas, dificultades recurrentes y recomendaciones de mejora.

| Fuente de aprendizaje | Aporte al análisis final |
|---|---|
| Retrospectiva Sprint 1 | Identificación de necesidades de organización y seguimiento. |
| Retrospectiva Sprint 2 | Aprendizajes relacionados con coordinación, implementación y verificación. |
| Retrospectiva Sprint 3 | Consolidación de experiencias y oportunidades de mejora. |
| Informe de calidad | Resultados de cobertura, análisis estático y verificación. |
| Análisis Playwright Sprint 4 | Aprendizajes de validación E2E y compatibilidad entre navegadores. |
| Validación técnica del 29/11/2026 | Experiencias de integración, persistencia, recuperación y rendimiento. |
| Registro de riesgos e impedimentos | Identificación de problemas y respuestas aplicadas. |

La consolidación de retrospectivas y aprendizajes se encuentra finalizada como parte del presente documento.

No se dispone de un acta independiente que acredite la realización de una retrospectiva formal de cierre con fecha, participantes y compromisos aprobados. Esta condición constituye una limitación de los registros históricos y no una revisión documental inconclusa.

### 5.2. Tablero consolidado Start, Stop, Continue

El enfoque Start, Stop, Continue permite organizar las recomendaciones finales en prácticas que deben incorporarse, evitarse y mantenerse durante futuros proyectos.

| START — Empezar | STOP — Dejar de hacer | CONTINUE — Continuar |
|---|---|---|
| Registrar horas y costos por periodo. | Considerar implementado como equivalente a aceptado. | Ejecutar pruebas automatizadas. |
| Preparar entornos de prueba anticipadamente. | Utilizar capturas históricas como evidencia vigente. | Mantener pruebas de regresión. |
| Actualizar radiadores diariamente. | Postergar la documentación de gestión. | Utilizar entornos reproducibles. |
| Medir satisfacción de interesados. | Comparar métricas de distinto alcance sin aclaración. | Mantener controles de seguridad. |
| Registrar acuerdos y responsables. | Declarar cierre formal sin aceptación acreditada. | Documentar resultados técnicos. |
| Validar indicadores ambientales operativos. | Extrapolar resultados locales sin evidencia. | Evaluar factibilidad de rutas. |

El tablero constituye una síntesis documental de los aprendizajes y recomendaciones, sin atribuir acuerdos a una reunión no acreditada.

### 5.3. Aspectos positivos identificados

- Implementación de los principales componentes funcionales.
- Aplicación de algoritmos de optimización logística.
- Resultados favorables en pruebas automatizadas.
- Superación de los umbrales principales de cobertura.
- Corrección de defectos mediante regresiones.
- Validación en múltiples navegadores y sistemas operativos.
- Incorporación de criterios de sostenibilidad.
- Conservación de evidencias técnicas y documentación.
- Consolidación de los siete documentos de cierre.

### 5.4. Principales oportunidades de mejora

- Fortalecer la gestión económica.
- Mejorar la trazabilidad del cronograma.
- Formalizar la aceptación de requisitos.
- Mantener actualizados los radiadores de información.
- Ampliar las validaciones operativas.
- Incorporar mediciones de satisfacción de interesados.
- Fortalecer la documentación de reuniones.
- Formalizar los procesos administrativos de cierre y transferencia.

Estas oportunidades se encuentran consolidadas como recomendaciones para la continuidad del producto y la ejecución de futuros proyectos.

## 6. Plan de Mejora Continua

El plan de mejora continua reúne las recomendaciones derivadas de las experiencias técnicas y de gestión del proyecto.

| ID | Acción de mejora | Área de referencia | Momento recomendado de aplicación | Indicador de seguimiento |
|---|---|---|---|---|
| AM-01 | Consolidar matriz RF/RNF y aceptación. | PM y QA | Durante cada incremento y cierre | Porcentaje de requisitos con evidencia y aceptación. |
| AM-02 | Registrar fechas planificadas y reales. | Project Manager | Desde la planificación | Porcentaje de actividades con fechas completas. |
| AM-03 | Implementar control periódico de costos. | Project Manager | Desde el inicio | Porcentaje de costos respaldados. |
| AM-04 | Preparar infraestructura de pruebas reproducible. | DevOps y equipo técnico | Primer sprint | Entornos disponibles y validados. |
| AM-05 | Mantener pruebas de regresión. | Desarrollo y QA | Cada incremento | Resultados de pruebas y defectos reincidentes. |
| AM-06 | Actualizar radiadores de información. | Equipo Scrum | Diariamente | Registros actualizados por sprint. |
| AM-07 | Aplicar encuestas de satisfacción. | Project Manager | Revisiones y cierre | Participantes y valoración obtenida. |
| AM-08 | Validar accesibilidad manual. | Frontend y QA | Antes de aceptación | Criterios manuales verificados. |
| AM-09 | Verificar infraestructura pública. | DevOps | Antes del despliegue | TLS, secretos y pipeline validados. |
| AM-10 | Consolidar indicadores ambientales. | Equipo técnico | Validación operativa | Distancia, combustible y CO₂ comparables. |
| AM-11 | Formalizar retrospectivas. | Equipo Scrum | Final de cada sprint | Acuerdos con responsables y seguimiento. |
| AM-12 | Formalizar transferencia y cierre. | Project Manager | Cierre administrativo | Acta y entregables aceptados. |

Las áreas y momentos de aplicación constituyen referencias metodológicas para futuros equipos. No representan asignaciones individuales ni compromisos de ejecución formalmente aprobados.

### 6.1. Ciclo de mejora continua

La aplicación de las lecciones aprendidas puede organizarse mediante el ciclo Planificar, Hacer, Verificar y Actuar (PHVA).

**Figura 7. Ciclo de mejora continua**

```mermaid
flowchart LR
    A[Planificar] --> B[Hacer]
    B --> C[Verificar]
    C --> D[Actuar]
    D --> A
```

| Etapa | Aplicación recomendada |
|---|---|
| Planificar | Identificar problemas, definir objetivos y establecer indicadores. |
| Hacer | Implementar acciones de mejora y prácticas técnicas. |
| Verificar | Evaluar resultados mediante pruebas, métricas y evidencias. |
| Actuar | Estandarizar prácticas efectivas y corregir desviaciones. |

La mejora continua permite reutilizar el conocimiento obtenido y reducir la recurrencia de problemas durante futuros proyectos tecnológicos.

## 7. Transferencia y Conservación del Conocimiento

### 7.1. Activos de conocimiento

Los siguientes activos constituyen fuentes de aprendizaje reutilizables para futuros proyectos:

| Activo | Conocimiento transferible |
|---|---|
| Código fuente | Arquitectura, implementación y reglas de negocio. |
| Documentación de requisitos | Definición funcional y criterios de aceptación. |
| Algoritmos de optimización | Aplicación de GA, VRPTW y Green VRP. |
| Pruebas automatizadas | Estrategias de verificación y regresión. |
| Configuración PostGIS | Validación espacial y persistencia. |
| Reportes de calidad | Cobertura, análisis estático y resultados de pruebas. |
| Registros de riesgos | Identificación y respuesta a impedimentos. |
| Documentación de instalación | Preparación y ejecución del entorno. |
| Documentos de gestión | Planificación, seguimiento y cierre híbrido. |
| Reporte de lecciones aprendidas | Experiencias y recomendaciones reutilizables. |

### 7.2. Estrategia de conservación y transferencia

La conservación del conocimiento se sustenta en la documentación técnica y de gestión disponible en el repositorio del proyecto.

Las recomendaciones de transferencia comprenden:

- Conservar la documentación en el repositorio del proyecto.
- Mantener enlaces relativos y navegación desde el README.
- Registrar versiones y modificaciones.
- Documentar configuraciones y dependencias.
- Mantener instrucciones reproducibles de instalación y pruebas.
- Conservar evidencias originales de validación.
- Diferenciar resultados reales de simulaciones.
- Facilitar el acceso a las recomendaciones de continuidad.
- Registrar la recepción y aceptación de los activos cuando corresponda.

La identificación y consolidación documental de los activos de conocimiento se encuentra completada.

La recepción formal por parte de un equipo operativo externo no se encuentra acreditada mediante un acta independiente.

### 7.3. Contribución a futuros proyectos

| Dimensión | Contribución del conocimiento consolidado |
|---|---|
| Gestión de proyectos | Mejora de la planificación, seguimiento y control. |
| Ingeniería de software | Fortalecimiento de la arquitectura y prácticas de desarrollo. |
| Aseguramiento de calidad | Reutilización de estrategias de pruebas y regresiones. |
| Gestión económica | Incorporación temprana de registros de costos y valor ganado. |
| Gestión ágil | Mejora del seguimiento de sprints y retrospectivas. |
| Sostenibilidad | Evaluación de indicadores ambientales mediante datos comparables. |
| Seguridad | Incorporación de controles verificables desde el diseño. |
| Transferencia tecnológica | Conservación de documentación y procedimientos reproducibles. |

## 8. Trazabilidad Documental

| Documento relacionado | Información vinculada |
|---|---|
| [Reporte de Estado](01%20Reporte%20de%20Estado%20V_1_0_0.md) | Estado técnico, riesgos y resultados consolidados. |
| [Reporte de Variación](02%20Reporte%20de%20Variaci%C3%B3n%20V_1_0_0.md) | Desviaciones, causas y respuestas. |
| [Reporte EVM](03%20Reporte%20de%20An%C3%A1lisis%20de%20Valor%20Ganado%20-%20EVM%20V_1_0_0.md) | Aprendizajes de control económico. |
| [Tableros de Control Híbridos](04%20Tableros%20de%20Control%20-%20H%C3%ADbridos%20V_1_0_0.md) | Indicadores de desempeño. |
| [Radiadores de Información](05%20Radiadores%20de%20Informaci%C3%B3n%20V_1_0_0.md) | Seguimiento ágil y retrospectivas. |
| [Reporte Final del Proyecto](06%20Reporte%20Final%20del%20Proyecto%20V_1_0_0.md) | Resultados consolidados y cierre. |
| [Presupuesto del proyecto](../02%20Planificacion/04_presupuesto_del_proyecto_v_1_0_0.md) | Estimación económica y valor planificado referencial. |
| [README principal](../../README.md) | Acceso a la documentación general del proyecto. |

La trazabilidad documental permite relacionar las experiencias obtenidas con los resultados técnicos, indicadores de gestión, riesgos y recomendaciones de continuidad.

## 9. Conclusiones Finales

1. La aplicación de un enfoque híbrido permitió combinar prácticas predictivas de planificación y control con mecanismos adaptativos de desarrollo incremental.

2. La separación entre implementación, verificación y aceptación constituye una de las principales lecciones relacionadas con la gestión del alcance.

3. La disponibilidad anticipada de entornos reproducibles facilita la ejecución de pruebas y reduce impedimentos durante la integración.

4. Las pruebas automatizadas y de regresión permitieron identificar y corregir defectos de autorización, integridad, privacidad, paginación y persistencia.

5. Los resultados técnicos favorables deben interpretarse considerando el alcance, entorno y condiciones de las mediciones realizadas.

6. La gestión del cronograma requiere fechas reales, dependencias y líneas base que permitan calcular desviaciones de manera verificable.

7. El control económico debe iniciarse desde la planificación, registrando costos reales, horas ejecutadas y valor del trabajo realizado.

8. La participación de los interesados y la aceptación formal son indispensables para determinar el cumplimiento integral de los objetivos del proyecto.

9. La sostenibilidad debe evaluarse mediante indicadores operativos comparables, evitando confundir resultados sintéticos con beneficios ambientales reales.

10. La documentación de riesgos, incidentes, retrospectivas y acuerdos fortalece la mejora continua y la transferencia de conocimiento.

11. La formalización del cierre requiere evidencias técnicas, económicas, administrativas y de aceptación que permitan acreditar el cumplimiento integral de los objetivos.

12. El análisis consolidó 15 lecciones aprendidas, de las cuales 13 corresponden a prioridad alta y dos a prioridad media.

13. Las 12 acciones de mejora continua constituyen recomendaciones aplicables a futuros proyectos y a la evolución de la plataforma.

14. Los activos de conocimiento identificados permiten conservar experiencias relacionadas con arquitectura, optimización, calidad, planificación y gestión de riesgos.

15. La elaboración y revisión de los siete documentos de cierre fortalece la trazabilidad y conservación del conocimiento generado durante el proyecto.

16. El Reporte Final de Lecciones Aprendidas constituye un entregable definitivo que consolida las experiencias, prácticas efectivas, limitaciones y recomendaciones derivadas de EcoLogística Junín.

## 10. Validación y Cierre del Reporte

### 10.1. Estado de consolidación documental

| Componente | Estado final |
|---|---|
| Elaboración del reporte | Finalizada |
| Revisión documental | Completada |
| Consolidación de fuentes y evidencias | Completada dentro del alcance disponible |
| Análisis de las ocho categorías de gestión | Finalizado |
| Consolidación de lecciones aprendidas | Finalizada |
| Clasificación de prioridades | Incorporada |
| Consolidación de retrospectivas disponibles | Finalizada |
| Plan de mejora continua | Elaborado y revisado |
| Identificación de activos de conocimiento | Completada |
| Trazabilidad documental | Incorporada |
| Conclusiones finales | Consolidadas |
| Estado del documento | Finalizado y revisado |

### 10.2. Consolidación de los documentos de cierre

| N.º | Documento | Estado |
|---:|---|---|
| 01 | Reporte de Estado | Finalizado y revisado |
| 02 | Reporte de Variación | Finalizado y revisado |
| 03 | Reporte de Análisis de Valor Ganado — EVM | Finalizado y revisado |
| 04 | Tableros de Control Híbridos | Finalizado y revisado |
| 05 | Radiadores de Información | Finalizado y revisado |
| 06 | Reporte Final del Proyecto | Finalizado y revisado |
| 07 | Reporte Final de Lecciones Aprendidas | Finalizado y revisado |
| **Total** | **7 documentos** | **100 % de elaboración y revisión** |

### 10.3. Declaración de cierre documental

El presente Reporte Final de Lecciones Aprendidas consolida las experiencias obtenidas durante el desarrollo del proyecto EcoLogística Junín, considerando las evidencias técnicas y documentales disponibles.

Las prácticas efectivas, oportunidades de mejora, lecciones aprendidas y recomendaciones se encuentran organizadas y revisadas como parte de los entregables correspondientes a la evaluación final de la semana 16.

Las limitaciones históricas identificadas forman parte del análisis definitivo y no representan actividades inconclusas de elaboración o revisión documental.

El presente documento no sustituye un acta formal de retrospectiva, aceptación administrativa o transferencia operativa.

**Estado final del entregable: Finalizado y revisado.**

---

[Volver al README principal](../../README.md)
