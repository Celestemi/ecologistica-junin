# 03. Registro de Riesgos V_1_0_0 (v2)


**Proyecto:** EcoLogística Huancayo — Optimizador de Rutas Sostenibles para DistriRápido S.A.C.  
**Estándar:** PMBOK® Guide 7.ª Edición / CMMI-DEV v2.0 (Gestión de Riesgos - RSKM)  
**Versión:** V_1_1_1 (v2)  
**Fecha:** 15 de septiembre de 2026  

---

## 1. Marco Metodológico y Fórmulas de Cálculo

La gestión de riesgos de **EcoLogística Huancayo** consolida la identificación, análisis cualitativo, planificación de respuestas y monitoreo continuo de las amenazas y oportunidades del proyecto.

### Fórmulas y Escalas de Evaluación

$$\text{Severidad (Exposición)} = \text{Probabilidad (1 a 5)} \times \text{Impacto (1 a 5)}$$

* **Probabilidad (1 a 5):**
  * **1 (Muy baja):** Evento raro o de muy improbable ocurrencia (< 10%).
  * **2 (Baja):** Poco frecuente pero posible en el ciclo de vida (10% – 30%).
  * **3 (Media):** Frecuencia moderada (31% – 50%).
  * **4 (Alta):** Ocurrencia probable durante las iteraciones (51% – 80%).
  * **5 (Muy alta):** Casi certeza de ocurrencia (> 80%).

* **Impacto (1 a 5):**
  * **1 (Insignificante):** Desviación mínima sin afectación a hitos o calidad.
  * **2 (Menor):** Leve afectación en costos o tiempos (< 5%), absorbible en el Sprint.
  * **3 (Moderado):** Requiere reconfiguración de componentes o ajustes de alcance secundario.
  * **4 (Mayor):** Compromete SLAs de calidad (rendimiento, seguridad) o velocidad del equipo.
  * **5 (Catastrófico):** Compromete el lanzamiento del MVP, la viabilidad legal o la arquitectura base.

* **Clasificación de Severidad:**
  * **Low (1 - 6):** Riesgo tolerable. Monitoreo pasivo y control en reuniones de Sprint.
  * **Medium (8 - 12):** Riesgo moderado. Requiere plan preventivo activo y responsable asignado.
  * **High (15 - 25):** Riesgo crítico. Planes preventivo y reactivo obligatorios con seguimiento semanal por la PM.

---

## 2. Matriz de Evaluación de Riesgos

| ID | Descripción del Riesgo | Categoría | Prob. | Imp. | Severidad | Plan de Mitigación (Preventivo) | Plan de Contingencia (Reactivo) | Responsable |
| :---: | :--- | :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| **RIE-001** | El motor de optimización VRPTW + Green VRP excede el tiempo límite de cálculo de ≤ 45 segundos para 150 pedidos y 15 vehículos (RNF-001). | Técnica / Rendimiento | 3 | 5 | **High (15)** | Motor genético propio en worker acotado y validación previa a publicación. Verificación 29/11/2026: tres escenarios 150 × 15 factibles dentro de 45/30 s; medir nuevas distribuciones sin extrapolar el SLA. | Rechazar instancias infactibles o saturación con error recuperable; revisar datos y recursos. DEAP/OR-Tools no son dependencias activas. | Dev Backend / Arquitecto |
| **RIE-002** | Inestabilidad o pérdida de conectividad 2G/3G en zonas periféricas durante la operación móvil del conductor en campo (RNF-004). | Técnica / Infraestructura | 4 | 3 | **Medium (12)** | Desarrollar la aplicación móvil como React PWA utilizando IndexedDB para almacenamiento local persistente de hojas de ruta y estado de entregas. | La aplicación recupera la cola IndexedDB al reconectar red/WebSocket o reautenticar al mismo conductor; SW conserva el shell. Verificado sin duplicados el 29/11/2026; PDF como respaldo. | Dev Frontend / PWA |
| **RIE-003** | Exposición no autorizada de datos personales de clientes/conductores (DNI, GPS) incumpliendo la Ley N° 29733 (RNF-003). | Seguridad / Normativa | 2 | 5 | **Medium (10)** | Cifrado estricto TLS 1.3 en tránsito, hash bcrypt para contraseñas, autenticación JWT con expiración y control de acceso RBAC estricto. | Revocación inmediata de tokens JWT comprometidos, aislamiento del componente API afectado y reporte formal del incidente de seguridad. | Especialista Ciberseguridad |
| **RIE-004** | Inconsistencias o imprecisión en datos de direcciones y geocodificación en sectores urbanos de Huancayo, El Tambo y Chilca. | Datos / Operativa | 4 | 3 | **Medium (12)** | Polígonos referenciales IGN/IDEP–INEI y ST_Covers, incluidos bordes; validación masiva en una consulta. El 29/11/2026 se verificó rechazo de pedidos antiguos fuera del ámbito mediante HTTP 409, sin borrarlos, y edición manual de pin. | Marcar el pedido como 'Pendiente de Validación' e iniciar protocolo de contacto directo con la bodega/comercio para confirmación de referencia. | Operador de Logística |
| **RIE-005** | Falla o indisponibilidad del servidor local de ruteo OSRM sobre cartografía OpenStreetMap. | Técnica / Servicios | 2 | 4 | **Medium (8)** | Contenedorización en Docker de OSRM con tiles pre-procesados locales de Junín y monitoreo continuo de disponibilidad (healthchecks). | Vista tabular y aproximación geodésica identificada; OSRM opcional y error controlado. Consulta vial real verificada por separado, sin atribuirle tráfico en vivo. | DevOps / Backend |
| **RIE-006** | Exceso de capacidad vehicular (>100% peso/volumen) o violación de jornada máxima laboral de 8h del conductor (RN-003 / RN-004; jornada interna de 8 h, sustento normativo por validar). | Operativa / Normativa | 3 | 4 | **Medium (12)** | Inclusión de validación de restricciones duras e infranqueables en el motor de optimización (RF-008) previo a la generación de ruta. | Rechazo automático de la solución en el backend y notificación en interfaz para división de lote o asignación de vehículo de retén. | Operador de Logística |
| **RIE-007** | Baja adopción digital o dificultad de uso de la PWA por parte de los conductores de la flota. | Usabilidad / Social | 3 | 3 | **Medium (9)** | Diseño UX/UI simplificado bajo normas WCAG 2.1 AA con controles táctiles principales de mínimo 48 x 48 px (RNF-005) y prototipado adaptativo. | Habilitar el 'Modo Conductor Asistido' (solo secuencia de paradas) e impresión de hojas de ruta físicas en PDF (RF-016). | Diseñador UX/UI / PM |
| **RIE-008** | Inconsistencias normativas sobre restricción vehicular por placa (RN-002 / DS 033-2012-MTC) en ordenanzas locales de Huancayo. | Normativa / Legal | 2 | 3 | **Low (6)** | Parametrización dinámica en BD con flag `[PENDIENTE DE VALIDACIÓN NORMATIVA]` manteniéndola desactivada por defecto hasta confirmación legal. | Activación o modificación del parámetro vía panel de administración sin requerir modificaciones en código fuente o re-despliegues. | PM / Analista Legal |
| **RIE-009** | Ocurrencia de incidentes en vía (averías mecánicas, bloqueos, accidentes) interrumpiendo rutas en tránsito (RF-018). | Operativa / Clima & Vía | 3 | 4 | **Medium (12)** | Incidentes por WebSocket, conservación de entregas e historial y rechazo de cambios inválidos. El 29/11/2026 se verificaron avería, cancelación y reasignación; no se acredita una capa climática/vial de riesgos. | Re-optimización dinámica en ≤ 30s (RNF-002) asignando prioridad a pedidos con ventana a vencer en < 2 horas (RN-007). | Operador de Logística |
| **RIE-010** | Sobrecarga académica o rotación de integrantes del equipo afectando el cumplimiento del cronograma estricto de 14 semanas. | Gestión / Proyecto | 3 | 5 | **High (15)** | Gestión ágil en Jira Software con Sprints de 2 semanas, revisiones por pares (Peer Review) y seguimiento estricto del Definition of Done (DoD). | Re-priorización del Backlog asegurando la cobertura del MVP (≥70% de RFs según RES-06) y redistribución de asignaciones. | Project Manager (PM) |

---

## 3. Plan de Monitoreo y Control de Riesgos

1. **Revisión Continua en Sprint Reviews:** En cada cierre de Sprint (semanas 3, 7, 11 y 14), la Project Manager (Nikole Bastidas) actualizará la matriz de riesgos para identificar nuevas amenazas o reevaluar la probabilidad/impacto de los riesgos existentes.
2. **Alertas de Desviación:** Si un riesgo pasa de nivel *Medium* a *High*, se convocará a una reunión extraordinaria de arquitectura/gestión en un plazo menor a 24 horas.
3. **Auditoría de Cumplimiento:** El Auditor Académico / Docente contará con permisos de lectura/consulta sobre este registro para verificar la trazabilidad y eficacia de los planes preventivos.

| Riesgo del proyecto | Disparador para actuar | Responsable por rol | Acción y salida verificable |
|---|---|---|---|
| Solver rápido pero no factible | Cualquier violación dura o pedido duplicado. | Backend + QA | Impedir publicación; conservar caso reproducible y explicar exclusiones. |
| Pérdida de entrega offline | Registro ausente o duplicado tras reconectar. | Frontend + QA | Comprobar cola, reintento e idempotencia con datos aislados. |
| Dependencia de entorno/proveedor | API, PostGIS o ruteo no disponibles. | DevOps | Recuperar entorno; registrar fuente alternativa y límites. |
| Falta de evidencia de gestión | Costo, aceptación o decisión sin origen/fecha. | PM | Usar supuesto identificado hasta recopilar fuente; no elevarlo a resultado real. |
| Demora de revisión | Más de dos tareas acumuladas en QA. | QA + PM | Reducir trabajo nuevo y priorizar revisión del incremento. |
| Uso de regla normativa no confirmada | Intento de activar restricción sin fuente. | PM + administrador | Mantener desactivada y registrar revisión pendiente. |

Frecuencia propuesta: seguimiento diario de riesgos altos/críticos y revisión semanal del registro. Al 29/11/2026 se mitigaron localmente tiempo/factibilidad, pérdida de cola, geografía provisional y medición de cobertura greenlet. Las probabilidades e impactos originales se conservan; no son una nueva estimación residual. Permanecen ejecución remota con los últimos cambios, TLS/secretos definitivos y lector de pantalla manual; Lighthouse detectó además contraste residual 2,45:1 en la nota geodésica de la alternativa tabular, que requiere corrección. Normativa, factores ambientales y aceptación operativa requieren fuentes o decisiones externas.

[← Volver al README principal](../../README.md)
