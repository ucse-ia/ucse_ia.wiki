Sort Em All!
============

Se desea programar un bot que pueda jugar a un popular juego de ingenio del que hay muchas variantes en las tiendas de aplicaciones móviles: ordenar líquidos de colores en frascos que comienzan desordenados.

<img src="https://i.imgur.com/9TT21PT.png" height="500">

En este juego solo podemos volcar líquidos de un frasco a otro siempre y cuando se cumpla alguna de estas dos condiciones:

- el color superior del frasco de origen coincide con el color superior del frasco de destino
- o el frasco de destino esté vacío

Por ejemplo:

<img src="https://i.imgur.com/TKP0lgs.png" height="500">

En este caso si elegimos pasar líquido desde el frasco 6, solo podemos volcar hacia el frasco 7 (coinciden sus colores superiores: naranja), o hacia el frasco 4 (porque está vacío). No podemos pasar líquido del frasco 6 a ningún otro frasco en este momento.

Y al volcar, se transfiere **todo el líquido que se pueda del color superior**. Nunca se transfiere líquido de más de un color a la vez, solo se transfiere líquido del color superior.

Lógicamente, no se puede agregar más líquido que lo que un frasco puede contener, así que en caso de que el frasco de destino se llene, se detiene la transferencia y queda líquido en el de origen.

Algunos ejemplos útiles:

<img src="https://i.imgur.com/NrdSrOv.png" height="500">

En este ejemplo vemos que al volcar **solo se pasó el líquido azul** del frasco de origen. No se transfiere el líquido rojo que había debajo del azul, este queda en el frasco de origen. Nunca se transfiere líquido de más de un color, solo se transfiere del color superior del frasco de origen.

<img src="https://i.imgur.com/vjwB0X4.png" height="500">

En este segundo ejemplo vemos lo que sucede cuando no hay lugar suficiente en el frasco de destino: no había lugar para recibir todo el líquido rosado del frasco de origen, por lo que se recibió lo que se podía, y el resto quedó en el frasco de origen. También podemos ver en este ejemplo cómo el frasco de destino recibe **todo el líquido que pueda**, no podemos elegir pasar "solo un poco". Se transfiere hasta que no haya más de ese color en el origen, o se llene el destino.

Es importante remarcar que si hay líquido de otro color en el medio (por ejemplo, un frasco con rosado-verde-rosado), solo se transfiere de la sección superior. El resto de líquido del mismo color que está debajo del segundo color, no se transfiere.

Finalmente, un detalle muy importante: cuando un frasco está lleno con líquido de un solo color, **se cierra y ya no se puede sacar líquido de ese frasco**.

<img src="https://i.imgur.com/TKP0lgs.png" height="500">

En este ejemplo, los frascos 3, 5, 8 y 9 ya están llenos de un solo color y tapados. No se los puede usar más para jugar.

El juego termina cuando logramos que haya un frasco lleno de cada color!

Si tienen ganas de probar, la versión de referencia que vamos a utilizar es la llamada "Sort Em All" de la tienda de aplicaciones de Google Play (gratuita).


# Implementación

La implementación consistirá en tener una función `jugar` que recibirá como parámetros:

- una tupla de frascos
- y un booleano indicando si se trata de un caso dificil de resolver o no

Cada frasco será a su vez una tupla indicando los colores que hay en el mismo, ordenados de abajo hacia arriba (es decir, el primer color es el líquido del fondo del frasco, y el último color es el líquido superior). 

Cada "cuarto" del frasco es un valor dentro de la tupla, sin importar si es igual al "cuarto" anterior. Cuando un frasco tiene menos que cuatro "cuartos" de líquido, la tupla simplemente termina antes. Se asume que todos los frascos tienen capacidad de 4 cuartos.

Por ejemplo, para este juego:

<img src="https://i.imgur.com/cWb5Fyv.png" height="500">

La función `jugar` va a ser llamada de esta manera:

```python
pasos = jugar(
    frascos=(
        ("verde", "azul", "rojo", "naranja"),     # frasco 1, notar el orden de los colores
        ("azul", "rosa", "naranja"),              # frasco 2, notar que es de largo 3, queda un espacio vacío
        ("rosa", "celeste", "verde", "verde"),    # frasco 3, notar cómo "verde" se repite 2 veces por los 2 cuartos iguales
        ("rosa", "rojo", "celeste", "celeste"),   # frasco 4
        ("rojo", "azul", "lila"),                 # frasco 5
        ("verde", "naranja", "celeste", "rojo"),  # frasco 6
        ("azul", "naranja", "rosa"),              # frasco 7
        ("lila", "lila", "lila"),                 # frasco 8, notar la repetición de colores para cada cuarto
        (),                                       # frasco 9, notar que una tupla de largo 0 es un frasco vacío
    ),
    dificil=True,
)
```
El resultado deberá ser una lista de los pasos a realizar para ganar el juego. Cada paso debe ser una tupla con dos números: el frasco de origen, y el frasco de destino (los frascos se enumeran de 1 a N!).

Por ejemplo, un resultado podría ser el siguiente:

```python
print(transferencias)
[
    (1, 2),
    (3, 9),
    (5, 8),
    ...  # y así hasta ganar
]
```

La secuencia de transferencias tiene que ser válida (se tienen que poder realizar esos movimientos en el juego), y al terminar debe dejar el juego ganado (un frasco lleno de cada color disponible).

Todos los casos que vamos a probar son resolubles. Pero consejo importante! El método de búsqueda A-estrella puede ser excesivamente lento para los casos difíciles!! Una alternativa es utilizar Búsqueda Avara para esos casos (decidiendo en base al parámetro `dificil`). 

Para los casos fáciles, exigiremos encontrar la solución óptima. Para los casos difíciles, solo exigiremos encontrar alguna solución, cualquiera sirve.

Ejercicios:
===========

1.  Implementar la formulación del problema como problema de búsqueda tradicional para ser resuelto con SimpleAI, incluyendo definición de la clase problema y sus métodos: `cost`, `actions`, `result`, `is_goal` y `heuristic` (la heurística puede ser poco precisa, pero **debe** ser admisible).

2. Implementar la función `jugar` con **exactamente** la api detallada en la sección anterior (tanto para los datos esperados de entrada, como para el resultado devuelto).

Formato de entrega:
===================

Se debe informar por mail al grupo de la materia: el número de grupo, los 
integrantes del mismo, y la url del repositorio git donde realizarán la 
entrega.

La resolución del ejercicio debe realizarse en un archivo llamado
`entrega1.py`, que debe ser subido a la raíz del repositorio
git del grupo.

El módulo debe tener una función llamada `jugar` que reciba los
parámetros mostrados anteriormente, y devuelva el resultado esperado en el 
formato explicado anteriormente.

Al importar el módulo, **no** se debe ejecutar sola ninguna búsqueda que demore. 
Solo se deben ejecutar búsquedas cuando se llama a la función `jugar`. 
Recuerden usar el truco del `if __name__ ...` que vimos en clases si 
quieren tener búsquedas de ejemplo en el mismo archivo, o si no en este archivo solo
dejen la entrega, y para pruebas hagan otro script .py que importe `jugar` y ejecute
las pruebas que ustedes quieren hacer. 

**Respetar** nombres de archivos, funciones, parámetros y tipos de datos
**exactamente** como se explican en este enunciado. Cualquier falla por no
respetar la interfaz definida, se considera no entregado.

Desde la materia desarrollamos un conjunto de unit tests que les validan
muchísimo del funcionamiento de la entrega. La entrega debería pasar 
todos los tests antes de ser presentada, ya que una entrega que no pasa 
los tests se considera no resuelta. 

Estos tests son también muy muy MUY útiles durante el desarrollo, por lo que 
les recomendamos que los ejecuten cada vez que quieran probar cosas, y 
que si tienen problemas nos envíen siempre el resultado de correrlos.

Para correr los tests, deben bajar el archivo `test_entrega1.py` del 
directorio `2024` en el repo de la cátedra ([este archivo](https://github.com/ucse-ia/ucse_ia/blob/master/2024/test_entrega1.py)), y ubicarlo en la raíz del 
repositorio del grupo. Una vez allí, instalen las dependencias necesarias 
para correrlo dentro de un virtualenv:

```bash
pip install pytest pytest-dependency
```

([info sobre cómo usar virtualenvs](http://blog.fisadev.com/posts/virtualenvs-simplest-tutorial/))

Y luego pueden correr los tests de esta forma:

```bash
pytest -v
```

Si eso no funciona, pueden estar seguros de que algo no están haciendo
bien. En los casos de error más comunes, los tests pueden explicarles lo
que están haciendo mal. En casos más raros, no tanto. **Recuerden que
pueden preguntar en el grupo todo lo que necesiten!**

El resultado de una corrida exitosa de tests se ve así:

![image](https://i.imgur.com/LdPko9m.png)

(ejemplo con pocos tests de otro año, pero la cantidad de tests va a ir creciendo a
medida que agreguemos casos de ejemplo. Mantengan actualizado el 
archivo de tests que tienen bajado!)

Y utilizando `pytest -v -s` pueden ver mucha más info de debug sobre las soluciones 
que devuelven en cada caso!

Mientras que el resultado cuando hay errores o advertencias 
(recuerden mirar ambas cosas!) se ve así:

![image](https://i.imgur.com/hDJiYxY.png)

Como pueden ver, es super útil para entender qué pueden estar haciendo mal. 
Miren especialmente el texto en rojo, que les indica bien claro cuál es el problema, y 
la última linea en rojo, que les dice cuántos tests fallaron en total.

Notas útiles:

- Los viewers son útiles para probar y visualizar cosas, encontrar problemas, etc. Pero **recuerden** desactivarlos para la versión entregada, de lo contrario cuando la corrección automática trate de llamar a los algoritmos, se va a quedar tildada esperando o va a demorar demasiado.
