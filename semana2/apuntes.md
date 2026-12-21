# Semana 2 · Apuntes · Actividades

> **Borrador de trabajo.** Esqueleto pendiente de revisión con Manoli. Los ejemplos y las imágenes se cerrarán al preparar las presentaciones.

Esta semana diseñas **una situación de aprendizaje** de ESO o Bachillerato con ayuda de la IA y la conviertes en **una aplicación web que el alumnado puede usar**, hecha con *vibecoding* en Canva IA: describes lo que quieres y la IA programa. Es la semana de la **Descripción**: cuanto mejor expliques el contexto, menos tendrá que inventar la IA. Son unos 35 minutos de lectura.

## 1. Qué es diseñar una actividad con IA

Pedir «una actividad sobre el tema 3» es como pedirle a un compañero que te cubra una clase sin decirle el curso, el grupo ni qué habéis dado antes. La IA rellena los huecos como puede: inventa el nivel, el tiempo y los recursos.

Una actividad usable tiene, como mínimo, estas piezas:

| Pieza | Qué responde |
| --- | --- |
| Objetivo | ¿Qué quiero que aprendan o practiquen? |
| Contexto | ¿Qué curso, qué grupo y qué saben ya? |
| Secuencia | ¿Qué hacemos al principio, en medio y al final? |
| Materiales | ¿Con qué recursos contamos? |
| Agrupamiento y tiempo | ¿Individual, parejas o grupos? ¿Cuántos minutos? |
| Evidencia | ¿Qué recogeré para saber si ha funcionado? |

La IA puede proponerte todo esto en segundos. Lo que no puede hacer es **decidir por ti** si encaja con tu grupo, con tu programación y con el tiempo real de una sesión.

<!-- TODO imagen: esquema de las seis piezas de una actividad (img/piezas-actividad.svg) -->

## 2. El brief de la actividad

Un **brief** es el encargo que le haces a la IA. En la Semana 1 viste que el contexto lo cambia todo; ahora lo conviertes en una plantilla. Estos seis datos son los que más cambian el resultado:

1. **Materia y curso.** Con nivel y etapa.
2. **Objetivo de aprendizaje.** Qué quieres que sepan hacer al final.
3. **Qué saben ya.** Lo que has trabajado antes y los errores frecuentes.
4. **Grupo.** Nivel general, intereses y diversidad habitual, **sin datos personales**.
5. **Tiempo y recursos.** Sesiones de 55 minutos, ordenadores o no, materiales disponibles.
6. **Formato y límites.** Qué quieres recibir y qué no: sin pantallas, en valenciano, con rúbrica, etc.

**Corto:** «Hazme una actividad sobre el ciclo del agua».

**Completo:** «Diseña una actividad de 30 minutos para 1.º de ESO, dentro de una sesión de 55 minutos, sobre los cambios de estado del agua. Ya conocen los tres estados, pero confunden evaporación y ebullición. El grupo es heterogéneo y trabaja bien por parejas. No hay ordenadores. Quiero una secuencia con inicio, desarrollo y cierre, y una evidencia final que pueda recoger en cinco minutos».

La segunda petición no es más larga por gusto: elimina las decisiones que antes tomaba la IA por ti.

## 3. Del brief a la petición

Puedes usar esta plantilla en tu proyecto «IA para docentes». Cambia lo que está entre corchetes.

```text
DISEÑA UNA ACTIVIDAD

Materia y curso: [materia], [curso] de ESO.
Objetivo: al terminar, el alumnado debe ser capaz de [objetivo].
Qué saben ya: [conocimientos previos y errores frecuentes].
Grupo: [nivel general, intereses y diversidad, sin datos personales].
Tiempo: [minutos] dentro de una sesión de 55 minutos.
Recursos: [ordenadores, proyector, material impreso, ninguno...].
Formato de salida:
- Título y objetivo en una línea.
- Secuencia con inicio, desarrollo y cierre, con tiempos.
- Materiales necesarios.
- Agrupamientos.
- Evidencia de aprendizaje.
Límites:
- Propón solo lo que se pueda hacer con los recursos indicados.
- No inventes datos, normas ni referencias.
- Si te falta información, pregúntame antes de responder.
```

La última línea ya la tienes en el proyecto desde la Semana 1. Si no la tienes, añádela: evita que la IA rellene los huecos a su manera.

## 4. Iterar: de la primera versión a tu actividad

La primera respuesta casi nunca es la definitiva. No empieces de cero: pide cambios concretos.

| Si ves esto | Pide esto |
| --- | --- |
| Una actividad genérica, para cualquier grupo | «Concreta el nivel y el grupo; usa los datos de mi brief» |
| Demasiado contenido para el tiempo | «Recorta a 30 minutos y dime qué dejas fuera» |
| Siempre la misma estructura | «Dame tres enfoques distintos antes de desarrollar uno» |
| Nada adaptable | «Propón una versión con menos texto y otra con más apoyo visual» |
| Un cierre flojo | «Añade una evidencia de cinco minutos que pueda recoger al final» |

Descripción y Discernimiento forman el **bucle**: describes, revisas lo que te da y vuelves a describir mejor. En dos o tres vueltas suele quedar una actividad que puedes usar.

## 5. De la actividad a una aplicación: vibecoding con Canva IA

*Vibecoding* es crear una aplicación **describiéndola en lenguaje natural**: tú escribes qué quieres y la IA genera el código. No hace falta saber programar. Canva IA lo ofrece con el botón **«</> Programar»** (en Canva, pestaña **Canva IA**).

Lo que te da Canva IA al programar:

- **Vista previa** inmediata de lo que genera, para probarlo como si fueras alumno.
- **Historial de versiones:** cada petición genera una versión nueva y puedes volver atrás.
- **Datos:** las respuestas del alumnado se guardan en una **hoja de cálculo de Canva**.
- **Publicación** en una dirección propia del tipo `nombre.my.canva.site`.

Sirve para fichas interactivas, formularios, juegos de arrastrar y soltar, líneas del tiempo, cuestionarios o actividades de clasificación. Canva IA avisa de que **puede cometer errores**: lo que genera se revisa siempre.

### Un ejemplo: «Le damos la vuelta a la clase»

Un docente quiere un formulario para su clase *flipped classroom*: el alumnado ve un vídeo en casa y responde unas preguntas. Se construye en **cuatro versiones**, una petición cada vez:

| Versión | Qué pide el docente | Qué ocurre |
| --- | --- | --- |
| 1 | «Generar un formulario para mi clase flipped classroom. Título "LE DAMOS LA VUELTA A LA CLASE"» | Funciona, pero pide email y tema de interés: la IA **rellena los huecos** (el prompt era pobre). |
| 2 | «Solo necesito el nombre del estudiante y el título del vídeo. Añade un bloque para insertar un vídeo de YouTube» | Se simplifica, pero el vídeo incrustado **no se ve**. |
| 3 | Añade la URL del vídeo, un icono para alumnado con dislexia y dos campos: «¿Tienes dudas?» (con instrucciones) y «¿Qué has aprendido?» | Aparecen los campos, pero el vídeo sigue sin funcionar. |
| 4 | Un banner «Último día: viernes 5», **sustituir el vídeo por un botón rojo «Ver vídeo en YouTube»** con su enlace, texto de ayuda y títulos en negrita con dos puntos | Versión final: la usa el alumnado y las respuestas llegan a la hoja de cálculo. |

Fíjate en cuatro cosas:

1. **El primer prompt era pobre a propósito.** Es la «petición corta» de la tarea 1: la IA decide por ti.
2. **Cada petición cambia una cosa o un pequeño grupo de cosas.** Así sabes qué ha provocado cada cambio.
3. **Cuando algo falla, se lo dices tal cual:** «el enlace incrustado del vídeo no funciona. Cambia el campo por un botón…». No hace falta saber por qué falla.
4. **Se prueba como alumno** y se comprueba que los datos llegan a la hoja.

> Esta aplicación recoge el **nombre del estudiante**. En el curso **no uses nombres reales**: pide un alias o un número de lista, o no recojas ningún dato. Lo publicado en `my.canva.site` es una página web pública.

### Del brief a la aplicación

Tu brief de seis datos sirve también para programar. Añade solo tres cosas:

```text
Crea una aplicación web para [curso] de [materia] sobre [tema].
Objetivo: [lo que el alumnado debe saber hacer].
Qué hace el alumnado: [leer, arrastrar, responder, clasificar…].
Qué datos recoge: solo [alias o número de lista] y [respuestas].
Accesibilidad: letra grande, buen contraste, botones claros, uso con teclado.
Idioma: [castellano / valenciano]. Usa solo información de este texto: [pega el texto].
```

Y después, **itera**: una petición por cambio, con lo que ves y lo que falta.

## 6. Revisar antes de usar

Antes de llevar la actividad al aula, comprueba:

- **Currículo:** el objetivo y los criterios encajan con tu programación.
- **Tiempo real:** cabe en la sesión, contando transiciones y material.
- **Recursos:** existen en tu centro y funcionan.
- **Diversidad:** hay apoyo para quien lo necesita y reto para quien va más rápido.
- **Evidencia:** puedes recoger algo al final para saber si ha funcionado.
- **Datos:** no hay ningún dato personal real en lo que has pegado ni en lo que la aplicación recoge.
- **La aplicación:** respuestas correctas de verdad, sin datos inventados fuera del texto, probada como alumno y con teclado, y legible en el móvil.
- **Publicación:** la dirección es pública. Antes de compartirla, revisa qué datos recoge y quién puede verlos.
- **Accesibilidad real:** un icono «para dislexia» no hace accesible una página. Comprueba contraste, tamaño de letra, frases cortas y que se puede usar sin ratón.
- **Uso de IA:** una línea al pie: «Borrador elaborado con ayuda de IA y revisado por el docente».

La IA propone; tú decides qué entra en el aula. Y si algo no encaja, no lo adaptes a ciegas: cambia el brief y vuelve a pedir.

## 7. Tu proyecto crece: «CÓMO DISEÑO ACTIVIDADES»

Esta semana añades al proyecto un bloque con tu forma de diseñar. Así no tendrás que repetir el brief en cada conversación.

```text
CÓMO DISEÑO ACTIVIDADES
- Usa siempre el contexto de mi perfil y de mi alumnado.
- Pide los seis datos del brief si te falta alguno.
- Propón actividades para sesiones de 55 minutos, con tiempos reales.
- Incluye inicio, desarrollo, cierre y una evidencia de aprendizaje.
- No inventes recursos ni normativa.
- Ofrece una adaptación para diversidad y otra con menos recursos.
- Si propones una aplicación, que recoja solo alias o ningún dato personal.
```

Guarda la actividad y la aplicación que diseñes: en la Semana 3 construirás su rúbrica y en la Semana 4 la corregirás y mejorarás. Formará parte de la unidad de la actividad final.

## Las 4D al diseñar

| D | Al diseñar una actividad, pregúntate… |
| --- | --- |
| Delegación | ¿Qué le pido a la IA (propuestas, variantes, materiales) y qué decido yo (objetivo, grupo, qué entra en clase)? |
| Descripción | ¿Le he dado los seis datos del brief? ¿Qué le falta para no inventar? |
| Discernimiento | ¿La actividad encaja con mi currículo y mi tiempo? ¿Qué es genérico o inventado? |
| Diligencia | ¿Hay datos personales, también en lo que recoge la aplicación? ¿He comprobado recursos y normativa? ¿Puedo explicar de dónde sale la actividad? |

## Lo que te tienes que llevar de esta semana

1. **Una actividad no es una idea:** necesita objetivo, contexto, secuencia, materiales, tiempo y evidencia.
2. **El brief de seis datos** es lo que convierte una petición genérica en una actividad usable.
3. **Itera sin empezar de cero:** pide variantes, recorta, adapta y concreta.
4. **Revisa antes de usar:** currículo, tiempo, recursos, diversidad, evidencia y datos.
5. **Vibecoding:** describes, pruebas, pides un cambio cada vez y publicas solo lo que has revisado.
6. **La IA propone; tú decides** qué entra en tu aula.
