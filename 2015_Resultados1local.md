Grupo 1
=======

Estado: **NO aprobado**

-   Result hace cosas randoms, lo que no está bien. Las acciones
    deberían ser determinísticas, es decir, la misma acción aplicada
    sobre el mismo estado debería dar siempre el mismo resultado, los
    algoritmos que vimos en búsqueda requieren de eso como condición
    para funcionar correctamente, como explicamos en clases.
-   La función resolver falla (tira un error) con cualquier método de
    los pedidos que no sea hill climbing, por uso de una variable
    inexistente.
-   En el archivo de estadísticas hay un método de búsqueda extra que no
    fue pedido.

Grupo 2
=======

Estado: **Aprobado**

Grupo 3
=======

Estado: **Aprobado**

-   Hay un typo en el archivo de estadísticas:
    hill\_climbing\_random\_restart, sin la s del final.

Grupo 4
=======

Estado: **Aprobado**

-   No deberían usar un enfoque donde el estado se vaya construyendo y
    tenga un tope de cantidad de acciones sucesivas (4 en su caso), ya
    que eso arruina todas las ventajas que nos da hacer búsqueda local
    de seguir intentando cambios aprovechando usar más tiempo de
    ejecución cuando lo tenemos. Incluso el generate random state en el
    caso de ustedes no tiene sentido, ya que de esa forma siempre se
    genera un estado random sin chequear restricciones, pero que se
    asume correcto (value suma todos sus precios), y donde no hay más
    acciones disponibles porque ya tiene 4 items.

Grupo 5
=======

Estado: **Aprobado**

-   La función value tiene un bug: cuando hay un conflicto, resetea todo
    el value que viene sumando a 0 en medio del loop, en lugar de solo
    restar el value del item en conflicto. Si el conflicto estaba al
    final, por ejemplo, el value total queda en 0 a pesar de que hay
    otros items que no están en conflicto. No hace que el programa
    falle, pero le complica un poco llegar a la solución, castigando por
    \"mala suerte\" de más a algunos estados.

Grupo 6
=======

Estado: **Aprobado**

-   No está muy bueno intentar forzar la falta de conflictos en actions,
    es preferible permitir acciones que lleven a estados con conflictos,
    y penalizar esos problemas en value(). Además con el enfoque de
    ustedes, no permiten hacer cambios que podrían ser buenos, como
    sacar un item que conflictue con shadowblade y agregar shadowblade
    en su lugar.

Grupo 8
=======

Estado: **NO aprobado**

-   No fue entregado.
