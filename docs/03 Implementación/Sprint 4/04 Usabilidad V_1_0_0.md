# Evaluación cuantitativa de usabilidad

**Proyecto:** EcoLogística Huancayo  
**Versión:** 1.1.1  
**Fecha:** 29/11/2026

## 1. Ficha técnica

Instrumento: System Usability Scale (SUS), diez ítems con escala Likert de 1 a 5: 1 = totalmente en desacuerdo; 5 = totalmente de acuerdo. Se propone una muestra mínima de cinco participantes con perfiles de operador, conductor, administrador, gerente y auditor. No se han recibido respuestas reales; la muestra observada es n = 0.

El cuestionario se aplica inmediatamente después del recorrido, sin orientar las respuestas. Se registran códigos anónimos, perfil, dispositivo, fecha y dificultades. Los datos personales de los participantes no se incluyen en los resultados públicos.

Tareas previas:

1. Iniciar sesión y reconocer las funciones permitidas del perfil.
2. Registrar o consultar flota e importar un archivo de pedidos según los permisos.
3. Generar o consultar una ruta y encontrar la ETA y ventana de una parada.
4. Confirmar una entrega durante una desconexión y verificar la sincronización.
5. Consultar indicadores y descargar el reporte permitido.

## 2. Cuestionario

Traducción de trabajo de los diez ítems de [Brooke, SUS (1996)](https://hci-studies.org/methods-and-measures/downloads/SUS_Brooke1996.pdf). El equipo debe mantener la misma formulación durante toda la aplicación.

| Ítem | Afirmación | Respuesta |
|---|---|---|
| 1 | Me gustaría utilizar este sistema con frecuencia. | Entero de 1 a 5 |
| 2 | El sistema me resulta innecesariamente complejo. | Entero de 1 a 5 |
| 3 | Considero que el sistema es fácil de usar. | Entero de 1 a 5 |
| 4 | Necesitaría ayuda de una persona técnica para utilizarlo. | Entero de 1 a 5 |
| 5 | Las funciones del sistema están bien integradas. | Entero de 1 a 5 |
| 6 | Encuentro demasiadas inconsistencias en el sistema. | Entero de 1 a 5 |
| 7 | La mayoría de las personas aprendería a usarlo rápidamente. | Entero de 1 a 5 |
| 8 | El sistema me resulta engorroso de utilizar. | Entero de 1 a 5 |
| 9 | Me siento seguro al utilizar el sistema. | Entero de 1 a 5 |
| 10 | Necesito aprender muchas cosas antes de comenzar a utilizarlo. | Entero de 1 a 5 |

## 3. Resultados cuantitativos

| Muestra observada | Respuestas brutas | Puntajes individuales | Promedio global |
|---|---|---|---|
| 0 participantes | No se han recibido cuestionarios. | No calculables. | No calculable. |

Para cada participante: sumar `(respuesta − 1)` en los ítems impares y `(5 − respuesta)` en los pares; multiplicar la suma por 2,5. El resultado está entre 0 y 100 y no representa un porcentaje de tareas exitosas. El promedio global es la suma de puntajes individuales dividida entre el número de respuestas completas. No se imputan respuestas ausentes.

El archivo CSV de captura utiliza las columnas `participante,rol,q1,q2,q3,q4,q5,q6,q7,q8,q9,q10`. El cálculo reproducible se realiza con `python scripts/calculate_sus.py respuestas.csv`.

## 4. Análisis e interpretación

Se adopta el umbral de aceptación de 68 exigido por la consigna. Para comunicar grados se define la siguiente convención descriptiva del proyecto, sin presentarla como una escala normativa universal: A ≥ 90; B ≥ 80 y < 90; C ≥ 68 y < 80; D ≥ 51 y < 68; F < 51.

No se asigna un grado al producto mientras no existan respuestas. La verificación técnica del 29/11/2026 confirmó controles principales de 48 px, agrupación de puntos, contraste del panel/atribución, foco y navegación de teclado, árbol accesible y reflow equivalente 200/400 %. Se reservaron espacios de carga en dashboard, pedidos y conductor para reducir saltos visuales y evitar estados vacíos engañosos. La cola y el progreso se recuperan tras 503, reconexión WebSocket y reautenticación, sin duplicados. Estas mejoras técnicas no sustituyen la opinión de usuarios finales.

[← Volver al README principal](../../../README.md)
