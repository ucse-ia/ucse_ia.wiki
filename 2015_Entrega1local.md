Dota 0.02 - items
=================

En el mismo juego anterior (parte 1 de la entrega), el héroe tiene la
posibilidad de comprar ítems que mejoran sus habilidades de combate.
Pero algunos de esos items son demasiado costosos, o tienen
consecuencias negativas si se combinan con otros.

![image](http://i.imgur.com/Z3kkkJ7.jpg)

La lista de posibles items es la siguiente:

-   Assault cuirass: armadura que acelera los ataques (costo: 5000).
-   Battlefury: hacha que hace mucho daño, daña a enemigos cercanos, y
    regenera vida (costo: 4000).
-   Cloak: capa con resistencia a conjuros (costo: 500).
-   Daedalus: ballesta que mejora el daño en gran medida (costo: 3000).
-   Lotus Orb: joya que devuelve hechizos y mejora habilidades del
    personaje (costo: 2500).
-   Hyperstone: piedra que acelera muchísimo los ataques (costo: 2000).
-   Quelling blade: hacha que mejora levemente el daño (costo: 200).
-   Shadow blade: espada que acelera los ataques y otorga invisibilidad
    temporal (costo: 3000).
-   Veil of discord: capa que regenera vida y mejora a nivel general al
    personaje (costo: 2000).

Se desea poseer un conjunto de items que en total posea el mayor valor
posible (sumando sus precios en oro), pero en la elección se deben
respetar las siguientes condiciones:

-   El personaje solo puede llevar 4 items a la vez.
-   Hyperstone no se puede utilizar junto con Shadow blade, porque sus
    efectos no se suman.
-   Quelling blade y Shadow blade no pueden utilizarse juntas, porque
    sus efectos no se suman.
-   Quelling blade y Battlefury no pueden utilizarse juntas, porque una
    es componente de la otra.
-   Cloak y Veil of discord no pueden utilizarse juntas, porque una es
    componente de la otra.
-   Los ítems son únicos, no se puede tener dos veces el mismo ítem.

Ejercicios:
===========

1.  Implementar la formulación del problema como problema de búsqueda
    local para ser resuelto con SimpleAI, incluyendo definición de la
    clase problema y sus métodos: `actions`, `result`, `value` y
    `generate_random_state`.
2.  Ejecutar los siguientes métodos de búsqueda, y por cada uno indicar
    la cantidad de nodos visitados, el valor de la solución, y el tamaño
    máximo alcanzado por la frontera:

(correr todos los algoritmos con un límite de iteraciones de 1000)

-   Ascenso de colina.
-   Ascenso de colina con reinicios aleatorios (100 reinicios).
-   Búsqueda de haz local (con haz de tamaño 100)

Formato de entrega:
===================

La resolución del ejercicio debe realizarse en un archivo llamado
`entrega1local.py`, que debe ser subido a la raíz del repositorio
git/mercurial del grupo.

El módulo debe tener una función llamada `resolver`, que reciba el
siguiente parámetro:

-   `metodo_busqueda`: el nombre del método de búsqueda a ejecutar, como
    string con nombres **exactamente** iguales a los nombres de las
    funciones en SimpleAI (ej: `'hill_climbing'`).

Al llamar a esta función, se debe ejecutar la búsqueda y devolver el
**nodo** resultante (lo que devuelve el método de búsqueda de SimpleAI).

Las estadísticas deben subirse también al repositorio en un archivo
llamado `entrega1local.txt` con una linea por cada método, con el
siguiente formato para cada una:

``` {.sourceCode .}
nombre_metodo:cantidad_nodos_visitados,value_de_resultado,largo_maximo_frontera
```

Ejemplo:

``` {.sourceCode .}
hill_climbing:100,23,5
beam:220,20,10
...
```

**Respetar** nombres de archivos, funciones, parámetros y tipos de datos
**exáctamente** como se dicen en este enunciado. Cualquier falla por no
respetar la interfaz definida, se considera no entregado.

Si quieren probar que lo están haciendo de manera correcta, abran una
consola de python y hagan lo siguiente:

``` {.sourceCode .python}
import entrega1local
r = entrega1local.resolver('hill_climbing')
print r.state
```

Si eso no funciona, pueden estar seguros de que no lo están haciendo
bien. Además, en el import el módulo no debería ejecutar ninguna
búsqueda, sino solo al llamar a la función **resolver**.
