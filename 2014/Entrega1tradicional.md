Mini-Pandemic
=============

[Pandemic](http://i.imgur.com/JQ99SCQ.jpg) es un juego de mesa en el que
los personajes tienen como objetivo detener a 4 plagas que atacan al
planeta. Cooperativamente, los personajes van realizando acciones muy
variadas con el objetivo de encontrar curas y erradicar las
enfermedades.

En este ejercicio vamos a desarrollar dos programas con inteligencia
artificial, con capacidad de resolver dos aspectos bien específicos y
simplificado del juego:

-   Un programa para calcular cómo gastar puntos de jugadas para moverse
    y curar ciudades infectadas.
-   Otro programa para decidir las mejores ubicaciones para construir
    centros de investigación.

Primer problema: búsqueda tradicional
-------------------------------------

Dado el mapa del juego:

![image](http://i.imgur.com/4j21wgs.jpg)

Y un diccionario con la cantidad de virus presentes en cada ciudad del
mapa:

``` {.sourceCode .python}
infecciones = {
    'santiago': 0,
    'lima': 0,
    'washington': 3,
    'beijing': 2,
    'jakarta': 0,
    //...
} 
```

El programa deberá determinar cómo gastar puntos de jugadas usando un
solo personaje, de forma de curar la totalidad de virus presentes en el
mapa. En todo momento el personaje está ubicado en una ciudad específica
(ej: \"estoy en Chenai\"), y cada punto de jugada puede gastarse para:

-   Mover el personaje desde la ciudad en la que está, a otra ciudad
    conectada.
-   Curar **1** virus en la ciudad donde se encuentra el personaje.

Por ejemplo, si en el mapa solo washington estuviese infectada con 3
virus, y el personaje se encontrase en chicago, con estas jugadas se
lograría el objetivo:

1)  moverse a montreal
2)  moverse a washington
3)  curar 1 virus
4)  curar 1 virus
5)  curar 1 virus

Nótese que fueron necesarios 2 movimientos para llegar hasta washington,
y que el personaje tuvo que realizar 3 jugadas para sacar por completo
los virus de la ciudad (que eran 3).

Ejercicios:
===========

1.  Implementar la formulación del problema como problema de búsqueda
    tradicional para ser resuelto con SimpleAI, incluyendo definición de
    la clase problema y sus métodos: `cost`, `actions`, `result`,
    `is_goal` y `heuristic`.
2.  Dado un personaje posicionado inicialmente en Sydney, y el siguiente
    nivel de infección:

``` {.sourceCode .python}
infecciones = {
    'los angeles': 1,
    'tokyo': 3,
    'seoul': 2,
    // todas las demas ciudades en 0...
} 
```

Ejecutar los siguientes métodos de búsqueda, y por cada uno indicar la
cantidad de nodos visitados, la profundidad de la solución, el costo de
la solución, y el tamaño máximo alcanzado por la frontera:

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

El módulo debe tener una función llamada `resolver`, que reciba los
siguientes parámetros:

-   `metodo_busqueda`: el nombre del método de búsqueda a ejecutar, como
    string con nombres **exáctamente** iguales a los nombres de las
    funciones en SimpleAI (ej: `'astar'`, o `'breadth_first'`).
-   `ciudad`: ciudad en la que se encuentra el jugador, como string.
-   `infecciones`: diccionario con las ciudades infectadas (y las demás
    en 0).

Al llamar a esta función, se debe ejecutar la búsqueda y devolver el
**nodo** resultante (lo que devuelve el método de búsqueda de SimpleAI).

Para calcular las estadísticas pedidas, ustedes van a estar usando los
ejemplos de ciudad e infecciones que dimos (u otros que ustedes quieran
probar). Pero esta función debe realizar la búsqueda con lo que sea que
reciba de parámetros, para nosotros poder pasarle otras ciudades y
estados de infecciones y que devuelva el resultado correspondiente.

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
consola de python y hagan lo siguiente:

``` {.sourceCode .python}
import entrega1tradicional
r = entrega1tradicional.resolver('astar', 'washington', un_diccionario_de_infecciones)
print r.state, r.path()
```

Si eso no funciona, pueden estar seguros de que no lo están haciendo
bien.

Anexo: listado de ciudades
--------------------------

Para evitar incompatibilidades, incluímos el listado de nombres de todas
las ciudades aquí. Los nombres de ciudades serán pasados tal cual como
se muestran aquí:

``` {.sourceCode .}
san francisco
chicago
montreal
new york
atlanta
washington
los angeles
mexico city
miami
bogota
lima
santiago
sao paulo
buenos aires
madrid
london
paris
essen
milan
st petersburg
moscow
istanbul
algiers
cairo
baghdad
tehran
delhi
karachi
riyadh
mumbai
kolkata
chennai
lagos
khartoum
kinshasa
johannesburg
beijing
seoul
tokyo
shanghai
osaka
taipei
hong kong
bangkok
ho chi minh city
manila
jakarta
sydney
```
