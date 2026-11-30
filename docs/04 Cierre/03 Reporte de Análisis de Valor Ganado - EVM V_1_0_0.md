[Volver al README principal](../../README.md)

# Reporte de Análisis de Valor Ganado - EVM (Earned Value Analysis Report)

- **Proyecto:** EcoLogística Junín — EcoLogística Huancayo.
- **Periodo reportado:** Evaluación final y cierre del proyecto — Semana 16.
- **Fecha de corte de evidencias técnicas:** 29/11/2026.
- **Fecha de corte presupuestario referencial:** 30/11/2026.
- **Presupuesto hasta la conclusión (BAC referencial):** USD 134.400,00.
- **Estado del análisis económico:** Consolidado conforme a las evidencias disponibles.
- **Versión:** 1.1.0.
- **Estado del documento:** Finalizado y revisado.

## 0. Resumen ejecutivo

El presente reporte tiene como finalidad evaluar el desempeño del proyecto EcoLogística Junín mediante la metodología de Gestión del Valor Ganado (Earned Value Management — EVM), integrando las dimensiones de alcance, cronograma y costos.

Para el análisis se utiliza el modelo presupuestario referencial establecido durante la planificación del proyecto, cuyo importe total asciende a USD 134.400, incluyendo una reserva de contingencia del 12 % sobre los costos base.

El presupuesto establece una distribución temporal del valor planificado (PV) que permite identificar el avance económico esperado en cada corte de seguimiento.

El análisis final consolida los indicadores presupuestarios disponibles, las fórmulas de evaluación del desempeño, las estimaciones a la conclusión y las limitaciones identificadas durante la ejecución del proyecto.

La ausencia de registros históricos suficientes de costos reales y de valorización del trabajo ejecutado constituye una limitación para la determinación cuantitativa de determinados indicadores económicos.

| Indicador | Resultado final |
|---|---|
| BAC referencial | USD 134.400,00 |
| PV referencial al 30/11/2026 | USD 134.400,00 |
| Avance planificado al 30/11/2026 | 100 % |
| Valor ganado (EV) | Sin valorización económica acreditada |
| Costo real (AC) | Sin registros económicos suficientes |
| Desempeño del cronograma | No determinado cuantitativamente |
| Desempeño del costo | No determinado cuantitativamente |
| Estado del reporte | Finalizado y revisado |

El modelo presupuestario se utiliza exclusivamente como referencia para el ejercicio académico y no constituye evidencia de aprobación institucional ni de ejecución efectiva de los gastos.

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

### 1.3. Curva S del valor planificado

```mermaid
xychart-beta
    title "Curva S - Valor planificado acumulado"
    x-axis ["Inicio", "14/09", "12/10", "09/11", "16/11", "30/11"]
    y-axis "Presupuesto acumulado (USD)" 0 --> 140000
    line [0, 13440, 53760, 100000, 112000, 134400]
```

La curva representa el crecimiento acumulado del presupuesto planificado hasta alcanzar el BAC referencial.

No se incorporan curvas de EV y AC debido a la ausencia de registros históricos suficientes para sustentar dichos valores.

Esta limitación forma parte de los resultados del análisis final.

### 1.4. Indicadores de desempeño EVM

Para el ejercicio presupuestario se considera como corte anterior el 16/11/2026 y como corte actual el 30/11/2026.

Los resultados técnicos disponibles corresponden al 29/11/2026. La diferencia entre ambas fechas de corte se mantiene identificada para evitar interpretaciones incorrectas de los indicadores económicos.

| Métrica / Indicador | Periodo actual (17/11–30/11) | Acumulado periodo actual | Acumulado periodo anterior |
|---|---:|---:|---:|
| Valor Planificado (PV) referencial | USD 22.400,00 | USD 134.400,00 | USD 112.000,00 |
| Valor Ganado (EV) | No disponible | No disponible | No disponible |
| Costo Real (AC) | No disponible | No disponible | No disponible |
| Variación del Cronograma (SV) | No calculable | No calculable | No calculable |
| Variación del Costo (CV) | No calculable | No calculable | No calculable |
| Índice de Desempeño del Cronograma (SPI) | No calculable | No calculable | No calculable |
| Índice de Desempeño del Costo (CPI) | No calculable | No calculable | No calculable |

El valor planificado del periodo se obtiene mediante:

$$PV_{periodo} = PV_{actual} - PV_{anterior}$$

$$PV_{periodo} = 134400 - 112000 = 22400$$

Por tanto, el presupuesto planificado para el último periodo asciende a USD 22.400,00.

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

Por consiguiente, el EV se reporta como no determinado, evitando asignar valores monetarios sin sustento.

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

El AC se reporta como no disponible dentro del análisis económico final.

## 2. Porcentajes de Avance Acumulado Respecto al BAC

### 2.1. Porcentaje planificado

$$Avance_{planificado} = \frac{PV}{BAC} \times 100$$

Para el corte anterior:

$$\frac{112000}{134400} \times 100 = 83.33\%$$

Para el corte actual:

$$\frac{134400}{134400} \times 100 = 100\%$$

Incremento planificado durante el periodo:

$$\frac{22400}{134400} \times 100 = 16.67\%$$

### 2.2. Porcentaje ganado

$$Avance_{ganado} = \frac{EV}{BAC} \times 100$$

La valorización económica del trabajo ejecutado no se encuentra acreditada mediante registros suficientes.

Por tanto, el porcentaje ganado se reporta como no determinado.

### 2.3. Porcentaje gastado

$$Porcentaje_{gastado} = \frac{AC}{BAC} \times 100$$

La ausencia de registros consolidados de costos reales impide determinar el porcentaje gastado.

### 2.4. Comparación de porcentajes acumulados

| Indicador | Corte anterior | Corte actual | Variación |
|---|---:|---:|---:|
| Porcentaje planificado referencial | 83,33 % | 100,00 % | +16,67 pp |
| Porcentaje ganado | No disponible | No disponible | No determinada |
| Porcentaje gastado | No disponible | No disponible | No determinada |

El porcentaje planificado del 100 % representa el cierre previsto del modelo presupuestario y no acredita que el proyecto haya alcanzado el 100 % de ejecución física o aceptación.

El porcentaje gastado tampoco constituye una medida directa del avance físico.

## 3. Análisis de Desviaciones

### 3.1. Variación del cronograma (SV)

$$SV = EV - PV$$

Para el corte presupuestario referencial:

$$SV = EV - 134400$$

**Resultado del análisis:** no calculable debido a la ausencia de una valorización económica acreditada del trabajo ejecutado.

**Causa raíz:** se identificaron restricciones previas de infraestructura, limitaciones de validación operativa y ausencia de registros históricos consolidados de aceptación y avance valorizado.

**Impacto:** no es posible cuantificar la desviación monetaria del cronograma ni determinar días de retraso mediante el indicador SV.

### 3.2. Índice de desempeño del cronograma (SPI)

$$SPI = \frac{EV}{PV}$$

Para el corte presupuestario referencial:

$$SPI = \frac{EV}{134400}$$

**Resultado del análisis:** no determinado cuantitativamente.

El modelo presupuestario establece como referencia una alerta interna cuando el SPI sea inferior a 0,95.

La ausencia de un valor ganado acreditado impide evaluar el desempeño respecto a dicho umbral.

### 3.3. Variación del costo (CV)

$$CV = EV - AC$$

**Resultado del análisis:** no calculable.

**Causa raíz:** la ausencia de registros económicos consolidados impide determinar las desviaciones atribuibles a mano de obra, herramientas, infraestructura o materialización de riesgos.

**Impacto:** no se puede acreditar cuantitativamente ahorro, sobrecosto ni eficiencia económica.

### 3.4. Índice de desempeño del costo (CPI)

$$CPI = \frac{EV}{AC}$$

**Resultado del análisis:** no determinado cuantitativamente.

El índice requiere la valorización del trabajo ejecutado y el registro de costos reales correspondientes al mismo alcance y periodo.

El modelo presupuestario establece como referencia una alerta interna cuando el CPI sea inferior a 0,95.

### 3.5. Tolerancia presupuestaria referencial

El modelo establece una tolerancia referencial de ±5 % respecto al BAC.

$$Tolerancia = 134400 \times 0.05 = 6720$$

| Indicador | Importe (USD) |
|---|---:|
| BAC referencial | 134.400,00 |
| Tolerancia referencial | 6.720,00 |
| Límite inferior | 127.680,00 |
| Límite superior | 141.120,00 |

Estos límites constituyen umbrales internos del ejercicio académico y no acreditan aprobación institucional.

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

Sustituyendo el BAC referencial:

$$EAC_1 = \frac{134400}{CPI}$$

**Interpretación:** esta fórmula considera que la eficiencia económica observada continuará durante el trabajo restante.

**Resultado del análisis:** no calculable debido a la ausencia de un CPI acreditado.

### 4.2. Fórmula 2: desempeño combinado del costo y cronograma

$$EAC_2 = \frac{BAC}{CPI \times SPI}$$

Sustituyendo el BAC referencial:

$$EAC_2 = \frac{134400}{CPI \times SPI}$$

**Interpretación:** esta fórmula considera el efecto combinado de la eficiencia económica y del desempeño del cronograma sobre la proyección total.

**Resultado del análisis:** no calculable debido a la ausencia de indicadores CPI y SPI acreditados.

### 4.3. Fórmula 3: costo real más proyección del trabajo restante

$$EAC_3 = AC + \frac{BAC-EV}{CPI \times SPI}$$

Sustituyendo el BAC referencial:

$$EAC_3 = AC + \frac{134400-EV}{CPI \times SPI}$$

**Interpretación:** esta fórmula conserva el costo efectivamente incurrido y proyecta el costo del trabajo restante considerando el desempeño combinado de costo y cronograma.

**Resultado del análisis:** no calculable debido a la ausencia de valores acreditados de AC, EV, CPI y SPI.

### 4.4. Comparación de estimaciones

| Estimación | Fórmula | Criterio de aplicación | Resultado |
|---|---|---|---|
| EAC 1 | BAC / CPI | Continuidad del desempeño económico. | No calculable |
| EAC 2 | BAC / (CPI × SPI) | Influencia combinada de costo y cronograma. | No calculable |
| EAC 3 | AC + [(BAC − EV) / (CPI × SPI)] | Costo incurrido más proyección del trabajo restante. | No calculable |

### 4.5. EAC seleccionado, justificación y explicación

Para efectos del análisis metodológico del proyecto EcoLogística Junín, se selecciona la tercera fórmula de estimación a la conclusión:

$$EAC = AC + \frac{BAC-EV}{CPI \times SPI}$$

La selección se fundamenta en las siguientes consideraciones:

- Diferencia el costo efectivamente incurrido del costo estimado del trabajo restante.
- Considera simultáneamente el desempeño económico y temporal.
- Permite evaluar el impacto de las actividades de validación y aceptación no acreditadas.
- Facilita el análisis de los recursos necesarios para completar el trabajo restante.
- Integra las principales dimensiones de seguimiento mediante la metodología EVM.

La fórmula seleccionada constituye el modelo metodológico de referencia del presente informe.

Su aplicación numérica requiere información acreditada de costos reales, valor ganado y desempeño histórico, además de comprobar que la influencia combinada del costo y cronograma representa una hipótesis razonable.

En consecuencia, la selección metodológica se encuentra definida, mientras que la proyección monetaria se reporta como no calculable con las evidencias disponibles.

Esta selección no constituye una proyección económica aprobada.

## 5. Indicadores complementarios

### 5.1. Estimación hasta la conclusión (ETC)

$$ETC = EAC - AC$$

Representa el costo estimado necesario para completar el trabajo restante.

**Resultado:** no calculable con los registros disponibles.

### 5.2. Variación a la conclusión (VAC)

$$VAC = BAC - EAC$$

Permite estimar la diferencia entre el presupuesto establecido y el costo proyectado al finalizar el proyecto.

Para el BAC referencial:

$$VAC = 134400 - EAC$$

**Resultado:** no calculable con los registros disponibles.

### 5.3. Índice de desempeño del trabajo restante (TCPI)

$$TCPI = \frac{BAC-EV}{BAC-AC}$$

Representa la eficiencia económica necesaria para completar el trabajo restante dentro del BAC, siempre que exista presupuesto restante y el objetivo presupuestario sea aplicable.

**Resultado:** no calculable con los registros disponibles.

### 5.4. Consolidación de indicadores complementarios

| Indicador | Finalidad | Resultado final |
|---|---|---|
| ETC | Estimar el costo del trabajo restante. | No calculable |
| VAC | Determinar la desviación presupuestaria proyectada. | No calculable |
| TCPI | Determinar la eficiencia económica requerida. | No calculable |

Las limitaciones de estos indicadores se encuentran documentadas como parte del análisis económico final.

## 6. Consolidación del desempeño económico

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
| EV | No disponible | Limitación documentada |
| AC | No disponible | Limitación documentada |
| SV | No calculable | Limitación documentada |
| CV | No calculable | Limitación documentada |
| SPI | No calculable | Limitación documentada |
| CPI | No calculable | Limitación documentada |
| Modelo EAC | Fórmula 3 | Selección metodológica definida |
| EAC monetario | No calculable | Limitación documentada |
| ETC | No calculable | Limitación documentada |
| VAC | No calculable | Limitación documentada |
| TCPI | No calculable | Limitación documentada |
| Estado del informe | Finalizado y revisado | Consolidado |

El reporte presenta los resultados presupuestarios calculables, la metodología de análisis y las limitaciones económicas identificadas durante el cierre.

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

8. La ausencia de registros históricos suficientes de costos reales y de valorización económica del trabajo ejecutado impide calcular cuantitativamente los indicadores SV, CV, SPI y CPI.

9. Se seleccionó metodológicamente la tercera fórmula EAC por su capacidad para diferenciar los costos incurridos y proyectar el trabajo restante considerando el desempeño combinado del costo y cronograma.

10. Los resultados técnicos favorables del producto no constituyen automáticamente evidencia de eficiencia económica, cumplimiento presupuestario o valor ganado.

11. Las limitaciones identificadas constituyen aprendizajes relevantes para fortalecer la planificación económica, el registro de horas, la valorización del trabajo y el control presupuestario en futuros proyectos.

12. El presente Reporte de Análisis de Valor Ganado constituye un entregable definitivo de la semana 16, finalizado y revisado, que consolida los resultados económicos disponibles, la metodología EVM y las recomendaciones de mejora continua.

---

[Volver al README principal](../../README.md)
