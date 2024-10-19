# Feedback por grupo

## Grupo 1

Integrantes.

* Marco Bonafede
* Ignacio Maidana

### TP1

**Nota**: Aprobado

**Observaciones**:

* Respetaron el formato y condiciones de entrega, pero el requirements tiene dependencias incluidas a partir de un freeze.
* Se debería haber estudiado mejor si la variable "modelo" aportaba algo, en lugar de quitarla directamente.
* No analizaron correlación entre las variables de entrada, y de éstas respecto a la variable a predecir.
* La validación de las hipótesis sobre los datos es un poco confusa, por ejemplo cuando se compara la distribución de los precios para las placas de video.
* No analizaron el uso de técnicas de reducción dimensional.
* No deberían haber usado test para seleccionar el algoritmo que funcionó mejor, sino utilizarla solamente para reportar la métrica esperable.


***

## Grupo 2

Integrantes.

* Federico Francesconi
* Facundo Schillino
* Andrés Karchesky

### TP1

**Nota**: Aprobado

**Observaciones**:
* Algunos gráficos son confusos, por ejemplo cuando analizan la distribución del consumo por cada país. En ese caso, es difícil comparar cada categoría de un país a otro, hubiese sido mejor un gráfico de barras agrupado.
* No se les ocurrió ninguna nueva variable para crear?
* La selección es correcta, pero podrían haber utilizado accuracy también dado que el desbalance es chico.
* La presentación de los experimentos está un poco desordenada. Estuvo bueno que hayan dejado todo lo que probaron, pero la comparativa se hace difícil de seguir y en algunos puntos no fue consistente (se probaron algunas variables para un modelo y otras para otro, etc.)


***

## Grupo 3

Integrantes.

* Marcos Bellotti
* Ignacio Lopez
* Lucas Trinchieri

### TP1

**Nota**: Aprobado

**Observaciones**:
* Respetaron el formato y condiciones de entrega, pero el requirements tiene dependencias incluidas a partir de un freeze.
* No está justificado por qué se quedan con unas variables en lugar de otras. Hubiese sido mejor que traten de dar alguna justificación a partir de los datos.
* Muy buen análisis de las variables independientes y su relación con la variable a predecir.
* Las hipótesis planteadas sobre los datos son cosas que se podrían responder con el análisis de las correlaciones directamente.
* No presentaron ningún hallazgo ni crearon ninguna variable nueva.
* No analizaron el uso de técnicas de reducción dimensional.
* Seleccionan el modelo en base al valor en train, verdad? En ese caso no es acertado. Deberían haber mirado validation, y comparar ese valor con train para detectar o no overfitting.
* Faltó la comparativa final para evaluar aciertos y errores del modelo, e intentar dar algunas conclusiones al respecto.


***


## Grupo 4

Integrantes.

* Mateo Tomas
* Eric Rolheiser
* Juan Ignacio Abarca

### TP1

**Nota**: Aprobado

**Observaciones**:
* Muy buen análisis de las variables independientes y su relación con la variable a predecir.
* Las hipótesis planteadas sobre los datos son cosas que se podrían responder con el análisis de las correlaciones directamente.
* No se les ocurrió ninguna nueva variable que se podría crear a partir de los datos?


***

## Grupo 5

Integrantes.

* Juan Cruz Cáceres
* Santiago Merlo
* Nicolás Domínguez

### TP1

**Nota**: Aprobado

**Observaciones**:
* Respetaron el formato y condiciones de entrega, pero el requirements no tiene las versiones.
* Los gráficos de cantidad de canciones por categoría respecto a la variable objetivo son confusos: se ve que en el top 20 de géneros hay aparentemente 15 canciones con alta popularidad para IDM, pero cuando analizan la distribución de esa categoría específicamente tiene menos de 5.
* Aplicar count vectorizer no tiene sentido para los artistas: qué tendría que ver Bob Marley con Bob Dylan?. Hacer One-hot encoding sobre el nombre completo del artista podría tener más sentido, o técnicas más avanzadas que se pueden encontrar implementadas [acá](https://contrib.scikit-learn.org/category_encoders/).
* No se analizó la correlación entre las variables de entrada, y entre ellas y el target.
* El hallazgo que plantean de sacar información extra de los artistas a partir de la distribución de caracteres del nombre es interesante, pero no lo terminaron haciendo.
* El valor final que reportan de la métrica y la metodología aplicada no son correctas. Por qué no usaron directamente el conjunto de test que habían separado previamente para reportar el valor final al cliente?. A su vez, hay una diferencia notoria en lo que reportan para este punto respecto a lo reportado previamente. Lo ideal hubiese sido que entrenen con train+validation y predigan en test para reportar ese valor final (así aprovechan todas las filas posibles en cada caso).

***

## Grupo 6

Integrantes.

* Matías Casale
* David Giovannini
* Emmanuel Schenoni

### TP1

**Nota**: Aprobado

**Observaciones**:
* Respetaron el formato y condiciones de entrega, pero el requirements tiene dependencias incluidas a partir de un freeze.
* El conjunto de datos tiene características que hacen dudar de su procedencia, indicando que probablemente se creó artificialmente.
* Las hipótesis planteadas sobre los datos son cosas que se podrían responder con el análisis de las correlaciones directamente.
* Dado que el dataset está balanceado hubiese tenido más sentido usar accuracy.
* Las variables eran en muchos casos binarias, no es necesario aplicar One-hot encoder porque eso genera en cada caso una variable extra que es innecesaria porque tiene correlación directa con la varible restante.
* Nunca utilizaron el dataset de test, que debería haberse usado para informar el valor final de la métrica.
* Faltó la comparativa final para evaluar aciertos y errores del modelo, e intentar dar algunas conclusiones al respecto.


***

## Grupo 7

Integrantes.

* Juan Carignano
* Pablo Fontanessi

### TP1

**Nota**: Aprobado

**Observaciones**:
* Respetaron el formato y condiciones de entrega, pero el requirements tiene dependencias incluidas a partir de un freeze.
* Es llamativo lo balanceadas que están algunas variables de entrada.
* Las hipótesis planteadas sobre los datos son cosas que se podrían responder con el análisis de las correlaciones directamente.
* Utilizaron el dataset de test como si fuese de validación. El objetivo era dejar un dataset de test para ser utilizado solamente para reportar el valor final de la métrica al cliente. Si usaban k-fold CV podían hacer una primera separación entre train y test, para utilizar train en la validación cruzada; pero test debería haber sido utilizado al final únicamente.
* Los diagramas de dispersión que muestran al final son muy llamativos, no hay valores intermedios?


***

## Grupo 8

Integrantes.

* Juan Aira
* Camila Rossa
* Guillermo Monier

### TP1

**Nota**: Aprobado

**Observaciones**:
* Respetaron el formato y condiciones de entrega, pero el requirements tiene dependencias incluidas a partir de un freeze.
* Hay algunas conclusiones que señalan que son poco precisas o erróneas directamente, como por ejemplo la distribución de la variable de salida respecto al género. Claramente la distribución no es igual en ambos casos.
* Hay una pregunta fundamental que no plantean: qué foto refleja el estado de cada empleado respecto a la variable a predecir? Es un histórico de empleados tomado a un momento dado o es una encuesta que se hace de forma recurrente?. Eso permitiría saber, en caso de hacer un modelo, cuando la predicción sea 1 saber si es un empleado que va a dejar la empresa en los próximos 6 meses, 1 año o 5 años.
* Muy bien por plantear un test de hipótesis!
* No es necesario aplicar un StandardScaler a una feature binaria (education_phd por ejemplo).
* La idea era aplicar técnicas de reducción dimensional para intentar condensar las variables y generar un nuevo conjunto de datos que pueda ser utilizado para entrenar. Si bien probaron las técnicas y generaron las visualizaciones, faltaron los experimentos con esos resultados.
* No está claro como seleccionaron el modelo final, para lo cuál deberían haber utilizado los resultados en el conjunto de validación (y comparar contra train para evaluar overfitting). La métrica a reportar al cliente sí debería ser la de test, pero solo una vez que se haya seleccionado el mejor modelo en base a validation y no antes
* La experimentación se hizo un poco difícil de seguir porque inicialmente probaron algunos modelos, luego pasaron a utilizar grid search y cambiaron los algoritmos, etc.


***

## Grupo 9

Integrantes.

* Luis Boschetto 
* Ulises Cravero
* Joaquin Oldani

### TP1

**Nota**: Aprobado

**Observaciones**:
* Respetaron el formato y condiciones de entrega, pero el requirements tiene dependencias incluidas a partir de un freeze.
* No hicieron un análisis individual de cada variable respecto a la variable objetivo.
* Respecto a los valores anómalos que encontraron en "amount": no se les ocurrió evaluar el porcentaje de esos casos que eran realmente fraude?
* Por qué no incluyeron la variable "amount" en la correlación?
* Sobre la segunda hipótesis: si bien es cierto que no se cumple en todos los casos lo que plantea, la distribución cambia respecto a los datos originales, por lo que podría haber cierta tendencia a existir fraudes en transacciones de mayor monto.
* Es raro que la variable que plantean como nueva no haya sido sometida a una validación previa: por qué creen que tiene sentido?
* No está claro el valor final que utilizaron para reportar al cliente.
* El diagrama de dispersión del final ofrece muy poco valor, a sabiendas del desbalance que existe en los datos hubiese estado bueno que seleccionen algunos casos de error puntualmente para ver evaluar si notan algo puntualmente.

***

## Grupo 10

Integrantes.

* Mateo Sotelo
* Ignacio Zbrun

### TP1

**Nota**: Aprobado

**Observaciones**:
* Respetaron el formato y condiciones de entrega, pero el requirements tiene dependencias incluidas a partir de un freeze.
* Para muchas variables de entrada no analizaron cómo es la distribución de la variable a predecir.
* No analizaron la existencia de nulos, por qué utilizar un imputer?. Por otro lado, la forma de detectar outliers parece bastante subjetiva en el análisis inicial, hubiese sido esperable que utilicen al menos el criterio del rango intercuartilico; tampoco analizaron la eliminación de outliers para todas las variables. Luego vimos que está en la experimentación, pero sería bueno que lo hayan incluido en la parte inicial también.
* No listaron las preguntas a realizar al dueño o encargado de los datos.
* No analizaron la correlación existente entre las variables de entrada, y entre ellas con la variable de salida.
* Las hipótesis planteadas sobre los datos son cosas que se podrían responder con el análisis de las correlaciones directamente.
* No plantearon ningún hallazgo o descubrimiento sobre los datos. En este punto se esperaba que puedan marcar alguna situación notoria en los datos que podría derivar, por ejemplo, en alguna regla o condición que sirva para filtrar de una manera clara ejemplos positivos de negativos. Está relacionado con las hipótesis a plantear, aunque podría ser alguna situación rara, etc.
* Mirar solo precision es peligro porque podría estar funcionando muy bien, pero solo decir **True** en 5 casos. Es común a partir de esto utilizar F1-score, para priorizar también recall.
* Por qué usaron gridsearch solo con algunos modelos y no con todos?
* No es necesario aplicar un OneHotEncoder a una feature binaria (gender por ejemplo).
* Por qué seleccionaron 2 dimensiones solamente?. Tal vez fue demasiado ambicioso, hubiese sido interesante que analicen un poco cuánta varianza se captura de acuerdo a cada componente y tomar una decisión más informada.
* No está bien balancear el conjunto de validación y test, solo es factible en el conjunto de train. De otra forma estamos sesgando el cálculo de los resultados reales (que es lo que nos interesa medir bien).