# TP Clase 10 - Patrones de Diseño grupo 2 comicion 4

**Programación Avanzada (189) - Unidad II**

Trabajo práctico sobre patrones de diseño. Acá dejo las respuestas de los
ejercicios teóricos y el código del ejercicio 2.

## Contenido del repo

- `ejercicio2_patrones/factory_method.py` → patrón creacional
- `ejercicio2_patrones/adapter.py` → patrón estructural
- `ejercicio2_patrones/strategy.py` → patrón de comportamiento
- Este README → ejercicios 1, 3, 4, 5 y 6

Para correr cualquier ejemplo: `python3 ejercicio2_patrones/factory_method.py`

---

## Ejercicio 1 - Críticas a los patrones de diseño

Si bien los patrones son útiles, no son una bala de plata y reciben varias
críticas:

**1. Sobreingeniería (over-engineering).** Mucha gente los aplica "porque sí"
incluso en problemas simples, agregando clases e interfaces que no hacían
falta. El resultado es código más complicado de leer que si se hubiera
resuelto de forma directa.

**2. Pueden ser un parche a un lenguaje pobre.** Esta es la crítica más conocida
(Peter Norvig la planteó). Varios patrones del libro de la GoF existen porque
lenguajes como C++ o Java de los 90 no tenían ciertas características. En
lenguajes más expresivos (Python, Lisp) algunos patrones casi desaparecen o se
vuelven triviales. Ejemplo concreto: en Python el patrón **Strategy** muchas
veces no necesita clases, alcanza con pasar una función como parámetro porque
las funciones son objetos de primera clase. Lo mismo el **Iterator**, que en
Python ya viene resuelto con el protocolo de iteración (`for x in ...`).

**3. Aplicación memorizada en lugar de entendida.** Se critica que se enseñan
como recetas para copiar y pegar. El programador termina aplicando el patrón
sin entender el problema que resuelve, y lo mete donde no corresponde.

**4. No reemplazan al buen diseño.** Conocer patrones no garantiza un buen
diseño. Un mal diseño lleno de patrones sigue siendo un mal diseño.

Ejemplo concreto de mal uso: usar **Singleton** para todo (config, logger,
conexión, etc.). Termina funcionando como una variable global disfrazada, hace
difícil testear (no podés reemplazarlo por un mock fácilmente) y genera
acoplamiento oculto. Por eso muchos lo consideran casi un antipatrón.

---

## Ejercicio 2 - Implementación de 3 patrones

Elegí uno de cada clasificación (está todo en la carpeta `ejercicio2_patrones/`):

| Clasificación | Patrón | Qué resuelve en mi ejemplo |
|---|---|---|
| Creacional | Factory Method | Crear notificaciones (Email/SMS/Push) sin acoplar el código que las usa al tipo concreto |
| Estructural | Adapter | Conectar una librería de pago externa (PayPal) que tiene otra interfaz, sin tocarla |
| Comportamiento | Strategy | Calcular costo de envío con distintos algoritmos intercambiables (estándar/express/internacional) |

El código de cada uno tiene comentarios explicando las partes del patrón y un
bloque de uso concreto al final.

---

## Ejercicio 3 - Patrones aplicados a la vida diaria

Tres situaciones cotidianas donde se ve la idea de cada patrón:

**1. Pedir un café (Factory Method).** En la cafetería pido "un café" y según
lo que elijo me preparan un espresso, un cortado o un latte. Yo no preparo el
café (no uso `new`), le pido al barista (la fábrica) que me lo cree. Puedo
agregar un café nuevo al menú sin cambiar la forma de pedir.

**2. Adaptador de enchufe al viajar (Adapter).** Mi cargador tiene patas
planas y el toma del hotel es redondo. No cambio ni el cargador ni la pared:
uso un adaptador que conecta las dos interfaces incompatibles. Es literalmente
el patrón Adapter.

**3. Elegir cómo ir al trabajo (Strategy).** Tengo el mismo objetivo (llegar) y
varias estrategias: auto, colectivo o bici. Según el día (lluvia, apuro,
plata) elijo una u otra. El objetivo no cambia, cambia el algoritmo.

---

## Ejercicio 4 - Otros nombres de los patrones

Muchos patrones tienen nombres alternativos. Tabla con los más comunes:

| Patrón | Otros nombres / denominaciones |
|---|---|
| Factory Method | Método fábrica, Constructor virtual (Virtual Constructor) |
| Abstract Factory | Kit, Fábrica abstracta |
| Singleton | Instancia única |
| Adapter | Adaptador, Wrapper (envoltorio) |
| Decorator | Decorador, Wrapper (envoltorio) |
| Facade | Fachada |
| Chain of Responsibility | Cadena de responsabilidad, CoR |
| Command | Orden, Acción (Action), Transacción (Transaction) |
| Iterator | Iterador, Cursor |
| Observer | Observador, Event-Subscriber, Listener (oyente) |
| Strategy | Estrategia |
| Template Method | Método plantilla |
| Memento | Recuerdo, Snapshot (instantánea), Token |
| State | Estado |
| Proxy | Apoderado, Sustituto (Surrogate) |

Dato: tanto Adapter como Decorator se llaman a veces "Wrapper", pero resuelven
cosas distintas (uno traduce interfaces, el otro agrega responsabilidades).

---

## Ejercicio 5 - Antipatrones de diseño

Un **antipatrón** es una solución común a un problema que parece buena pero que
a la larga trae más problemas que beneficios. Es lo contrario a un patrón: en
vez de una buena práctica probada, es un error frecuente y repetido.

Ejemplos típicos:

**God Object (Objeto Dios).** Una clase que hace de todo y sabe de todo
(cientos de métodos y atributos). Rompe el principio de responsabilidad única,
es imposible de mantener y testear.

**Spaghetti Code.** Código sin estructura clara, con flujo enredado y saltos
por todos lados. Cambiar una parte rompe otra que no tenía nada que ver.

**Copy-Paste Programming.** Duplicar bloques de código en vez de reutilizarlos.
Cuando hay un bug, hay que arreglarlo en los 10 lugares donde se copió.

**Golden Hammer (Martillo de oro).** "Si lo único que tenés es un martillo, todo
parece un clavo". Usar siempre la misma herramienta/tecnología/patrón para todo,
aunque no sea la adecuada.

**Hard Coding.** Meter valores fijos en el código (rutas, claves, IPs) en lugar
de usar configuración. Cuando algo cambia, hay que tocar y recompilar el código.

**Magic Numbers / Strings.** Usar números o textos sueltos sin explicar qué
significan (`if estado == 3:`) en vez de constantes con nombre claro.

---

## Ejercicio 6 (opcional) - SOLID

SOLID son 5 principios de diseño orientado a objetos que ayudan a escribir
código más mantenible y flexible. La sigla viene de:

- **S - Single Responsibility (Responsabilidad Única):** cada clase debe tener
  una sola razón para cambiar, es decir, una sola responsabilidad.
- **O - Open/Closed (Abierto/Cerrado):** el código debe estar abierto a
  extensión pero cerrado a modificación. Agrego comportamiento nuevo sin tocar
  lo que ya funciona (los patrones ayudan mucho con esto).
- **L - Liskov Substitution (Sustitución de Liskov):** una subclase debe poder
  usarse en lugar de su clase padre sin romper el programa.
- **I - Interface Segregation (Segregación de Interfaces):** mejor varias
  interfaces chicas y específicas que una grande que obliga a implementar
  métodos que no se usan.
- **D - Dependency Inversion (Inversión de Dependencias):** depender de
  abstracciones (interfaces) y no de clases concretas.

Conexión con el TP: los patrones que implementé aplican SOLID. Por ejemplo,
Strategy y Factory Method cumplen Open/Closed (agrego una estrategia o un
producto nuevo sin modificar el código existente) y dependen de abstracciones,
no de clases concretas (Dependency Inversion).

---

## Fuentes consultadas

- Material de la cátedra: Clase N°10, Unidad II.
- refactoring.guru/es/design-patterns (referenciado por la cátedra).
- "Design Patterns" - Gang of Four (GoF), referencia clásica de los patrones.
