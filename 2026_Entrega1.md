# Ares-1 Mars Rover

![image](https://github.com/user-attachments/assets/acd6a9eb-ac6b-4a1b-9c91-d44a4f34dc68)

Se desea programar el sistema de navegación para el explorador Ares-1 en Marte. 
El rover aterriza en una grilla que representa la superficie marciana. 
Su objetivo es juntar todas las muestras de rocas en el menor tiempo posible y dejar pequeñas "cápsulas" de muestras en el suelo, que luego serán recogidas por una futura misión.

Pero existen algunas restricciones:

- **Requisitos de herramientas**: Existen dos tipos de muestras de rocas. Las rocas Ígneas requieren un taladro térmico, mientras que las rocas Sedimentarias requieren un taladro de percusión (nunca hay dos tipos de piedra diferentes en el mismo lugar). Y el rover solo puede tener activo un taladro a la vez, cambiar de taladro es una acción que cuesta tiempo y consume batería.
- **Capacidad de carga**: El rover puede llevar un máximo de 2 muestras al mismo tiempo. Para recolectar más, primero debe vaciar su carga actual depositando las cápsulas de muestras en el suelo (en cualquier parte del mapa).
- **Batería limitada**: El rover tiene batería limitada, si en algún momento se queda sin batería se perdería para siempre. Por ello, su batería nunca debe llegar a 0.

Para cumplir con su objetivo, el rover puede ejecutar las siguientes acciones:

- **Moverse**: A cualquier celda adyacente (arriba, abajo, izquierda, derecha). Toma 1 minuto, consume 1 unidad de batería.
- **Sobremarcha (Overdrive)**: Moverse exactamente 2 celdas en línea recta (saltando por encima de la celda intermedia). Toma 1 minuto, consume 4 unidades de batería.
-  **Equipar taladro**: Cambia el taladro activo por el otro tipo (o equipa uno si todavía no tiene un taladro activo). Toma 3 minutos, consume 1 unidad de batería.
- **Perforar y recolectar**: Si está en una celda con una muestra, tiene el taladro correcto equipado y tiene espacio disponible en la bodega de carga. Toma 2 minutos, consume 3 unidades de batería.
- **Depositar cápsula con muestras**: Si tiene carga, vacía todas las muestras de la bodega de carga y las deja en una cápsula en el piso. Toma 1 minuto por muestra entregada, consume 1 unidad de batería. Para armar una cápsula es necesario que el rover tenga 2 muestras cargadas, a menos que sea la última existente.

- **Desplegar paneles solares**: El rover se detiene para recargar. Toma 4 minutos, restaura 10 unidades de batería (hasta el límite máximo de 20). Restricción: No se puede realizar esta acción en las "zonas de sombra" (coordenadas específicas provistas en el mapa).


# Implementación

La implementación consistirá en tener una función `planear_rover` que recibirá como parámetros:

```python
# todas las coordenadas son en formato (fila, columna)
acciones = planear_rover(
    rover_inicio=(0, 0),
    bateria_inicial=20,
    zonas_sombra=[(0, 1), (0, 2)],
    muestras_igneas=[(1, 1), (1, 2)],
    muestras_sedimentarias=[(2, 3)],
)
```

Los valores de los parámetros pueden cambiar, y vamos a probar con diferentes escenarios posibles de distintos niveles de complejidad.

El resultado deberá ser una lista de las acciones a realizar.
Cada acción debe ser una tupla con el siguiente formato: `(str_tipo_accion, parametro_opcional)`.

Los tipos de acciones son los siguientes:

- `"moverse"`: para estas acciones, el segundo elemento de la tupla debe ser las coordenadas hacia donde se mueve el rover. Por ejemplo: `("moverse", (2, 4))`.
- `"sobremarcha"`: para estas acciones, el segundo elemento de la tupla debe ser las coordenadas hacia donde se mueve el rover. Por ejemplo: `("sobremarcha", (2, 5))`.
- `"equipar"`: equipar un tipo de taladro. El segundo elemento de la tupla es el tipo de taladro a equipar, que puede ser `"termico"` o `"percusión"`. Ejemplo: `("equipar", "termico")`.
- `"recolectar"`: recolectar una muestra. El segundo elemento de la tupla es el tipo de muestra a recolectar, que puede ser `"ignea"` o `"sedimentaria"`. Ejemplo: `("recolectar", "ignea")`.
- `"depositar"`: deposita la carga en piso, vaciando la bahía de carga. No requiere un segundo elemento, por lo que se debe dejar como `None`. Ejemplo: `("entregar", None)`.
- `"recargar"`: desplegar paneles solares para recargar la batería. No requiere un segundo elemento, por lo que se debe dejar como `None`. Ejemplo: `("recargar", None)`.

Por ejemplo, un resultado (incompleto, ilustrativo) podría ser el siguiente:

```python
print(acciones)
[
    ("moverse", (0, 1)),
    ("moverse", (0, 2)),
    ("recargar", None),
    ("moverse", (1, 2)),
    ("moverse", (2, 2)),
    ("equipar", "termico"),
    ("moverse", (3, 2)),
    ("moverse", (3, 3)),
    ("recolectar", "ignea"),
    ("moverse", (3, 4)),
    ("recolectar", "ignea"),
    ("depositar", None),
    ...  # y así hasta resolver todo el problema
]
```

La secuencia de acciones tiene que ser válida (se tienen que poder realizar esos movimientos bajo las restricciones explicadas).
Y tiene que ser la secuencia de acciones que menos tiempo requiera para conseguir el objetivo.

Todos los casos que vamos a probar son resolubles.

Ejercicios:
===========

1.  Implementar la formulación del problema como problema de búsqueda tradicional para ser resuelto con SimpleAI, incluyendo definición de la clase problema y sus métodos: `cost`, `actions`, `result`, `is_goal` y `heuristic` (la heurística puede ser poco precisa, pero **debe** ser admisible).

2. Implementar la función `planear_rover` con **exactamente** la api detallada en la sección anterior (tanto para los datos esperados de entrada, como para el resultado devuelto).

3. Utilizar algún agente o editor de código asistido por IA (como Claude Code, Codex, Copilot, etc) para resolver el problema: presentarle la consigna y pedirle que la resuelva utilizando SimpleAI. Luego comparar la solución que les dio con la que ustedes implementaron, y analizar las diferencias entre ambas: qué diferencias hay en el enfoque (estado, acciones, heurística, etc)? Logró resolverlo pasando todos los tests? Cómo se comparan en pérformance? Escribir las conclusiones en no más de 4 párrafos.

Formato de entrega:
===================

Se debe informar al grupo de Google de la materia: el número de grupo, los integrantes del mismo, y la url del repositorio git donde realizarán la entrega. Si el repositorio es privado, además deben darnos acceso a nuestros usuarios: fisadev, mfferrero, arielrossanigo, federicofrancesconi.
Se va a utilizar **un mismo repositorio para todas las entregas**, por lo que el nombre del repo debería ser algo representativo del grupo (ej: "grupo1", "grupo_apellido1_apellido2", etc), y **NO** algo como "entrega_1" (porque en el mismo repo estarán todas las entregas). 

La resolución del ejercicio debe realizarse en un archivo llamado `entrega1.py`, que debe ser subido a la **raíz** del repositorio git del grupo (no dentro de ningún subdirectorio).

El módulo debe tener la función pedida por la consigna, que reciba los parámetros mostrados anteriormente, y devuelva el resultado esperado en el formato explicado anteriormente.

Al importar el módulo, **no** se debe ejecutar sola ninguna búsqueda que demore.
Solo se deben ejecutar búsquedas cuando se llama a la función pedida.
En este archivo solo dejen la entrega, y si lo desean, para pruebas pueden tener otro .py que importe la entrega y ejecute las pruebas que ustedes quieren hacer. 

Subir la resolución que les dio la IA en un archivo `entrega1_por_ia.py` también en la raíz del repo.

Agregar un archivo `conclusiones_entrega1.md` en la raíz del repositorio del grupo, con las conclusiones del ejercicio 3.

**Respetar** nombres de archivos, funciones, parámetros y tipos de datos **exactamente** como se explican en este enunciado.
Cualquier falla por no respetar la interfaz definida, se considera no entregado.

Desde la materia desarrollamos un conjunto de unit tests que les validan muchísimo del funcionamiento de la entrega.
La entrega debería pasar todos los tests antes de ser presentada, ya que una entrega que no pasa los tests se considera no resuelta. 

Estos tests son también muy muy MUY útiles durante el desarrollo, por lo que les recomendamos que los ejecuten cada vez que quieran probar cosas, y que si tienen problemas nos envíen siempre el resultado de correrlos.

Para correr los tests, deben bajar el archivo `test_entrega1.py` del directorio `2026` en el repo de la cátedra ([este archivo](https://github.com/ucse-ia/ucse_ia/blob/master/2026/test_entrega1.py)), y ubicarlo en la raíz del repositorio del grupo.
Una vez allí, instalen las dependencias necesarias para correrlo dentro del entorno que [recomendamos crear con uv](https://github.com/ucse-ia/ucse_ia/wiki/InstalacionDependencias):

```bash
uv pip install pytest pytest-dependency
```

([info sobre cómo usar virtualenvs](http://blog.fisadev.com/posts/virtualenvs-simplest-tutorial/))

Y luego pueden correr los tests de esta forma:

```bash
uv run pytest -v
```

Si eso no funciona, pueden estar seguros de que algo no están haciendo bien.
En los casos de error más comunes, los tests pueden explicarles lo que están haciendo mal.
En casos más raros, no tanto.
**Recuerden que pueden preguntar en el grupo todo lo que necesiten!**

El resultado de una corrida exitosa de tests se ve así:

![image](https://i.imgur.com/LdPko9m.png)

(ejemplo con pocos tests de otro año, pero la cantidad de tests va a ir creciendo a medida que agreguemos casos de ejemplo.
Mantengan actualizado el archivo de tests que tienen bajado!)

Y utilizando `uv run pytest -vvv -s` pueden ver mucha más info de debug sobre las soluciones que devuelven en cada caso!

Mientras que el resultado cuando hay errores o advertencias (recuerden mirar ambas cosas!) se ve así:

![image](https://i.imgur.com/hDJiYxY.png)

Como pueden ver, es super útil para entender qué pueden estar haciendo mal. 
Miren especialmente el texto en rojo, que les indica bien claro cuál es el problema, y la última linea en rojo, que les dice cuántos tests fallaron en total.

Notas útiles:

- Los viewers son útiles para probar y visualizar cosas, encontrar problemas, etc. Pero **recuerden** desactivarlos para la versión entregada, de lo contrario cuando la corrección automática trate de llamar a los algoritmos, se va a quedar tildada esperando o va a demorar demasiado.
