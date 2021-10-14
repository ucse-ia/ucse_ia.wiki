Exploración Robótica, parte 2
=============================

La misma empresa de la Entrega 1 descubrió que sus robots podrían utilizarse 
con un nuevo fin: búsqueda y rescate. Gracias a sus capacidades para explorar
terrenos peligrosos de forma autónoma, podrían utilizarse para buscar personas
en zonas de catástrofe (terremotos, derrumbes, etc).

![robot](https://i.imgur.com/IEILnZu.gif)

Pero para ello es necesario realizar algunas adaptaciones al modelo actual 
del robot explorador. Se desea lograr:

- Incrementar su autonomía antes de necesitar recargas a al menos el doble 
  de la autonomía actual. Actualmente poseen una batería de 2500 mAh y consumen
  100 mAh por minuto, lo que les da una autonomía de 25 minutos. Se desea lograr
  una autonomía de al menos 50 minutos.
- Permitir moverse sobre terreno más irregular que los túneles "planos" de las 
  minas.
- Permitir que lleven carga extra de ayuda para proveer a los sobrevivientes 
  cuando los encuentren (agua, bendajes, linternas, etc).
- Permitir que los sobrevivientes usen el robot para comunicarse con la central.

Para ello, las opciones de cambios a realizar en el diseño del robot son las siguientes:

- Pack extra de baterías chicas: incrementa la carga de las mismas de 2500 mAh a 5000 mAh, 
  pero por el peso extra incrementa el costo de cada movimiento en 10 mAh por minuto extras.
- Pack extra de baterías medianas: incrementa la carga de las mismas de 2500 mAh a 7500 mAh, 
  pero por el peso extra incrementa el costo de cada movimiento en 20 mAh por minuto extras.
- Pack extra de baterías grandes: incrementa la carga de las mismas de 2500 mAh a 10000 mAh, 
  pero por el extremo peso que poseen, el costo de cada movimiento se incrementa en 50 mAh
  extras por minuto, y solo es posible utilizarlas si se instala un sistema de orugas en 
  vez de las patas actuales del robot.

- Caja de suministros humanitarios en la parte superior del chasis. El peso extra de los 
  suministros incrementa el consumo de cada movimiento en 10 mAh extras.
- Caja de suministros humanitarios en la parte trasera. El peso extra incrementa el consumo
  de cada movimiento en 10 mAh extras, y por su ubicación no es compatible con el par 
  extra de patas, que se ubican en la misma región del chasis.

- Par extra de patas en la parte trasera, para atravesar terreno más irregular. El par extra 
  de patas aumenta el consumo de cada movimiento en 15 mAh extras.
- Motores más potentes para las patas: habilitan el movimiento por terreno irregular, a costa
  de incrementar el costo de cada movimiento en 25 mAh.
- Sistema de orugas reemplazando las patas del robot. Permiten atravezar terreno irregular y 
  además son lo suficientemente fuertes como para cargar el pack más grande de baterías, pero
  su consumo es elevado: suman 50 mAh extras por minuto de movimiento.


- Sistema de radio para comunicación de los sobrevivientes mediante uso de voz. El poco peso 
  del sistema incrementa el consumo de cada movimiento en 5 mAh. No es compatible con el 
  uso de los motores más potentes, ya que generan interferencia que las radios no pueden 
  resolver.
- Sistema de video llamadas para comunicación de los sobrevivientes. Debido a su delicadeza, 
  requieren que el movimiento del robot sea más suave y estable, evitando que se rompan la
  cámara y la pantalla. Eso solo puede lograrse con las orugas o con el par de patas extras.
  Su peso incrementa el consumo del robot en 10 mAh por movimiento. 

## Aclaraciones extras importantes

- Es necesario sumar el consumo extra de todas las mejoras que se vayan a instalar, para poder 
  determinar la autonomía final. Y en ello, es importante recordar que el consumo actual del 
  robot ya es de 100 mAh por minuto (movimiento). Por ejemplo, la autonomía del robot con baterías chicas (5000 mAh 
  totales, pero +50 mAh de consumo por movimiento) y las adaptaciones de motores más potentes (+25 mAh),
  caja de suministros superior (+10 mAh), y sistema de video llamadas (+10 mAh) , sería de:

```python
   carga = 5000 
   consumo_por_minuto = (
     100  # consumo actual
     + 50  # por baterías pesadas
     + 25  # motores
     + 10  # caja
     + 10  # video llamadas
   )
   autonomía = carga / consumo_por_minuto
   print(autonomía, "minutos")
   >>> 25.64 minutos
```

- Solo se puede elegir un tipo de caja, un tipo de mejoras de movimientos (motores/patas/orugas), un tipo de baterías nuevas, y un tipo de sistema de comunicaciones (radios/video llamadas).

# Objetivo e implementación

El objetivo consiste en encontrar una solución que satisfaga todos los requerimientos del problema.

La implementación consistirá en tener una función `rediseñar_robot` que no recibirá ningún parámetro, y
simplemente devolverá la lista de las adaptaciones a instalar en el robot. Cada adaptación de esa lista
tiene que ser el id de la adaptación a instalar. Los ids son los siguientes:

```
"baterias_chicas"
"baterias_medianas"
"baterias_grandes"
"patas_extras"
"mejores_motores"
"orugas"
"caja_superior"
"caja_trasera"
"radios"
"video_llamadas"
```

Por ejemplo, que se pueda llamar a la función de esta manera:

```python
adaptaciones = rediseñar_robot()
```

Y el resultado sea por ejemplo:

```python
print(adaptaciones)
["baterias_chicas", "mejores_motores", "caja_superior", "video_llamadas"]
```

Como puede verse en el ejemplo, el resultado es una lista de ids de adaptaciones a instalar.

En la solución devuelta se debe garantizar que todos los requerimientos son cumplidos, y todas
las limitaciones son respetadas.

Ejercicios:
===========

1.  Implementar la formulación del problema como problema de satisfacción de 
   restricciones para ser resuelto con SimpleAI, incluyendo definición de
   ​variables, dominios y restricciones.

2. Implementar la función `rediseñar_robot` con exactamente la api detallada
  ​en la sección anterior (tanto para los datos esperados de entrada, como 
  ​para el resultado devuelto).

Formato de entrega:
===================

Se debe informar por mail al grupo de la materia: el número de grupo, los 
integrantes del mismo, y la url del repositorio git donde realizarán la 
entrega.

La resolución del ejercicio debe realizarse en un archivo llamado
`entrega2.py`, que debe ser subido a la raíz del repositorio
git del grupo.

El módulo debe tener una función llamada `rediseñar_robot` que devuelva el
resultado esperado en el formato explicado anteriormente.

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
directorio `2021` en el repo de la cátedra ([este archivo](https://github.com/ucse-ia/ucse_ia/blob/master/2021/test_entrega2.py)) , y ubicarlo en la raiz del repositorio del grupo. Una vez allí, con las
dependencias ya instaladas en la Entrega 1, pueden correr los tests 
con este comando:

```bash
pytest -v
```

Si eso no funciona, pueden estar seguros de que algo no están haciendo
bien. En los casos de error más comunes, los tests pueden explicarles lo
que están haciendo mal. En casos más raros, no tanto. **Recuerden que
pueden preguntar en el grupo todo lo que necesiten!**

Notas útiles:

- También **recuerden** que el módulo no debe ejecutar ninguna búsqueda 
  al ser importado, solo cuando se llama a la función.