# JedAI

Se desea programar un bot que pueda ganar a un viejo juego ambientado en el universo de Star Wars, donde un Jedi debe combatir contra un grupo numeroso de droides y derrotarlos en el menor **tiempo** posible.

En el juego el Jedi comienza en alguna posición del mapa (que es infinito pero tiene paredes no atravesables) rodeado de muchos grupos de droides. Los diferentes casilleros pueden contener cantidades variables de droides, y todos ellos deben ser eliminados lo más rápido posible. Para ello el Jedi cuenta con un sable láser y sus habilidades en el uso de la Fuerza, que requieren de concentración. El nivel inicial de concentración del Jedi dependerá de cada partida, habiendo escenarios donde comienza muy concentrado, y otros donde comienza más agotado.

Por ejemplo, este podría ser un escenario inicial:

![image](https://github.com/user-attachments/assets/65053a4a-eb63-48e3-b983-9b47b1b92a27)

En cada turno el Jedi puede elegir realizar alguna de las siguientes acciones:

### Moverse: 

![image](https://github.com/user-attachments/assets/3a3cf140-d52f-4d14-a214-3dcf20980959)

El Jedi puede moverse a casilleros adyacentes (no en diagonal), y un movimiento le toma 1 segundo.
No es posible moverse por las paredes del escenario.

### Saltar con la fuerza:

![image](https://github.com/user-attachments/assets/4ba5a699-d3ba-4011-b59e-00018c586461)

Si posee concentración suficiente, el Jedi puede utilizar la fuerza para saltar hacia alguno de los 4 casilleros que se encuentran en diagonal al actual.
Esto consume 1 punto de concentración y toma 1 segundo.

### Atacar a un droide con el sable láser:

![image](https://github.com/user-attachments/assets/c2b3cab8-0694-468b-889a-0bc190ebea73)

Si se encuentra en un casillero ocupado por droides, el Jedi puede elegir destruir **uno** de ellos con un ataque de su sable láser.
Si había más de un droide en el casillero, los demás quedan vivos, se destruye a un solo droide.
Esto toma 1 segundo, y consume 1 punto de concentración.
Como el combate con sable láser requiere de concentración, no es posible realizar esta acción si no se tiene concentración suficiente.

### Atacar a droides con la Fuerza:

![image](https://github.com/user-attachments/assets/77283dfb-9045-47b5-8bc8-de8517c3c4b0)

Si se encuentra en un casillero ocupado por droides, el Jedi puede elegir destruir **todos** los droides del casillero con un solo ataque de onda de choque, creada mediante el uso de la Fuerza.
Esto destruye a todos los droides del casillero, sin importar cuántos haya.
Esto toma 2 segundos, y además consume mucha concentración: 5 puntos.
Si el Jedi no tiene concentración suficiente, no puede realizar este ataque.

### Descansar para recuperar concentración:

![image](https://github.com/user-attachments/assets/0562eaca-f1d6-4636-8a22-40ddefb6e27c)

Si el jedi se encuentra lejos de droides, puede elegir descansar durante 3 segundos para recuperar 10 puntos de concentración.
Para ello no debe haber droides en su casillero actual, ni tampoco en sus casilleros adyacentes, ya que sus disparos impiden relajarse y concentrarse.
Los droides en casilleros en diagonal o más alejados, no afectan.

# Implementación

La implementación consistirá en tener una función `play_game` que recibirá como parámetros:

- `jedi_at`: la posición actual del Jedi como tupla de `(fila, columna)`.
- `jedi_concentration`: el nivel de concentración inicial del Jedi (un número entero).
- `walls`: una lista de tuplas con las posiciones de las paredes, cada tupla con el formato `(fila, columa)`.
- `droids`: una lista de tuplas con las posiciones y cantidades de droides en el mapa, cada tupla con el formato `(fila, columna, cantidad_droides)`.

Por ejemplo, para este juego:

![image](https://github.com/user-attachments/assets/64b107ca-c69a-418a-9fdc-0efa1776a975)


La función `play_game` va a ser llamada de esta manera:

```python
jedi_actions = play_game(
    jedi_at=(2, 3),
    jedi_concentration=5,
    walls=[(0, 1), (1, 1), (2, 1), (3, 3), (3, 4), (3, 5)],
    droids=[
        (0, 2, 4),  # 4 droides arriba de todo
        (1, 2, 2),  # 2 droides cerca del Jedi
        (1, 4, 1),  # 1 droide cerca del Jedi
        (3, 1, 3),  # 3 droides fuera de la habitación
    ],
)
```

El resultado deberá ser una lista de las acciones a realizar para ganar el juego.
Cada acción debe ser una tupla con el siguiente formato: `(str_tipo_accion, destino)`.

Los tipos de acciones son los siguientes:

- `"move"`: moverse. Para estas acciones, el segundo elemento de la tupla (`destino`) debe ser las coordenadas hacia donde se mueve el Jedi. Por ejemplo: `("move", (2, 4))`.
- `"jump"`: saltar con la fuerza. Para estas acciones, el segundo elemento de la tupla son las coordenadas de destino. Por ejemplo: `("jump", (1, 4))`.
- `"slash"`: ataque con sable láser. Para estas acciones, el segundo elemento de la tupla es `None` (se asume que se realiza en la posición actual del Jedi). Ejemplo: `("slash", None)`.
- `"force"`: ataque con la fuerza. Para estas acciones, el segundo elemento de la tupla es `None` (se asume que se realiza en la posición actual del Jedi). Ejemplo: `("force", None)`.
- `"rest"`: descansar. Para estas acciones, el segundo elemento de la tupla es `None` (se asume que se realiza en la posición actual del Jedi). Ejemplo: `("rest", None)`.

Por ejemplo, un resultado podría ser el siguiente:

```python
print(jedi_actions)
[
    ("rest", None),
    ("jump", (1, 2)),
    ("slash", None),
    ("slash", None),
    ("move", (0, 2)),
    ("force", None),
    ...  # y así hasta ganar
]
```

La secuencia de acciones tiene que ser válida (se tienen que poder realizar esos movimientos en el juego), y al terminar debe dejar el juego ganado (todos los droides destruídos).
Y tiene que ser la secuencia de acciones que menos tiempo requiera para ganar.

Todos los casos que vamos a probar son resolubles.

Ejercicios:
===========

1.  Implementar la formulación del problema como problema de búsqueda tradicional para ser resuelto con SimpleAI, incluyendo definición de la clase problema y sus métodos: `cost`, `actions`, `result`, `is_goal` y `heuristic` (la heurística puede ser poco precisa, pero **debe** ser admisible).

2. Implementar la función `play_game` con **exactamente** la api detallada en la sección anterior (tanto para los datos esperados de entrada, como para el resultado devuelto).

Formato de entrega:
===================

Se debe informar por mail al grupo de la materia: el número de grupo, los integrantes del mismo, y la url del repositorio git donde realizarán la entrega.
Se va a utilizar **un mismo repositorio para todas las entregas**, por lo que el nombre del repo debería ser algo representativo del grupo (ej: "grupo1", "grupo_apellido1_apellido2", etc), y **NO** algo como "entrega_1" (porque en el mismo repo estarán todas las entregas). 

La resolución del ejercicio debe realizarse en un archivo llamado `entrega1.py`, que debe ser subido a la **raíz** del repositorio git del grupo (no dentro de ningún subdirectorio).

El módulo debe tener una función llamada `play_game` que reciba los parámetros mostrados anteriormente, y devuelva el resultado esperado en el 
formato explicado anteriormente.

Al importar el módulo, **no** se debe ejecutar sola ninguna búsqueda que demore.
Solo se deben ejecutar búsquedas cuando se llama a la función `play_game`. 
En este archivo solo dejen la entrega, y si lo desean, para pruebas pueden tener otro .py que importe `play_game` y ejecute las pruebas que ustedes quieren hacer. 

**Respetar** nombres de archivos, funciones, parámetros y tipos de datos **exactamente** como se explican en este enunciado.
Cualquier falla por no respetar la interfaz definida, se considera no entregado.

Desde la materia desarrollamos un conjunto de unit tests que les validan muchísimo del funcionamiento de la entrega.
La entrega debería pasar todos los tests antes de ser presentada, ya que una entrega que no pasa los tests se considera no resuelta. 

Estos tests son también muy muy MUY útiles durante el desarrollo, por lo que les recomendamos que los ejecuten cada vez que quieran probar cosas, y que si tienen problemas nos envíen siempre el resultado de correrlos.

Para correr los tests, deben bajar el archivo `test_entrega1.py` del directorio `2025` en el repo de la cátedra ([este archivo](https://github.com/ucse-ia/ucse_ia/blob/master/2025/test_entrega1.py)), y ubicarlo en la raíz del repositorio del grupo.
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

Notas útiles:

- Los viewers son útiles para probar y visualizar cosas, encontrar problemas, etc. Pero **recuerden** desactivarlos para la versión entregada, de lo contrario cuando la corrección automática trate de llamar a los algoritmos, se va a quedar tildada esperando o va a demorar demasiado.
