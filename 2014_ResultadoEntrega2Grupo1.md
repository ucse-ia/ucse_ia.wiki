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

-   Cosas del estilo de `dif = 1`, que podrían ser directamente returns.
-   La restricción de caballos no es correcta (si el caballo está en la
    misma fila, 3 casilleros al costado, dice que se comen).
-   La restricción de la reina podría ser simplemente llamar a la de la
    torre y la del alfil.
