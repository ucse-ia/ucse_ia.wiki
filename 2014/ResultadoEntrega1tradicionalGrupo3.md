Funciona bien si se corrigen algunos problemas que tiene en los datos, y
la implementación es bastante clara.

La heurística tiene dos problemas:

-   suma la distancia de todas las ciudades infectadas desde la ciudad
    actual, cuando eso sobreestima los movimientos necesarios para
    moverse entre las ciudades que hay que desinfectar.
-   suma distancias en pixeles, que no están en la misma unidad de
    medida que el costo, que está medido en cantidad de acciones. Esto
    es lo que hizo que astar no sea óptimo, por ejemplo. Una forma
    simple de arreglar esto es midiendo la distancia máxima en pixeles
    de una acción, y dividiendo por eso.

Finalmente, la explicación del problema con depth\_first no es del todo
clara. Lo que en realidad sucedió es un bucle infinito.
