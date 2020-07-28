Dota 0.02
=========

Esta es una versión muy simplificada del juego Dota. En esta versión, el
mapa es un tablero de 5x5, participa un solo jugador, y tiene como
objetivos derrotar a un héroe enemigo y destruir su base en la menor
cantidad de acciones posibles. El jugador comienza en la esquina
inferior izquierda del mapa, y en cada turno puede moverse a los
casilleros limítrofes (no en diagonal). Si se encuentra adyacente a un
casillero de un enemigo o edificio, también tiene disponible la acción
de atacar a dicho objeto, destruyéndolo como resultado. Dos objetos no
pueden estar en la misma posición.

Al inicio del juego, el mapa y la distribución de objetos es la
siguiente:

![image](http://i.imgur.com/az3WRFx.png)

Donde: H = Héroe (jugador), He = Héroe enemigo, Be = Base enemiga

Ejemplo de acciones disponibles:

![image](http://i.imgur.com/EjjMptS.png)

En este estado, el héroe está junto al héroe enemigo. En esta situación
puede moverse en tres direcciones o atacar a He. Si ataca, en el estado
resultante el héroe enemigo estaría muerto.

Ejercicios:
===========

1.  Implementar la formulación del problema como problema de búsqueda
    tradicional para ser resuelto con SimpleAI, incluyendo definición de
    la clase problema y sus métodos: `cost`, `actions`, `result`,
    `is_goal` y `heuristic` (la heurística puede ser muy poco precisa,
    pero debe ser admisible).
2.  Ejecutar los siguientes métodos de búsqueda, y por cada uno indicar
    la cantidad de nodos visitados, la profundidad de la solución, el
    costo de la solución, y el tamaño máximo alcanzado por la frontera:

(si alguno de los métodos queda bloqueado en un bucle infinito,
detenerlo y mencionar eso, explicando el motivo del bucle)

-   Búsqueda en amplitud.
-   Búsqueda en profundidad.
-   Búsqueda en profundidad limitada, con límite 10.
-   Búsqueda avara.
-   Búsqueda A\*.

Formato de entrega:
===================

La resolución del ejercicio debe realizarse en un archivo llamado
`entrega1tradicional.py`, que debe ser subido a la raíz del repositorio
git/mercurial del grupo.

El módulo debe tener una función llamada `resolver`, que reciba el
siguientes parámetro:

-   `metodo_busqueda`: el nombre del método de búsqueda a ejecutar, como
    string con nombres **exáctamente** iguales a los nombres de las
    funciones en SimpleAI (ej: `'astar'`, o `'breadth_first'`).

Al llamar a esta función, se debe ejecutar la búsqueda y devolver el
**nodo** resultante (lo que devuelve el método de búsqueda de SimpleAI).

Las estadísticas deben subirse también al repositorio en un archivo
llamado `entrega1tradicional.txt` con una linea por cada método, con el
siguiente formato para cada una:

``` {.sourceCode .}
nombre_metodo:cantidad_nodos_visitados,profundidad_solucion,costo_solucion,largo_maximo_frontera
```

Ejemplo:

``` {.sourceCode .}
depth_first:100,23,10,50
astar:60,20,8,40
...
```

Si alguno de los métodos quedó bloqueado en un bucle infinito, incluir
la linea en el archivo, pero con todos valores en -1, y agregar un
segundo archivo llamado `explicaciones.txt` donde expliquen el motivo
del bucle infinito.

**Respetar** nombres de archivos, funciones, parámetros y tipos de datos
**exáctamente** como se dicen en este enunciado. Cualquier falla por no
respetar la interfaz definida, se considera no entregado.

Si quieren probar que lo están haciendo de manera correcta, abran una
consola de python estando en la raiz de su repositorio, y ejecuten lo
siguiente:

``` {.sourceCode .python}
import entrega1tradicional
r = entrega1tradicional.resolver('astar')
print r.state, r.path()
```

Si eso no funciona, pueden estar seguros de que no lo están haciendo
bien.
