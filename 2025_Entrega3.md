# Predicción del precio de cierre de Bitcoin

## Introducción
Este trabajo tiene como objetivo aplicar los conocimientos adquiridos en la materia para desarrollar un sistema de aprendizaje automático capaz de predecir la evolución del precio de un activo financiero volátil. Para esto vamos a trabajar con datos históricos (y futuros 🙂) del precio de Bitcoin (BTC) con el objetivo de estimar su valor de cierre en los días subsiguientes.
Este ejercicio busca fomentar la investigación, la experimentación con diferentes modelos y técnicas de preprocesamiento de datos, y el trabajo en equipo para resolver un problema complejo del mundo real.

## Objetivo
Desarrollar un sistema que, utilizando datos históricos, sea capaz de predecir el precio de cierre diario de Bitcoin (BTC-USD) para los próximos 7 días.
Los grupos deberán tomar decisiones fundamentadas sobre qué variables de entrada utilizar, qué modelos de predicción evaluar y cómo estructurar la salida final del sistema.

## Fuente de datos
El valor de referencia (variable de salida) que se utilizará es el provisto por [Yahoo Finance](https://finance.yahoo.com/quote/BTC-USD/history).

Para facilitar el acceso a estos datos, se recomienda utilizar la librería de Python yfinance: https://pypi.org/project/yfinance/

A modo de ejemplo, a continuación se presenta una tabla con datos de ejemplo tomados de dicha fuente:

|    Date    |    Close   |    High    |     Low    |    Open    |    Volume   |
|:----------:|:----------:|:----------:|:----------:|:----------:|:-----------:|
| 2025-08-01 | 113320.085 | 116060.773 | 112724.445 | 115738.953 | 91294530181 |
| 2025-08-02 | 112526.914 | 114021.601 | 112005.765 | 113320.390 | 56870866000 |
| 2025-08-03 | 114217.671 | 114747.421 | 111943.804 | 112525.804 | 48099615826 |
| 2025-08-04 | 115071.882 | 115729.468 | 114130.406 | 114223.921 | 35783028986 |
| 2025-08-05 | 114141.445 | 115117.437 | 112701.109 | 115072.187 | 61039182286 |


## Tarea de predicción
El sistema debe poder generar como salida para un día determinado el precio de cierre estimado para los próximos 7 días. La predicción para un período de 7 días deberá ser generada, como máximo, el día anterior al inicio de dicho período a las 23:59 UTC. Este punto es importante debido a que delimita fuertemente la información disponible que podrá ser utilizada para construir las variables de entrada al modelo.

**Ejemplo**: El sistema debería generar hasta el domingo 17 de agosto a las 23:59 UTC (20:59, hora de Argentina), las predicciones de los precios de cierre para el lunes 18, martes 19 y así hasta el domingo 24 de agosto inclusive.

## Entregables
El trabajo práctico se evaluará a través de los siguientes elementos:
1. Repositorio de código: Un repositorio (en GitHub) con acceso para los docentes, que contenga todo el código y material de trabajo. La estructura es libre, pero se sugiere organizarlo en carpetas que reflejen el proceso, como por ejemplo:
> * `/analisis_exploratorios`: Notebooks o scripts con el análisis inicial de los datos.
> * `/experimentos`: Código utilizado para entrenar, evaluar y comparar diferentes modelos.
> * `/resultados`: Scripts para generar las predicciones finales y cualquier otro resultado relevante.

2. Documento de memoria técnica: Un documento en formato PDF de no más de 2 páginas que resuma el trabajo realizado. Este archivo debe estar dentro del repositorio bajo el nombre memoria_TP_ML_grupo_X.pdf (reemplazando X por el número de grupo). El contenido mínimo es:
> * Integrantes del grupo.
> * Descripción de los datos y variables de entrada seleccionadas.
> * Detalle del preprocesamiento realizado sobre los datos.
> * Modelos evaluados y los puntos más importantes observados durante la experimentación. Se requiere al menos evaluar 3 modelos diferentes y realizar una búsqueda de hiperparámetros para los mismos. Todo este proceso debe quedar documentado en los notebooks. 
> * Explicación de la estrategia para generar la predicción de los 7 días (¿un solo modelo, siete modelos diferentes, un modelo que predice la secuencia completa, etc.?).
> * Evaluación de los distintos modelos y descripción del error esperable para el sistema.
> * Conclusiones.

3. Carga de resultados: Durante un período de pruebas de 7 días, cada grupo deberá cargar diariamente las predicciones para los 7 días siguientes. Esto significa que cada día se subirán 7 valores, completando un total de 49 predicciones al final de la semana. [Enlace](https://forms.gle/rrxHpLVwZiL73Tsw7) al formulario para la carga de las predicciones.

**Importante**: La calidad o precisión de las predicciones no será un factor determinante en la calificación del trabajo. El objetivo es evaluar el proceso y la metodología aplicada.

## Competencia amistosa 🏆
Con las predicciones cargadas por cada grupo, los docentes generarán una planilla de seguimiento diaria. Esta planilla servirá como una "competencia" amistosa para que puedan visualizar el nivel de acierto de sus modelos en comparación con los de sus compañeros, fomentando un ambiente de aprendizaje colaborativo.

## Grupos y fechas importantes
* Grupos: Deberán estar conformados por 3 o 4 integrantes. La conformación de los grupos deberá ser notificada en el grupo de Google de la cátedra antes del 04/09 a las 23:59. Cada grupo se autoasignará un número correlativo según el orden en que se anuncie.
* Fecha tope de entrega del repositorio: Jueves 16 de octubre a las 23:59 (hora de Argentina).
* Período de carga de predicciones: Desde el viernes 17 de octubre hasta el jueves 23 de noviembre, inclusive. El formulario para realizar la carga de predicciones será compartido en las próximas semanas.

## Aclaraciones importantes
* Las predicciones generadas tanto en el repositorio como las cargadas durante la semana de pruebas deben ser producto de modelos propios desarrollados por el grupo. No está permitida la utilización directa de modelos pre-entrenados de terceros, APIs de predicción externas u otras herramientas que resuelvan el núcleo del problema.
* Existe mucho material disponible para investigar y aprender sobre el tema. Dejamos un artículo científico de revisión que aporta una introducción al problema, así como un repaso de la literatura científica existente, diferenciando entre los principales enfoques aplicados con sus respectivas ventajas y desventajas.

Ahmed M. Khedr, Ifra Arif, Pravija Raj P, Magdi El-Bannany, Saadat M. Alhashmi, Meenu Sreedharan. Cryptocurrency price prediction using traditional statistical and machine-learning techniques: A survey. Intell Sys Acc Fin Mgmt. 2021;28:3–34. 2021.

_**Nota**_: si no consiguen acceso al documento nos avisan y se lo compartimos.

### **Disclaimer**: El equipo docente **no recomienda, bajo ningún punto de vista, la utilización de Bitcoin ni de cualquier otro criptoactivo o instrumento financiero como elemento de inversión y/o ahorro**. El uso de estos datos tiene fines puramente académicos y busca ser un medio para el aprendizaje y la aplicación de los temas vistos en la materia.

