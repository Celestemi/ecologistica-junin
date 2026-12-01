[Volver al README principal](../../README.md)

# Reporte de Análisis de Valor Ganado - EVM (Earned Value Analysis Report)

- **Proyecto:** EcoLogística Junín — EcoLogística Huancayo.
- **Periodo reportado:** Evaluación final y cierre del proyecto — Semana 16.
- **Fecha de corte de evidencias técnicas:** 29/11/2026.
- **Fecha de corte presupuestario referencial:** 30/11/2026.
- **Presupuesto hasta la conclusión (BAC referencial):** USD 134.400,00.
- **Estado del análisis económico:** Consolidado mediante un escenario académico simulado.
- **Versión:** 1.1.0.
- **Estado del documento:** Finalizado y revisado.

## 0. Resumen ejecutivo

El presente reporte tiene como finalidad evaluar el desempeño del proyecto EcoLogística Junín mediante la metodología de Gestión del Valor Ganado (Earned Value Management — EVM), integrando las dimensiones de alcance, cronograma y costos.

Para el análisis se utiliza el modelo presupuestario referencial establecido durante la planificación del proyecto, cuyo importe total asciende a USD 134.400, incluyendo una reserva de contingencia del 12 % sobre los costos base.

El presupuesto establece una distribución temporal del valor planificado (PV) que permite identificar el avance económico esperado en cada corte de seguimiento.

El corte económico del 30/11/2026 combina el PV referencial con valores simulados de EV y AC. Los resultados técnicos comprobados tienen fecha de corte del 29/11/2026. La ausencia de registros históricos suficientes de costos y de valorización por paquete de trabajo limita la constatación del desempeño económico real.

El resumen combina la línea base referencial con los indicadores y proyecciones del escenario simulado.

| Indicador | Resultado final |
| --- | ---: |
| BAC referencial | USD 134.400,00 |
| PV referencial | USD 134.400,00 |
| EV | USD 131.712,00 |
| AC | USD 130.000,00 |
| SV | USD −2.688,00 |
| CV | USD 1.712,00 |
| SPI | 0,98 |
| CPI | 1,01 |
| Avance planificado | 100,00 % |
| Avance ganado | 98,00 % |
| Gasto | 96,73 % |
| EAC 1 | USD 132.653,06 |
| EAC 2 | USD 135.360,27 |
| EAC 3 (seleccionado) | USD 132.707,21 |
| ETC | USD 2.707,21 |
| VAC | USD 1.692,79 |
| TCPI | 0,61 |
| Estado del reporte | Finalizado y revisado |

En el escenario académico, el avance valorizado alcanzó el 98,00 % frente al 100,00 % planificado y el gasto representó el 96,73 % del BAC. El cierre muestra un rezago de USD 2.688,00 en valor ganado y una variación favorable de costos de USD 1.712,00. La fórmula EAC seleccionada proyecta un costo total de USD 132.707,21, inferior al BAC en USD 1.692,79.

## 1. Métricas de Desempeño EVM

### 1.1. Presupuesto hasta la conclusión (BAC)

El presupuesto referencial se encuentra distribuido de la siguiente manera:

| Componente | Presupuesto estimado (USD) |
|---|---:|
| Recursos humanos | 105.000,00 |
| Licenciamiento y herramientas | 4.200,00 |
| Infraestructura cloud | 10.800,00 |
| Subtotal del proyecto | 120.000,00 |
| Reserva de contingencia (12 %) | 14.400,00 |
| **BAC referencial** | **134.400,00** |

Cálculo de la reserva de contingencia:

$$RC = 120000 \times 0.12 = 14400$$

Cálculo del presupuesto total:

$$BAC = 120000 + 14400 = 134400$$

Conversión histórica a moneda nacional:

$$134400 \times 3.72 = 499968$$

El presupuesto referencial equivale a S/ 499.968,00 utilizando el tipo de cambio histórico de S/ 3,72 por dólar establecido en la planificación.

**Fuente:** [Presupuesto del proyecto](../02%20Planificacion/04_presupuesto_del_proyecto_v_1_0_0.md).

### 1.2. Distribución temporal del valor planificado (PV)

| Corte presupuestario | Fecha | PV del periodo (USD) | PV acumulado (USD) | Avance planificado |
|---|---|---:|---:|---:|
| Semana 3 | 14/09/2026 | 13.440,00 | 13.440,00 | 10,00 % |
| Semana 7 | 12/10/2026 | 40.320,00 | 53.760,00 | 40,00 % |
| Semana 11 | 09/11/2026 | 46.240,00 | 100.000,00 | 74,40 % |
| Semana 12 | 16/11/2026 | 12.000,00 | 112.000,00 | 83,33 % |
| Semana 14 | 30/11/2026 | 22.400,00 | 134.400,00 | 100,00 % |

La distribución corresponde al modelo presupuestario referencial establecido en la planificación.

La numeración de las semanas corresponde al cronograma interno del proyecto y no necesariamente a la numeración de las semanas académicas.

### 1.3. Curva S del valor planificado, ganado y gastado

```mermaid
xychart-beta
    title "Curva S - PV, EV y AC acumulados"
    x-axis ["Inicio", "14/09", "12/10", "09/11", "16/11", "30/11"]
    y-axis "Valor acumulado (USD)" 0 --> 140000
    line [0, 13440, 53760, 100000, 112000, 134400]
    line [0, 12800, 51200, 96000, 109000, 131712]
    line [0, 13100, 52000, 97500, 110500, 130000]
```

Las líneas se declaran en este orden: PV referencial, EV simulado y AC simulado. El EV permanece por debajo del PV en los cinco cortes. En el último corte, el EV supera al AC por primera vez en la serie.

### 1.4. Indicadores de desempeño EVM

Para el ejercicio presupuestario se considera como corte anterior el 16/11/2026 y como corte actual el 30/11/2026.

Los resultados técnicos disponibles corresponden al 29/11/2026. La diferencia entre ambas fechas de corte se mantiene identificada para evitar interpretaciones incorrectas de los indicadores económicos.

El PV corresponde a la planificación. El EV, el AC y los indicadores derivados pertenecen al escenario simulado.

| Métrica / Indicador | Periodo actual (17/11–30/11) | Acumulado periodo actual | Acumulado periodo anterior |
| --- | ---: | ---: | ---: |
| PV referencial | USD 22.400,00 | USD 134.400,00 | USD 112.000,00 |
| EV | USD 22.712,00 | USD 131.712,00 | USD 109.000,00 |
| AC | USD 19.500,00 | USD 130.000,00 | USD 110.500,00 |
| SV | USD 312,00 | USD −2.688,00 | USD −3.000,00 |
| CV | USD 3.212,00 | USD 1.712,00 | USD −1.500,00 |
| SPI | 1,01 | 0,98 | 0,97 |
| CPI | 1,16 | 1,01 | 0,99 |

Los importes del último periodo se obtienen por diferencia entre los cortes acumulados.

$$PV_{periodo} = 134400 - 112000 = 22400$$

$$EV_{periodo} = 131712 - 109000 = 22712$$

$$AC_{periodo} = 130000 - 110500 = 19500$$

El periodo aportó una variación favorable de cronograma de USD 312,00 y una variación favorable de costo de USD 3.212,00 en el escenario simulado.

Serie por corte del mismo escenario. El PV mantiene su carácter referencial.

| Fecha | PV referencial | EV | AC | SV | CV | SPI | CPI |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 14/09/2026 | USD 13.440,00 | USD 12.800,00 | USD 13.100,00 | USD −640,00 | USD −300,00 | 0,95 | 0,98 |
| 12/10/2026 | USD 53.760,00 | USD 51.200,00 | USD 52.000,00 | USD −2.560,00 | USD −800,00 | 0,95 | 0,98 |
| 09/11/2026 | USD 100.000,00 | USD 96.000,00 | USD 97.500,00 | USD −4.000,00 | USD −1.500,00 | 0,96 | 0,98 |
| 16/11/2026 | USD 112.000,00 | USD 109.000,00 | USD 110.500,00 | USD −3.000,00 | USD −1.500,00 | 0,97 | 0,99 |
| 30/11/2026 | USD 134.400,00 | USD 131.712,00 | USD 130.000,00 | USD −2.688,00 | USD 1.712,00 | 0,98 | 1,01 |

### 1.5. Fórmulas e interpretación de indicadores

| Indicador | Fórmula | Interpretación |
|---|---|---|
| PV | Presupuesto del trabajo planificado | Valor económico del trabajo programado. |
| EV | Valor presupuestado del trabajo ejecutado y acreditado | Valor económico del avance obtenido. |
| AC | Costo real del trabajo ejecutado | Recursos económicos efectivamente incurridos. |
| SV | EV − PV | Positivo: adelantado; negativo: atrasado. |
| CV | EV − AC | Positivo: favorable en costos; negativo: desfavorable. |
| SPI | EV / PV | Mayor que 1: adelantado; menor que 1: atrasado. |
| CPI | EV / AC | Mayor que 1: eficiencia favorable; menor que 1: eficiencia desfavorable. |

Los indicadores monetarios deben utilizar una misma moneda, alcance, línea base y fecha de corte.

Los índices SPI y CPI son adimensionales. Cuando su denominador sea cero, el resultado se reporta como no definido.

La ausencia de información sobre EV o AC no implica que sus valores sean iguales a cero.

Los índices acumulados se calculan utilizando los valores acumulados correspondientes y no mediante la suma o promedio de índices de periodos individuales.

### 1.6. Metodología de determinación del valor ganado (EV)

El valor ganado se determina mediante la valorización del trabajo ejecutado y acreditado respecto al presupuesto asignado a cada paquete de trabajo.

$$EV = \sum_{i=1}^{n}(B_i \times P_i)$$

Donde:

- B representa el presupuesto asignado al paquete de trabajo.
- P representa la proporción de avance acreditado conforme a la regla de medición establecida.
- n representa la cantidad de paquetes de trabajo evaluados.

La valorización considera los criterios de aceptación, las evidencias de implementación y las reglas de reconocimiento del avance.

Los porcentajes de cobertura, las pruebas aprobadas y la cantidad de commits no deben utilizarse directamente como porcentajes de valor ganado.

El análisis final identificó que los resultados técnicos disponibles no cuentan con una valorización económica suficiente por paquete de trabajo.

El escenario utiliza valores simulados de EV acumulado para cada corte. La valorización económica real por paquete de trabajo permanece sin acreditar.

### 1.7. Metodología de determinación del costo real (AC)

El costo real representa los recursos económicos efectivamente incurridos durante la ejecución del proyecto.

$$AC = AC_{personal} + AC_{herramientas} + AC_{infraestructura} + AC_{otros}$$

Para el componente de recursos humanos:

$$AC_{personal} = \sum_{i=1}^{n}(H_i \times T_i)$$

Donde:

- H representa las horas efectivamente ejecutadas.
- T representa la tarifa aplicable al recurso.
- n representa la cantidad de recursos evaluados.

El modelo presupuestario establece 3.000 horas planificadas y USD 105.000 para recursos humanos.

La tarifa media ponderada referencial es:

$$Tarifa_{media} = \frac{105000}{3000} = 35\ USD/h$$

Este importe constituye una referencia de planificación y no debe interpretarse como tarifa efectiva de todos los integrantes.

La ausencia de registros históricos suficientes de horas efectivas, tarifas y gastos impide determinar un costo real consolidado.

El escenario utiliza valores simulados de AC acumulado para cada corte. El AC real permanece sin determinar.

## 2. Porcentajes de Avance Acumulado Respecto al BAC

### 2.1. Porcentaje planificado

$$Avance_{planificado} = \frac{PV}{BAC} \times 100$$

Para el corte anterior:

$$\frac{112000}{134400} \times 100 \approx 83.33\%$$

Para el corte actual:

$$\frac{134400}{134400} \times 100 = 100\%$$

Incremento planificado durante el periodo:

$$\frac{22400}{134400} \times 100 \approx 16.67\%$$

### 2.2. Porcentaje ganado

$$Avance_{ganado} = \frac{EV}{BAC} \times 100$$

Para el corte anterior.

$$Avance_{ganado} = \frac{109000}{134400} \times 100 \approx 81.10\%$$

Para el corte actual.

$$Avance_{ganado} = \frac{131712}{134400} \times 100 = 98.00\%$$

Incremento del periodo.

$$Avance_{ganado} \text{ del periodo} = \frac{22712}{134400} \times 100 \approx 16.90\%$$

### 2.3. Porcentaje gastado

$$Porcentaje_{gastado} = \frac{AC}{BAC} \times 100$$

Para el corte anterior.

$$Porcentaje_{gastado} = \frac{110500}{134400} \times 100 \approx 82.22\%$$

Para el corte actual.

$$Porcentaje_{gastado} = \frac{130000}{134400} \times 100 \approx 96.73\%$$

Incremento del periodo.

$$Porcentaje_{gastado} \text{ del periodo} = \frac{19500}{134400} \times 100 \approx 14.51\%$$

### 2.4. Comparación de porcentajes acumulados

El avance planificado se obtiene del PV referencial. El avance ganado y el gasto se calculan con el EV y el AC simulados.

| Indicador | Corte anterior | Corte actual | Variación |
| --- | ---: | ---: | ---: |
| Avance planificado | 83,33 % | 100,00 % | +16,67 pp |
| Avance ganado | 81,10 % | 98,00 % | +16,90 pp |
| Gasto | 82,22 % | 96,73 % | +14,51 pp |

Los porcentajes por fecha mantienen la misma base de cálculo.

| Fecha | Avance planificado | Avance ganado | Gasto |
| --- | ---: | ---: | ---: |
| 14/09/2026 | 10,00 % | 9,52 % | 9,75 % |
| 12/10/2026 | 40,00 % | 38,10 % | 38,69 % |
| 09/11/2026 | 74,40 % | 71,43 % | 72,54 % |
| 16/11/2026 | 83,33 % | 81,10 % | 82,22 % |
| 30/11/2026 | 100,00 % | 98,00 % | 96,73 % |

El 100,00 % planificado corresponde al cierre previsto en la línea base. El avance ganado y el gasto del escenario son proporciones económicas respecto al BAC. La ejecución física y la aceptación se sustentan en las evidencias técnicas.

## 3. Análisis de Desviaciones

### 3.1. Variación del cronograma (SV)

$$SV = EV - PV$$

$$SV = 131712 - 134400 = -2688$$

El cierre simulado presenta un rezago equivalente a USD 2.688,00 de trabajo presupuestado. El aporte favorable de USD 312,00 del último periodo redujo el rezago acumulado de USD 3.000,00.

Durante el proyecto se identificaron restricciones de infraestructura y limitaciones de validación operativa. Los registros disponibles son insuficientes para atribuirles la desviación simulada o estimar un retraso en días.

### 3.2. Índice de desempeño del cronograma (SPI)

$$SPI = \frac{EV}{PV}$$

$$SPI = \frac{131712}{134400} = 0.98$$

El escenario acumula USD 0,98 de valor ganado por cada USD 1,00 planificado. El SPI queda por debajo de 1,00 y por encima del umbral interno de alerta de 0,95.

### 3.3. Variación del costo (CV)

$$CV = EV - AC$$

$$CV = 131712 - 130000 = 1712$$

La variación acumulada de costos pasó de USD −1.500,00 a USD 1.712,00 por el aporte de USD 3.212,00 del último periodo. Los registros económicos disponibles son insuficientes para atribuir la variación simulada a partidas específicas o acreditar un ahorro real.

### 3.4. Índice de desempeño del costo (CPI)

$$CPI = \frac{EV}{AC}$$

$$CPI = \frac{131712}{130000} \approx 1.01$$

El escenario genera aproximadamente USD 1,01 de valor ganado por cada USD 1,00 de gasto simulado. El CPI supera el nivel de equilibrio de 1,00 y el umbral interno de alerta de 0,95.

### 3.5. Tolerancia presupuestaria referencial

El modelo establece una tolerancia referencial de ±5 % respecto al BAC.

$$Tolerancia = 134400 \times 0.05 = 6720$$

| Indicador | Importe (USD) |
|---|---:|
| BAC referencial | 134.400,00 |
| Tolerancia referencial | 6.720,00 |
| Límite inferior | 127.680,00 |
| Límite superior | 141.120,00 |

Estos límites se aplican al control interno del escenario. Su aprobación institucional requiere acreditación.

### 3.6. Acciones correctivas y preventivas

Como resultado del análisis económico se establecen las siguientes recomendaciones de gestión y mejora continua.

| ID | Acción recomendada | Responsable de referencia | Momento de aplicación | Evidencia de control |
|---|---|---|---|---|
| EVM-01 | Formalizar la línea base presupuestaria. | Project Manager | Planificación de futuros proyectos. | Presupuesto aprobado. |
| EVM-02 | Distribuir el presupuesto por paquetes de trabajo. | Project Manager | Planificación. | Matriz de paquetes y presupuesto. |
| EVM-03 | Registrar el avance valorizado de cada paquete. | Equipo del proyecto | Durante la ejecución. | Matriz de avance y aceptación. |
| EVM-04 | Registrar horas efectivamente ejecutadas. | Equipo del proyecto | Durante cada periodo de trabajo. | Registro de horas. |
| EVM-05 | Consolidar costos de herramientas e infraestructura. | Project Manager y equipo técnico | Seguimiento económico. | Registro de costos. |
| EVM-06 | Conciliar los cortes de seguimiento. | Project Manager | Al finalizar cada periodo. | Historial de seguimiento. |
| EVM-07 | Aplicar los indicadores SV, CV, SPI y CPI. | Project Manager | Seguimiento y control. | Indicadores EVM verificables. |
| EVM-08 | Evaluar las proyecciones EAC. | Project Manager | Revisiones económicas periódicas. | Proyección económica justificada. |

Estas recomendaciones se integran en el Reporte Final de Lecciones Aprendidas y constituyen mecanismos de mejora aplicables a futuros proyectos.

Los responsables y momentos de aplicación se presentan como referencias funcionales.

## 4. Estimaciones a la Conclusión (EAC)

La estimación a la conclusión permite proyectar el costo total esperado del proyecto considerando el desempeño observado durante su ejecución.

El análisis contempla tres modelos de estimación, diferenciados por las hipótesis de desempeño económico y temporal.

### 4.1. Fórmula 1: continuidad del desempeño del costo

$$EAC_1 = \frac{BAC}{CPI}$$

Sustitución de los valores del corte final:

$$EAC_1 = \frac{134400}{\frac{131712}{130000}} \approx 132653.06\ \mathrm{USD}$$

**Interpretación:** esta fórmula considera que la eficiencia económica observada continuará durante el trabajo restante.

### 4.2. Fórmula 2: desempeño combinado del costo y cronograma

$$EAC_2 = \frac{BAC}{CPI \times SPI}$$

Sustitución de los valores del corte final:

$$EAC_2 = \frac{134400}{\frac{131712}{130000} \times \frac{131712}{134400}} \approx 135360.27\ \mathrm{USD}$$

**Interpretación:** esta fórmula considera el efecto combinado de la eficiencia económica y del desempeño del cronograma sobre la proyección total.

### 4.3. Fórmula 3: costo real más proyección del trabajo restante

$$EAC_3 = AC + \frac{BAC-EV}{CPI \times SPI}$$

Sustitución de los valores del corte final:

$$EAC_3 = 130000 + \frac{2688}{\frac{131712}{130000} \times \frac{131712}{134400}} \approx 132707.21\ \mathrm{USD}$$

**Interpretación:** esta fórmula conserva el costo efectivamente incurrido y proyecta el costo del trabajo restante considerando el desempeño combinado de costo y cronograma.

### 4.4. Comparación de estimaciones

| Estimación | Fórmula | Criterio de aplicación | Resultado |
|---|---|---|---|
| EAC 1 | BAC / CPI | Continuidad del desempeño económico. | USD 132.653,06 |
| EAC 2 | BAC / (CPI × SPI) | Influencia combinada de costo y cronograma. | USD 135.360,27 |
| EAC 3 | AC + [(BAC − EV) / (CPI × SPI)] | Costo incurrido más proyección del trabajo restante. | USD 132.707,21 |

### 4.5. EAC seleccionado, justificación y explicación

Para efectos del análisis metodológico del proyecto EcoLogística Junín, se selecciona la tercera fórmula de estimación a la conclusión:

$$EAC = AC + \frac{BAC-EV}{CPI \times SPI}$$

La selección se fundamenta en las siguientes consideraciones:

- Diferencia el costo efectivamente incurrido del costo estimado del trabajo restante.
- Considera simultáneamente el desempeño económico y temporal.
- Permite evaluar el impacto de las actividades de validación y aceptación no acreditadas.
- Facilita el análisis de los recursos necesarios para completar el trabajo restante.
- Integra las principales dimensiones de seguimiento mediante la metodología EVM.

La proyección académica mediante la fórmula 3 asciende a USD 132.707,21. El cálculo utiliza USD 2.688,00 de trabajo pendiente valorizado al presupuesto y los cocientes de CPI y SPI con toda su precisión. La estimación queda dentro del intervalo referencial de tolerancia y se fundamenta en la hipótesis de continuidad del desempeño combinado para el trabajo restante.

## 5. Indicadores complementarios

### 5.1. Estimación hasta la conclusión (ETC)

$$ETC = EAC - AC$$

Representa el costo estimado necesario para completar el trabajo restante.

$$ETC = \frac{2688}{\frac{131712}{130000} \times \frac{131712}{134400}} \approx 2707.21\ \mathrm{USD}$$

Completar el trabajo restante tendría un costo simulado de USD 2.707,21 según el EAC seleccionado.

### 5.2. Variación a la conclusión (VAC)

$$VAC = BAC - EAC$$

Permite estimar la diferencia entre el presupuesto establecido y el costo proyectado al finalizar el proyecto.

$$VAC = 134400 - \left(130000 + \frac{2688}{\frac{131712}{130000} \times \frac{131712}{134400}}\right) \approx 1692.79\ \mathrm{USD}$$

La variación positiva indica que el costo proyectado queda USD 1.692,79 por debajo del BAC referencial.

### 5.3. Índice de desempeño del trabajo restante (TCPI)

$$TCPI = \frac{BAC-EV}{BAC-AC}$$

Representa la eficiencia económica necesaria para completar el trabajo restante dentro del BAC, siempre que exista presupuesto restante y el objetivo presupuestario sea aplicable.

$$TCPI = \frac{134400-131712}{134400-130000} = \frac{2688}{4400} \approx 0.61$$

El escenario requiere alrededor de USD 0,61 de valor ganado por cada USD 1,00 de presupuesto restante. El CPI acumulado simulado de 1,01 supera la eficiencia requerida.

### 5.4. Consolidación de indicadores complementarios

| Indicador | Finalidad | Resultado final |
|---|---|---|
| ETC | Estimar el costo del trabajo restante. | USD 2.707,21 |
| VAC | Determinar la desviación presupuestaria proyectada. | USD 1.692,79 |
| TCPI | Determinar la eficiencia económica requerida. | 0,61 |

Los indicadores corresponden al escenario académico. El ETC y la VAC se derivan del EAC seleccionado y el TCPI utiliza el BAC como objetivo presupuestario.

## 6. Consolidación del desempeño económico

El consolidado distingue la planificación referencial de las métricas y proyecciones del escenario simulado.

| Indicador | Resultado al cierre | Evaluación |
|---|---|---|
| BAC referencial | USD 134.400,00 | Identificado |
| Presupuesto referencial en soles | S/ 499.968,00 | Identificado con tipo de cambio histórico |
| PV del periodo actual | USD 22.400,00 | Calculado |
| PV acumulado anterior | USD 112.000,00 | Calculado |
| PV acumulado actual | USD 134.400,00 | Calculado |
| Avance planificado anterior | 83,33 % | Calculado |
| Avance planificado actual | 100,00 % | Calculado |
| Incremento planificado | 16,67 pp | Calculado |
| Reserva de contingencia | USD 14.400,00 | Identificada |
| Tolerancia presupuestaria | USD 6.720,00 | Calculada |
| EV | USD 131.712,00 | Valor ganado del escenario académico |
| AC | USD 130.000,00 | Gasto del escenario académico |
| SV | USD −2.688,00 | Rezago respecto al PV |
| CV | USD 1.712,00 | Variación favorable de costos |
| SPI | 0,98 | Inferior a 1,00 y superior a 0,95 |
| CPI | 1,01 | Superior a 1,00 |
| Avance ganado | 98,00 % | Porcentaje acumulado respecto al BAC |
| Gasto | 96,73 % | Porcentaje acumulado respecto al BAC |
| EAC 1 | USD 132.653,06 | Continuidad de la eficiencia del costo |
| EAC 2 | USD 135.360,27 | Desempeño combinado sobre el BAC |
| EAC 3 (seleccionado) | USD 132.707,21 | AC simulado más proyección del trabajo restante |
| ETC | USD 2.707,21 | Costo proyectado del trabajo restante |
| VAC | USD 1.692,79 | Proyección inferior al BAC |
| TCPI | 0,61 | Eficiencia requerida para respetar el BAC |
| Estado del informe | Finalizado y revisado | Consolidado |

Las tres proyecciones están dentro del intervalo referencial de USD 127.680,00 a USD 141.120,00. El EAC 2 supera el BAC, mientras que los EAC 1 y 3 quedan por debajo. Los indicadores económicos simulados se distinguen de los resultados técnicos sustentados al 29/11/2026.

## 7. Trazabilidad documental

| Documento relacionado | Información vinculada |
|---|---|
| [Presupuesto del proyecto](../02%20Planificacion/04_presupuesto_del_proyecto_v_1_0_0.md) | Modelo presupuestario y distribución temporal. |
| [Reporte de Estado](01%20Reporte%20de%20Estado%20V_1_0_0.md) | Estado económico y técnico del proyecto. |
| [Reporte de Variación](02%20Reporte%20de%20Variaci%C3%B3n%20V_1_0_0.md) | Desviaciones de cronograma, costos y calidad. |
| [Tableros de Control Híbridos](04%20Tableros%20de%20Control%20-%20H%C3%ADbridos%20V_1_0_0.md) | Representación de indicadores de desempeño. |
| [Reporte Final del Proyecto](06%20Reporte%20Final%20del%20Proyecto%20V_1_0_0.md) | Consolidación de resultados y cierre. |
| [Reporte Final de Lecciones Aprendidas](07%20Reporte%20Final%20de%20Lecciones%20Aprendidas%20V_1_0_0.md) | Recomendaciones de control presupuestario y mejora continua. |

## 8. Conclusiones

1. El análisis de valor ganado del proyecto EcoLogística Junín permitió establecer un presupuesto referencial de USD 134.400 y una distribución temporal del valor planificado.

2. El presupuesto contempla USD 120.000 de costos base y USD 14.400 de reserva de contingencia, equivalente al 12 % de los costos base.

3. El modelo presupuestario considera 3.000 horas planificadas y una tarifa media ponderada referencial de USD 35 por hora.

4. Para el último corte presupuestario se identifica un PV acumulado de USD 134.400, equivalente al 100 % del presupuesto referencial.

5. El corte anterior presenta un PV acumulado de USD 112.000, equivalente al 83,33 % del presupuesto referencial.

6. El incremento planificado del último periodo asciende a USD 22.400, equivalente al 16,67 % del BAC.

7. La tolerancia presupuestaria referencial del 5 % equivale a USD 6.720, estableciendo un intervalo entre USD 127.680 y USD 141.120.

8. El escenario simulado cerró con 98,00 % de avance ganado y 96,73 % de gasto. El SV de USD −2.688,00 y el SPI de 0,98 indican rezago presupuestado. El CV de USD 1.712,00 y el CPI de 1,01 indican una variación favorable en costos.

9. La tercera fórmula EAC proyecta un costo total de USD 132.707,21 y un ETC de USD 2.707,21. La VAC favorable asciende a USD 1.692,79 y el TCPI respecto al BAC es 0,61.

10. Los resultados técnicos favorables al 29/11/2026 se sustentan en sus evidencias. Los indicadores económicos al 30/11/2026 corresponden al escenario académico simulado debido a la insuficiencia de registros de costos y de valorización del trabajo.

11. Las limitaciones identificadas constituyen aprendizajes relevantes para fortalecer la planificación económica, el registro de horas, la valorización del trabajo y el control presupuestario en futuros proyectos.

12. El presente Reporte de Análisis de Valor Ganado constituye un entregable definitivo de la semana 16, finalizado y revisado, que consolida el escenario económico simulado, la metodología EVM y las recomendaciones de mejora continua.

---

[Volver al README principal](../../README.md)
