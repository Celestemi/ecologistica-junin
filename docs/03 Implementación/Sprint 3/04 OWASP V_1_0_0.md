# Reporte de Seguridad OWASP Top 10 (2025)

**Nombre del Proyecto:** EcoLogística Huancayo  
**Herramienta de Escaneo:** SonarQube Community, Bandit, npm audit y pip-audit  
**Fecha:** 29/11/2026  
**Versión documental:** V_1_1_1

## 1. Matriz de Cumplimiento OWASP Top 10 2025

La plantilla docente conserva denominaciones de 2021. La tabla mantiene su orden e indica la correspondencia con la [clasificación oficial de 2025](https://top10.owasp.org/2025/0x00_2025-Introduction/). «Bajo revisión» identifica controles comprobados con límites de evaluación; no significa una vulnerabilidad confirmada ni certificación de ausencia de fallos.

| Categoría de la plantilla | Correspondencia oficial 2025 | Estado en Proyecto | Hallazgos de SonarQube y evaluación complementaria |
|---|---|---|---|
| A01 — Broken Access Control | A01 — Broken Access Control | Bajo revisión | JWT y RBAC comprobados en backend; auditor de consulta, conductor limitado a su vehículo y comprobantes privados. Pruebas negativas de roles, seguimiento e identificadores ajenos. Falta evaluación independiente de penetración. |
| A02 — Cryptographic Failures | A04 — Cryptographic Failures | Bajo revisión | bcrypt de al menos 12 rondas fuera de demo y firma JWT. Tokens generados con fuentes criptográficas. Sonar conserva nueve avisos sobre PRNG del algoritmo y sus escenarios reproducibles; no generan secretos. TLS público requiere infraestructura. |
| A03 — Injection | A05 — Injection | Bajo revisión | Consultas parametrizadas SQLAlchemy, validación Pydantic, límites de importación y comprobantes raster verificados. React escapa texto. No se efectuó fuzzing exhaustivo ni DAST independiente. |
| A04 — Insecure Design | A06 — Insecure Design | Bajo revisión | Restricciones duras de ruta, separación demo/operación, idempotencia por operación y controles transaccionales. Se conserva historial y entregas completadas al replanificar. Falta modelado formal de amenazas con el equipo. |
| A05 — Security Misconfiguration | A02 — Security Misconfiguration | Bajo revisión | Arranque no demo rechaza secretos inseguros, CORS HTTP/comodines y bcrypt débil. Nginx incorpora CSP y cabeceras defensivas; perfil productivo requiere certificados y no publica DB/API. Un aviso HTTP de Sonar corresponde a valores locales demo. No se acreditó TLS externo. |
| A06 — Vulnerable and Outdated Components | A03 — Software Supply Chain Failures | Bajo revisión | Lockfiles reproducibles; npm audit y pip-audit estricto sin avisos conocidos en las ejecuciones locales. OpenTelemetry actualizado a 1.45.2. CI repite auditorías. Queda verificar procedencia y fijación por digest de imágenes de despliegue. |
| A07 — Identification and Authentication Failures | A07 — Authentication Failures | Bajo revisión | Bloqueo de 15 minutos tras tres fallos, expiración, cierre y revocación mediante huella de credenciales/rol. Bloqueo concurrente protegido con bloqueo de fila. WebSocket usa subprotocolos y no token en URL. No se implementa MFA. |
| A08 — Software and Data Integrity Failures | A08 — Software or Data Integrity Failures | Bajo revisión | Migraciones idempotentes con bloqueo transaccional, comprobantes privados, idempotencia de entregas y lockfiles. El despliegue exige verificaciones previas y copia de seguridad. Falta evidencia de ejecución remota y firma de artefactos. |
| A09 — Security Logging and Monitoring Failures | A09 — Security Logging and Alerting Failures | Bajo revisión | Bitácora de operaciones críticas y eventos de rechazo sin credenciales. Consulta restringida a roles autorizados. Retención, alertas y respuesta operativa necesitan definición en la infraestructura de entrega. |
| A10 — Server-Side Request Forgery | A01/A06 para SSRF; A10 — Mishandling of Exceptional Conditions | Bajo revisión | OSRM usa URL de configuración, esquema HTTP/HTTPS y no admite credenciales embebidas. La configuración debe quedar bajo control del operador de infraestructura. A10 oficial se evalúa mediante errores HTTP visibles, desconexión, proveedor no disponible, worker saturado y rollback de operaciones inválidas. No se probó agotamiento hostil de recursos. |

## 2. Detalles de Security Hotspots y Vulnerabilidades Críticas

SonarQube no identificó Security Hotspots ni incidencias bloqueantes o críticas en el análisis final. Conserva diez avisos de vulnerabilidad abiertos: nueve de severidad media sobre aleatoriedad reproducible y uno bajo sobre HTTP local. Su contexto se contrastó con el código; no se registró una resolución formal en la interfaz de SonarQube. Estos avisos no deben presentarse como cerrados.

Bandit no detectó hallazgos medios o altos; sus seis avisos bajos requieren interpretación contextual. La apertura de URL OSRM tiene una justificación local de la regla B310 tras validar el esquema. No se deshabilitó globalmente el análisis. Las auditorías de dependencias no detectaron vulnerabilidades conocidas; no sustituyen una prueba de penetración. El escaneo acotado de patrones de secretos no encontró coincidencias y no garantiza ausencia absoluta.

La instancia local HTTP es un entorno aislado de pruebas, con datos identificados de demostración. El perfil productivo, las cabeceras y los controles de arranque están configurados y probados localmente; la verificación pública de certificados, rotación de secretos, alertas y respaldo externo depende del entorno definitivo.

Verificación del 29/11/2026: se comprobaron migraciones desde base vacía y su segunda ejecución idempotente, coincidencia de las 15 tablas de dominio y conservación de 11 pedidos, un plan y un comprobante tras reiniciar API/frontend. La recuperación automática de una nueva entrega añadió un segundo comprobante sin duplicidad. Expiración de sesión y respuesta 503 preservan la cola privada; reautenticar al mismo conductor recupera su sincronización. Nginx TLS pasó la validación de sintaxis con certificado autofirmado de prueba; no constituye un certificado público ni despliegue definitivo. Las ejecuciones remotas de los últimos cambios siguen pendientes.

[← Volver al README principal](../../../README.md)
