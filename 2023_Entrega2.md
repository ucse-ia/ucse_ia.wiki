Rush Hour, parte 2
================

Se desea crear un nuevo bot que usando técnicas de IA genere tableros para jugar al mismo juego resuelto en la entrega anterior.

![image](https://i.imgur.com/DUgujuR.png)

En particular, este nuevo bot debe poder recibir una especificación de tablero y una lista de piezas, y con esa información decidir dónde ubicarlas. Para ello se deben cumplir las condiciones originales del juego, y algunas más diseñadas para agregar dificultad pero sin impedir que se puedan resolver:

- Las piezas claramente no deben estar superpuestas entre si.
- No debe haber ninguna pieza en el casillero de salida.
- La pieza a sacar no tiene que estar en el mismo piso que el casillero de salida.
- Todos los pisos tienen que tener piezas.
- Ningún piso tiene que tener más del doble de piezas que ningún otro piso (por ejemplo, si un piso tiene 2 piezas, otro piso puede tener 4 piezas, pero ya no puede tener 8 piezas).
- La cantidad de casilleros que ocupan las piezas de un piso, no puede ser mayor a dos tercios de los casilleros de ese piso (por ejemplo, en un piso de 3x4, es decir, 12 casilleros, la suma de los casilleros ocupados con piezas en ese piso puede ser de hasta 8 casilleros, pero ya no 9 casilleros).

# Implementación

La implementación consistirá en tener una función `armar_tablero` que recibirá como parámetros el tamaño del mapa (filas, columnas y pisos), la posición de la salida (fila, columna y piso), la lista de piezas, y el id de la pieza que hay que llevar hasta la salida. 

Por ejemplo, que se pueda llamar a la función de esta manera:

```python
posiciones_piezas = armar_tablero(
    filas=5,
    columnas=5,
    pisos=3,
    salida=(0, 3, 1),  # piso 0, fila 3, columna 1 
    piezas=[
        # una lista de piezas presentes en el tablero, cada una con un id 
        # y una forma (expresada como un caracter, debajo se explican las formas
        # disponibles)
        ("pieza_verde", "L"),
        ("pieza_roja", "O"),
        ("pieza_azul", "T"),
        ("pieza_amarilla", "T"),
        ... 
    ],
    pieza_sacar="pieza_roja",
)
```

Formas disponibles (manteniendo siempre esta orientación, asumiendo un tablero donde las filas comienzan arriba, y las columnas comienzan a la izquierda):

``` 
"L"  =  ▊ 
        ▊▊

"T"  =  ▊▊▊ 
         ▊ 

"O"  =  ▊▊ 
        ▊▊ 

"I"  =  ▊
        ▊ 
        ▊

"-"  =  ▊▊▊

"Z"  =  ▊▊ 
         ▊▊ 

"."  =  ▊
```

El resultado debería ser un diccionario donde por cada pieza se indique la coordenada (fila, columna, piso) de su casillero superior izquierdo. Por ejemplo, para una pieza de tipo "T", se indicaría la coordenada de la punta izquierda de la barrita superior de la T.

Ejemplo de resultado:

```python
print(posiciones_piezas)
{
  "pieza_verde": (0, 0, 1),
  "pieza_roja": (2, 1, 0),
  "pieza_azul": (3, 3, 1),
  "pieza_amarilla": (2, 0, 2),
  ...
}
```

En la solución devuelta se debe garantizar que todos los requerimientos son cumplidos, y todas las limitaciones son respetadas.

Ejercicios:
===========

1. Implementar la formulación del problema como problema de satisfacción de 
   restricciones para ser resuelto con SimpleAI, incluyendo definición de
   ​variables, dominios y restricciones.

2. Implementar la función `armar_tablero` con exactamente la api detallada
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

El módulo debe tener una función llamada `armar_tablero` que devuelva el
resultado esperado en el formato explicado anteriormente.

Al importar el módulo, **no** se debe ejecutar sola ninguna búsqueda que demore. 
Solo se deben ejecutar búsquedas cuando se llama a la función `armar_tablero`. 
Recuerden usar el truco del `if __name__ ...` que vimos en clases si 
quieren tener búsquedas de ejemplo en el mismo archivo, o si no en este archivo solo
dejen la entrega, y para pruebas hagan otro script .py que importe `armar_tablero` y ejecute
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
directorio `2023` en el repo de la cátedra ([este archivo](https://github.com/ucse-ia/ucse_ia/blob/master/2023/test_entrega2.py)), y ubicarlo en la raíz del repositorio del grupo. Una vez allí, con las
dependencias ya instaladas en la Entrega 1, pueden correr los tests 
con este comando:

```bash
pytest -v
```

Si eso no funciona, pueden estar seguros de que algo no están haciendo
bien. En los casos de error más comunes, los tests pueden explicarles lo
que están haciendo mal. En casos más raros, no tanto. **Recuerden que
pueden preguntar en el grupo todo lo que necesiten!**
