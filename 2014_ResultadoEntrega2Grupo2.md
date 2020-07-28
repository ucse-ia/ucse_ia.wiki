No funciona así como está, pero por un error de no interpretar bien la
consigna: los parámetros que recibe resolver son las cosas que tienen
que pasar directamente al método de búsqueda. No son strings con nombres
de constantes, son **las constantes**. Ej: no se pasa
`"HIGHEST_DEGREE_VARIABLE"`, se pasa la constante
`HIGHEST_DEGREE_VARIABLE`, o sea, `"hdv"`, que es lo que recibe
`backtrack`. Ustedes simplemente tenían que hacer:

``` {.sourceCode .python
resultado = backtrack(csp, 
inference=loquequieran,
variable_heuristic=heuristica_variable,
value_heuristic=heuristica_valor)}
```

Arreglando eso funciona, la implementación es medianamente clara, se
podrían simplificar/mejorar algunas cosas.

-   Cosas como `pieza1, pieza2 = [pieza for pieza in variables]`, que
    podría ser simplemente `pieza1, pieza2 = variables`.
-   La restricción del rey no es correcta (no mira las diagonales).

Y tiene algo mal bastante importante:

Chequean todas las restricciones para todos los pares posibles de
variables. Eso no se tiene que hacer así, porque hace **muchísimo** más
lentos todos los algoritmos, chequeando una cantidad gigante de
restricciones innecesarias (llamando a las funciones para restricciones
que no tendrían que chequearse).

Por ejemplo, se va a estar llamando un montón de veces a la restricción
`no_en_diagonal` para las dos torres, para los caballos, etc, cuando no
hace falta chequear esa restricción. Las restricciones **solo** tienen
que involucrar a las variables realmente relacionadas en la restricción,
y no \"todas contra todas en todas las restricciones\", como ustedes
hicieron.
