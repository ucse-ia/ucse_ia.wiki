Segundo problema: búsqueda local
================================

Dado el mapa del juego y un diccionario de virus como los usados en el
ejercicio anterior, el programa deberá determinar cómo ubicar un
laboratorio en el mapa, de forma que se minimice la distancia **en linea
recta** entre el laboratorio y los virus de las ciudades infectadas.

Para este problema, además, consideramos que las rutas que dan la vuelta
al tablero no existen (es decir, las rutas san francisco-tokyo, san
francisco-manila y los angeles-sydney **no** se usan).

Cómo se calcula la distancia del laboratorio a los virus? Se calcula de
la siguiente forma:

Si un laboratorio se encuentra en Atlanta, y las ciudades infectadas son
las siguientes:

``` {.sourceCode .python}
infecciones = {
    'montreal': 1,
    'tokyo': 4,
    // todas las demas ciudades en 0...
} 
```

La distancia laboratorio es la suma de las distancias en linea recta de
atlanta-montreal y atlanta-tokyo, cada una de ellas multiplicada por la
cantidad de virus en la ciudad infectada.

Con valores de ejemplo:

``` {.sourceCode .}
distancia_total = (distancia atlanta-montreal) * (cantidad de virus en montreal) + (distancia atlanta-tokyo) * (cantidad de virus en tokyo)
distancia_total = 2 * 1 + 3 * 4
distancia_total = 14
```

Ejercicios:
-----------

1.  Implementar la formulación del problema como problema de búsqueda
    local para ser resuelto con SimpleAI, incluyendo definición de la
    clase problema y sus métodos: `actions`, `result`, `value` y
    `generate_random_state`.
2.  Dado el siguiente nivel de infección:

``` {.sourceCode .python}
infecciones = {
    'cairo': 1,
    'riyadh': 3,
    'seoul': 2,
    'moscow': 2,
    'chicago': 17,
    'london': 6,
    // todas las demas ciudades en 0...
} 
```

Ejecutar los siguientes métodos de búsqueda, y por cada uno indicar la
cantidad de nodos visitados, el valor de la solución, y el tamaño máximo
alcanzado por la frontera:

(correr todos los algoritmos con un límite de iteraciones de 1000)

-   Ascenso de colina.
-   Ascenso de colina con reinicios aleatorios (100 reinicios).
-   Búsqueda de haz local (con haz de tamaño 100)

Formato de entrega:
-------------------

La resolución del ejercicio debe realizarse en un archivo llamado
`entrega1local.py`, que debe ser subido a la raíz del repositorio
git/mercurial del grupo.

El módulo debe tener una función llamada `resolver`, que reciba los
siguientes parámetros:

-   `metodo_busqueda`: el nombre del método de búsqueda a ejecutar, como
    string con nombres **exáctamente** iguales a los nombres de las
    funciones en SimpleAI (ej: `'hill_climbing'`).
-   `infecciones`: diccionario con las ciudades infectadas (y las demás
    en 0).

Al llamar a esta función, se debe ejecutar la búsqueda y devolver el
**nodo** resultante (lo que devuelve el método de búsqueda de SimpleAI).

Para calcular las estadísticas pedidas, ustedes van a estar usando el
ejemplo de infecciones que dimos (u otros que ustedes quieran probar).
Pero esta función debe realizar la búsqueda con lo que sea que reciba de
parámetros, para nosotros poder pasarle otros estados de infecciones y
que devuelva el resultado correspondiente.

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
r = entrega1local.resolver('hill_climbing', un_diccionario_de_infecciones)
print r.state
```

Si eso no funciona, pueden estar seguros de que no lo están haciendo
bien.
