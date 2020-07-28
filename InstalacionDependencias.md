Qué es un administrador de paquetes?
====================================

Es una aplicación a la que uno le pide cosas, y la aplicación las baja
de internet y las instala automáticamente. Por ejemplo, en ubuntu y
varios linux, se usa **Apt**. Con apt uno puede instalar las cosas que
quiera, de forma simple. Ejemplo: quiero instalar firefox, ejecuto:

`sudo apt-get install firefox`

Eso baja firefox de internet y lo instala.

Explicado de a partes:

-   `sudo` para que pueda tener permisos de cambiar cosas en el sistema.
    En linux por defecto un usuario no puede romper nada, con `sudo` le
    damos permiso para que rompa :)
-   `apt-get` es el programa que estamos ejecutando, Apt
-   `install firefox` la acción que le estamos pidiendo que haga Apt
    (como parámetro): \"instalame firefox, che!\"

Python tiene su propio sistema de paquetes, y **pip** es el programa que
usamos como administrador de paquetes python. Vamos entonces a usar pip
para instalar las cosas que sean librerías en python. Por ejemplo:

`sudo pip3 install simpleai`

Con esto instalamos simpleai en nuestra máquina. (`sudo` solo para los
que estén en linux. Los que estén en windows no pongan esa palabra!)

Qué diferencia hay entre pip y apt??
====================================

Muchas! pero puedo resumirlo en lo que a ustedes les va a importar: Apt
se usa para instalar aplicaciones en linux, pip se usa para instalar
librerías de python tanto en linux como en windows.

Si apt es solo de linux, en windows qué uso para instalar programas??
=====================================================================

Windows de por sí no tiene un sistema de paquetes como apt en linux
(buuuuu). Así que cuando tengan que instalar cosas en windows, van a
tener que buscar los instaladores en internet a mano, ejecutarlos, hacer
clicks, etc. **Recuerden, eso es solo cuando NO sean libs de python.
Para las libs de python usamos pip, que anda en windows.**

Ya terminaste con la introducción? Qué tiene que ver con la materia?
====================================================================

Bien, terminé, y ahora entonces explico qué van a necesitar instalar en
sus máquinas para poder correr las cosas que vamos a hacer en la
materia. Son estas cosas, en este orden:

1. Instalar python
==================

-   **Linux**: `sudo apt-get install python3` (eso les va a instalar la
    mejor versión de python3 para sus linuxes, puede ser 3.5 o superior,
    por ejemplo, `python3.6`)
-   **Windows**: no viene instalado (buuu) y tampoco tiene un sistema de
    paquetes como para instalarlo sin hacer nada (más buuuu). Así van a
    [python.org](http://python.org), descargan la versión 3.xxx más
    nueva que corresponda a su windows (**atención!** dije 3.x, no 2.x),
    y la instalan (siguiente siguiente siguiente acepto siguiente).

2. Instalar pip
===============

-   **Linux**: `sudo apt-get install python3-pip`
-   **Windows**: no hay sistema de paquetes (buuu again), pero
    [acá](http://stackoverflow.com/questions/4750806/how-to-install-pip-on-windows)
    hay un poco de explicación de cómo instalarlo (recuerden, usamos
    python 3.x).

3. Instalar graphviz (una cosa mágica que genera grafos)
========================================================

-   **Linux**: `sudo apt-get install graphviz`
-   **Windows**: no hay sistema de paquetes (buuu, 5to). Bajen el
    instalador desde [acá](http://www.graphviz.org/Download_windows.php)
    y prueben si anda (yo nunca lo hice)

4. Instalar varias librerías de python: simpleai, pydot y flask
===============================================================

-   **Linux**: `sudo pip3 install simpleai pydot flask`
-   **Windows**: moverse en la consola a la carpeta `C:\Python3\Scripts`
    (Esa es la carpeta de instalación por defecto). Ahí para instalar
    las librerías ejecutan: `pip install simpleai pydot flask`

5. Instalar git o mercurial para manejarse con los repos
========================================================

Si van a usar Mercurial:

-   **Linux**: `sudo apt-get install mercurial`
-   **Windows**: busquen instalador [acá](http://mercurial.selenic.com/)
    (ya ni digo buu)

Si van a usar Git:

-   **Linux**: `sudo apt-get install git`
-   **Windows**: busquen instalador
    [acá](https://git-scm.com/download/win) (ya ni digo buu)

6. Actualizar simpleai (O cualquier otra librería)
==================================================

-   **Linux**: `sudo pip3 install simpleai --upgrade`
-   **Windows**: Moverse en la consola a la carpeta `Scripts` que está
    dentro del directorio de instalación de Python (Usualmente es
    `C:\Python3\Scripts`) y ahí dentro ejecutar
    `pip install simpleai --upgrade`.
