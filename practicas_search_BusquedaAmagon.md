La empresa Ámagon posee un depósito con 6 racks para el almacenamiento de cajas que es capaz de, una vez que una caja es colocada en la posición correspondiente, elevarla y guardarla en el compartimento establecido. En este momento la empresa adquirió un robot para automatizar también la distribución de cajas desde el punto de entrada/salida del depósito hasta la celda correspondiente en la base del rack. La distribución del depósito puede verse en la figura.

En la figura las casillas grises son los estantes y las blancas son corredores por donde puede circular el robot. Además puede verse el punto de Entrada/Salida que es desde donde comienza a operar el robot y puntas de flecha que indican el punto donde depositar una caja para que la misma sea almacenada en la celda contigua a la izquierda. Por ejemplo, si una caja es dejada en la celda (0, 3), la caja es automáticamente almacenada en el rack 1, columna 0 (Cada rack tiene 3 columnas, la 0 es la que aparece más arriba en el plano de planta).

El robot puede cargar hasta 2 cajas a la vez, estando él mismo situado en la posición E/S. Además, el robot se puede mover a celdas adyacentes y puede soltar una caja cuando la misma está en la posición deseada.  

Lo que se desea determinar, dada un lista de cajas a guardar, es los movimientos que debe hacer el robot para que las cajas queden correctamente almacenadas. La lista de cajas tiene la siguiente forma [ (‘C1’, (0, 3)), ...}], donde ‘C1’ es el id de la caja y (0, 3) la fila y columna donde el robot debe posicionar la caja para su guardado. Demás está decir que se desea minimizar la cantidad de movimientos que el robot debe realizar. 

Plantee el problema como un problema de búsqueda tradicional informada, definiendo (programando en python y agregando comentarios explicativos): estado inicial, funciones actions, result, cost, is_goal y heuristic. La heurística puede ser poco precisa, pero debe ser admisible. 

![Alt text](https://bytebucket.org/ucsedaria/ia-catedra/wiki/practicas/amagon.png)

[Solución completa](https://bitbucket.org/ucsedaria/ia-catedra/src/default/practicas/amagon_busqueda.py)