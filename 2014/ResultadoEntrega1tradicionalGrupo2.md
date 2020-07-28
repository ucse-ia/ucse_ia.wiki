La implementación es clara, pero devuelve resultados incorrectos para la
mayoría de los algoritmos, por llevar y alterar variables globales en
lugar de trabajar sobre el estado. En clases explicamos por qué esto no
debe hacerse, y vamos a repasarlo al revisar los trabajos en el curso.

Esto invalida también las estadísticas obtenidas.

La heurística tiene un problema:

-   suma la distancia de todas las ciudades infectadas desde la ciudad
    actual, cuando eso sobreestima los movimientos necesarios para
    moverse entre las ciudades que hay que desinfectar.
