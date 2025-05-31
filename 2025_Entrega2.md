# JedAI

Se desea desarrollar un generador de mapas para el juego resuelto en la entrega anterior, donde el Jedi debe combatir drones en un mapa con obstáculos. En esta ocasión, los mapas a generar tendrán un tamaño fijo especificado por parámetros.

Este programa simplemente debe ubicar elementos en el mapa, para que luego ese mapa pueda ser jugado por el bot creado en la entrega anterior.
En esta entrega no vamos a intentar resolver esos mapas, solo crearlos.

![image](https://github.com/user-attachments/assets/65053a4a-eb63-48e3-b983-9b47b1b92a27)

En el mapa se deben colocar los siguientes elementos, respetando sus condiciones especiales:

- 1 Jedi, que no puede colocarse en un casillero ocupado por paredes, ni tampoco puede estar completamente rodeado de paredes (tiene que tener al menos un casillero adyacente sin pared). El jedi sí puede colocarse en el mismo casillero que un grupo de robots (no es obligatorio, puede o no suceder). El Jedi NO debe comenzar en el borde del mapa tampoco.
- Una cantidad variable de paredes, recibida como parámetro. Las paredes no se pueden ubicar en los mismos casilleros que droides o el jedi. Las paredes tampoco se pueden ubicar en casilleros ya ocupados por otras paredes (es decir, no puede haber dos paredes en el mismo lugar).
- Una cantidad variable de grupos de droides, con cantidades de droides especificadas para cada grupo, también recibidas como parámetros. Por ejemplo, un caso podría requerir 2 grupos de 5 droides, 2 grupos de 3 droides, y 2 grupos de 1 droide. 
- Los droides no pueden ubicarse en casilleros ocupados por paredes, pero sí en el casillero ocupado por el Jedi (opcionalmente, no es obligatorio).
- No está permitido colocar dos grupos de droides en el mismo casillero. Cada grupo debe ir en un casillero diferente.
- Si dos grupos de droides se encuentran adyacentes, entre ambos no pueden sumar más de 6 droides entre si. Por ejemplo, un grupo de 3 droides puede estar adyacente a otro grupo de 3 droides (suman 6), pero un grupo de 3 droides no podría estar adyacente a uno de 5 porque sumarían 8 droides demasiado cerca.

# Implementación

La implementación consistirá en tener una función `build_map` que recibirá como parámetros:

- `map_size`: una tupla de dos números, indicando el tamaño de mapa con el formato `(cantidad_filas, cantidad_columnas)`.
- `walls`: un número entero indicando la cantidad de paredes a colocar en el tablero.
- `droids`: una lista de números enteros, indicando los grupos de droides a colocar en el tablero. Cada número es un grupo, y el valor indica cuántos droides tendrá dicho grupo. Por ejemplo: `droids=(5, 5, 4)` significa que hay que ubicar 3 grupos de droides: un grupo con 5 droides, otro con 5, y otro con 4 droides. 

La función `build_map` va a ser llamada de esta manera (caso de ejemplo):

```python
map_things = build_map(
    map_size=(5, 6),
    walls=8,
    droids=(4, 4, 2, 2, 1, 1),
)
```

El resultado deberá ser una lista de objetos y sus posiciones elegidas.
Cada item de esa lista debe ser una tupla con el siguiente formato: `(tipo_objeto, fila_elegida, columna_elegida)`.

Los tipos de objetos son los siguientes:

- `"jedi"`: el Jedi.
- `"wall"`: una pared.
- `un número`: si en la posición de `tipo_objeto` viene un número, se asume que el objeto es un grupo de droides del tamaño indicado por el número. Por ejemplo, para indicar que un grupo de 4 droides fue ubicado en fila=0, columna=3, la lista contendría el item `(4, 0, 3)`. 

Por ejemplo, un resultado podría ser el siguiente:

```python
print(map_things)
[
    ("jedi", 1, 3),
    ("wall", 1, 4),
    ("wall", 2, 4),
    (4, 0, 3),  # un grupo de 4 droides
    (4, 2, 2),  # otro grupo de 4 droides
    (1, 0, 0),  # un grupo de 1 droide
    # ... etc hasta completar todos los elementos pedidos
]
```

Las posiciones elegidas para todos los objetos deben respetar las condiciones especificadas en la consigna.
Todos los casos que vamos a probar son resolubles.

Ejercicios:
===========

1. Implementar la formulación del problema como problema de satisfacción de restricciones para ser resuelto con SimpleAI, incluyendo definición de variables, dominios y restricciones.
2. Implementar la función `build_map` con exactamente la api detallada en la sección anterior (tanto para los datos esperados de entrada, como para el resultado devuelto).


Formato de entrega:
===================

Se debe utilizar el mismo repositorio informado para la entrega 1. Se utiliza **un mismo repositorio para todas las entregas**. 

La resolución del ejercicio debe realizarse en un archivo llamado `entrega2.py`, que debe ser subido a la **raíz** del repositorio git del grupo (no dentro de ningún subdirectorio).

El módulo debe tener una función llamada `build_map` que reciba los parámetros mostrados anteriormente, y devuelva el resultado esperado en el 
formato explicado anteriormente.

Al importar el módulo, **no** se debe ejecutar ninguna resolución de CSPs de prueba o ejemplo que demoren.
Solo se deben ejecutar CSPs cuando se llama a la función `build_map`. 
En este archivo solo dejen la entrega, y si lo desean, para pruebas pueden tener otro .py que importe `build_map` y ejecute las pruebas que ustedes quieren hacer. 

**Respetar** nombres de archivos, funciones, parámetros y tipos de datos **exactamente** como se explican en este enunciado.
Cualquier falla por no respetar la interfaz definida, se considera no entregado.

Desde la materia desarrollamos un conjunto de unit tests que les validan muchísimo del funcionamiento de la entrega.
La entrega debería pasar todos los tests antes de ser presentada, ya que una entrega que no pasa los tests se considera no resuelta. 

Estos tests son también muy muy MUY útiles durante el desarrollo, por lo que les recomendamos que los ejecuten cada vez que quieran probar cosas, y que si tienen problemas nos envíen siempre el resultado de correrlos.

Para correr los tests, deben bajar el archivo `test_entrega2.py` del directorio `2025` en el repo de la cátedra ([este archivo](https://github.com/ucse-ia/ucse_ia/blob/master/2025/test_entrega2.py)), y ubicarlo en la raíz del repositorio del grupo.
Una vez allí, instalen las dependencias necesarias para correrlo dentro del entorno que [recomendamos crear con uv](https://github.com/ucse-ia/ucse_ia/wiki/InstalacionDependencias):

```bash
uv pip install pytest pytest-dependency
```

([info sobre cómo usar virtualenvs](http://blog.fisadev.com/posts/virtualenvs-simplest-tutorial/))

Y luego pueden correr los tests de esta forma:

```bash
uv run pytest -v
```

Si eso no funciona, pueden estar seguros de que algo no están haciendo bien.
En los casos de error más comunes, los tests pueden explicarles lo que están haciendo mal.
En casos más raros, no tanto.
**Recuerden que pueden preguntar en el grupo todo lo que necesiten!**

El resultado de una corrida exitosa de tests se ve así:

![image](https://i.imgur.com/LdPko9m.png)

(ejemplo con pocos tests de otro año, pero la cantidad de tests va a ir creciendo a medida que agreguemos casos de ejemplo.
Mantengan actualizado el archivo de tests que tienen bajado!)

Y utilizando `uv run pytest -vvv -s` pueden ver mucha más info de debug sobre las soluciones que devuelven en cada caso!

Mientras que el resultado cuando hay errores o advertencias (recuerden mirar ambas cosas!) se ve así:

![image](https://i.imgur.com/hDJiYxY.png)

Como pueden ver, es super útil para entender qué pueden estar haciendo mal. 
Miren especialmente el texto en rojo, que les indica bien claro cuál es el problema, y la última linea en rojo, que les dice cuántos tests fallaron en total.
