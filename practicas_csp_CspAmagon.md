Leer [éste enunciado](practicas_search_BusquedaAmagon) para mas contexto.

Ahora que la empresa tiene automatizado por completo su depósito quiere determinar la distribución inicial de las cajas en los racks. Para ello debe tener en cuenta lo siguiente:

* Cada caja se identifica con una tupla que contiene <tipo_caja, peso>; donde el tipo de caja puede ser [Explosivo, Comida, Tóxico] y el peso está expresado en kilos.
* No debe haber cajas con contenido tóxico y de comida en el mismo rack.
* Los racks no soportan más de 1000 kilos.
* Cada columna del rack puede apilar hasta 10 cajas.
* Solo los racks 1 y 2 pueden contener explosivos.

Plantee el problema como un problema de satisfacción de restricciones, definiendo (programando en python y agregando comentarios explicativos) variables, dominios y restricciones (incluyendo variables involucradas y funciones que chequean las restricciones).

[[practicas_amagon.png]]

[Solución completa](https://github.com/ucse-ia/ucse_ia/blob/master/practicas/amagon_csp.py)
