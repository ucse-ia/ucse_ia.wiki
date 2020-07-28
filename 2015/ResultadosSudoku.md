**Aclaración:** los estados de aprobado y no aprobado en esta entrega
son \"ficticios\". No era una entrega necesaria para regularizar la
materia, sino solo una práctica opcional para los que querían intentar
resolverla. La \"nota\" es una evaluación para que puedan saber cómo les
hubiera ido en una entrega real con como resolvieron ese ejercicio.

Santiago Chiabotto y Grupo 2
============================

(misma corrección para ambas resoluciones)

Estado: **Aprobado**

-   La resolución es correcta, pero tienen un gran problema por el cual
    demora bastante más de lo debido: se chequean muchas restricciones
    innecesarias. Por ejemplo, se agregan 3 restricciones entre las
    variables (1, 1) y (3, 4) (por tomar un par random de ejemplo) para
    verificar que no tengan el mismo valor si están en la misma fila, en
    la misma columna, y en el mismo cuadrado. Pero no hace falta
    chequear esas 3 restricciones para ese par cada vez que se les
    asigne valores, porque nunca van a estar en la misma fila, columna o
    cuadrado. Directamente no deberían agregarse las restricciones para
    los pares que no se relacionan, y de esa forma se chequearían
    cientos de restricciones menos cada vez que se asigna un valor. Las
    restricciones en sí solo deberían chequear que los valores sean
    diferentes, y la lógica se pondría a la hora de armar los pares de
    variables para las restricciones: o sea, crear diff(a, b) para cada
    a y b que estén en la misma fila, para cada a y b que estén en la
    misma columna, y para cada a y b que están en el mismo cuadrado. Son
    cientos de restricciones menos, redundando en mucho menos tiempo de
    ejecución :)

Grupo 4
=======

No está terminado, no?
