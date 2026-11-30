[Volver al README principal](../../README.md)

# Reporte de Análisis de Valor Ganado - EVM (Earned Value Analysis Report)

- **Proyecto:** EcoLogística Junín — EcoLogística Huancayo.
- **Periodo reportado:** Evaluación final y cierre del proyecto — Semana 16.
- **Fecha de corte de evidencias técnicas:** 29/11/2026.
- **Fecha de corte presupuestario referencial:** 30/11/2026.
- **Presupuesto hasta la conclusión (BAC referencial):** USD 134.400,00.
- **Estado general:** Desempeño económico pendiente de conciliación.
- **Versión:** 1.1.0.

## 0. Resumen ejecutivo

El presente reporte tiene como finalidad evaluar el desempeño del proyecto EcoLogística Junín mediante la metodología de Gestión del Valor Ganado (Earned Value Management — EVM), integrando las dimensiones de alcance, cronograma y costos.

Para el análisis se utiliza el modelo presupuestario referencial establecido durante la planificación del proyecto, cuyo importe total asciende a USD 134.400, incluyendo una reserva de contingencia del 12 % sobre los costos base.

El presupuesto establece una distribución temporal del valor planificado (PV) que permite identificar el avance económico esperado en cada corte de seguimiento.

Sin embargo, la ausencia de registros consolidados de costos reales y de valorización del trabajo ejecutado impide determinar completamente los indicadores de desempeño económico.

| Indicador | Situación |
|---|---|
| BAC referencial | USD 134.400,00 |
| PV referencial al 30/11/2026 | USD 134.400,00 |
| Avance planificado al 30/11/2026 | 100 % |
| Valor ganado (EV) | Pendiente de valorización |
| Costo real (AC) | Pendiente de conciliación |
| Desempeño del cronograma | No determinado cuantitativamente |
| Desempeño del costo | No determinado cuantitativamente |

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

No se incorporan curvas de EV y AC debido a la ausencia de registros suficientes para sustentar dichos valores.

### 1.4. Indicadores de desempeño EVM

Para el ejercicio presupuestario se considera como corte anterior el 16/11/2026 y como corte actual el 30/11/2026.

Los resultados técnicos disponibles corresponden al 29/11/2026 y deberán conciliarse con el corte presupuestario antes de calcular los indicadores definitivos.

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

Los índices SPI y CPI son adimensionales. Cuando su denominador sea cero, el resultado se reportará como no definido.

La ausencia de información sobre EV o AC no implica que sus valores sean iguales a cero.

Los índices acumulados deben calcularse utilizando los valores acumulados correspondientes y no mediante la suma o promedio de índices de periodos individuales.

### 1.6. Procedimiento para determinar el valor ganado (EV)

El valor ganado deberá calcularse mediante la valorización del trabajo ejecutado y acreditado respecto al presupuesto asignado a cada paquete de trabajo.

$$EV = \sum_{i=1}^{n}(B_i \times P_i)$$

Donde:

- B representa el presupuesto asignado al paquete de trabajo.
- P representa la proporción de avance acreditado conforme a la regla de medición establecida.
- n representa la cantidad de paquetes de trabajo evaluados.

La valorización deberá considerar los criterios de aceptación, las evidencias de implementación y las reglas de reconocimiento del avance.

Los porcentajes de cobertura, las pruebas aprobadas y la cantidad de commits no deben utilizarse directamente como porcentajes de valor ganado.

### 1.7. Procedimiento para determinar el costo real (AC)

El costo real deberá consolidar los recursos económicos efectivamente incurridos durante la ejecución del proyecto.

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

No se dispone de una valorización acreditada del trabajo ejecutado que permita calcular el porcentaje ganado.

### 2.3. Porcentaje gastado

$$Porcentaje_{gastado} = \frac{AC}{BAC} \times 100$$

No se dispone de registros consolidados de costos reales que permitan determinar el porcentaje gastado.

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

El resultado definitivo depende de la valorización del trabajo ejecutado.

**Causa raíz:** se identificaron restricciones previas de infraestructura, actividades de validación operativa pendientes y ausencia de registros consolidados de aceptación y avance valorizado.

**Impacto:** no es posible cuantificar la desviación monetaria del cronograma ni determinar días de retraso mediante el indicador SV.

### 3.2. Índice de desempeño del cronograma (SPI)

$$SPI = \frac{EV}{PV}$$

Para el corte presupuestario referencial:

$$SPI = \frac{EV}{134400}$$

La determinación del índice requiere disponer del valor ganado acreditado.

El modelo presupuestario propone una alerta interna cuando el SPI sea inferior a 0,95.

### 3.3. Variación del costo (CV)

$$CV = EV - AC$$

**Causa raíz:** la ausencia de registros económicos consolidados impide determinar las desviaciones atribuibles a mano de obra, herramientas, infraestructura o materialización de riesgos.

**Impacto:** no se puede acreditar cuantitativamente ahorro, sobrecosto ni eficiencia económica.

### 3.4. Índice de desempeño del costo (CPI)

$$CPI = \frac{EV}{AC}$$

El índice requiere la valorización del trabajo ejecutado y el registro de costos reales correspondientes al mismo alcance y periodo.

El modelo presupuestario propone una alerta interna cuando el CPI sea inferior a 0,95.

### 3.5. Tolerancia presupuestaria referencial

El modelo establece una tolerancia propuesta de ±5 % respecto al BAC referencial.

$$Tolerancia = 134400 \times 0.05 = 6720$$

| Indicador | Importe (USD) |
|---|---:|
| BAC referencial | 134.400,00 |
| Tolerancia propuesta | 6.720,00 |
| Límite inferior | 127.680,00 |
| Límite superior | 141.120,00 |

Estos límites constituyen umbrales internos propuestos para el ejercicio académico y no acreditan aprobación institucional.

### 3.6. Acciones correctivas y preventivas

| ID | Acción propuesta | Responsable propuesto | Evidencia requerida |
|---|---|---|---|
| EVM-01 | Validar la línea base presupuestaria. | Project Manager | Presupuesto validado. |
| EVM-02 | Recuperar el desglose presupuestario por paquete de trabajo. | Project Manager | Matriz de paquetes y presupuesto. |
| EVM-03 | Consolidar el avance acreditado de cada paquete. | Equipo del proyecto | Matriz de avance y aceptación. |
| EVM-04 | Registrar horas efectivamente ejecutadas. | Equipo del proyecto | Registro de horas. |
| EVM-05 | Consolidar costos de herramientas e infraestructura. | Project Manager y equipo técnico | Registro de costos. |
| EVM-06 | Conciliar los cortes anterior y actual. | Project Manager | Historial de seguimiento. |
| EVM-07 | Calcular SV, CV, SPI y CPI. | Project Manager | Reporte EVM actualizado. |
| EVM-08 | Evaluar las proyecciones EAC. | Project Manager | Proyección económica justificada. |

## 4. Estimaciones a la Conclusión (EAC)

La estimación a la conclusión permite proyectar el costo total esperado del proyecto considerando el desempeño observado durante su ejecución.

### 4.1. Fórmula 1: continuidad del desempeño del costo

$$EAC_1 = \frac{BAC}{CPI}$$

Sustituyendo el BAC referencial:

$$EAC_1 = \frac{134400}{CPI}$$

**Interpretación:** esta fórmula considera que la eficiencia económica observada continuará durante el trabajo restante.

**Resultado:** pendiente de determinar el CPI.

### 4.2. Fórmula 2: desempeño combinado del costo y cronograma

$$EAC_2 = \frac{BAC}{CPI \times SPI}$$

Sustituyendo el BAC referencial:

$$EAC_2 = \frac{134400}{CPI \times SPI}$$

**Interpretación:** esta fórmula considera el efecto combinado de la eficiencia económica y del desempeño del cronograma sobre la proyección total.

**Resultado:** pendiente de determinar CPI y SPI.

### 4.3. Fórmula 3: costo real más proyección del trabajo restante

$$EAC_3 = AC + \frac{BAC-EV}{CPI \times SPI}$$

Sustituyendo el BAC referencial:

$$EAC_3 = AC + \frac{134400-EV}{CPI \times SPI}$$

**Interpretación:** esta fórmula conserva el costo efectivamente incurrido y proyecta el costo del trabajo restante considerando el desempeño combinado de costo y cronograma.

**Resultado:** pendiente de determinar AC, EV, CPI y SPI.

### 4.4. Comparación de estimaciones

| Estimación | Fórmula | Criterio de aplicación | Resultado |
|---|---|---|---|
| EAC 1 | BAC / CPI | Continuidad del desempeño económico. | No calculable |
| EAC 2 | BAC / (CPI × SPI) | Influencia combinada de costo y cronograma. | No calculable |
| EAC 3 | AC + [(BAC − EV) / (CPI × SPI)] | Costo incurrido más proyección del trabajo pendiente. | No calculable |

### 4.5. EAC seleccionado, justificación y explicación

Se propone evaluar prioritariamente la tercera fórmula EAC debido a que el proyecto presenta actividades pendientes de validación, aceptación y cierre.

Esta fórmula permite distinguir entre los costos ya incurridos y los recursos necesarios para completar el trabajo restante.

Sin embargo, su selección definitiva requiere comprobar que el desempeño combinado de costo y cronograma constituye una hipótesis razonable para estimar el trabajo pendiente.

La selección es metodológica y provisional. No constituye una proyección económica aprobada ni un resultado calculado.

## 5. Indicadores complementarios

### 5.1. Estimación hasta la conclusión (ETC)

$$ETC = EAC - AC$$

Representa el costo estimado necesario para completar el trabajo restante.

### 5.2. Variación a la conclusión (VAC)

$$VAC = BAC - EAC$$

Permite estimar la diferencia entre el presupuesto establecido y el costo proyectado al finalizar el proyecto.

### 5.3. Índice de desempeño del trabajo restante (TCPI)

$$TCPI = \frac{BAC-EV}{BAC-AC}$$

Representa la eficiencia económica necesaria para completar el trabajo restante dentro del BAC, siempre que exista presupuesto restante y el objetivo presupuestario sea aplicable.

Los indicadores complementarios deberán calcularse después de consolidar EV, AC y EAC.

## 6. Conclusiones

El análisis de valor ganado del proyecto EcoLogística Junín permite establecer un presupuesto referencial de USD 134.400 y una distribución temporal del valor planificado.

Para el último corte presupuestario se identifica un PV acumulado de USD 134.400, equivalente al 100 % del presupuesto referencial, mientras que el corte anterior presenta un PV acumulado de USD 112.000, equivalente al 83,33 %.

El incremento planificado del último periodo asciende a USD 22.400, equivalente al 16,67 % del BAC.

No obstante, la ausencia de registros de costos reales y de valorización del trabajo ejecutado impide calcular los indicadores SV, CV, SPI, CPI y las estimaciones monetarias EAC.

La prioridad durante la semana 16 consiste en recuperar y conciliar las fuentes de información necesarias para completar los indicadores, manteniendo la coherencia con el Reporte de Estado, el Reporte de Variación y los Tableros de Control Híbridos.

Los resultados técnicos favorables del producto no deben interpretarse automáticamente como evidencia de eficiencia económica o cumplimiento presupuestario.

---

[Volver al README principal](../../README.md)
