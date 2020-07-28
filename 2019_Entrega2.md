CspConf
=======

Después de muchos intentos de resolver el problema a mano, una
conferencia de programación decidió probar inteligencia artificial
(específicamente: problemas de satisfacción de restricciones) para
asignar el uso de las diferentes aulas durante el evento.

Se trata de un problema relativamente complejo por la cantidad de
requerimientos específicos que tienen los distintos oradores y las
características de cada aula en particular.

La conferencia durará un solo día, en el que existirán 6 slots de
charlas en los siguientes horarios: 10:00, 11:00, 14:00, 15:00, 16:00 y
17:00. Y para dar las charlas y talleres se dispone de 3 aulas:

-   Aula magna: capacidad para 200 personas, en la planta baja, y posee
    proyector y sistema de audio.
-   Aula 42: capacidad para 100 personas, en la planta alta, posee
    proyector pero no equipo de audio.
-   Laboratorio: capacidad para 50 personas, en la planta baja, no
    proyector ni equipo de audio, pero dispone de computadoras para los
    asistentes.

La conf puede tener charlas en paralelo (excepto durante las keynotes),
por lo que en cada horario hay 3 slots posibles (uno por cada aula). Un
ejemplo de otra conferencia real donde puede apreciarse esto:
<https://eventos.python.org.ar/events/pyconar2018/schedule>

Las charlas que se quieren dar y sus requerimientos especiales, son las
siguientes:

1.  **Taller de Django Girls**: requiere de computadoras, y se espera
    una asistencia de 40 personas.
2.  **Taller de introducción a Python**: también requiere de
    computadoras, y debería darse por la mañana, para que los asistentes
    más novatos puedan aprovechar el resto de la conferencia.
3.  **Keynote sobre diversidad**: al ser keynote se espera que la mayor
    parte de la conferencia asista, por lo que se requiere un aula de al
    menos 150 personas, proyector y sistema de audio. Debería ser dada
    por la tarde, para maximizar asistencia. Y no se deben dar otras
    charlas en el mismo horario que esta.
4.  **Keynote sobre cómo ser core developer de Python**: al igual que la
    keynote anterior, debería ser por la tarde y en un aula con
    capacidad de al menos 150 personas, proyector y sistema de audio. Y
    no se deben dar otras charlas en el mismo horario que esta.
5.  **Cómo hacer APIs rest en Django**: charla normal sin requerimientos
    de tamaño de sala ni horarios, pero requiere de proyector.
6.  **Diseño de sistemas accesibles**: charla normal, y el orador no
    puede subir por escaleras por una dificulta de salud, por lo que no
    puede ser en la planta alta.
7.  **Cómo hacer unit testing en Python**: charla normal, requiere
    proyector.
8.  **Editores de código para Python**: charla normal, requiere
    proyector y sistema de audio, ya que el disertante no puede esforzar
    demasiado su voz.
9.  **Cómo hacer música con Python**: charla normal, requiere proyector,
    pero el orador es alguien famoso por lo que se espera bastante
    asistencia, más de 60 personas.
10. **Cómo ser un buen vendedor de software, negocios, contabilidad y
    mucho más**: charla que no se espera que tenga mucha asistencia, por
    lo que no debería ocupar el aula magna. Además debe ser por la
    mañana, porque su orador solo vendrá en esos horarios para esta
    charla y luego se irá.
11. **Python para análisis de imágenes**: charla normal pero con una
    demo interactiva que requiere que el público esté bien visible, por
    lo que no puede darse en el laboratorio.
12. **Python para satélites espaciales**: charla normal que requiere
    proyector, y darse por la tarde, porque su orador no funciona bien
    de mañana.
13. **Cómo publicar tu lib en PyPI**: charla normal que requiere
    proyector.
14. **Introducción a Pandas para procesamiento de datos**: charla normal
    con proyector, que por requerimientos de conexión a internet solo
    puede darse en la planta alta (la planta baja no posee conexión).

Ejercicios:
===========

1.  Implementar la formulación del problema como problema de
    satisfacción de restricciones para ser resuelto con SimpleAI,
    incluyendo definición de variables, dominios, restricciones y
    funciones utilizadas para chequeo de las restricciones.
2.  Ejecutar los siguientes métodos de búsqueda, y por cada uno indicar
    la solución encontrada:

-   Caso 1: Backtracking search, utilizando la combinación de
    heurísticas que ustedes prefieran.
-   Caso 2: Min conflicts.

Formato de entrega:
===================

La resolución del ejercicio debe realizarse en un archivo llamado
`entrega2.py`, que debe ser subido a la raíz del repositorio
git/mercurial del grupo.

El módulo debe tener una función llamada `resolver`, que reciba los
siguientes parámetros:

-   `metodo_busqueda`: el nombre del método de búsqueda a ejecutar, como
    string con nombres **exáctamente** iguales a los nombres de las
    funciones en SimpleAI (ej: `'backtrack'`, o `'min_conflicts'`).
-   `iteraciones`: un número entero indicando el límite de iteraciones
    para el algoritmo cuando se utilice el algoritmo min\_conflicts
    (para las demás búsquedas, el parámetro recibirá un `None`).

Al llamar a esta función, se debe ejecutar la búsqueda especificada y
devolver el **diccionario** resultante (lo que devuelve el método de
búsqueda de SimpleAI).

Ejemplo:

``` {.sourceCode .python}
def resolver(metodo_busqueda, iteraciones):
    resultado = ...
    return resultado
```

Los resultados de los casos deben subirse también al repositorio en un
archivo llamado `entrega2.txt` con una linea por cada caso, con el
siguiente formato para cada una:

``` {.sourceCode .}
numero_de_caso:resultado_obtenido
```

Donde `resultado_obtenido` es lo que devuelve llamar a la función `repr`
con el diccionario que SimpleAI retornó
(`repr(diccionario_devuelto_por_simpleai)`).

Ejemplo:

``` {.sourceCode .}
1:{'variable_x': 'valor_1', 'variable_y': 'valor_2', ...}
2:{'variable_x': 'valor_5', 'variable_y': 'valor_8', ...}
```

En esta entrega, **ninguno** de los métodos debería bloquearse en un
bucle infinito o quedarse sin memoria. Lo peor que puede suceder es que
demore demasiado por haberlo programado de alguna forma excesivamente
compleja.

**Respetar** nombres de archivos, funciones, parámetros y tipos de datos
**exáctamente** como se dicen en este enunciado. Cualquier falla por no
respetar la interfaz definida, se considera no entregado.

Si quieren probar que lo están haciendo de manera correcta, pueden
descargar el script llamado `probar_entrega2.py` del repositorio de la
materia (directorio `2019`), y luego de posicionarlo en **el mismo**
directorio que su entrega, ejecutarlo de esta forma:

``` {.sourceCode .bash}
python3 probar_entrega2.py
```

Si eso no funciona, pueden estar seguros de que algo no están haciendo
bien. En los casos de error más comunes, el script puede explicarles lo
que están haciendo mal. En casos más raros, no tanto. **Recuerden que
pueden preguntar en el grupo todo lo que necesiten!**

Notas útiles:

-   El script de pruebas puede recibir un parámetro `-i` para que
    pregunte de forma interactiva qué pruebas ejecutar y qué pruebas
    saltear (`python3 probar_entrega2.py -i`).
-   También **recuerden** que el módulo no debe ejecutar ninguna
    búsqueda al ser importado. Para ello, utilicen el \"truco\" del
    `if __name__ == '__main__':` que vimos en clases (está en el ejemplo
    del repo).
