Entrega 4
=========

1.  Resolver el siguiente problema utilizando los métodos de búsqueda
    para problemas de satisfacción de restricciones (backtrack y
    min\_conflicts).
2.  Explicar de qué manera plantearon las restricciones del problema.

Problema
========

Se trata de una versión simplificada de un puzzle lógico que suele
aparecer en revistas de juegos, llamado \"batalla naval\". En el juego
el objetivo es ubicar una serie de barcos en un tablero, de forma que se
respeten las cantidades de piezas que debe haber en cada fila o columna
(las cantidades están especificadas en los bordes del tablero). Y no se
pueden ubicar barcos en las partes del tablero que ya están marcadas
como agua (azules). Pueden jugar una versión online del juego original
[acá](http://www.conceptispuzzles.com/index.aspx?uri=puzzle/battleships).

Vamos a resolver una versión un poco simplificada, en dos aspectos:
vamos a usar un tablero chico con menos barcos, y vamos a permitir que
los barcos estén en casilleros adyacentes (en el juego original siempre
tiene que haber espacios con agua entre los barcos. En nuestra versión
simplificada no es necesario).

El tablero que vamos a resolver es este:

![tablero](https://bitbucket.org/ucsedar/ia-catedra/raw/4cf343ad8e1e9766f4e5470b9006fc66c52afef7/batalla_naval.png)

**Consejo:** Hay dos formas muy diferentes de pensar los problemas en
los que hay que ubicar cosas en posiciones. Una es pensar las posiciones
como variables, y las cosas como valores. La otra es pensar las cosas
como variables, y las posiciones como valores. Cuando las cosas no van a
rellenar todas las posiciones posibles, la segunda opción (cosas como
variables, posiciones como valores) por lo general es **mucho** más
fácil de programar, y bastante más óptimo. Recuerden cómo resolvimos el
ejemplo de las reinas: las variables no eran las posiciones del tablero,
sino que elegimos como variables a las reinas, y los valores eran sus
posiciones.

Forma de entrega
================

-   Código en repositorio personal: archivo `entrega4.py` en la raíz
-   Respuestas en wiki personal: url `/Entrega4`
