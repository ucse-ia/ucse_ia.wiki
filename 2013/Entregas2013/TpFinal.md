TP Final.
=========

El objetivo del trabajo práctico final es programar un agente que
aprenda a competir, mediante aprendizaje por refuerzo, al juego
denominado *Fisa y sus 9 papelitos*.

El juego consiste de 2 jugadores que hacen sus movidas de manera
alternada y 9 fichas distribuídas inicialmente en esta disposición:

![image](tablero_inicial.png)

En su turno un jugador puede quitar del tablero la cantidad de fichas
que desee; siempre y cuando las mismas sean adyacentes y estén en la
misma fila.

Desde la partida inicial, esta es una acción válida:

![image](movida_valida.png)

y esta una acción inválida:

![image](movida_invalida.png)

El perdedor es el jugador que retira la última ficha.

Implementación.
===============

La implementación del tp debe ser un módulo python que se llame
**grupoxx.py** que contenga una función **get\_agent(name)** la cual
debe devolver un agente ya entrenado.

El agente debe:

-   tener un método **program(percept)**, el cual recibe una percepción
    y retorna una acción.
-   poseer un campo **name**, el cual se inicializa con un parámetro en
    el constructor.

La percepción que recibe el agente es una **tupla** con las fichas
disponibles en el tablero. Por ejemplo, la percepción para el estado
inicial es: (1, 2, 3, 4, 5, 6, 7, 8, 9)

La acción que debe devolver el agente es una **tupla** con las fichas
que desea quitar. Por ejemplo, la acción válida vista anteriormente es
(8, 9); lo cual va a dejar para el otro agente la percepción (1, 2, 3,
4, 5, 6, 7)

Aprobación y entrega.
=====================

La aprobación del trabajo consiste en realizar la programación y
entrenamiento del agente, entregando el mismo antes de las 18:00 del
7/11.

Ese día vamos a realizar un torneo donde van a participar todos los bots
enviados; contando con premios para los bots que alcancen el podio (1, 2
y 3 puesto).
