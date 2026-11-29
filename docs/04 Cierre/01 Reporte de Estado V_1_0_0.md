[Volver al README principal](../../README.md)


# Reporte de Estado del Proyecto (Status Report)


- **Proyecto:** EcoLogística Junín — adaptación documentada como EcoLogística Huancayo.
- **Fecha de Corte:** 29/11/2026, America/Lima.
- **Versión:** 1.1.1.


## 1. Información de Alcance

- **Logros completados:** Flota, pedidos, optimización, entregas, seguimiento, reportes y permisos verificados con API/PostGIS reales. Se comprobaron ámbito distrital referencial, tratamiento de pedidos antiguos fuera del área, importación por lote, cola offline/sesión y persistencia tras reinicios. La aceptación integral de RF/RNF sigue pendiente. 
- **Cambios al alcance (adiciones, eliminaciones o modificaciones):** No se dispone de cambios de línea base ni exenciones aprobadas. Las correcciones corresponden al alcance definido en el acta y en el enfoque para Huancayo, El Tambo y Chilca.
- **Información de calidad (defectos o incidentes detectados):** 250 casos backend aprobados tanto en Linux/Python 3.11.18 como en Windows/Python 3.14.8 (la misma suite, no 500 casos distintos); 101 frontend, 4 Service Worker y 87/87 E2E (29 por Chromium, Firefox y WebKit), sin fallos ni omisiones. Backend Linux: 90,77 % líneas, 75,87 % ramas y 87,68 % combinada; Windows: 90,46 % líneas, 76,01 % ramas y 87,38 % combinada. Frontend: 83,36 % líneas y 74,32 % ramas. SonarQube: gate aprobado, 85,2 % global y 87,0 % código nuevo. Las pruebas técnicas no sustituyen la aceptación del equipo. Sonar conserva diez avisos de seguridad contextuales y dos regiones enfocables abiertos; npm/pip sin vulnerabilidades conocidas y Bandit sin medias/altas. Se corrigieron contraste, saltos visuales y trazado greenlet; TLS público y lector manual siguen pendientes, junto con el contraste residual 2,45:1 de la nota geodésica en la vista alternativa. 

## 2. Información de Cronograma

- **Actividades/Hitos planificados pero no completados:** aceptación integral, ejecución remota con los últimos cambios, TLS/secretos definitivos, lector de pantalla manual, evidencia económica, radiadores y ensayo real de diez minutos. Se verificaron tres escenarios sintéticos 150 × 15 y un recorrido OSRM por separado; la operación con tráfico real conserva su validación de campo. Acta: semana 14; sin calendario aprobado y fechas reales no se calcula atraso.
- **Causa raíz de las desviaciones:** La disponibilidad del entorno de pruebas permitió resolver el bloqueo de validación anterior. Persisten validaciones operativas y ausencia de datos de gestión; su efecto sobre el plazo no está cuantificado.
- **Impacto en próximos hitos o en la ruta crítica:** impide declarar aceptación integral y demo en vivo verificada. Ruta crítica/días no disponibles; faltan dependencias y fechas base/reales.
- **Acciones correctivas o preventivas planificadas:** Revisar el incremento y completar los criterios de aceptación, el ensayo operativo y las fuentes económicas.

## 3. Información de Costos

- **Fondos ejecutados en este periodo:** no disponibles en los registros revisados; faltan horas/devengos/AC sustentados.
- **Causa raíz de la variación (mano de obra, materiales o estimaciones):** No calculable sin registros de costos comparables.
- **Impacto en el presupuesto general o reserva de contingencia:** no calculable; presupuesto USD 134.400 es estimación, no BAC aprobado ni consumo de reserva. [Modelo, 15/09/2026](../02%20Planificacion/04_presupuesto_del_proyecto_v_1_0_0.md).
- **Acciones correctivas o preventivas planificadas:** Confirmar presupuesto, moneda y reservas; registrar costos por trabajo y periodo con sus soportes.

## 4. Proyección (Look Ahead)

- **Logros/Entregables planificados para el próximo periodo:** propuestas de corrección/aceptación y conciliación económica, radiadores auténticos y ensayo de flujo continuo; periodo/capacidad por confirmar. 
- **Costos planificados para el próximo periodo:** no disponibles; faltan selección estimada, capacidad y presupuesto temporal aprobados.

## 5. Riesgos, Incidentes y Comentarios

- **Nuevos riesgos identificados:** Aceptación sin validación operativa completa, comparación de métricas de distinto alcance y análisis EVM sin datos de respaldo.
- **Nuevos incidentes (Issues) surgidos:** Se detectó riesgo de sustitución de entregas activas y se incorporó su rechazo. Se corrigieron el historial paginado y una vulnerabilidad moderada en una dependencia transitiva.
- **Comentarios relevantes:** Se observaron 600,0064 s, con 960 sondas a ocho endpoints de negocio cada cinco segundos, 160 solicitudes de carga con concurrencia ocho y ocho precondiciones: 1 128 solicitudes, cero errores y máximo de 115,2933 ms. El 100 % corresponde solo a esta muestra local, sin extrapolación diaria o anual. Lighthouse: medianas Performance 97–100 y accesibilidad 100 por pantalla, con una corrida dashboard de 96; LCP ingreso 810 ms. Faltan disponibilidad operativa, ahorros mensuales de campo, satisfacción y acta de aceptación.
