Enunciados y resultados de las entregas
=======================================

  ------------------------------------------------------------- ---------
  Enunciado                                                     Fecha de
                                                                entrega

  [Entrega1 parte 1](Entrega1tradicional)                       15/9

  [Entrega1 parte 2](Entrega1local)                             29/9

  [Entrega2](Entrega2)                                          13/10

  [TP Final](https://goo.gl/8LtZ1V)                             10/11
  ------------------------------------------------------------- ---------

Ex Grupo 1 (solo entrega 1 tradicional)
=======================================

Integrantes: Gomez Martin, Mitri Alejandro

Repo: (hg) <https://bitbucket.org/AlejandroMitri/mitrigomezia>

Estado entregas:

-   Entrega 1 tradicional: **✔ entregado, ✔ aprobado**

    > -   **💬** La comprobación de meta podía hacerse simplemente
    >     fijándose si alguna de las coordenadas era 0 o 9, o generando
    >     las posiciones de alguna manera automatizada.
    > -   **✖** En el txt, los costos de las soluciones no están bien.
    >     El costo de la solución es la suma del costo de las acciones
    >     que nos llevan desde el inicial hasta la meta por el camino
    >     encontrado. Lo confundieron con la cantidad de nodos
    >     visitados?

Grupo 2
=======

Integrantes: Gonzalo Onisimchuk, Diego Zabala

Repo: (git) <https://bitbucket.org/onisimchukzabala/onisimchukzabala>

Estado entregas:

-   Entrega 1 tradicional: **✔ entregado, ✔ aprobado**

    > -   **💬** La representación del estado no necesitaba tener el
    >     tablero completo, ya que solo la posición del rey es \"lo que
    >     va cambiando en el mundo\". Lo demás es conocimiento previo,
    >     que no cambia, y por eso no hace falta llevarlo en el estado.
    >     No está \"mal\", pero les complica un poco algunas cosas.
    > -   **✖** Para el tipo de algoritmos que estuvimos trabajando, es
    >     incorrecto tener acciones que no hacen nada. El filtrado para
    >     impedir que el rey sea atacado, debe hacerse en actions, y no
    >     en result. Este error es lo que les causó que el algoritmo
    >     `A*` demore muchísimo, por ejemplo.
    > -   **✖** En el txt, las profundidades de las soluciones no están
    >     bien. La profundidad de la solución la profundidad del nodo en
    >     el árbol de búsqueda (que es básicamente la cantidad de
    >     acciones que nos llevan desde el inicial hasta la meta por el
    >     camino encontrado). Lo confundieron con la cantidad de nodos
    >     visitados?

-   Entrega 1 local: **✔ entregado, ✔ aprobado**

    > -   El estado inicial que definieron no tiene 30 soldados,
    >     sino 20. Eso hace que funcionen mal los algoritmos que no usan
    >     estados iniciales al azar, y que estén mal las estadísticas
    >     para esos mismos algoritmos. Se los considero bien porque es
    >     claramente un despiste en un range(), no por no saber resolver
    >     el problema :)
    > -   El código de la función soldados() se puede simplificar,
    >     reemplazando todo con solo una linea: \"item in state\".
    > -   No era necesario definir cost(), ya que los algoritmos de
    >     búsqueda local no usan costo de acción.
    > -   Value() funciona pero tiene algunas cosas raras. El primer
    >     elif dentro de value() está mal escrito (deberían ser ands, no
    >     ors), pero por casualidad (por cómo está armado lo anterior)
    >     funciona. Además en ese elif no se deberían chequear los
    >     bordes, porque si está ahí ya se sabe que no está en el borde
    >     (si no hubiera entrado en el if anterior). Y los \"sumAll +=
    >     0\" no son necesarios, jeje.

-   Entrega 2: **✔ entregado, ✔ aprobado**

    > -   Esta versión está mucho más clara :)
    > -   La restricción c\_1 está mal, me parece que confundieron
    >     MOTORES por BATERIAS.

Grupo 3
=======

Integrantes: Colombo, Imhoff, Imhoff

Repo: (git) <https://bitbucket.org/emacolombo/ia-imhoff-colombo>

Estado entregas:

-   Entrega 1 tradicional: **✔ entregado, ✔ aprobado**

    > -   **💬** Todo el contenido de `result()` se podría reemplazar con
    >     una linea: `return action[1]`. De hecho tiene algunas lineas
    >     que si las borran el código sigue funcionando igual, jeje :)

-   Entrega 1 local: **✔ entregado, ✔ aprobado**

    > -   El último else en chequearAlrededores() no es necesario.

-   Entrega 2: **✔ entregado, ✔ aprobado**

Grupo 4
=======

Integrantes: Pastore federico, Scarafia juan ignacio

Repo: (git) <https://bitbucket.org/jscarafia/scaraf-apastoreia>

Estado entregas:

-   Entrega 1 tradicional: **✔ entregado, ✔ aprobado**

    > -   **💬** `actions()` se puede simplificar un montón, se
    >     complicaron mucho con esa forma de guardar la info de los
    >     soldados.
    > -   **✖** En el txt, los costos de las soluciones no están bien.
    >     El costo de la solución es la suma del costo de las acciones
    >     que nos llevan desde el inicial hasta la meta por el camino
    >     encontrado. Lo confundieron con la cantidad de nodos
    >     visitados?

-   Entrega 1 local: **✔ entregado, ✔ aprobado**
-   Entrega 2: **✔ entregado, ✔ aprobado**

    > -   La restricción UsarBateria funciona mal, ya que no cuenta
    >     realmente los sistemas que consumen baterías, sino que siempre
    >     \"cree\" que hay 4.

Grupo 5
=======

Integrantes: Gauchat, Pellegrinet

Repo: (git) <https://bitbucket.org/Aneurysm/ia-gauchat-pellegrinet>

Estado entregas:

-   Entrega 1 tradicional: **✔ entregado, ✔ aprobado**

    > -   **💬** La representación del estado no necesitaba tener el
    >     tablero completo, ya que solo la posición del rey es \"lo que
    >     va cambiando en el mundo\". Lo demás es conocimiento previo,
    >     que no cambia, y por eso no hace falta llevarlo en el estado.
    >     No está \"mal\", pero les complica un poco algunas cosas.
    > -   **💬** Tienen un poco de chequeos repetidos entre
    >     `available_position()` y `actions()`.

-   Entrega 1 local: **✔ entregado, ✔ aprobado**

    > -   En position\_score() no hace falta chequear por fila y columna
    >     dentro del tablero, ya que de todas formas después solo se
    >     fija si esa tupla existe dentro del estado.
    > -   Muy buen uso de itertools y comprehensions en actions() :)

-   Entrega 2: **✔ entregado, ✔ aprobado**

    > -   El código de las restricciones se puede simplificar bastante
    >     usando el operador \"in\".
    > -   Interesante lo de dibujar :)

Grupo 6
=======

Integrantes: Kopech Camila, Castagno Giorgina, Delpuppo Miguel

Repo: (git) <https://github.com/giocastagno/Delpuppo_Kopech_Castagno>

Estado entregas:

-   Entrega 1 tradicional: **✔ entregado, ✔ aprobado**

    > -   **💬** La representación del estado no necesitaba tener el
    >     tablero completo, ya que solo la posición del rey es \"lo que
    >     va cambiando en el mundo\". Lo demás es conocimiento previo,
    >     que no cambia, y por eso no hace falta llevarlo en el estado.
    >     No está \"mal\", pero les complica un poco algunas cosas.
    > -   **💬** La lógica en general se puede simplificar mucho, en
    >     especial en `definir_soluciones()` y `actions()`, el chequeo
    >     de soldados.

-   Entrega 1 local: **✔ entregado, ✔ aprobado**

    > -   En actions() se puede reducir un poco el tiempo de
    >     procesamiento si se buscan los espacios vacíos y soldados por
    >     separado (como está ahora, por cada espacio vacío, vuelve a
    >     recorrer todo el tablero buscando los soldados).

-   Entrega 2: **✔ entregado, ✔ aprobado**

    > -   La restricción bateria\_2 funciona mal, ya que no cuenta
    >     realmente los sistemas que consumen baterías, sino que siempre
    >     \"cree\" que hay 4.

Grupo 7
=======

Integrantes: David Parmit, Marianela Rodriguez, Maximiliano Talenti

Repo: (git) <https://github.com/MaxiTalenti/IA>

Estado entregas:

-   Entrega 1 tradicional: **✔ entregado, ✔ aprobado**

    > -   **✖** En el txt, los costos de las soluciones no están bien.
    >     El costo de la solución es la suma del costo de las acciones
    >     que nos llevan desde el inicial hasta la meta por el camino
    >     encontrado. Lo confundieron con la cantidad de nodos
    >     visitados?
    > -   **✖** En el txt, las profundidades de las soluciones no están
    >     bien. La profundidad de la solución la profundidad del nodo en
    >     el árbol de búsqueda (que es básicamente la cantidad de
    >     acciones que nos llevan desde el inicial hasta la meta por el
    >     camino encontrado). Lo confundieron con la cantidad de nodos
    >     visitados?
    > -   **✖** En las explicaciones, habla de que las búsquedas no son
    >     óptimas. La falta de optimalidad no es lo que está causándoles
    >     problemas de memoria, sino bucles infinitos por falta de
    >     control de estados repetidos.

-   Entrega 1 local: **✔ entregado, ✔ aprobado**

    > -   Lo de ejecutar 10 veces cada algoritmo y elegir el mejor
    >     resultado, no tenía que hacerse en resolver(). Esta función
    >     solo tiene que ejecutar el método pedido una vez y devolver el
    >     resultado. Lo de ejecutar 10 veces, era para las estadísticas
    >     que entregaban en el archivo .txt.

-   Entrega 2: **✔ entregado, ✔ aprobado**

    > -   La restricción ubicacion\_motores debería ser unaria. Como
    >     está hecha funciona, pero bastante más lento de lo necesario.
    > -   La restricción sist\_cabinas está forzando a que las cabinas
    >     siempre tengan sistemas de vida extraterrestre conectados,
    >     cosa que es incorrecta.
    > -   La restricción bahias\_cabinas está forzando a que las cabinas
    >     siempre tengan bahías de carga conectadas, cosa que es
    >     incorrecta.
    > -   La restricción usar\_todos no era necesaria. No es problema
    >     que la hayan agregado (no les resta nada), pero es bueno
    >     aclararlo :)
    > -   En general, los problemas que tuvieron fueron que exigieron
    >     más condiciones a la solución que lo que el problema pedía,
    >     por eso los resultados siguieron siendo válidos. Pero tengan
    >     ojo en malinterpretar/programar distinto tantas restricciones,
    >     en otros casos muy fácilmente puede suceder lo opuesto.

Ex Grupo 8 (solo entrega 1 tradicional)
=======================================

Integrantes: Albornoz Ezequiel, Zanoni Ariel

Repo: (git) <https://github.com/EzeAlbornoz5/Inteligencia-Artificial-TP>

Estado entregas:

-   Entrega 1 tradicional: **✔ entregado, ✔ aprobado**

    > -   **💬** `actions()` se puede simplificar un montón, se
    >     complicaron mucho con esa forma de guardar la info de los
    >     soldados.

Grupo 8 (a partir de entrega 1 local)
=====================================

Integrantes: Albornoz Ezequiel, Zanoni Ariel, Gomez Martín

Repo: (git) <https://github.com/EzeAlbornoz5/Inteligencia-Artificial-TP>

Estado entregas:

-   Entrega 1 local: **✔ entregado, ✔ aprobado**
-   Entrega 2: **✔ entregado, ✔ aprobado**

    > -   La restricción usar\_todos no era necesaria. No es problema
    >     que la hayan agregado (no les resta nada), pero es bueno
    >     aclararlo :)
    > -   HOLA GRUPO 8! :D

Grupo 9
=======

Integrantes: Rodriguez Nicolas

Repo: (git) <https://github.com/nicorodriguezx/IA>

Estado entregas:

-   Entrega 1 tradicional: **✔ entregado, ✔ aprobado**

    > -   **💬** Como recomendación, si tienen prints deberían dejarlos
    >     desactivados de alguna forma al entregar, si no se mezcla la
    >     salida de eso con la salida de mis correcciones. Les puede
    >     servir mucho usar el TerminalViewer, para no hacer prints :)
    > -   **✖** En el txt, en el primer caso se nota que por despieste
    >     pusiste un valor en la posición incorrecta.

-   Entrega 1 local: **✔ entregado, ✔ aprobado**

    > -   En result() les podría haber simplificado un poco el código
    >     usar la función enumerate().
    > -   Falta el resultado del caso de beam search, pero no hay
    >     problema, recuerdo que hablamos en clases por el tema de mi
    >     error de cálculo de tiempos :)

-   Entrega 2: **✔ entregado, ✔ aprobado**

    > -   La función limitrofes se podría reemplazar por un diccionario
    >     :)
    > -   La restricción vida\_extraterrestre está forzando a que las
    >     cabinas siempre tengan sistemas de vida extraterrestre
    >     conectados, cosa que es incorrecta.
    > -   La restricción bahias\_y\_cabinas está forzando a que las
    >     cabinas siempre tengan bahías de carga conectadas, cosa que es
    >     incorrecta.

Grupo 10
========

Integrantes: Alarcon Fernando, Ferrero Juan Pablo, Tesio Gianluca

Repo: (git) <https://bitbucket.org/GianlucaTesio/inteligenciaartificial>

Repo anterior: (git)
<https://github.com/feralarcon02/InteligenciaArtificial>

Estado entregas:

-   Entrega 1 tradicional: **✔ entregado, ✔ aprobado**

    > -   **💬** La representación del estado no necesitaba tener el
    >     tablero completo, ya que solo la posición del rey es \"lo que
    >     va cambiando en el mundo\". Lo demás es conocimiento previo,
    >     que no cambia, y por eso no hace falta llevarlo en el estado.
    >     No está \"mal\", pero les complica un poco algunas cosas.
    > -   **💬** La lógica de `actions()` se puede simplificar mucho, en
    >     especial el chequeo de soldados.

-   Entrega 1 local: **✔ entregado, ✔ aprobado**

    > -   Re interesante la forma en la que pensaron value(), comparando
    >     pares de soldados, no se me había ocurrido que se podía hacer
    >     así. Aunque resultó bastante más complicada que la forma en la
    >     que el resto lo pensó (ir mirando cada posición, y si estaba
    >     vacía, contar los soldados adyacentes).

-   Entrega 2: **✔ entregado, ✔ aprobado**

    > -   Me llevó un rato entender lo que hicieron con la variable
    >     letras y la función estan\_conectados. Se podría reemplazar
    >     todo con un diccionario :)
    > -   Qué hace esto?:
    >
    > > if len(valores) == 1:
    > >
    > > :   hola = 3
    > >
    > -   Las restricciones que involucran más de una variable están
    >     funcionando mal, ya que permiten validar en casos donde las
    >     cosas no están conectadas. Por ejemplo, para la tupla de
    >     variables A-B-C, si los valores son laser-bahia-cabina, la
    >     restricción de que las bahías tienen que tener cabinas
    >     conectadas dice que está ok porque encontró una bahía y una
    >     cabina, cuando en realidad B y C no están conectadas así que
    >     ni corresponde chequearlo entre ellas dos para ese caso (y sí
    >     debería chequearse luego B con sus vecinos).
    > -   En general, varias restricciones se podrían simplificar
    >     bastante en código.

Grupo 11
========

Integrantes: Aguilar Agustin, Bianco Mauro, Sosa Emiliano

Repo: (git) <https://bitbucket.org/aguaguilar/inteligenciaartificialtp>

Repo anterior: (git)
<https://github.com/aguaguilar/InteligenciaArtificialTP>

Estado entregas:

-   Entrega 1 tradicional: **✔ entregado, ✔ aprobado**

    > -   **💬** La representación del estado no necesitaba tener el
    >     tablero completo, ya que solo la posición del rey es \"lo que
    >     va cambiando en el mundo\". Lo demás es conocimiento previo,
    >     que no cambia, y por eso no hace falta llevarlo en el estado.
    >     No está \"mal\", pero les complica un poco algunas cosas.
    > -   **💬** `heuristic()` se puede simplificar un poco.

-   Entrega 1 local: **✔ entregado, ✔ aprobado**

    > -   En actions() se puede reducir un poco el tiempo de
    >     procesamiento si se buscan los espacios vacíos y soldados por
    >     separado (como está ahora, por cada soldado, vuelve a recorrer
    >     todo el tablero buscando los espacios vacíos).

-   Entrega 2: **✔ entregado, ✔ aprobado**

    > -   Interesante que eligieron generar automáticamente las tuplas
    >     de vecinos de cada variable a partir de las conexiones.

Grupo 12
========

Integrantes: Gueli, Lazzaroni, Morlacchi

Repo: (git) <https://bitbucket.org/matiasgueli/guelimorlacchilazzaroni>

Estado entregas:

-   Entrega 1 tradicional: **✔ entregado, ✔ aprobado**
-   Entrega 1 local: **✔ entregado, ✔ aprobado**

    > -   En actions() se puede reducir un poco el tiempo de
    >     procesamiento si se buscan los espacios vacíos y soldados por
    >     separado (como está ahora, por cada espacio vacío, vuelve a
    >     recorrer todo el tablero buscando los soldados).
    > -   La función generate\_random\_state() está generando estados
    >     con un soldado de más, por lo que los resultados y
    >     estadísticas de los algoritmos que usan estados iniciales
    >     aleatorios, estarían incorrectos. Como es claramente un
    >     despiste y no que no saben hacerlo, se los considero como bien
    >     :).

-   Entrega 2: **✔ entregado, ✔ aprobado**

    > -   La restricción de motores no está bien programada, por lo que
    >     nunca permite utilizar motores.

Grupo 13
========

Integrantes: Galindez, Canavese

Repo: (git) <https://github.com/ivangalindez/inteligencia>

Estado entregas:

-   Entrega 1 tradicional: **✔ entregado, ✔ aprobado**

    > -   **✖** La heurística no es admisible. Por ejemplo, en (0, 7),
    >     que es una meta, la heurística devuelve un costo estimado de 2
    >     (sobreestima, por eso no es admisible). Esto es lo que hace
    >     que el algoritmo `A*` no devuelva la solución óptima,
    >     erroneamente.
    > -   **💬** La lógica de `actions()` se puede simplificar mucho, en
    >     especial el chequeo de soldados.

-   Entrega 1 local: **✔ entregado, ✔ aprobado**

    > -   En actions() se puede reducir un poco el tiempo de
    >     procesamiento si se buscan los espacios vacíos y soldados por
    >     separado (como está ahora, por cada soldado, vuelve a recorrer
    >     todo el tablero buscando los espacios vacíos).

-   Entrega 2: **✔ entregado, ✔ aprobado**

    > -   La restricción motorLugares debería ser unaria (o simplemente
    >     limitar los dominios). Como está hecha funciona, pero bastante
    >     más lento de lo necesario.
    > -   En slotsPares les faltó la conexión entre los slots G y H, lo
    >     que permite generar soluciones incorrectas. Lo dejamos pasar
    >     porque es un despiste.
    > -   La restriccion extraterrestreCabina está mal programada: como
    >     está, obliga a que siempre las cabinas tengan sistemas de vida
    >     extraterrestre conectados, cosa que no es lo que decía la
    >     restricción de la consigna.
    > -   La restricción TodosModulos no era necesaria. No es problema
    >     que la hayan agregado (no les resta nada), pero es bueno
    >     aclararlo :)

Grupo 14
========

Integrantes: Barsotti Alejandro, Sclerandi Wendy

Repo: (git)
<https://bitbucket.org/alejandrobarsotti/ia-barsotti-sclerandi>

Estado entregas:

-   Entrega 1 tradicional: **✔ entregado, ✔ aprobado**

    > -   **💬** La representación del estado no necesitaba tener el
    >     tablero completo, ya que solo la posición del rey es \"lo que
    >     va cambiando en el mundo\". Lo demás es conocimiento previo,
    >     que no cambia, y por eso no hace falta llevarlo en el estado.
    >     No está \"mal\", pero les complica un poco algunas cosas.
    > -   **💬** Hay algunos chequeos de más en `is_goal()`, ya que desde
    >     `actions()` no se permite ir a posiciones atacadas.

-   Entrega 1 local: **✔ entregado, ✔ aprobado**
-   Entrega 2: **✔ entregado, ✔ aprobado**

    > -   Interesante que eligieron generar automáticamente las tuplas
    >     de vecinos de cada variable a partir de las conexiones.
