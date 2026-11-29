# Evaluación de Calidad de Código — SonarQube

**Nombre del Proyecto:** EcoLogística Huancayo  
**Fecha de Análisis:** 2026-11-29 (America/Lima)  
**Versión del Análisis:** V_1_1_1

## 1. Resumen Ejecutivo de Quality Gate

- **Estado del Quality Gate:** PASSED (`OK`).
- **Porcentaje de Cobertura de Pruebas (Coverage):** 85,2 % global combinada en SonarQube.
- **Cobertura de código nuevo:** 87,0 %, sobre umbral de 80 %.
- **Duplicación de Código:** 0.0 %.

El análisis local de SonarQube Community mediante Docker y SonarScanner importó `coverage.xml` y `coverage/frontend/lcov.info`. El gate comprueba cobertura nueva ≥80 %, duplicación nueva ≤3 % y cero incidencias nuevas. Se conserva el periodo de código nuevo por versión anterior; el gate no declara cerradas las incidencias globales preexistentes. No se atribuye este resultado a una ejecución de GitHub Actions ni a SonarCloud.

| Herramienta y alcance | Resultado | Cobertura |
|---|---|---|
| pytest Linux/Python 3.11.18, aplicación y PostGIS aislado | 250 casos aprobados | 90,77 % líneas (4948/5451); 75,87 % ramas; 87,68 % combinada. |
| pytest Windows/Python 3.14.8, misma suite y PostGIS aislado | 250 casos aprobados; no son 250 casos adicionales | 90,46 % líneas (4769/5272); 76,01 % ramas; 87,38 % combinada. |
| Vitest/V8, frontend | 101 casos aprobados | 83,36 % líneas; 74,32 % ramas; 80,52 % sentencias; 79,53 % funciones. |
| SonarQube, Python y TypeScript | Reportes de ambas capas importados | 89,4 % líneas; 75,0 % condiciones; 85,2 % global. |

Los denominadores y criterios de combinación difieren entre herramientas. Se incluye `init_db.py` y no se excluyen artificialmente archivos productivos para elevar la cobertura. Las ramas del frontend permanecen por debajo del 80 %; el objetivo mínimo del proyecto se comprueba por cobertura de líneas y el gate por su propia métrica combinada.

La suite backend es la misma en ambos sistemas; los denominadores de cobertura cambian con la versión de Python. El trazado thread/greenlet corrige líneas posteriores a consultas SQLAlchemy asíncronas que se omitían en Linux; no cambia el código incluido ni rebaja el umbral de 80 %. El análisis Sonar final terminó el 29/11/2026 a las 00:12:05, America/Lima. Se complementa con 4 pruebas SW y 87/87 E2E, sin sumarlas a los 250 casos backend.

## 2. Métricas Principales

| Categoría | Cantidad Detectada | Severidad (Bloqueante / Alta / Media / Baja) |
|---|---:|---|
| Bugs | 0 | Ninguna. |
| Vulnerabilidades | 10 | 0 bloqueantes, 0 altas, 9 medias y 1 baja; avisos contextuales abiertos. |
| Code Smells | 2 | 2 medias en clasificación tradicional; regiones desplazables con foco. |
| Security Hotspots | 0 | Ninguno. |

Complejidad ciclomática agregada: 2983. Mantenibilidad A, confiabilidad A y seguridad C según el análisis global. La calificación C refleja los diez avisos abiertos; no debe sustituirse por A a partir del gate aprobado. SonarQube no reemplaza el análisis de dependencias, realizado aparte con npm audit y pip-audit.

## 3. Plan de Remediación y Deuda Técnica

- **Deuda Técnica Estimada:** 10 minutos de mantenibilidad según SonarQube; no equivale a una estimación completa de trabajo del proyecto.
- **Principales hallazgos y acciones correctivas:**
  1. Se corrigieron ordenaciones sin comparador, comparación de violaciones numéricas, argumento señalado en OpenAPI, tipos de botones y rechazos de promesas sin `Error`. El análisis posterior no conserva bugs ni incidencias nuevas.
  2. Nueve avisos `python:S2245` corresponden al PRNG del algoritmo genético y escenarios de prueba reproducibles. No generan contraseñas ni tokens. Conservar reproducibilidad y registrar la revisión formal de contexto en SonarQube; no reemplazarlo por aleatoriedad criptográfica sin necesidad del dominio.
  3. Un aviso `python:S5332` corresponde a HTTP local demo. El arranque productivo exige CORS HTTPS y configuración segura. Verificar certificados y proxy en el entorno público antes de aceptar su operación.
  4. Dos avisos `typescript:S6845` corresponden a `tabIndex` de regiones desplazables en mapa/panel. El foco permite operarlas con teclado y evita el hallazgo de axe. Revisar su semántica con tecnología asistiva; no retirar accesibilidad para silenciar el analizador.

Los diez avisos de seguridad y los dos de mantenibilidad permanecen abiertos en SonarQube. Su interpretación contextual consta en este informe y en el [reporte OWASP](04%20OWASP%20V_1_0_0.md); no se atribuyen resoluciones formales inexistentes.

[← Volver al README principal](../../../README.md)
