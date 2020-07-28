La implementación es medianamente clara, aunque excesivamente compleja
para cosas que eran muy simples (más detalles abajo). Pero devuelve
resultados incorrectos para la mayoría de los algoritmos, por llevar y
alterar variables globales en lugar de trabajar sobre el estado. En
clases explicamos por qué esto no debe hacerse, y vamos a repasarlo al
revisar los trabajos en el curso.

Además de eso, nunca realiza acciones de curar, solo mueve el personaje
por el mapa, lo que no es correcto (el objetivo era curar las ciudades
infectadas).

Esto invalida también las estadísticas obtenidas.

La heurística tiene dos problemas:

-   suma la distancia de todas las ciudades infectadas desde la ciudad
    actual, cuando eso sobreestima los movimientos necesarios para
    moverse entre las ciudades que hay que desinfectar.
-   suma distancias en pixeles, que no están en la misma unidad de
    medida que el costo, que está medido en cantidad de acciones. Esto
    es lo que hizo que astar no sea óptimo, por ejemplo. Una forma
    simple de arreglar esto es midiendo la distancia máxima en pixeles
    de una acción, y dividiendo por eso.

Las cosas en las que se complicaron:

-   el cálculo de distancia
-   is\_goal hace algo rarísimo con dos diccionarios y varios loops, que
    se puede resumir en 3 líneas de código que simplemente recorran un
    dict y vean si todas las keys son 0
