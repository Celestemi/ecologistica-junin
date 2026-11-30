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

El presente tablero consolida los resultados obtenidos durante la ejecución del proyecto, las evidencias técnicas disponibles, los indicadores presupuestarios referenciales y las limitaciones identificadas durante el cierre.

| Dimensión | Indicador principal | Resultado | Estado |
|---|---|---|---|
| Alcance | Aceptación integral RF/RNF | Validación técnica favorable; aceptación formal no acreditada | 🟡 |
| Cronograma | Cumplimiento de hitos | Desviación temporal no cuantificada | 🟡 |
| Costos | BAC referencial | USD 134.400 | ⚪ |
| Valor ganado | SPI y CPI | No calculables con los registros disponibles | 🔴 |
| Calidad backend | Cobertura combinada Linux | 87,68 % | 🟢 |
| Calidad frontend | Cobertura de líneas | 83,36 % | 🟢 |
| Integración | Pruebas E2E | 87/87 | 🟢 |
| Seguridad | Validación técnica | Favorable, con avisos contextuales residuales | 🟡 |
| Documentación de cierre | Siete informes de gestión | Finalizados y revisados | 🟢 |
| Cierre administrativo | Acta y satisfacción | Sin acreditación formal suficiente | 🔴 |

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
| PV, EV y AC | Presupuesto y registros económicos | Semanal y por corte | Project Manager |
| SPI, CPI y CSI | Reporte EVM | Semanal y por corte | Project Manager |
| Avance y flujo de trabajo | Jira | Diaria | Equipo del proyecto |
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
| Cronograma | Predictivo | 🟡 | Desviación temporal no cuantificada. |
| Presupuesto | Predictivo | ⚪ | Modelo referencial disponible, sin costos reales ni aprobación presupuestaria acreditada. |
| Análisis EVM | Predictivo | 🔴 | PV referencial disponible; EV y AC no acreditados. |
| Radiadores de información | Adaptativo | 🟢 | Informe finalizado y revisado. |
| Evidencias históricas de gestión ágil | Adaptativo | 🔴 | Series históricas auténticas insuficientes. |
| Aceptación integral RF/RNF | Híbrido | 🟡 | Validaciones técnicas realizadas; aceptación formal no acreditada. |
| Documentación de cierre | Híbrido | 🟢 | Siete informes finalizados y revisados. |
| Cierre administrativo | Híbrido | 🔴 | Acta, satisfacción y transferencia formal no acreditadas. |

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

| Fecha de corte | PV del periodo (USD) | PV acumulado (USD) | Avance planificado |
|---|---:|---:|---:|
| 14/09/2026 | 13.440 | 13.440 | 10,00 % |
| 12/10/2026 | 40.320 | 53.760 | 40,00 % |
| 09/11/2026 | 46.240 | 100.000 | 74,40 % |
| 16/11/2026 | 12.000 | 112.000 | 83,33 % |
| 30/11/2026 | 22.400 | 134.400 | 100,00 % |

**Figura 1. Curva S del valor planificado referencial**

```mermaid
xychart-beta
    title "Curva S - Valor planificado acumulado"
    x-axis ["Inicio", "14/09", "12/10", "09/11", "16/11", "30/11"]
    y-axis "Valor acumulado (USD)" 0 --> 140000
    line [0, 13440, 53760, 100000, 112000, 134400]
```

**Figura 2. Evolución del porcentaje planificado acumulado**

```mermaid
xychart-beta
    title "Avance planificado acumulado"
    x-axis ["14/09", "12/10", "09/11", "16/11", "30/11"]
    y-axis "Avance (%)" 0 --> 100
    line [10, 40, 74.40, 83.33, 100]
```

**Interpretación:**

El modelo presupuestario establece un avance planificado acumulado del 83,33 % al 16/11/2026 y del 100 % al 30/11/2026.

El último periodo representa un incremento planificado de USD 22.400, equivalente al 16,67 % del BAC referencial.

No se incorporan las curvas EV y AC debido a la ausencia de registros suficientes para acreditar el valor ganado y los costos reales.

Por tanto, los gráficos representan exclusivamente la planificación presupuestaria y no permiten determinar si el proyecto presenta adelanto, retraso, ahorro o sobrecosto.

Esta limitación se encuentra consolidada en el análisis económico final.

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

El diagrama representa el flujo conceptual de trabajo y no constituye un CFD histórico.

La construcción de un gráfico de áreas apiladas requiere los siguientes registros:

- Identificador de cada elemento de trabajo.
- Fecha de creación.
- Historial de transiciones.
- Fecha de ingreso y salida de cada estado.
- Fecha de finalización.
- Cantidad diaria de elementos por estado.

| Indicador | Método de obtención | Resultado del análisis |
|---|---|---|
| Trabajo en progreso (WIP) | Elementos iniciados y aún no completados. | Sin serie histórica suficiente. |
| Throughput | Elementos completados por unidad de tiempo. | No determinado. |
| Cycle Time | Tiempo desde el inicio hasta la finalización. | No determinado. |
| Lead Time | Tiempo desde la creación hasta la finalización. | No determinado. |

**Interpretación:**

El incremento sostenido de elementos en progreso o revisión podría evidenciar acumulación de trabajo y posibles cuellos de botella.

Sin embargo, no se dispone de una serie histórica auténtica del proyecto correspondiente a 2026 que permita determinar estas tendencias.

Una captura estática de un tablero de 2024 no constituye evidencia suficiente para reconstruir el desempeño del proyecto actual.

La ausencia de registros históricos constituye una limitación identificada en el análisis final de gestión adaptativa.

**Recomendación de mejora continua:** conservar las exportaciones periódicas de Jira, consolidar las transiciones por fecha y generar diagramas de flujo acumulado durante la ejecución de futuros proyectos.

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

| Corte | SPI | CPI | CSI |
|---|---|---|---|
| 14/09/2026 | No calculable | No calculable | No calculable |
| 12/10/2026 | No calculable | No calculable | No calculable |
| 09/11/2026 | No calculable | No calculable | No calculable |
| 16/11/2026 | No calculable | No calculable | No calculable |
| 30/11/2026 | No calculable | No calculable | No calculable |

**Interpretación:**

La representación de burbujas requiere valores acreditados de EV y AC correspondientes a cada corte presupuestario.

La ausencia de estos registros impide determinar la posición real del proyecto dentro de los cuadrantes de desempeño.

No se generan burbujas ficticias ni se asignan índices iguales a cero o uno ante la ausencia de información.

El modelo de representación y sus criterios de interpretación se encuentran definidos en el presente informe.

**Recomendación de mejora continua:** incorporar registros económicos por periodo que permitan calcular los índices y representar gráficamente el desempeño combinado del costo y cronograma.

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
| Tiempo máximo de generación | ≤45 s | 5,3258 s | 🟢 |
| Tiempo máximo de reoptimización | ≤30 s | 5,4984 s | 🟢 |

**Figura 8. Tiempos máximos de optimización frente a los límites establecidos**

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

| Indicador estratégico | Meta de referencia | Resultado acreditado | Estado |
|---|---|---|---|
| Reducción de distancia recorrida | ≥15 % | Sin comparación operativa suficiente | ⚪ |
| Reducción de emisiones de CO₂ | ≥10 % | Sin medición operativa mensual acreditada | ⚪ |
| Cumplimiento de ventanas horarias | ≥90 % | Sin indicador operativo consolidado | ⚪ |
| Tiempo de generación de rutas | ≤45 segundos | Máximo de 5,3258 segundos en escenarios sintéticos | 🟢 |
| Tiempo de reoptimización | ≤30 segundos | Máximo de 5,4984 segundos en escenarios sintéticos | 🟢 |
| Satisfacción de interesados | Según criterio aprobado | Sin encuesta acreditada | ⚪ |

Los resultados permiten identificar un desempeño técnico favorable en el motor de optimización, mientras que los indicadores de sostenibilidad operativa presentan limitaciones de medición.

### 4.1. Indicadores de sostenibilidad

Para determinar la reducción de distancia se utiliza:

$$Reduccion_{distancia} = \frac{D_{base}-D_{optimizada}}{D_{base}} \times 100$$

Para determinar la reducción de emisiones:

$$Reduccion_{CO2} = \frac{CO2_{base}-CO2_{optimizado}}{CO2_{base}} \times 100$$

Para determinar el cumplimiento de ventanas horarias:

$$Cumplimiento = \frac{Entregas\ dentro\ del\ horario}{Entregas\ evaluadas} \times 100$$

Los indicadores requieren escenarios comparables y condiciones documentadas, incluyendo los supuestos de operación y factores de emisión utilizados.

Los resultados sintéticos no deben presentarse como ahorros operativos reales de la organización beneficiaria.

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
| Cronograma | Desviación temporal no cuantificada | 🟡 |
| Presupuesto | BAC referencial de USD 134.400 | ⚪ |
| EVM | Indicadores no calculables con los registros disponibles | 🔴 |
| Gestión adaptativa | Evidencias históricas insuficientes | 🔴 |
| Sostenibilidad operativa | Resultados de campo no acreditados | ⚪ |
| Aceptación integral | Sin acreditación formal suficiente | 🟡 |
| Documentación de cierre | Siete informes finalizados y revisados | 🟢 |
| Cierre administrativo | Formalización no acreditada | 🔴 |

**Estado general consolidado: 🟡 Amarillo.**

El estado general representa el desempeño integral del proyecto considerando las evidencias disponibles y no el estado de elaboración del presente documento.

## 8. Conclusiones

1. El tablero de control híbrido integra indicadores de gestión predictiva y adaptativa para evaluar el desempeño del proyecto EcoLogística Junín.

2. La selección de indicadores relevantes, verificables y orientados a decisiones permite aplicar el principio Less is More, evitando la saturación de información.

3. Los resultados técnicos presentan un comportamiento favorable, con 442 resultados de pruebas aprobadas contabilizados por categoría y una tasa de aprobación del 100 % dentro de los escenarios evaluados.

4. La cobertura combinada del backend alcanzó el 87,68 % en Linux y el 87,38 % en Windows, superando el umbral de referencia del 80 %.

5. La cobertura de líneas del frontend alcanzó el 83,36 %, superando el umbral establecido.

6. SonarQube reportó una cobertura global del 85,2 %, una cobertura de código nuevo del 87,0 % y un Quality Gate aprobado.

7. El motor de optimización presentó un tiempo máximo de generación de rutas de 5,3258 segundos y un tiempo máximo de reoptimización de 5,4984 segundos, ambos inferiores a los límites establecidos.

8. La disponibilidad observada durante la ejecución local fue del 100 %, con 1.128 solicitudes y cero errores dentro del periodo evaluado.

9. En la dimensión predictiva, se dispone de un BAC referencial de USD 134.400 y una distribución temporal del valor planificado.

10. La ausencia de registros suficientes de EV y AC impide determinar cuantitativamente los indicadores SPI, CPI y CSI.

11. En la dimensión adaptativa, la insuficiencia de registros históricos auténticos limita la representación del diagrama de flujo acumulado y la cuantificación de determinadas métricas ágiles.

12. Los indicadores de sostenibilidad operativa, satisfacción y aceptación formal presentan limitaciones de acreditación que se encuentran documentadas en los informes finales.

13. El estado general del proyecto se clasifica como amarillo debido a las limitaciones económicas, operativas y administrativas, independientemente de los resultados técnicos favorables.

14. Las recomendaciones derivadas del tablero constituyen mecanismos de mejora continua aplicables a la continuidad del producto y a futuros proyectos.

15. La documentación correspondiente a la evaluación final y cierre del proyecto de la semana 16 se encuentra finalizada, consolidada y revisada.

16. El presente documento de Tableros de Control Híbridos constituye un entregable definitivo que integra los resultados obtenidos, los indicadores de desempeño, las representaciones gráficas y las recomendaciones de gestión.

---

[Volver al README principal](../../README.md)
