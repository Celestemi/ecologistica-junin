[Volver al README principal](../../README.md)

# Reporte Final de Lecciones Aprendidas (Final Lessons Learned Report)

- **Proyecto:** EcoLogística Junín — EcoLogística Huancayo.
- **Organización beneficiaria del caso académico:** DistriRápido S.A.C.
- **Curso:** Taller de Proyectos 2.
- **Periodo:** Evaluación final y cierre del proyecto — Semana 16.
- **Enfoque de gestión:** Híbrido — Predictivo y Adaptativo.
- **Fecha de corte:** 29/11/2026.
- **Fecha de reunión de cierre:** Pendiente de realización o acreditación documental.
- **Versión:** 1.1.1.

**Fuentes:** Retrospectivas de Sprint 1, Sprint 2 y Sprint 3, informe de calidad, análisis Playwright del Sprint 4, registros de riesgos e impedimentos y resultados de la validación técnica local del 29/11/2026.

Las lecciones identificadas se fundamentan en las evidencias documentales y técnicas disponibles. Las recomendaciones y compromisos propuestos requieren revisión y aprobación del equipo.

## 0. Introducción

La gestión de lecciones aprendidas constituye un componente fundamental del cierre de proyectos, debido a que permite transformar las experiencias obtenidas durante la planificación, ejecución, seguimiento y validación en conocimiento reutilizable.

En EcoLogística Junín, la aplicación de un enfoque híbrido permitió identificar aprendizajes relacionados con la gestión del alcance, planificación temporal, estimación de recursos, desarrollo incremental, aseguramiento de calidad, sostenibilidad y coordinación del equipo.

El presente reporte consolida las prácticas efectivas, dificultades identificadas y recomendaciones destinadas a fortalecer la ejecución de futuros proyectos de desarrollo de software.

### 0.1. Objetivos del reporte

- Identificar las prácticas que contribuyeron favorablemente al desarrollo del proyecto.
- Analizar las dificultades técnicas y de gestión.
- Documentar las causas y consecuencias de los problemas identificados.
- Establecer recomendaciones para futuros equipos.
- Promover la mejora continua y transferencia de conocimiento.
- Fortalecer la trazabilidad entre planificación, ejecución, validación y aceptación.

## 1. Matriz Consolidada de Aprendizajes

| Categoría de gestión | Prácticas efectivas (Qué mantener) | Oportunidades de mejora (Qué evitar o ajustar) | Recomendaciones para futuros equipos |
|---|---|---|---|
| Desempeño del equipo | Separación entre implementación y verificación; identificación de responsabilidades técnicas y necesidades de QA/DevOps. | Ausencia de registros completos de participación, satisfacción y acuerdos de ceremonias. | Definir responsables, registrar acuerdos, realizar seguimiento de compromisos y aplicar encuestas periódicas. |
| Evolución y control del alcance | Conservación del catálogo de requisitos y vinculación del incremento B-08 con criterios concretos. | Diferencias entre numeraciones RF y estados Done sin aceptación acreditada. | Mantener una matriz única de trazabilidad RF/RNF, US/EN, pruebas, resultados y aceptación. |
| Cronograma híbrido | Organización de hitos por iteraciones y dependencias técnicas. | Ausencia de fechas reales consolidadas, dependencias y calendario aprobado. | Establecer una línea base temporal y registrar fechas reales, desviaciones y aceptación. |
| Presupuesto y costos | Desglose referencial de recursos humanos, herramientas, infraestructura y contingencia. | Ausencia de BAC aprobado, PV temporal, EV valorizado y AC sustentado. | Aprobar el presupuesto y registrar horas, costos y obligaciones por paquete de trabajo desde el inicio. |
| Técnicas de estimación | Utilización de Story Points y estimaciones de horas por rol. | Diferencias entre registros de Story Points sin conciliación; ausencia de velocidad histórica acreditada. | Estimar utilizando datos históricos comparables, capacidad real y trabajo aceptado. |
| Aseguramiento de calidad | Pruebas automatizadas, regresiones, entornos aislados y umbrales de cobertura explícitos. | Validaciones locales insuficientes para acreditar aceptación integral, seguridad pública y disponibilidad operativa. | Implementar pruebas reproducibles, integración continua y criterios de aceptación verificables. |
| Involucramiento de interesados | Identificación de interesados y criterios de revisión. | Ausencia de encuestas, aceptación formal y participación acreditada de usuarios objetivo. | Definir responsables de aceptación y registrar evaluaciones, demostraciones y satisfacción. |
| Riesgos, incidentes e impedimentos | Registro de impedimentos y corrección de defectos mediante pruebas de regresión. | Validación operativa incompleta y riesgos residuales de infraestructura, accesibilidad y recuperación. | Mantener registros actualizados, responsables, fechas y evidencias de cierre. |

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
- Evitar considerar una propuesta como un compromiso aprobado.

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
| Resultado | Aprobado, fallido o pendiente. |
| Evidencia | Reporte, captura o registro técnico. |
| Aceptante | Responsable de aprobar el requisito. |
| Fecha | Fecha de verificación y aceptación. |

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
| Subtotal estimado | USD 120.000 |
| Reserva de contingencia (12 %) | USD 14.400 |
| Presupuesto total estimado | USD 134.400 |
| Horas planificadas | 3.000 h |
| Costo real acreditado | No disponible |
| Valor ganado acreditado | No disponible |

El presupuesto constituye una estimación académica y no acredita por sí mismo una línea base formalmente aprobada.

**Prácticas efectivas:**

- Desglose de componentes presupuestarios.
- Identificación de recursos y herramientas.
- Consideración de una reserva de contingencia.
- Documentación de supuestos de estimación.

**Oportunidades de mejora:**

- Aprobar formalmente el presupuesto.
- Distribuir el presupuesto por paquetes de trabajo y periodos.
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

Mantener un registro de estimaciones por sprint que permita comparar el trabajo comprometido, completado, pendiente y modificado.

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

Las pruebas backend corresponden a la misma suite de 250 casos ejecutada en Linux y Windows.

Las pruebas E2E corresponden a 29 casos ejecutados en tres navegadores. El total de 442 no representa necesariamente escenarios funcionales únicos.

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
| Recuperación offline | La persistencia requiere comprobar reconexión y expiración de sesión. | Evaluar sincronización, duplicidad y conservación de operaciones pendientes. |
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

Sin embargo, no se dispone de registros suficientes de aceptación formal, encuestas de satisfacción o participación acreditada de usuarios objetivo.

**Prácticas efectivas:**

- Identificación de interesados.
- Definición de necesidades funcionales.
- Preparación de demostraciones.
- Documentación de resultados técnicos.

**Oportunidades de mejora:**

- Definir responsables de aceptación.
- Involucrar usuarios objetivo durante las iteraciones.
- Registrar observaciones
