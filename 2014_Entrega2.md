8-piezas
========

En este ejercicio vamos a desarrollar un programa con inteligencia
artificial, que resuelva un problema bastante parecido al de las
8-reinas: las 8-piezas.

Este programa debe ser capaz de ubicar 8 piezas específicas de ajedrez
en un tablero estándar (8x8), sin que ninguna pieza ataque a otra. La
lista de piezas es la siguiente (que se corresponde con las piezas que
un jugador tiene al inicio del partido, excluyendo los peones):

-   una reina
-   un rey
-   2 alfiles
-   2 caballos
-   2 torres

Ejercicios:
===========

1.  Implementar la formulación del problema como problema de
    satisfacción de restricciones para ser resuelto con SimpleAI,
    incluyendo todo lo necesario para la utilización de la clase CSP.
2.  Ejecutar el método de búsqueda `backtrack` e indicar el resultado
    obtenido con las siguientes configuraciones de heurísticas:

-   sin heurísticas
-   solo con `MOST_CONSTRAINED_VARIABLE` para la selección de la
    variable
-   solo con `HIGHEST_DEGREE_VARIABLE` para la selección de la variable
-   solo con `LEAST_CONSTRAINING_VALUE` para la selección del valor
-   con `MOST_CONSTRAINED_VARIABLE` para la selección de la variable con
    `LEAST_CONSTRAINING_VALUE` para la selección del valor
-   con `HIGHEST_DEGREE_VARIABLE` para la selección de la variable con
    `LEAST_CONSTRAINING_VALUE` para la selección del valor

3.  Ejecutar el método de búsqueda CSP local `min_conflicts` e indicar
    el resultado obtenido, con 1000 iteraciones como límite.

Formato de entrega:
===================

La resolución del ejercicio debe realizarse en un archivo llamado
`entrega2.py`, que debe ser subido a la raíz del repositorio
git/mercurial del grupo.

El módulo debe tener una función llamada `resolver`, que reciba los
siguientes parámetros:

-   `metodo_busqueda`: el nombre del método de búsqueda a ejecutar, como
    string con nombres **exáctamente** iguales a los nombres de las
    funciones en SimpleAI (`'backtrack'`, o `'min_conflicts'`).
-   `heuristica_variable`: la heurística para la selección de la
    variable (se va a pasar la constante de SimpleAI, que pueden
    directamente pasarle al método de búsqueda si es backtrack).
-   `heuristica_valor`: la heurística para la selección del valor (se va
    a pasar la constante de SimpleAI, que pueden directamente pasarle al
    método de búsqueda si es backtrack).

Al llamar a esta función, se debe ejecutar la búsqueda y devolver el
estado resultante (lo que devuelve el método de búsqueda de SimpleAI).

Los resultados deben subirse también al repositorio en un archivo
llamado `entrega2.txt` con una linea por cada método, con el siguiente
formato para cada una:

``` {.sourceCode .}
nombre_metodo:heuristica_variable,heuristica_valor,estado_resultante
```

Donde se usa `None` para aquellos valores que son vacíos.

Ejemplo:

``` {.sourceCode .}
backtrack,None,None,{'rey': (0, 0), 'reina': (1, 2), ...}
backtrack,MOST_CONSTRAINED_VARIABLE,None,{'rey': (0, 0), 'reina': (1, 2), ...}
backtrack,MOST_CONSTRAINED_VARIABLE,LEAST_CONSTRAINING_VALUE,{'rey': (0, 0), 'reina': (1, 2), ...}
...
min_conflicts,None,None,{'rey': (0, 0), 'reina': (1, 2), ...}
...
```

**Respetar** nombres de archivos, funciones, parámetros y tipos de datos
**exáctamente** como se dicen en este enunciado. Cualquier falla por no
respetar la interfaz definida, se considera no entregado.
