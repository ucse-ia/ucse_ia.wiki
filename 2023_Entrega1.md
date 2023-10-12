Rush Hour 3D!
=============

Se desea programar un bot que pueda jugar a una variante moderna del viejo juego "Rush Hour". Se trata de un juego en el que una pieza de un tablero debe moverse hasta la salida del mismo, pero las demás piezas interrumpen su camino. Ninguna pieza puede quitarse del tablero, sino que solo es posible moverlas por los espacios libres.

![image](https://i.imgur.com/DUgujuR.png)

En este juego solo tenemos permitido mover de a una pieza por "turno", y las piezas solo pueden moverse en linea recta hacia arriba, abajo, izquierda o derecha, siempre y cuando haya lugar para realizar dicho movimiento. Las piezas no pueden superponerse ni empujarse entre si, para mover una pieza es obligatorio que pueda moverse sin chocarse con nada en la dirección y distancia deseada.

¿Cuál es la diferencia de nuestra variante moderna? Es en 3 dimensiones! El tablero en nuestro juego tiene varios "pisos", y las piezas no solo pueden moverse hacia arriba/abajo/izquierda/derecha dentro del piso en el que están, sino que también pueden "trepar" al piso superior o "caer" al piso inferior. Pero aplican las mismas limitaciones: solo es posible moverse a otro piso si el espacio en el destino está vacío. Si en el otro piso hay piezas en esas posiciones, no es posible pisarlas o empujarlas.

### Ejemplos de movimientos válidos dentro de un piso:

![image](https://i.imgur.com/pzJbuRp.png)

Pieza verde desplazada hacia la izquierda.

![image](https://i.imgur.com/fDpgM5N.png)

Pieza amarilla desplazada hacia arriba. 

### Ejemplo de movimiento INVÁLIDO dentro de un piso:

![image](https://i.imgur.com/Pk5Cq3L.png)

La pieza verde NO puede moverse hacia la derecha! porque se pisaría con la pieza azul.

### Ejemplo de movimiento válido entre pisos:

![image](https://i.imgur.com/QSwvgYk.png)

La pieza amarilla cayó al piso inferior (nótese que conserva sus coordenadas, solo se movió en el eje de piso a piso, pero no se corrió horizontal o verticalmente)

### Ejemplo de movimiento INVÁLIDO entre pisos:

![image](https://i.imgur.com/dnVIB4q.png)

La pieza azul NO puede trepar hacia el piso superior! porque se pisaría con la pieza verde.


# Implementación

La implementación consistirá en tener una función `jugar` que recibirá como parámetros el tamaño del mapa (filas, columnas y pisos), la posición de la salida (fila, columna y piso), la lista de piezas, y el id de la pieza que hay que llevar hasta la salida. 

Por ejemplo, que se pueda llamar a la función de esta manera:

```python
secuencia = jugar(
    filas=5,
    columnas=5,
    pisos=3,
    salida=(0, 3, 1),  # piso 0, fila 3, columna 1 
    piezas=[
        # una lista de piezas presentes en el tablero, cada una con un id,
        # el piso en el que está, y la lista de coordenadas de sus partes 
        # (las coordenadas en formato (fila, columna) 
        {"id": "pieza_verde", "piso": 0, "partes": [(0, 0), (0, 1), (0, 2)]},
        {"id": "pieza_roja", "piso": 0, "partes": [(1, 0), (2, 0)]},
        {"id": "pieza_azul", "piso": 2, "partes": [(1, 0), (1, 1), (2, 1)]},
        ... 
    ],
    pieza_sacar="pieza_roja",
)
```

El resultado deberá ser una lista de strings con la secuencia de movimientos a realizar, donde cada movimiento es una tupla con la estructura: ("id pieza", "tipo movimiento"). Los tipos de movimientos son "arriba", "abajo", "izquierda", "derecha", "trepar", "caer".

Por ejemplo, un resultado podría ser el siguiente:

```python
print(secuencia)
[
  ("pieza_azul", "arriba"),
  ("pieza_verde", "trepar"),
  ("pieza_azul", "derecha"),
  ...
]
```

La secuencia tiene que ser válida (las piezas tienen que poder realizar esos movimientos en ese orden), tiene que terminar con la pieza objetivo tocando la salida con alguna de sus partes (no importa cual de sus partes! :D), y tiene que ser la secuencia más corta posible de acciones que resuelvan el problema. 

Aclaración importante: todos los ejes comienzan en 0 (pisos, filas y columnas). Por ejemplo, un juego de 3 pisos tiene los pisos 0, 1 y 2.

Ejercicios:
===========

1.  Implementar la formulación del problema como problema de búsqueda ​tradicional para ser resuelto con SimpleAI, incluyendo definición de ​la clase problema y sus métodos: `cost`, `actions`, `result`, `is_goal` y `heuristic` (la heurística puede ser poco precisa, pero **debe** ser admisible).

2. Implementar la función `jugar` con **exactamente** la api detallada ​en la sección anterior (tanto para los datos esperados de entrada, como para el resultado devuelto).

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
directorio `2023` en el repo de la cátedra ([este archivo](https://github.com/ucse-ia/ucse_ia/blob/master/2023/test_entrega1.py)), y ubicarlo en la raíz del 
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
​medida que agreguemos casos de ejemplo. Mantengan actualizado el 
​archivo de tests que tienen bajado!)

Mientras que el resultado cuando hay errores o advertencias 
(recuerden mirar ambas cosas!) se ve así:

![image](https://i.imgur.com/hDJiYxY.png)

Como pueden ver, es super útil para entender qué pueden estar haciendo mal. 
Miren especialmente el texto en rojo, que les indica bien claro cuál es el problema, y 
la última linea en rojo, que les dice cuántos tests fallaron en total.

Notas útiles:

- Los viewers son útiles para probar y visualizar cosas, encontrar ​problemas, etc. Pero **recuerden** desactivarlos para la versión entregada, de lo contrario cuando la corrección automática trate de ​llamar a los algoritmos, se va a quedar tildada esperando o va a ​demorar demasiado.
