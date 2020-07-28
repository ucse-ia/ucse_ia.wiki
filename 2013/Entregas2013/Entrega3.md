Entrega 3
=========

1.  Resolver el siguiente problema utilizando los métodos de búsqueda
    local (hill\_climbing y sus variantes, beam, simulated\_annealing).
2.  Comparar los resultados y estadísticas obtenidos por cada algoritmo
    en **varias** ejecuciones de cada uno, y expresar conclusiones.

Problema
========

Se trata de un juego matemático simple, que consiste en una grilla de
3x3 en la que debemos ubicar los números del 1 al 9 (sin repetir),
intentando que el tablero sea lo más multisumageneo posible (es una
palabra inventada, parecida a \"homogeneo\", pero la inventé yo, así que
no la busquen porque no creo que encuentren nada útil).

Cómo se mide la multisumageneidad de un tablero? De esta forma:

1.  calculamos la multiplicación de los 3 números de cada fila y columna
2.  sumamos los resultados de las 3 filas por un lado, y sumamos los
    resultados de las 3 columnas por el otro
3.  calculamos la diferencia entre esas dos sumas. Cuanto menor sea la
    diferencia (es decir, cuanto más parecidas den las sumas), más
    multisumageneo es el tablero.

Ejemplo:

  --- --- ---
  1   2   3

  4   5   8

  6   7   9
  --- --- ---

-   filas:
    -   fila 0 = 1 \* 2 \* 3 = **6**
    -   fila 1 = 4 \* 5 \* 8 = **160**
    -   fila 2 = 6 \* 7 \* 9 = **378**
    -   suma filas = 6 + 160 + 378 = **544**
-   columnas:
    -   columna 0 = 1 \* 4 \* 6 = **24**
    -   columna 1 = 2 \* 5 \* 7 = **70**
    -   columna 2 = 3 \* 8 \* 9 = **216**
    -   suma columnas = 24 + 70 + 216 = **310**
-   diferencia entre suma filas (544) y suma columnas (310): **234** (en
    valor absoluto)

Este tablero entonces tiene un valor de multisumageneidad muy alto, 234,
lo que es **malo**. El objetivo es encontrar el tablero con menor valor
de multisumageneidad posible (y no existen valores negativos, recuerden
que es la distancia entre las dos sumas, con lo que no pueden estar a
\"-20\" de distancia, la menor distancia teórica sería 0).

Forma de entrega
================

-   Código en repositorio personal: archivo `entrega3.py` en la raíz
-   Respuestas en wiki personal: url `/Entrega3`
