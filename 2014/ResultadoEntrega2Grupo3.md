Funciona, la implementación es clara.

Un solo detalle tiene: la restricción `diferente_lineal` no funciona
correctamente, devuelve True para casos donde la restricción se está
violando. Prueben con dos ejemplos, uno donde están en la misma fila, y
otro donde están en la misma columna, y se van a dar cuenta.
