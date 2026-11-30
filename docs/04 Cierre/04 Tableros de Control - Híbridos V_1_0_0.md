[Volver al README principal](../../README.md)

# Tableros de Control Híbridos (Hybrid Dashboards)

- **Proyecto:** EcoLogística Junín — EcoLogística Huancayo.
- **Periodo reportado:** Evaluación final y cierre del proyecto — Semana 16.
- **Fecha de corte técnico:** 29/11/2026.
- **Corte presupuestario referencial:** 30/11/2026.
- **Frecuencia de actualización propuesta:** Diaria durante el cierre, al finalizar cada validación y revisión de sprint.
- **Responsable propuesto:** Project Manager, con participación del equipo técnico.
- **Versión:** 1.1.1.

## 0. Resumen ejecutivo del tablero

El tablero de control híbrido integra indicadores predictivos y adaptativos para facilitar el seguimiento del alcance, cronograma, costos, calidad, riesgos y aceptación del producto EcoLogística Junín.

Su finalidad consiste en proporcionar información relevante, verificable y accionable para la toma de decisiones, evitando la saturación de indicadores mediante el principio Less is More.

| Dimensión | Indicador principal | Resultado | Estado |
|---|---|---|---|
| Alcance | Aceptación integral RF/RNF | Pendiente | 🟡 |
| Cronograma | Cumplimiento de hitos | Pendientes de cierre | 🟡 |
| Costos | BAC referencial | USD 134.400 | ⚪ |
| Valor ganado | SPI y CPI | No calculables | 🔴 |
| Calidad backend | Cobertura combinada Linux | 87,68 % | 🟢 |
| Calidad frontend | Cobertura de líneas | 83,36 % | 🟢 |
| Integración | Pruebas E2E | 87/87 | 🟢 |
| Seguridad | Validación integral | Pendientes contextuales | 🟡 |
| Cierre administrativo | Acta y satisfacción | Pendientes | 🔴 |

**Estado general del proyecto: 🟡 Amarillo — desempeño técnico favorable con actividades de gestión y cierre pendientes.**

## 1. Justificación de Métricas (Principio Less is More)

### 1.1. Necesidades de los interesados

Los indicadores se seleccionan considerando las necesidades de información de los principales interesados del proyecto.

| Interesado | Necesidad de información | Indicadores relevantes |
|---|---|---|
| Project Manager | Controlar desempeño, desviaciones y actividades pendientes. | RAG, PV, EV, AC, SPI, CPI y aceptación. |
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

| Indicador | Fuente | Frecuencia propuesta | Responsable propuesto |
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

Las frecuencias y responsabilidades constituyen una propuesta de control para el periodo de cierre.

## 2. Tabla Semáforo (RAG Chart) por Componente

### 2.1. Criterios de clasificación

| Estado | Interpretación |
|---|---|
| 🟢 Verde | Existe evidencia suficiente de cumplimiento del indicador específico evaluado. |
| 🟡 Amarillo | Existe evidencia parcial o permanecen actividades pendientes. |
| 🔴 Rojo | Existe un bloqueante o falta información indispensable para completar la evaluación. |
| ⚪ Gris | No se dispone de información suficiente para determinar el desempeño. |

La clasificación representa una evaluación interna de control y no constituye aceptación formal del producto ni calificación oficial del docente.

### 2.2. Estado de componentes y entregables

| Componente / Entregable | Enfoque | Estado | Observación / Umbral |
|---|---|---|---|
| Validación backend | Adaptativo | 🟢 | 250/250 pruebas aprobadas. Cobertura combinada de 87,68 % en Linux y 87,38 % en Windows. |
| Publicación B-08 | Adaptativo | 🟡 | 14/14 casos PostGIS aprobados; revisión del responsable pendiente. |
| Calidad frontend | Adaptativo | 🟢 | 101/101 pruebas aprobadas y cobertura de líneas de 83,36 %. |
| Integración frontend-backend | Adaptativo | 🟢 | 87/87 pruebas E2E aprobadas en tres navegadores. |
| Seguridad e integridad | Híbrido | 🟡 | Controles técnicos verificados; diez avisos contextuales pendientes de revisión. |
| Accesibilidad | Híbrido | 🟡 | Resultados automatizados favorables; lector de pantalla manual y contraste residual pendientes. |
| Cronograma | Predictivo | 🟡 | Actividades de aceptación y cierre pendientes; desviación temporal no cuantificada. |
| Presupuesto | Predictivo | ⚪ | Existe un modelo referencial, pero faltan costos reales y aprobación acreditada. |
| Análisis EVM | Predictivo | 🔴 | PV referencial disponible; EV y AC pendientes de conciliación. |
| Radiadores de información | Adaptativo | 🔴 | Faltan series históricas y evidencias auténticas del periodo evaluado. |
| Aceptación integral RF/RNF | Híbrido | 🟡 | Validaciones técnicas realizadas; aceptación formal pendiente. |
| Cierre administrativo | Híbrido | 🔴 | Acta, satisfacción y transferencia formal pendientes. |

La publicación B-08 comprende pruebas relacionadas con MRF-03/MRF-07 y RF-007/RF-008/RF-018. Sus resultados no acreditan por sí solos la aceptación integral de estos requisitos.

### 2.3. Interpretación del estado general

El proyecto presenta resultados favorables en las pruebas automatizadas, cobertura e integración de sus componentes.

Las principales restricciones corresponden a la ausencia de registros económicos completos, evidencias históricas de gestión ágil y formalización de la aceptación.

En consecuencia, se mantiene un estado general amarillo y se priorizan los componentes de cierre que presentan bloqueantes documentales.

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

**Fuentes:**

- [Presupuesto del proyecto](../02%20Planificacion/04_presupuesto_del_proyecto_v_1_0_0.md).
- [Reporte de Análisis de Valor Ganado — EVM](03%20Reporte%20de%20An%C3%A1lisis%20de%20Valor%20Ganado%20-%20EVM%20V_1_0_0.md).

### 3.2. Flujo Acumulado / Áreas Apiladas (Cumulative Flow Diagram)

El diagrama de flujo acumulado permite evaluar la evolución de los elementos de trabajo a través de los estados del tablero ágil.

Los estados de referencia propuestos para el análisis son:

| Estado | Descripción |
|---|---|
| Pendiente | Trabajo identificado y aún no iniciado. |
| En progreso | Trabajo actualmente en ejecución. |
| En revisión | Trabajo sujeto a revisión o validación. |
| Completado | Trabajo que cumple los criterios de finalización aplicables. |

**Figura 3. Flujo de trabajo de referencia**

```mermaid
flowchart LR
    A["Pendiente"] --> B["En progreso"]
    B --> C["En revision"]
    C --> D["Completado"]
    C -->|Requiere ajustes| B
```

El diagrama anterior representa el flujo conceptual propuesto y no constituye un CFD histórico.

Para construir el gráfico de áreas apiladas se requiere recuperar del tablero Jira:

- Identificador de cada elemento de trabajo.
- Fecha de creación.
- Historial de transiciones.
- Fecha de ingreso y salida de cada estado.
- Fecha de finalización.
- Cantidad diaria de elementos por estado.

| Indicador | Método de obtención | Estado |
|---|---|---|
| Trabajo en progreso (WIP) | Elementos iniciados y aún no completados. | Pendiente de registros históricos. |
| Throughput | Elementos completados por unidad de tiempo. | Pendiente de cálculo. |
| Cycle Time | Tiempo desde el inicio hasta la finalización. | Pendiente de cálculo. |
| Lead Time | Tiempo desde la creación hasta la finalización. | Pendiente de cálculo. |

**Interpretación:**

El incremento sostenido de elementos en progreso o revisión podría evidenciar acumulación de trabajo y posibles cuellos de botella.

Sin embargo, no se dispone de una serie histórica auténtica del proyecto correspondiente a 2026 que permita determinar estas tendencias.

Una captura estática de un tablero de 2024 no constituye evidencia suficiente para reconstruir el desempeño del proyecto actual.

**Acción correctiva propuesta:** obtener la exportación vigente de Jira, consolidar las transiciones por fecha y generar el gráfico de áreas apiladas correspondiente.

### 3.3. Relación Costo-Cronograma (SPI vs. CPI con tamaño CSI)

El gráfico de burbujas permite representar simultáneamente el desempeño del cronograma y del costo.

Se propone utilizar la siguiente configuración:

| Elemento gráfico | Indicador | Fórmula |
|---|---|---|
| Eje horizontal | SPI | EV / PV |
| Eje vertical | CPI | EV / AC |
| Tamaño de burbuja | CSI | SPI × CPI |
| Identificación | Periodo de seguimiento | Fecha de corte |
| Punto de referencia | Desempeño esperado | SPI = 1 y CPI = 1 |

La definición de CSI como producto de SPI y CPI constituye una convención metodológica propuesta, sujeta a validación con el criterio del docente.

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

El gráfico de burbujas definitivo requiere valores acreditados de EV y AC correspondientes a cada corte presupuestario.

No se generan burbujas ficticias ni se asignan índices iguales a cero o uno ante la ausencia de información.

**Acción correctiva propuesta:** completar el Reporte EVM, validar la definición del CSI y generar el gráfico utilizando los índices obtenidos.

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
| Total reportado | 442 | 0 | 0 | 100 % |

Las 250 pruebas backend corresponden a la misma suite ejecutada en Linux/Python 3.11.18 y Windows/Python 3.14.8.

Los 87 resultados E2E corresponden a 29 casos ejecutados en Chromium, Firefox y WebKit.

Los 14 casos B-08 están incluidos dentro de las pruebas backend y no se contabilizan nuevamente.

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

Se recomienda mantener las pruebas de regresión y los umbrales configurados durante el cierre técnico.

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
| Cobertura global | 85,2 % | Favorable |
| Cobertura de código nuevo | 87,0 % | Favorable |
| Quality Gate | Aprobado | 🟢 |
| Avisos de seguridad contextuales | 10 | 🟡 |
| Regiones enfocables pendientes | 2 | 🟡 |

**Interpretación:**

El Quality Gate aprobado representa un resultado favorable dentro de las condiciones configuradas en SonarQube.

Los avisos contextuales requieren revisión humana y no deben confundirse automáticamente con vulnerabilidades confirmadas.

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

## 4. Tablero de Indicadores Estratégicos del Producto

El proyecto contempla objetivos relacionados con la eficiencia logística y sostenibilidad de las operaciones de última milla.

| Indicador estratégico | Meta de referencia | Resultado acreditado en este tablero | Estado |
|---|---|---|---|
| Reducción de distancia recorrida | ≥15 % | Pendiente de consolidación comparativa. | ⚪ |
| Reducción de emisiones de CO₂ | ≥10 % | Pendiente de consolidación comparativa. | ⚪ |
| Cumplimiento de ventanas horarias | ≥90 % | Pendiente de consolidación comparativa. | ⚪ |
| Tiempo de generación de rutas | ≤45 segundos | Requiere vincular resultados de escenarios con sus evidencias. | ⚪ |
| Satisfacción de interesados | Según criterio aprobado | Encuesta pendiente. | 🔴 |

Las metas deberán contrastarse con el Acta de Constitución y los criterios de aceptación vigentes.

### 4.1. Indicadores de sostenibilidad

Para determinar la reducción de distancia se utiliza:

$$Reduccion_{distancia} = \frac{D_{base}-D_{optimizada}}{D_{base}} \times 100$$

Para determinar la reducción de emisiones:

$$Reduccion_{CO2} = \frac{CO2_{base}-CO2_{optimizado}}{CO2_{base}} \times 100$$

Para determinar el cumplimiento de ventanas horarias:

$$Cumplimiento = \frac{Entregas\ dentro\ del\ horario}{Entregas\ evaluadas} \times 100$$

Los resultados deben obtenerse mediante escenarios comparables y documentar sus condiciones, supuestos y factores de emisión.

Los resultados sintéticos no deben presentarse como ahorros operativos reales de la organización beneficiaria.

## 5. Acciones Derivadas del Tablero de Control

| ID | Indicador o componente | Acción propuesta | Responsable propuesto | Prioridad |
|---|---|---|---|---|
| TC-01 | EVM | Consolidar EV y AC por periodo. | Project Manager | Alta |
| TC-02 | Flujo acumulado | Obtener historial vigente de Jira. | Equipo del proyecto | Alta |
| TC-03 | SPI/CPI/CSI | Calcular índices y generar gráfico de burbujas. | Project Manager | Alta |
| TC-04 | Aceptación | Consolidar matriz RF/RNF. | Project Manager y equipo técnico | Alta |
| TC-05 | Seguridad | Revisar los diez avisos contextuales. | Equipo técnico | Media |
| TC-06 | Accesibilidad | Evaluar contraste residual y lector de pantalla. | Equipo frontend | Media |
| TC-07 | Rendimiento | Mantener pruebas y registrar escenarios comparables. | Equipo técnico | Media |
| TC-08 | Sostenibilidad | Consolidar indicadores de distancia y emisiones. | Equipo técnico | Alta |
| TC-09 | Satisfacción | Aplicar encuesta y registrar resultados. | Project Manager | Alta |
| TC-10 | Cierre | Formalizar aceptación y documentación final. | Equipo del proyecto | Alta |

Las acciones, responsables y prioridades deberán ser validados por el equipo antes de considerarse compromisos aprobados.

## 6. Trazabilidad de los Indicadores

| Documento relacionado | Información utilizada |
|---|---|
| [Reporte de Estado](01%20Reporte%20de%20Estado%20V_1_0_0.md) | Estado general, pruebas, riesgos y pendientes. |
| [Reporte de Variación](02%20Reporte%20de%20Variaci%C3%B3n%20V_1_0_0.md) | Comparación de metas, resultados y desviaciones. |
| [Reporte EVM](03%20Reporte%20de%20An%C3%A1lisis%20de%20Valor%20Ganado%20-%20EVM%20V_1_0_0.md) | BAC, PV e indicadores económicos. |
| [Radiadores de Información](05%20Radiadores%20de%20Informaci%C3%B3n%20V_1_0_0.md) | Evidencias de seguimiento adaptativo. |
| [Presupuesto del proyecto](../02%20Planificacion/04_presupuesto_del_proyecto_v_1_0_0.md) | Modelo presupuestario referencial. |

## 7. Conclusiones

El tablero de control híbrido integra indicadores de gestión predictiva y adaptativa para evaluar el desempeño del proyecto EcoLogística Junín.

Los resultados técnicos presentan un comportamiento favorable, con 442 resultados de pruebas aprobadas contabilizados por categoría, cobertura superior a los umbrales principales establecidos y un Quality Gate aprobado.

En la dimensión predictiva, se dispone de un BAC referencial de USD 134.400 y una distribución temporal del valor planificado. Sin embargo, los indicadores EV, AC, SPI, CPI y CSI permanecen pendientes de conciliación.

En la dimensión adaptativa, se requiere recuperar los registros históricos de Jira para completar el diagrama de flujo acumulado y acreditar el desempeño de los sprints.

El estado general del proyecto se mantiene en amarillo debido a los pendientes de aceptación integral, evidencias económicas y cierre administrativo.

La utilización de indicadores relevantes, verificables y orientados a decisiones permite aplicar el principio Less is More y facilita la priorización de las actividades pendientes durante la semana 16.

---

[Volver al README principal](../../README.md)
