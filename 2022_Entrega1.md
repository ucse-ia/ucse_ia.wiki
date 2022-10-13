Socoban AI
==========

Se desea programar un bot que sepa jugar al famoso "Sokoban", un viejo video juego en el que un personaje debe acomodar cajas en una habitación en la **menor cantidad de movimientos posibles**.

![image](https://upload.wikimedia.org/wikipedia/commons/4/4b/Sokoban_ani.gif)

En este juego el personaje solo puede moverse de a un casillero por vez a casillas adyacentes, y además tiene la posibilidad de empujar cajas cuando se mueve. Pero con una limitación importante: solo puede empujar de a una caja por movimiento, no tiene fuerza para mover de a varias cajas a la vez. Esto quiere decir que para poder empujar una caja, la casilla inmediatamente siguiente a la caja (conde la misma va a terminar luego del movimiento) debe estar vacía. Por ejemplo, no podría empujar dos cajas juntas que estén pegadas en fila, como si se tratase de un "tren" de carritos de supermercado.

Las cajas deben ser llevadas a una serie de posiciones objetivo, sin importar qué caja termina en qué destino. El juego se gana simplemente cuando todos los objetivos tienen una caja arriba, **sin importar qué caja sea**. Y el puntaje está determinado por la cantidad de movimientos realizados (a menor cantidad de movimientos, mejor puntaje).

Como se ve en la imagen, el mapa posee también paredes que no se pueden mover ni pueden ser atravesadas por las cajas.

Y finalmente: las partidas tienen un límite de movimientos posibles, luego de los cuales se pierde el juego si las cajas no fueron acomodadas correctamente (no se puede seguir moviendo el personaje).

# Implementación

La implementación consistirá en tener una función `jugar_sokoban` que recibirá como parámetros el mapa (paredes), las posiciones actuales de las cajas y el jugador, las posiciones objetivos, y la cantidad máxima de movimientos, y deberá devolver como resultado la secuencia de botones que el jugador debe presionar en su joystick para ganar el juego (arriba / abajo / izquierda / derecha). 

Por ejemplo, que se pueda llamar a la función de esta manera:

```python
secuencia = jugar(
  paredes=[
    # lista de tuplas de coordenadas de todos los casilleros que son paredes, en formato (fila, columna),
    # usando índices que comienzan en 0.
    ​(5, 1),
   ​ (6, 1),
   ​ (6, 2),
    # ...
  ​],
  ​cajas=[
    (0, 3),
    (2, 4),
    # ...
 ​ ],
  objetivos=[
    (1, 3),
    (4, 5),
    # ...
  ],
  jugador=(2, 2),
  maximos_movimientos=30,
)
```

El resultado deberá ser una lista de tuplas con la siguiente estructura:

```python
print(secuencia)
[
  "arriba",
  "arriba",
  "derecha",
  "abajo",
  "arriba",
  "izquierda",
  # ...
]
```

Como puede verse en el ejemplo, el resultado es una lista de pasos ordenada temporalmente. Y si 
ejecutamos todos esos pasos, el juego debería finalizar correctamente (todas las cajas en una posición objetivo).

Ejercicios:
===========

1.  Implementar la formulación del problema como problema de búsqueda
   ​tradicional para ser resuelto con SimpleAI, incluyendo definición de
   ​la clase problema y sus métodos: `cost`, `actions`, `result`,
   ​`is_goal` y `heuristic` (la heurística puede ser poco precisa, pero
   ​**debe** ser admisible).

2. Implementar la función `jugar` con **exactamente** la api detallada
  ​en la sección anterior (tanto para los datos esperados de entrada, como 
  ​para el resultado devuelto).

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
Recuerden usar el truco del `if __name__ == `__main__`:` que vimos en clases si 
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
directorio `2022` en el repo de la cátedra ([este archivo](https://github.com/ucse-ia/ucse_ia/blob/master/2022/test_entrega1.py)) [PENDIENTE! LES AVISAMOS CUANDO ESTÉ], y ubicarlo en la raíz del 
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

[EJEMPLO DEL AÑO PASADO, SE VA A ACTUALIZAR CUANDO TENGAMOS LOS TESTS DE ESTE AÑO]

![image](https://i.imgur.com/LdPko9m.png)

(ejemplo con pocos tests, pero la cantidad de tests va a ir creciendo a
​medida que agreguemos casos de ejemplo. Mantengan actualizado el 
​archivo de tests que tienen bajado!)

Mientras que el resultado cuando hay errores o advertencias 
(recuerden mirar ambas cosas!) se ve así:

[EJEMPLO DEL AÑO PASADO, SE VA A ACTUALIZAR CUANDO TENGAMOS LOS TESTS DE ESTE AÑO]

![image](https://i.imgur.com/hDJiYxY.png)

Como pueden ver, es super útil para entender qué pueden estar haciendo mal. 
Miren especialmente el texto en rojo, que les indica bien claro cuál es el problema, y 
la última linea en rojo, que les dice cuántos tests fallaron en total.

Notas útiles:

- Los viewers son útiles para probar y visualizar cosas, encontrar
  ​problemas, etc. Pero **recuerden** desactivarlos para la versión
  ​entregada, de lo contrario cuando la corrección automática trate de
  ​llamar a los algoritmos, se va a quedar tildada esperando o va a
  ​demorar demasiado.
- También **recuerden** que el módulo no debe ejecutar ninguna búsqueda 
  al ser importado, solo cuando se llama a la función.