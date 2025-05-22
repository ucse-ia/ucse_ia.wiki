# Qué es un administrador de paquetes?

Es una aplicación a la que uno le pide cosas, y la aplicación las baja
de internet y las instala automáticamente. Por ejemplo, en ubuntu y
varios linux, se usa **APT**. Con `apt` uno puede instalar las cosas que
quiera, de forma simple. Ejemplo: quiero instalar firefox, ejecuto:

`sudo apt-get install firefox`

Eso baja firefox de internet y lo instala.

Explicado de a partes:

* `sudo` para que pueda tener permisos de cambiar cosas en el sistema.
  En linux por defecto un usuario no puede romper nada, con `sudo` le
  damos permiso para que rompa :)
* `apt-get` es el programa que estamos ejecutando, Apt
* `install firefox` la acción que le estamos pidiendo que haga Apt
  (como parámetro): "¡instalame firefox, che!"

Python tiene su propio sistema de paquetes, y `uv` es una herramienta moderna que nos permite tanto instalar librerías como crear entornos virtuales. Vamos entonces a usar `uv` para instalar las cosas que sean librerías en python. Por ejemplo:

`uv pip install simpleai`

Con esto instalamos `simpleai` en un entorno virtual que `uv` maneja automáticamente.

# Qué diferencia hay entre `uv` y `apt`??

Muchas! pero puedo resumirlo en lo que a ustedes les va a importar: `apt`
se usa para instalar aplicaciones en linux, mientras que `uv` se usa para instalar
librerías de python de forma aislada, tanto en linux como en windows.

# Si apt es solo de linux, en windows qué uso para instalar programas??

Windows de por sí no tiene un sistema de paquetes como apt en linux
(buuuuu). Así que cuando tengan que instalar cosas en windows, van a
tener que buscar los instaladores en internet a mano, ejecutarlos, hacer
clicks, etc. **Recuerden, eso es solo cuando NO sean libs de python.
Para las libs de python usamos `uv`, que anda en windows también.**

# Ya terminaste con la introducción? Qué tiene que ver con la materia?

Bien, terminé, y ahora entonces explico qué van a necesitar instalar en
sus máquinas para poder correr las cosas que vamos a hacer en la
materia. Son estas cosas, en este orden:

## 1. Instalar python

* **Linux**: `sudo apt-get install python3` (eso les va a instalar la
  mejor versión de python3 para sus linuxes, puede ser 3.5 o superior,
  por ejemplo, `python3.6`)
* **Windows**: no viene instalado (buuu) y tampoco tiene un sistema de
  paquetes como para instalarlo sin hacer nada (más buuuu). Así van a
  [python.org](http://python.org), descargan la versión 3.xxx más
  nueva que corresponda a su windows (**atención!** dije 3.x, no 2.x),
  y la instalan (siguiente siguiente siguiente acepto siguiente).

## 2. Instalar `uv`

* **Linux y Windows**: Usen el comando oficial de instalación con `curl` o `powershell`, como está detallado en la [documentación oficial](https://docs.astral.sh/uv/getting-started/installation/#standalone-installer). Un ejemplo para linux/macOS sería:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

En Windows pueden seguir el método para PowerShell que se detalla ahí mismo.

## 3. Instalar graphviz (una cosa mágica que genera grafos)

* **Linux**: `sudo apt-get install graphviz`
* **Windows**: no hay sistema de paquetes (buuu, 5to). Bajen el
  instalador desde [acá](http://www.graphviz.org/Download_windows.php)
  y prueben si anda (yo nunca lo hice)

## 4. Instalar varias librerías de python: simpleai, pydot y flask

Una vez tengan `uv` instalado, pueden crear un nuevo entorno virtual en la carpeta donde estamos parados:

```bash
uv venv
```

Esto crea un nuevo entorno virtual ahí mismo (crea una nueva carpeta oculta llamada
`.venv` donde va a instalar todo).

Para instalar las librerías dentro de ese entorno aislado sin necesidad de tocar el sistema entero,
simplemente ejecutan:

```bash
uv pip install simpleai pydot flask
```

Así, cualquier archivo de código python que quieran ejecutar dentro de esta carpeta que haga uso de las
librerías instaladas lo corren con:

```bash
uv run mi_codigo.py
```

## 5. Instalar git o mercurial para manejarse con los repos

Si van a usar Mercurial:

* **Linux**: `sudo apt-get install mercurial`
* **Windows**: busquen instalador [acá](http://mercurial.selenic.com/)
  (ya ni digo buu)

Si van a usar Git:

* **Linux**: `sudo apt-get install git`
* **Windows**: busquen instalador
  [acá](https://git-scm.com/download/win) (ya ni digo buu)

## 6. Actualizar simpleai (O cualquier otra librería)

Si ya la instalaron con `uv`, la actualización es igual de simple:

```bash
uv pip install simpleai --upgrade
```

Y si todavía no tienen un entorno creado, recuerden primero hacer:

```bash
uv venv
```