Entrega 2
=========

1.  Resolver el siguiente problema utilizando los métodos de búsqueda
    tradicional no informada (todos excepto búsqueda bidireccional), y
    luego resolverlo utilizando los métodos de búsqueda tradicional
    informada (avara y A\*). Pueden optar por graph o tree search según
    consideren apropiado.
2.  Comparar cantidad de nodos explorados y tamaño de la frontera con
    cada algoritmo, y expresar conclusiones (intentar explicar por qué
    los algoritmos obtienen mayores o menores valores para esas
    estadísticas en cada caso).

Problema
========

Se tiene una red de computadoras conectadas, y se desea determinar el
mejor camino dentro de la red para enviar un archivo desde la
computadora 15, hacia la computadora 9. Se posee información respecto al
tiempo que demora el archivo en pasar entre las diferentes máquinas
conectadas entre sí (lineas rojas y azules con sus números), y además se
conocen las coordenadas físicas de cada computadora dentro del edificio
(tuplas verdes para cada computadora).

En la mayoría de los casos se ha observado cierta relación entre la
velocidad de transferencia entre dos computadoras y la distancia a la
que se encuentran físicamente entre sí, salvo por algunas conexiones de
baja calidad.

Las computadoras conectadas entre sí, con sus tiempos de transferencia y
sus posiciones son las siguientes:

![mapa](https://bitbucket.org/ucsedar/ia-catedra/raw/a06bd8fc8912a65a24a7bfcc901e4291829af5ea/mapa_redes.png)

Forma de entrega
================

-   Código en repositorio personal: archivo `entrega2.py` en la raíz
-   Respuestas en wiki personal: url `/Entrega2`
