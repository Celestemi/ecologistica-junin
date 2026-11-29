[Volver al README principal](../../README.md)

# Tableros de Control Híbridos (Hybrid Dashboards)

**Proyecto:** EcoLogística Junín / Huancayo. **Frecuencia de Actualización:** propuesta al terminar cada validación y revisión de sprint; responsable por confirmar. **Versión:** 1.1.1.


## 1. Justificación de Métricas (Principio Less is More)

- **Necesidades de los interesados:** PM/evaluador necesitan saber qué puede aceptarse y qué bloquea la entrega; QA necesita fallos/restricciones y cobertura; equipo necesita dependencias y acciones. Necesidades identificadas a partir de los roles del proyecto.
- **Criterios de selección de KPIs:** pocos datos accionables con fuente/corte/denominador: casos aprobados/fallidos, cobertura por capa, existencia de bloqueantes, aceptación y calculabilidad EVM. Las métricas técnicas y financieras se presentan por separado.

## 2. Tabla Semáforo (RAG Chart) por Componente

Regla de este corte: verde solo evidencia suficiente para el componente estrecho descrito; ámbar evidencia parcial con límites; rojo fallo/bloqueante o dato indispensable ausente. Es evaluación de control, no aceptación del cliente ni calificación docente.

| Componente / Entregable | Enfoque (Predictivo/Adaptativo) | Estado (🟢 Verde / 🟡 Ámbar / 🔴 Rojo) | Observación / Umbral |
|---|---|---|---|
| Validación del backend | Adaptativo | Verde |250/250 en Linux y los mismos casos en Windows con PostGIS; 87,68 %/87,38 % combinada; no acredita aceptación global. |
| Publicación B-08 | Adaptativo | Ámbar |14/14 casos PostGIS pasan; revisión del responsable pendiente, no acredita aceptación integral de MRF-03/MRF-07 (RF-007/008/018). |
| Calidad frontend | Adaptativo | Verde |101/101 aprobadas; 83,36 % líneas; navegación, sesión, reflow y persistencia complementadas con 87 E2E, 29 por navegador. |
| Seguridad/integridad del incremento integral | Adaptativo/transversal | Ámbar |Autorización, sesiones, comprobantes privados y persistencia probados. Persisten diez avisos contextuales de seguridad y dos regiones enfocables abiertos en Sonar, pipeline de los últimos cambios, TLS/secretos definitivos, lector manual, contraste residual de la nota geodésica y aceptación humana. |
| Presupuesto/cronograma/EVM | Predictivo | Rojo |Sin BAC aprobado/PV temporal/EV valorado/AC sustentado; no hay proyección económica defendible. |
| Cierre y satisfacción | Híbrido | Rojo |Sin acta/encuesta/transferencia aceptada; aceptación documental no registrada. |

## 3. Gráficos de Desempeño Predictivo y Ágil

### 3.1 Tendencias de Variación y Valor Ganado (Líneas)

**Imagen/gráfico EVM:** no disponible en los registros revisados. Faltan series PV/EV/AC por corte/base monetaria, aprobación BAC y periodos comparables. **Interpretación:** no se puede construir tendencia ni curva acumulada real con un presupuesto estimado o porcentajes de implementación. [EVM y fuentes faltantes](03%20Reporte%20de%20An%C3%A1lisis%20de%20Valor%20Ganado%20-%20EVM%20V_1_0_0.md).

### 3.2 Flujo Acumulado / Áreas Apiladas

**Imagen/gráfico de Flujo Acumulado:** no disponible; falta historial de transiciones o snapshots diarios auténticos. Una captura estática del tablero de 2024 no permite reconstruir CFD de 2026. **Interpretación:** no se cuantifica cuello de botella ni WIP temporal sin esa serie; obtener exportación vigente antes de graficar.

### 3.3 Relación Costo-Cronograma (SPI vs. CPI con tamaño CSI)

**Imagen/gráfico de Burbujas:** no disponible por falta de índices calculables. **Interpretación:** definir también CSI/escala con el evaluador antes de producirlo; no asumir una convención omitida por la plantilla ni inventar burbujas de desempeño.

### 3.4 Medidores de Estado (Gauges) / Gráficos de Barras

Resultados de la validación consolidada:

```mermaid
xychart-beta
    title "Casos aprobados y fallidos — validación consolidada"
    x-axis [Backend, Frontend, SW, E2E]
    y-axis "Casos" 0 --> 250
    bar [250, 101, 4, 87]
    bar [0, 0, 0, 0]
```

Primera serie aprobados; segunda fallidos. Respaldo accesible: backend 250/0 (misma suite en Linux/Windows), frontend 101/0, SW 4/0 y E2E 87/0; cero omitidas en estas suites. Los 14 B-08 ya están en backend. **Interpretación:** resultados favorables de pruebas, con aceptación funcional pendiente. 

250 casos backend aprobados tanto en Linux/Python 3.11.18 como en Windows/Python 3.14.8 (la misma suite, no 500 casos distintos); 101 frontend, 4 Service Worker y 87/87 E2E (29 por Chromium, Firefox y WebKit), sin fallos ni omisiones. Backend Linux: 90,77 % líneas, 75,87 % ramas y 87,68 % combinada; Windows: 90,46 % líneas, 76,01 % ramas y 87,38 % combinada. Frontend: 83,36 % líneas y 74,32 % ramas. SonarQube: gate aprobado, 85,2 % global y 87,0 % código nuevo. Las pruebas técnicas no sustituyen la aceptación del equipo. Las series de cronograma, costos y flujo requieren registros de origen.

La cobertura frontend de la validación final del 29/11/2026 se presenta a continuación.

Fuente: reporte Vitest/V8 de la ejecución local, con 101 pruebas aprobadas; la cobertura no es completa.

```mermaid
xychart-beta
    title "Cobertura frontend observada — 29/11/2026"
    x-axis [Lineas, Ramas, Sentencias, Funciones]
    y-axis "Cobertura (%)" 0 --> 100
    bar [83.36, 74.32, 80.52, 79.53]
```

Tabla accesible del gráfico: líneas 83,36 %, ramas 74,32 %, sentencias 80,52 %, funciones 79,53 %. Solo el gate de líneas (80 %) se evalúa como aprobado; no hay conformidad integral acreditada. Los 101 casos corresponden a pruebas de frontend; la cobertura no acredita conformidad integral.
