Bomberobot
==========

Se planea construir un robot que sea capaz de salvar equipamento de un
depósito en caso de un incendio. El mismo deberá llevar todo el
equipamento valioso hacia la salida, antes de que las llamas consuman
ninguno de los aparatos, y dispondrá de un pequeño extintor para aliviar
las llamas mientras realiza la operación de rescate. Las llamas poco a
poco van subiendo la temperatura de los aparatos, y con el extintor el
robot puede temporalmente reducir dicha temperatura.

Debido a su propósito el robot será construido con materiales
resistentes al fuego, por lo que puede desplazarse por lugares
incendiados sin problemas. Pero el equipamento es frágil. A causa de la
frecuencia de los incendios los aparatos fueron diseñados para resistir
cierta temperatura, pero por encima de ese valor quedan dañados
permanentemente y son irrecuperables. El robot debe rescatarlos de las
llamas **antes** de que eso suceda.

Para probar la lógica del robot se desea simular su comportamiento en un
ambiente simplificado. Se divide al depósito en casilleros, uno de los
cuales es la salida. Los aparatos se ubican en esos casilleros (**sí**
puede haber más de un aparato en el mismo lugar), y el robot se mueve
por los casilleros de a uno por vez (el robot **también** puede estar en
el mismo casillero que los aparatos).

El robot simulado dispone de acciones simuladas de usar extintor,
moverse, y empujar aparato, con las siguientes limitaciones:

-   Puede empujar de a **un solo aparato** por vez. Por más que haya
    varios aparatos en un casillero, el robot mueve de a uno por acción,
    dejando el resto atrás.
-   Solo puede empujar un aparato que se encuentra en su **mismo**
    casillero.
-   Solo puede empujar un aparato hacia un casillero adyacente.
-   Cuando empuja un aparato, el robot se mueve junto con el aparato
    (ej: robot y aparato en posición (0, 2), el robot realiza la acción
    \"empujar el aparato a (0, 3)\", y por ende quedan ambos, el robot y
    el aparato, en la posición (0, 3)).
-   Al usar el extintor, enfría a **todos** los aparatos en la misma
    posición del robot.

Esta es una representación de cómo puede encontrarse el mundo en un
momento dado:

![image](https://i.imgur.com/XiiEFeB.png)

En el ejemplo se puede ver que en algunos casilleros hay aparatos, que
los mismos poseen distintas temperaturas, y que el robot puede
encontrarse en un casillero. En este momento el robot tiene la
posibilidad de empujar o enfriar el aparato que se encuentra en su
casillero.

Y se ve un aparato que ya fue rescatado, en la salida del depósito.

Temperatura:
============

En cada turno de la simulación (cada acción realizada por el robot), el
fuego hace subir de temperatura a todos los aparatos que **no** estén en
la salida (la salida es al aire libre).

Inicialmente los aparatos se encuentran a 300 grados, pero en cada turno
sus temperaturas suben 25 grados.

Un aparato puede resistir **hasta 500 grados** (incluidos) en el fuego,
luego se rompe y queda inutilizado.

Y cuando el robot utiliza su extintor, en un solo uso (una única acción)
reduce en 150 grados la temperatura de todos los aparatos que se
encuentran en su propia posición.

Posiciones iniciales
====================

Al inicio de las simulaciones, el robot siempre se encontrará en la
salida del depósito, que se encuentra en la posición (3,3) (el depósito
tiene dimensiones de 4x4 casilleros). Los aparatos en cambio, tendrán
posiciones al azar, porque en la realidad sus usuarios son gente
desordenada. Y la cantidad de aparatos es variable, definida al inicio
de cada simulación.

Objetivo
========

El robot debe salvar todo el equipamento. Solo se considera un éxito
cuando todos los aparatos han llegado a la salida antes de ser
destruidos. Recordar que los aparatos en la salida, no siguen subiendo
de temperatura.

Ejercicios:
===========

1.  Implementar la formulación del problema como problema de búsqueda
    tradicional para ser resuelto con SimpleAI, incluyendo definición de
    la clase problema y sus métodos: `cost`, `actions`, `result`,
    `is_goal` y `heuristic` (la heurística puede ser poco precisa, pero
    **debe** ser admisible).
2.  Ejecutar los siguientes métodos de búsqueda, y por cada uno indicar
    la cantidad de nodos visitados, la profundidad de la solución, el
    costo de la solución, y el tamaño máximo alcanzado por la frontera:

Las posiciones se expresan como (fila, columna), y la posición (0, 0) es
la esquina superior izquierda. En todos los casos, partir con aparatos
en (1, 2), (2, 0), y (3, 0). Recordar que el tablero tiene 4x4
casilleros, y la salida se encuentra en (3, 3).

-   Caso 1: Búsqueda en amplitud, en grafo
-   Caso 2: Búsqueda en profundidad, en grafo
-   Caso 3: Búsqueda avara, en grafo
-   Caso 4: Búsqueda A\*, en grafo

En el formato de entrega se explica qué hacer frente a casos de falta de
memoria, demasiado tiempo, o bucles infinitos.

Formato de entrega:
===================

La resolución del ejercicio debe realizarse en un archivo llamado
`entrega1.py`, que debe ser subido a la raíz del repositorio
git/mercurial del grupo.

El módulo debe tener una función llamada `resolver`, que reciba los
siguientes parámetros:

-   `metodo_busqueda`: el nombre del método de búsqueda a ejecutar, como
    string con nombres **exáctamente** iguales a los nombres de las
    funciones en SimpleAI (ej: `'astar'`, o `'breadth_first'`).
-   `posiciones_aparatos`: las posiciones en donde se encuentran los
    aparatos a rescatar. Es una lista de tuplas, cada tupla es una
    posición donde el primer elemento es un número representando la
    fila, y el segundo un número representando la columna.

Ejemplo:

``` {.sourceCode .python}
def resolver(metodo_busqueda, posiciones_aparatos):
    resultado = ...
    return resultado
```

Al llamar a esta función, se debe ejecutar la búsqueda especificada y
devolver el **nodo** resultante (no el estado, sino el **nodo**, lo que
devuelve el método de búsqueda de SimpleAI).

Las estadísticas deben subirse también al repositorio en un archivo
llamado `entrega1.txt` con una linea por cada caso, con el siguiente
formato para cada una:

``` {.sourceCode .}
numero_de_caso:cantidad_nodos_visitados,profundidad_solucion,costo_solucion,largo_maximo_frontera
```

Ejemplo:

``` {.sourceCode .}
1:100,23,10,50
2:60,20,8,40
3:-1,-1,-1,-1
4:...
...
```

Si alguno de los métodos quedó bloqueado en un bucle infinito, o se
quedaron sin memoria, o demoró más de 1 hora en ejecutarse, incluir la
linea en el archivo, pero con todos valores en -1, y agregar un segundo
archivo llamado `explicaciones1.txt` donde expliquen el motivo.

**Respetar** nombres de archivos, funciones, parámetros y tipos de datos
**exáctamente** como se dicen en este enunciado. Cualquier falla por no
respetar la interfaz definida, se considera no entregado.

Si quieren probar que lo están haciendo de manera correcta, pueden
descargar el script llamado `probar_entrega1.py` del repositorio de la
materia (directorio `2017`), y luego de posicionarlo en **el mismo**
directorio que su entrega, ejecutarlo de esta forma:

``` {.sourceCode .bash}
python3 probar_entrega1.py
```

Si eso no funciona, pueden estar seguros de que algo no están haciendo
bien. En los casos de error más comunes, el script puede explicarles lo
que están haciendo mal. En casos más raros, no tanto. **Recuerden que
pueden preguntar en el grupo todo lo que necesiten!**

Notas útiles:

-   Recuerden que para calcular las estadísticas, pueden usar los
    visores. El BaseViewer permite calcular estadísticas sin agregar
    ningún tipo de interacción manual durante la ejecución de los
    algoritmos, de esta forma:

``` {.sourceCode .python}
from simpleai.search.viewers import BaseViewer, astar, SearchProblem

class MiProblema(SearchProblem):
    # ...

visor = BaseViewer()
resultado = astar(MiProblema(inicial), viewer=visor)

print resultado # ...
print visor.stats  # esto les va a imprimir las estadísticas que necesitan
```

-   Los viewers son útiles para probar y visualizar cosas, encontrar
    problemas, etc. Pero **recuerden** desactivarlos para la versión
    entregada, de lo contrario cuando la corrección automática trate de
    llamar a los algoritmos, se va a quedar tildada esperando o va a
    demorar demasiado.
-   También **recuerden** que el módulo no debe ejecutar ninguna
    búsqueda al ser importado. Para ello, utilicen el \"truco\" del
    `if __name__ == '__main__':` que vimos en clases (está en el ejemplo
    del repo).
