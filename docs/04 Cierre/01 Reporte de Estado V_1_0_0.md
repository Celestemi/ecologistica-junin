[Volver al README principal](../../README.md)

# Reporte de Estado del Proyecto (Status Report)

- **Proyecto:** EcoLogística Junín — EcoLogística Huancayo.
- **Fecha de corte técnico:** 29/11/2026.
- **Fecha de corte del escenario económico simulado:** 30/11/2026.
- **Periodo:** Evaluación final y cierre del proyecto — Semana 16.
- **Versión:** 1.1.1.
- **Estado del documento:** Finalizado y revisado.

## 0. Resumen ejecutivo

El proyecto EcoLogística Junín tiene como finalidad optimizar las operaciones logísticas de última milla mediante una plataforma tecnológica que permita gestionar pedidos, flotas, rutas, entregas e indicadores de sostenibilidad en Huancayo, El Tambo y Chilca.

Al cierre del periodo evaluado, el proyecto presenta resultados favorables en la implementación y validación técnica de sus principales funcionalidades. Las pruebas automatizadas evidencian estabilidad funcional, integración entre frontend y backend y resultados favorables en los indicadores de calidad del software.

La documentación de gestión correspondiente a la semana 16 se encuentra finalizada y revisada, consolidando los resultados técnicos, económicos y administrativos disponibles.

Las limitaciones relacionadas con la aceptación integral de los requisitos, la conciliación económica y la validación operativa de campo se encuentran identificadas y documentadas.

Al 30/11/2026, el escenario EVM simulado presenta un avance ganado de 98,00 % frente al 100,00 % planificado y un consumo presupuestario simulado de 96,73 %. El costo proyectado a la conclusión es USD 132.707,21, con una variación favorable de USD 1.692,79 respecto al BAC referencial.

| Dimensión | Estado | Justificación |
|---|---|---|
| Alcance | 🟡 Amarillo | Funcionalidades verificadas técnicamente; aceptación integral no acreditada. |
| Cronograma | 🟡 Amarillo | SPI simulado de 0,98, inferior a 1,00 y por encima del umbral de alerta de 0,95. El atraso en días sigue sin cuantificarse. |
| Costos | 🟢 Verde (escenario simulado) / ⚪ Gris (desempeño real) | CPI simulado de 1,01 y EAC dentro de la tolerancia de ±5 % del BAC. La acreditación del desempeño real requiere registros económicos consolidados. |
| Calidad | 🟢 Verde | Resultados favorables en pruebas automatizadas y análisis estático. |
| Riesgos | 🟡 Amarillo | Riesgos residuales identificados y documentados. |
| Documentación de cierre | 🟢 Verde | Informes de gestión finalizados y revisados. |
| Cierre administrativo | 🟡 Amarillo | Aceptación formal no acreditada. |


**Estado general del proyecto:** Amarillo — desempeño técnico favorable y documentación finalizada, con limitaciones de aceptación formal, conciliación económica y validación operativa.

## 1. Información de Alcance

### 1.1. Logros completados

Durante el periodo evaluado se verificaron las siguientes funcionalidades:

- Gestión de flotas y vehículos.
- Registro y administración de pedidos.
- Optimización de rutas de distribución.
- Gestión de entregas y seguimiento.
- Generación de reportes e indicadores.
- Administración de usuarios y permisos.
- Integración del frontend con la API y PostgreSQL/PostGIS.
- Validación del ámbito distrital referencial.
- Tratamiento de pedidos antiguos fuera del área de operación.
- Importación de pedidos por lote.
- Gestión de cola offline y recuperación de sesión.
- Persistencia de información después de reinicios.

La implementación técnica de estas funcionalidades constituye un resultado favorable respecto al alcance establecido.

Los resultados de verificación se encuentran documentados. La aceptación integral de los requisitos funcionales (RF) y no funcionales (RNF) requiere evidencia formal independiente de las pruebas técnicas.

### 1.2. Cambios al alcance

No se dispone de evidencia de modificaciones formalmente aprobadas sobre la línea base del alcance.

Las correcciones implementadas corresponden al alcance establecido en el Acta de Constitución del Proyecto y al enfoque operativo definido para Huancayo, El Tambo y Chilca.

Las mejoras técnicas realizadas fortalecieron la funcionalidad, seguridad, integridad y estabilidad de la plataforma.

### 1.3. Información de calidad

| Indicador | Resultado |
|---|---:|
| Pruebas backend | 250 aprobadas |
| Pruebas frontend | 101 aprobadas |
| Pruebas Service Worker | 4 aprobadas |
| Pruebas E2E | 87/87 aprobadas |
| Total de resultados aprobados por categoría | 442 |
| Cobertura de líneas backend — Linux | 90,77 % |
| Cobertura de ramas backend — Linux | 75,87 % |
| Cobertura combinada backend — Linux | 87,68 % |
| Cobertura de líneas backend — Windows | 90,46 % |
| Cobertura de ramas backend — Windows | 76,01 % |
| Cobertura combinada backend — Windows | 87,38 % |
| Cobertura de líneas frontend | 83,36 % |
| Cobertura de ramas frontend | 74,32 % |
| Cobertura global SonarQube | 85,2 % |
| Cobertura de código nuevo | 87,0 % |
| Quality Gate | Aprobado |

Las 250 pruebas backend fueron ejecutadas en Linux/Python 3.11.18 y Windows/Python 3.14.8, correspondientes a una misma suite de pruebas.

Las pruebas E2E comprenden 29 casos ejecutados en Chromium, Firefox y WebKit, sin fallos ni omisiones.

El total de 442 corresponde a la suma de los resultados aprobados por categoría y no necesariamente a escenarios funcionales únicos.

#### Resultados de seguridad y accesibilidad

- Las auditorías npm y pip no reportaron vulnerabilidades conocidas en las dependencias evaluadas.
- Bandit no reportó hallazgos de severidad media o alta.
- SonarQube mantiene diez avisos de seguridad contextuales y dos regiones enfocables identificadas.
- Se corrigieron problemas de contraste, saltos visuales y trazado greenlet.
- La validación manual mediante lector de pantalla constituye una oportunidad de mejora.
- Se identificó un contraste residual de 2,45:1 en la nota geodésica de la vista alternativa.
- La configuración TLS pública requiere acreditación en un entorno de producción.

Los resultados corresponden a las condiciones y entornos evaluados y no sustituyen la aceptación integral del producto.

## 2. Información de Cronograma

### 2.1. Estado de actividades e hitos

El estado «Evidencia pendiente» indica que falta acreditación documental del criterio correspondiente.

| Actividad | Estado al corte | Impacto |
|---|---|---|
| Implementación de módulos principales | Verificada técnicamente | Permite la demostración funcional. |
| Pruebas automatizadas | Ejecutadas | Reduce el riesgo de defectos funcionales. |
| Documentación de gestión | Finalizada y revisada | Consolida los resultados del proyecto. |
| Informes de cierre de la semana 16 | Finalizados y revisados | Permiten la presentación de los entregables de gestión. |
| Aceptación integral RF/RNF | Evidencia pendiente | Limita la aceptación integral del producto. |
| Ejecución remota con los últimos cambios | Evidencia pendiente | Limita la validación del entorno remoto. |
| Configuración definitiva TLS y secretos | Evidencia pendiente | Limita la preparación para producción. |
| Validación manual de accesibilidad | Evidencia pendiente | Limita la evaluación integral. |
| Conciliación económica | Sin registros suficientes | El escenario EVM aporta indicadores simulados. La conciliación de los costos reales sigue pendiente de sustento. |
| Radiadores de información | Documento finalizado | Las limitaciones de las evidencias históricas se encuentran documentadas. |

El Acta de Constitución contempla la semana 14 como referencia de cierre. Sin embargo, no se dispone de un cronograma aprobado con fechas reales suficientes para cuantificar las desviaciones temporales.

En el escenario académico, el PV alcanzó USD 134.400,00 (100,00 % del BAC) y el EV alcanzó USD 131.712,00 (98,00 % del BAC). La brecha de 2,00 puntos porcentuales equivale a un SV de −USD 2.688,00 y a un SPI de 0,98. El SV expresa el rezago en valor presupuestado.

Se verificaron tres escenarios sintéticos de 150 pedidos y 15 vehículos por escenario, además de un recorrido OSRM independiente.

La validación bajo condiciones reales de tráfico constituye una limitación operativa identificada en el cierre.

### 2.2. Causa raíz de las desviaciones

Las principales causas identificadas corresponden a:

- Dependencia de la disponibilidad de entornos de prueba.
- Ausencia de registros formales de aceptación operativa.
- Insuficiencia de registros consolidados de gestión económica.
- Limitaciones en las evidencias históricas de seguimiento temporal.

La disponibilidad del entorno de pruebas permitió superar el bloqueo técnico anterior y ejecutar las validaciones correspondientes.

El impacto temporal de las limitaciones identificadas no pudo cuantificarse debido a la ausencia de registros comparables.

### 2.3. Impacto en los hitos y ruta crítica

Las limitaciones identificadas afectan principalmente la acreditación de la aceptación integral y el cierre administrativo.

No se dispone de información suficiente sobre dependencias, fechas base y fechas reales para determinar formalmente la ruta crítica o calcular días de atraso.

La documentación correspondiente al cierre del proyecto se encuentra consolidada y revisada.

### 2.4. Acciones correctivas y preventivas

| Acción | Responsable de referencia | Estado o recomendación |
|---|---|---|
| Consolidación de informes de gestión. | Project Manager | Finalizada. |
| Revisión de los documentos de cierre. | Equipo del proyecto | Completada. |
| Verificación técnica del incremento final. | Equipo de desarrollo | Ejecutada en los escenarios documentados. |
| Documentación de limitaciones operativas. | Equipo del proyecto | Finalizada. |
| Formalización de la aceptación RF/RNF. | Project Manager y equipo técnico | Recomendación para el cierre formal. |
| Consolidación de registros económicos. | Project Manager | Recomendación para el control económico. |
| Validación en condiciones reales de operación. | Equipo técnico | Recomendación para la transición operativa. |

Los responsables de las acciones futuras se presentan como referencia funcional y requieren confirmación para su ejecución.

## 3. Información de Costos

### 3.1. Fondos ejecutados en el periodo

El proyecto dispone de un modelo presupuestario referencial elaborado durante la planificación.

| Componente | Presupuesto estimado (USD) |
|---|---:|
| Recursos humanos | 105.000,00 |
| Herramientas y licencias | 4.200,00 |
| Infraestructura cloud | 10.800,00 |
| Subtotal | 120.000,00 |
| Reserva de contingencia (12 %) | 14.400,00 |
| **Presupuesto total estimado** | **134.400,00** |

**Fuente:** [Presupuesto del proyecto — 15/09/2026](../02%20Planificacion/04_presupuesto_del_proyecto_v_1_0_0.md).

El modelo presupuestario considera 3.000 horas planificadas para el desarrollo del proyecto.

Para el periodo del 17/11 al 30/11/2026, el escenario del EVM estima un gasto de USD 19.500,00 por diferencia entre el AC acumulado del 16/11/2026 (USD 110.500,00) y el del 30/11/2026 (USD 130.000,00). El gasto del periodo representa el 14,51 % del BAC y el acumulado representa el 96,73 %. La conciliación de los fondos efectivamente utilizados requiere registros de horas ejecutadas, devengos y costos reales.

### 3.2. Causa raíz de la variación

El escenario académico presenta un CV acumulado favorable de +USD 1.712,00 y un CPI de 1,01. La atribución de las desviaciones a mano de obra, herramientas, infraestructura o estimaciones iniciales requiere registros económicos comparables por partida.

### 3.3. Impacto en el presupuesto y reserva de contingencia

El BAC de USD 134.400,00 corresponde al modelo presupuestario referencial e incluye USD 14.400,00 de contingencia. Los indicadores de desempeño se calculan a partir del EV y del AC del escenario simulado.

El BAC y el PV del cuadro son referenciales. El EV, el AC, sus indicadores y la proyección de cierre corresponden al escenario simulado.

| Indicador | Resultado |
|---|---|
| Presupuesto referencial (BAC) | USD 134.400,00 |
| Horas planificadas | 3.000 h |
| Reserva de contingencia | USD 14.400,00 |
| PV acumulado referencial | USD 134.400,00 |
| EV acumulado | USD 131.712,00 |
| AC acumulado | USD 130.000,00 |
| Variación del cronograma (SV) | −USD 2.688,00 |
| Variación del costo (CV) | +USD 1.712,00 |
| Índice de desempeño del cronograma (SPI) | 0,98 |
| Índice de desempeño del costo (CPI) | 1,01 |
| Avance planificado | 100,00 % |
| Avance ganado | 98,00 % |
| Presupuesto consumido | 96,73 % |
| EAC seleccionado (fórmula 3) | USD 132.707,21 |
| ETC | USD 2.707,21 |
| VAC | +USD 1.692,79 |
| TCPI respecto al BAC | 0,61 |
| Consumo de la reserva (supuesto académico adicional) | USD 10.000,00 (69,44 % de la reserva) |

El EAC seleccionado se encuentra dentro del intervalo referencial de USD 127.680,00 a USD 141.120,00. El AC simulado deja USD 4.400,00 del BAC disponible y el ETC proyecta el costo de completar el trabajo restante. La diferencia entre ambos importes corresponde a la VAC favorable de USD 1.692,79.

Para ilustrar el consumo de la reserva se supone que los USD 120.000,00 del costo base se imputan íntegramente antes de aplicar la contingencia. Bajo este supuesto, el AC simulado de USD 130.000,00 comprende USD 10.000,00 de contingencia y deja USD 4.400,00 de reserva. El uso real de la reserva permanece sin acreditar.

Los cinco cortes acumulados, su curva S de PV, EV y AC y las fórmulas de estimación se presentan en el [Reporte de Análisis de Valor Ganado — EVM](03%20Reporte%20de%20An%C3%A1lisis%20de%20Valor%20Ganado%20-%20EVM%20V_1_0_0.md#13-curva-s-del-valor-planificado-ganado-y-gastado).

### 3.4. Acciones correctivas y preventivas

Como resultado del análisis económico se establecen las siguientes recomendaciones:

- Formalizar la aprobación de la línea base presupuestaria.
- Registrar las horas de trabajo efectivamente ejecutadas.
- Consolidar los costos por paquete de trabajo y periodo.
- Identificar los gastos correspondientes a herramientas e infraestructura.
- Registrar el uso autorizado de la reserva de contingencia.
- Aplicar el análisis de valor ganado utilizando información económica sustentada.

Estas recomendaciones forman parte de las lecciones aprendidas del proyecto.

## 4. Proyección (Look Ahead)

### 4.1. Entregables y actividades posteriores al cierre documental

Los siete documentos de gestión correspondientes a la semana 16 se encuentran finalizados y revisados.

| Entregable | Estado |
|---|---|
| Reporte de Estado | Finalizado y revisado. |
| Reporte de Variación | Finalizado y revisado. |
| Reporte de Análisis de Valor Ganado — EVM | Finalizado y revisado. |
| Tableros de Control Híbridos | Finalizado y revisado. |
| Radiadores de Información | Finalizado y revisado. |
| Reporte Final del Proyecto | Finalizado y revisado. |
| Reporte Final de Lecciones Aprendidas | Finalizado y revisado. |

Las siguientes actividades corresponden a la sustentación, transición operativa y continuidad del producto:

| Actividad | Resultado esperado |
|---|---|
| Sustentación final | Presentación de resultados técnicos y de gestión. |
| Demostración funcional | Presentación del funcionamiento integrado de la plataforma. |
| Validación integral RF/RNF | Registro formal de aceptación. |
| Conciliación económica | Registros económicos sustentados. |
| Validación operativa | Evaluación mediante condiciones representativas de operación. |
| Transferencia del producto | Continuidad y mantenimiento de la solución. |
| Mejora continua | Aplicación de las recomendaciones documentadas. |

Estas actividades no representan informes documentales pendientes de elaboración.

### 4.2. Costos planificados para el siguiente periodo

No se dispone de una asignación económica aprobada para las actividades posteriores al cierre documental.

El ETC simulado de USD 2.707,21 estima el costo del trabajo restante dentro del alcance del EVM. Para la continuidad operativa, el presupuesto del proyecto establece una referencia anual de S/ 120.000,00, distribuida en infraestructura (S/ 36.000,00), mantenimiento (S/ 60.000,00), calidad y respaldos (S/ 12.000,00) y capacitación y continuidad (S/ 12.000,00). La asignación específica para el siguiente periodo deberá determinarse según las actividades, las horas requeridas y la capacidad del equipo. [Presupuesto del proyecto](../02%20Planificacion/04_presupuesto_del_proyecto_v_1_0_0.md)

## 5. Riesgos, Incidentes y Comentarios

### 5.1. Riesgos residuales identificados

| ID | Riesgo | Impacto potencial | Respuesta recomendada |
|---|---|---|---|
| RC-01 | Aceptación sin validación operativa integral. | Alto | Aplicar criterios de aceptación y pruebas operativas. |
| RC-02 | Comparación de métricas obtenidas bajo condiciones diferentes. | Medio | Documentar entornos, alcance y metodología de medición. |
| RC-03 | Análisis EVM sin registros económicos sustentados. | Alto | Consolidar y validar fuentes económicas. |
| RC-04 | Fallos durante la demostración final. | Alto | Realizar ensayos y disponer de un entorno de respaldo. |
| RC-05 | Evidencias históricas insuficientes de gestión ágil. | Alto | Mantener registros auténticos y actualizados de Jira. |

Los riesgos residuales se encuentran identificados como parte del cierre documental y constituyen información relevante para la continuidad del producto.

### 5.2. Incidentes identificados y corregidos

| Incidente | Acción realizada | Estado |
|---|---|---|
| Riesgo de sustitución de entregas activas. | Incorporación del rechazo de la operación. | Corregido. |
| Problemas en el historial paginado. | Corrección de la lógica correspondiente. | Corregido. |
| Vulnerabilidad moderada en dependencia transitiva. | Actualización correctiva de la dependencia. | Corregido. |

Las correcciones fueron acompañadas por pruebas de regresión y verificaciones técnicas.

### 5.3. Comentarios relevantes

Las pruebas de disponibilidad y rendimiento local registraron los siguientes resultados:

| Indicador | Resultado |
|---|---:|
| Duración de la observación | 600,0064 segundos |
| Endpoints de negocio evaluados | 8 |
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

La disponibilidad del 100 % corresponde exclusivamente a la muestra local observada y no debe extrapolarse a periodos diarios, mensuales o anuales.

#### Resultados de optimización de rutas

| Indicador | Resultado |
|---|---:|
| Escenarios sintéticos evaluados | 3 |
| Pedidos por escenario | 150 |
| Vehículos por escenario | 15 |
| Escenarios factibles | 3/3 |
| Tiempo máximo de generación — Linux | 5,3258 s |
| Tiempo máximo de generación — Windows | 5,4010 s |
| Límite de generación | 45 s |
| Tiempo máximo de reoptimización — Linux | 5,4984 s |
| Tiempo máximo de reoptimización — Windows | 7,8388 s |
| Límite de reoptimización | 30 s |

Los resultados permiten identificar un desempeño técnico favorable en los escenarios evaluados.

La disponibilidad operativa prolongada, los ahorros mensuales de campo, la satisfacción de los interesados y la aceptación formal constituyen dimensiones cuya acreditación requiere evidencias adicionales.

### 5.4. Conclusión del estado del proyecto

EcoLogística Junín presenta un desempeño técnico favorable, respaldado por la implementación de sus funcionalidades principales y los resultados obtenidos en las pruebas automatizadas.

La plataforma integra componentes de gestión logística, optimización de rutas, seguimiento de entregas, seguridad e indicadores de sostenibilidad.

Los resultados obtenidos evidencian el cumplimiento de los principales umbrales técnicos evaluados, destacando la cobertura de código, la factibilidad de los escenarios sintéticos y los tiempos de procesamiento.

El escenario económico al 30/11/2026 presenta un rezago de 2,00 puntos porcentuales en avance ganado y una variación favorable de costos de USD 1.712,00. La estimación seleccionada proyecta un costo final de USD 132.707,21, inferior al BAC referencial en USD 1.692,79.

El estado general del proyecto se clasifica como amarillo debido a las limitaciones de aceptación formal, conciliación económica y validación operativa.

La documentación correspondiente a la evaluación final y cierre del proyecto de la semana 16 se encuentra finalizada, consolidada y revisada.

El presente Reporte de Estado constituye un entregable definitivo que integra los resultados obtenidos, las limitaciones identificadas y las recomendaciones para la continuidad del producto.

---

[Volver al README principal](../../README.md)
