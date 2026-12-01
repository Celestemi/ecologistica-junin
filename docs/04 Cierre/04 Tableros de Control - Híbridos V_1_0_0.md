[Volver al README principal](../../README.md)

# Tableros de Control Híbridos (Hybrid Dashboards)

- **Proyecto:** EcoLogística Junín — EcoLogística Huancayo.
- **Periodo reportado:** Evaluación final y cierre del proyecto — Semana 16.
- **Fecha de corte técnico:** 29/11/2026.
- **Corte presupuestario referencial:** 30/11/2026.
- **Responsable de gestión:** Project Manager, con participación del equipo técnico.
- **Versión:** 1.1.1.
- **Estado del documento:** Finalizado y revisado.

## 0. Resumen ejecutivo del tablero

El tablero de control híbrido integra indicadores predictivos y adaptativos para facilitar el seguimiento del alcance, cronograma, costos, calidad, riesgos y aceptación del producto EcoLogística Junín.

Su finalidad consiste en proporcionar información relevante, verificable y accionable para la toma de decisiones, evitando la saturación de indicadores mediante el principio Less is More.

El presente tablero consolida los resultados obtenidos durante la ejecución del proyecto, las evidencias técnicas disponibles, los indicadores presupuestarios referenciales, los escenarios académicos económico y ágil, y las limitaciones identificadas durante el cierre.

| Dimensión | Indicador principal | Resultado | Estado |
|---|---|---|---|
| Alcance | Aceptación integral RF/RNF | Validación técnica favorable; aceptación formal no acreditada | 🟡 |
| Cronograma | SPI y avance valorizado | 0,98 y 98,00 % ganado frente al 100,00 % planificado en el escenario | 🟡 |
| Costos simulados | CPI y presupuesto consumido | 1,01 y 96,73 % del BAC | 🟢 |
| Costos reales | Conciliación económica | Registros insuficientes para acreditar el desempeño real | ⚪ |
| Valor ganado simulado | SV y CV | −USD 2.688,00 y +USD 1.712,00 | 🟡 |
| Gestión ágil | Flujo y cumplimiento | Métricas de cuatro sprints en el escenario académico. Registros históricos parciales | 🟡 |
| Calidad backend | Cobertura combinada Linux | 87,68 % | 🟢 |
| Calidad frontend | Cobertura de líneas | 83,36 % | 🟢 |
| Integración | Pruebas E2E | 87/87 | 🟢 |
| Seguridad | Validación técnica | Favorable, con avisos contextuales residuales | 🟡 |
| Documentación de cierre | Siete informes de gestión | Finalizados y revisados | 🟢 |
| Cierre administrativo | Acta y satisfacción | Sin acreditación formal suficiente | 🟡 |

**Estado general del proyecto: 🟡 Amarillo — desempeño técnico favorable y documentación finalizada, con limitaciones económicas, operativas y de aceptación formal.**

## 1. Justificación de Métricas (Principio Less is More)

### 1.1. Necesidades de los interesados

Los indicadores se seleccionaron considerando las necesidades de información de los principales interesados del proyecto.

| Interesado | Necesidad de información | Indicadores relevantes |
|---|---|---|
| Project Manager | Controlar desempeño, desviaciones y riesgos. | RAG, PV, EV, AC, SPI, CPI y aceptación. |
| Docente evaluador | Verificar cumplimiento de entregables y funcionamiento del producto. | Evidencias, pruebas, documentación y criterios de aceptación. |
| Equipo de desarrollo | Identificar defectos, bloqueantes y dependencias. | Pruebas, cobertura, incidencias y flujo de trabajo. |
| Responsable de calidad | Verificar estabilidad, seguridad y cumplimiento técnico. | Quality Gate, cobertura, defectos y vulnerabilidades. |
| Organización beneficiaria | Evaluar utilidad operativa y sostenibilidad de la solución. | Distancia, emisiones, cumplimiento de horarios y tiempo de optimización. |
| Usuarios finales | Disponer de una solución funcional, accesible y eficiente. | Rendimiento, accesibilidad y satisfacción. |

### 1.2. Criterios de selección de KPIs

La selección de indicadores considera los siguientes criterios:

- Relevancia para la toma de decisiones.
- Disponibilidad de fuentes verificables.
- Relación directa con los objetivos del proyecto.
- Existencia de metas o umbrales comparables.
- Facilidad de interpretación.
- Identificación de responsables.
- Separación entre indicadores técnicos, económicos y operativos.
- Capacidad para generar acciones correctivas.

Se evita utilizar indicadores de actividad, como cantidad de commits, como sustitutos del avance físico, valor ganado o aceptación del producto.

### 1.3. Frecuencia de actualización y responsables

| Indicador | Fuente | Frecuencia de referencia | Responsable de referencia |
|---|---|---|---|
| Estado general RAG | Reporte de Estado | Diaria durante el cierre | Project Manager |
| PV, EV y AC | Presupuesto y escenario académico del EVM | Semanal y por corte | Project Manager |
| SPI, CPI y CSI | Reporte EVM | Semanal y por corte | Project Manager |
| Avance y flujo de trabajo | Jira para registros históricos y tabla base para el ejercicio simulado | Diaria | Equipo del proyecto |
| Pruebas automatizadas | Reportes de ejecución | Por incremento o cambio relevante | Equipo técnico |
| Cobertura de código | Pytest, Vitest y SonarQube | Por ejecución de pruebas | Equipo técnico |
| Seguridad | SonarQube, Bandit, npm y pip | Por cambio relevante | Equipo técnico |
| Rendimiento | Pruebas locales y operativas | Por escenario de validación | Equipo técnico |
| Aceptación RF/RNF | Matriz de aceptación | Por revisión del incremento | Project Manager y equipo |
| Satisfacción | Encuestas y retroalimentación | Al cierre | Project Manager |
| Documentación de gestión | Repositorio del proyecto | Por versión documental | Project Manager y equipo |

Las frecuencias y responsabilidades constituyen criterios de referencia para el seguimiento, control y continuidad del producto. No representan evidencia de que todas las actualizaciones históricas se hayan ejecutado con dicha periodicidad.

## 2. Tabla Semáforo (RAG Chart) por Componente

### 2.1. Criterios de clasificación

| Estado | Interpretación |
|---|---|
| 🟢 Verde | Existe evidencia suficiente de cumplimiento del indicador específico evaluado. |
| 🟡 Amarillo | Existe evidencia parcial, limitaciones o riesgos residuales. |
| 🔴 Rojo | Existe un bloqueante o falta información indispensable para completar la evaluación del indicador. |
| ⚪ Gris | No se dispone de información suficiente para determinar el desempeño. |

La clasificación representa una evaluación interna de control y no constituye aceptación formal del producto ni calificación oficial del docente.

### 2.2. Estado de componentes y entregables

| Componente / Entregable | Enfoque | Estado | Observación / Umbral |
|---|---|---|---|
| Validación backend | Adaptativo | 🟢 | 250/250 pruebas aprobadas. Cobertura combinada de 87,68 % en Linux y 87,38 % en Windows. |
| Incremento B-08 | Adaptativo | 🟢 | 14/14 casos PostGIS aprobados dentro del alcance técnico evaluado. |
| Calidad frontend | Adaptativo | 🟢 | 101/101 pruebas aprobadas y cobertura de líneas de 83,36 %. |
| Service Worker | Adaptativo | 🟢 | 4/4 pruebas aprobadas. |
| Integración frontend-backend | Adaptativo | 🟢 | 87/87 pruebas E2E aprobadas en tres navegadores. |
| Seguridad e integridad | Híbrido | 🟡 | Controles técnicos verificados; diez avisos contextuales identificados. |
| Accesibilidad | Híbrido | 🟡 | Resultados automatizados favorables, con limitaciones de contraste y validación manual. |
| Cronograma | Predictivo | 🟡 | SPI de 0,98 en el escenario, superior a la alerta de 0,95. Atraso histórico en días sin acreditar. |
| Presupuesto simulado | Predictivo | 🟢 | CPI de 1,01 y EAC dentro de la tolerancia de ±5 % del BAC. |
| Costos reales | Predictivo | ⚪ | Registros insuficientes para acreditar costos ejecutados. |
| Análisis EVM | Predictivo | 🟡 | Escenario cuantificado. La valorización y los costos reales requieren sustento. |
| Radiadores de información | Adaptativo | 🟢 | Informe finalizado y revisado. |
| Evidencias históricas de gestión ágil | Adaptativo | 🔴 | Series históricas auténticas insuficientes. |
| Aceptación integral RF/RNF | Híbrido | 🟡 | Validaciones técnicas realizadas. La aceptación formal requiere evidencia específica. |
| Documentación de cierre | Híbrido | 🟢 | Siete informes finalizados y revisados. |
| Cierre administrativo | Híbrido | 🟡 | Acta, satisfacción y transferencia formal no acreditadas. |

El incremento B-08 comprende pruebas relacionadas con MRF-03/MRF-07 y RF-007/RF-008/RF-018. Sus resultados no acreditan por sí solos la aceptación integral de estos requisitos.

La clasificación verde del incremento B-08 corresponde exclusivamente al resultado de las pruebas técnicas evaluadas.

### 2.3. Interpretación del estado general

El proyecto presenta resultados favorables en las pruebas automatizadas, cobertura e integración de sus componentes.

Las principales restricciones corresponden a la ausencia de registros económicos completos, evidencias históricas de gestión ágil y formalización de la aceptación.

La documentación de gestión correspondiente a la semana 16 se encuentra finalizada, consolidada y revisada.

En consecuencia, se mantiene un estado general amarillo debido a las limitaciones del desempeño económico, la aceptación formal y la validación operativa, independientemente de la finalización documental.

## 3. Gráficos de Desempeño Predictivo y Ágil

### 3.1. Tendencias de Variación y Valor Ganado (Líneas)

El modelo presupuestario del proyecto establece un BAC referencial de USD 134.400 y una distribución temporal del valor planificado.

El PV y el avance planificado proceden de la línea base. El EV, el AC, el avance ganado y el consumo corresponden al escenario simulado.

| Fecha de corte | PV del periodo (USD) | PV acumulado (USD) | EV (USD) | AC (USD) | Avance planificado | Avance ganado | Consumo |
|---|---|---|---|---|---|---|---|
| 14/09/2026 | 13.440,00 | 13.440,00 | 12.800,00 | 13.100,00 | 10,00 % | 9,52 % | 9,75 % |
| 12/10/2026 | 40.320,00 | 53.760,00 | 51.200,00 | 52.000,00 | 40,00 % | 38,10 % | 38,69 % |
| 09/11/2026 | 46.240,00 | 100.000,00 | 96.000,00 | 97.500,00 | 74,40 % | 71,43 % | 72,54 % |
| 16/11/2026 | 12.000,00 | 112.000,00 | 109.000,00 | 110.500,00 | 83,33 % | 81,10 % | 82,22 % |
| 30/11/2026 | 22.400,00 | 134.400,00 | 131.712,00 | 130.000,00 | 100,00 % | 98,00 % | 96,73 % |

**Figura 1. Curva S del valor planificado, ganado y gastado**

```mermaid
xychart-beta
    title "Curva S - Escenario academico"
    x-axis ["Inicio", "14/09", "12/10", "09/11", "16/11", "30/11"]
    y-axis "Valor acumulado (USD)" 0 --> 140000
    line [0, 13440, 53760, 100000, 112000, 134400]
    line [0, 12800, 51200, 96000, 109000, 131712]
    line [0, 13100, 52000, 97500, 110500, 130000]
```

Las líneas se declaran en el orden PV referencial, EV simulado y AC simulado.

**Figura 2. Avance y consumo presupuestario acumulados**

```mermaid
xychart-beta
    title "Avance y consumo presupuestario"
    x-axis ["14/09", "12/10", "09/11", "16/11", "30/11"]
    y-axis "Porcentaje del BAC" 0 --> 100
    line [10.00, 40.00, 74.40, 83.33, 100.00]
    line [9.52, 38.10, 71.43, 81.10, 98.00]
    line [9.75, 38.69, 72.54, 82.22, 96.73]
```

Las líneas muestran el avance planificado, el avance ganado simulado y el consumo simulado del BAC, en ese orden. Entre el 16/11 y el 30/11, el avance planificado pasó de 83,33 % a 100,00 %, el avance ganado de 81,10 % a 98,00 % y el consumo de 82,22 % a 96,73 %. Los porcentajes se calculan dividiendo PV, EV y AC entre el BAC. El avance ganado mide valor presupuestado dentro del escenario.

**Fuentes:**

- [Presupuesto del proyecto](../02%20Planificacion/04_presupuesto_del_proyecto_v_1_0_0.md).
- [Reporte de Análisis de Valor Ganado — EVM](03%20Reporte%20de%20An%C3%A1lisis%20de%20Valor%20Ganado%20-%20EVM%20V_1_0_0.md).

### 3.2. Flujo Acumulado / Áreas Apiladas (Cumulative Flow Diagram)

El diagrama de flujo acumulado permite evaluar la evolución de los elementos de trabajo a través de los estados del tablero ágil.

Para el análisis se considera el flujo de trabajo de referencia compuesto por los siguientes estados:

| Estado | Descripción |
|---|---|
| To Do | Trabajo identificado y aún no iniciado. |
| In Progress | Trabajo actualmente en ejecución. |
| In Review | Trabajo sujeto a revisión técnica. |
| QA | Trabajo sujeto a validación de calidad. |
| Done | Trabajo que cumple los criterios de finalización aplicables. |

**Figura 3. Flujo de trabajo de referencia**

```mermaid
flowchart LR
    A["To Do"] --> B["In Progress"]
    B --> C["In Review"]
    C --> D["QA"]
    D --> E["Done"]
    C -->|Requiere ajustes| B
    D -->|Defectos identificados| B
```

El diagrama representa el flujo conceptual. Las revisiones y los Radiadores documentan 20 SP comprometidos y 0 SP registrados como Done para el Sprint 1, y 34 SP comprometidos y 0 SP registrados como Done para el Sprint 2, en sus cortes documentales. Las revisiones de los sprints 3 y 4 acreditan verificaciones técnicas, con cierre global bajo la Definition of Done sin acreditar y sin totales consolidados de SP. Las capturas de Jira sirven como referencia histórica del tablero y sus estados. La información disponible carece de un historial diario de transiciones suficiente para reconstruir el CFD real de 2026.

**Tabla base de actividades del escenario académico simulado**

Cada sprint usa seis instantáneas, de D0 a D5, en fechas simuladas de 2026. Todas las actividades se crean y comprometen en D0. Las transiciones se registran al cierre de cada día calendario. Una actividad puede pasar por varios estados el mismo día, en el orden del flujo. El último estado alcanzado determina la instantánea. Cada sprint tiene un conjunto propio y los pendientes de D5 permanecen en su cohorte para el análisis.

| ID del ejercicio | Sprint | Actividad | SP | Creación | In Progress | In Review | QA | Done | Estado en D5 |
|---|---|---|---|---|---|---|---|---|---|
| SIM-1-01 | 1 | Seguridad y acceso | 5 | 14/09 | 15/09 | 16/09 | 17/09 | 17/09 | Done |
| SIM-1-02 | 1 | Gestión de flota | 3 | 14/09 | 15/09 | 16/09 | 16/09 | 16/09 | Done |
| SIM-1-03 | 1 | Restricción de placa | 2 | 14/09 | 16/09 | 17/09 | 17/09 | 18/09 | Done |
| SIM-1-04 | 1 | Estados de vehículos | 2 | 14/09 | 16/09 | 17/09 | 18/09 | 18/09 | Done |
| SIM-1-05 | 1 | Importación de pedidos | 5 | 14/09 | 17/09 | 18/09 | 19/09 | 19/09 | Done |
| SIM-1-06 | 1 | Ventanas horarias | 3 | 14/09 | 18/09 | 19/09 | — | — | In Review |
| SIM-2-01 | 2 | Geocodificación | 5 | 12/10 | 13/10 | 14/10 | 15/10 | 15/10 | Done |
| SIM-2-02 | 2 | Optimización sostenible | 13 | 12/10 | 13/10 | 15/10 | 16/10 | 17/10 | Done |
| SIM-2-03 | 2 | Capacidad y jornada | 5 | 12/10 | 14/10 | 15/10 | 16/10 | 16/10 | Done |
| SIM-2-04 | 2 | Secuencia y ETA | 3 | 12/10 | 14/10 | 16/10 | 17/10 | 17/10 | Done |
| SIM-2-05 | 2 | Validación de rendimiento | 8 | 12/10 | 15/10 | 16/10 | 17/10 | — | QA |
| SIM-3-01 | 3 | Indicadores operativos | 5 | 09/11 | 10/11 | 11/11 | 12/11 | 12/11 | Done |
| SIM-3-02 | 3 | Seguimiento de entregas | 5 | 09/11 | 10/11 | 11/11 | 12/11 | 13/11 | Done |
| SIM-3-03 | 3 | Privacidad y permisos | 3 | 09/11 | 11/11 | 12/11 | 13/11 | 13/11 | Done |
| SIM-3-04 | 3 | Historial paginado | 3 | 09/11 | 11/11 | 12/11 | 13/11 | 14/11 | Done |
| SIM-3-05 | 3 | Medición de accesibilidad | 2 | 09/11 | 12/11 | 13/11 | 14/11 | — | QA |
| SIM-3-06 | 3 | Ajustes de integración | 2 | 09/11 | — | — | — | — | To Do |
| R4-01 | 4 | Actividad R4-01 | 2 | 24/11 | 25/11 | 25/11 | 26/11 | 26/11 | Done |
| R4-02 | 4 | Actividad R4-02 | 3 | 24/11 | 25/11 | 26/11 | 27/11 | 27/11 | Done |
| R4-03 | 4 | Actividad R4-03 | 3 | 24/11 | 26/11 | 27/11 | 28/11 | 28/11 | Done |
| R4-04 | 4 | Actividad R4-04 | 3 | 24/11 | 26/11 | 27/11 | 27/11 | 28/11 | Done |
| R4-05 | 4 | Actividad R4-05 | 3 | 24/11 | 27/11 | 28/11 | 29/11 | 29/11 | Done |
| R4-06 | 4 | Actividad R4-06 | 2 | 24/11 | 27/11 | 28/11 | 29/11 | 29/11 | Done |
| R4-07 | 4 | Actividad R4-07 | 2 | 24/11 | 28/11 | 28/11 | 29/11 | 29/11 | Done |
| R4-08 | 4 | Actividad R4-08 | 2 | 24/11 | 28/11 | 29/11 | — | — | In Review |

El ejercicio usa los compromisos documentados de 20 y 34 SP para los sprints 1 y 2 como referencias de planificación. El Sprint 3 supone 20 SP. El Sprint 4 conserva las ocho actividades, 20 SP comprometidos, 18 SP terminados, 2 SP pendientes y WIP de 4 en D3 del ejercicio de Radiadores. La tabla asigna fechas y SP por actividad compatibles con su serie de completados de D0 a D5: 0, 0, 2, 5, 11 y 18 SP. Los identificadores SIM y R4 pertenecen al ejercicio.

**Tabla maestra de métricas ágiles simuladas**

| Sprint | Ventana simulada D0–D5 | Actividades comprometidas | SP comprometidos | SP completados | Velocidad (SP/sprint) | Cumplimiento SP | Throughput (act./sprint) | Cumplimiento por actividades | WIP D5 | WIP máximo diario | Cycle Time medio (días) | Lead Time medio (días) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sprint 1 | 14/09–19/09/2026 | 6 | 20 | 17 | 17 | 85,00 % | 5 | 83,33 % | 1 | 3 | 1,80 | 3,60 |
| Sprint 2 | 12/10–17/10/2026 | 5 | 34 | 26 | 26 | 76,47 % | 4 | 80,00 % | 1 | 4 | 2,75 | 4,25 |
| Sprint 3 | 09/11–14/11/2026 | 6 | 20 | 16 | 16 | 80,00 % | 4 | 66,67 % | 1 | 4 | 2,50 | 4,00 |
| Sprint 4 | 24/11–29/11/2026 | 8 | 20 | 18 | 18 | 90,00 % | 7 | 87,50 % | 1 | 4 | 1,71 | 4,00 |

El WIP suma In Progress, In Review y QA. El WIP máximo se calcula con las seis instantáneas diarias. El Throughput cuenta las actividades que llegan a Done y la velocidad suma sus SP. El cumplimiento se calcula por SP y por cantidad de actividades usando en cada caso el compromiso inicial como denominador. El Cycle Time es Done menos In Progress y el Lead Time es Done menos creación. Se promedian en días calendario únicamente las actividades completadas en el sprint.

**Figura 3a. CFD simulado mediante límites acumulados por estado**

| Corte | Fecha simulada | To Do | In Progress | In Review | QA | Done | WIP |
|---|---|---|---|---|---|---|---|
| S1 D0 | 14/09 | 6 | 0 | 0 | 0 | 0 | 0 |
| S1 D3 | 17/09 | 1 | 1 | 1 | 1 | 2 | 3 |
| S1 D5 | 19/09 | 0 | 0 | 1 | 0 | 5 | 1 |
| S2 D0 | 12/10 | 5 | 0 | 0 | 0 | 0 | 0 |
| S2 D3 | 15/10 | 0 | 2 | 2 | 0 | 1 | 4 |
| S2 D5 | 17/10 | 0 | 0 | 0 | 1 | 4 | 1 |
| S3 D0 | 09/11 | 6 | 0 | 0 | 0 | 0 | 0 |
| S3 D3 | 12/11 | 1 | 1 | 2 | 1 | 1 | 4 |
| S3 D5 | 14/11 | 1 | 0 | 0 | 1 | 4 | 1 |
| S4 D0 | 24/11 | 8 | 0 | 0 | 0 | 0 | 0 |
| S4 D3 | 27/11 | 2 | 2 | 1 | 1 | 2 | 4 |
| S4 D5 | 29/11 | 0 | 0 | 1 | 0 | 7 | 1 |

```mermaid
xychart-beta
    title "CFD simulado - Limites acumulados por sprint"
    x-axis ["S1 D0", "S1 D3", "S1 D5", "S2 D0", "S2 D3", "S2 D5", "S3 D0", "S3 D3", "S3 D5", "S4 D0", "S4 D3", "S4 D5"]
    y-axis "Actividades" 0 --> 8
    line [0, 2, 5, 0, 1, 4, 0, 1, 4, 0, 2, 7]
    line [0, 3, 5, 0, 1, 5, 0, 2, 5, 0, 3, 7]
    line [0, 4, 6, 0, 3, 5, 0, 4, 5, 0, 4, 8]
    line [0, 5, 6, 0, 5, 5, 0, 5, 5, 0, 6, 8]
    line [6, 6, 6, 5, 5, 5, 6, 6, 6, 8, 8, 8]
```

Las cinco líneas se declaran de abajo hacia arriba acumulando Done, QA, In Review, In Progress y To Do. La diferencia entre líneas adyacentes equivale al número de actividades en el estado correspondiente y la línea superior indica el compromiso en actividades. Cada salto entre sprints reinicia el conteo para su cohorte. El gráfico muestra D0, D3 y D5; los máximos diarios de WIP de la tabla maestra usan también D1, D2 y D4.

El Sprint 4 registra 7 actividades terminadas, 18 SP completados y 1 actividad en revisión al cierre. Su cumplimiento es 90,00 % por SP y 87,50 % por actividades. Los límites del CFD permiten observar la distribución del trabajo simulado por estado. Las tendencias históricas requieren exportaciones de Jira con transiciones fechadas.

**Fuentes del contexto histórico y del ejercicio:**

- [Artefactos Jira](../02%20Planificacion/02%20Artefactos%20Jira%20V_1_0_0.md).
- [Revisiones de los cuatro sprints](../03%20Implementaci%C3%B3n/).
- [Radiadores de Información](05%20Radiadores%20de%20Informaci%C3%B3n%20V_1_0_0.md).

### 3.3. Relación Costo-Cronograma (SPI vs. CPI con tamaño CSI)

El gráfico de burbujas permite representar simultáneamente el desempeño del cronograma y del costo.

Para el análisis metodológico se utiliza la siguiente configuración:

| Elemento gráfico | Indicador | Fórmula |
|---|---|---|
| Eje horizontal | SPI | EV / PV |
| Eje vertical | CPI | EV / AC |
| Tamaño de burbuja | CSI | SPI × CPI |
| Identificación | Periodo de seguimiento | Fecha de corte |
| Punto de referencia | Desempeño esperado | SPI = 1 y CPI = 1 |

La definición de CSI como producto de SPI y CPI constituye una convención metodológica de referencia utilizada en el presente tablero.

La interpretación de los cuadrantes se presenta a continuación:

| Desempeño | SPI | CPI | Interpretación |
|---|---|---|---|
| Favorable en ambas dimensiones | Mayor que 1 | Mayor que 1 | Adelanto y eficiencia económica favorable. |
| Favorable en cronograma | Mayor que 1 | Menor que 1 | Adelanto con desempeño económico desfavorable. |
| Favorable en costos | Menor que 1 | Mayor que 1 | Retraso con eficiencia económica favorable. |
| Desfavorable en ambas dimensiones | Menor que 1 | Menor que 1 | Retraso y desempeño económico desfavorable. |

Un índice igual a 1 representa coincidencia con el desempeño de referencia.

Los tres índices del cuadro se calculan a partir del escenario simulado.

| Corte | SPI | CPI | CSI | Cuadrante |
|---|---|---|---|---|
| 14/09/2026 | 0,9524 | 0,9771 | 0,9306 | Desfavorable en ambas dimensiones |
| 12/10/2026 | 0,9524 | 0,9846 | 0,9377 | Desfavorable en ambas dimensiones |
| 09/11/2026 | 0,9600 | 0,9846 | 0,9452 | Desfavorable en ambas dimensiones |
| 16/11/2026 | 0,9732 | 0,9864 | 0,9600 | Desfavorable en ambas dimensiones |
| 30/11/2026 | 0,9800 | 1,0132 | 0,9929 | Favorable en costos |

**Figura 3b. Evolución del SPI, CPI y CSI simulados**

```mermaid
xychart-beta
    title "Evolucion del SPI, CPI y CSI simulados"
    x-axis ["14/09", "12/10", "09/11", "16/11", "30/11"]
    y-axis "Indice" 0.9 --> 1.03
    line [0.9524, 0.9524, 0.9600, 0.9732, 0.9800]
    line [0.9771, 0.9846, 0.9846, 0.9864, 1.0132]
    line [0.9306, 0.9377, 0.9452, 0.9600, 0.9929]
    line [1, 1, 1, 1, 1]
```

La figura y la tabla constituyen la representación equivalente al gráfico de burbujas. La tabla conserva las coordenadas SPI y CPI, el cuadrante y la magnitud CSI correspondiente al tamaño de burbuja. Las líneas presentan, en orden, SPI, CPI, CSI y el valor de referencia 1,00. El CSI se calcula con los cocientes sin redondear. En los primeros cuatro cortes, ambos índices se sitúan por debajo de 1. Al cierre el CPI supera 1 y el SPI permanece por debajo de 1, con un CSI de 0,9929.

El BAC y el PV son referenciales. El EV y el AC son valores simulados, y los indicadores y proyecciones se derivan de ese escenario.

| Indicador al 30/11/2026 | Resultado |
|---|---|
| BAC referencial | USD 134.400,00 |
| PV acumulado | USD 134.400,00 |
| EV acumulado | USD 131.712,00 |
| AC acumulado | USD 130.000,00 |
| SV | −USD 2.688,00 |
| CV | +USD 1.712,00 |
| SPI | 0,98 |
| CPI | 1,01 |
| CSI | 0,9929 |
| Avance planificado | 100,00 % |
| Avance ganado | 98,00 % |
| Presupuesto consumido | 96,73 % |
| EAC seleccionado (fórmula 3) | USD 132.707,21 |
| ETC | USD 2.707,21 |
| VAC | +USD 1.692,79 |
| TCPI respecto al BAC | 0,61 |
| Reserva inicial | USD 14.400,00 |
| Reserva consumida bajo el supuesto académico | USD 10.000,00 (69,44 %) |
| Reserva disponible bajo el supuesto académico | USD 4.400,00 |

Se conserva el supuesto de imputar los USD 120.000,00 de costos base antes de cargar la contingencia. De la reserva inicial quedan USD 4.400,00 en el escenario. El EAC seleccionado permanece dentro de la tolerancia de ±5 % del BAC y la VAC favorable proyectada asciende a USD 1.692,79. Los dos primeros SPI se muestran con cuatro decimales para distinguirlos del umbral de alerta de 0,95.

### 3.4. Medidores de Estado (Gauges) / Gráficos de Barras

#### 3.4.1. Pruebas automatizadas

**Figura 4. Casos aprobados y fallidos**

```mermaid
xychart-beta
    title "Resultados de pruebas automatizadas"
    x-axis ["Backend", "Frontend", "SW", "E2E"]
    y-axis "Casos" 0 --> 250
    bar [250, 101, 4, 87]
    bar [0, 0, 0, 0]
```

La primera serie corresponde a casos aprobados y la segunda a casos fallidos.

| Tipo de prueba | Aprobadas | Fallidas | Omitidas | Tasa de aprobación |
|---|---:|---:|---:|---:|
| Backend | 250 | 0 | 0 | 100 % |
| Frontend | 101 | 0 | 0 | 100 % |
| Service Worker | 4 | 0 | 0 | 100 % |
| E2E | 87 | 0 | 0 | 100 % |
| **Total reportado** | **442** | **0** | **0** | **100 %** |

Las 250 pruebas backend corresponden a la misma suite ejecutada en Linux/Python 3.11.18 y Windows/Python 3.14.8.

Los 87 resultados E2E corresponden a 29 casos ejecutados en Chromium, Firefox y WebKit.

Los 14 casos B-08 están incluidos dentro de las pruebas backend y no se contabilizan nuevamente.

El total de 442 corresponde a los resultados aprobados por categoría y no necesariamente a escenarios funcionales únicos.

**Interpretación:**

Los resultados evidencian estabilidad técnica en los escenarios evaluados. La tasa de aprobación no representa cobertura funcional integral ni aceptación formal del producto.

#### 3.4.2. Cobertura principal de código

**Figura 5. Cobertura frente al umbral establecido**

```mermaid
xychart-beta
    title "Cobertura frente a la meta del 80%"
    x-axis ["Backend Linux", "Backend Windows", "Frontend"]
    y-axis "Cobertura (%)" 0 --> 100
    bar [87.68, 87.38, 83.36]
    line [80, 80, 80]
```

| Indicador | Meta | Resultado | Variación | Estado |
|---|---:|---:|---:|---|
| Backend Linux — combinada | 80 % | 87,68 % | +7,68 pp | 🟢 |
| Backend Windows — combinada | 80 % | 87,38 % | +7,38 pp | 🟢 |
| Frontend — líneas | 80 % | 83,36 % | +3,36 pp | 🟢 |

**Interpretación:**

Los tres indicadores principales superan el umbral del 80 % establecido para la cobertura combinada del backend y la cobertura de líneas del frontend.

El resultado constituye una variación favorable respecto a los criterios técnicos de referencia.

Como medida de mejora continua, se recomienda conservar las pruebas de regresión y los umbrales configurados.

#### 3.4.3. Cobertura detallada del frontend

**Figura 6. Cobertura frontend observada al 29/11/2026**

```mermaid
xychart-beta
    title "Cobertura detallada frontend"
    x-axis ["Lineas", "Ramas", "Sentencias", "Funciones"]
    y-axis "Cobertura (%)" 0 --> 100
    bar [83.36, 74.32, 80.52, 79.53]
```

| Métrica | Resultado |
|---|---:|
| Líneas | 83,36 % |
| Ramas | 74,32 % |
| Sentencias | 80,52 % |
| Funciones | 79,53 % |

**Fuente:** Reporte Vitest/V8 de la ejecución local con 101 pruebas aprobadas.

**Interpretación:**

La cobertura de líneas supera el umbral establecido. Las métricas de ramas y funciones permiten identificar oportunidades de mejora, pero no constituyen incumplimientos automáticos del gate de líneas.

#### 3.4.4. Indicadores SonarQube

**Figura 7. Cobertura reportada por SonarQube**

```mermaid
xychart-beta
    title "Indicadores de cobertura SonarQube"
    x-axis ["Global", "Codigo nuevo"]
    y-axis "Cobertura (%)" 0 --> 100
    bar [85.2, 87.0]
```

| Indicador | Resultado | Estado |
|---|---|---|
| Cobertura global | 85,2 % | 🟢 |
| Cobertura de código nuevo | 87,0 % | 🟢 |
| Quality Gate | Aprobado | 🟢 |
| Avisos de seguridad contextuales | 10 identificados | 🟡 |
| Regiones enfocables | 2 identificadas | 🟡 |

**Interpretación:**

El Quality Gate aprobado representa un resultado favorable dentro de las condiciones configuradas en SonarQube.

Los avisos contextuales constituyen hallazgos residuales que requieren evaluación humana y no deben confundirse automáticamente con vulnerabilidades confirmadas.

Los resultados de SonarQube complementan las evidencias de calidad obtenidas mediante las pruebas automatizadas.

#### 3.4.5. Rendimiento y disponibilidad observada

| Indicador | Resultado observado |
|---|---:|
| Duración de la observación | 600,0064 segundos |
| Endpoints evaluados | 8 |
| Sondas de disponibilidad | 960 |
| Solicitudes de carga | 160 |
| Solicitudes de precondición | 8 |
| Solicitudes totales | 1.128 |
| Errores registrados | 0 |
| Disponibilidad observada | 100 % |
| Tiempo máximo de respuesta | 115,2933 ms |
| Lighthouse Performance — medianas | 97–100 |
| Lighthouse Accesibilidad — medianas | 100 |
| Lighthouse Accesibilidad — corrida dashboard | 96 |
| LCP de ingreso | 810 ms |

**Interpretación:**

Los resultados evidencian estabilidad y tiempos de respuesta favorables durante la ejecución local evaluada.

La disponibilidad observada del 100 % corresponde exclusivamente a la muestra de aproximadamente diez minutos y no debe extrapolarse a periodos diarios, mensuales o anuales.

#### 3.4.6. Rendimiento del motor de optimización

| Indicador | Meta o condición | Resultado | Estado |
|---|---|---|---|
| Escenarios sintéticos | 3 escenarios | 3 evaluados | 🟢 |
| Pedidos por escenario | 150 | 150 | 🟢 |
| Vehículos por escenario | 15 | 15 | 🟢 |
| Factibilidad | Escenarios factibles | 3/3 | 🟢 |
| Tiempo máximo de generación — Linux | ≤45 s | 5,3258 s | 🟢 |
| Tiempo máximo de generación — Windows | ≤45 s | 5,4010 s | 🟢 |
| Tiempo máximo de reoptimización — Linux | ≤30 s | 5,4984 s | 🟢 |
| Tiempo máximo de reoptimización — Windows | ≤30 s | 7,8388 s | 🟢 |

**Figura 8. Tiempos máximos en Linux frente a los límites establecidos**

```mermaid
xychart-beta
    title "Rendimiento del motor de optimizacion"
    x-axis ["Generacion", "Reoptimizacion"]
    y-axis "Tiempo (segundos)" 0 --> 50
    bar [5.3258, 5.4984]
    bar [45, 30]
```

La primera serie representa los tiempos máximos obtenidos y la segunda los límites establecidos.

**Interpretación:**

El motor de optimización presenta resultados favorables respecto a los límites de procesamiento establecidos.

Los tres escenarios sintéticos evaluados resultaron factibles, con 150 pedidos y 15 vehículos por escenario.

Los resultados corresponden a las condiciones técnicas evaluadas y no acreditan automáticamente el mismo comportamiento bajo condiciones reales de tráfico y operación.

**Fuente:** [Reporte de Estado del Proyecto](01%20Reporte%20de%20Estado%20V_1_0_0.md).

## 4. Tablero de Indicadores Estratégicos del Producto

El proyecto contempla objetivos relacionados con la eficiencia logística y sostenibilidad de las operaciones de última milla.

| Indicador estratégico | Meta de referencia | Resultado documentado o simulado | Estado |
|---|---|---|---|
| Reducción de distancia recorrida | ≥15 % | 27,2137–38,8260 % en tres escenarios sintéticos documentados. Medición de campo sin acreditar. | ⚪ |
| Reducción de emisiones de CO₂ | ≥10 % | 27,2018–38,7933 % de reducción estimada en escenarios sintéticos documentados. Medición operativa sin acreditar. | ⚪ |
| Cumplimiento de ventanas horarias | ≥90 % | 94,00 % en el escenario simulado. Medición operativa sin acreditar. | ⚪ |
| Tiempo de generación de rutas | ≤45 segundos | Máximo en Linux de 5,3258 segundos en escenarios sintéticos | 🟢 |
| Tiempo de reoptimización | ≤30 segundos | Máximo en Linux de 5,4984 segundos en escenarios sintéticos | 🟢 |
| Satisfacción de interesados | Según criterio aprobado | 90,00 % en la demostración del método de cálculo. Encuesta y criterio de aceptación sin acreditar. | ⚪ |

Los resultados permiten identificar un desempeño técnico favorable en el motor de optimización, mientras que los indicadores de sostenibilidad operativa presentan limitaciones de medición.

### 4.1. Indicadores de sostenibilidad

Para determinar la reducción de distancia se utiliza:

$$Reduccion_{distancia} = \frac{D_{base}-D_{optimizada}}{D_{base}} \times 100$$

Para determinar la reducción de emisiones:

$$Reduccion_{CO2} = \frac{CO2_{base}-CO2_{optimizado}}{CO2_{base}} \times 100$$

Para determinar el cumplimiento de ventanas horarias:

$$Cumplimiento = \frac{Entregas\ dentro\ del\ horario}{Entregas\ evaluadas} \times 100$$

Los indicadores requieren escenarios comparables y condiciones documentadas, incluyendo los supuestos de operación y factores de emisión utilizados.

Los porcentajes de distancia y CO₂ comparan el optimizador con una línea base secuencial para los mismos pedidos, flota y ventanas. Las tres líneas base geodésicas fueron 432,5683 km, 433,5788 km y 396,3366 km. Estos resultados corresponden al banco de pruebas sintético. [Análisis del Sprint 4](../03%20Implementaci%C3%B3n/Sprint%204/03%20Analisis%20PlayWrigth%20V_1_0_0.md)

Como ejemplo separado de cumplimiento de ventanas, 141 entregas puntuales de un total de 150 en el escenario simulado representan 94,00 %. El estado operativo permanece en gris. El ejemplo de satisfacción considera nueve valoraciones favorables sobre diez, equivalente a 90,00 %. La medición real requiere aplicar un instrumento de evaluación y contar con un criterio aprobado.

### 4.2. Relación con los objetivos estratégicos

| Objetivo | Contribución de la solución |
|---|---|
| Eficiencia logística | Optimización de rutas y asignación de pedidos. |
| Sostenibilidad ambiental | Incorporación de indicadores de distancia y emisiones. |
| Transformación digital | Gestión centralizada de pedidos, vehículos y entregas. |
| Toma de decisiones | Visualización de indicadores y generación de reportes. |
| Calidad del servicio | Seguimiento de entregas y gestión de ventanas horarias. |
| Continuidad operativa | Persistencia de información y recuperación de operaciones. |

La plataforma incorpora funcionalidades orientadas al cumplimiento de estos objetivos. La cuantificación de su impacto operativo requiere mediciones representativas de la organización beneficiaria.

## 5. Acciones Derivadas del Tablero de Control

Las siguientes recomendaciones se establecen como resultado del análisis final de los indicadores de desempeño.

| ID | Indicador o componente | Acción recomendada | Responsable de referencia | Prioridad |
|---|---|---|---|---|
| TC-01 | EVM | Registrar EV y AC por periodo. | Project Manager | Alta |
| TC-02 | Flujo acumulado | Conservar el historial vigente de Jira. | Equipo del proyecto | Alta |
| TC-03 | SPI/CPI/CSI | Aplicar los índices y gráficos de burbujas con datos sustentados. | Project Manager | Alta |
| TC-04 | Aceptación | Formalizar la matriz RF/RNF. | Project Manager y equipo técnico | Alta |
| TC-05 | Seguridad | Evaluar los diez avisos contextuales identificados. | Equipo técnico | Media |
| TC-06 | Accesibilidad | Evaluar contraste residual y lector de pantalla. | Equipo frontend | Media |
| TC-07 | Rendimiento | Mantener las pruebas y registrar escenarios comparables. | Equipo técnico | Media |
| TC-08 | Sostenibilidad | Medir indicadores operativos de distancia y emisiones. | Equipo técnico | Alta |
| TC-09 | Satisfacción | Incorporar mecanismos de medición de satisfacción. | Project Manager | Alta |
| TC-10 | Cierre administrativo | Formalizar la aceptación y transferencia del producto. | Equipo del proyecto | Alta |

Las acciones constituyen recomendaciones para la continuidad operativa y la mejora de futuros proyectos.

Los responsables y prioridades se presentan como referencias funcionales y no como compromisos formalmente aprobados.

La documentación final de gestión se encuentra consolidada y revisada.

## 6. Trazabilidad de los Indicadores

| Documento relacionado | Información utilizada |
|---|---|
| [Reporte de Estado](01%20Reporte%20de%20Estado%20V_1_0_0.md) | Estado general, pruebas, riesgos y rendimiento. |
| [Reporte de Variación](02%20Reporte%20de%20Variaci%C3%B3n%20V_1_0_0.md) | Comparación de metas, resultados y desviaciones. |
| [Reporte EVM](03%20Reporte%20de%20An%C3%A1lisis%20de%20Valor%20Ganado%20-%20EVM%20V_1_0_0.md) | BAC, PV e indicadores económicos. |
| [Radiadores de Información](05%20Radiadores%20de%20Informaci%C3%B3n%20V_1_0_0.md) | Evidencias de seguimiento adaptativo. |
| [Reporte Final del Proyecto](06%20Reporte%20Final%20del%20Proyecto%20V_1_0_0.md) | Resultados finales y cierre del proyecto. |
| [Reporte Final de Lecciones Aprendidas](07%20Reporte%20Final%20de%20Lecciones%20Aprendidas%20V_1_0_0.md) | Recomendaciones de mejora continua. |
| [Presupuesto del proyecto](../02%20Planificacion/04_presupuesto_del_proyecto_v_1_0_0.md) | Modelo presupuestario referencial. |

## 7. Consolidación Final del Tablero

| Dimensión | Resultado consolidado | Estado |
|---|---|---|
| Calidad backend | Cobertura combinada superior al 87 % en ambos entornos | 🟢 |
| Calidad frontend | Cobertura de líneas de 83,36 % | 🟢 |
| Pruebas automatizadas | 442 resultados aprobados por categoría | 🟢 |
| Integración | 87/87 pruebas E2E aprobadas | 🟢 |
| Análisis estático | Quality Gate aprobado | 🟢 |
| Rendimiento | Tiempos de optimización inferiores a los límites establecidos | 🟢 |
| Disponibilidad local | 100 % durante la muestra evaluada | 🟢 |
| Seguridad | Resultados favorables con hallazgos residuales | 🟡 |
| Accesibilidad | Resultados automatizados favorables con limitaciones identificadas | 🟡 |
| Cronograma | SPI simulado de 0,98 y brecha de 2,00 pp respecto al avance planificado | 🟡 |
| Presupuesto simulado | CPI de 1,01, consumo de 96,73 % y VAC de +USD 1.692,79 | 🟢 |
| Costos reales | Conciliación económica sin acreditar | ⚪ |
| EVM | Escenario consolidado con cinco cortes | 🟡 |
| Gestión adaptativa | Métricas simuladas en cuatro sprints y registros históricos parciales | 🟡 |
| Sostenibilidad operativa | Resultados de campo no acreditados | ⚪ |
| Aceptación integral | Sin acreditación formal suficiente | 🟡 |
| Documentación de cierre | Siete informes finalizados y revisados | 🟢 |
| Cierre administrativo | Formalización no acreditada | 🟡 |

**Estado general consolidado: 🟡 Amarillo.**

El estado general representa el desempeño integral del proyecto considerando las evidencias disponibles y no el estado de elaboración del presente documento.

## 8. Conclusiones

1. El tablero de control híbrido integra indicadores de gestión predictiva y adaptativa para evaluar el desempeño del proyecto EcoLogística Junín.

2. La selección de indicadores relevantes, verificables y orientados a decisiones permite aplicar el principio Less is More, evitando la saturación de información.

3. Los resultados técnicos presentan un comportamiento favorable, con 442 resultados de pruebas aprobadas contabilizados por categoría y una tasa de aprobación del 100 % dentro de los escenarios evaluados.

4. La cobertura combinada del backend alcanzó el 87,68 % en Linux y el 87,38 % en Windows, superando el umbral de referencia del 80 %.

5. La cobertura de líneas del frontend alcanzó el 83,36 %, superando el umbral establecido.

6. SonarQube reportó una cobertura global del 85,2 %, una cobertura de código nuevo del 87,0 % y un Quality Gate aprobado.

7. El motor de optimización presentó en Linux un tiempo máximo de generación de rutas de 5,3258 segundos y un tiempo máximo de reoptimización de 5,4984 segundos, ambos inferiores a los límites establecidos.

8. La disponibilidad observada durante la ejecución local fue del 100 %, con 1.128 solicitudes y cero errores dentro del periodo evaluado.

9. La curva S integra PV referencial, EV simulado y AC simulado. El escenario alcanza 98,00 % de avance ganado y 96,73 % de consumo sobre un BAC referencial de USD 134.400,00.

10. Los índices simulados de cierre son SPI de 0,98, CPI de 1,01 y CSI de 0,9929. El EAC seleccionado proyecta USD 132.707,21, con una VAC favorable de USD 1.692,79.

11. La tabla base del ejercicio permite calcular el CFD y las métricas de cuatro sprints. El Sprint 4 registra 18 de 20 SP, 7 de 8 actividades completadas y WIP de 1 al cierre. Las series históricas de Jira permanecen parciales.

12. Los indicadores de sostenibilidad operativa, satisfacción y aceptación formal presentan limitaciones de acreditación que se encuentran documentadas en los informes finales.

13. El estado general del proyecto se clasifica como amarillo debido a las limitaciones económicas, operativas y administrativas, independientemente de los resultados técnicos favorables.

14. Las recomendaciones derivadas del tablero constituyen mecanismos de mejora continua aplicables a la continuidad del producto y a futuros proyectos.

15. La documentación correspondiente a la evaluación final y cierre del proyecto de la semana 16 se encuentra finalizada, consolidada y revisada.

16. El presente documento de Tableros de Control Híbridos constituye un entregable definitivo que integra los resultados obtenidos, los indicadores de desempeño, las representaciones gráficas y las recomendaciones de gestión.

---

[Volver al README principal](../../README.md)
