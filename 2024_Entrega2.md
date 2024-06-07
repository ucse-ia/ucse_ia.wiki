Sort Em All!
============

Se desea desarrollar un programa que pueda generar nuevos niveles para el juego que resolvimos en la [entrega anterior](2024_Entrega1).

<img src="https://i.imgur.com/9TT21PT.png" height="500">

El mismo debe generar distribuciones de segmentos de líquido en los frascos del juego, siguiendo una serie de reglas que 
intentan ayudar a generar niveles difíciles pero resolubles.

Este programa solo se encargará de la distribución de los segmentos de color de los frascos que comienzan con líquido, no 
tendremos en cuenta los frascos que comienzan vacíos, ya que no hay nada que resolver en ellos.

Las reglas a seguir son las siguientes:

- Debe haber exáctamente 4 segmentos de cada color, ni más ni menos, de lo contrario no se podría resolver el juego.
- Ningún frasco debe comenzar resuelto. Es decir, ningún frasco debe tener 4 segmentos del mismo color.
- Ningún color puede comenzar con todos sus segmentos en el fondo de 4 frascos, porque se trataría de una situación 
  excesivamente difícil de resolver.
- Debe haber al menos un frasco que tenga 4 colores diferentes en su contenido (por ejemplo, `"rojo", "verde", "azul", "naranja"`; 
  un frasco que tiene `"rojo", "verde", "rojo", "azul"` NO tiene 4 colores, sino 3).
- Debe haber al menos un color que esté separado en 4 frascos diferentes.
- Si dos frascos son adyacentes, deben compartir al menos un color.
- No puede haber dos frascos exáctamente iguales.

Además se desea poder "ayudar" al programa proveyéndole opcionalmente algunos segmentos de colores ya ubicados en los frasacos. 
Si el programa recibe dicha data, debe utilizarla sin modificarla, y solo rellenar lo que falta.


# Implementación

La implementación consistirá en tener una función `armar_nivel` que recibirá como parámetros:

- la lista de colores disponibles
- y una lista de contenidos ya elegidos para algunos de sus frascos (que puede ser vacía, y puede contener frascos incompletos)

Cada frasco del segundo parámetro será a su vez una tupla indicando los colores que hay en el mismo, ordenados de abajo hacia arriba (es decir, el primer color es el líquido del fondo del frasco, y el último color es el líquido superior). 

Se asume que la cantidad de frascos es igual a la cantidad de colores diferentes (ej: un problema con 3 colores diferentes, requerirá 3 frascos).

Por ejemplo, la función `armar_nivel` podría ser llamada con los siguientes parámetros:


```python
frascos = armar_nivel(
    colores=["rojo", "verde", "azul", "amarillo"],  # 4 colores, por lo que deberemos armar 4 frascos
    contenidos_parciales=[
        ("verde", "azul", "rojo", "rojo"),     # el frasco 1 ya está completo
        ("verde", "rojo"),                     # el frasco 2 ya tiene dos segmentos completos, hay que rellenar el resto
                                               # los frascos 3 y 4 no vinieron definidos, por lo que tenemos más libertad en ellos
    ],
)
```

El resultado deberá ser una lista de frascos con todos sus segmentos, siguiendo el mismo formato que el parámetro `contenidos_parciales`.

Por ejemplo, un resultado podría ser el siguiente:

```python
print(frascos)
[
        ("verde", "azul", "rojo", "rojo"),         # respetó por completo lo recibido en contenidos_parciales
        ("verde", "rojo", "rojo", "amarillo"),     # se rellenaron los dos segmentos faltantes
        ("verde", "verde", "azul", "amarillo"),    # se completó el frasco con completa libertad
        ("amarillo", "azul", "azul", "amarillo"),  # se completó el frasco con completa libertad
]
```

El relleno de los frascos resultantes debe cumplir con todas las reglas antes mencionadas. Este caso de ejemplo sería incorrecto, ya que no respeta 
varias de esas reglas.

Todos los casos que vamos a probar son resolubles!

Ejercicios:
===========

1. Implementar la formulación del problema como problema de satisfacción de 
   restricciones para ser resuelto con SimpleAI, incluyendo definición de
   variables, dominios y restricciones.

2. Implementar la función `armar_nivel` con exactamente la api detallada
   en la sección anterior (tanto para los datos esperados de entrada, como 
   para el resultado devuelto).


Formato de entrega:
===================

Se debe informar por mail al grupo de la materia: el número de grupo, los 
integrantes del mismo, y la url del repositorio git donde realizarán la 
entrega.

La resolución del ejercicio debe realizarse en un archivo llamado
`entrega2.py`, que debe ser subido a la raíz del repositorio
git del grupo.

El módulo debe tener una función llamada `armar_nivel` que reciba los
parámetros mostrados anteriormente, y devuelva el resultado esperado en el 
formato explicado anteriormente.

Al importar el módulo, **no** se debe ejecutar sola ninguna búsqueda que demore. 
Solo se deben ejecutar búsquedas cuando se llama a la función `armar_nivel`. 
Recuerden usar el truco del `if __name__ ...` que vimos en clases si 
quieren tener búsquedas de ejemplo en el mismo archivo, o si no en este archivo solo
dejen la entrega, y para pruebas hagan otro script .py que importe `armar_nivel` y ejecute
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

Para correr los tests, deben bajar el archivo `test_entrega2.py` del 
directorio `2024` en el repo de la cátedra ([este archivo](https://github.com/ucse-ia/ucse_ia/blob/master/2024/test_entrega2.py)), y ubicarlo en la raíz del 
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
