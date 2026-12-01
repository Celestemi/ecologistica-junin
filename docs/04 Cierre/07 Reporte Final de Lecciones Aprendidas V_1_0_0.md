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
| Cumplimiento ágil simulado | 77/94 SP (81,91 %) y 20/25 actividades (80,00 %) |
| Costo acumulado simulado / costo final proyectado | USD 130.000,00 / USD 132.707,21 |
| Estado del presente reporte | Finalizado |

Los principales aprendizajes se relacionan con la necesidad de mantener una adecuada trazabilidad de requisitos, registrar información económica desde el inicio, preparar entornos reproducibles, fortalecer las pruebas automatizadas y diferenciar los resultados técnicos de la aceptación formal del producto.

La documentación consolidada constituye un activo de conocimiento reutilizable para futuros proyectos tecnológicos.

**Semáforo de gestión:** 🟡 Estado general y cronograma; 🟢 costos del escenario simulado; ⚪ costos reales sin acreditar. Las cifras del escenario sustentan reflexiones académicas. Las evidencias técnicas corresponden al 29/11/2026 y el corte económico al 30/11/2026.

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

**Reflexión del ejercicio académico.** El Mood Chart ilustra la evolución de la percepción del equipo con 2,75; 2,50; 3,50 y 4,00 sobre 5. La diferencia entre el inicio y el final es de +1,25 puntos. El ejercicio muestra cómo detectar cambios que merecen conversación. Para gestionar recursos y comunicación, conviene registrar carga por rol, impedimentos y acuerdos del sprint, y contrastar sus efectos con mediciones periódicas del equipo.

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

**Reflexión del ejercicio académico.** Contar agrupadores completos con el mismo peso da 5 de 7 (71,43 %), por encima del umbral de 70 %. La regla exige verificar todas las condiciones de cada agrupador. El catálogo y la matriz RF/RNF siguen siendo la base para verificar y formalizar la aceptación.

### 2.3. Desempeño e integración del cronograma híbrido

**Experiencia identificada:**

La planificación estableció hitos asociados a las semanas 3, 7, 11 y 14, permitiendo organizar el desarrollo por iteraciones.

La ausencia de fechas reales consolidadas y dependencias aprobadas limita la evaluación histórica del desempeño temporal. El cronograma se mantiene en amarillo.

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

**Reflexión del ejercicio académico.** El Reporte de Variación ilustra diferencias de +2, +3, +3 y +2 días calendario para las cuatro iteraciones, 0 días para la consolidación documental y +1 día para la sustentación. Cada diferencia se obtiene restando fechas. El SPI de 0,98 y la brecha de 2,00 puntos porcentuales de avance se calculan por separado con PV y EV. Para estimar impacto en la ruta crítica se requieren fechas reales y dependencias verificables.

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

El BAC y el PV son referenciales. El EV, el AC y sus indicadores pertenecen al escenario simulado. El EAC expresa una proyección de cierre.

| Indicador al 30/11/2026 | Resultado consolidado |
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

**Reflexión del ejercicio académico.** El AC representa el costo acumulado simulado al corte. El EAC de la fórmula 3 proyecta el costo final sumando al AC el ETC de USD 2.707,21. La VAC favorable de USD 1.692,79 compara el BAC con esa proyección. Para ilustrar la contingencia se imputaron primero USD 120.000,00 de costos base. El consumo de USD 10.000,00 deja USD 4.400,00 de reserva en el escenario. La lección de control es conciliar gastos, avance valorizado y uso autorizado de reserva en cada corte, conservando separados los importes acumulados y los pronósticos.

### 2.5. Técnicas de estimación

**Experiencia identificada:**

El proyecto utiliza Story Points para estimar elementos del backlog y horas por rol para elaborar estimaciones de recursos.

Las revisiones documentales de los sprints 1 y 2 registran, respectivamente, 20 y 34 SP comprometidos y 0 SP como Done en cada corte. Las capturas históricas contienen referencias de 39, 47 y 34 SP.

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

| Sprint simulado | SP comprometidos | SP completados / velocidad | Actividades comprometidas | Actividades completadas / Throughput | WIP cierre / máximo | Cycle Time medio (días) | Lead Time medio (días) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 20 | 17 | 6 | 5 | 1 / 3 | 1,80 | 3,60 |
| 2 | 34 | 26 | 5 | 4 | 1 / 4 | 2,75 | 4,25 |
| 3 | 20 | 16 | 6 | 4 | 1 / 4 | 2,50 | 4,00 |
| 4 | 20 | 18 | 8 | 7 | 1 / 4 | 1,71 | 4,00 |
| Consolidado | 94 | 77 | 25 | 20 | No aplica | 2,10 | 3,95 |

**Reflexión del ejercicio académico.** Los 77 de 94 SP completados representan 81,91 % y las 20 de 25 actividades representan 80,00 %. La velocidad promedio es 19,25 SP por sprint y el Throughput promedio, 5 actividades por sprint. El WIP cuenta actividades iniciadas pendientes. Las medias de Cycle Time y Lead Time usan los días calendario de las actividades completadas. El consolidado promedia los tiempos de las 20 actividades terminadas. Los WIP se comparan por sprint. Usar transiciones fechadas y medir por separado esfuerzo y flujo permite comparar sprints sin mezclar actividades, SP, horas y costos.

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

**Reflexión del ejercicio académico.** El ejemplo de 9 valoraciones favorables de 10 equivale a 90,00 % y supera el umbral ilustrativo de 80,00 %. Para aplicar esta medición se deben acordar de antemano el criterio de favorabilidad, la población, la fecha y el responsable de la aceptación. La encuesta real y la intervención de los usuarios objetivo siguen sin acreditarse.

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
| Tiempo máximo de generación — Linux | 5,3258 s |
| Límite de generación | 45 s |
| Tiempo máximo de reoptimización — Linux | 5,4984 s |
| Límite de reoptimización | 30 s |

**Figura 5. Comparación de tiempos de optimización en Linux**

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

| Indicador | Meta del proyecto | Aprendizaje consolidado | Línea base | Resultado y naturaleza |
| --- | --- | --- | --- | --- |
| Reducción de distancia | ≥15 % | Comparar contra la misma secuencia de referencia y demanda. | 300 km/jornada | 249 km/jornada y reducción de 17,00 %. Cumple en el ejercicio. |
| Reducción de emisiones de CO₂ | ≥10 % mensual | Registrar consumos y unidades, y aplicar el mismo factor por combustible. | 1.618,32 kg CO₂/mes | 1.343,20 kg CO₂/mes y reducción de 17,00 %. Cumple en el ejercicio. |
| Cumplimiento de ventanas horarias | ≥90 % | Registrar horas reales y comparar cohortes representativas. | 78,00 % supuesto | 141 de 150 (94,00 %). Cumple en el ejemplo. |
| Generación de rutas | ≤45 segundos | Comprobar tiempo y factibilidad conjuntamente. | Límite de 45 s | 5,3258 s de máximo documentado en Linux. Cumple en el banco sintético. |
| Reoptimización | ≤30 segundos | Validar restricciones y conservar entregas completadas. | Límite de 30 s | 5,4984 s de máximo documentado en Linux. Cumple en el banco sintético. |

El ejercicio reutiliza 20 jornadas comparables por mes y un rendimiento constante de 10 km/L de diésel. Los consumos mensuales son 600 L en la referencia y 498 L en la variante. Según RN-006 se dividen los litros entre 3,78541 L/gal y se multiplican por 10,21 kg de CO₂/gal. Las reducciones se calculan como (base − variante) / base × 100 antes de redondear. Los registros sintéticos documentados en pruebas se mantienen separados de este ejercicio y de las mediciones de campo.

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

| ID | Lección aprendida | Categoría | Prioridad de referencia | Situación identificada | Causa o limitación | Impacto | Indicador relacionado | Acción de mejora y prevención |
|---|---|---|---|---|---|---|---|---|
| LA-01 | Formalizar responsabilidades y acuerdos del equipo. | Equipo | Alta | Registros parciales de participación y acuerdos. | Falta de un registro sistemático de decisiones, responsables y capacidad. | Dificulta dar seguimiento a compromisos y carga por rol. | Mood Chart ilustrativo de 2,75/5 a 4,00/5. | Registrar responsables, acuerdos, impedimentos y percepción en cada retrospectiva. |
| LA-02 | Diferenciar implementación, verificación y aceptación. | Alcance | Alta | Verificaciones técnicas sin aceptación integral acreditada. | Evidencia parcial de revisión por pares, staging y aceptación. | Impide declarar el cumplimiento formal del incremento. | 5/7 agrupadores (71,43 %) en el ejercicio. | Separar implementación, verificación y aceptación mediante criterios de salida por agrupador. |
| LA-03 | Mantener una matriz única de trazabilidad. | Alcance | Alta | Numeraciones RF y estados de historia requieren conciliación. | Los requisitos, historias y evidencias se registran en artefactos distintos. | Dificulta determinar qué condición se verificó y quién la aceptó. | B-08: 14 casos PostGIS documentados. | Asignar identificadores y vincular RF/RNF, US/EN, prueba, resultado, aceptante y fecha. |
| LA-04 | Registrar fechas reales y dependencias. | Cronograma | Alta | Fechas reales y dependencias incompletas. | Seguimiento histórico temporal insuficiente. | Limita la medición del atraso y la ruta crítica. | SPI simulado 0,98. Diferencias simuladas de 0 a 3 días por hito. | Registrar inicio, fin, dependencias y cambios aprobados. Calcular días por diferencia de fechas. |
| LA-05 | Consolidar costos y horas desde el inicio. | Presupuesto | Alta | Presupuesto referencial disponible y conciliación real pendiente. | Horas, obligaciones y costos sin consolidar por paquete. | Limita la acreditación de costos y uso de reserva. | AC del escenario y EAC proyectado de USD 130.000,00 y USD 132.707,21, respectivamente. | Conciliar horas, costos y valor ganado por periodo. Registrar autorizaciones de contingencia. |
| LA-06 | Utilizar estimaciones históricas comparables. | Estimación | Media | Estimaciones de SP sin serie histórica conciliada. | Cortes y criterios de finalización heterogéneos. | Reduce la comparabilidad de estimaciones. | Velocidad simulada de 19,25 SP por sprint; 0 SP Done en los cortes históricos 1 y 2. | Fijar el compromiso en D0 y registrar cambios, capacidad y aceptación a cada cierre. |
| LA-07 | Preparar entornos de prueba reproducibles. | Calidad | Alta | PostGIS inicialmente indisponible. | Dependencia de infraestructura de prueba. | Bloqueó verificaciones de integración en el corte anterior. | IMP-010 y 14 casos B-08 aprobados posteriormente. | Preparar entornos aislados y verificar su disponibilidad desde el primer sprint. |
| LA-08 | Incorporar pruebas negativas y regresiones. | Calidad | Alta | Defectos de autorización, integridad, privacidad y paginación. | Controles y contratos que requerían corrección. | Riesgo de acceso indebido o inconsistencias funcionales. | 442 resultados aprobados por categoría al corte técnico. | Vincular defectos a casos negativos y mantener regresiones reproducibles. |
| LA-09 | Complementar accesibilidad automatizada con pruebas manuales. | Calidad | Alta | Contraste residual y falta de validación manual con lector de pantalla. | Cobertura parcial de las comprobaciones automatizadas. | La conformidad integral queda por acreditar. | Contraste de 2,45:1 en la nota geodésica. | Probar con lector de pantalla y verificar contraste y navegación antes de la aceptación. |
| LA-10 | Registrar aceptación y satisfacción de interesados. | Stakeholders | Alta | Sin medición histórica de satisfacción ni aceptación integral. | Ausencia de encuestas y registros suficientes de participación. | Limita la evaluación de utilidad y expectativas. | 9/10 valoraciones favorables en el ejemplo ilustrativo. | Acordar la escala, registrar participantes y separar satisfacción de aceptación formal. |
| LA-11 | Mantener evidencia de las respuestas a riesgos. | Riesgos | Alta | Impedimentos técnicos corregidos y riesgos residuales abiertos. | Dependencias de entorno y condiciones de operación no cubiertas. | Persisten riesgos de despliegue, accesibilidad y recuperación. | IMP-010 documentado y TLS público sin acreditar. | Mantener registros de responsables, respuestas y evidencia antes de cerrar cada riesgo. |
| LA-12 | Validar factibilidad además del rendimiento. | Optimización | Alta | Las rutas deben ser factibles además de rápidas. | Capacidad, jornada y ventanas condicionan la factibilidad. | Un cálculo rápido puede producir recorridos inválidos. | 3/3 escenarios sintéticos factibles con 150 pedidos y 15 vehículos cada uno. | Verificar asignación única y restricciones antes de publicar. Registrar tiempos por entorno. |
| LA-13 | Medir sostenibilidad con datos operativos comparables. | Sostenibilidad | Alta | Mediciones de campo pendientes. | Faltan jornadas comparables con consumos y entregas registrados. | Limita la acreditación de ahorros reales y puntualidad. | 17,00 % de reducción mensual de CO₂ y 94,00 % de puntualidad en los ejercicios. | Medir distancia, combustible y horarios con las mismas condiciones y documentar factores. |
| LA-14 | Mantener radiadores de información actualizados. | Gestión ágil | Media | Jira sin una serie diaria suficiente para reconstruir el flujo. | Capturas estáticas y transiciones históricas incompletas. | Limita detectar acumulaciones y estimar capacidad real. | 25 actividades simuladas, 5 completadas por sprint en promedio y WIP de cierre de 1 en cada sprint. | Exportar transiciones fechadas y actualizar WIP, Throughput y tiempos durante el sprint. |
| LA-15 | Formalizar transferencia y cierre administrativo. | Cierre | Alta | 7/7 documentos finalizados y transferencia formal sin acreditar. | Faltan registros de aprobación, recepción y responsables receptores. | Condiciona el cierre administrativo y la continuidad. | 100 % de elaboración y revisión documental. | Definir el receptor y documentar la aceptación y la transferencia con evidencias verificables. |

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
| AM-03 | Conciliar AC, avance valorizado y uso autorizado de reserva por paquete. | Project Manager | Desde el inicio | Costos respaldados / costos registrados y saldo de contingencia. |
| AM-04 | Preparar infraestructura de pruebas reproducible. | DevOps y equipo técnico | Primer sprint | Entornos disponibles y validados. |
| AM-05 | Mantener pruebas de regresión. | Desarrollo y QA | Cada incremento | Resultados de pruebas y defectos reincidentes. |
| AM-06 | Exportar transiciones de Jira y actualizar radiadores. | Equipo Scrum | Diariamente | WIP, Throughput, Cycle Time, Lead Time y SP comprometidos/completados. |
| AM-07 | Aplicar instrumentos de satisfacción y percepción con criterios acordados. | Project Manager | Revisiones y cierre | Valoraciones favorables / válidas y promedio de percepción del equipo. |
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

7. El ejercicio económico muestra una VAC favorable de USD 1.692,79 y diferencia el AC acumulado de la proyección a la conclusión. Para acreditar el desempeño se requiere registrar horas, costos y valor del trabajo desde la planificación.

8. La participación de los interesados y la aceptación formal son indispensables para determinar el cumplimiento integral de los objetivos del proyecto.

9. El ejercicio ambiental ilustra reducciones de 17,00 % en distancia y CO₂. Su verificación en campo requiere recorridos, combustible y condiciones comparables. El ejercicio de ventanas alcanza 94,00 % y el de satisfacción 90,00 %; ambos requieren registros reales para evaluar el desempeño operativo.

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
| Estado general y cronograma | 🟡 Amarillo |
| Costos | 🟢 Escenario simulado / ⚪ desempeño real sin acreditar |
| Aceptación, transferencia y cierre administrativo formal | Documentación formal pendiente de acreditación |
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
