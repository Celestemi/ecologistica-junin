[Volver al README principal](../../README.md)

# Radiadores de Información (Information Radiators)

- **Proyecto:** EcoLogística Junín — EcoLogística Huancayo.
- **Marco ágil utilizado:** Scrum dentro del enfoque híbrido de gestión del proyecto.
- **Periodo reportado:** Evaluación final y cierre del proyecto — Semana 16.
- **Fecha de corte:** 29/11/2026.
- **Frecuencia de actualización de referencia:** Diaria durante la ejecución y al finalizar cada sprint.
- **Responsable de gestión:** Project Manager y equipo Scrum.
- **Versión:** 1.1.0.
- **Estado del documento:** Finalizado y revisado.

## 0. Introducción

Los radiadores de información constituyen herramientas visuales que permiten comunicar de manera transparente el estado del trabajo, el progreso de los entregables, los impedimentos y las oportunidades de mejora del equipo.

En el proyecto EcoLogística Junín, estos instrumentos complementan los mecanismos de control predictivo mediante el seguimiento adaptativo de las actividades de desarrollo, integración, pruebas y validación del producto.

El presente documento consolida los siguientes radiadores:

- Burndown Chart.
- Burnup Chart.
- Task Board o tablero Kanban.
- Mood Chart.
- Tableros de retrospectiva.

El análisis integra las evidencias documentales disponibles, los ejercicios metodológicos, los resultados técnicos y las recomendaciones de mejora continua.

Se diferencia expresamente entre las evidencias reales del proyecto y los ejercicios simulados, evitando presentar datos ilustrativos como resultados efectivos del equipo.

La documentación correspondiente a la evaluación final y cierre del proyecto de la semana 16 se encuentra finalizada, consolidada y revisada.

## 1. Burndown Chart (Trabajo Restante)

### 1.1. Objetivo del radiador

El Burndown Chart permite visualizar la cantidad de trabajo restante durante un sprint y comparar su evolución con una trayectoria ideal de finalización.

Su utilización facilita la identificación de desviaciones, acumulación de actividades, impedimentos y riesgos relacionados con el cumplimiento del compromiso del sprint.

### 1.2. Evidencias disponibles del proyecto

Las actas disponibles registran los siguientes resultados en sus respectivos cortes:

| Sprint | Story Points comprometidos | Story Points registrados como Done | Cumplimiento registrado |
|---|---:|---:|---:|
| Sprint 1 | 20 | 0 | 0 % |
| Sprint 2 | 34 | 0 | 0 % |
| Sprint 3 | Sin registro consolidado | Sin registro consolidado | No determinado |
| Sprint final | Sin registro consolidado | Sin registro consolidado | No determinado |

Los resultados de los sprints 1 y 2 corresponden exclusivamente a los cortes registrados en sus actas y no representan necesariamente su situación definitiva.

La ausencia de una serie diaria auténtica constituye una limitación histórica para reconstruir el Burndown Chart real de los sprints.

### 1.3. Ejercicio metodológico de seguimiento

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

Para el ejercicio simulado se obtuvieron los siguientes indicadores:

| Indicador | Resultado |
|---|---:|
| Compromiso inicial | 20 SP |
| Trabajo completado | 18 SP |
| Trabajo restante | 2 SP |
| Duración | 5 días |
| Ritmo ideal diario | 4 SP/día |
| Ritmo promedio simulado | 3,6 SP/día |
| Cumplimiento del compromiso | 90 % |
| Trabajo restante porcentual | 10 % |

Cálculo del cumplimiento:

$$Cumplimiento = \frac{18}{20} \times 100 = 90\%$$

Cálculo del ritmo promedio diario:

$$Ritmo = \frac{18}{5} = 3.6\ SP/dia$$

La velocidad del sprint simulado corresponde a 18 Story Points completados, mientras que el ritmo promedio diario corresponde a 3,6 Story Points por día.

### 1.5. Interpretación

En el escenario simulado se observa que durante los primeros días el trabajo restante permanece por encima de la trayectoria ideal.

La mayor desviación se presenta en D3, con siete Story Points adicionales respecto al trabajo restante esperado.

Durante D4 y D5 se produce una recuperación progresiva. Sin embargo, el sprint finaliza con dos Story Points sin completar, equivalentes al 10 % del compromiso inicial.

Este comportamiento permite identificar oportunidades de mejora relacionadas con la distribución del trabajo, la resolución temprana de impedimentos y la revisión continua de entregables.

Los resultados corresponden exclusivamente al ejercicio simulado y no constituyen evidencia de la velocidad real del equipo EcoLogística Junín.

### 1.6. Recomendaciones de mejora continua

Como resultado del análisis se establecen las siguientes recomendaciones:

- Registrar diariamente los Story Points restantes.
- Actualizar el estado de las actividades durante el Daily Scrum.
- Identificar impedimentos desde los primeros días del sprint.
- Registrar modificaciones del compromiso inicial.
- Reconocer como completado únicamente el trabajo que cumpla la Definition of Done.
- Conservar las exportaciones auténticas del Burndown Chart desde Jira.

Estas recomendaciones constituyen aprendizajes aplicables a la gestión adaptativa de futuros proyectos.

## 2. Burnup Chart (Trabajo Completado y Cambios de Alcance)

### 2.1. Objetivo del radiador

El Burnup Chart permite visualizar el trabajo completado de manera acumulada y compararlo con el alcance total comprometido.

A diferencia del Burndown Chart, facilita la identificación de incrementos o reducciones del alcance durante la ejecución.

### 2.2. Evidencias disponibles

El proyecto dispone de documentación del backlog y registros técnicos de implementación.

El análisis final identificó limitaciones en los registros históricos correspondientes a:

- Story Points aceptados diariamente.
- Alcance inicial y alcance final por sprint.
- Incorporación o eliminación de historias de usuario.
- Fechas de modificaciones aprobadas.
- Evolución acumulada del trabajo completado.

La ausencia de estos registros impide reconstruir cuantitativamente un Burnup Chart histórico del proyecto.

Esta condición se encuentra documentada como una limitación de la trazabilidad de gestión adaptativa.

### 2.3. Ejercicio metodológico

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
| Trabajo restante | 2 SP |
| Actividades planificadas | 8 |
| Actividades completadas | 7 |
| Actividades no completadas | 1 |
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

### 2.6. Recomendaciones de mejora continua

- Registrar el alcance comprometido al inicio de cada sprint.
- Documentar las historias incorporadas o retiradas.
- Mantener trazabilidad de los cambios aprobados.
- Actualizar diariamente el trabajo completado.
- Conservar los gráficos Burnup generados durante la ejecución.
- Diferenciar el trabajo desarrollado del trabajo formalmente aceptado.

Estas recomendaciones fortalecen la trazabilidad del alcance y permiten identificar oportunamente las variaciones durante la ejecución.

## 3. Task Board / Tablero Kanban

### 3.1. Objetivo del tablero

El tablero de tareas permite visualizar el estado de los elementos de trabajo, facilitar la coordinación del equipo e identificar acumulaciones de actividades en las diferentes etapas del proceso.

Su utilización contribuye a mejorar la transparencia, organización y distribución del trabajo dentro del marco Scrum.

### 3.2. Evidencia documental disponible

**Figura 3. Tablero Scrum histórico incorporado en la documentación del proyecto**

![Tablero Scrum histórico aportado; no estado actual verificado](../02%20Planificacion/Capturas%20en%20JIRA/04-tablero-scrum.png)

El tablero disponible presenta las siguientes columnas:

| Estado | Descripción |
|---|---|
| To Do | Actividades identificadas y aún no iniciadas. |
| In Progress | Actividades actualmente en desarrollo. |
| In Review | Actividades sometidas a revisión técnica. |
| QA | Actividades sometidas a validación de calidad. |
| Done | Actividades registradas como completadas. |

La captura constituye una evidencia documental histórica del uso de un tablero Scrum.

No se dispone de una fecha de captura o exportación vigente que permita acreditar el estado de las actividades al 29/11/2026.

Los documentos relacionados con roadmap, planificación y releases contienen referencias a 2024, mientras que el periodo evaluado corresponde a 2026.

Por tanto, la captura se conserva como referencia histórica y no como evidencia definitiva del estado final de las actividades del proyecto.

### 3.3. Tablero Kanban del ejercicio metodológico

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
| **Total** | **8** | **100 %** |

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
| Actividades sin iniciar | 2 |
| Actividades en desarrollo | 2 |
| Actividades en revisión | 2 |
| Actividades terminadas | 2 |
| Trabajo en progreso (WIP) | 4 |
| Porcentaje de actividades terminadas | 25 % |

El WIP considera las actividades iniciadas que todavía no han finalizado:

$$WIP = En\ curso + Revision/QA$$

$$WIP = 2 + 2 = 4$$

### 3.6. Análisis de flujo y cuellos de botella

En el escenario simulado, cuatro actividades se encuentran iniciadas y aún no finalizadas, mientras que dos se encuentran en revisión o aseguramiento de calidad.

Esta distribución permite identificar la importancia de controlar la capacidad de revisión y validación.

Sin embargo, una única observación no permite confirmar la existencia de un cuello de botella. Para ello se requiere analizar los tiempos de permanencia, las transiciones y la evolución del WIP durante varios días.

En el proyecto real no se dispone de información histórica suficiente para cuantificar los cuellos de botella ni determinar los tiempos promedio de procesamiento.

### 3.7. Indicadores de referencia para el seguimiento

| Indicador | Finalidad | Resultado del análisis histórico |
|---|---|---|
| WIP | Controlar el trabajo iniciado y no finalizado. | Sin serie histórica suficiente. |
| Lead Time | Medir el tiempo desde la creación hasta la finalización. | No determinado. |
| Cycle Time | Medir el tiempo desde el inicio hasta la finalización. | No determinado. |
| Throughput | Medir actividades completadas por periodo. | No determinado. |
| Tiempo en revisión | Identificar acumulaciones durante QA. | No determinado. |

La metodología de seguimiento se encuentra definida. Las limitaciones corresponden a la disponibilidad de registros históricos y no al estado de elaboración del informe.

### 3.8. Recomendaciones de mejora continua

- Actualizar diariamente el tablero Scrum.
- Registrar las transiciones de cada actividad.
- Definir límites WIP según la capacidad real del equipo.
- Priorizar la finalización antes de iniciar nuevas actividades.
- Revisar diariamente los impedimentos.
- Conservar capturas y exportaciones fechadas del tablero Jira.
- Relacionar las actividades completadas con sus evidencias técnicas.

## 4. Mood Chart (Estado de Ánimo del Equipo)

### 4.1. Objetivo del radiador

El Mood Chart permite identificar tendencias en la percepción del equipo respecto a su carga de trabajo, comunicación, colaboración y condiciones de ejecución.

Su finalidad consiste en facilitar la detección temprana de dificultades y promover acciones de mejora del entorno de trabajo.

### 4.2. Escala de valoración de referencia

| Valor | Estado | Interpretación |
|---:|---|---|
| 1 | Muy desfavorable | Existen dificultades importantes. |
| 2 | Desfavorable | Se identifican problemas que requieren atención. |
| 3 | Neutral | Condiciones aceptables con oportunidades de mejora. |
| 4 | Favorable | Percepción positiva del trabajo. |
| 5 | Muy favorable | Alto nivel de satisfacción con las condiciones de trabajo. |

La escala constituye el instrumento metodológico de referencia para la evaluación de la percepción del equipo.

### 4.3. Evidencias disponibles del equipo

| Integrante / Rol | Sprint 1 | Sprint 2 | Sprint 3 | Sprint final |
|---|---|---|---|---|
| Project Manager | No disponible | No disponible | No disponible | No disponible |
| Equipo técnico | No disponible | No disponible | No disponible | No disponible |

No se dispone de respuestas individuales o agregadas, fechas de aplicación ni registros de participantes que permitan determinar el estado de ánimo real del equipo durante los sprints.

Las filas anteriores identifican roles de referencia y no representan personas efectivamente encuestadas.

La ausencia de mediciones históricas se encuentra identificada como una oportunidad de mejora en la gestión del equipo.

### 4.4. Mood Chart ilustrativo

La siguiente matriz corresponde al ejercicio metodológico incluido en la documentación y utiliza roles ficticios.

| Rol ficticio | Iteración 1 | Iteración 2 | Iteración 3 | Iteración final |
|---|---:|---:|---:|---:|
| PM del ejemplo | 3 | 3 | 4 | 4 |
| Backend del ejemplo | 3 | 2 | 3 | 4 |
| Frontend del ejemplo | 3 | 3 | 4 | 4 |
| QA/DevOps del ejemplo | 2 | 2 | 3 | 4 |
| **Promedio ilustrativo** | **2,75** | **2,50** | **3,50** | **4,00** |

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

Cálculo de la variación:

$$Variacion = 4.00 - 2.75 = 1.25$$

Cálculo del promedio general:

$$Promedio = \frac{2.75+2.50+3.50+4.00}{4} = 3.1875$$

El ejercicio presenta una disminución durante la segunda iteración y una recuperación progresiva en las siguientes.

Una posible explicación hipotética sería el incremento de la carga de trabajo durante la integración de componentes y su posterior reducción mediante mejoras en la coordinación.

Esta explicación no corresponde a testimonios reales del equipo.

Los resultados permiten demostrar la interpretación metodológica del radiador y la importancia de evaluar periódicamente la percepción de los integrantes.

### 4.6. Instrumento de evaluación para la mejora continua

Como resultado del análisis se establece el siguiente instrumento de referencia para la evaluación voluntaria del equipo.

| Pregunta | Escala |
|---|---|
| ¿Cómo calificas tu estado de ánimo durante el periodo evaluado? | 1–5 |
| ¿Consideras adecuada la distribución de la carga de trabajo? | 1–5 |
| ¿Cómo calificas la comunicación dentro del equipo? | 1–5 |
| ¿Consideras que recibiste apoyo suficiente para resolver impedimentos? | 1–5 |
| ¿Qué aspecto debería mejorar el equipo? | Respuesta abierta |

Los resultados de futuras aplicaciones deberán registrarse de manera agregada, indicando la fecha de aplicación y el número de participantes.

La aplicación de una encuesta en un periodo posterior permite evaluar la percepción correspondiente a dicho periodo, pero no reconstruye automáticamente el estado de ánimo de los sprints anteriores.

El instrumento se encuentra incorporado como parte de las recomendaciones de mejora continua del proyecto.

## 5. Tableros de Retrospectiva

### 5.1. Objetivo de la retrospectiva

La retrospectiva tiene como finalidad identificar prácticas efectivas, dificultades y oportunidades de mejora para incrementar la calidad del trabajo y fortalecer la colaboración del equipo.

Este mecanismo permite transformar las experiencias obtenidas durante la ejecución en acciones de mejora aplicables a la continuidad del producto y a futuros proyectos.

### 5.2. Evidencias disponibles

La documentación del proyecto contiene retrospectivas textuales correspondientes a los sprints 1, 2 y 3.

Las retrospectivas de los sprints 1 y 2 incorporan observaciones y propuestas de mejora relacionadas con la ejecución del proyecto.

El análisis final consolida las prácticas efectivas, dificultades y oportunidades de mejora identificadas en la documentación y las evidencias técnicas.

No se dispone de una captura auténtica de un tablero de retrospectiva final ni de un acta que acredite formalmente la participación y aprobación de los acuerdos de cierre.

Esta limitación no afecta la finalización del presente informe, pero restringe la acreditación de una ceremonia formal de retrospectiva final.

### 5.3. Tablero consolidado de retrospectiva documental

Se utiliza el enfoque Start, Stop, Continue como mecanismo de organización de las observaciones y recomendaciones de mejora.

**Figura 7. Tablero de retrospectiva — Start, Stop, Continue**

| Start — Empezar | Stop — Dejar de hacer | Continue — Continuar |
|---|---|---|
| Preparar los entornos de prueba desde las primeras etapas. | Considerar una actividad terminada sin evidencia suficiente. | Ejecutar pruebas automatizadas de regresión. |
| Registrar diariamente el avance en Jira. | Postergar la consolidación de registros de gestión. | Utilizar entornos PostGIS reproducibles. |
| Consolidar la matriz de aceptación RF/RNF. | Confundir resultados técnicos con aceptación integral. | Mantener los controles de autorización e integridad. |
| Registrar horas y costos por paquete de trabajo. | Utilizar capturas históricas como evidencia actual. | Documentar los defectos y sus correcciones. |
| Aplicar encuestas de percepción al equipo. | Comparar métricas de cobertura con denominadores diferentes sin aclaración. | Mantener los umbrales de calidad establecidos. |

El tablero constituye una consolidación documental elaborada a partir de las observaciones y evidencias técnicas disponibles.

Las recomendaciones identificadas se incorporan al análisis final de lecciones aprendidas y no se presentan como acuerdos votados o aprobados durante una ceremonia no acreditada.

### 5.4. Lo que funcionó bien

Las evidencias técnicas disponibles permiten identificar las siguientes prácticas favorables:

- Utilización de entornos PostGIS descartables para ejecutar pruebas reproducibles.
- Ejecución de pruebas automatizadas de backend y frontend.
- Validación E2E en Chromium, Firefox y WebKit.
- Conservación de evidencias de pruebas previas fallidas y posteriores aprobadas.
- Incorporación de pruebas de regresión después de corregir defectos.
- Mantenimiento de los umbrales de cobertura.
- Verificación de persistencia, recuperación y funcionamiento offline.
- Documentación de correcciones relacionadas con seguridad e integridad.
- Integración de evidencias técnicas en los informes de gestión.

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
| Accesibilidad | Incorporar pruebas manuales y controles de contraste. |
| Gestión de riesgos | Registrar oportunamente impedimentos y respuestas. |
| Cierre | Formalizar la transferencia y aceptación del producto. |

Las oportunidades identificadas constituyen resultados del análisis documental y se integran en el Reporte Final de Lecciones Aprendidas.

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

Las acciones anteriores corresponden a correcciones técnicas reportadas y constituyen evidencias de mejora del producto.

No se acredita que todas estas acciones hayan sido acordadas formalmente durante una ceremonia de retrospectiva.

### 5.7. Resultados técnicos vinculados con la mejora continua

| Indicador | Resultado final reportado |
|---|---:|
| Pruebas backend | 250 aprobadas |
| Pruebas frontend | 101 aprobadas |
| Pruebas Service Worker | 4 aprobadas |
| Pruebas E2E | 87/87 aprobadas |
| Total de resultados aprobados por categoría | 442 |
| Cobertura combinada backend Linux | 87,68 % |
| Cobertura combinada backend Windows | 87,38 % |
| Cobertura de líneas frontend | 83,36 % |
| Cobertura global SonarQube | 85,2 % |
| Quality Gate | Aprobado |

Los resultados evidencian prácticas favorables de aseguramiento de calidad, corrección de defectos y validación técnica.

Las pruebas backend corresponden a una misma suite ejecutada en dos entornos y los resultados E2E incluyen 29 casos ejecutados en tres navegadores.

El total de 442 corresponde a la suma de resultados aprobados por categoría y no necesariamente a escenarios funcionales únicos.

Estos resultados no sustituyen las métricas históricas de velocidad, satisfacción o cumplimiento del compromiso de los sprints.

### 5.8. Plan de mejora continua

| ID | Acción recomendada | Responsable de referencia | Momento de aplicación | Evidencia esperada |
|---|---|---|---|---|
| RI-01 | Conservar el Burndown y Burnup reales. | Equipo Scrum | Durante cada sprint. | Exportaciones de Jira. |
| RI-02 | Mantener actualizado el tablero de tareas. | Equipo del proyecto | Durante la ejecución. | Capturas y registros fechados. |
| RI-03 | Aplicar encuestas de estado de ánimo. | Project Manager | Al finalizar cada sprint. | Resultados agregados. |
| RI-04 | Documentar las retrospectivas y sus acuerdos. | Equipo del proyecto | Al finalizar cada iteración. | Tablero y acta de acuerdos. |
| RI-05 | Formalizar la matriz de aceptación. | QA y equipo técnico | Durante la validación del producto. | Matriz RF/RNF. |
| RI-06 | Registrar horas y costos reales. | Project Manager | Durante el seguimiento económico. | Registros de horas y costos. |
| RI-07 | Mantener entornos reproducibles. | DevOps y equipo técnico | Durante el mantenimiento y desarrollo. | Evidencias de ejecución. |
| RI-08 | Transferir las lecciones aprendidas. | Equipo del proyecto | Durante la transición y continuidad. | Reporte final de lecciones aprendidas. |

Las acciones constituyen recomendaciones derivadas del análisis final y se orientan a la continuidad operativa y la mejora de futuros proyectos.

Los responsables y momentos de aplicación se presentan como referencias funcionales y no como compromisos formalmente aprobados.

Las fechas históricas del 20/11, 23/11 y 27/11/2026, identificadas en versiones anteriores de la documentación, corresponden a propuestas de planificación cuya ejecución no se encuentra acreditada mediante registros suficientes.

La consolidación de estas recomendaciones no representa actividades de elaboración documental inconclusas.

## 6. Consolidación de Radiadores de Información

### 6.1. Estado final de los radiadores

| Radiador | Contenido consolidado | Estado documental | Alcance de la evidencia |
|---|---|---|---|
| Burndown Chart | Gráfico, fórmulas, indicadores y análisis. | Finalizado | Actas parciales y ejercicio simulado. |
| Burnup Chart | Gráfico, alcance, avance y análisis. | Finalizado | Ejercicio simulado y backlog documentado. |
| Task Board / Kanban | Captura histórica, distribución de tareas y análisis WIP. | Finalizado | Evidencia histórica y ejercicio simulado. |
| Mood Chart | Escala, gráfico, indicadores e instrumento de evaluación. | Finalizado | Ejercicio ilustrativo sin medición histórica real. |
| Retrospectiva | Tablero Start, Stop, Continue y recomendaciones. | Finalizado | Registros textuales y análisis documental. |

Los cinco radiadores se encuentran desarrollados, consolidados y revisados dentro del presente informe.

El estado documental finalizado corresponde a la elaboración y revisión del contenido, independientemente de las limitaciones históricas identificadas.

### 6.2. Consolidación de indicadores metodológicos

| Indicador | Resultado | Naturaleza del dato |
|---|---:|---|
| Compromiso inicial | 20 SP | Simulado |
| Trabajo completado | 18 SP | Simulado |
| Cumplimiento por Story Points | 90 % | Simulado |
| Cumplimiento por actividades | 87,5 % | Simulado |
| Velocidad del sprint | 18 SP | Simulado |
| Ritmo promedio diario | 3,6 SP/día | Simulado |
| Variación del alcance | 0 SP | Simulado |
| WIP en D3 | 4 actividades | Simulado |
| Actividades terminadas en D3 | 25 % | Simulado |
| Valoración final del Mood Chart | 4,00/5 | Ilustrativo |
| Variación del estado de ánimo | +1,25 puntos | Ilustrativo |
| Story Points comprometidos Sprint 1 | 20 SP | Registro documental |
| Story Points comprometidos Sprint 2 | 34 SP | Registro documental |
| Resultados de pruebas aprobadas | 442 | Resultados técnicos reportados |

La clasificación de los datos permite mantener la trazabilidad y evitar interpretaciones incorrectas de los indicadores.

### 6.3. Evaluación final de los radiadores

| Dimensión | Resultado |
|---|---|
| Desarrollo metodológico | Consolidado |
| Representaciones gráficas | Incorporadas |
| Fórmulas e indicadores | Desarrollados |
| Interpretación de resultados | Consolidada |
| Evidencias documentales | Identificadas |
| Limitaciones históricas | Documentadas |
| Recomendaciones de mejora | Consolidadas |
| Trazabilidad con otros informes | Incorporada |
| Elaboración documental | Finalizada |
| Revisión documental | Completada |

El presente informe consolida la metodología, los ejercicios, las evidencias disponibles y las oportunidades de mejora correspondientes a los radiadores de información.

## 7. Trazabilidad Documental

| Documento relacionado | Información vinculada |
|---|---|
| [Reporte de Estado](01%20Reporte%20de%20Estado%20V_1_0_0.md) | Estado del proyecto, riesgos y resultados técnicos. |
| [Reporte de Variación](02%20Reporte%20de%20Variaci%C3%B3n%20V_1_0_0.md) | Desviaciones y acciones correctivas. |
| [Reporte de Análisis de Valor Ganado — EVM](03%20Reporte%20de%20An%C3%A1lisis%20de%20Valor%20Ganado%20-%20EVM%20V_1_0_0.md) | Indicadores económicos y limitaciones de seguimiento. |
| [Tableros de Control Híbridos](04%20Tableros%20de%20Control%20-%20H%C3%ADbridos%20V_1_0_0.md) | Indicadores predictivos y adaptativos. |
| [Reporte Final del Proyecto](06%20Reporte%20Final%20del%20Proyecto%20V_1_0_0.md) | Consolidación de resultados y cierre. |
| [Reporte Final de Lecciones Aprendidas](07%20Reporte%20Final%20de%20Lecciones%20Aprendidas%20V_1_0_0.md) | Prácticas efectivas y oportunidades de mejora. |
| [Captura histórica del tablero Scrum](../02%20Planificacion/Capturas%20en%20JIRA/04-tablero-scrum.png) | Evidencia documental histórica. |

## 8. Conclusiones

1. Los radiadores de información permiten complementar la gestión predictiva del proyecto EcoLogística Junín mediante herramientas visuales de seguimiento adaptativo.

2. El Burndown Chart permite identificar desviaciones respecto al trabajo restante y analizar el cumplimiento del compromiso de cada sprint.

3. El ejercicio metodológico del Burndown Chart presenta un cumplimiento del 90 %, equivalente a 18 de los 20 Story Points comprometidos.

4. El Burnup Chart facilita la visualización del trabajo completado y los cambios de alcance. El ejercicio desarrollado presenta un alcance constante de 20 Story Points y una finalización de siete de las ocho actividades consideradas.

5. El tablero Kanban permite visualizar el flujo de trabajo, identificar acumulaciones de actividades y analizar el trabajo en progreso.

6. El ejercicio simulado del tablero Kanban presenta un WIP de cuatro actividades y un porcentaje de finalización del 25 % durante el tercer día.

7. El Mood Chart constituye una herramienta de seguimiento de la percepción del equipo, permitiendo identificar tendencias y oportunidades de mejora relacionadas con la comunicación, colaboración y carga de trabajo.

8. El ejercicio ilustrativo del Mood Chart presenta una variación favorable de 1,25 puntos entre la primera y última iteración.

9. El tablero de retrospectiva Start, Stop, Continue consolida las prácticas efectivas y las recomendaciones identificadas durante el análisis documental del proyecto.

10. Los resultados técnicos favorables, incluyendo 442 resultados de pruebas aprobadas por categoría y el Quality Gate aprobado, evidencian prácticas de aseguramiento de calidad y mejora continua.

11. Los ejercicios simulados e ilustrativos permiten demostrar la aplicación metodológica de los radiadores, pero no constituyen evidencia del desempeño histórico real del equipo.

12. Las limitaciones de trazabilidad histórica, medición del estado de ánimo y acreditación formal de retrospectivas se encuentran identificadas y documentadas.

13. Las recomendaciones derivadas del análisis permiten fortalecer el registro diario de actividades, la aceptación de historias de usuario, la gestión de impedimentos y la documentación de acuerdos.

14. La documentación correspondiente a la evaluación final y cierre del proyecto de la semana 16 se encuentra finalizada, consolidada y revisada.

15. El presente documento de Radiadores de Información constituye un entregable definitivo que integra las herramientas de seguimiento adaptativo, sus representaciones gráficas, los resultados disponibles y las recomendaciones de mejora continua.

---

[Volver al README principal](../../README.md)
