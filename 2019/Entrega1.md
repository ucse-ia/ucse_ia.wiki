Piratas Inteligentes
====================

Un grupo de piratas desea robar una copia de un mapa del tesoro. El mapa
está escondido en una isla, pero el mismo está custodiado por una flota
de barcos de la naval francesa.

Como los piratas se encuentran en inferioridad de condiciones, tienen
que planificar muy cuidadosamente su accionar, de forma de que algún
barco pirata logre llegar a la isla, copiar el mapa, y luego escapar sin
ser hundido (volviendo a la isla pirata).

Como se trata de una misión peligrosa, saben que no todos los barcos
piratas van a sobrevivir. Pero están dispuestos a correr el riesgo con
tal de que alguno logre llevarse una copia del mapa. Incluso por
camaradería, algunos están dispuestos a sacrificarse si eso permite que
otro barco pueda lograr el objetivo.

Esta es la disposición inicial de los barcos piratas alrededor de la
isla pirata, la isla francesa con las copias del mapa, y los barcos
franceses que la custodian:

![image](https://i.imgur.com/238o9Sz.png)

Los barcos piratas son los barcos de color negro, y los franceses los
barcos de color rojo.

En cada turno, solo un barco pirata puede moverse (no hace falta que sea
siempre el mismo), y los movimientos son solo a casilleros adyacentes.
Pero:

-   Si cae en un casillero que estaba ocupado por un barco francés,
    ambos inician un terrible combate que termina con los dos barcos
    hundidos (el barco pirata ya no puede seguir participando de la
    misión, y el barco francés ya no custodia ese casillero).
-   Si cae en el casillero de la isla, el barco pirata roba
    inmediatamente una copia del mapa y a partir de ese momento la lleva
    consigo (hay muchas copias del mapa y los piratas también saben
    copiar mapas a mano, por lo que si varios barcos piratas llegan a la
    isla, todos van a poder irse con una copia. No es una cantidad
    limitada).

Los barcos franceses tienen ordenes de custodiar la isla a toda costa,
por lo que no perseguirán a los piratas, se mantendrán fijos en sus
posiciones.

Objetivo
========

El objetivo es que alguno de los barcos piratas logre llegar a la isla,
robar una copia del mapa, y luego escapar hasta la isla pirata (esquina
inferior izquierda).

Con que 1 barco pirata logre el objetivo, es suficiente! No importa
cuántos otros se hundan en el proceso. El mapa es así de valioso.

Ejercicios:
===========

1.  Implementar la formulación del problema como problema de búsqueda
    tradicional para ser resuelto con SimpleAI, incluyendo definición de
    la clase problema y sus métodos: `cost`, `actions`, `result`,
    `is_goal` y `heuristic` (la heurística puede ser poco precisa, pero
    **debe** ser admisible).
2.  Ejecutar los siguientes métodos de búsqueda con el ejemplo de
    posiciones iniciales, y por cada uno indicar la cantidad de nodos
    visitados, la profundidad de la solución, el costo de la solución, y
    el tamaño máximo alcanzado por la frontera:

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
    funciones en SimpleAI. Ejemplo: `'astar'`, o `'breadth_first'`.
-   `franceses`: una lista de posiciones de los barcos franceses,
    expresada como tuplas de `(fila, columna)`. Ejemplo:
    `[(0, 0), (1, 2), (4, 1)]` (tres barcos franceses).
-   `piratas`: una lista de posiciones de los barcos piratas, expresada
    como tuplas de `(fila, columna)`. Ejemplo: `[(4, 4), (4, 3)]` (dos
    piratas).

Ejemplo:

``` {.sourceCode .python}
def resolver(metodo_busqueda, franceses, piratas):
    resultado = ... (usando estado inicial con los franceses y piratas en las posiciones pedidas)...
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
materia (directorio `2019`), y luego de posicionarlo en **el mismo**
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
