Harry Potter y la Cámara de Satisfacción de Restricciones
=========================================================

Habiendo finalmente encontrado la Cámara Secreta de Hogwarts, Harry
Potter tiene que resolver todos los desafíos que la cámara presenta a
quienes quieran acceder a sus tesoros. Entre esos desafíos se encuentra
uno que, según los cálculos de Harry, le llevaría demasiado tiempo
intentar resolver a mano. Es entonces cuando se le ocurre que utilizando
su magia, puede transfigurar una computadora con linux y python
instalados, y simplemente programar un CSP que resuelva el complejo
problema en unos segundos (qué le impide a Harry usar ciencia? nada en
<http://hpmor.com> ).

![image](http://i.imgur.com/wSoHVSk.png)

El desafío es el siguiente:

Existe una puerta que solo puede abrirse con una poción cuidadosamente
elaborada. Todos los ingredientes necesarios para la poción se
encuentran en la habitación anterior, pero las instrucciones de cómo
elaborarla están redactados en forma de acertijo. El acertijo especifica
que para elaborar la poción se deben ejecutar 15 pasos en el orden
correcto. Los pasos, desordenados, son los siguientes:

-   **t** Sacudir fuertemente la poción por 10 segundos
-   **E** Mezclar por 5 segundos en el sentido que la Luna gira
    alrededor de la Tierra
-   **m** Mezclar por 20 segundos en el sentido de las agujas del reloj
-   **l** Mezclar por 10 segundos en el sentido que rota la Tierra
-   **e** Sumergir una manzana cortada por la mitad
-   **L** Retirar la manzana sumergida
-   **s** Encantar la poción con Stupefy
-   **r** Encantar la poción con un Sommium
-   **O** Agregar 2 semillas de Eucaliptus Rojo
-   **i** Agregar 5 patas de araña
-   **v** Agregar 500 cm3 de jugo de naranja
-   **V** Agregar 1 litro de agua
-   **d** Agregar 50 cm3 de colorante rojo
-   **!** Tocar la poción con la punta de una pluma
-   **o** Volcar la mitad del contenido de la poción en el piso

Cuál es el orden correcto de los pasos? Puede haber variantes, pero el
acertijo asegura que si se cumplen estas condiciones, el orden es
correcto:

1.  No se puede sacar la manzana, si antes no se la ha sumergido
2.  No se debe agregar ninguna fruta (manzana, naranja) si antes no se
    han agregado semillas de algún tipo
3.  El último y el primer paso **no** son un encantamiento
4.  Hay que volcar la mitad de la poción antes de llegar a la mitad de
    los pasos
5.  El encantamiento Sommium tiene que hacerse **antes** que el
    encantamiento Stupefy
6.  Nunca hay que mezclar en dos pasos que son sucesivos, si no serían
    un solo pazo de mezcla más larga (sacudir no cuenta como mezclar)
7.  Cuando la poción sea sacudida, la manzana tiene que estar dentro
8.  Cuando la manzana esté dentro, no pueden agregarse patas de araña,
    porque arruinaría el gusto de la manzana
9.  La rotación de la Tierra es más importante que la de la Luna, y por
    eso se mezcla antes usando esa rotación
10. No se puede encantar con Stupefy una poción que no tenga jugo de
    naranja
11. Nunca puede haber dos componentes frutales en la poción a la vez
    (manzana y naranja son frutas, las semillas no son frutas)
12. Para que el toque de pluma tenga efecto, la poción tiene que haber
    sido encantada con 2 encantamientos
13. La poción debe comenzar con un litro de agua antes que ningún otro
    ingrediente o acción

Ejercicios:
===========

1.  Implementar la formulación del problema como problema de
    satisfacción de restricciones para ser resuelto con SimpleAI,
    incluyendo todo lo necesario para la utilización de la clase CSP.
2.  Ejecutar el método de búsqueda `backtrack` e indicar el resultado
    obtenido (tienen libertad para elegir la combinación que prefieran
    de heurísticas e inferencia).
3.  Ejecutar el método de búsqueda CSP local `min_conflicts` e indicar
    el resultado obtenido, con 1000 iteraciones como límite.

Formato de entrega:
===================

La resolución del ejercicio debe realizarse en un archivo llamado
`entrega2.py`, que debe ser subido a la raíz del repositorio
git/mercurial del grupo.

El módulo debe tener una función llamada `resolver`, que reciba el
siguiente parámetro:

-   `metodo_busqueda`: el nombre del método de búsqueda a ejecutar, como
    string con nombres **exáctamente** iguales a los nombres de las
    funciones en SimpleAI (`'backtrack'`, o `'min_conflicts'`).

Al llamar a esta función, se debe ejecutar la búsqueda y devolver el
estado resultante (lo que devuelve el método de búsqueda de SimpleAI).

Los resultados deben subirse también al repositorio en un archivo
llamado `entrega2.txt` con una linea por cada método, con el siguiente
formato para cada una:

``` {.sourceCode .}
nombre_metodo:estado_resultante
```

Ejemplo:

``` {.sourceCode .}
backtrack:{'rey': (0, 0), 'reina': (1, 2), ...}
min_conflicts:{'rey': (0, 0), 'reina': (1, 2), ...}
```

(ejemplo con variables y valores del problema de las reinas, en el caso
de ustedes allí irá lo que de `str(result)` en sus ejecuciones)

**Respetar** nombres de archivos, funciones, parámetros y tipos de datos
**exáctamente** como se dicen en este enunciado. Cualquier falla por no
respetar la interfaz definida, se considera no entregado.
