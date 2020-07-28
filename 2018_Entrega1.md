Rescate sobre hielo
===================

Se planea construir un robot que sea capaz de salvar personas que quedan
varadas en lagos congelados. Las personas no pueden moverse por temor a
que el hielo se rompa y caigan al agua, y por ello el robot debería
buscarlos y llevarlos de forma segura a la orilla. Pero como el robot
también es pesado, el principal desafío consiste en que las zonas por
las cuales el robot se mueve se quiebran y hunden, o quedan demasiado
débiles como para volver a pasar por el mismo lugar. Por ello el robot
**nunca podrá pasar dos veces por la misma región del lago**.

Para probar la lógica del robot se desea simular su comportamiento en un
ambiente simplificado. Se simulará un lago de forma rectangular,
dividido en sectores con una grilla. Las personas a rescatar se ubican
en esos casilleros (no puede haber más de una persona en el mismo
lugar), y el robot se mueve por los casilleros de a uno por vez.

Se asume que el robot recoge a una persona cuando llega al mismo
casillero donde la persona se encontraba, no es necesario modelarlo como
una acción separada. Y como se trata de un robot extra fuerte, puede
cargar a todas las personas que desee al mismo tiempo. Pero para
rescatar definitivamente a las personas, el robot no solo debe buscarlas
sino que también es necesario que las lleve hasta la orilla del lago.
Con llegar a **cualquier** casillero de la orilla, ya se consideran
rescatadas las personas que estaba cargando.

Finalmente, la orilla se considera \"segura\", no se hunde luego de que
el robot pase por encima de sus casilleros. En la simulación se
considerará como orilla a los casilleros de los bordes de la grilla.

Esta es una representación de cómo puede encontrarse el mundo en un
momento dado:

![image](https://i.imgur.com/eSFdbPV.png)

En el ejemplo se puede ver que el robot (pentágono gris) todavía no está
cargado a nadie, se está dirigiendo a rescatar a una persona (caritas
rojas), y el camino por el cual se ha movido (linea punteada) ya se ha
hundido (azul). Excepto por la orilla (verde), que permanece intacta.

Posiciones iniciales
====================

Para nuestras simulaciones, el robot siempre partirá de la posición
(0,0) y el lago tendrá las dimensiones del ejemplo anterior.

Las personas en cambio, tendrán posiciones al azar, porque en la
realidad uno no puede predecir dónde quedarán varadas. La cantidad de
personas también es variable, definida al inicio de cada simulación.

Objetivo
========

El robot debe salvar a **todas** las personas, llevándolas a la orilla
(cualquier casillero de la orilla es suficiente).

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
la esquina superior izquierda. En todos los casos, partir con personas
en (2, 1), (3, 4) y (4, 2).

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
-   `posiciones_personas`: las posiciones en donde se encuentran las
    personas a rescatar. Es una lista de tuplas, cada tupla es una
    posición donde el primer elemento es un número representando la
    fila, y el segundo un número representando la columna.

Ejemplo:

``` {.sourceCode .python}
def resolver(metodo_busqueda, posiciones_personas):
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
materia (directorio `2018`), y luego de posicionarlo en **el mismo**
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
