[Volver al README principal](../../README.md)

# Reporte de Estado del Proyecto (Status Report)

- **Proyecto:** EcoLogística Junín — EcoLogística Huancayo.
- **Fecha de corte:** 29/11/2026.
- **Periodo:** Evaluación final y cierre del proyecto — Semana 16.
- **Versión:** 1.1.1.

## 0. Resumen ejecutivo

El proyecto EcoLogística Junín tiene como finalidad optimizar las operaciones logísticas de última milla mediante una plataforma tecnológica que permita gestionar pedidos, flotas, rutas, entregas e indicadores de sostenibilidad en Huancayo, El Tambo y Chilca.

Al cierre del periodo evaluado, el proyecto presenta avances favorables en la implementación y validación técnica de sus principales funcionalidades. Las pruebas automatizadas evidencian estabilidad funcional, integración entre frontend y backend y resultados favorables en los indicadores de calidad del software.

Sin embargo, permanecen pendientes la aceptación integral de los requisitos, la conciliación económica, la validación operativa de campo y la formalización del cierre administrativo.

| Dimensión | Estado | Justificación |
|---|---|---|
| Alcance | Amarillo | Funcionalidades verificadas; aceptación integral pendiente. |
| Cronograma | Amarillo | Actividades de validación y cierre pendientes. |
| Costos | Gris | No se dispone de registros suficientes para determinar el desempeño económico. |
| Calidad | Verde | Resultados favorables en pruebas automatizadas y análisis estático. |
| Riesgos | Amarillo | Persisten riesgos operativos y documentales. |
| Cierre administrativo | Amarillo | Pendiente de aceptación y formalización. |

**Estado general del proyecto: Amarillo — requiere acciones de cierre y validación.**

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

La implementación técnica de estas funcionalidades constituye un avance significativo respecto al alcance establecido. No obstante, la aceptación integral de los requisitos funcionales (RF) y no funcionales (RNF) permanece pendiente de formalización.

### 1.2. Cambios al alcance

No se dispone de evidencia de modificaciones formalmente aprobadas sobre la línea base del alcance.

Las correcciones implementadas corresponden al alcance establecido en el Acta de Constitución del Proyecto y al enfoque operativo definido para Huancayo, El Tambo y Chilca.

### 1.3. Información de calidad

| Indicador | Resultado |
|---|---:|
| Pruebas backend | 250 aprobadas |
| Pruebas frontend | 101 aprobadas |
| Pruebas Service Worker | 4 aprobadas |
| Pruebas E2E | 87/87 aprobadas |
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

En materia de seguridad y accesibilidad:

- Las auditorías npm y pip no reportaron vulnerabilidades conocidas en las dependencias evaluadas.
- Bandit no reportó hallazgos de severidad media o alta.
- SonarQube mantiene diez avisos de seguridad contextuales y dos regiones enfocables pendientes.
- Se corrigieron problemas de contraste, saltos visuales y trazado greenlet.
- Permanece pendiente la validación manual mediante lector de pantalla.
- Se mantiene un contraste residual de 2,45:1 en la nota geodésica de la vista alternativa.
- La configuración TLS pública permanece pendiente.

Los resultados corresponden a las condiciones y entornos evaluados y no sustituyen la aceptación integral del producto.

## 2. Información de Cronograma

### 2.1. Actividades e hitos pendientes

| Actividad | Estado al corte | Impacto |
|---|---|---|
| Implementación de módulos principales | Verificada técnicamente | Permite la demostración funcional. |
| Pruebas automatizadas | Ejecutadas | Reduce el riesgo de defectos funcionales. |
| Aceptación integral RF/RNF | Pendiente | Impide formalizar la aceptación del producto. |
| Ejecución remota con los últimos cambios | Pendiente | Limita la validación del entorno remoto. |
| Configuración definitiva TLS y secretos | Pendiente | Limita la preparación para producción. |
| Validación manual de accesibilidad | Pendiente | Impide acreditar una evaluación integral. |
| Conciliación económica | Pendiente | Impide completar los indicadores EVM. |
| Radiadores de información | Pendiente de acreditación | Limita la trazabilidad de la gestión ágil. |
| Ensayo de demostración | Pendiente | Incrementa el riesgo durante la sustentación. |

El Acta de Constitución contempla la semana 14 como referencia de cierre. Sin embargo, no se dispone de un cronograma aprobado con fechas reales suficientes para cuantificar las desviaciones temporales.

Se verificaron tres escenarios sintéticos de 150 × 15 y un recorrido OSRM independiente. La validación de operaciones bajo condiciones reales de tráfico permanece pendiente.

### 2.2. Causa raíz de las desviaciones

Las principales causas identificadas corresponden a:

- Dependencia de la disponibilidad de entornos de prueba.
- Validaciones operativas y de aceptación aún no formalizadas.
- Insuficiencia de registros consolidados de gestión económica.
- Ausencia de evidencias completas de seguimiento y cierre.

La disponibilidad del entorno de pruebas permitió superar el bloqueo técnico anterior. Sin embargo, el impacto temporal de los pendientes restantes no ha sido cuantificado.

### 2.3. Impacto en próximos hitos y ruta crítica

Los pendientes identificados afectan principalmente la aceptación integral, la preparación de la demostración y el cierre administrativo.

No se dispone de información suficiente sobre dependencias, fechas base y fechas reales para determinar formalmente la ruta crítica o calcular días de atraso.

### 2.4. Acciones correctivas y preventivas

| Acción propuesta | Responsable propuesto | Plazo propuesto |
|---|---|---|
| Consolidar criterios de aceptación RF/RNF. | Project Manager y equipo técnico | Antes de la sustentación. |
| Verificar el funcionamiento del incremento final. | Equipo de desarrollo | Antes de la sustentación. |
| Consolidar registros de gestión y costos. | Project Manager | Antes del cierre documental. |
| Ejecutar el ensayo de demostración. | Equipo del proyecto | Antes de la sustentación. |
| Documentar pendientes operativos. | Equipo del proyecto | Durante el cierre. |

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
| Presupuesto total estimado | 134.400,00 |

**Fuente:** [Presupuesto del proyecto — 15/09/2026](../02%20Planificacion/04_presupuesto_del_proyecto_v_1_0_0.md).

No se dispone de registros consolidados de horas ejecutadas, devengos y costos reales que permitan determinar los fondos utilizados durante el periodo.

### 3.2. Causa raíz de la variación

La ausencia de registros económicos comparables impide determinar si existen desviaciones atribuibles a mano de obra, herramientas, infraestructura o estimaciones iniciales.

### 3.3. Impacto en el presupuesto y reserva de contingencia

No es posible determinar cuantitativamente el impacto sobre el presupuesto general ni el consumo de la reserva de contingencia.

El importe de USD 134.400 corresponde al modelo presupuestario estimado y no constituye evidencia de gasto ejecutado ni de un BAC formalmente aprobado.

### 3.4. Acciones correctivas y preventivas

- Validar el presupuesto referencial y su aprobación.
- Consolidar las horas de trabajo ejecutadas.
- Registrar los costos por paquete de trabajo y periodo.
- Identificar los gastos correspondientes a herramientas e infraestructura.
- Verificar el uso de la reserva de contingencia.
- Actualizar el análisis de valor ganado cuando se disponga de información sustentada.

## 4. Proyección (Look Ahead)

### 4.1. Entregables planificados para el siguiente periodo

| Entregable o actividad | Resultado esperado |
|---|---|
| Validación integral RF/RNF | Matriz de aceptación consolidada. |
| Conciliación económica | Registros de costos y análisis EVM actualizado. |
| Radiadores de información | Evidencias auténticas de la gestión ágil. |
| Ensayo de demostración | Flujo funcional continuo y verificable. |
| Video del proyecto | Elevator Pitch y demostración funcional. |
| Cierre administrativo | Documentación de aceptación y cierre. |
| Retrospectiva final | Lecciones aprendidas y compromisos de mejora. |

Estas actividades constituyen una propuesta de trabajo para completar el cierre del proyecto.

### 4.2. Costos planificados para el siguiente periodo

No se dispone de una asignación económica aprobada para las actividades pendientes de cierre.

Los costos deberán determinarse considerando las horas requeridas, la capacidad del equipo y los recursos necesarios para completar las validaciones.

## 5. Riesgos, Incidentes y Comentarios

### 5.1. Nuevos riesgos identificados

| ID | Riesgo | Impacto potencial | Respuesta propuesta |
|---|---|---|---|
| RC-01 | Aceptación sin validación operativa integral. | Alto | Completar criterios de aceptación y pruebas operativas. |
| RC-02 | Comparación de métricas obtenidas bajo condiciones diferentes. | Medio | Documentar entornos, alcance y metodología de medición. |
| RC-03 | Análisis EVM sin registros económicos sustentados. | Alto | Consolidar y validar fuentes económicas. |
| RC-04 | Fallos durante la demostración final. | Alto | Realizar un ensayo completo y preparar un entorno de respaldo. |
| RC-05 | Evidencias insuficientes de gestión ágil. | Alto | Consolidar capturas y registros auténticos de Jira. |

### 5.2. Nuevos incidentes identificados

| Incidente | Acción realizada | Estado |
|---|---|---|
| Riesgo de sustitución de entregas activas. | Incorporación del rechazo de la operación. | Corregido. |
| Problemas en el historial paginado. | Corrección de la lógica correspondiente. | Corregido. |
| Vulnerabilidad moderada en dependencia transitiva. | Actualización correctiva de la dependencia. | Corregido. |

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

Los resultados permiten identificar un desempeño técnico favorable en los escenarios evaluados. Sin embargo, permanece pendiente la validación de disponibilidad operativa, ahorros mensuales de campo, satisfacción de interesados y aceptación formal del producto.

### 5.4. Conclusión del estado del proyecto

EcoLogística Junín presenta un avance técnico favorable, respaldado por la implementación de sus funcionalidades principales y los resultados obtenidos en las pruebas automatizadas.

El estado general se clasifica como amarillo debido a los pendientes de aceptación, conciliación económica, validación operativa y cierre administrativo.

La prioridad del equipo durante la semana 16 consiste en consolidar las evidencias, completar las actividades de cierre y demostrar el funcionamiento integrado de la solución tecnológica.

---

[Volver al README principal](../../README.md)
