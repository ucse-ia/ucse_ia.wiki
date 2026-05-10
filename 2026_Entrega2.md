# Entrega 2: Ares-1 — Diseño del campamento base

## Contexto

Tras el exitoso regreso del rover Ares-1 con una valiosa colección de muestras marcianas, la misión entra en su siguiente fase crítica: el establecimiento de un campamento base permanente en la superficie del planeta rojo.

El equipo de ingeniería de la misión debe distribuir los módulos del campamento sobre una cuadrícula que representa el terreno explorado. Dado que las reglas de seguridad y operación son numerosas, no es posible hacerlo manualmente de forma confiable. El sistema debe ser capaz de **generar automáticamente distribuciones válidas** que satisfagan todas las restricciones. Para esto, el problema se modela como un **Problema de Satisfacción de Restricciones (CSP)**.

---

## Descripción del problema

El campamento base se diseña sobre una cuadrícula rectangular de `filas × columnas`. Cada celda puede contener **un único módulo** o estar vacía (corredor). Algunas celdas están marcadas de antemano como **cráteres** y no pueden ser utilizadas bajo ninguna circunstancia.

El sistema debe ubicar los siguientes tipos de módulos:

| Tipo | Identificador | Descripción |
|---|---|---|
| Módulo habitacional | `"hab"` | Dormitorios y área de descanso de la tripulación |
| Generador | `"gen"` | Planta de energía solar del campamento |
| Laboratorio | `"lab"` | Estación científica para el análisis de muestras |
| Depósito | `"dep"` | Almacén de suministros y muestras recolectadas |
| Esclusa de aire | `"air"` | Punto de entrada y salida hacia la superficie marciana |

---

## Restricciones

1. **Sin superposición**: no puede haber dos módulos en la misma celda.
2. **Cráteres intransitables**: ningún módulo puede ubicarse en una celda marcada como cráter.
3. **Esclusas en el borde**: toda esclusa debe estar en el borde del mapa (primera o última fila, o primera o última columna), ya que necesita acceso directo al exterior.
4. **Habitacionales al interior**: ningún módulo habitacional puede estar en el borde del mapa; necesitan una capa de protección contra los elementos marcianos.
5. **Seguridad energética**: un generador no puede ser adyacente a un módulo habitacional (riesgo de radiación para la tripulación).
6. **Aislamiento entre generadores**: dos generadores no pueden ser adyacentes entre sí (interferencia en la red de distribución energética).
7. **Cadena de suministro científico**: cada laboratorio debe ser adyacente a al menos un depósito (acceso inmediato a muestras y suministros).
8. **Ruta de evacuación**: cada módulo habitacional debe tener al menos una celda adyacente libre (sin módulo ni cráter), que sirva como ruta de emergencia.

> Se considera **adyacencia ortogonal**: arriba, abajo, izquierda y derecha (no diagonal).

---

## Consignas

### Ejercicio 1

Formular el problema de diseño del campamento como un **CSP usando la biblioteca SimpleAI**. Definir con precisión:

- **Variables**: ¿qué elementos del problema hay que determinar?
- **Dominios**: ¿qué valores posibles puede tomar cada variable?
- **Restricciones**: implementar cada una de las ocho restricciones listadas como funciones compatibles con SimpleAI, indicando sobre qué variables actúa cada una.

### Ejercicio 2

Implementar la función `build_camp` con la siguiente interfaz exacta:

```python
def build_camp(camp_size, habs, generators, labs, deposits, airlocks, craters):
    ...
```

**Parámetros:**

- `camp_size`: tupla `(filas, columnas)` con las dimensiones de la cuadrícula.
- `habs`: entero, cantidad de módulos habitacionales a ubicar.
- `generators`: entero, cantidad de generadores a ubicar.
- `labs`: entero, cantidad de laboratorios a ubicar.
- `deposits`: entero, cantidad de depósitos a ubicar.
- `airlocks`: entero, cantidad de esclusas a ubicar.
- `craters`: lista de tuplas `(fila, columna)` con las celdas inaccesibles.

**Resultado:**

Lista de tuplas `(tipo, fila, columna)`, donde `tipo` es uno de `"hab"`, `"gen"`, `"lab"`, `"dep"` o `"air"`. Las filas y columnas son índices base 0.

Si no existe ninguna distribución válida que satisfaga todas las restricciones, retornar `None`.

**Ejemplo de uso:**

```python
resultado = build_camp(
    camp_size=(5, 6),
    habs=2,
    generators=1,
    labs=1,
    deposits=2,
    airlocks=1,
    craters=[(2, 2), (2, 3)],
)
# Una posible salida válida:
# [
#     ("air", 0, 3),
#     ("hab", 2, 1), ("hab", 2, 4),
#     ("gen", 4, 4),
#     ("lab", 3, 2),
#     ("dep", 3, 1), ("dep", 3, 3),
# ]
```

> **Importante:** el módulo no debe ejecutar el CSP al momento de ser importado. Toda lógica de resolución debe estar dentro de la función `build_camp`.

### Ejercicio 3

Utilizar una herramienta de Inteligencia Artificial generativa (Claude, GitHub Copilot, ChatGPT, Gemini, etc.) para resolver el problema planteado, entregando el código generado sin modificaciones sustanciales.

Luego, analizar las diferencias entre la solución propia y la generada por IA en un texto de **no más de 4 párrafos**, considerando aspectos como: formulación del CSP, elección de variables y dominios, implementación de restricciones, legibilidad y corrección.

---

## Entregables

| Archivo | Descripción |
|---|---|
| `entrega2.py` | Solución propia. Debe contener la función `build_camp` con la interfaz exacta descrita. |
| `entrega2_por_ia.py` | Solución generada íntegramente por una herramienta de IA. |
| `conclusiones_entrega2.md` | Análisis comparativo entre ambas soluciones (máximo 4 párrafos). |

Todos los archivos deben estar en la **raíz del repositorio**.

La solución debe pasar todos los **tests unitarios** provistos por la cátedra. Una entrega que no pasa los tests, no se considera entregada.
Para correr los tests, deben bajar el archivo `test_entrega2.py` del directorio `2026` en el repo de la cátedra ([este archivo](https://github.com/ucse-ia/ucse_ia/blob/master/2026/test_entrega2.py)), y ubicarlo en la raíz del repositorio del grupo.
Correrlos con la misma metodología explicada en la entrega 1, asegurándose de que todas las pruebas pasen antes de presentar la entrega.

Al importar el módulo, **no** se debe ejecutar sola ninguna búsqueda que demore.
Solo se deben ejecutar búsquedas cuando se llama a la función pedida.

---

## Criterios de Evaluación

- Correctitud de la formulación CSP: variables, dominios y restricciones bien definidos.
- Implementación correcta de las ocho restricciones.
- Cumplimiento exacto de la interfaz de `build_camp` (nombres, tipos y semántica de parámetros y retorno).
- Aprobación de los tests unitarios automatizados.
- Calidad y profundidad del análisis comparativo en `conclusiones_entrega2.md`.
