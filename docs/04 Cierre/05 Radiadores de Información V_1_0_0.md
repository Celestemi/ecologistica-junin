[Volver al README principal](../../README.md)

# Radiadores de Información (Information Radiators)

- **Proyecto:** EcoLogística Junín — EcoLogística Huancayo.
- **Marco ágil utilizado:** Scrum dentro del enfoque híbrido de gestión del proyecto.
- **Periodo reportado:** Evaluación final y cierre del proyecto — Semana 16.
- **Fecha de corte:** 29/11/2026.
- **Frecuencia de actualización propuesta:** Diaria durante la ejecución y al finalizar cada sprint.
- **Responsable propuesto:** Project Manager y equipo Scrum.
- **Versión:** 1.1.0.

## 0. Introducción

Los radiadores de información constituyen herramientas visuales que permiten comunicar de manera transparente el estado del trabajo, el progreso de los entregables, los impedimentos y las oportunidades de mejora del equipo.

En el proyecto EcoLogística Junín, estos instrumentos complementan los mecanismos de control predictivo mediante el seguimiento adaptativo de las actividades de desarrollo, integración, pruebas y validación del producto.

El presente documento integra los siguientes radiadores:

- Burndown Chart.
- Burnup Chart.
- Task Board o tablero Kanban.
- Mood Chart.
- Tableros de retrospectiva.

Se diferencia expresamente entre las evidencias documentales disponibles, los ejercicios simulados y las propuestas de seguimiento, evitando presentar datos ilustrativos como resultados reales del proyecto.

## 1. Burndown Chart (Trabajo Restante)

### 1.1. Objetivo del radiador

El Burndown Chart permite visualizar la cantidad de trabajo pendiente durante un sprint y comparar su evolución con una trayectoria ideal de finalización.

Su utilización facilita la identificación de desviaciones, acumulación de actividades, impedimentos y riesgos relacionados con el cumplimiento del compromiso del sprint.

### 1.2. Evidencias disponibles del proyecto

Las actas disponibles registran los siguientes resultados en sus respectivos cortes:

| Sprint | Story Points comprometidos | Story Points registrados como Done | Cumplimiento registrado |
|---|---:|---:|---:|
| Sprint 1 | 20 | 0 | 0 % |
| Sprint 2 | 34 | 0 | 0 % |
| Sprint 3 | No consolidado | No consolidado | No determinado |
| Sprint final | No consolidado | No consolidado | No determinado |

Los resultados de los sprints 1 y 2 corresponden exclusivamente a los cortes registrados en sus actas y no representan necesariamente su situación definitiva.

No se dispone de una serie diaria auténtica que permita reconstruir el Burndown Chart real de los sprints.

### 1.3. Ejercicio simulado de seguimiento

Para demostrar la aplicación del radiador se conserva el ejercicio metodológico de ocho actividades, identificadas desde R4-01 hasta R4-08, con un compromiso inicial de 20 Story Points.

| Día | Trabajo restante ideal (SP) | Trabajo restante simulado (SP) | Diferencia (SP) |
|---|---:|---:|---:|
| D0 | 20 | 20 | 0 |
| D1 | 16 | 20 | +4 |
| D2 | 12 | 18 | +6 |
| D3 | 8 | 15 | +7 |
| D4 | 4 | 9 | +5 |
| D5 | 0 | 2 | +2 |

**Figura 1. Burndown Chart — ejercicio simulado**

```mermaid
xychart-beta
    title "Burndown simulado - Trabajo restante"
    x-axis [D0, D1, D2, D3, D4, D5]
    y-axis "Story Points restantes" 0 --> 20
    line [20, 20, 18, 15, 9, 2]
    line [20, 16, 12, 8, 4, 0]
```

La primera línea representa el trabajo restante simulado y la segunda representa la trayectoria ideal.

### 1.4. Análisis de velocidad y tasa de finalización

Para el ejercicio simulado:

| Indicador | Resultado |
|---|---:|
| Compromiso inicial | 20 SP |
| Trabajo completado | 18 SP |
| Trabajo pendiente | 2 SP |
| Duración | 5 días |
| Ritmo ideal diario | 4 SP/día |
| Ritmo promedio simulado | 3,6 SP/día |
| Cumplimiento del compromiso | 90 % |
| Trabajo pendiente porcentual | 10 % |

Cálculo del cumplimiento:

$$Cumplimiento = \frac{18}{20} \times 100 = 90\%$$

Cálculo del ritmo promedio diario:

$$Ritmo = \frac{18}{5} = 3.6\ SP/dia$$

La velocidad del sprint simulado corresponde a 18 Story Points completados, mientras que el ritmo promedio diario corresponde a 3,6 Story Points por día.

### 1.5. Interpretación

En el escenario simulado se observa que durante los primeros días el trabajo restante permanece por encima de la trayectoria ideal.

La mayor desviación se presenta en D3, con siete Story Points adicionales respecto al trabajo restante esperado.

Durante D4 y D5 se produce una recuperación progresiva. Sin embargo, el sprint finaliza con dos Story Points pendientes, equivalentes al 10 % del compromiso inicial.

Este comportamiento permitiría identificar oportunidades de mejora relacionadas con la distribución del trabajo, la resolución temprana de impedimentos y la revisión continua de entregables.

Los resultados corresponden exclusivamente al ejercicio simulado y no constituyen evidencia de la velocidad real del equipo EcoLogística Junín.

### 1.6. Acciones de mejora propuestas

- Registrar diariamente los Story Points pendientes.
- Actualizar el estado de las actividades durante el Daily Scrum.
- Identificar impedimentos desde los primeros días del sprint.
- Registrar modificaciones del compromiso inicial.
- Reconocer como completado únicamente el trabajo que cumpla la Definition of Done.
- Exportar el Burndown Chart auténtico desde Jira.

## 2. Burnup Chart (Trabajo Completado y Cambios de Alcance)

### 2.1. Objetivo del radiador

El Burnup Chart permite visualizar el trabajo completado de manera acumulada y compararlo con el alcance total comprometido.

A diferencia del Burndown Chart, facilita la identificación de incrementos o reducciones del alcance durante la ejecución.

### 2.2. Evidencias disponibles

El proyecto dispone de documentación del backlog y registros técnicos de implementación.

Sin embargo, no se dispone de una serie histórica conciliada que permita determinar:

- Story Points aceptados diariamente.
- Alcance inicial y alcance final por sprint.
- Incorporación o eliminación de historias de usuario.
- Fechas de modificaciones aprobadas.
- Evolución acumulada del trabajo completado.

Por consiguiente, no es posible reconstruir un Burnup Chart real con los registros actualmente disponibles.

### 2.3. Ejercicio simulado

Se conserva el escenario metodológico de 20 Story Points distribuidos en ocho actividades.

| Día | Alcance total simulado (SP) | Trabajo completado simulado (SP) | Cumplimiento acumulado |
|---|---:|---:|---:|
| D0 | 20 | 0 | 0 % |
| D1 | 20 | 0 | 0 % |
| D2 | 20 | 2 | 10 % |
| D3 | 20 | 5 | 25 % |
| D4 | 20 | 11 | 55 % |
| D5 | 20 | 18 | 90 % |

**Figura 2. Burnup Chart — ejercicio simulado**

```mermaid
xychart-beta
    title "Burnup simulado - Trabajo completado y alcance"
    x-axis [D0, D1, D2, D3, D4, D5]
    y-axis "Story Points acumulados" 0 --> 20
    line [0, 0, 2, 5, 11, 18]
    line [20, 20, 20, 20, 20, 20]
```

La primera línea representa el trabajo completado y la segunda representa el alcance total del ejercicio.

### 2.4. Indicadores de finalización

| Indicador | Resultado simulado |
|---|---:|
| Alcance inicial | 20 SP |
| Alcance final | 20 SP |
| Variación del alcance | 0 SP |
| Trabajo completado | 18 SP |
| Trabajo pendiente | 2 SP |
| Actividades planificadas | 8 |
| Actividades completadas | 7 |
| Actividades pendientes | 1 |
| Cumplimiento por Story Points | 90 % |
| Cumplimiento por actividades | 87,5 % |

Cálculo de finalización por actividades:

$$Finalizacion = \frac{7}{8} \times 100 = 87.5\%$$

Cálculo de variación del alcance:

$$Variacion = 20 - 20 = 0\ SP$$

### 2.5. Análisis del crecimiento del alcance frente al trabajo completado

En el ejercicio simulado, el alcance permanece constante durante los cinco días de ejecución.

La cantidad de trabajo completado aumenta progresivamente hasta alcanzar 18 Story Points.

La diferencia final de dos Story Points corresponde a la actividad R4-08, que permanece en revisión dentro del escenario ilustrativo.

La diferencia entre el 90 % de cumplimiento por Story Points y el 87,5 % por actividades se explica porque las actividades pueden presentar distintos niveles de esfuerzo y complejidad.

No se identifican cambios de alcance dentro de la simulación. Esta condición no permite concluir que el alcance real del proyecto haya permanecido constante.

### 2.6. Acciones de mejora propuestas

- Registrar el alcance comprometido al inicio de cada sprint.
- Documentar las historias incorporadas o retiradas.
- Mantener trazabilidad de los cambios aprobados.
- Actualizar diariamente el trabajo completado.
- Obtener el Burnup Chart auténtico desde Jira.

## 3. Task Board / Tablero Kanban

### 3.1. Objetivo del tablero

El tablero de tareas permite visualizar el estado de los elementos de trabajo, facilitar la coordinación del equipo e identificar acumulaciones de actividades en las diferentes etapas del proceso.

### 3.2. Evidencia documental disponible

**Figura 3. Tablero Scrum histórico aportado en la documentación del proyecto**

![Tablero Scrum histórico aportado; no estado actual verificado](../02%20Planificacion/Capturas%20en%20JIRA/04-tablero-scrum.png)

El tablero disponible presenta las siguientes columnas:

| Estado | Descripción |
|---|---|
| To Do | Actividades pendientes de ejecución. |
| In Progress | Actividades actualmente en desarrollo. |
| In Review | Actividades pendientes de revisión. |
| QA | Actividades sometidas a validación de calidad. |
| Done | Actividades registradas como completadas. |

La captura constituye evidencia documental histórica del uso de un tablero Scrum.

No obstante, no se dispone de una fecha de captura o exportación vigente que permita acreditar el estado de las actividades al 29/11/2026.

Los documentos relacionados con roadmap, planificación y releases contienen referencias a 2024, mientras que el periodo evaluado corresponde a 2026.

Por tanto, la captura no debe utilizarse como evidencia definitiva del estado actual del proyecto.

### 3.3. Tablero Kanban del ejercicio simulado

**Figura 4. Tablero de tareas simulado — Día 3**

| Por hacer | En curso | Revisión / QA | Terminadas |
|---|---|---|---|
| R4-07 | R4-05 | R4-03 | R4-01 |
| R4-08 | R4-06 | R4-04 | R4-02 |

Representación del flujo de trabajo:

```mermaid
flowchart LR
    A["Por hacer"] --> B["En curso"]
    B --> C["Revision / QA"]
    C --> D["Terminadas"]
    C -->|Requiere correccion| B
```

### 3.4. Distribución de actividades del ejercicio

| Estado | Cantidad | Participación |
|---|---:|---:|
| Por hacer | 2 | 25 % |
| En curso | 2 | 25 % |
| Revisión / QA | 2 | 25 % |
| Terminadas | 2 | 25 % |
| Total | 8 | 100 % |

**Figura 5. Distribución simulada de actividades**

```mermaid
pie showData
    title Distribucion de actividades - D3 simulado
    "Por hacer" : 2
    "En curso" : 2
    "Revision / QA" : 2
    "Terminadas" : 2
```

### 3.5. Indicadores de flujo

| Indicador | Resultado simulado en D3 |
|---|---:|
| Actividades totales | 8 |
| Actividades pendientes de iniciar | 2 |
| Actividades en desarrollo | 2 |
| Actividades en revisión | 2 |
| Actividades terminadas | 2 |
| Trabajo en progreso (WIP) | 4 |
| Porcentaje de actividades terminadas | 25 % |

El WIP considera las actividades iniciadas que todavía no han finalizado:

$$WIP = En\ curso + Revision/QA$$

$$WIP = 2 + 2 = 4$$

### 3.6. Análisis de flujo y cuellos de botella

En el escenario simulado, cuatro actividades se encuentran iniciadas y aún no finalizadas, mientras que dos permanecen pendientes de revisión o aseguramiento de calidad.

Esta distribución permite plantear la necesidad de vigilar la capacidad de revisión y validación.

Sin embargo, una única observación no permite confirmar la existencia de un cuello de botella. Para ello se requiere analizar los tiempos de permanencia, las transiciones y la evolución del WIP durante varios días.

En el proyecto real no se dispone de información suficiente para cuantificar los cuellos de botella ni determinar los tiempos promedio de procesamiento.

### 3.7. Indicadores propuestos para el seguimiento real

| Indicador | Finalidad | Estado |
|---|---|---|
| WIP | Controlar el trabajo iniciado y no finalizado. | Pendiente de medición vigente. |
| Lead Time | Medir el tiempo desde la creación hasta la finalización. | Pendiente. |
| Cycle Time | Medir el tiempo desde el inicio hasta la finalización. | Pendiente. |
| Throughput | Medir actividades completadas por periodo. | Pendiente. |
| Tiempo en revisión | Identificar acumulaciones durante QA. | Pendiente. |

### 3.8. Acciones de mejora propuestas

- Actualizar diariamente el tablero Scrum.
- Registrar las transiciones de cada actividad.
- Definir límites WIP según la capacidad real del equipo.
- Priorizar la finalización antes de iniciar nuevas actividades.
- Revisar diariamente los impedimentos.
- Obtener una captura vigente del tablero Jira correspondiente al proyecto.

## 4. Mood Chart (Estado de Ánimo del Equipo)

### 4.1. Objetivo del radiador

El Mood Chart permite identificar tendencias en la percepción del equipo respecto a su carga de trabajo, comunicación, colaboración y condiciones de ejecución.

Su finalidad consiste en facilitar la detección temprana de dificultades y promover acciones de mejora del entorno de trabajo.

### 4.2. Escala de valoración propuesta

| Valor | Estado | Interpretación |
|---:|---|---|
| 1 | Muy desfavorable | Existen dificultades importantes. |
| 2 | Desfavorable | Se identifican problemas que requieren atención. |
| 3 | Neutral | Condiciones aceptables con oportunidades de mejora. |
| 4 | Favorable | Percepción positiva del trabajo. |
| 5 | Muy favorable | Alto nivel de satisfacción con las condiciones de trabajo. |

### 4.3. Evidencias disponibles del equipo

| Integrante / Rol | Sprint 1 | Sprint 2 | Sprint 3 | Sprint final |
|---|---|---|---|---|
| Project Manager | No disponible | No disponible | No disponible | No disponible |
| Equipo técnico | No disponible | No disponible | No disponible | No disponible |

No se dispone de respuestas individuales o agregadas, fechas de aplicación ni registros de participantes que permitan determinar el estado de ánimo real del equipo durante los sprints.

Las filas anteriores identifican roles a consultar y no representan personas efectivamente encuestadas.

### 4.4. Mood Chart ilustrativo

La siguiente matriz corresponde al ejercicio metodológico incluido en la documentación y utiliza roles ficticios.

| Rol ficticio | Iteración 1 | Iteración 2 | Iteración 3 | Iteración final |
|---|---:|---:|---:|---:|
| PM del ejemplo | 3 | 3 | 4 | 4 |
| Backend del ejemplo | 3 | 2 | 3 | 4 |
| Frontend del ejemplo | 3 | 3 | 4 | 4 |
| QA/DevOps del ejemplo | 2 | 2 | 3 | 4 |
| Promedio ilustrativo | 2,75 | 2,50 | 3,50 | 4,00 |

**Figura 6. Evolución ilustrativa del estado de ánimo**

```mermaid
xychart-beta
    title "Mood Chart ilustrativo - Promedio por iteracion"
    x-axis ["Iteracion 1", "Iteracion 2", "Iteracion 3", "Final"]
    y-axis "Valoracion promedio" 0 --> 5
    line [2.75, 2.50, 3.50, 4.00]
```

### 4.5. Análisis del ejercicio ilustrativo

| Indicador | Resultado ilustrativo |
|---|---:|
| Valoración inicial | 2,75/5 |
| Valoración mínima | 2,50/5 |
| Valoración máxima | 4,00/5 |
| Valoración final | 4,00/5 |
| Variación entre inicio y final | +1,25 puntos |
| Promedio general | 3,1875/5 |

El ejercicio presenta una disminución durante la segunda iteración y una recuperación progresiva en las siguientes.

Una posible explicación hipotética sería el incremento de la carga de trabajo durante la integración de componentes y su posterior reducción mediante mejoras en la coordinación.

Esta explicación no corresponde a testimonios reales del equipo.

### 4.6. Instrumento propuesto para la medición real

Se propone aplicar una encuesta voluntaria al equipo durante el cierre del proyecto.

| Pregunta | Escala |
|---|---|
| ¿Cómo calificas tu estado de ánimo durante el periodo evaluado? | 1–5 |
| ¿Consideras adecuada la distribución de la carga de trabajo? | 1–5 |
| ¿Cómo calificas la comunicación dentro del equipo? | 1–5 |
| ¿Consideras que recibiste apoyo suficiente para resolver impedimentos? | 1–5 |
| ¿Qué aspecto debería mejorar el equipo? | Respuesta abierta |

Los resultados deberán registrarse de manera agregada, indicando la fecha de aplicación y el número de participantes.

Una encuesta aplicada durante la semana 16 permitirá evaluar la percepción actual del equipo, pero no reconstruirá automáticamente el estado de ánimo de los sprints anteriores.

## 5. Tableros de Retrospectiva

### 5.1. Objetivo de la retrospectiva

La retrospectiva tiene como finalidad identificar prácticas efectivas, dificultades y oportunidades de mejora para incrementar la calidad del trabajo y fortalecer la colaboración del equipo.

### 5.2. Evidencias disponibles

La documentación del proyecto contiene retrospectivas textuales correspondientes a los sprints 1, 2 y 3.

Las retrospectivas de los sprints 1 y 2 incluyen propuestas que requieren revisión y validación del equipo.

No se dispone de una captura auténtica de un tablero de retrospectiva final ni de un acta que acredite la participación y aprobación de los acuerdos de cierre.

### 5.3. Tablero de retrospectiva propuesto

Se utiliza el enfoque Start, Stop, Continue como mecanismo de organización de las observaciones y propuestas de mejora.

**Figura 7. Tablero de retrospectiva propuesto**

| Start — Empezar | Stop — Dejar de hacer | Continue — Continuar |
|---|---|---|
| Preparar los entornos de prueba desde las primeras etapas. | Considerar una actividad terminada sin evidencia suficiente. | Ejecutar pruebas automatizadas de regresión. |
| Registrar diariamente el avance en Jira. | Postergar la consolidación de registros de gestión. | Utilizar entornos PostGIS reproducibles. |
| Consolidar la matriz de aceptación RF/RNF. | Confundir resultados técnicos con aceptación integral. | Mantener los controles de autorización e integridad. |
| Registrar horas y costos por paquete de trabajo. | Utilizar capturas históricas como evidencia actual. | Documentar los defectos y sus correcciones. |
| Aplicar encuestas de percepción al equipo. | Comparar métricas de cobertura con denominadores diferentes sin aclaración. | Mantener los umbrales de calidad establecidos. |

El tablero constituye una propuesta elaborada a partir de las observaciones documentales y técnicas disponibles. No representa acuerdos aprobados durante una ceremonia de retrospectiva.

### 5.4. Lo que funcionó bien

Las evidencias técnicas disponibles permiten identificar las siguientes prácticas favorables:

- Utilización de entornos PostGIS descartables para ejecutar pruebas reproducibles.
- Ejecución de pruebas automatizadas de backend y frontend.
- Validación E2E en Chromium, Firefox y WebKit.
- Conservación de evidencias de pruebas previas fallidas y posteriores aprobadas.
- Incorporación de pruebas de regresión después de corregir defectos.
- Mantenimiento de los umbrales de cobertura.
- Verificación de persistencia, recuperación y funcionamiento offline.

Estas observaciones corresponden a resultados técnicos documentados y no a opiniones votadas por el equipo durante una retrospectiva.

### 5.5. Oportunidades de mejora

| Área | Oportunidad identificada |
|---|---|
| Planificación | Preparar los entornos y dependencias con anticipación. |
| Gestión ágil | Mantener actualizados los radiadores de información. |
| Calidad | Alinear las actividades Done con la Definition of Done. |
| Comunicación | Registrar acuerdos y decisiones del equipo. |
| Gestión económica | Consolidar horas ejecutadas y costos reales. |
| Aceptación | Vincular los requisitos con sus evidencias de validación. |
| Accesibilidad | Completar las pruebas manuales pendientes. |
| Cierre | Formalizar la transferencia y aceptación del producto. |

### 5.6. Acciones técnicas implementadas

| Hallazgo | Acción realizada | Estado reportado |
|---|---|---|
| Defectos de autorización | Corrección de controles y pruebas de regresión. | Corregido |
| Problemas de integridad | Incorporación de restricciones y validaciones. | Corregido |
| Defectos de privacidad | Ajustes en el tratamiento de información. | Corregido |
| Problemas de historial paginado | Corrección de la lógica y validación de continuidad. | Corregido |
| Trazado incompleto de cobertura | Ajuste de configuración greenlet. | Corregido |
| Problemas visuales y contraste | Incorporación de correcciones visuales. | Parcialmente corregido |
| Validación de persistencia | Ejecución de pruebas de recuperación. | Verificado |

Las acciones anteriores corresponden a correcciones técnicas reportadas. No se acredita que hayan sido acordadas formalmente en una retrospectiva.

### 5.7. Plan de mejora continua

| ID | Acción propuesta | Responsable propuesto | Plazo propuesto | Evidencia esperada |
|---|---|---|---|---|
| RI-01 | Consolidar el Burndown y Burnup reales. | Equipo Scrum | Antes de la sustentación. | Exportación vigente de Jira. |
| RI-02 | Actualizar el tablero de tareas. | Equipo del proyecto | Antes de la sustentación. | Captura actualizada. |
| RI-03 | Aplicar encuesta de estado de ánimo. | Project Manager | Durante el cierre. | Resultados agregados. |
| RI-04 | Realizar retrospectiva final. | Equipo del proyecto | Durante el cierre. | Tablero y acta de acuerdos. |
| RI-05 | Consolidar matriz de aceptación. | QA y equipo técnico | Antes del cierre formal. | Matriz RF/RNF. |
| RI-06 | Consolidar registros económicos. | Project Manager | Antes del cierre documental. | Registros de horas y costos. |
| RI-07 | Mantener entornos reproducibles. | DevOps y equipo técnico | Durante el cierre técnico. | Evidencia de ejecución. |
| RI-08 | Transferir las lecciones aprendidas. | Equipo del proyecto | Durante el cierre administrativo. | Reporte final actualizado. |

Los responsables y plazos constituyen propuestas pendientes de confirmación.

Las fechas históricas propuestas en la documentación original —20/11, 23/11 y 27/11/2026— requieren verificar si las acciones correspondientes fueron efectivamente ejecutadas.

## 6. Consolidación de Radiadores de Información

| Radiador | Evidencia disponible | Estado | Acción requerida |
|---|---|---|---|
| Burndown Chart | Actas parciales y ejercicio simulado. | Parcial | Obtener serie diaria auténtica. |
| Burnup Chart | Ejercicio simulado y backlog documentado. | Parcial | Consolidar alcance y trabajo aceptado. |
| Task Board / Kanban | Captura histórica y tablero simulado. | Parcial | Obtener captura vigente de Jira. |
| Mood Chart | Ejercicio ilustrativo. | Pendiente de medición real | Aplicar encuesta al equipo. |
| Retrospectiva | Registros textuales y tablero propuesto. | Parcial | Ejecutar y documentar retrospectiva final. |

## 7. Trazabilidad Documental

| Documento relacionado | Información vinculada |
|---|---|
| [Reporte de Estado](01%20Reporte%20de%20Estado%20V_1_0_0.md) | Estado del proyecto, riesgos y pendientes. |
| [Reporte de Variación](02%20Reporte%20de%20Variaci%C3%B3n%20V_1_0_0.md) | Desviaciones y acciones correctivas. |
| [Tableros de Control Híbridos](04%20Tableros%20de%20Control%20-%20H%C3%ADbridos%20V_1_0_0.md) | Indicadores predictivos y adaptativos. |
| [Reporte Final de Lecciones Aprendidas](07%20Reporte%20Final%20de%20Lecciones%20Aprendidas%20V_1_0_0.md) | Prácticas efectivas y oportunidades de mejora. |
| [Captura histórica del tablero Scrum](../02%20Planificacion/Capturas%20en%20JIRA/04-tablero-scrum.png) | Evidencia documental histórica. |

## 8. Conclusiones

Los radiadores de información permiten complementar la gestión predictiva del proyecto EcoLogística Junín mediante herramientas visuales de seguimiento adaptativo.

El Burndown Chart y el Burnup Chart facilitan la evaluación del trabajo pendiente, el trabajo completado y los cambios de alcance. El tablero Kanban permite visualizar el flujo de actividades, mientras que el Mood Chart y las retrospectivas contribuyen a identificar oportunidades de mejora del equipo.

Los ejercicios metodológicos desarrollados permiten demostrar la interpretación y aplicación de estas herramientas dentro del marco Scrum.

Sin embargo, los resultados simulados no constituyen evidencia del desempeño real del proyecto.

La principal oportunidad de mejora consiste en fortalecer la trazabilidad de la gestión adaptativa mediante registros diarios, capturas vigentes, aceptación de historias de usuario, encuestas y acuerdos de retrospectiva.

Durante la semana 16 se deberá priorizar la recuperación de las evidencias auténticas y la formalización de las actividades de mejora continua, manteniendo la coherencia con los demás documentos de cierre del proyecto.

---

[Volver al README principal](../../README.md)
