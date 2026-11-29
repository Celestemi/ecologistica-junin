[Volver al README principal](../../README.md)

# Reporte Final de Lecciones Aprendidas (Final Lessons Learned Report)

**Proyecto:** EcoLogística Junín / Huancayo. **Fecha de Reunión de Cierre:** No disponible en los registros revisados; reunión y aprobación pendientes. **Versión:** 1.1.1.

**Fuentes:** retrospectivas de Sprint 1, 2 y 3, informe de calidad y análisis Playwright del Sprint 4, con verificación final local del 29/11/2026. Las recomendaciones requieren revisión del equipo.

## 1. Matriz Consolidada de Aprendizajes

| Categoría de Gestión | Prácticas Efectivas (Qué mantener) | Oportunidades de Mejora (Qué evitar/ajustar) | Recomendación para Futuros Equipos |
|---|---|---|---|
| Desempeño del Equipo (Dinámica ágil y general) |Separar implementación de verificación; la documentación Sprint 1/2 reconoce límites y propone responsabilidades QA/DevOps |No afirmar ceremonias/satisfacción sin asistentes/fecha/acta; no asumir que propuesta es compromiso |Acordar responsables y participantes reales antes de revisión; cerrar acciones con evidencia y recoger ánimo mediante escala, sin reconstruirlo retroactivamente. |
| Evolución y Control del Alcance (Predictivo vs. Adaptativo) |Mantener catálogo/baseline y relacionar incremento B-08 con criterios concretos |Dos numeraciones RF y estados Done contradictorios dificultan aceptación; un catálogo no prueba aceptación |Mantener matriz RF/RNF↔US/EN↔prueba↔resultado↔aceptante; registrar antes/después/aprobación de cambios de alcance. |
| Desempeño e Integración del Cronograma Híbrido |Hitos por iteración orientan secuencia y dependencias técnicas |Semanas sin fechas reales/dependencias no permiten calcular atraso ni ruta crítica; capturas 2024 no son baseline 2026 |Acordar calendario base y registrar fechas reales/aceptación; actualizar impacto y versiones sin borrar baseline original. |
| Gestión del Presupuesto y Costos |El modelo de 15/09 desglosa roles, herramientas, cloud y contingencia verificables como estimación |Sin BAC aprobado/PV temporal/EV valorado/AC no hay EVM defendible; no usar presupuesto como gasto |Aprobar baseline/reservas/moneda y registrar horas/devengos por paquete/periodo desde el inicio, con soporte y conciliación. |
| Técnicas de Estimación (Velocidad, duración, recursos) |SP y estimación de horas por rol explicitan supuestos de planificación |20/34 SP de actas y 39/47/34 de capturas no son una serie conciliada; SP no equivalen automáticamente a dinero/horas |Medir trabajo aceptado y capacidad real por periodo; revisar estimaciones con la misma unidad/alcance y documentar incertidumbre. |
| Procesos de Aseguramiento de Calidad |Pruebas de regresión con datos aislados, umbrales de calidad explícitos y corrección de una dependencia vulnerable |Tests de tiempo sin factibilidad y dobles insuficientes daban confianza parcial; CI remoto/aceptación no se infieren de verde local |Conservar resultados por entorno sin duplicar los mismos 250 casos Linux/Windows; validar testigo factible y registrar cobertura por líneas/ramas/combinada. Configurar trazado greenlet/thread para SQLAlchemy async; evaluar Lighthouse autenticado con perfil frío, y conservar JUnit backend separado de Playwright. |
| Involucramiento de Interesados (Stakeholders) |Hay matriz de interesados y criterios para organizar revisión |No se localizaron aceptación formal/encuestas/usuarios objetivo; falta vincular las funciones a decisiones de aceptación |Definir aceptante y protocolo de demostración con datos sintéticos; registrar participación y satisfacción reales con fecha/escala/muestra. |
| Gestión de Riesgos, Incidentes e Impedimentos |RIE/IMP y regresiones permiten priorizar por evidencia; autorización, integridad y privacidad corregidas con verificación posterior |La recuperación de cola requiere reconexión WebSocket y conservación al expirar sesión; un polígono institucional referencial no acredita delimitación legal ni precisión catastral |Relacionar respuesta con caso y fecha, conservar pedidos fuera de ámbito con rechazo explícito y verificar persistencia tras reinicio. Mantener pipeline remoto de los últimos cambios, TLS/secretos y lector manual hasta su comprobación; no reconstruir reuniones. |

Persisten necesidades de datos económicos, aceptación, radiadores y validación operativa. 

## 2. Conclusiones de la Retrospectiva de Cierre

No disponibles en los registros revisados como conclusiones de una reunión real: faltan fecha, participantes, discusión, aprobación y compromisos. La matriz anterior es insumo para esa sesión. El equipo deberá confirmar qué prácticas mantener, qué acciones asume, responsable/plazo y cómo verificarlas, junto con satisfacción/transferencia y límites económicos.
