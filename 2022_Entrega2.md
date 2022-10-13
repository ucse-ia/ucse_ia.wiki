Sokoban, parte 2
================

Luego del éxito [citation needed] del bot que juega al Sokoban, se decide crear un nuevo programa que usando IA genere mapas para jugar al mismo juego. Los primeros experimentos tendrán algunas simplificaciones que pueden llevar a mapas que no sean ganables, pero no importa porque solo se trata de un experimento.

![image](https://upload.wikimedia.org/wikipedia/commons/4/4b/Sokoban_ani.gif)

Específicamente, este nuevo programa debe generar mapas que cumplan con las siguientes condiciones:

- El mapa tiene forma rectangular, siempre.
- Solo la posición de las paredes "internas" del mapa importan y se intentarán ubicar. El borde en cambio se asume fijo, y no se incluye dentro de la grilla que hay que resolver.
- La cantidad de cajas y objetivos siempre será la misma, y solo habrá un jugador, como en el juego normal.
- No puede haber dos objetos físicos en la misma posición. Se consideran objetos a las paredes, las cajas, y el jugador. Nótese que los objetivos no son objetos físicos, podría el jugador comenzar en la misma posición que un objetivo, o una caja comenzar sobre un objetivo también.
- Los objetivos no pueden estar en las mismas posiciones que paredes, porque impedirían ganar.
- El juego no debe estar ya ganado. Es decir, las cajas no pueden estar **todas** ya ubicadas en las posiciones objetivos. Lo que sí está permitido es que algunas cajas comiencen ubicadas sobre objetivos (que puede suceder en el juego real, ya que quizás hay que moverlas para ganar).
- Las cajas no deben tener más de una pared adyacente, ya que eso incrementa mucho las chances de que la caja nunca pueda ser movida. Las cajas en los bordes son un caso especial: no deberían tener **ninguna** pared adyacente, ya que el borde implica que ya tienen una "pared" al lado.  
- No se pueden ubicar cajas en las esquinas del mapa, ya que nunca podrían ser movidas.

# Implementación

La implementación consistirá en tener una función `armar_mapa` que recibirá como parámetros el tamaño del mapa, la cantidad de paredes, y la cantidad de cajas/objetivos, y devolverá las posiciones para las paredes, cajas, objetivos, y el jugador.

Por ejemplo, que se pueda llamar a la función de esta manera:

```python
mapa_resultante = armar_mapa(
  filas=5,
  columnas=4,
  cantidad_paredes=3,
  ​cantidad_cajas_objetivos=2,
)
```

Y el resultado sea por ejemplo:

```python
print(mapa_resultante)
(
  # posiciones paredes
  [(1, 3), (2, 0), (2, 1)],
  # posiciones cajas
  [(3, 2), (1, 2)],
  # posiciones objetivos
  [(3, 2), (1, 4)],
  # posición jugador
  (0, 3),
)
```

Como puede verse en el ejemplo, el resultado es una tupla de cuatro elementos:
- el primer elemento es la lista de coordenadas de las paredes
- el segundo, la lista de coordenadas de las cajas
- el tercero, coordenadas de los objetivos
- y el último elemento, es solo la coordenada del jugador (no es una lista)

En la solución devuelta se debe garantizar que todos los requerimientos son cumplidos, y todas
las limitaciones son respetadas.

Ejercicios:
===========

1.  Implementar la formulación del problema como problema de satisfacción de 
   restricciones para ser resuelto con SimpleAI, incluyendo definición de
   ​variables, dominios y restricciones.

2. Implementar la función `armar_mapa` con exactamente la api detallada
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

El módulo debe tener una función llamada `armar_mapa` que devuelva el
resultado esperado en el formato explicado anteriormente.

Al importar el módulo, **no** se debe ejecutar sola ninguna búsqueda que demore. 
Solo se deben ejecutar búsquedas cuando se llama a la función `armar_mapa`. 
Recuerden usar el truco del `if __name__ ...` que vimos en clases si 
quieren tener búsquedas de ejemplo en el mismo archivo, o si no en este archivo solo
dejen la entrega, y para pruebas hagan otro script .py que importe `armar_mapa` y ejecute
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
directorio `2022` en el repo de la cátedra ([este archivo](https://github.com/ucse-ia/ucse_ia/blob/master/2022/test_entrega2.py)) [PENDIENTE! LES AVISAMOS CUANDO ESTÉ], y ubicarlo en la raíz del repositorio del grupo. Una vez allí, con las
dependencias ya instaladas en la Entrega 1, pueden correr los tests 
con este comando:

```bash
pytest -v
```

Si eso no funciona, pueden estar seguros de que algo no están haciendo
bien. En los casos de error más comunes, los tests pueden explicarles lo
que están haciendo mal. En casos más raros, no tanto. **Recuerden que
pueden preguntar en el grupo todo lo que necesiten!**
