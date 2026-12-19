# 🧪 Plan de pruebas alfa

Informe de cada resultado con **`/alphatest`** en Discord (véase el [README](README.es.md)). ⚠️ = precaución.

## T01 · Orden de colores del panel y vista previa en directo (ESP32)  —  *ESP32*

**Pasos**

1. Página web del DMD → **Ajustes** → *Orden de colores*.
2. Elegir un orden en el menú: **el DMD muestra R, G, B en grande, cada una en su color** (30 segundos como máximo, sin reinicio). Con el orden correcto para su panel, R es rojo, G verde y B azul; pruebe otro orden y vea cómo cambian los colores de las letras.
3. Elegir el orden en que cada letra tiene su color → *Aplicar y reiniciar*.
4. Mirar el título de arranque / un logo: los colores deben ser correctos. Reiniciar una vez más.

**Esperado** : La vista previa aparece en cada elección sin reiniciar el DMD y se detiene a los 30 segundos, en la siguiente elección o al cerrar la página; tras aplicar, el DMD se reinicia, los colores son correctos y el orden elegido se conserva tras otro reinicio.

## T02 · Orden de colores del panel y vista previa en directo (Raspberry Pi)  —  *Raspberry Pi*

**Pasos**

1. Página web de la Pi → **Ajustes** → *Orden de colores*.
2. Elegir un orden en el menú: **el DMD muestra R, G, B en grande, cada una en su color** (30 segundos como máximo, sin reiniciar el servicio). El orden correcto es aquel en que R es rojo, G verde y B azul.
3. Elegirlo → aplicar (el servicio se reinicia) y comprobar los colores en el panel.

**Esperado** : La vista previa aparece en cada elección; tras aplicar, el panel vuelve con los colores correctos; el ajuste sobrevive a un reinicio de la Pi.

## T03 · Diseño de la página Ajustes  —  *ESP32 / Pi / Toolkit*

**Pasos**

1. Abrir **Ajustes** en la ESP32 y en la Pi (móvil y PC).
2. Comprobar las secciones: *Canal del firmware*, *Pantalla* (orden de colores sobre el brillo), *Arranque y modos*.
3. Comprobar que los tres botones (cambiar de canal / aplicar y reiniciar / configurar) tienen el mismo tamaño y están alineados.
4. Cambiar el idioma de la página FR / EN / ES.

**Esperado** : Mismo aspecto en ambos dispositivos, sin solapamientos, textos traducidos, controles usables en el móvil.

## T04 · Cambio de canal alfa ↔ estable (ESP32)  —  *ESP32*

**Espere al menos 60 segundos de funcionamiento normal entre dos cambios.**

**Pasos**

1. **Ajustes** → *Cambiar al canal STABLE…* → confirmar.
2. Esperar unos 1,5 minutos (descarga, reinicios).
3. Comprobar el título en el panel (`STABLE`) y la versión en la página.
4. Esperar 60 s y volver a ALPHA.

**Esperado** : Ambos cambios funcionan, las páginas web vuelven solas y se conservan el Wi-Fi y los ajustes.

## T05 · Cambio de canal alfa ↔ estable (Raspberry Pi)  —  *Raspberry Pi*

**Pasos**

1. **Ajustes** de la Pi → *Cambiar al canal STABLE…* → confirmar.
2. Esperar el reinicio del servicio; comprobar el título `Pi STABLE` y la versión.
3. Volver a ALPHA.

**Esperado** : Se instala el demonio del canal elegido cada vez; la Pi nunca cambia de canal por sí sola.

## T06 · Los avisos de actualización se quedan en el canal alfa  —  *ESP32 / Pi / Toolkit*

**Pasos**

1. Abrir las páginas web (ESP32, Pi) y la caja de herramientas.
2. Leer los avisos de actualización (firmware, Pi, toolkit).
3. Seguir los enlaces.

**Esperado** : Los avisos solo citan versiones alfa (pre-releases); nunca un número ni una descarga estable.

## T07 · Las páginas web vuelven tras actualizar el firmware  —  *ESP32*

**Pasos**

1. Actualizar el firmware por Wi-Fi (página web o Modo 14 del toolkit).
2. Esperar 1 a 2 minutos sin tocar nada.
3. Recargar la página web.

**Esperado** : Las páginas vuelven solas. Si aparece la página de rescate, informe de la línea de causa (captura).

## T08 · Los ajustes sobreviven a los reinicios  —  *ESP32*

**Pasos**

1. Cambiar algunos ajustes (brillo, idioma, un widget) y guardar.
2. Reiniciar el DMD tres veces (botón / alimentación).
3. Comprobar los ajustes y que vuelve a su Wi-Fi.

**Esperado** : Todo se conserva; el DMD nunca vuelve a su propio punto de acceso (modo AP).

## T09 · Cambiar la red Wi-Fi  —  *ESP32*

**Pasos**

1. Página **Red** → elegir o volver a introducir su Wi-Fi → guardar.
2. Esperar la reconexión.
3. Recargar la página Ajustes.

**Esperado** : El DMD se reconecta y las páginas cargan; no se pierde nada más.

## T10 · GIF del juego durante la partida  —  *ESP32 / Pi / Toolkit*

**Pasos**

1. Página web *Basic* → activar *GIF del juego durante la partida*.
2. Volver a ejecutar el **Modo 9** (scripts Recalbox) del toolkit una vez.
3. Lanzar juegos que tengan un GIF con el mismo nombre (en `/gifs_jeux` de la tarjeta SD, o dejar el modo auto).
4. Observar: 1 a 5 GIF y luego el logo; dejar un juego en modo demo.

**Esperado** : Solo se reproducen coincidencias seguras (nunca el juego equivocado); 1 GIF por pasada en demo; un archivo de exclusiones excluye de verdad.

## T11 · Personalización de logos  —  *Toolkit*

**Pasos**

1. Toolkit → pestaña *Personalización* → elegir un juego.
2. Sustituir su logo por una imagen, luego por un GIF animado y luego por una tarjeta de texto.
3. Usar *Cancelar* (versión anterior y luego el original), *Restaurar mis logos* y la copia / restauración zip.
4. Repetir en la tarjeta SD y en una Raspberry Pi por Wi-Fi si tiene una.

**Esperado** : El logo cambia en el DMD, cada cancelación devuelve lo que debe y no se pierde nada.

## T12 · Etiqueta de destino y Playlist por Wi-Fi  —  *Toolkit*

**Pasos**

1. Abrir el toolkit con una tarjeta insertada y luego con una Pi en la red.
2. Comprobar la etiqueta de destino (ESP32 / Pi) y los modos en gris.
3. Pestaña *Playlist*: escribir en la tarjeta y luego por Wi-Fi a una Pi sin tarjeta (también las playlists de temporada).

**Esperado** : Se preselecciona el destino correcto, los modos no aplicables están en gris y las playlists llegan al dispositivo.

## T13 · Pestaña Instalación (Modo 1, guiado)  —  *Toolkit*

**Pasos**

1. Toolkit → pestaña *Instalación*: la **página de inicio** muestra dos tarjetas, *Con una Recalbox* y *Sin Recalbox*, la elección del DMD (**ESP32** o **Raspberry Pi**) y lo que necesita a mano. Comprobar que se encuentra la Recalbox (también si está renombrada).
2. Elegir un recorrido e iniciar: el panel hace todas las preguntas **dentro del panel** (sin ventanas aparte, botones siempre visibles abajo): carpeta de juegos, sistemas y versión de Recalbox, ajustes de la Pi (solo Pi), temas, citas, GIF propios y listas, tarjeta microSD.
3. Leer el consejo de tamaño de la tarjeta microSD (8 GB mínimo para el ESP32) y dejar que la instalación avance: los pasos y su progreso se muestran uno a uno.
4. ESP32: al final, copiar a la tarjeta microSD **en el panel** (reemplazar / conservar los archivos existentes / más tarde) y pulsar *Terminar*. Pi: dejar que se escriba la tarjeta (petición de administrador).
5. Repetir con la otra elección de DMD (ESP32 / Pi) y, si es posible, con *Sin Recalbox*.

**Esperado** : Se detecta la Recalbox; ninguna pregunta abre una ventana aparte; las listas se desplazan solas y los botones siguen visibles; Siguiente / Continuar rechazan una carpeta de ROMs no válida; la copia a la tarjeta termina dentro del panel y *Terminar* vuelve al inicio (nunca al antiguo formulario técnico).

## T14 · Formatear una tarjeta SD en FAT32  —  *Toolkit*

**⚠️ Esto BORRA la tarjeta. Use una tarjeta de repuesto, nunca una que necesite.**

**Pasos**

1. Insertar una tarjeta de repuesto (idealmente de más de 32 GB).
2. Toolkit → Modo 1 → ventana Tarjeta SD → *Formatear en FAT32…*.
3. Aceptar la petición de administrador y las dos confirmaciones que nombran la unidad.
4. Poner la tarjeta en el DMD y comprobar que arranca.

**Esperado** : Solo se ofrecen tarjetas extraíbles; la tarjeta se formatea en FAT32 y funciona en el DMD.

## T15 · Avisos de compatibilidad (insignia ⚠) en el toolkit  —  *Toolkit*

**Pasos**

1. Poner un DMD en el canal STABLE (T04).
2. Abrir el toolkit alfa con ese DMD accesible.
3. Mirar la barra del destino: aparece una **insignia ⚠** (sin ventana al arrancar). Hacer clic en ella.

**Esperado** : La insignia solo aparece ante una incompatibilidad real. El detalle nombra el DMD y la Recalbox afectados; cada problema va seguido de su propia línea **→ Solución** y de su botón.

## T16 · El botón de actualización de la Pi se queda en alfa  —  *Raspberry Pi*

**Pasos**

1. En la página web de la Pi (alfa), usar el botón de actualización cuando se anuncie un nuevo demonio alfa.
2. Comprobar después la versión y el título.

**Esperado** : La Pi se queda en alfa (`Pi ALPHA`) y nunca instala un demonio estable.

## T17 · Temas de Recalbox (Modos 12 / 13)  —  *Toolkit*

**Pasos**

1. Ejecutar el Modo 12 o 13 en una Recalbox alfa.
2. Comprobar que los logos del tema Recalbox por defecto no se sobrescriben con una conversión antigua.
3. Volver a descargar un tema: los archivos obsoletos deben desaparecer.

**Esperado** : El tema por defecto se mantiene al día con la Recalbox alfa; sin restos obsoletos.

## T18 · Nombres de archivo con acentos (partición de medios en UTF-8)  —  *Raspberry Pi*

**Pasos**

1. En una Pi cuya partición de medios sigue montada en ASCII (tarjeta hecha antes del demonio 3.88), abrir **Ajustes**: aparece un anuncio con un botón **OK**.
2. Pulsar **OK**: el DMD se apaga unos diez segundos y vuelve.
3. Poner en los logos de la Pi un logo cuyo nombre de archivo tenga un acento o un espacio de no separación (por ejemplo un pinball de Visual Pinball) y comprobar que el DMD lo muestra.
4. Otra posibilidad: dejar que lo haga el **Modo 17** de la caja de herramientas: cambia la partición solo y lo indica en su registro.

**Esperado** : Tras el cambio se encuentran los nombres con acentos; se hace copia de `/etc/fstab` y no se modifica ni borra ningún archivo. Una tarjeta nueva ya está montada en UTF-8 (nada que cambiar).

## T19 · Modo 17 y Modo 1 en una tarjeta Raspberry Pi  —  *Toolkit*

**Use una tarjeta de repuesto: el Modo 1 la borra (salvo que conserve la partición de medios).**

**Pasos**

1. Modo 1 (destino Raspberry Pi) en una tarjeta **ya usada**: la escritura debe terminar y la verificación pasar (sin « Bad file descriptor »).
2. En una Pi en ASCII, ejecutar el **Modo 17**: el registro anuncia el cambio a UTF-8 y termina con un mensaje de éxito.
3. Volver a ejecutar el Modo 17: nada más que hacer, ningún error.

**Esperado** : La tarjeta se escribe y verifica; la partición de medios termina en UTF-8 y sigue así; la caja de herramientas nunca anuncia un éxito que no ocurrió.

## T20 · GIFs de juego: botón «Recrear la instantánea»  —  *Toolkit*

**En la tarjeta SD o la Pi, la recreación solo reescribe `custom/games.json`; no se toca ningún otro archivo.**

**Pasos**

1. Abrir la página **GIFs de juego** (pestaña Personalización) en una tarjeta o una Pi **sin instantánea** (o tras un Modo 1 que mostraba «instantánea ausente»): un mensaje informativo anuncia la recreación automática.
2. Cuando se pida, **confirmar o elegir la carpeta ROMs de Recalbox** (la que contiene los `gamelist.xml` de los sistemas): la instantánea se recrea, aparece la lista de sistemas y juegos y la fecha del último Modo 1 se muestra en la vista «Todos».
3. Con una **Pi** como origen (demonio 4.01 o posterior), comprobar que la instantánea se envía por Wi-Fi (mensaje de éxito). Luego pulsar a mano **Recrear la instantánea**: se vuelve a pedir la carpeta ROMs, sin error.
4. Comprobar que los botones de la página siguen el tema de la caja de herramientas (claro y oscuro).

**Esperado** : La instantánea se recrea sin repetir el Modo 1, desde la carpeta ROMs elegida; sin errores y sin modificar otros archivos. Las tarjetas de texto marcadas por un Modo 1 real no se recuperan (es lo esperado).

## T21 · Pestaña Avanzado (inicio, herramientas en la página, bloqueo de pestañas)  —  *Toolkit*

**El Modo 11 envía 600 GIF al DMD / a la tarjeta.**

**Pasos**

1. Pestaña *Avanzado*: inicio por intención (6 grupos). Probar la búsqueda (*cache*, *14*), los filtros, el destino ESP32 / Pi y la rueda: la imagen del tema no debe moverse.
2. Abrir una tarjeta: solo las herramientas del mismo grupo a la izquierda, *‹ Todas las herramientas* para volver. **Modo 10**: la galería se abre enseguida; elegir una imagen y luego *Importar mi imagen…*.
3. Lanzar el **Modo 11** (600 GIF): se queda en la página (sin salto a Logs); otra pestaña se rechaza, solo se abre Logs; una alerta o un error hace parpadear Logs.
4. Herramientas **dentro de la página** (sin ventana): 14, 15, 19, 16 / 17. Pi por **Ethernet** (y Wi-Fi): encontrada, contada una vez.
5. Modos 3 / 18 con una versión de Recalbox errónea: una alerta clara.

**Esperado** : Las tarjetas siguen búsqueda, filtros y destino; fondo quieto; todo se abre dentro de la página; nunca salta a Logs; otras pestañas bloqueadas durante un proceso; Logs parpadea; Pi contada una vez.

## T22 · Modo 1: control de versión, logos por nombre  —  *Toolkit*

**El Modo 1 reescribe los logos de la tarjeta del DMD / de la Pi; los gamelists de Recalbox solo se leen.**

**Pasos**

1. Pestaña Instalación → Modo 1 con su versión **real** de Recalbox en el selector: ninguna alerta (o solo un consejo «haga el scrape primero» si hay pocos juegos con scrape).
2. Repetir con una versión **errónea** (por ejemplo 9.x con un scrape 10.1): una alerta propone la versión correcta; *Sí* la cambia y continúa.
3. Si tiene uno: gamelist reescrito por una Recalbox más antigua (Recalbox 9.x que comparte la carpeta ROMs) — etiquetas `<logo>` desaparecidas pero `media/wheels` todavía lleno. El toolkit explica que el gamelist fue reescrito, mantiene 11.x-10.1 y nunca propone *legacy*.
4. Tras el Modo 1, buscar en Logs las líneas «logo encontrado por su nombre» y comprobar algunos de esos logos en el DMD.

**Esperado** : Versión correcta: silencio. Versión errónea: se propone la correcta. Gamelist reescrito: logos tomados de media/wheels por su nombre (solo si el nombre es único, si no tarjeta de texto), nunca el logo de otro juego.

## T23 · Páginas web que responden, borrado de carpeta GIF  —  *ESP32 / Pi / Toolkit*

**Borre solo una carpeta de prueba creada para esta prueba.**

**Pasos**

1. Abrir la página web del DMD y pasar rápido de una página a otra durante unos minutos (Ajustes, Medios, Playlists, volver, recargar): ninguna página bloqueada con fondo azul ni carga sin fin.
2. Cambiar algunos ajustes (tema, idioma, región), reiniciar: cada ajuste se conserva.
3. Página Medios: crear una carpeta de prueba con algunos GIF, añadirla a una playlist y luego **borrar la carpeta**: sin reinicio, la playlist pierde solo esas líneas y sigue reproduciéndose.
4. Toolkit → informe de *Diagnóstico*: aparece la parte «envíos de páginas abandonados» (cero o algunas interrupciones es normal).

**Esperado** : Las páginas siempre responden; los ajustes sobreviven a los reinicios; borrar una carpeta nunca reinicia el DMD ni vacía una playlist; el informe de diagnóstico muestra los contadores de envío.

## T24 · config.ini comentado (legible a mano)  —  *ESP32 / Pi / Toolkit*

**Copie config.ini en un lugar seguro antes de editarlo a mano.**

**Pasos**

1. Página web del DMD → cambiar un ajuste (por ejemplo el brillo) y pulsar **Guardar** en una página que tenga botón Guardar. Esperar la confirmación.
2. Sacar la tarjeta SD y abrir `config.ini` en un editor de texto (Bloc de notas): empieza con una cabecera (líneas que comienzan por `#`), y cada grupo de ajustes tiene un título corto; se listan los temas de reloj y los números de widgets. Las líneas `clave=valor` siguen ahí.
3. Modificar un valor a mano (por ejemplo `brightness=30`), conservar las líneas `#`, volver a poner la tarjeta y reiniciar el DMD: se usa el nuevo valor. No ponga `#` ni `;` dentro de un valor (una contraseña Wi-Fi que los contenga se corta).
4. Pulsar **Guardar** otra vez en la página web: sus comentarios se sustituyen por los del firmware (normal), sus valores se conservan. Comprobar que la línea `rgb_order=` (y `boot_anim_ver=` si tiene una animación de arranque) sigue en el archivo tras guardar.
5. Si puede: **Modo 1** del toolkit en una tarjeta SD nueva → el `config.ini` que prepara empieza con la misma cabecera.

**Esperado** : config.ini es legible y está explicado con comentarios; cada valor y el comportamiento del DMD no cambian; una edición a mano se aplica tras reiniciar; un guardado web conserva sus valores y la línea `rgb_order=`; el Modo 1 escribe la cabecera.

## T25 · Tarjetas de texto con los colores del tema activo  —  *ESP32 / Pi / Toolkit*

**Pasos**

1. Hacen falta el firmware ESP32 4.40 (o el demonio Pi 4.06) y el toolkit 253125.
2. Hacen falta al menos dos temas en el DMD, incluido `recalbox-next` (sirven los ya instalados). Ejecutar el **Modo 18** (solo tarjetas de texto). ESP32: copiar a la tarjeta **sobrescribiendo** los archivos; Raspberry Pi: el toolkit lo envía todo por Wi-Fi.
3. En Recalbox, elegir un juego sin logo: el DMD muestra su nombre.
4. Cambiar de tema en Recalbox y volver a ese juego: la tarjeta toma el color del nuevo tema, sin reiniciar ni regenerar (puede quedar igual si ambos temas dan a ese sistema un color parecido; probar otro sistema).
5. Elegir un juego con un logo real: el logo no cambia.

**Esperado** : Las tarjetas de texto siguen legibles y siguen el tema; los logos reales y sus propias imágenes nunca se recolorean; sin reinicios ni pantalla negra.

## T26 · Vista previa del brillo y brillo al arrancar  —  *ESP32 / Pi / Toolkit*

**Pasos**

1. Hace falta el firmware ESP32 4.42 (o el demonio Pi 4.08).
2. Abrir la página web del DMD, página Ajustes, y mover el control de Brillo: el DMD reproduce la animación de arranque con el brillo elegido.
3. Pulsar Guardar: el DMD vuelve a la pantalla de configuración y conserva el valor guardado.
4. Mover de nuevo el control y abrir otra página de la configuración web: la animación se detiene.
5. Mover de nuevo el control y no tocarlo más: la animación se detiene tras unos 30 segundos.
6. Solo ESP32: poner un brillo bajo (por ejemplo 10 %), guardar y reiniciar el DMD: el logo de arranque y la pantalla usan ese brillo desde el principio.

**Esperado** : La animación solo aparece mientras se ajusta el brillo y siempre devuelve la pantalla; el brillo guardado se aplica desde el arranque; sin reinicios ni pantalla negra.

## T27 · Programación de widgets  —  *ESP32*

**Pasos**

1. Hace falta el firmware 4.46 (o el demonio Pi 4.11).
2. Página web del DMD → **Widgets** → *Programación de widgets*.
3. Dar a un widget una franja que **no incluya** la hora actual y guardar.
4. Observar una ronda completa de widgets y cambiar después la franja para que incluya la hora actual.

**Esperado** : Fuera de su franja el widget nunca se muestra; dentro, vuelve. El ajuste se conserva tras reiniciar.

## T28 · RetroAchievements y retraso de visualización (Raspberry Pi)  —  *Raspberry Pi*

**Pasos**

1. Hace falta el demonio Pi 4.12, los scripts Recalbox del lote **17** (**Modo 9** de la caja de herramientas y reiniciar la Recalbox) y una cuenta RetroAchievements configurada en Recalbox.
2. Recalbox: poner la dirección del DMD en **ZeDMD WiFi** y reiniciar la Recalbox (también tras reiniciar solo el DMD). Página web del DMD → **Ajustes**: marcar los logros durante la partida **con alertas de EmulationStation**; debajo de la casilla debe indicar que EmulationStation está conectado.
3. Lanzar un juego con logros y desbloquear uno (el primer nivel de un juego que no haya jugado es lo más fácil). Mirar el DMD.
4. **Retraso**: contar los segundos entre el mensaje del logro en la tele y la alerta en el DMD. Hacerlo para **2 o 3 logros**, uno de ellos tras 10 minutos de juego.
5. Desmarcar la opción de las alertas (dejar los logros en partida) y desbloquear otro logro: debe mostrarse en **texto**.

**Esperado** : Cada logro se muestra **completo** (insignia y texto, nunca vacío ni cortado), unos **2 segundos** como máximo después del mensaje en la tele, y luego la pantalla vuelve al juego. En el informe indique el retraso en segundos; si supera 3 segundos, diga si desaparece al reiniciar el DMD y adjunte un registro `/diag`.

## T29 · RetroAchievements y retraso de visualización (ESP32)  —  *ESP32*

**Pasos**

1. Hace falta el firmware ESP32 4.47, los scripts Recalbox del lote **17** (**Modo 9** de la caja de herramientas y reiniciar la Recalbox) y una cuenta RetroAchievements configurada en Recalbox.
2. Recalbox: poner la dirección del DMD en **ZeDMD WiFi** y reiniciar la Recalbox (también tras reiniciar solo el DMD). Página web del DMD → **Ajustes**: marcar los logros durante la partida **con alertas de EmulationStation**; debajo de la casilla debe indicar que EmulationStation está conectado.
3. Lanzar un juego con logros y desbloquear uno (el primer nivel de un juego que no haya jugado es lo más fácil). Mirar el DMD.
4. **Retraso**: contar los segundos entre el mensaje del logro en la tele y la alerta en el DMD. Hacerlo para **2 o 3 logros**, uno de ellos tras 10 minutos de juego.
5. Desmarcar la opción de las alertas (dejar los logros en partida) y desbloquear otro logro: debe mostrarse en **texto**.

**Esperado** : Cada logro se muestra **completo** (insignia y texto, nunca vacío ni cortado), unos **2 segundos** como máximo después del mensaje en la tele, y luego la pantalla vuelve al juego. En el informe indique el retraso en segundos; si supera 3 segundos, diga si desaparece al reiniciar el DMD y adjunte un registro `/diag`.

## T30 · Varias franjas horarias por widget  —  *ESP32 / Pi / Toolkit*

**Pasos**

1. Hace falta el firmware ESP32 4.52 o el demonio Pi 4.20.
2. Página web del DMD → **Widgets** → *Programación de widgets*. Marcar *Limitar* en un widget y pulsar **dos veces** **+ Añadir una franja**: el botón desaparece al llegar a 3 franjas (máximo).
3. Dar a las 3 franjas horas y días distintos: una que **incluya la hora actual** y dos que no. Guardar.
4. Observar una ronda completa de widgets: el widget debe mostrarse. Después cambiar la franja que coincidía para que **ninguna** incluya la hora actual: el widget ya no debe mostrarse.
5. Quitar una franja con el botón ✕, guardar y recargar la página: las franjas restantes siguen ahí. Reiniciar el DMD: también siguen.

**Esperado** : El widget se muestra en cuanto **una cualquiera** de sus franjas incluye la hora actual, y nunca en caso contrario. Máximo 3 franjas. Las franjas se conservan al guardar, al recargar la página y al reiniciar.
