---
title: Cómo mostrar tus teclas en stream con OBS: guía KeyForge paso a paso
slug: mostrar-teclas-stream-obs-keyforge-guia
lang: es
translation: show-keys-on-stream-obs-keyforge-guide
date: 2026-12-22
category: Tutoriales OBS
description: Aprende a mostrar teclas y clics en tu directo con OBS y KeyForge gratis: chroma key, fuente de navegador, temas keycap, APM, perfiles y privacidad.
cover: /blog/covers/show-keys-obs-keyforge.svg
cover_alt: Portada original de yxvssef con overlay de teclas KeyForge sobre una escena de OBS
---
Enseñar tus teclas en directo es una de las mejoras más baratas que puedes hacerle a un canal de gaming. Tu audiencia entiende tus binds, tus jugadas ganan credibilidad y hasta una derrota se vuelve contenido cuando se ve el combo que intentaste. Esta guía te lleva de cero a tener el overlay funcionando en OBS con **KeyForge**, el visualizador de teclas gratuito de yxvssef, sin gastar nada y sin entregar tus pulsaciones a ningún servidor.

## Antes de empezar: qué necesitas

- Un PC con OBS Studio y el juego que vayas a streamear.
- KeyForge en su versión gratuita, que ya incluye overlay de teclas y ratón, layout WASD, 8 temas, captions, perfiles y chroma key para OBS.
- Cinco minutos para la primera configuración. Las siguientes serán copiar y pegar la escena.

KeyForge es ligero a propósito: sin dependencias obligatorias y sin redibujar cuando está en reposo, para que no le robe recursos al juego en mitad de una partida.

## Paso 1: elige qué quieres enseñar

El error más común es mostrarlo todo. Un overlay que enseña cada tecla de un teclado completo en un FPS se convierte en ruido visual. KeyForge ofrece tres layouts y cada uno tiene su momento.

- **Estela de píldoras:** las teclas aparecen como pastillas animadas y se desvanecen. Ideal para tutoriales, juegos tranquilos y atajos ocasionales.
- **Clúster WASD con ratón:** tu mano izquierda y tus clics, grandes y legibles. Es el formato rey para FPS, MOBA y cualquier juego donde el movimiento cuenta la historia.
- **Teclado completo con ratón (Pro):** para juegos de estrategia, simuladores y speedruns donde media audiencia viene precisamente a estudiar tus manos.

Empieza con WASD si juegas a algo competitivo. Podrás cambiar de layout por perfil cuando cambies de juego, sin rehacer la escena.

## Paso 2: conecta KeyForge con OBS, gratis con chroma key

La ruta gratuita usa el truco clásico de televisión. Activa el fondo verde de chroma key en la pestaña OBS de KeyForge, muestra el overlay y, en OBS Studio, añade una fuente de **Captura de ventana** apuntando a KeyForge. Después aplica a esa fuente el filtro **Chroma Key** en verde y el fondo desaparece: quedan solo tus teclas flotando sobre el juego.

Coloca el overlay donde no tape información vital: esquina inferior izquierda o derecha, lejos del minimapa y de tu barra de vida. Reduce la opacidad un poco si tu juego ya es visualmente denso. Y prueba siempre en una grabación local antes del directo: dos minutos de prueba ahorran el clásico «se ve el fondo verde» delante de tu audiencia.

## Paso 3: la ruta Pro, fuente de navegador transparente

Si streameas a menudo, la captura de ventana tiene dos fricciones: depende de que la ventana exista y a veces arrastra bordes. **KeyForge Pro, por 4,95 € en pago único**, elimina ambas con una **fuente de navegador** transparente servida desde tu propio PC. Inicias el servidor local en la pestaña OBS, en OBS añades una fuente de Navegador con la dirección local que te da la app, y el overlay entra con fondo transparente de verdad, sin chroma ni recortes.

Esa dirección es 127.0.0.1, tu propio equipo: la fuente no sale a internet y nadie más puede conectarse a ella. Es el mismo principio de privacidad de toda la herramienta, aplicado a OBS.

## Paso 4: haz que parezca parte de tu canal

Un overlay genérico se nota. KeyForge incluye **26 temas de keycaps** con materiales dibujados por código: negro realista, blanco sólido, cristal esmerilado, isométrico, crema vintage, máquina de escribir, beige 1984, fibra de carbono, acero cepillado, nogal, mármol, cuero, pastel PBT o SA esculpido. La versión gratuita trae 8 temas, incluidos Negro Realista y Blanco Sólido; Pro desbloquea los 26, los colores personalizados y los acabados de cristal, isométrico y realista sobre cualquier tema.

El consejo práctico: elige un tema que contraste con tu juego, no con tu gusto. Keycaps claras sobre juegos oscuros, oscuras sobre escenas luminosas. Si tu canal tiene colores de marca, usa los colores personalizados de Pro para que el overlay parezca diseñado por tu mismo diseñador. Y activa las captions para que atajos como Ctrl+S se lean «Guardar»: tu audiencia no tiene por qué descifrar combinaciones.

## Paso 5: APM y perfiles, el overlay que trabaja solo

Dos funciones convierten el overlay de adorno en herramienta de canal. El **medidor de APM** muestra tus acciones por minuto en vivo, con teclas más usadas y estadísticas de sesión. En estrategia, juegos de ritmo y speedruns, el APM crea un marcador paralelo que la audiencia comenta y compara entre partidas. En Pro se suma el mapa de calor de teclas, perfecto para enseñar dónde vive realmente tu mano.

Los **perfiles por juego** guardan tema y layout para cada título. Cambias con F9 al vuelo o, en Pro, dejas que KeyForge detecte la ventana en primer plano y cambie solo: entras a tu FPS y aparece el WASD oscuro; abres el juego de estrategia y entra el teclado completo en crema vintage. Tú juegas, la escena se adapta.

Puedes compartir tu estilo con un código corto de exportación, útil si tienes editor, segundo PC o quieres pasar tu configuración a otro streamer.

## Paso 6: privacidad antes del directo

Un visualizador escucha tu teclado, así que configúralo como configuras tu cámara: pensando en lo que no debe verse. KeyForge procesa las pulsaciones **en local, sin telemetría ni subidas**, y añade tres candados para el directo real.

- **Modo privacidad:** enmascara letras y dígitos mientras escribes, para que una contraseña nunca aparezca en pantalla.
- **Lista negra por tecla:** bloquea las teclas que jamás deben mostrarse.
- **Modo solo-atajos:** enseña únicamente combinaciones, ideal si chateas mucho durante el directo.

Activa el modo privacidad siempre. Es de esas opciones que no se echan de menos hasta el día en que salvan un canal.

## Errores típicos y cómo evitarlos

- **Overlay demasiado grande.** Si compite con el juego, sobra. Empieza pequeño y sube solo si la audiencia lo pide.
- **Fondo verde visible.** Casi siempre es el filtro Chroma Key sin aplicar o aplicado a la fuente equivocada. Revisa la grabación de prueba.
- **Tema que se funde con el juego.** Cambia el contraste antes que el tamaño.
- **Enseñar el chat.** Si escribes mucho en directo, modo solo-atajos o privacidad activados.
- **Probar en directo.** Todo cambio de escena se prueba grabando en local. Sin excepciones.

## Gratis o Pro: qué te conviene

Con la versión gratuita ya tienes overlay completo, WASD, ratón, 8 temas, APM, perfiles y chroma key para OBS, para siempre. Pro, por 4,95 € una sola vez y sin suscripción, añade los 26 temas con colores a medida, teclado completo, fuente de navegador transparente, perfiles automáticos e ilimitados y mapa de calor. Si streameas cada semana, es de las pocas mejoras de canal que cuestan menos que un café para llevar.

Descarga KeyForge gratis en [GitHub](https://github.com/yxvsef/free-key-visualizer), monta tu escena en cinco minutos y estrena overlay en tu próximo directo. Relacionado: [KeyForge vs Keyviz, comparativa honesta](/blog/keyforge-alternativa-keyviz-visualizador-teclas-gratis.html). ¿Quieres una herramienta a medida para tu canal? [Pide presupuesto](/#quote).
