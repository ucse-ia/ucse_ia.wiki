Exploración Robótica
====================

Una empresa minera desea desarrollar un algoritmo que permita
utilizar flotas de robots terrestres para explorar minas subterráneas en 
busca de minerales. Los mapas de las minas son conocidos: son viejas minas 
abandonadas por no encontrar más de los minerales que originalmente se deseaban
extraer. El plan de esta empresa es buscar nuevos minerales en esas mismas 
minas, pero como se trata de una tarea muy monótona y prolongada (revisar cada 
centímetro de cada túnel...) y a la vez en terreno peligroso (minas abandonadas), 
surgió la idea de hacerlo con una flota de robots autónomos. 

En una versión inicial simplificada, solo se tendrá en cuenta un nivel de la mina (un "piso"), 
y la misma será modelada como una grilla por la cual los robots se mueven y escanean en busca
de minerales. Por ejemplo, un piso de una mina ficticia podría verse así:

![image](https://i.imgur.com/1UK4s5l.png)

(los casilleros blancos son los túneles de la mina, y la "E" marca la entrada a la misma)

El objetivo final es que la flota de robots logre escanear todos los casilleros que componen
los túneles de la mina en el menor tiempo posible. Y la flota es controlada por una computadora
central que **solo puede mover o controlar de a un robot por "turno"**, simplificando mucho la 
resolución del problema.

Existen dos tipos diferentes de robots que se utilizarán para lograr este objetivo:

### Robot mapeador

Los robots mapeadores son muy sencillos. Básicamente se mueven por los túneles y al mismo 
tiempo que se van moviendo, van escaneando los mismos en busca de minerales. No necesitan 
detenerse ni hacer nada especial para escanear, solo es suficiente con que se vayan moviendo
por los túneles hasta recorrer todos los casilleros, y con ello obtenemos un escaneo completo
de la mina. El escanner está siempre encendido y funciona de manera autónoma, la inteligencia
del robot solo puede controlar su movimiento.

Se mueven a una velocidad de 1 casillero por minuto (solo moviéndose entre casilleros adyacentes).

Su única y gran limitación es el consumo de batería que tiene el proceso de moverse teniendo el scanner
siempre encendido: estos robots tienen una carga de batería que solo les permite moverse escaneando por unos 25 minutos.
Cada movimiento con escaneo les consume 200 mAh de batería, y la carga máxima de las mismas es 5000 mAh.

En un futuro se planea fabricar un nuevo modelo de robot que pueda apagar el scanner cuando no es necesario,
pero eso no está disponible hoy en día, por lo que trabajaremos con robots menos eficientes que siempre
escanean.

Debido a esa limitación es que tenemos el segundo tipo de robot.

### Robot de soporte

Los robots de soporte fueron diseñados para extender el tiempo de operación de los robots escaneadores 
recargándoles sus baterías. Gracias a que los robots de soporte no tienen scanner, estos tienen mucho 
espacio disponible extra para llevar baterías mucho más grandes, y también mucho menor consumo cuando 
se mueven.

Estas dos ventajas permiten que los robots de soporte realicen su trabajo de reabastecimiento por 
mucho tiempo, y extiendan así el alcance de toda la flota de robots.

Los robots de soporte se mueven a la misma velocidad que los robots escaneadores pero con muchísimo 
menos consumo energético: 1 minuto por casillero, por solo 10 mAh por movimiento.

Las baterías de los robots de soporte son enormes: 50000 mAh.

Y además de moverse, tienen la capacidad de cargarle la batería a los robots escaneadores. La carga 
es una acción que toma 5 minutos, y que solo puede realizarse si ambos robots (el escaneador y el de
soporte) están en el mismo casillero.

## Aclaraciones extras importantes

- No hay límite en la cantidad de recargas. Un mismo robot escaneador puede recibir múltiples recargas.
- No es necesario que la carga de un robot escaneador llegue a 0 mAh para ser recargado, se lo puede 
  recargar en cualquier momento, y simplemente se cargará lo que le falte para llenar nuevamente su 
  batería (o menos, si el robot de soporte no llega con lo que puede ofrecerle).
- Cuando un robot de soporte carga a un escaneador, la cantidad de mAh que le pasa, se restan de su 
  propia batería (nadie produce electricidad mágicamente).
- La carga siempre dura 5 minutos, sin importar cuánta energía se esté transmitiendo.
- No hay problemas con que un robot llegue a 0% de batería, y no hace falta que los robots vuelvan a 
  la entrada. Los robots son relativamente baratos y se los considera descartables, al final de su 
  trabajo son abandonados en la mina (su información de escaneos se recibe inalámbricamente).
- No hay límites de cantidad de robots en el mismo casillero. Los robots son chicos y los túneles muy 
  grandes.
- Los robots de soporte solo pueden cargar baterías a los robots de escaneo, y no a otros robots de 
  soporte.
- El mapa siempre tendrá el mismo tamaño, y la entrada siempre se encontrará en la misma posición 
  (la del dibujo de ejemplo).

# Objetivo e implementación

El objetivo consiste en, dado un mapa de una mina y un conjunto de robots que comienzan en la entrada
con sus baterías completamente cargadas, encontrar la secuencia de movimientos que logra escanear
toda la mina en el menor tiempo posible.

La implementación consistirá en tener una función `planear_escaneo` que recibirá como parámetros el mapa
y los robots a utilizar, y devolverá como resultado la secuencia de acciones a realizar con la flota de 
robots (controlando de a un robot por turno, como se explicó al inicio).

Por ejemplo, que se pueda llamar a la función de esta manera:

```python
plan = planear_escaneo(
  tuneles=[
    # lista de tuplas de coordenadas de todos los casilleros que son túneles, en formato (fila, columna),
    # usando ​los índices del dibujo. Incluye la entrada.
   ​(5, 0),
   ​(5, 1),
   ​(6, 1),
   ​(6, 2),
 ​],
 ​robots=[
   ​# lista de tuplas con la estructura (id del robot, tipo de robot)
   ​("s1", "soporte"), 
   ("e1", "escaneador"),
   ​("e2", "escaneador"),
   ​("e3", "escaneador"),
 ​],
)
```

El resultado deberá ser una lista de tuplas con la siguiente estructura:

```python
print(plan)
[
   ​# tuplas de 3 elementos:
   #  ​(id de robot, tipo de acción, destino de la acción)
   ​# donde el tipo de acción puede ser "mover" o "cargar", y el destino de 
   ​# la acción es el casillero al cual moverse (tupla de coordenadas) o 
   ​# el id del robot a cargar

   # primer paso: robot "e2" se mueve a casillero (5, 1)
   ("e2", "mover", (5, 1)),

   # segundo paso: robot "s1" se mueve a casillero (5, 1)
   ("s1", "mover", (5, 1)),

   # tercer paso: robot "s1" carga al robot "e2"
   ("s1", "cargar", "e2"),

   # cuarto paso: robot "e2" se mueve a casillero (6, 1)
   ("e2", "mover", (6, 1)),

   # quinto paso: robot "e2" se mueve a casillero (6, 2)
   ("e2", "mover", (6, 2)),
]
```

Como puede verse en el ejemplo, el resultado es una lista de pasos ordenada temporalmente. Y si 
ejecutamos todos esos pasos, el mapa que usamos de ejemplo termina completamente escaneado (la
entrada se considera escaneada al inicio).

En la solución devuelta se debe garantizar quet odos los casilleros de túneles fueron escaneados, 
y en el menor tiempo posible.

Ejercicios:
===========

1.  Implementar la formulación del problema como problema de búsqueda
   ​tradicional para ser resuelto con SimpleAI, incluyendo definición de
   ​la clase problema y sus métodos: `cost`, `actions`, `result`,
   ​`is_goal` y `heuristic` (la heurística puede ser poco precisa, pero
   ​**debe** ser admisible).

2. Implementar la función `planear_escaneo` con exactamente la api detallada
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

El módulo debe tener una función llamada `planear_esacneo` que reciba los
parámetros mostrados anteriormente, y devuelva el resultado esperado en el 
formato explicado anteriormente.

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

Para correr los tests, deben bajar el archivo `tests_entrega1.py` del 
directorio `2021` en el repo de la cátedra ([este archivo](https://github.com/ucse-ia/ucse_ia/blob/master/2021/test_entrega1.py)) , y ubicarlo en la raiz del 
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

El resultado de una corrida exitosa de tests se ve así (con un ejemplo de 
un TP de otro año, por eso habla de camiones):

![image](https://i.imgur.com/XQCUTX9.png)

(ejemplo con pocos tests, pero la cantidad de tests va a ir creciendo a
​medida que agreguemos casos de ejemplo. Mantengan actualizado el 
​archivo de tests que tienen bajado!)

Mientras que el resultado cuando hay errores o advertencias 
(recuerden mirar ambas cosas!) se ve así (con un ejemplo de 
un TP de otro año, por eso habla de camiones):

![image](https://i.imgur.com/YtZdnXc.png)

Como pueden ver, es super útil para entender qué pueden estar haciendo mal.

Notas útiles:

-   Los viewers son útiles para probar y visualizar cosas, encontrar
   ​problemas, etc. Pero **recuerden** desactivarlos para la versión
   ​entregada, de lo contrario cuando la corrección automática trate de
   ​llamar a los algoritmos, se va a quedar tildada esperando o va a
   ​demorar demasiado.
-   También **recuerden** que el módulo no debe ejecutar ninguna
   ​búsqueda al ser importado. Para ello, utilicen el "truco" del
   ​`if __name__ == '__main__':` que vimos en clases (está en algunos ejemplos
   ​del repo).