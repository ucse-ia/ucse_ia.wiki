VikingOS
========

Un jefe vikingo llama a 5 de sus mejores guerreros a prepararse
inmediatamente para la batalla: Agnar, Bjarni, Cnut, Diarf y Egil (el
jefe no es ninguno de ellos). Pero por haber estado de fiesta y bebiendo
la noche anterior, todo su equipamento quedó mezclado, y sus mentes
todavía no están en condiciones como para recordar perfectamente qué
cosa era de cada uno, ni en qué posición deben ubicarse en la formación
de combate. Solo recuerdan fragmentos, y con eso deben resolver el
problema de equiparse y ubicarse cada uno en su posición.

Sabemos que cada vikingo tenía una armadura decorada con telas de su
color preferido, un escudo adornado con un dibujo especial para él, un
tipo de arma diferente, y un amuleto de la suerte que siempre llevaba a
la batalla. Y todas estas cosas son únicas, no hay dos vikingos con la
misma armadura, escudo, arma o amuleto.

Y además sabemos que cada vikingo tiene una ubicación asignada en la
formación de batalla: una linea (para formar una barrera de escudos), un
vikingo al lado del otro, sin que pueda haber dos vikingos en el mismo
lugar (posiciones del 1 al 5).

![image](https://i.imgur.com/8CZJO6X.jpg)

Lo poco que los vikingos, el jefe y otros aldeanos pueden recordar es
esto:

-   El color preferido de Bjarni es el rojo, por lo cual su armadura
    tiene que ser de ese color.
-   Egil recuerda que su amuleto era un pendiente con forma de
    triángulo.
-   Diarf está seguro de que su escudo tenía un trébol dibujado.
-   El jefe asegura que el guerrero que se vestía de verde, siempre se
    ubicaba a la izquierda del guerrero de blanco.
-   Y también el guerrero de verde era famoso por su escudo con una cruz
    dibujada.
-   El guerrero que usaba un martillo de guerra, tenía un anillo con un
    dibujo de un herrero para la suerte, todos conocen la historia de
    cómo su padre le regaló ambas cosas.
-   El jefe recuerda que el guerrero de amarillo usaba un hacha danesa
    (un hacha de dos manos).
-   Y que el guerrero del centro (tercera posición) tenía un bello
    escudo decorado con dibujos de mil pájaros diferentes.
-   Agnar instintivamente se ubicó en la primer posición, por lo que
    seguramente es su posición habitual.
-   Uno de los niños de la aldea recuerda que el guerrero que usaba
    lanza, se ubicaba al lado del guerrero que usaba una brillante
    pulsera de oro para la suerte.
-   Y extrañamente, también recuerda que el guerrero que usaba un
    cinturón de cuero decorado como amuleto, se ubicaba al lado del
    guerrero del hacha danesa.
-   El jefe insiste que el guerrero que usaba espada, usaba un escudo
    decorado con un dibujo de un dragón.
-   Cnut, conocido por no ser muy delicado, no tiene dudas de que el
    garrote era su arma predilecta.
-   Agnar dice que un guerrero que se ubicaba al lado suyo, usaba
    armadura azul.
-   Alguien más sostiene que el guerrero de la lanza siempre estaba al
    lado del guerrero del escudo con dibujo de árbol.
-   Y finalmente, hay un quinto amuleto del que nadie recuerda nada: una
    moneda de oro británica.

Qué armadura, escudo, arma y amuleto usaba cada guerrero, y en qué
posición se ubicaban?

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
materia (directorio `2017`), y luego de posicionarlo en **el mismo**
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
