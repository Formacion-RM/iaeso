# Semana 2 · Apuntes · Actividades

> **Borrador de trabajo.** Esqueleto pendiente de revisión con Manoli.

Esta semana diseñas **una situación de aprendizaje** de ESO o Bachillerato con ayuda de la IA y la conviertes en **una aplicación web que el alumnado puede usar**, hecha con *vibecoding* en Canva IA: describes lo que quieres y la IA programa. Es la semana de la **Descripción**: cuanto mejor expliques el contexto, menos tendrá que inventar la IA. Son unos 40 minutos de lectura.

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

*Vibecoding* es crear una aplicación **describiéndola en lenguaje natural**: tú escribes qué quieres y la IA genera el código. No hace falta saber programar. En [Canva](https://www.canva.com) lo ofrece **Canva IA** con el botón **«</> Programar»**.

**Canva** es una herramienta de diseño pensada para quien no es diseñador. **Canva IA** son las funciones de IA dentro de Canva (diseño, imágenes, documentos, vídeo y código). Es útil para carteles, fichas, presentaciones y materiales visuales de aula. Y avisa en pantalla de que **puede cometer errores**: lo que genera se revisa siempre.

Al programar, Canva IA te da:

- **Vista previa** inmediata de lo que genera, para probarlo como si fueras alumno.
- **Historial de versiones:** cada petición genera una versión nueva y puedes volver atrás.
- **Datos:** las respuestas se guardan en una **hoja de cálculo de Canva**, como en un formulario de Office 365 o de Google.
- **Publicación** en una dirección propia del tipo `nombre.my.canva.site`.

![Chat de Canva Programación con el historial de versiones, el cuadro de petición («prompt») y la vista previa de un juego de arrastrar y soltar](img/versiones-chat.png)

*Un ejemplo de Canva Programación: a la izquierda, el chat con las versiones y el cuadro donde escribes el «prompt»; a la derecha, la vista previa del juego.*

### Mini-práctica: «Le damos la vuelta a la clase»

**Objetivo:** generar una página web para trabajar con *flipped classroom* (ver un vídeo en casa y contestar unas preguntas) y publicarla en el dominio de Canva. Se construye en **cuatro versiones**, una petición cada vez. Puedes ver el [resultado ya publicado](https://damos-la-vuelta-a-la-clase.my.canva.site/) y consultar la [presentación de la mini-práctica](actividad/actividad_vibecoding_con_canva-ia.pdf) y los [cuatro prompts en un solo documento](actividad/Ejemplo%20aplicación%20CanvaIA.pdf).

> **Antes de empezar.** Entra en Canva con tu **cuenta personal** (no la de la Conselleria). Esta aplicación recoge el **nombre del estudiante**: en el curso **no uses nombres reales**; pon un alias o un número de lista, o no recojas ningún dato. Lo que publicas en `my.canva.site` es una página web pública.

#### Paso 1 · Abrir «Programar»

1. En la página de inicio de Canva, abre la pestaña **Canva IA** (1) y pulsa el botón de herramientas (2).
2. Se muestran las opciones: **Diseñar, Imagen, Doc, Programar y Vídeo**. Algunas son de pago (marcadas con una corona).
3. Pulsa **«</> Programar»**.

![Inicio de Canva IA: pestaña Canva IA (1) y botón de herramientas (2); opciones Diseñar, Imagen, Doc, Programar y Vídeo](img/canva-programar.png)

Al elegir Programar, Canva te propone ideas para empezar: una línea del tiempo interactiva, un juego de tarjetas de aprendizaje, una actividad de clasificación para tu clase, un juego de vocabulario, de memoria…

![Pantalla de Canva IA con «Programar» activo, chats recientes e ideas de aplicaciones](img/canva-ideas.png)

#### Paso 2 · Versión 1: un prompt pobre a propósito

Escribe dentro del chat:

```text
Generar un formulario para mi clase flipped classroom. Título "LE DAMOS LA VUELTA A LA CLASE".
```

Canva genera la **versión 1**. Funciona, pero **la IA ha rellenado los huecos**: pide email y tema de interés que nadie le ha pedido. El prompt era muy pobre.

![Prompt de la versión 1 y formulario generado con nombre, email, tema de interés y comentarios](img/v1-prompt-resultado.png)

Desde la primera versión ya puedes ver las respuestas: pulsa **«Datos»** en la barra superior y se abre la **hoja de cálculo de Canva** conectada a tu aplicación, con una columna por cada campo del formulario.

![Botón Datos de la barra superior, hoja de cálculo conectada y columnas de la hoja](img/v1-datos-hoja.png)

#### Paso 3 · Versión 2: solo lo que necesitas

```text
Solo necesito el nombre del estudiante y el título del vídeo. Añade un bloque para insertar un vídeo de youtube.
```

Se genera la **versión 2** (y una hoja de cálculo nueva). El formulario se simplifica a dos campos, pero **el vídeo no se ve**: aparece un recuadro gris.

![Versión 2: la IA simplifica el formulario, pero el vídeo incrustado no se muestra](img/v2-video-no-se-ve.png)

#### Paso 4 · Versión 3: más campos y la dirección del vídeo

```text
Modifica el apartado del vídeo añadiendo su url: https://www.youtube.com/watch?v=zeYS3xsyRGI
Añade un icono visual para alumnado con dislexia.
Añade además los siguientes campos de texto
1. ¿Tienes dudas?
Si es que sí, vuelve a ver el vídeo parándolo y rebobinando donde tengas dudas. Si después de verlo dos veces sigues teniendo dudas, escríbelas en este campo para resolverlas en clase. Si es que no solo escribe "No".
2. ¿Qué has aprendido?
```

Aparecen los dos campos nuevos y un icono de libro, pero **el vídeo sigue sin verse**.

![Versión 3: prompt, cambios realizados por la IA y formulario con los campos «¿Tienes dudas?» y «¿Qué has aprendido?»](img/v3-campos.png)

> El enlace del ejemplo es [un vídeo de YouTube sobre los determinantes](https://www.youtube.com/watch?v=zeYS3xsyRGI) para primaria. **Sustitúyelo por uno adecuado a tu curso**, o por un recurso tuyo.

#### Paso 5 · Versión 4: cuando algo falla, díselo tal cual

```text
- Añade un apartado con un icono de un calendario con el texto: "Último día: viernes 5".
- El enlace incrustado del vídeo no funciona. Cambia el campo del vídeo por un botón grande en rojo con el icono de youtube con el texto "Ver vídeo en YouTube" que acceda a la siguiente url https://www.youtube.com/watch?v=zeYS3xsyRGI Añade el texto de ayuda "Haz clic para ver el vídeo antes de responder las preguntas".
- Pon todos los títulos de los campos en negrita y dos puntos al final.
```

Esta es la **versión final**: banner con la fecha límite, botón rojo que abre el vídeo en YouTube, texto de ayuda y títulos en negrita con dos puntos. No hizo falta saber por qué fallaba el vídeo incrustado: bastó con decirlo y pedir otra solución.

![Versión 4: prompt, cambios completados y formulario final con el botón rojo «Ver vídeo en YouTube»](img/v4-cambios.png)

Compara la primera y la última versión: el mismo formulario, pero la segunda pide solo lo que te interesa.

![Versión 1 junto a la versión 4 del formulario](img/v1-frente-v4.png)

#### Paso 6 · Pruébala como alumno

Rellena el formulario con **datos ficticios**, pulsa **«Enviar»** y comprueba que aparece el mensaje de agradecimiento y que **la respuesta llega a la hoja de «Datos»**, con una fila nueva. Responde bien, responde mal y revisa lo que se guarda: el comportamiento es el mismo que el de un formulario de Office 365 o de Google.

#### Paso 7 · Publicar

Pulsa **«Publicar»** (arriba a la derecha), elige o edita la dirección `<nombre>.my.canva.site`, y vuelve a pulsar **«Publicar»**. La dirección aparece marcada como **Pública**: cualquiera con el enlace puede abrirla. Ejemplo: <https://damos-la-vuelta-a-la-clase.my.canva.site/>.

![Menú Publicar con la dirección de la web marcada como pública y la aplicación abierta en el navegador](img/publicar.png)

### Lo que hay que aprender del ejemplo

1. **El primer prompt era pobre a propósito.** Es la «petición corta» de la tarea 1: la IA decide por ti.
2. **Cada petición cambia una cosa o un pequeño grupo de cosas.** Así sabes qué ha provocado cada cambio.
3. **Cuando algo falla, se lo dices tal cual:** «el enlace incrustado del vídeo no funciona. Cambia el campo por un botón…». No hace falta saber por qué falla.
4. **Se prueba como alumno** y se comprueba que los datos llegan a la hoja.
5. **Un icono no es accesibilidad.** El ejemplo pide «un icono visual para alumnado con dislexia» y la IA añade un libro. Eso no hace accesible la página: revisa contraste, tamaño de letra y uso con teclado.

### Del brief a tu aplicación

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
