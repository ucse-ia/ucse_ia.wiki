Funciona, la implementación es medianamente clara, se podrían
simplificar algunas cosas.

Tiene un problema que en este caso particular no impidió que lleguen a
una solución correcta, pero que en otros casos podría impedirlo: ustedes
decidieron que cada pieza vaya en una columna diferente, pero para este
problema eso no es una decisión válida. En este probema hay piezas que
tranquilamente pueden ir en la misma columna, por ejemplo: dos alfiles,
un alfil y un caballo, un caballo y el rey, etc. Y ustedes no saben de
antemano si no dejando que eso pase, se puede encontrar solución o no,
así que tienen que dejar que el problema lo haga.

Ustedes limitaron incorrectamente las posiciones de las piezas forzando
a que vayan todas en columnas separadas, y de suerte encontraron
solución, pero con otros conjuntos de piezas podrían no encontrarla si
la solución necesita que alguna pieza esté en la misma columna que otra.

Y otro problema: las restricciones del rey y del caballo no funcionan
correctamente. Por ejemplo, la rel dey, si la otra pieza está en la
misma columna y en la fila de arriba, la restricción dice que no se
comen.
