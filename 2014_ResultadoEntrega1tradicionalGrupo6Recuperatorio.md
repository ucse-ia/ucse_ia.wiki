Funciona y se entiende.

Tiene un problema que hace que el árbol de búsqueda crezca mucho
innecesariamente: en actions, si la ciudad está infectada agregan N
acciones iguales de curar. Eso está mal. La acción curar es una sola, el
algoritmo es el que decide o no ir aplicando varias acciones seguidas
iguales. En un estado dado ustedes no tienen que predecir a futuro
cuántas acciones van a hacerse y meterlas en la lista. Ustedes tienen
solo que determinar las acciones que están disponibles en ese momento.
En ese momento, se puede curar, no \"curar 6 veces\".

Piensen que cada acción abre una nueva rama del árbol de búsqueda, son
ramas **paralelas**. No son cosas que se van a ejecutar sucesivamente.
Con lo que ustedes hicieron, el árbol crece teniendo montones de ramas
que llevan a estados iguales porque son la misma acción en todas.
