Grupo 2
=======

Estado: **Aprobado**

Grupo 3
=======

Estado: **Aprobado**

-   Se agregan muchas restricciones innecesarias, entre pares de
    variables que no hace falta chequear.

Grupo 4
=======

Estado: **Aprobado**

-   No hace falta ese for para generar las variables de las
    restricciones. Por ejemplo, si desde el inicio saben que \'e\' y
    \'L\' están relacionadas con la restricción c\_1, para qué hacer un
    for? Directamente pueden agregar ((\'e\', \'L\'), c\_1) sin
    necesidad de recorrer todos los pares posibles y encontrar el par
    \'e\',\'L\'.

Grupo 5
=======

Estado: **No aprobado**

-   Los resultados que se generan con backtrack no respetan las
    restricciones planteadas en el problema, porque no están armando
    correctamente la lista de restricciones.
-   No hace falta ese for para generar las variables de las
    restricciones. Por ejemplo, si desde el inicio saben que \'e\' y
    \'L\' están relacionadas con la restricción c\_1, para qué hacer un
    for? Directamente pueden agregar ((\'e\', \'L\'), c\_1) sin
    necesidad de recorrer todos los pares posibles y encontrar el par
    \'e\',\'L\'. Empeorando esto, el loop que hacen ustedes no ve todos
    los pares en el orden que ustedes piensan. Itertools.combinations da
    todas las *combinaciones*, y no *permutaciones*. O sea, pasa una
    sola vez por cada par, no dos veces con el orden alterado. Por
    ejemplo, si pasa por (\'L\',\'e\') entonces no pasa por (\'e\',
    \'L\'), y entonces ustedes nunca agregarían la restricción
    involucrando a esas variables porque ustedes en el if esperan que
    vengan en ese orden.

Grupo 6
=======

Estado: **Aprobado**
