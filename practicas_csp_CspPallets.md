Leer [éste enunciado](https://bitbucket.org/ucsedaria/ia-catedra/wiki/practicas/search/RobotPallets) para mas contexto.

La empresa que necesita la lógica del autoelevador también necesita encontrar, dada una lista de pallets, en cuál de sus 3 depósitos colocar cada uno, teniendo en cuenta lo siguiente:

* Cada pallet se identifica con una tupla que contiene <tipo_pallet, peso>; donde el tipo de pallet puede ser [Explosivo, Comida, Tóxico] y el peso está expresado en toneladas.
* No debe haber pallets Tóxicos adyacentes a pallets de Comida (Se deben considerar también las casillas diagonales como adyacentes).
* Los depósitos no soportan más de 1000 toneladas.
* Los depósitos D1 y D2 cuentan con sistema anti-incendios y son los indicados para colocar los pallets explosivos.
* Los depósitos D1 y D2 son de 5x5 y el depósito D3 es de 7x7.
* No debe haber más de 100 toneladas de explosivo por depósito.
* Los pallets no se puede apilar.

Plantee el problema como un problema de satisfacción de restricciones, definiendo (programando en python y agregando comentarios explicativos) variables, dominios y restricciones (incluyendo variables involucradas y funciones que chequean las restricciones).

![Alt text](https://bytebucket.org/ucsedaria/ia-catedra/wiki/practicas/search/pallets.jpg)

[Solución completa](https://bitbucket.org/ucsedaria/ia-catedra/src/default/practicas/pallets_csp.py)