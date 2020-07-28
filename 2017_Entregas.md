Enunciados y resultados de las entregas
=======================================

  ------------------------------------------------------------- ---------
  Enunciado                                                     Fecha de
                                                                entrega

  [Entrega1](Entrega1)                                          28/9

  [Entrega2](Entrega2)                                          12/10
  ------------------------------------------------------------- ---------

Correcciones
============

Grupo 01
--------

Repo: <http://bitbucket.org/ftrucco/artificialintelligence>

Integrantes: Burdisso Nahuel, Franco Ignacio, Trucco Franco

Entrega 1: **aprobada**

Observaciones:

La heurística no es admisible, por lo que charlamos en clases. En este
caso anda, pero hay casos en los que no andaría bien.

Estaría bueno que para practicar, intenten hacerla admisible.

El código es bastante claro. Nomás simplificaría la lógica de enum(), y
usaría algunas constantes o enums para que sea más fácil de entender.
Ej: para que no haya tanto `x[2]`, `if action[1] == 1`, etc, podrían
hacer cosas como `robot[TEMPERATURA]`, `if action[EMPUJAR]` (siendo
booleano), etc.

Entrega 2: **aprobada**

Observaciones:

El código me fue bastante difícil de entender. Estaría bueno en lugar de
usar tanto `elemento[numero]`, mejor usar nombres representativos. Ej:
en lugar de
`restricc.append(((elementos[1], elementos[21]), mismo_vikingo))`, sería
muchísimo más fácil de entender
`restricc.append((("armadura_verde", "escudo_mil_pajaros"), mismo_vikingo))`.
Y esto es no solo para quienes corregimos, sino para ustedes mismos
mientras programan. Van a renegar mucho menos de esa forma :)

Este era Agnar, no Ragnar Lobrok, jeje.

Grupo 02
--------

Repo: <http://bitbucket.org/JLazzaroni/jlazzaroni-ia>

Integrantes: Jose Lazzaroni

Entrega 1: **aprobada**

Observaciones:

Están generando acciones diferentes de uso de extintor por cada aparato,
cosa que no era necesaria, ya que cuando el robot usa el extintor enfría
a todos los aparatos que estén en su posición. Así que solo bastaría con
una acción extinguir sin especificar aparato, porque todas tienen el
mismo resultado.

Entrega 2: **aprobada**

Observaciones:

Muy claro el código.

Grupo 03
--------

Repo: <http://github.com/d22m9p92/InteligenciaArtificial>

Integrantes: David Parmit, Marianela Rodriguez

Entrega 1: **aprobada**

Observaciones:

Los nombres de variables son un poco confusos, mucho uso de nombres que
no son lo que la variable tiene dentro, complicando bastante entender el
código. (Ej: \"lista\" tiene un solo aparato, \"i\" que no es un número
sino una tupla, \"objeto\" que no tiene un objeto sino una dirección,
etc)

Entrega 2: **aprobada**

Observaciones:

Bastante claro el código. Algunas cosas se podrían duplicar menos, pero
se entiende bien.

Grupo 04
--------

Repo: <http://bitbucket.org/matiasgueli/imhoffgueli>

Integrantes: Karen Imhoff, Matias Gueli

Entrega 1: **aprobada**

Observaciones:

Bastante claro. Nomás usaría algunas constantes para que sea más fácil
de entender. Ej: para que en lugar de `x[0]`, diga cosas como
`robot[POSICION]`.

Entrega 2: **aprobada**

Observaciones:

Muy claro el código.

Grupo 05
--------

Repo: <http://bitbucket.org/repo_nferrari/ia>

Integrantes: Antonela Orellano, Nicolas Ferrari, Sofia Di Nonno

Entrega 1: **aprobada**

Observaciones:

Usen `for`! :D No hace falta que reinventen el `for` usando `while` a
pata.

Hay algunas cosas bastante complicadas innecesariamente, como el uso de
esas variables globales para las acciones.

Entrega 2: **aprobada**

Observaciones:

Muy claro el código.

Grupo 06
--------

Repo: <http://bitbucket.org/jscarafia/scaraf-apastoreia>

Integrantes: Federico Pastore, Juan Scarafia

Entrega 1: **aprobada**

Observaciones:

Se puede simplificar bastante el código, pero igual está bastante
legible. (hay código de más, pero el código usa variables claras, etc).

Por ejemplo, hay muchos bloques copiados y pegados que simplemente se
podrían haber escrito una sola vez, fuera del ifs. El peor ejemplo es el
de la lógica de sumar temperatura: es exáctamente igual en todos los
lugares que la copiaron. La podrían haber escrito una sola vez al inicio
de `result()` y listo :)

La heurística no es admisible, por lo que charlamos en clases. En este
caso anda, pero hay casos en los que no andaría bien.

Estaría bueno que para practicar, intenten hacerla admisible.

Usaría algunas constantes para que sea más fácil de entender, y más el
`for` normal sobre las listas en lugar de sobre `range()`. Ej: para que
en lugar de `for aparato in range...: state[aparato][0]`, diga cosas
como `for aparato in state: ... aparato[POSICION]`.

Entrega 2: **aprobada**

Observaciones:

El código es claro, pero no está bueno que hayan hecho una sola gran
restricción que tiene la lógica de todas las restricciones a la vez.
Funcionaría bastante mejor y sería más legible si fuesen funciones
separadas, y no es para nada complicado separarlo.

Grupo 07
--------

Repo: <http://github.com/mbruera23/InteligenciaArtificial>

Integrantes: Misael Bruera

Entrega 1: **aprobada**

Observaciones:

La nueva heurística es muy buena :)

Bastante claro, aunque te conviene más usar `for` y `enumerate`, que los
`while`. Y usaría algunas constantes para que sea más fácil de entender.
Ej: para que en lugar de `ap[2]`, diga cosas como
`aparato[TEMPERATURA]`.

Entrega 2: **no aprobada**

Observaciones:

Muy claro el código.

Grupo 08
--------

Repo: <http://github.com/gabrieltassone/InteligenciaArtificial>

Integrantes: Nicolas Martinez, Mauro Rosso, Gabriel Tassone

Entrega 1: **aprobada**

Observaciones:

Por cómo lo pensaron, en lugar de `list2tuple(cosa)` podrían haber usado
`tuple(cosa)` y listo :) (y lo mismo con `tuple2list(cosa)`,
reemplazable con `list(cosa)`).

El código se puede simplificar bastante, hay unas cuántas cosas que dan
muchas vueltas innecesariamente (`is_goal` por ejemplo podría
reemplazarse por 2 lineas mucho más fáciles de entender :)) y bloques de
código repetido que podrían escribirse una sola vez. Esto es algo que
les afecta principalmente a ustedes, ya que les complica seguir y hacer
andar su propio código.

Entrega 2: **aprobada**

Observaciones:

El código es claro, pero no está bueno que hayan hecho una sola gran
restricción que tiene la lógica de todas las restricciones a la vez.
Funcionaría bastante mejor y sería más legible si fuesen funciones
separadas, y no es para nada complicado separarlo.

Grupo 09
--------

Repo: <http://github.com/mfgomez93/InteligenciaArtificial>

Integrantes: Storani Gian, Perren Ignacio, Gomez Martin

Entrega 1: **aprobada**

Observaciones:

Tienen código que no están usando, `list2tuple` y `tuple2list`. Y les re
recomiendo usar nombres de variables más descriptivos que a, b, c, d,
e.. jeje.

Igualmente el código es bien entendible, y la heurística es muy buena :)

Hay un detalle en las estadísticas, puede que hayan confundido las
columnas (pero igual lo entendí).

Entrega 2: **aprobada**

Observaciones:

Los nombres de variables son mucho más fáciles de entender si son textos
en lugar de números del 0 al 24 :) Comparen este resultado:
`{0: AGNAR, 1: CNUT, 15: BJARNI, 18: BJARNI... }`, con este otro:
`{'Posicion 1': AGNAR, 'Posicion 2': CNUT, 'Escudo trebol': BJARNI, 'Escudo dragon': BJARNI... }`.

Mucho más fácil de entender, y no solo para quienes corregimos, sino
para ustedes mismos mientras lo programan y cuando tratan de ver si anda
bien, corregirlo, etc.

Grupo 10
--------

Repo: <https://bitbucket.org/gdrubich/entregas-ia-d.p>

Integrantes: Perassi Ignacio, Drubich German

Entrega 1: **aprobada**

Observaciones:

Muy buena heurística! El código muy entendible.

Entrega 2: **aprobada**

El código es claro, pero en algunas partes estaría bueno en lugar de
usar tanto `variables[numero]`, mejor usar nombres representativos. Ej:
en lugar de
`restricciones.append(((variables[3], variables[6]), match_attr))`,
sería muchísimo más fácil de entender
`restricciones.append((('Armadura verde', 'Escudo cruz'), match_attr))`.
Y esto es no solo para quienes corregimos, sino para ustedes mismos
mientras programan. Van a renegar mucho menos de esa forma :)
