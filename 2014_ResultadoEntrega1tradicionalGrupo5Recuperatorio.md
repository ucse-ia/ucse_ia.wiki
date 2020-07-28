Funciona con problemas y se entiende.

Tiene un problema grave, que para el TP no es suficiente como para
reprobar, pero que en un final sí haría que no se apruebe la práctica.
Oviaron la acción de curar, y curan automáticamente cuando el personaje
llega a una ciudad. En el juego esto no es así, y se explica claramente
que curar cada virus cuesta una acción, por lo que lo mismo tiene que
estar presente en actions, y se tiene que tomar en cuenta en el cálculo
de la heurística. Moverse y curar no son la misma acción, y curar
cuesta, por lo que está bastante mal dejar fuera esa acción y hacerla
gratuitamente en result como parte de otra acción.
