# Changelog

> 🧪 **Rama alfa** — esta página se comparte con la documentación estable y puede describir funciones aún en prueba. El plan de pruebas alfa está en el [README](README.es.md).

Historial de **RecalBoxDMD — RawEdition v3.x**, cubriendo tanto el **firmware ESP32** (incluida su página de configuración web) como la **caja de herramientas de PC**, desde el primer commit hasta hoy. Las entradas se agrupan por fecha; cada punto está etiquetado con la parte del proyecto a la que afecta.

[🇬🇧 English](CHANGELOG.md) · [🇫🇷 Français](CHANGELOG.fr.md) · 🇪🇸 **Español**

Este es un resumen seleccionado del historial interno de versiones del proyecto (185+ revisiones de firmware, 64+ de la config web, 43+ de la caja de herramientas, 62+ de la GUI) — agrupado por los hitos que realmente importan si usas el proyecto, no un volcado en bruto de cada micro-arreglo.

---

## 2026-12-31 — Scripts Recalbox lote 35: récords de Gradius, Nemesis y Raphero

- Las puntuaciones de Gradius, Nemesis y Rapheroa nunca aparecían en el DMD: ahora sí se muestran.
- Para aprovecharlo, reinstala los scripts Recalbox (Modo 9 de la caja de herramientas) y reinicia la Recalbox.

## 2026-12-31 — Scripts Recalbox lote 33: 17 tablas de récords más

- 17 juegos MAME más muestran ahora su tabla de puntuaciones de fábrica en lugar de la tabla de relleno, mientras no se haya guardado ninguna puntuación en tu Recalbox.
- Para aprovecharlo, reinstala los scripts Recalbox (Modo 9 de la caja de herramientas) y reinicia la Recalbox.

## 2026-12-30 — Scripts Recalbox lote 31: récords a cero

- Un juego cuyo emulador guardó una tabla vacía ya no muestra líneas «? 0»: aparece la tabla de fábrica cuando se conoce, y si no la tabla de relleno.
- Para aprovecharlo, reinstala los scripts Recalbox (Modo 9 de la caja de herramientas) y reinicia la Recalbox.

## 2026-12-30 — Scripts Recalbox lote 29: 88 tablas de récords más

- 88 juegos MAME muestran ahora su tabla de puntuaciones de fábrica en lugar de la tabla de relleno, mientras no se haya guardado ninguna puntuación en tu Recalbox.
- Para aprovecharlo, reinstala los scripts Recalbox (Modo 9 de la caja de herramientas) y reinicia la Recalbox.

## 2026-12-30 — Caja de herramientas 253161 (alpha)

- Instalación (Modo 1) en ESP32: las páginas de la interfaz web, los fondos de los widgets y los objetos flotantes ahora se copian en la tarjeta microSD. Sin ello, un DMD con Wi-Fi débil mostraba la página de «páginas de la interfaz ausentes de la tarjeta SD».

## 2026-12-30 — Scripts Recalbox lote 27: récords, nombres y puestos

- Las iniciales de los récords ya se leen en los juegos que las guardan comprimidas (Marble Madness, Road Runner, Gauntlet, Hot Chase, Solar Quest…).
- Centipede, Millipede, Cloak & Dagger, Punch-Out!! y Super Punch-Out!!: las puntuaciones guardadas muestran su puesto real en lugar de empezar en el 1.º.
- Para aprovecharlo, reinstala los scripts Recalbox (Modo 9 de la caja de herramientas) y reinicia la Recalbox.

## 2026-12-28 — Caja de herramientas 253157 (alpha)

- Mismo contenido que la 253155, renumerada para que la alpha quede por encima de la estable 253156.

## 2026-12-28 — Firmware 4.62 (alpha): punto de acceso también tras un reinicio solicitado

- Contraseña Wi-Fi rechazada: el punto de acceso se abre también tras un reinicio solicitado (página web, herramienta), ya no solo al desenchufar.
- No vuelve a abrirse tras el reinicio que cierra los 3 minutos sin entrada, ni tras un fallo, ni cuando la red no está presente.

## 2026-12-27 — Caja de herramientas 253155 (alpha): la actualización fallaba con nombres de juegos acentuados

- «Actualizar mi instalación» (y la herramienta de caché) ya no se detiene con «consolas no afectadas modificadas: cachés restauradas» cuando la caché ya contiene nombres que solo difieren en la mayúscula de una letra acentuada.

## 2026-12-27 — Firmware 4.61 (alpha): punto de acceso cuando se rechaza la contraseña Wi-Fi

- Un DMD ya configurado cuya contraseña Wi-Fi es rechazada (cambiada o mal escrita) vuelve a abrir su punto de acceso durante 3 minutos: la pantalla y la página lo explican, y la contraseña se puede volver a escribir desde un teléfono.
- Sin ninguna entrada pasados 3 minutos, el DMD se reinicia y reproduce su lista como antes. No se abre ningún punto de acceso si la red no está presente.
- Una red visible que rechaza el DMD por otro motivo (filtrado de dispositivos, por ejemplo) se anuncia de la misma manera.

## 2026-12-27 — Caja de herramientas 253154 (alpha): actualizar una Pi cuyo contenido está en su propia partición

- «Actualizar mi instalación», la herramienta de caché, la comprobación de la tarjeta de la Pi y el Modo 17 leen la carpeta de contenido configurada en la Pi (por ejemplo /media/dmd) en lugar de suponer /opt/recalboxdmd/sd (error «no hay carpeta systems»).

## 2026-12-27 — Caja de herramientas 253153 (alpha): solo se envían los logos importados

- Tras importar una carpeta, un paquete compartido, tarjetas de texto o una copia de seguridad, solo se envían a la Pi los logos recién escritos (antes se comprobaba toda la lista uno por uno). «Reenviar a la Pi», en el menú Herramientas, sigue comprobándolo todo.

## 2026-12-27 — Firmware 4.60 (alpha): la contraseña Wi-Fi ya no se devuelve

- La página web de configuración ya no devuelve la contraseña Wi-Fi al navegador.
- Campo vacío con la misma red: la contraseña se conserva. Campo vacío con otra red: red abierta.

## 2026-12-27 — Caja de herramientas 253152 (alpha): un solo envío a la Pi a la vez

- Personalización: ya no pueden ejecutarse dos envíos a la vez; un envío pedido durante otro (por ejemplo, una segunda importación de carpeta) espera y luego arranca solo.
- El envío automático tras una importación muestra ahora su progreso y el botón «Detener el envío».
- Durante un envío, las comprobaciones y la carga de logos en segundo plano de la Pi quedan en pausa.

## 2026-12-27 — Raspberry Pi 4.26 (alpha): fallo al enviar logos

- El programa de la Pi podía fallar (SEGV) y reiniciarse al enviar muchos logos: corregido (caché de carpetas compartida sin protección entre peticiones simultáneas).
- La página de configuración Wi-Fi ya no devuelve la contraseña; si el campo queda vacío, se conserva la de la misma red.

## 2026-12-27 — Caja de herramientas 253151 (alpha)

- Mismo contenido que la 253149, con un número superior a la estable 253150.

## 2026-12-27 — Caja de herramientas 253149 (alpha): el firmware se graba desde la caja de herramientas

- Instalación ESP32: grabar el firmware por cable USB es el primer paso; después una pantalla pide meter la tarjeta microSD en el PC (el cable USB no transfiere ningún archivo).
- Firmware demasiado antiguo para Wi-Fi y aviso de actualización: el botón graba por USB en lugar de abrir el Web Installer.
- Pestaña Personalización: los avisos se apilan en lugar de sustituirse.

## 2026-12-27 — Caja de herramientas 253148 (alpha)

- Mismo contenido que la 253146, con un número superior a la estable 253147.

## 2026-12-27 — Caja de herramientas 253146 (alpha): logos invisibles tras un envío grande a la Pi

- Tras enviar muchos logos, la Pi rechazaba la petición de añadirlos a su índice (petición de más de 8 KB): los logos seguían invisibles en el DMD. La petición ahora se divide.

## 2026-12-27 — Caja de herramientas 253145 (alpha): logos ausentes del índice de la Pi

- Pestaña de personalización, destino Raspberry Pi: un aviso señala los logos que están en la Pi pero ausentes de su índice (el DMD muestra entonces la imagen por defecto), con « Completar el índice » por Wi-Fi o « Ejecutar el Modo 6 » en su tarjeta.
- El índice de la Pi se completa por paquetes: al enviar más de 5 000 juegos de una vez, los siguientes se ignoraban.

## 2026-12-27 — Caja de herramientas 253143 (alpha): envío de logos a la Raspberry Pi

- El botón del aviso que envía a la Pi ya solo manda los logos señalados del sistema en pantalla. Antes proponía todos los sistemas de golpe.
- El envío muestra su progreso y se puede detener. Un corte de red ya no hace perder todo el lote: el logo se reintenta y el avance se guarda por el camino.

## 2026-12-27 — Scripts lote 25 (alpha): más récords de arcade

- Scripts de Recalbox: R-Type, Airwolf, Sky Wolf, Slap Fight, Alcon y ESP Ra.De. vuelven a mostrar el récord leído de su archivo de puntuaciones (MAME y FBNeo).
- Vasara 2: las puntuaciones eran diez veces demasiado grandes; corregido.

## 2026-12-27 — Scripts lote 23 (alpha): mejores récords arcade

- Scripts Recalbox: muchos récords eran erróneos en el DMD, por ejemplo diez veces demasiado pequeños, o un número enorme en 1943. Están corregidos para los juegos MAME y FBNeo leídos desde su archivo de puntuaciones.
- Algunos juegos cuyo formato aún no se puede leer (R-Type, Airwolf, Slap Fight…) ya no muestran una puntuación sacada de ese archivo, en lugar de una errónea.
- Para obtenerlo: vuelva a ejecutar el **Modo 9** de la caja de herramientas.

## 2026-12-25 — Caja de herramientas 253142 (alpha): cambio de logo corregido

- Pestaña Personalización: el logo de sustitución que eliges sigue en pantalla y el botón de validar sigue disponible. Antes, una actualización de la lista podía borrarlo.
- Raspberry Pi: un cambio guardado en el PC pero ausente en la Pi se señala ahora, con un botón para enviar los que faltan.

## 2026-12-25 — Caja de herramientas 253140 (alpha): Modos 6 y 7 ejecutados solos

- Los Modos 6 (índice de juegos) y 7 (índice de sistemas) ya no se detienen con el error «FileNotFoundError» cuando se ejecutan directamente, por ejemplo con una tarjeta SD ya preparada.

## 2026-12-25 — Caja de herramientas 253138 (alpha): logotipos recuperados en algunos temas

- La conversión de un tema de Recalbox ya no pierde logotipos cuando el tema tiene muchísimos archivos (Myst-next-pixel, alekfull y Midnight 3.3, por ejemplo).
- Los logotipos de Myst-next-pixel y alekfull están completos, y se añade el tema Arcade de Nuno Costa. Estos logotipos ya están disponibles en la página Temas, incluso con la versión anterior.

## 2026-12-24 — Firmware 4.59, demonio Pi 4.24, caja de herramientas 253136 y scripts lote 21 (alpha): un DMD para una Recalbox 10 y una Recalbox 11

- Firmware y demonio Pi: el tema predeterminado de Recalbox no usa los mismos logotipos en la versión 10 y en la 11 («Favoritos», por ejemplo). El DMD muestra ahora los de la Recalbox activa y cambia solo al pasar de una a otra. Con una sola Recalbox, nada cambia.
- Para aprovecharlo: actualiza el DMD, vuelve a ejecutar el **Modo 9** (scripts lote 21) y después actualiza el tema predeterminado en la página Temas de la caja de herramientas.
- Firmware: la indexación al arrancar (cuando falta `systems_cache.dat`) ya no se limita a 1,5 s por consola. Ese límite, añadido en la 4.57, podía marcar como «lentas» consolas que no lo son. La protección contra los reinicios en bucle se mantiene.
- Caja de herramientas: **Actualizar mi instalación** completa una tarjeta SD, una carpeta o una Raspberry Pi existente sin borrar nada. Se pueden indicar varias carpetas de ROMs; la primera de la lista tiene prioridad.
- Caja de herramientas: **Modo 22** (añadir, actualizar o quitar una consola) y **Modo 23** (limpieza de las cachés), sin rehacer toda la tarjeta.
- Caja de herramientas: corrección, una descarga de tema detenida a medias ya no se marca como «al día». Se reanuda en el siguiente inicio.

## 2026-12-24 — Firmware 4.57 (alpha): corrección del bucle de reinicios en «Indexation…»

- Corrección: sin `systems_cache.dat` en la SD, el DMD recalcula el índice de consolas al arrancar. En carpetas grandes (mame, fbneo, dos…), ese recorrido no cedía el control con suficiente frecuencia y el perro guardián reiniciaba el DMD en bucle en «Indexation…» (después «SD ERROR»). Ahora cede el control en cada archivo y se limita a 1,5 s por consola (pasado ese tiempo, la consola se marca como «lenta»). El DMD termina de indexar y crea `systems_cache.dat`. Este defecto ya existía en versiones anteriores.
- Corrección: el contador de seguridad de los ajustes del panel (`panel_*`) se pone a cero en cuanto la pantalla ha dibujado su primera imagen. Un reinicio por otra causa ya no borra las líneas `panel_*` de `config.ini`.

## 2026-12-23 — Firmware 4.55 y demonio Pi 4.22 (alpha): códigos QR de primera configuración y ajustes del panel LED

- Primera configuración con código QR: en modo punto de acceso (`RecalBox-DMD-Config`), el DMD muestra un código QR Wi-Fi (escanéelo para conectarse) y, cuando un teléfono se conecta, un código QR de la página de ajustes (`http://192.168.4.1`) con un cartel «¡AHORA!» parpadeante. Con el Wi-Fi conectado y `first_boot=1`, muestra el QR de la dirección de su propia página. El brillo sube al menos al 70 % mientras se muestra un QR y luego se restablece. Sin portal cautivo.
- Guardar una red Wi-Fi desde la página del punto de acceso pone fin al modo de recuperación forzado (el DMD ya no vuelve al punto de acceso).
- Los comentarios de config.ini se escriben ahora en francés, inglés y español al guardar desde la página web (ESP32).
- Ajustes del panel LED (ESP32): para paneles cuya imagen sale estirada, mezclada o rayada aunque los colores sean correctos, nuevas líneas `panel_*` en config.ini (`panel_clkphase`, `panel_scan`, `panel_driver`, `panel_line_decoder`, `panel_i2s_mhz`) y `panel_test=1` para un patrón de prueba de 12 segundos al arrancar. Caso confirmado: paneles P2.5 64x32 antiguos corregidos solo con `panel_clkphase=1`; cambie un ajuste cada vez. Tras 3 arranques fallidos seguidos, el DMD vuelve al ajuste estándar.
- Raspberry Pi: las mismas pantallas de código QR (detección del teléfono con `iw`).

## 2026-12-20 — Scripts Recalbox lote 19 (alpha): fin de la falsa alerta «lote 18 disponible»

- Una Recalbox 11 recibe sus scripts con el Modo 9 desde la rama alpha, mientras que la página web de un DMD estable espera el lote estable: el aviso «lote 18 disponible (lote 17 instalado)» no podía desaparecer nunca. El número de lote alpha vuelve a estar por encima del estable (regla alpha > estable): 19. Ningún script cambia.
- Para actualizar: vuelve a ejecutar el **Modo 9** del kit de herramientas.

## 2026-12-19 — Firmware 4.52 y demonio Pi 4.20 (alpha): hasta 3 franjas horarias por widget

- Página «Planificación de widgets»: cada widget puede tener ahora hasta 3 franjas horarias, con días propios en cada una (botón «+ Añadir una franja», ✕ para quitar una). El widget se muestra si coincide alguna de las franjas. Las franjas anteriores no cambian.
- Una franja «todo el día» (inicio igual al fin, 7 días) sustituye a las demás franjas del widget.
- En config.ini, las franjas de un widget se separan con comas: `WIDGET_WIN_1=08:00-12:00/12345,18:00-22:00/67`.

## 2026-12-17 — Firmware 4.51 y demonio Pi 4.18 (alpha): aleatorio sin repeticiones, cielo del tiempo más visible

- Lista en modo aleatorio: cada GIF se muestra una vez antes de que alguno vuelva, incluso después de apagar el DMD. Cambiar de lista empieza un ciclo nuevo. Un GIF interrumpido (navegación, juego lanzado) cuenta como visto.
- Widgets con fondo de cielo: las nubes se ven mucho mejor, de día y de noche; la luna creciente es más grande y ahora también se ve con el cielo cubierto.

## 2026-12-17 — Firmware 4.49 y demonio Pi 4.16 (alpha): línea de estado de las alertas de logros en su sitio

- Página de Ajustes: la línea que indica si se ha visto EmulationStation está ahora bajo la casilla de alertas RetroAchievements, en «Arranque y modos» (estaba en «Pantalla»).

## 2026-12-17 — Firmware 4.48 y demonio Pi 4.14 (alpha): imagen que se quedaba tras «RecalBox conectada»

- Tras la pantalla «RecalBox conectada», la imagen de reserva se quedaba hasta volver a navegar. El DMD ahora vuelve a pedir su estado a la Recalbox y lo muestra.

## 2026-12-17 — Scripts Recalbox lote 17 (alpha): alertas de logros completas en el ESP32

- EmulationStation envía la imagen de su alerta justo antes de abrirse la ventana, y el ESP32 podía mostrar una alerta vacía o incompleta. La Recalbox guarda ahora una copia de esa imagen y la reenvía, completa, una vez abierta la ventana. No hay que ajustar nada.
- Para actualizar: vuelve a ejecutar el **Modo 9** de la caja de herramientas y reinicia la Recalbox. Probado con imágenes de alerta simuladas, aún no con un logro real.

## 2026-12-17 — Firmware 4.47 y demonio Pi 4.12 (alpha): RetroAchievements con alertas de EmulationStation

- Si la opción «logros con alertas de EmulationStation» está marcada pero EmulationStation nunca ha contactado con el DMD (ZeDMD WiFi sin configurar en la Recalbox), los logros se muestran ahora en texto en lugar de nada, y la página de Ajustes indica en qué caso estás. Tras reiniciar solo el DMD, reinicia también la Recalbox.
- Demonio Pi: ya no se pierde la imagen de alerta que EmulationStation envía justo antes de abrirse la alerta (podía aparecer vacía o incompleta). El ESP32 aún no tiene esta corrección.

## 2026-12-16 — Scripts Recalbox lote 16: los logros RetroAchievements vuelven al DMD

- **No aparecía ningún logro durante la partida** (ni como texto ni con las alertas de EmulationStation) cuando RetroArch no escribía ningún registro, que es el ajuste de origen de Recalbox. Ahora `dmd_achievement` activa él mismo ese registro, solo si los logros en partida están marcados en el DMD; el original se guarda en `retroarchcustom.cfg.dmdbak`. Se aplica a partir del siguiente lanzamiento de juego.
- Para actualizar: vuelve a ejecutar el **Modo 9** de la caja de herramientas y reinicia la Recalbox.

## 2026-12-16 — Toolkit 253132 (alpha): importar una carpeta de logos (wheels)

- **Reemplazo de logo, importación de una carpeta**: ahora se reconocen los archivos de wheels llamados `Nombre_de_la_rom_<huella>.png`, incluso sin paréntesis ni comas.
- Los archivos que no se pueden asignar automáticamente aparecen en una ventana nueva: vista previa, juegos propuestos y búsqueda limitada al sistema elegido. Los archivos sin ninguna propuesta se listan aparte. No se escribe nada antes de pulsar «Importar».

## 2026-12-14 — Toolkit 253131 (alpha): pantalla final de la instalación corregida

- Final de la instalación guiada: el botón «Terminar (copiar más tarde)» salía cortado; ahora caben los tres botones (textos largos en dos líneas) y el resumen pasa a dos columnas cuando falta altura.
- La mención «(omitido)» de los pasos saltados se muestra ahora también en inglés y en español, no solo en francés.

## 2026-12-13 — Firmware 4.46 y demonio Pi 4.11 (alpha): programación de widgets

- **Programación de widgets** (página Widgets): cada widget puede limitarse a ciertas horas y días de la semana.
- Página Widgets: botón «Programación de widgets» encima de «Restablecer duraciones», con una línea de explicación para cada uno.
- Firmware ESP32: un ajuste cambiado mientras se reproducen GIF (brillo con el botón, tema, idioma…) ya no se pierde al reiniciar.
- Firmware ESP32: cuando Recalbox deja de responder, el modo solo widgets y el reloj ya no se quedan bloqueados.

## 2026-12-09 — Toolkit 253129 (alpha): tarjetas con los colores del tema validadas

- Las tarjetas «nombre del juego» con los colores del tema activo pasan a ser una función validada (también están en la estable 253128). Ningún otro cambio; este número mantiene la alpha por encima de la estable.

## 2026-12-08 — Toolkit 253127 (alpha): recuento anónimo de los DMD antiguos

- Cuando la caja de herramientas encuentra en la red un DMD cuyo firmware todavía no se registra por sí mismo (firmware anterior a 4.33 / 4.42, demonio de Pi anterior a 3.97 / 4.08), envía en su lugar su versión y su rama, de forma anónima. No se envía nada si el DMD ya lo hace. Detalles y desactivación: [README](https://github.com/shan-aya/RecalBoxDMD/blob/main/README.es.md#-recuento-anónimo-de-los-dmd).

## 2026-12-08 — Demonio de Pi 4.08 (alpha): recuento anónimo de los DMD, vista previa del brillo

- La misma función que el firmware ESP32 4.42: la Raspberry Pi se registra de forma anónima (huella de la placa, versión, rama) en el primer arranque tras una actualización, y después como máximo una vez cada 30 días. Para desactivarlo: `anon_stats=0` en `config.ini`.
- Novedad: durante el ajuste del brillo (página Ajustes), el DMD reproduce la animación de arranque para juzgar el resultado; vuelve a la pantalla de configuración al guardar, al cambiar de página o tras 30 s sin movimiento.

## 2026-12-08 — Firmware 4.42 (alpha): recuento anónimo de los DMD, vista previa del brillo

- El DMD se registra de forma anónima (huella de la placa, versión, rama) en el primer arranque tras una actualización, y después como máximo una vez cada 30 días; nunca durante una partida y sin efecto en la pantalla. Para desactivarlo: `anon_stats=0` en `config.ini` (la página web lo conserva).
- Novedad: durante el ajuste del brillo (página Ajustes), el DMD reproduce la animación de arranque para juzgar el resultado; vuelve a la pantalla de configuración al guardar, al cambiar de página o tras 30 s sin movimiento.
- Corrección: el brillo guardado se aplica desde el arranque (antes, el DMD se quedaba en torno al 47 % hasta el primer ajuste).

## 2026-12-07 — Toolkit 253125 (alpha): tarjetas de texto con los colores de Recalbox, listas para seguir el tema

- **Tarjetas «nombre del juego»** escritas con los colores de Recalbox de su sistema, con una marca invisible que el firmware 4.40 / demonio Pi 4.06 usa para recolorearlas según el tema activo. Un firmware anterior las muestra tal cual.
- **Colores de los temas**: la instalación o conversión de temas, y el Modo 18, escriben un pequeño `_colors.txt` por tema en la tarjeta. Las tarjetas existentes solo cambian al regenerarlas (Modo 18).
- **Los temas ya instalados** en el DMD también reciben sus colores: al copiar a la tarjeta, en la tarjeta insertada en el PC al final del Modo 18, o por Wi-Fi en una Raspberry Pi.

## 2026-12-07 — Demonio Pi 4.06 (alpha): las tarjetas «nombre del juego» toman los colores del tema activo

- Mismo comportamiento que el firmware ESP32 4.40: las tarjetas de texto se colorean al mostrarlas según el tema activo de Recalbox.

## 2026-12-07 — Firmware 4.40 (alpha): las tarjetas «nombre del juego» toman los colores del tema activo

- **Tarjetas de texto** (el nombre del juego que se muestra cuando un juego no tiene logo): el DMD las colorea ahora al mostrarlas según el tema activo de Recalbox, y sigue un cambio de tema sin regenerar nada. `recalbox-next` usa el color de Recalbox de cada sistema; los demás temas, el color dominante de su logo de sistema (gris si ese logo es monocromo). Hacen falta tarjetas y colores de tema escritos por el toolkit 253125 o posterior; las tarjetas existentes y los logos reales se muestran como antes.

## 2026-12-07 — Demonio Pi 4.05 (alfa): config.ini creado con una cabecera explicativa

- **config.ini**: cuando el demonio crea él mismo el archivo (tarjeta nueva), empieza con una cabecera de comentarios (qué es el archivo, `#` = comentario, `1` activado / `0` desactivado, no usar `#` ni `;` dentro de un valor). El archivo semilla del primer arranque lleva la misma cabecera. Un archivo existente no se modifica; no cambia ninguna clave ni valor.

## 2026-12-07 — Toolkit 253124 (alfa): config.ini escrito con una cabecera explicativa en el Modo 1

- **Modo 1**: el `config.ini` preparado en la tarjeta SD empieza ahora con una cabecera de comentarios (qué es el archivo, `#` = comentario, `1` activado / `0` desactivado, no usar `#` ni `;` dentro de un valor). No cambia ninguna clave ni valor. Mismo texto que la página web del firmware 4.31 / 4.39 y que el archivo semilla del Pi.

## 2026-12-07 — Firmware 4.39 (alpha): config.ini legible a mano, y claves perdidas al guardar conservadas

- **config.ini comentado**: al guardar desde la página web ahora se escriben líneas de comentario (`#`) delante de cada grupo de ajustes, con una cabecera, la lista de temas de reloj y la tabla de números de widgets. No cambia ninguna clave ni valor; el archivo leído al arrancar es idéntico. Atención: un guardado web sustituye los comentarios añadidos a mano, y `#` / `;` siguen prohibidos dentro de un valor.
- **Claves conservadas**: el guardado web borraba `rgb_order` (orden de colores del panel) y el estado de las animaciones de arranque (`boot_anim_ver`, `boot_ver_<fiesta>`, `boot_anim_try*`). Ahora se reescriben, sin escrituras inútiles en el siguiente arranque.

## 2026-12-06 — Demonio Pi 4.04 (alpha): la página Ajustes ya no devuelve el DMD a la playlist tras guardar

- **Página Ajustes**: «Guardar» reanudaba el DMD 3 segundos después (salía del modo configuración y mostraba la playlist o «Recalbox conectada»). Ahora se queda en modo configuración como las demás páginas; se reanuda con «Reanudar DMD», al cerrar la página o tras 3 minutos sin actividad.

## 2026-12-06 — Firmware 4.38 (alpha): la página Ajustes ya no devuelve el DMD a la playlist tras guardar

- **Página Ajustes**: «Guardar» en la página Ajustes (inicio) reanudaba el DMD 3 segundos después: salía del modo configuración, mostraba «Recalbox conectada» y luego la playlist (incluso con la Recalbox en reposo). Ahora se queda en modo configuración como las demás páginas; se reanuda con «Reanudar DMD», al cerrar la página o tras 3 minutos sin actividad.

## 2026-12-05 — Toolkit 253123 (alpha): corrección de un error al abrir

- **Corrección**: al abrir, sobre todo en el primer arranque de la versión instalada, la pestaña Logs podía mostrar «RuntimeError: main thread is not in main loop» y el destino (ESP32 o Raspberry Pi) no se preseleccionaba. Las tareas en segundo plano esperan ahora a que la ventana esté lista.

## 2026-12-05 — Toolkit 252123 (alpha): solicitud de soporte más sencilla, privacidad reforzada, pestaña Diagnóstico reorganizada

- **Privacidad (actualización recomendada).** El envío al equipo desde la pestaña Diagnóstico ya no incluye la ciudad, las coordenadas, los eventos, el nombre Bluetooth, los nombres de redes Wi-Fi ni las credenciales de proxy que el DMD podía devolver. La exportación `.zip` local, que usted comparte, no cambia: revísela antes de enviarla.
- **Solicitud de soporte** (antes «Solicitud de ayuda»): nueva ventana con título, descripción y vista previa de lo que se envía. Basta con pulsar *Enviar*: el bot crea su publicación **pública** en el Discord del proyecto (su mensaje y sus versiones) y le envía el enlace por mensaje privado. El informe detallado solo lo ve el equipo y se borra cuando la publicación se resuelve.
- Se ha quitado el botón de detección de versiones: las versiones acompañan la solicitud.
- **Pestaña Diagnóstico**: un solo botón para iniciar / detener la medición (al detenerla el DMD retoma su pantalla, «Reanudar DMD» desaparece), botón «Detectar» más claro, «Mostrar informe» con botones HTML / TXT, «Copiar (bloc de notas)» y botón de soporte en color.
- **Corrección**: cerrar la caja de herramientas durante una medición Wi-Fi devuelve la pantalla al DMD.
- Se han quitado los «...» de los botones en toda la caja de herramientas.
- **Pruebas alfa**: el botón **Rellenar las pruebas ALFA** abre el plan de pruebas (ventana con los colores del tema).

## 2026-12-04 — Toolkit 244123 (alfa): logos recuperados tras un gamelist reescrito, control de la versión de Recalbox más fiable, diagnóstico de red

Mismo código que la versión estable 244122.

- **Logos encontrados por su nombre** en `media/wheels` cuando un gamelist ha perdido sus `<logo>` (Modos 1 y 18; solo candidato único, si no tarjeta de texto).
- **Control de la versión de Recalbox**: ya no propone «legacy» cuando `<image>` no es un logo; mensaje «gamelist reescrito»; recomendación fiable solo tras un scrape completo.
- **Ayuda para el scrape**: SELECT LOGO TYPE a partir de Recalbox 10.1; perfil mostrado como «11.x-10.1».
- **Informe de diagnóstico**: versión de Recalbox; contadores de envíos web abandonados (ESP32 4.29 / 4.37, Pi 3.91 / 4.03).
- **Alerta de actualización**: una publicación del demonio Pi ya no la oculta.

## 2026-12-04 — Demonio Pi 4.03 (alfa): ajustes y playlists mejor protegidos, diagnóstico de las páginas web

- **Ajustes (config.ini)**: el archivo se fuerza ahora en la tarjeta antes de sustituir el anterior (un corte de corriente justo después de un ajuste podía dejar un config.ini vacío). Si la escritura falla, el ajuste ya no se aplica en memoria (antes: el nuevo ajuste estaba activo mientras el archivo conservaba el anterior).
- **Borrar una carpeta o GIF** (página Medios, toolkit): las playlists afectadas se reescriben en un archivo temporal y luego se sustituyen; si la escritura falla, la playlist queda intacta (antes: podía quedar truncada).
- **Diagnóstico**: `/diag-data` cuenta los envíos de páginas abandonados (bloqueo, conexión perdida) con los tres últimos casos, como el firmware ESP32 4.29 / 4.37; el informe de diagnóstico del toolkit los mostrará en una próxima versión. Las páginas siguen comprimidas (gzip / brotli).
- Probado en una Raspberry Pi 3B: páginas comprimidas idénticas, envío bloqueado a propósito (contador + registro, páginas normales después), borrado de una carpeta de prueba, escritura de config.ini. No probado: un corte de corriente real.

## 2026-12-04 — Firmware 4.37 (alpha): páginas web que dejaban de responder, ajustes y playlists mejor protegidos

- **Páginas de configuración bloqueadas** (fondo azul, carga sin fin) con un Wi-Fi correcto: el DMD mantenía demasiado tiempo las conexiones de páginas ya enviadas y se quedaba sin memoria de red. Ahora las cierra limpiamente, acepta menos conexiones en espera cuando la memoria baja y libera un búfer de imagen de 8 KB mientras la página de configuración está abierta.
- **config.ini**: si faltaba memoria al guardar un ajuste (tema, idioma, región…), el archivo podía reescribirse casi vacío. La protección de la 4.23 evitaba perder el archivo, pero el ajuste no se guardaba. El contenido se reconstruye ahora sin copias intermedias; si falla, no se escribe nada y el ajuste se reintenta en el siguiente cambio.
- **Borrar una carpeta de GIF** (página Medios) ya no reinicia el DMD; sus líneas se quitan de las playlists y también de la caché interna de GIF (una carpeta recreada con el mismo nombre se vuelve a leer), y una playlist nunca queda truncada si la escritura falla. **Crear una playlist** con carpetas ya conocidas ya no puede reiniciar el DMD.
- **Diagnóstico**: `/diag-data` cuenta los envíos de páginas abandonados (bloqueo, conexión perdida, lectura de la tarjeta SD) con los tres últimos casos; el informe de diagnóstico del toolkit los mostrará en una próxima versión.

## 2026-11-30 — Toolkit 240120 (alpha): pestaña Avanzado rehecha, sin salto forzado a Logs, Raspberry Pi por Ethernet

Mismo código que la versión estable 240119.

- **Pestaña Avanzado rehecha.** Una página de inicio muestra todas las herramientas **por intención** (obtener contenido, preparar mis imágenes, cachés, Recalbox, mi DMD por Wi-Fi, Raspberry Pi), con **búsqueda** (palabra o número), **filtros** (Internet, Wi-Fi, tarjeta SD, carpeta de ROMs) y las herramientas usadas recientemente. Solo se muestran las herramientas de su dispositivo (ESP32 o Raspberry Pi). La imagen del tema se queda quieta al desplazar.
- **Una herramienta = una página**, con solo las herramientas del mismo grupo a la izquierda. Las que abrían una ventana aparte ahora funcionan **dentro de la página**: imagen de reserva (10, vistas previas en dos columnas), actualización del firmware (14), temas de citas (15), preparación e instalación de la Raspberry Pi (16, 17), animaciones de arranque (19).
- **Modos 3 y 18: control de la versión de Recalbox** sobre una muestra de juegos (como el Modo 1), con una alerta clara si el selector parece mal colocado.
- **Se acabó el salto forzado a Logs.** Lanzar una herramienta le deja en su página; durante el proceso solo son accesibles su página y Logs (cambiar de pestaña a mitad podía bloquear la aplicación); la pestaña **Logs parpadea** cuando llega una alerta o un error.
- **Raspberry Pi por Ethernet**: las herramientas de red encuentran la Pi por su dirección, cable o Wi-Fi; una Pi conectada de las dos formas se cuenta una sola vez; los mensajes hablan de «envío por la red».
- Inicio de la pestaña Instalación: la imagen del tema se ve entre los marcos.
- Probado: pruebas automáticas de la aplicación real (inicio, herramientas integradas, bloqueo de pestañas, Pi por Ethernet); en real con una Raspberry Pi por Ethernet: modos 14 (al día), 19 (animaciones ya al día) y 11 (600 GIF enviados, 600/600). Aún sin probar en una Recalbox 10 estable ni el Modo 1 completo en una Pi con esta versión.

## 2026-11-29 — Demonio Pi 4.02 (alfa): una Pi por Ethernet ya no está obligada a introducir una red Wi-Fi

- **Corregido (avisado por un usuario): Pi conectada por Ethernet, configuración web que exige un SSID + contraseña y no permite nada más.** Mientras el punto de acceso de configuración estaba activo, la página de inicio era siempre la página Wi-Fi, que se niega a continuar sin nombre de red. Ahora, cuando la ruta por defecto de la Pi pasa por una interfaz cableada, la página de inicio es el menú normal. La página Wi-Fi gana además un enlace **«¿Cable Ethernet conectado? Continuar sin Wi-Fi»**, y el aviso «Wi-Fi sin rellenar» de las páginas de configuración ya no aparece en Ethernet.
- **Probado** en una Raspberry Pi 3B: detección de la ruta cableada (simulada con una ruta de prueba sobre una interfaz `eth9` ficticia, retirada después) y página de inicio normal por Wi-Fi. **No probado**: el punto de acceso de configuración real con un cable real (cortaría el Wi-Fi de la Pi de prueba). El demonio del canal estable no cambia.

## 2026-11-29 — Caja de herramientas 238119 (alpha): instalación guiada del Modo 1, nueva página de inicio, copia a la tarjeta dentro del panel, hi-scores MAME por versión de núcleo

Mismo código que la compilación estable 238118.

- **Instalación guiada (Modo 1).** Una página de inicio («Sin Recalbox» / «Con una Recalbox», DMD ESP32 o Raspberry Pi, qué hace la instalación, qué necesita a mano) y un panel que hace todas las preguntas y muestra el avance paso a paso: carpeta de juegos, sistemas y versión de Recalbox, ajustes de la Pi, temas, citas, GIF propios y listas, tarjeta microSD. Los formularios aparecen dentro del panel (sin ventanas aparte), con los botones siempre visibles abajo.
- **Copia a la tarjeta microSD dentro del panel (ESP32).** Copiar reemplazando o conservando los archivos existentes, progreso, resultado; «Terminar» vuelve al inicio en lugar del antiguo formulario técnico. Ahora se ofrece la tarjeta que sirvió para una Raspberry Pi (se reformatea si hace falta).
- **GIF propios y listas dentro del panel**: añadir una carpeta del PC y luego listas (se propone el nombre de la carpeta marcada) con sus carpetas y las del pack de 600 GIF.
- «Tarjeta microSD» en todas partes (ESP32 y Pi). La Recalbox también se encuentra por las direcciones que anuncia el DMD (Recalbox renombrada).
- **Hi-scores de MAME por versión de núcleo** (Recalbox 10 y 11): los `.hi` van a `saves/mame/<versión>/hiscore`, sin sobrescribir nunca un `.hi` existente.
- Corregido: la lectura del registro del proceso que escribe la tarjeta de la Pi, que podía declarar un fallo mientras se escribía la tarjeta.
- Probado en real: los cuatro recorridos (con / sin Recalbox × ESP32 / Raspberry Pi) con una Recalbox 11, un NAS y una tarjeta desechable.

## 2026-11-28 — Caja de herramientas 218118 (pre-release alpha): hi-scores de MAME instalados en las carpetas correctas en Recalbox 10 y 11

- **Los hi-scores siguen la versión del núcleo MAME.** En Recalbox 11 los dos núcleos MAME guardan sus puntuaciones en `saves/mame/<versión>/hiscore` (`mame_old` = `mame0278`, `mame_latest` = `mame0287`), como dicta el parche MAME de Recalbox; Recalbox 10 usa `mame0NNN`. La caja de herramientas instala ahora los `.hi` en el núcleo de `recalbox.conf`, en las dos versiones de Recalbox 11 y en cualquier carpeta `mame0NNN` ya presente, sin sobrescribir nunca un `.hi` existente.
- **El paquete de hi-scores sigue el canal** de la Recalbox elegida (rama alpha para alpha, `main` como respaldo) en lugar de usar siempre `main`.
- Lado Recalbox (scripts de la rama alpha): el lector de hi-scores entiende los mismos nombres y, cuando los dos núcleos tienen el archivo, usa el escrito más recientemente.
- Incluye todo el build 218117. Número de build: 218118.
- **No probado** con una puntuación real escrita por cada núcleo MAME (la carpeta se deduce del código fuente de Recalbox y de un juego lanzado en una Recalbox 11 cuyas puntuaciones no habían cambiado).

## 2026-11-28 — Caja de herramientas 218117 (pre-release alfa): el registro de sesión ya no se borra al final del Modo 1

- **El registro de sesión sobrevive al Modo 1.** Se escribía en la carpeta de trabajo, cuya carpeta `logs/` borra el Modo 1 antes de la copia: el registro de la sesión en curso desaparecía y su escritura se detenía en ese momento. Ahora se escribe en `%LOCALAPPDATA%\RecalBoxDMD\logs` (se conservan los 20 últimos) y el botón «Abrir el archivo de registro» abre esa ubicación.
- Incluye todo el build 217117. Número de build: 218117.
- **No probado** en un Modo 1 real completo (solo una simulación de la limpieza, de la poda y las suites de pruebas existentes).

## 2026-11-28 — Caja de herramientas 217117 (pre-release alfa): correcciones del Modo 1 para el destino Raspberry Pi, logos conocidos conservados, enlace de descarga alfa correcto

- **Modo 1: la página de listas de GIF personalizados ahora se abre después del aviso «cómo proceder».** Cuando la descarga del pack de GIF se iniciaba durante las preguntas, bloqueaba las pestañas y te devolvía a Logs: la página de listas nunca aparecía. Esa descarga es ahora una tarea de fondo discreta: ya no bloquea las pestañas, no cambia a Logs ni te devuelve a la pestaña de partida. Los botones de la página de listas siguen respondiendo «procesamiento en curso» mientras dura la descarga (trabajan sobre la misma carpeta `gifs/`).
- **Modo 1: el registro está en «Todo» y los pasos largos dicen «espere, por favor».** El nivel por defecto «Alertas+Errores» daba la impresión de que no pasaba nada entre la escritura de los scripts y la de la tarjeta. El Modo 1 muestra ahora todo (tu nivel se restituye después, salvo que lo hayas cambiado) y cada paso largo (extracción de imágenes, conversión, caché, imágenes por defecto, logos de temas, escritura de la tarjeta de la Raspberry Pi) se anuncia en el registro y en la barra de progreso.
- **Modo 1: la ventana de citas se cierra sola tras una instalación correcta.** Se quedaba abierta y mostraba otra vez la misma lista, lo que parecía una pregunta nueva. Si la instalación falla, queda abierta para leer el mensaje.
- **Destino Raspberry Pi: ya no aparece el panel «Copiar a la tarjeta SD» una vez escrita la tarjeta.** El propio Modo 1 ya ha escrito la tarjeta y su contenido.
- **Modo 1: un logo conocido nunca se sustituye por una tarjeta de texto.** La salida anterior se guarda aparte hasta que termina la nueva extracción. Si el `gamelist.xml` de Recalbox ya no tiene logo para un juego (scrape parcial o degradado — caso real: 4 `<logo>` para 15 707 juegos de mame) pero la salida anterior tenía su logo real, se conserva ese logo en lugar de una tarjeta de texto. Un logo presente en el `gamelist.xml` siempre gana; las tarjetas de texto antiguas no se reutilizan como logos cuando la instantánea de la lista de juegos las marca.
- **El botón «Descargar la caja de herramientas del canal del DMD» abre la página correcta.** Para el canal alfa abre la última **pre-release** alfa de la caja de herramientas, y no la página genérica de releases, que podía mostrar primero una release estable.
- Incluye todo el contenido del build 214115. Número de build: 217117.
- **No probado en hardware:** la secuencia completa del Modo 1 en una Raspberry Pi con estos cambios; solo se ejecutaron pruebas sintéticas (memoria de logos, enlaces de canal) y las suites de pruebas existentes. El canal estable no cambia por ahora.

## 2026-11-28 — Demonio Pi 4.01 (alfa): el toolkit puede enviar la instantánea del Modo 1 por Wi-Fi

- **`/custom/games.json` ahora se puede escribir por Wi-Fi** (`/gg-put`, 16 MB como máximo, vacío rechazado; ninguna otra ruta nueva). El toolkit 214115 lo usa en su botón **«Recrear la instantánea»** (página de GIFs de juego): cuando falta en la Pi la instantánea del último Modo 1, el toolkit la reconstruye desde la carpeta ROMs de Recalbox y la envía, sin repetir el Modo 1.
- **Probado** en una Raspberry Pi 3B: escritura y lectura idénticas, una ruta no permitida se rechaza y el recorrido completo del botón (instantánea borrada, recreada, enviada, lista recargada). **No probado**: el rechazo de un archivo vacío en la Pi; el demonio del canal estable no cambia.

## 2026-11-28 — Caja de herramientas 214115 (pre-release alfa): GIFs de juego — recrear la instantánea del Modo 1 sin repetir el Modo 1

- **Error corregido (avisado por un tester): «instantánea del Modo 1 ausente» en la página de GIFs de juego, incluso tras repetir el Modo 1.** Cuando la copia del Modo 6 a la tarjeta tenía archivos fallidos (o pasaba por la reanudación), la lista de juegos (`custom/games.json`) nunca se escribía en la tarjeta. Ahora se escribe aunque algunos archivos hayan fallado.
- **Nuevo botón «Recrear la instantánea»** (página de GIFs de juego): reconstruye la lista a partir de los `gamelist.xml` de la carpeta ROMs de Recalbox, **sin repetir el Modo 1**. La carpeta ROMs siempre se pide (o se confirma). Se escribe en la tarjeta SD o se envía por Wi-Fi a la Pi (demonio Pi 4.01 o posterior). También se inicia **automáticamente, con un mensaje informativo**, cuando falta la instantánea. Las tarjetas de texto marcadas por un Modo 1 real no se pueden recuperar así.
- La vista «Todos» muestra la fecha del último Modo 1 y los botones de la página ahora siguen el tema.
- Número de versión: 214115. No probado: tarjeta con tarjetas de texto marcadas por un Modo 1 real; el canal estable no cambia.

## 2026-11-25 — Caja de herramientas 213115 (pre-release alfa): ventana Pruebas alfa, envío lento más claro

- **Ventana «Pruebas alfa» (solo el toolkit alfa): cuando el envío es lento, ahora se ve claramente.** Mientras se envía un resultado, los botones Enviar y Anular están desactivados, la prueba se marca con ⏳, un cronómetro muestra «Enviando… n s» y se rechaza un segundo clic en la misma prueba (sin dobles envíos). Si el envío falla, todo se libera y la prueba sigue pendiente.
- Número de versión: 213115; el mismo código se publica en el canal estable como 213114.

## 2026-11-25 — Caja de herramientas 212115 (pre-release alfa): la ventana Pruebas alfa muestra lo hecho y lo pendiente

- **Ventana «Pruebas alfa» (solo el toolkit alfa): ve lo que ya hizo y lo que queda.** Un icono por prueba (✅ ❌ 🟠 ➖ hecha, ⚪ por hacer, ⚠ hecha con versiones anteriores: rehacer), un contador («12/19 hechas»), un filtro (Todas / Por hacer / Hechas) y un botón **Anular mi resultado**. Reenviar el mismo resultado para las mismas versiones se rechaza; en Discord, un resultado reenviado actualiza la tarjeta anterior en lugar de añadir otra.
- La nota de detección indica ahora «Recalbox inaccesible (¿apagada?)» en lugar de «versión ilegible» cuando la Recalbox no responde en la red.
- Número de versión: 212115; el mismo código se publica en el canal estable como 212114.

## 2026-11-25 — Caja de herramientas 211115 (pre-release alfa): ventana Pruebas alfa con la vista previa integrada

- **Ventana «Pruebas alfa» (solo el toolkit alfa): la vista previa de lo que se enviará está ahora dentro de la ventana.** Las versiones se detectan al abrirla, ve el mensaje exacto (prueba, resultado, comentario, versiones detectadas) actualizarse mientras lo rellena, y **Enviar** vale como consentimiento: un clic y una ventana menos. El código de emparejamiento se introduce en la misma ventana y el resultado del envío se muestra allí.
- Número de versión: 211115; el mismo código se publica en el canal estable como 211114.

## 2026-11-25 — Caja de herramientas 210115 (pre-release alfa): ventana Pruebas alfa mejorada

- **Ventana «Pruebas alfa» (solo el toolkit alfa), mejorada:** ventana más ancha con títulos legibles, lista agrupada por zona (ESP32 / Raspberry Pi / Toolkit / General) con orden (zona, número, título), los botones de resultado ya no aparecen marcados al abrir (error corregido) y la ventana sigue abierta tras el envío para encadenar las pruebas.
- Número de versión: 210115; el mismo código se publica en el canal estable como 210114.

## 2026-11-25 — Caja de herramientas 209115 (pre-release alfa): el plan de pruebas alfa dentro del toolkit

- **Novedad — ventana «Pruebas alfa» (solo el toolkit alfa).** En la pestaña Diagnóstico, bloque Discord, el nuevo botón **Pruebas alfa…** abre el plan de pruebas alfa del servidor de Discord: pasos y resultado esperado en su idioma, y después OK / KO / parcial y un comentario (obligatorio si KO o parcial). El resultado se envía con las versiones que el toolkit detectó realmente, así que la prueba cuenta para «Listo para estable». Necesita su código de emparejamiento (`/dmdlink` en el servidor de Discord).
- Número de versión: 209115; el mismo código se publica en el canal estable como 209114.

## 2026-11-25 — Caja de herramientas 208115 (pre-release alfa): el tema por defecto sigue la Recalbox elegida

- **Corrección: el tema por defecto (recalbox-next) procede de la Recalbox que usted elige, y ya no de un ajuste único.** El Modo 1, la página Temas y el aviso de arranque «tema actualizado» leen la versión de cada Recalbox elegida y usan su juego de logotipos (Recalbox 10 u 11). Antes, una tarjeta destinada a una Recalbox 10 podía recibir el tema por defecto de la Recalbox 11 (logotipo de favoritos incorrecto) si había otra Recalbox guardada en los ajustes. Si dos Recalbox de versiones distintas comparten un DMD, el toolkit pregunta «Recalbox 10.x o Recalbox 11» y recuerda su elección.
- También: el botón «Gestión de los GIFs» sigue el idioma.
- Número de versión: 208115; el mismo código se publica en el canal estable como 208114.

## 2026-11-25 — Caja de herramientas 207115 (pre-release alfa): página Temas, envío a Discord, logotipos de temas por perfil de Recalbox

- **Novedad — bloque «Discord» de la pestaña Diagnóstico.** Dos botones: **Detección de versiones…** (pruebas alfa: las versiones que usa realmente — toolkit, firmware del DMD o demonio de la Pi, canal, scripts y versión de Recalbox — rellenan los formularios de prueba y prueban lo que se probó) y **Petición de ayuda…** (informe + registro serie analizados por el bot de soporte). Una vista previa muestra exactamente lo que sale de su PC; se eliminan las direcciones IP, las direcciones MAC y el nombre del Wi-Fi; no se envía nada sin su clic. Su código de emparejamiento se obtiene con `/dmdlink` en el servidor de Discord.
- **Nueva página «Temas» (pestaña Personalización, visible también en estable)**: sustituye los Modos 12 y 13 del menú Avanzado. Para el DMD de destino (tarjeta SD o Raspberry Pi) lista cada tema con su estado (en el DMD y la Recalbox, solo en uno de los dos, desactualizado, nunca convertido, destino ausente) y su tamaño, los instala o actualiza y permite **borrar un tema del DMD** (tras confirmar) para liberar espacio. Varias Recalbox para un mismo DMD se tratan en una sola operación, y el Modo 1 ofrece los mismos temas al preparar una tarjeta.
- **Paquete de logotipos de temas por perfil de Recalbox**: Recalbox 10 y Recalbox 11 (patron / alpha / 11.0 estable) tienen cada una sus logotipos para los temas que difieren.
- Un aviso (insignia ⚠ junto al selector de destino, parpadeante hasta que se lee) indica que un tema instalado en su Recalbox es más reciente que el del DMD.
- Correcciones: pestaña Avanzado localizada por su referencia y no por su posición (regresión en estable); el botón «Gestión de los GIFs» sigue ahora el idioma.
- Número de versión: 207115; el mismo código se publica en el canal estable como 207114.

## 2026-11-24 — Caja de herramientas 200112 (pre-release alfa): ayuda integrada actualizada

- **La ayuda integrada (pestaña Ayuda) describe ahora** los avisos de compatibilidad (insignia ⚠ en la barra del destino, cada aviso nombra su DMD y su Recalbox, problema seguido de su solución), las funciones atenuadas con la mención **[ALPHA]**, el **Modo 17** que pasa solo la partición de medios de la Raspberry Pi a UTF-8 (nombres de archivo con acentos) y el **Modo 1** que escribe la tabla de particiones al final en una tarjeta ya usada.
- Ningún cambio de comportamiento respecto a la versión 199112.
- Número de versión: 200112; el mismo código se publica en el canal estable como 200111.

## 2026-11-24 — Demonio Pi 4.00 (alfa): vista previa del orden de colores en el DMD

- **Vista previa del orden de colores**: en la sección *Pantalla* de la página Ajustes, al elegir un orden en el menú *Orden de colores* el DMD muestra ahora **R**, **G** y **B** en grande, cada una en su color tal como lo daría ese orden (rojo, verde, azul). Si una letra aparece con un color equivocado en su panel, ese orden no es el correcto. La vista previa dura 30 segundos como máximo y se detiene al elegir otro orden o cerrar la página; *Aplicar* funciona como antes (el servicio se reinicia). Mismo comportamiento que el firmware ESP32 4.36.
- **Probado**: las vistas previas se ejecutan en una Raspberry Pi 3B sin reiniciar el servicio. **Aún sin comprobar** en un panel cableado con otro orden de colores (prueba alfa T02).

## 2026-11-24 — Demonio Pi 3.99 (alfa): nombres de archivo con acentos, notas de versión y enlace de la caja de herramientas en las páginas web

- **Nombres de archivo con acentos**: la partición de medios de la Pi estaba montada en modo ASCII, por lo que los logos cuyo nombre contiene un acento o un espacio de no separación (por ejemplo algunos pinballs de vpinball) nunca se encontraban. Una **tarjeta nueva** (Modo 1) se monta ahora en UTF-8. En una **tarjeta existente** nada cambia por sí solo: la página Ajustes muestra un anuncio con un botón **OK** que inicia el cambio, y el **Modo 17** de la caja de herramientas lo hace automáticamente indicándolo en su registro (el DMD se apaga unos diez segundos; se hace copia de `/etc/fstab`, no se modifica ni borra ningún archivo). La Pi anuncia `utf8_names` a la caja de herramientas, que entonces envía los nombres con acentos.
- **Páginas web (desde la 3.97)**: cada aviso de actualización abre su propia entrada de notas de versión, el enlace de la caja de herramientas apunta a la versión exacta y el aviso nombra la Recalbox activa.
- **Probado**: primer arranque de una tarjeta nueva preparada con el Modo 1 (partición de medios en UTF-8, logos con acentos enviados y leídos de vuelta), la página Ajustes en un navegador (anuncio, OK, cambio realizado). **No probado**: la ventana del Modo 17 en sí (solo su código con una respuesta simulada), una actualización OTA real a esta versión. Requiere una caja de herramientas más reciente que la 198112 para el Modo 17 y las correcciones de escritura de tarjeta del Modo 1.

## 2026-11-24 — Firmware 4.36 (alfa): vista previa del orden de colores en el DMD, notas de versión precisas en las páginas web

- **Vista previa del orden de colores**: en la sección *Pantalla* de la página Ajustes, al elegir un orden en el menú *Orden de colores* el DMD muestra ahora las letras **R**, **G** y **B** en grande, cada una en su color tal como lo daría ese orden (rojo, verde, azul). Si una letra aparece con un color equivocado en su panel, ese orden no es el correcto. La vista previa dura 30 segundos como máximo y se detiene al elegir otro orden o cerrar la página; *Aplicar y reiniciar* funciona como antes.
- **También incluido (versiones 4.34 / 4.35, nunca publicadas)**: cada aviso de actualización abre su propia entrada de notas de versión, el enlace de la caja de herramientas apunta a la versión exacta y el aviso de los scripts nombra la Recalbox afectada.

## 2026-11-24 — Caja de herramientas 199112 (pre-release alfa): cambio automático a nombres con acentos en la Raspberry Pi, escritura de tarjeta más segura

- **El Modo 17 pasa solo la partición de medios de la Pi a UTF-8**: cuando está montada en modo ASCII, la instalación la pasa a UTF-8 y lo indica en su registro (el DMD se apaga unos diez segundos; se hace copia de `/etc/fstab`, no se modifica ni borra ningún archivo). El éxito solo se anuncia tras releer el estado: se acabó el falso éxito.
- **Escritura de una tarjeta Raspberry Pi con el Modo 1 en una tarjeta ya usada**: la tabla de particiones se escribe ahora **al final**. Antes, Windows montaba los volúmenes de la tarjeta durante la escritura en bruto y la escritura fallaba (« Bad file descriptor », « verificación de bootfs fallida »). Los volúmenes que Windows vuelve a montar se bloquean, y una partición de medios que elija conservar no se toca.
- **Nombres de archivo con acentos** (desde la 198112): se envían a una Pi cuyo demonio anuncia el soporte de UTF-8.
- **Importante**: el demonio de la Pi correspondiente (3.99, alfa) **aún no está publicado**; hasta entonces el Modo 17 no cambia nada en una Pi con el demonio actual. **No probado**: la ventana del Modo 17 en sí, el aviso de actualización 3.98, conservar la partición de medios en una tarjeta cuya partición del sistema se ha ampliado, una actualización OTA real.
- Número de versión: esta alfa es la **199112**; el mismo código se publicará como versión estable (199111).

## 2026-11-23 — Caja de herramientas 198112 (pre-release alfa): botón [ALPHA] pulsable, nombres de archivo con acentos para la Raspberry Pi (lado caja de herramientas)

- **Página Gestión de GIFs**: el botón atenuado **[ALPHA]** pasa a ser un botón normal. Púlselo para saber por qué la función no está disponible en su destino (requiere un firmware alfa); ya no hay texto rojo permanente, que quedaba cortado en la barra.
- **Nombres de archivo con acentos en la Raspberry Pi (lado caja de herramientas)**: la partición de medios de la Pi está montada en modo ASCII, por lo que los logos cuyo nombre contiene un acento o un espacio de no separación (por ejemplo algunos pinballs de vpinball) no se mostraban. La caja de herramientas ahora envía esos nombres a una Pi cuyo demonio anuncia el soporte de UTF-8, y el **Modo 17 propone** (nunca por defecto) pasar la partición de medios de la Pi a UTF-8 (el DMD se apaga unos diez segundos; se hace copia de `/etc/fstab`, no se modifica ni borra ningún archivo).
- **Importante**: el demonio de la Pi correspondiente **aún no está publicado** (una próxima pre-release alfa). Hasta entonces la caja de herramientas no cambia nada para una Pi con el demonio actual: el Modo 17 no propone nada y los nombres siguen en ASCII. Verificado en una Pi de banco con el nuevo demonio; **no probado**: una tarjeta nueva preparada con el Modo 16, la pregunta del Modo 17 en la ventana real, tarjetas exFAT, una actualización OTA real.
- Número de versión: esta alfa es la **198112**; el mismo código se publicará más adelante como versión estable con un número inferior.

## 2026-11-23 — Caja de herramientas 197112 (pre-release alfa): avisos de compatibilidad más inteligentes, un solo código para estable y alfa

- **Los avisos indican su destino**: con varios DMD o varias Recalbox, cada aviso dice de qué DMD (ESP32 / Pi, IP) y de qué Recalbox trata. Cada problema va seguido de su línea **→ Solución** y de su botón.
- **Discreto por defecto**: ya no hay ventana al arrancar. Aparece una insignia **⚠ n** en la barra del destino solo cuando existe una incompatibilidad real; un clic abre el detalle.
- **La compatibilidad sigue la versión mayor de la Recalbox** (10 = línea estable, 11 = línea alfa), no las palabras «patron / alpha». Los avisos de actualización comparan cada DMD con la versión publicada de **su propio canal**.
- **Los datos siguen al destino**: el Modo 9 lee la versión de la Recalbox por SSH antes de instalar, toma los scripts de la rama del canal **de esa Recalbox** y avisa antes de cualquier retroceso; el Modo 1 copia las imágenes y el paquete de páginas web del canal **del DMD elegido**.
- **Las funciones que su DMD no puede ejecutar aparecen atenuadas** con el motivo y la mención **[ALPHA]** (página Gestión de GIFs, listas de reproducción por Wi-Fi de un Pi); la capacidad se sondea en el aparato, no se deduce de un número de versión.
- **Madurez por función**: la pestaña *Personalización* es visible en las versiones alfa y está oculta en las estables (desaparece la antigua casilla «experimental»).
- **Correcciones**: los scripts del Modo 9 se tomaban siempre de la rama estable; el Modo 14 ofrecía a un Pi la versión del firmware ESP32; a un Raspberry Pi al día se le podía decir que estaba desactualizado; a una Recalbox estable se le decía que sus scripts iban retrasados (10 frente a 11); un usuario sin DMD en la red veía una insignia de aviso permanente.
- **Un enlace «Notas de versión» por componente** (caja de herramientas, firmware, demonio Pi, scripts): cada uno abre su propia entrada de este registro.
- **Numeración**: el mismo código se publica dos veces, **197112** (alfa, esta pre-release) y **197111** (estable); una versión alfa mantiene siempre un número superior al estable.
- Verificado con 1 258 comprobaciones automáticas y un banco real (ESP32 estable, Raspberry Pi alfa, Recalbox 10.1.1 y 11.0-patron-3.2).

## 2026-11-22 — Firmware 4.33 (alpha): un cambio de Wi-Fi reinicia la descarga de las páginas

- **Ajustes Wi-Fi**: guardar un nuevo ajuste Wi-Fi (página Red o página de bienvenida en modo punto de acceso) pone a cero el contador diario de intentos de descarga de las páginas web (2 intentos por día). Una descarga que había fallado por un Wi-Fi erróneo ya no queda bloqueada hasta el día siguiente al corregir la red. Nada más cambia.

## 2026-11-22 — Firmware 4.32 (alpha): instalación del paquete de páginas más fiable

- **Actualización Wi-Fi y paquete de páginas**: un corte breve de la red mientras el DMD descarga sus páginas web (conexión perdida a mitad de la transferencia, fallo del handshake TLS, error del servidor, bytes alterados) ya no interrumpe la sesión: el archivo, el índice del paquete y el manifiesto se piden de nuevo hasta 3 veces (pausa de 2 s y luego 4 s) en lugar de esperar al siguiente arranque. Un paquete no publicado (404) o un manifiesto inválido siguen fallando de inmediato.
- Medido en una red sana: 15 descargas aisladas de 15 y 6 actualizaciones completas de 6 — esta corrección no cambia nada cuando la red va bien; solo ayuda con microcortes. Nada más cambia.

## 2026-11-22 — Demonio Pi 3.96 (alpha): cada canal ve solo sus releases

- **Botón de actualización / `dmd_update.py`**: una Pi en el canal alfa solo considera las pre-releases alfa, y una Pi estable solo las releases normales, sea cual sea el número. Antes, una Pi alfa podía elegir una release estable de número mayor y cambiar de canal sin avisar.
- El botón *Cambiar al canal…* de la página Ajustes sigue funcionando en ambos sentidos. Nada más cambia.

## 2026-11-22 — Caja de herramientas 177102 (pre-release alfa): formateo FAT32, cada canal ve solo sus releases

- **Ventana Tarjeta SD (Modo 1)**: nuevo botón **Formatear en FAT32** para tarjetas de cualquier tamaño (proceso de administrador, salvaguardas: solo unidades extraíbles, nunca el disco del sistema, doble confirmación).
- **Cada canal ve solo sus releases**: el aviso de actualización de la caja de herramientas alfa solo considera las pre-releases (nunca una release estable, aunque tenga un número mayor), y la carga útil de la Raspberry Pi que instala sigue el canal de la versión (alfa = pre-releases, estable = releases normales).
- Regla de numeración: una versión alfa siempre lleva un número superior al último estable (esta: 177102 > 176102).

## 2026-11-21 — Firmware 4.31 y demonio Pi 3.95 (alpha): página Ajustes armonizada, config.ini más seguro

- **Página Ajustes** (ESP32 y Raspberry Pi, la misma página): los cuadros *Canal del firmware* y *Orden de colores* tienen ahora el mismo aspecto que las demás secciones; **Orden de colores** está sobre *Brillo*; una nueva sección **Arranque y modos** agrupa *Arranque silencioso*, *Modo Pinball* y *Alertas de RetroAchievements*; los botones *Cambiar al canal*, *Aplicar y reiniciar* y *Configurar* tienen el mismo tamaño y están alineados.
- **`config.ini` más seguro** (firmware del DMD): el archivo de ajustes está protegido contra el borrado por una escritura fallida (Wi-Fi perdido, DMD atascado en modo AP), con copia de seguridad (`config.bak`) y restauración automática al arrancar si falta o está truncado.
- **Banner de actualización**: la información «nueva versión» en caché se guarda ahora por canal: cambiar de canal ya no muestra la versión del otro canal.
- Nada más cambia (pequeña versión de corrección sobre la base alpha 4.29 / 3.94).

## 2026-11-18 — ALPHA — Firmware 4.29, demonio Pi 3.94, caja de herramientas 164100: GIFs del juego y personalización de logos

- **Orden de colores del panel** (firmware 4.29, demonio Pi 3.94): algunos paneles tienen los canales R/G/B intercambiados (el rojo se ve azul o verde). La página Ajustes ofrece ahora **Orden de colores del panel** con seis órdenes (RGB, RBG, GRB, GBR, BRG, BGR); el DMD se reinicia para aplicarlo. Elija el orden que muestra los colores correctos (el título de arranque muestra letras roja / azul / verde). Por defecto RGB = comportamiento sin cambios.
- **Canales estable / alfa** (firmware 4.28, demonio Pi 3.93, caja de herramientas 164100): el canal queda fijado por la compilación — el título en el panel muestra `ALPHA v4.28` (en rojo) o `STABLE v4.28`, y las alertas de actualización solo afectan a su canal. La página Ajustes permite **cambiar de canal** (descarga e instala el firmware / el demonio del otro canal y reinicia); la caja de herramientas lee el canal del DMD, avisa si difiere del suyo y ofrece la descarga correcta. Esta versión alfa es para probadores de la Recalbox alfa.
- **GIFs del juego en partida** (firmware 4.21 a 4.27, demonio Pi 3.83 a 3.90): nueva opción «GIFs del juego en partida» (página web *Basic*, desactivada por defecto). Tras las demás pantallas, el DMD reproduce de 1 a 5 GIFs del juego en curso y vuelve al logo; en el reposo demo de los juegos, 1 GIF por pasada sin ajustes. Solo se reproducen las coincidencias seguras (palabras enteras del título), carpeta dedicada `/gifs_jeux` (exclusiva si contiene un GIF, vacía = modo auto), modo mixto opcional y exclusiones por juego. **Vuelve a ejecutar una vez el Modo 9** de la caja de herramientas (scripts Recalbox).
- **Lote de scripts de Recalbox n.º 11** (instálalo con el Modo 9 de la caja de herramientas y reinicia la Recalbox): necesario para los GIFs del juego. `dmd_score` v55 añade el panel «gifs» a la rotación (comando `CMD=gamegif`: 1 a 5 GIFs en partida, 1 en demo, nunca al navegar) y espera el final de la reproducción anunciado por el DMD (`GGDONE`); `dmd_game_info` aporta el título del juego, `dmd_udp_resync` lee los mensajes más largos del DMD (256 -> 1024 bytes) y `dmd_rbwidgets` admite nombres y condiciones de recompensas más largos (23 / 62 caracteres). Sin este lote el DMD sigue funcionando pero la Recalbox no activa los GIFs del juego.
- **Personalización de logos** (caja de herramientas 164100, pestaña *Personalización*): sustituye el logo de cualquier juego — imagen, GIF animado (o un solo fotograma) o tarjeta de texto con el nombre del juego — en la tarjeta SD o en la Raspberry Pi por Wi-Fi. Selección múltiple (una tarjeta de texto o un «Cancelar» para todo un grupo), cancelación a la versión anterior y luego al logo original, *Herramientas › Restaurar mis logos* tras un nuevo scrape o el Modo 1, copia y restauración completas en zip.
- **Destino ESP32 / Raspberry Pi** (caja de herramientas): una pastilla de color en la fila de pestañas indica el dispositivo elegido, preseleccionado automáticamente (una tarjeta insertada tiene prioridad, si no una Pi accesible en la red), con confirmación si cambias en contra de lo conectado; los modos que no corresponden al dispositivo quedan atenuados; el Modo 1 pide el dispositivo al pulsar INICIAR; la ayuda de los modos sigue el destino.
- **Pestaña Playlist**: escritura directa en la tarjeta del ESP32 o de la Pi; **por Wi-Fi para una Pi sin tarjeta** (demonio Pi 3.92: `/playlist-get`, `/playlist-write`, `/delete-files`), listas de temporada incluidas. Desaparece el botón «Enviar a la Pi» y se oculta la carpeta técnica `_boot`.
- **Firmware 4.27**: protección contra un `config.ini` reescrito demasiado corto (una vez se perdieron todos los ajustes tras un prepare-upload).
- **Demonio Pi 3.92**: los GIFs del juego del firmware (3.83 a 3.90), `GET /logos-list` (3.91) y las rutas de playlist anteriores (3.92).
- **Correcciones de la caja de herramientas (164100)**: tras una copia Wi-Fi directa a la Pi, una confirmación clara de éxito (ya no aparece el panel de copia a la SD para una tarjeta que no está en el PC; los nombres rechazados por el demonio se omiten en lugar de informar de una copia incompleta). Los Modos 12 y 13 ya no sobrescriben el tema Recalbox por defecto (al día con la Recalbox alpha) con una conversión antigua del hub público, y los archivos obsoletos se eliminan al volver a descargar un tema. El conjunto por defecto `_defaults` sigue los logos integrados de la Recalbox alpha, y la comprobación interna de temas también lo compara.

## 2026-11-15 — Firmware 4.20, demonio Pi 3.82, caja de herramientas 15994: varios DMD en una misma Recalbox

- **Varios DMD en una misma Recalbox** (scripts Recalbox versión 10): todo DMD que se anuncia a una Recalbox es alimentado por sus scripts (marquesina, marcadores, logros, widgets), en lugar de solo el último en llegar — un ESP32 y una Raspberry Pi siguen ahora la misma Recalbox a la vez, incluso con una sola dirección. La elección sigue en la página web de cada DMD; 2 Recalbox + 2 DMD siguen siendo posibles. **Vuelve a ejecutar el Modo 9** para instalar los scripts.
- **Widget Líquido**: un objeto flota en la cubeta — pato (cera), Benchy (almíbar), balón de playa (miel), Poké Ball (mercurio), tiburón (agua y aceite). Flotación propia de cada líquido, rumbo con inercia, balanceo. Ajuste «Objeto flotante» en la página Widgets («ninguno» = como antes); los sprites están en la tarjeta SD y se descargan al actualizar. ESP32 y Pi.
- **Widget Recompensas de Recalbox**: un texto demasiado largo va y vuelve durante toda la página (nunca se corta a mitad de desplazamiento). **Relojes**: ya no anuncian el nombre del tema.
- **Widgets sin datos**: la pantalla informativa dura 3 segundos en lugar de la duración programada del widget.
- **Actualización por Wi-Fi más fiable (firmware 4.19)**: un archivo perdido al escribirse en la tarjeta SD se vuelve a pedir hasta 3 veces (0 fallos en 61 descargas, frente a cerca del 20 % antes).
- **Demonio Pi 3.82**: los mismos widgets y relojes que el firmware 4.20 (objetos flotantes, ida y vuelta, pantalla de 3 s); también reproduce animaciones `.raw565pack` al navegar y expone una ruta de solo lectura `GET /games-snapshot`.
- **Caja de herramientas 15994**: la pestaña **Diagnóstico** se rediseña (tarjetas de señal / latencia / pérdida, dos curvas legibles, historial en color); la ayuda integrada describe ahora las siete pestañas; el **Modo 1** copia también los sprites de los objetos flotantes a la tarjeta SD.

## 2026-11-08 — Firmware 4.16, demonio Pi 3.80, caja de herramientas 15093: widget Marcadores, flash liberada

- **Widget Marcadores (ESP32 4.16 y Pi 3.80)**: los partidos **en directo** (marcador, minuto), **próximos** (el balón, el disco… gira en el centro) y **terminados** se alternan en pantalla, para **fútbol, baloncesto, hockey, fútbol americano, béisbol y rugby**. Hasta **3 competiciones** y **4 equipos favoritos** (página web «Marcadores»), siglas habituales (OM, PSG, OL…), fondo de campo propio de cada deporte, sin cuenta ni clave. Una pantalla «sin datos» sustituye a la pantalla negra cuando un widget depende de un dato no disponible.
- **Relojes: de 15 temas a 9** (Tetris, Pac-Man, Invaders, Pong, Neón en 4 estilos, Plasma, Vida, Estrellas, Lluvia). Tus ajustes se migran automáticamente al tema más parecido.
- **Flash liberada (firmware 4.16)**: las 12 imágenes de fondo de los widgets y las páginas de la interfaz web están ahora en la **tarjeta SD**. La actualización por Wi-Fi las descarga sola (por HTTPS, verificadas con SHA-256); si falta una página, el DMD muestra una página de emergencia con un enlace «Reintentar». La tarjeta SD sigue siendo imprescindible, como antes.
- **Página Widgets**: un 2.º guardado en la misma pestaña ya no restablece los ajustes anteriores (el reloj se reactivaba).
- **Caja de herramientas 15093**: el **Modo 1** copia también a la tarjeta SD las imágenes de fondo y el paquete de páginas del firmware ≥ 4.05.

## 2026-11-07 — Firmware 4.03, demonio Pi 3.79, caja de herramientas 14992: quiz con disposición fija

- **Quiz (QCM) en ESP32 4.03 y Pi 3.79**: la barra de cuenta atrás (2 px) ya no se mueve sea cual sea la longitud de la pregunta; la **pregunta se muestra en dorado** (más fácil de leer), centrada encima; las **respuestas** se centran debajo y pasan a **2 líneas** si hace falta, incluso bajo una pregunta de 3 líneas (antes se cortaban); el dígito de la cuenta atrás está alineado con la barra.
- **Caja de herramientas 14992**: una pregunta de quiz con una respuesta que se cortaría (más de 2 líneas) se elimina al instalar, como una pregunta de más de 3 líneas. El bot de Discord la rechaza al enviarla.

## 2026-11-06 — Firmware 4.02, demonio Pi 3.78, caja de herramientas 14891: temas de citas de la comunidad

- **Modo 15 de la caja de herramientas**: una sola ventana para los temas **oficiales** y los **propuestos por la comunidad de Discord** (validados por el equipo, publicados en GitHub), con su **número de entradas** y su **autor**; tarjeta SD o **Wi-Fi** (Pi, ESP32 un tema cada vez). El ESP32 se pausa durante el envío y se reanuda.
- **Quiz**: una pregunta de más de **3 líneas de pantalla** no puede mostrarse como QCM; la caja de herramientas elimina esas líneas al instalar en lugar de rechazar el tema.
- **Página web del DMD (ESP32 4.02 y Pi 3.78)**: la lista de temas de citas indica el número de entradas y el autor de los temas de la comunidad («por Apodo»).

## 2026-11-02 (2) — Caja de herramientas 14790: marca de agua invisible «DGC»

**Caja de herramientas del PC build 14790** (firmware 4.01 y demonio Pi 3.77 sin cambios)
- **Marca de agua invisible «DGC»** en las imágenes `.raw565` y `.raw565pack` que escribe la caja de herramientas (logos, tarjetas de texto, logos de temas): una marca imperceptible (bit menos significativo del verde de algunos píxeles claros, ±4/255, nunca un píxel negro) que permite saber que un archivo procede de nuestras herramientas. El servidor de Discord reacciona a ella. Es un indicio, no una prueba: la marca desaparece si el archivo se recolorea o se vuelve a codificar. Ningún cambio visible, el tamaño de los archivos es idéntico.

## 2026-11-02 — Caja de herramientas 14789: enlace al Discord

**Caja de herramientas del PC build 14789** (firmware 4.01 y demonio Pi 3.77 sin cambios)
- **Servidor de Discord de ayuda** (francés / inglés): aparece un enlace «Unirse al Discord» al pie de la ventana, junto al enlace del café (https://discord.gg/CYAyGJSvp4). Reúne soporte, intercambio de GIF y logos, ideas con su estado y anuncios de versiones.

## 2026-11-01 — Playlists de temporada · pestaña Diagnóstico: firmware v4.01, demonio Pi v3.77, toolkit build 14689

**Firmware v4.01 · Demonio Raspberry Pi v3.77 · Toolkit PC build 14689**
- **Nuevo: playlists de temporada.** Programa una playlist en un período que se repite cada año: una fiesta del calendario (Halloween, Navidad, Año Nuevo, San Valentín, Pascua — calculada) o fechas libres. **Exclusiva** (sustituye a la playlist por defecto) o **mixta** (se añade a ella). Dos períodos exclusivos que se solapan se **rechazan**; con un período mixto es un aviso. Hasta 8 períodos, guardados en `/playlists/seasons.ini`.
- **Dónde configurarlas:** sección «Playlists de temporada» de la página web *Playlist* del DMD, y botón **Playlists de temporada…** de la pestaña Playlist del toolkit (guardar en la tarjeta SD, enviar por Wi-Fi, leer desde el DMD) — para el ESP32 **y** la Pi.
- **Comportamiento:** el ESP32 elige la playlist al arrancar y, al cambiar de día, se reinicia una sola vez si cambia la elección; la Pi cambia de playlist **sin reiniciar**. Una playlist de temporada ausente de la tarjeta se ignora (vuelta a la playlist por defecto).
- **Corrección (firmware, presente antes de la v4.01): la fecha no se conservaba tras «Guardar y reiniciar».** Guardar desde las páginas web borraba la última fecha conocida de `config.ini`; el siguiente arranque no tenía fecha antes de sincronizar la hora y la **animación de arranque de temporada** se ignoraba. Corregido.
- **Recordatorio — pestaña «Diagnóstico» del toolkit** (build 14588): medidas Wi-Fi idénticas a la página web del DMD, monitor serie USB, informe de soporte con análisis automático; véase [Diagnóstico Wi-Fi / Recalbox](https://github.com/shan-aya/RecalBoxDMD/blob/main/README.es.md#-diagnóstico-wi-fi--recalbox).

## 2026-11-01 — Lote de scripts de Recalbox n.º 9: el DMD ya no se queda en el juego tras el botón de encendido de la Pi 5

**Lote de scripts de Recalbox n.º 9** (sin cambios de firmware, demonio de Pi ni caja de herramientas)
- **Corrección (Recalbox 11 en Raspberry Pi 5):** pulsar el botón de encendido de la Pi 5 durante un juego sale del juego, pero Recalbox termina entonces todos los procesos lanzados por EmulationStation, incluido el script que alimenta el DMD. El DMD se quedaba en el logo del juego y dejaba de seguir la lista de juegos (solo se recuperaba al reiniciar EmulationStation). Ahora el script se separa de EmulationStation, se reconecta solo y devuelve el DMD a la navegación (`ingame 0` y luego `default`) si alguna vez tiene que detenerse. Probado en una Recalbox RGB Dual 2 (Recalbox 11.0-patron-1.7) con una pulsación corta; una pulsación larga apaga la máquina (comportamiento normal de Recalbox). Aún no probado en arranque en frío ni en Recalbox 10.x.
- **Para aplicarlo:** reinstala los scripts desde la caja de herramientas (Modo 9 o el botón de instalación) y luego **reinicia la Recalbox**: el script anterior sigue activo hasta entonces.

## 2026-10-31 — Firmware v4.00: corrección de un desbordamiento de memoria del tema de reloj Lava · pestaña y script «Diagnóstico»

**Firmware v4.00 · Demonio Raspberry Pi v3.76 · Caja de herramientas del PC build 14588 · Lote de scripts de Recalbox n.º 8**
- **Corrección (firmware, presente desde la v3.82): desbordamiento de memoria del tema de reloj Lava.** Mientras el reloj Lava estaba en pantalla, el DMD escribía 240 bytes más allá de uno de sus búferes de trabajo y sobrescribía variables vecinas (estado de la actualización, estado de recuperación Wi-Fi…). Síntomas vistos en un DMD real: reinicios (watchdog) entre unos segundos y unos minutos después de aparecer el reloj, una cuenta atrás «WiFi Recovery» dibujada sobre un GIF sin motivo, y probablemente una actualización que volvía a la versión anterior. Reproducido en 3.99 y desaparecido en 4.00. **Hasta que actualices: desmarca el tema Lava en la página Reloj.**
- **Nuevo: script de Recalbox «DMD Diagnostic»** (lote de scripts n.º 8). Inicia la pantalla de diagnóstico Wi-Fi / Recalbox en el DMD (señal, latencia y pérdidas hacia esa Recalbox) y la detiene al volver a ejecutarlo, o sola a los 5 minutos. ESP32 (firmware 4.00) y Raspberry Pi (demonio 3.76; en la Pi, cualquier instrucción de pantalla de la Recalbox también termina el diagnóstico). El demonio 3.76 solo añade este comando.
- **Nuevo: pestaña «Diagnóstico» en la caja de herramientas.** Mediciones Wi-Fi idénticas a la página web de diagnóstico del DMD (ESP32 y Pi), monitor serie USB (abrir el puerto no reinicia la placa), seguimiento Wi-Fi de eventos para un DMD sin cable (reinicios y su causa, pérdidas de enlace, desconexiones Wi-Fi) e informe exportable: un **.zip** con un informe HTML que empieza por lo que requiere atención, una versión de texto, el registro serie, las mediciones y la configuración del DMD (contraseñas ocultas).

## 2026-10-29 — Firmware v3.99: las pantallas de actualización en tu idioma

**Firmware v3.99** (demonio Raspberry Pi 3.75 y caja de herramientas 14286 sin cambios)
- **Los mensajes que se muestran mientras el DMD se actualiza (OTA) ya no están siempre en francés.** «MISE A JOUR», «Connexion...» y el resultado mostrado tras el reinicio («MISE A JOUR KO», «MANIFESTE», «COUPURE»...) siguen ahora el idioma elegido (`language`): francés, inglés o español. Lo mismo para las pantallas «Modo nativo» y «Conectando...» del arranque en modo Recalbox nativo / pinball.
- Cuando la actualización se inicia desde la página de configuración, la página envía su propio idioma: funciona aunque la caja de herramientas nunca haya escrito `language=` en `config.ini`.
- Señalado por un probador con toda la instalación en inglés. Aún sin probar en un panel en inglés / español.

## 2026-10-29 — Caja de herramientas 14286: el Modo 3 ya no crea tarjetas de texto

**Caja de herramientas del PC build 14286** (firmware 3.98 y demonio Pi 3.74 sin cambios)
- **Modo 3 sin tarjetas de texto.** El Modo 3 extrae las imágenes en bruto del `gamelist.xml` para DMD GIF Creator; las tarjetas de texto generadas para los juegos sin imagen se convertían como imágenes reales, con un resultado catastrófico. Los juegos sin imagen vuelven a figurar en `images_manquantes.txt`. Los demás modos conservan las tarjetas de texto (el Modo 18 las regenera por separado). Una carpeta ya extraída conserva sus tarjetas: bórrela o ejecute el Modo 3 en una carpeta vacía.
- **Logos reales**: se retira el logo `dice` del conjunto (mostraba ATARI CLASSICS; DICE es un emulador, no una consola). 136 logos base.

## 2026-10-29 — Demonio Raspberry Pi v3.75: los logos de los juegos se leen, escriben y borran por Wi-Fi

**Demonio Raspberry Pi v3.75**
- **Nuevas rutas para cambiar el logo de un juego sin sacar la tarjeta SD** (para la pestaña Personalización de la caja de herramientas, próximamente): `POST /upload?kind=logo` (escritura), `GET /logo-info` y `GET /logo` (lectura: existencia, huella, bytes), `POST /logo-delete` (borrado) y `POST /logos-refresh` (fin de un lote).
- **La Pi completa ella misma `games_cache.bin`** para que un logo añadido a un juego que no tenía se muestre de verdad (sin esto la Pi muestra la imagen por defecto). Seguridad: la reescritura se rechaza si no reproduce, byte a byte, el archivo actual. La pantalla se redibuja cuando el juego mostrado está afectado.
- **Mensajes traducidos (francés / inglés / español)**: las pantallas del DMD (reinicio, actualización, botón, modo diagnóstico), los errores del servidor web y los motivos de fallo de la actualización OTA siguen ahora el idioma elegido (`language`). Páginas web de la Pi: añadida la clave española que faltaba, título de la página Widgets traducido («Widgets & Clock» / «Widgets y Reloj»).
- Ningún cambio visible mientras la caja de herramientas no las use. Nombres de sistemas y de juegos estrictamente comprobados (ASCII, nunca una ruta), exactamente 8192 bytes, archivo temporal y luego renombrado. Probado en una Raspberry Pi 3B; el ESP32 no se ve afectado.

## 2026-10-28 (2) — Demonio Raspberry Pi v3.74 y caja de herramientas 14184: los logos reales se envían a la Pi por Wi-Fi

**Demonio Raspberry Pi v3.74 · Caja de herramientas del PC build 14184**
- **Modo 20: envío de los logos reales a la Raspberry Pi por Wi-Fi.** Tras la descarga, si una Pi (demonio 3.74 o superior) responde en la red, la caja de herramientas le envía directamente la carpeta `logos-reels` (167 archivos, unos 4 s): ya no hace falta sacar su tarjeta SD. El demonio recarga los índices y redibuja el logo en pantalla al instante. Si no se encuentra ninguna Pi: un mensaje, y la copia a la tarjeta SD como antes (el ESP32 sigue con la copia a tarjeta SD).
- **Demonio Pi**: nuevo tipo de envío `POST /upload?kind=reels&dir=base|r_us|r_eu|r_jp` (nombres, carpetas y tamaños comprobados; archivo temporal y luego renombrado, nunca un logo truncado) y `POST /reels-refresh`. La caja de herramientas rechaza un demonio más antiguo (guardaría los archivos como GIF).
- Probado en una Raspberry Pi 3B: 167 archivos enviados, SHA-256 idénticos al original.

## 2026-10-28 — Firmware v3.98, demonio Raspberry Pi v3.73 y caja de herramientas 14083: logos reales de consolas

**Firmware v3.98 · Demonio Raspberry Pi v3.73 · Caja de herramientas del PC build 14083 (Modo 20)**
- **Logos reales de consolas**: nueva opción *Logos reales de consolas* en la página Pantalla (*Desactivado / Todos los temas / Solo los temas marcados*). El DMD muestra entonces el logo real de cada consola (137 sistemas, variantes EE. UU. / Europa / Japón elegidas por la región anunciada por Recalbox, base = logo «mundo») **antes** de los logos de región y base del tema; la variante de idioma del tema conserva la prioridad y los logos ausentes del set conservan el logo del tema. Funciona aunque la carpeta del tema no esté en la SD.
- **La lista para marcar se construye sola**: temas instalados en la SD (`GET /reels_installed`) + temas ya anunciados por Recalbox (`reels_seen` en `config.ini`, 24 como máximo) + opción para marcar automáticamente los temas nuevos — nada que mantener cuando salgan temas nuevos.
- **Mismo comportamiento en la Raspberry Pi** (demonio): mismas claves de `config.ini`, mismo orden, misma página, misma ruta. Verificado en una Raspberry Pi 3B real (demonio compilado en la Pi, registro del demonio): elige el archivo correcto (base y luego `r_jp/` cuando la Recalbox anuncia la región Japón), redibuja el logo en pantalla al instante cuando cambia la región y marca automáticamente el tema anunciado.
- **Verificado en el DMD (ESP32) contra una Recalbox**: cambiar la región del tema en Recalbox cambia el logo real mostrado en el DMD.
- **Pantalla de configuración (ESP32) corregida**: el mensaje de fondo (la dirección de la página) nunca se establecía, así que «Guardando…» dejaba la línea 2 vacía al expirar; la dirección vuelve ahora a los 5 s.
- **Modo 20 del toolkit — Logos reales** (*Download from GitHub*): descarga solo la carpeta `logos-reels`, para actualizarla por separado; los Modos 1 y 13 la listan premarcada mientras falte o esté obsoleta en la SD. Columna izquierda de la pestaña Avanzado reducida (516 → 491 px) para que quepa un quinto modo.
- **Paquete**: `logos-reels` (137 logos base + `r_us` / `r_eu` / `r_jp`) es un tema *extra* del paquete (`EXTRA_THEMES` en `build_theme_package.py` v10): el flujo de los lunes nunca lo borra. Logos de ScreenScraper (CC BY-NC-SA 4.0), ver el `LISEZMOI.txt` de la carpeta.
- **Plaquette n.º 12** (FR/EN/ES).
- **Agradecimientos**: **Mighty Jim** por su apoyo («¡un café es un café!») y **Beavisx** por la idea de los logos realistas, y gracias por el café sabor arce 🇨🇦.

## 2026-10-27 (2) — Firmware v3.97, demonio Raspberry Pi v3.72 y caja de herramientas 13982: cada DMD anuncia su hardware, avisos de actualización adaptados a la Pi

**Firmware v3.97 · Demonio Raspberry Pi v3.72 · Caja de herramientas del PC build 13982**
- **Cada DMD anuncia su hardware** (campo `platform` de `/load`: `esp32` o `rpi`). Las páginas web y la caja de herramientas lo usan para comparar una Raspberry Pi con la versión publicada **del demonio Pi** (clave `pi` del manifiesto) y un ESP32 con la del **firmware**: ya no se invita a una Pi a instalar el firmware ESP32.
- **Caja de herramientas: aviso de la Pi** — a un DMD Raspberry Pi desactualizado se le ofrece la actualización del demonio (página Ajustes del DMD o Modo 17), no el Web Installer ni el Modo 14.
- **Caja de herramientas: el aviso de los scripts de Recalbox vuelve en cada inicio** mientras el lote anunciado por el DMD sea más antiguo que el del repositorio, nombrando el DMD afectado (antes solo se mostraba una vez por versión publicada).

## 2026-10-27 — Scripts Recalbox n.º 7 (logos daphne/Singe), demonio Raspberry Pi 3.71

**Scripts Recalbox** (número de conjunto 6 → 7, instalación con el Modo 9)
- **Corrección: los logos de juego del sistema `daphne` (Singe incluido) no aparecían al navegar**, solo una vez lanzado el juego. En este sistema cada juego es una carpeta `<juego>.daphne`, que el script `marquee` (v44) tomaba por una subcarpeta de navegación y respondía con el logo del sistema.

**Demonio Raspberry Pi 3.71** (solo páginas web, mismo binario que la 3.70)
- **Corrección: la página Ajustes ofrecía a una Pi el firmware ESP32 (3.96)** — ahora compara la Pi con la versión `pi` del manifiesto, como la insignia de la página de inicio.

## 2026-10-26 (4) — Documentación: sección Diagnóstico del README, tutorial del pack ULTIMATE, plaquette n.º 11, agradecimientos

**Documentación** (sin cambios de firmware, demonio ni caja de herramientas)
- **README (ES/EN/FR): nueva sección «Diagnóstico Wi-Fi / Recalbox»** — cómo iniciarlo (BOOT, acción 12, página web), qué mide, cómo leer las 4 páginas del panel y la página web, hallazgos típicos, Raspberry Pi. La tabla de páginas de la configuración web incorpora la página **Diagnóstico**, la de modos de la caja de herramientas el **Modo 19** y el envío de la imagen de reserva por Wi-Fi (**Modo 10**); la sección Playlist describe el envío de carpetas de GIF a la Pi por Wi-Fi, la ventana de fin de eliminación y el registro.
- **Nueva sección «Tutoriales paso a paso»**: marquees animados e **instalación del pack ULTIMATE GIFS DLC** (~11 000 GIF de eLLuiGi / RpiTeaM), en ES/EN/FR con capturas reales: [docs/tutorials/ultimate-gif-pack.es.md](docs/tutorials/ultimate-gif-pack.es.md).
- **Plaquette n.º 11** (ES/EN/FR): las novedades de las últimas versiones (`medias/marketing/plaquette_11_nouveautes_*.png`).
- **Agradecimientos**: **Mighty Jim** por su ayuda para depurar la herramienta de diagnóstico; **Dodoche3826** por su apoyo («gracias por el bol de café ^^»).

## 2026-10-26 (3) — Firmware v3.96, demonio Raspberry Pi v3.70 y caja de herramientas del PC build 13881: imagen de respaldo por Wi-Fi, preferencias guardadas en la versión instalada, detección del DMD reforzada

**Firmware v3.96 · Demonio Raspberry Pi v3.70 · Caja de herramientas del PC build 13881**
- **Imagen de respaldo por Wi-Fi** (ESP32 y Raspberry Pi): en la galería « Imagen de respaldo » de la caja de herramientas, el nuevo botón **« Enviar la imagen elegida al DMD (Wi-Fi) »** sustituye `default.raw565` directamente en el DMD, sin sacar la tarjeta SD. El DMD escribe un archivo temporal, comprueba que mide exactamente 8192 bytes y sustituye la imagen anterior; un envío interrumpido o de tamaño incorrecto deja intacta la imagen anterior. Un firmware / demonio demasiado antiguo se detecta y no se envía nada.
- **Versión instalada (Setup)**: el Setup instala en « Program Files », donde un usuario normal no puede escribir; el archivo de preferencias nunca se creaba allí, así que el idioma, el tema, la dirección de la Recalbox, la del DMD y la imagen de respaldo no se conservaban entre arranques. Las preferencias se escriben ahora en `%APPDATA%\RecalBoxDMD` cuando la carpeta del exe no es modificable; la versión portable conserva su archivo junto al exe. La imagen de respaldo elegida en la galería también se recuerda al reiniciar el exe portable (las imágenes importadas se guardan en `%APPDATA%\RecalBoxDMD\default_images`).
- **« DMD: no encontrado » al iniciar**: la búsqueda prueba también el nombre `dmd-marquee.local` y recorre **todas** las tarjetas de red activas (VPN, WSL, Hyper-V o varias tarjetas ya no ocultan la red del DMD), con tiempos más largos y una segunda pasada; el registro explica lo que se probó. Nuevo campo **« Dirección del DMD (IP o nombre) »** en la pestaña Ajustes, usado en primer lugar.

## 2026-10-26 (2) — Firmware v3.96, demonio Raspberry Pi v3.70: modo diagnóstico Wi-Fi / Recalbox

**Firmware v3.96 · Demonio Raspberry Pi v3.70**
- **Nuevo modo diagnóstico** para comprobar la señal Wi-Fi y el enlace con la Recalbox, que se lanza de tres maneras: la nueva **acción 12 de la página Botón** («Diagnóstico Wi-Fi / Recalbox»), una **pulsación corta del botón BOOT del ESP32** (incluso sin botón físico), o la nueva **página Diagnóstico** de la configuración web (también en el menú de inicio). Funciona en bucle hasta una nueva pulsación.
- **Qué mide**, una vez por segundo en una ventana deslizante de las últimas 20 pruebas: intensidad de la señal (dBm) y calidad, canal, punto de acceso (BSSID), y luego un PING a la Recalbox con **pérdida, latencia mín / media / máx y jitter**, la antigüedad del último paquete, los cortes UDP y, en el ESP32, las **reconexiones Wi-Fi con el motivo de la última desconexión** y el historial de las últimas 8 conexiones (a qué punto de acceso se unió el DMD, y cuándo). El panel muestra 4 páginas de 4 s; la página web muestra los valores, dos curvas y una **guía «Cómo leer estos valores»** (umbrales, causas, qué hacer), y puede generar un **informe de texto** para copiar o descargar en un mensaje de asistencia.
- **Salir del modo**: nueva pulsación, salir de la página, cambiar de pestaña o cerrar el navegador (y, por seguridad, 8 s sin señales de vida de la página).
- **Corregido (ESP32)**: el DMD se unía al **primer** punto de acceso que respondía en lugar del **más fuerte**. Con una red en malla o un repetidor podía engancharse a un punto de acceso lejano (−75 dBm en lugar de −52 dBm) y dejar de recibir nada mientras mostraba «conectado». Ahora escanea todos los canales y elige la mejor señal (el escaneo añade un breve retraso en cada conexión).
- **Corregido (ESP32)**: **«Reanudar DMD»** tras un arranque en modo configuración (primer arranque, o `first_boot=1`) dejaba una **pantalla negra**: el índice de la lista nunca se cargaba. Ahora se carga al reanudar.
- **Raspberry Pi**: mismo modo diagnóstico (acción 12 de la página Botón y la misma página web). No hay botón BOOT en el Pi; el historial de reconexiones Wi-Fi solo existe **mientras se ejecuta un diagnóstico**; con Ethernet, el panel muestra «ETHERNET / SIN WIFI».

## 2026-10-26 — Caja de herramientas del PC build 13579: imagen de respaldo recordada, comprobación de la eliminación en la pestaña Playlist

**Caja de herramientas del PC build 13579**
- **Imagen de respaldo**: la imagen elegida en la galería (por ejemplo `default_rgbdual2`) no se recordaba en el siguiente arranque de la versión portable, y volvía el antiguo logo de Recalbox con fantasmas. La elección se recupera ahora en cada arranque, las imágenes importadas se guardan en `%APPDATA%\RecalBoxDMD\default_images` y se listan en la galería, y si la imagen guardada ha desaparecido el registro lo indica y se aplica la imagen predeterminada.
- **Pestaña Playlist**: tras « Eliminar », una ventana « Eliminación terminada » muestra el resultado comprobado en la tarjeta; cada acción de la pestaña se escribe en el registro; la eliminación también quita las líneas correspondientes de `cache_master_gifs.dat`.

## 2026-10-25 (3) — Firmware v3.89, demonio Raspberry Pi v3.67: etiquetas de la sección « Reposo de Recalbox » aclaradas; tutorial de marquesinas animadas

**Firmware v3.89 · Demonio Raspberry Pi v3.67**
- **Sección « Reposo de Recalbox » (página Pantalla)**: las etiquetas indican ahora que, **desmarcada, el DMD muestra la playlist con los widgets y el reloj según tus ajustes** (en vez de « playlist simple »), tanto para la demo de juegos como para los clips de vídeo; marcada (por defecto): la marquesina del juego en curso. Sin cambios de comportamiento. ESP32 y Raspberry Pi.
- **Nuevo tutorial** (FR/EN/ES, con capturas): crear marquesinas animadas con DMD GIF Creator (modo AUTO) y la caja de herramientas, hasta una tarjeta SD con archivos `.raw565pack`: [docs/tutorials/animated-marquees.es.md](docs/tutorials/animated-marquees.es.md).

## 2026-10-25 (2) — Firmware v3.88, demonio Raspberry Pi v3.66 y caja de herramientas 13377: el DMD se reanuda solo al cerrar la página de configuración, envío de carpetas de GIF a la Pi

**Firmware v3.88 · Demonio Raspberry Pi v3.66 · Caja de herramientas del PC build 13377**
- **El DMD ya no se queda en modo configuración al cerrar la página** (cruz, cierre del navegador, fallo). La página avisa al DMD de que se va y este se reanuda 10 s después; actualizar (F5) o pasar a otra página de configuración cancela la reanudación. Si el navegador falla o se corta el Wi-Fi, el DMD se reanuda tras 3 min sin señales de vida. Sin reanudación automática durante el primer arranque, en la pantalla del punto de acceso Wi-Fi ni durante la generación de una playlist; los mensajes de la caja de herramientas y los envíos de archivos cuentan como actividad. Mismo comportamiento en ESP32 y en Raspberry Pi.
- **Caja de herramientas, pestaña Playlist: botón « Enviar a la Pi (Wi-Fi)… »** (solo Raspberry Pi). Envía carpetas de GIF del ordenador a `gifs/` de la Pi por Wi-Fi, sin sacar su tarjeta: misma selección de carpetas que « Añadir una carpeta del PC… », confirmación, progreso y resumen. Un DMD ESP32 se rechaza (copia en su tarjeta SD). La tarjeta de la Pi solo acepta ASCII: los acentos de los nombres de carpetas y archivos se convierten (é pasa a e) y el resumen lo indica.

## 2026-10-25 — Firmware v3.87, demonio Raspberry Pi v3.65 y caja de herramientas 13277: enlace de descarga en los avisos de actualización

**Firmware v3.87 · Demonio Raspberry Pi v3.65 · Caja de herramientas del PC build 13277**
- **Página web del DMD (ESP32 y Pi)**: los avisos « scripts de Recalbox » y « caja de herramientas del PC » tienen ahora un enlace **« Descargar el toolkit »** junto a « Notas de versión » (página de la última versión), traducido como el resto del aviso.
- **Caja de herramientas**: el aviso de nueva versión muestra también **« Descargar la última versión »**, junto a « Notas de versión » y « GitHub ».

## 2026-10-24 (3) — Firmware v3.86, demonio Raspberry Pi v3.64 y caja de herramientas 13177: modo Recalbox nativo, Visual Pinball en la Pi

**Firmware v3.86 · Demonio Raspberry Pi v3.64 · Caja de herramientas del PC build 13177**
- **Modo Recalbox nativo: vuelta a la lista de reproducción cuando la Recalbox se apaga o deja de responder.** Antes la pantalla se quedaba en la última imagen de EmulationStation. El DMD (ESP32 y Pi) devuelve ahora la pantalla a la lista cuando la Recalbox se apaga (unos segundos) o no responde a dos PING seguidos (unos 30 s), y recupera el flujo de EmulationStation en cuanto vuelve.
- **Modo nativo (firmware): por fin se reproduce la animación de arranque festiva.** La fecha nunca se guardaba en este modo, así que no se detectaba ninguna fiesta; ahora sí (sincronización de la hora silenciosa). La animación festiva suena a partir del arranque siguiente al que guardó la fecha.
- **Visual Pinball en la Pi (modo normal y modo nativo): las mesas se muestran.** Dos causas del lado de Recalbox, corregidas por el script `dmd_vpx_config` v4 (instalado por el Modo 9): la dirección del DMD en la configuración de VPX podía estar caducada, y Recalbox borraba la opción del plugin DMD en cada lanzamiento de mesa. El script toma la dirección de la opción ZeDMD de Recalbox (o del DMD que responde) y vuelve a poner la opción « DMD externo » en ZeDMD antes de cada lanzamiento; no toca nada si elegiste otra pantalla. El script `marquee` v55 avisa al DMD al apagar.
- **Caja de herramientas: enlace « GitHub »** junto a « Notas de versión » en el aviso de actualización.
- **Conviene saber — actualizar en modo Recalbox nativo.** Con un firmware 3.84 o anterior, la actualización desde la página web falla en modo nativo (`echec:heure`: la hora no se sincroniza). Desmarca *modo Recalbox nativo*, **Guardar y reiniciar**, lanza la actualización y vuelve a marcarlo. Desde la 3.85 (por tanto la 3.86), la actualización funciona directamente.

## 2026-10-24 (2) — Caja de herramientas del PC build 13077: textos traducidos

**Caja de herramientas del PC build 13077**
- **Tres textos que seguían en francés se traducen ahora** (francés, inglés, español): el diálogo de reintento tras un fallo de copia en la tarjeta SD, el mensaje de error al abrir la ayuda y el título de error de la ventana de temas. Ningún otro cambio respecto al build 12977.

## 2026-10-24 — Firmware v3.83 y demonio Raspberry Pi v3.63: zona horaria en « Ajustes del reloj », aviso de actualización traducido, animaciones protegidas

**Firmware v3.83 · Demonio Raspberry Pi v3.63**
- **Zona horaria en los ajustes del reloj.** La página Reloj (abierta por el botón **« Ajustes del reloj »** de la página Widgets) ofrece ahora la zona horaria en su primera línea; es el mismo ajuste que el de la página Lugar.
- **Aviso de actualización traducido.** El aviso que anuncia una nueva versión (firmware, scripts, caja de herramientas) se quedaba en el idioma de la carga de la página, a menudo el francés: ahora sigue el selector de idioma.
- **Animaciones de arranque protegidas.** La carpeta `gifs/_boot` queda oculta de la lista de carpetas, la página web ya no puede borrarla, y solo se pueden enviar a ella los seis archivos de animación conocidos (Modo 19 de la caja de herramientas). Las próximas versiones descargan sus animaciones de la carpeta `boot_anim/` del repositorio (`binaries/` sigue reservada al firmware).

## 2026-10-23 (2) — Caja de herramientas del PC build 12977: Modo 19, animaciones de arranque por Wi-Fi

**Caja de herramientas del PC build 12977**
- **Nuevo Modo 19 — Animaciones de arranque (Wi-Fi)** (categoría « FIRMWARE DEL DMD »): envía por Wi-Fi al DMD, **ESP32 o Raspberry Pi**, la animación por defecto Shan_ayA y las cinco de fiesta, descargadas de GitHub. Cada archivo se comprueba (tamaño y huella) tras el envío; los que el DMD ya tiene no se vuelven a enviar; un botón reinicia el DMD para ver la animación. Las animaciones de fiesta requieren un firmware ESP32 3.67 o posterior (Raspberry Pi 3.62 o posterior).
- Las animaciones tienen ahora su propia carpeta `boot_anim/` en GitHub (`binaries/` sigue reservada al firmware; la copia antigua se conserva para los firmwares 3.63 a 3.82). Ayuda actualizada. Ningún otro cambio respecto al build 12876.

## 2026-10-23 — Firmware v3.82 y demonio Raspberry Pi v3.62: líquido en una cubeta, Arena 2, lámpara de lava, arranque y alertas en la Pi

**Firmware v3.82** (de la v3.68 a la v3.82)
- **Líquido en una cubeta.** El líquido está ahora en una cubeta (suelo y dos paredes, del ancho del panel) sobre una barra triangular en el centro inferior: la cubeta **bascula** hasta el ángulo máximo del líquido, con una duración de fase elegida al arrancar (5 a 10 s) y una **velocidad elegida en cada balanceo** (ángulo máximo alcanzado y pausa, o balanceo interrumpido antes). Las olas golpean las paredes y lanzan **salpicaduras** (hasta 48 gotas, más numerosas y vivas cuanto más rápido es el frente) en los líquidos fluidos; los líquidos espesos (jarabe, cera, miel) se **adhieren** a las paredes (menisco, película que se escurre despacio).
- **Arena 2 rehecha** (como un cuadro de arena de verdad). Reserva fuera de pantalla, capas finas de cuatro tonos, un color pesado que cae en grumos y uno ligero que deriva como una nube (peso propio de cada color y de cada abertura), corriente lateral propia de cada abertura, aberturas con vida aleatoria (hasta 6 a la vez) y capas que se deslizan cuando una capa pesada se posa sobre una ligera; el panel se llena hasta cerca del 80 %.
- **Lámpara de lava con punto caliente.** El calor parte de un punto caliente en el centro del fondo y se difunde hacia los bordes: primero se anima el centro y luego la actividad llega a los lados, con un halo de calor en el aceite.

**Demonio Raspberry Pi v3.62**
- **Las mismas ambientaciones que el DMD ESP32**: Arena 2, líquido en una cubeta, lámpara de lava con punto caliente (código idéntico, tomado automáticamente del firmware).
- **Animación de arranque y temporadas.** La Pi reproduce la misma animación Shan_ayA que el DMD, y su versión festiva (Halloween, Navidad, Año Nuevo, San Valentín, Pascua) según la fecha. Se entrega con la actualización del demonio: nada que descargar ni configurar. Rutas `GET /boot-anim` y `GET /boot-season`, y el Modo 19 también puede enviarla.
- **Las mismas alertas de estado que el DMD**: « ni wifi / ni recalbox » (sin red) y « RecalBox sin conexión » (dos PING seguidos sin respuesta), parpadeantes 5 s y luego vuelta a la lista; « RecalBox conectada » sin el emoticono, centrada sobre la tinta de las letras.

## 2026-10-22 (4) — Caja de herramientas del PC build 12876: animaciones de arranque en el Modo 1

**Caja de herramientas del PC build 12876**
- **El Modo 1 copia las animaciones de arranque** en la tarjeta SD (`gifs/_boot/`): la de por defecto Shan_ayA y las cinco de fiesta (Halloween, Navidad, Año Nuevo, San Valentín, Pascua), descargadas de GitHub y comprobadas (tamaño y huella) tras la copia. En la medida de lo posible: si GitHub no está accesible, el proceso continúa y el DMD las descarga él mismo (firmware v3.67). No para una tarjeta de Raspberry Pi. Ningún otro cambio respecto al build 12775.

## 2026-10-22 (3) — Firmware v3.67: animaciones de arranque de temporada

**Firmware v3.67**
- **Animaciones de arranque de temporada.** Alrededor de cada fiesta, el DMD reproduce una versión temática de la animación de arranque Shan_ayA (nuevos colores, decorados y una pupila en forma de corazón para San Valentín) y luego vuelve al logotipo por defecto. **Halloween** (15 oct. – 2 nov.: naranja, pupila rasgada, murciélagos), **Navidad** (10 – 26 dic.: rojo, nieve), **Año Nuevo** (27 dic. – 3 ene.: oro, confeti y estrellas), **San Valentín** (7 – 14 feb.: rosa, corazones) y **Pascua** (desde 7 días antes hasta el día siguiente al Domingo de Pascua, calculado cada año: huevos). Las ventanas rodean la fecha, no es solo el propio día.
- **Nada que configurar.** El DMD memoriza la fecha en cada sincronización de la hora (no tiene reloj al encenderse) y descarga él mismo los archivos de temporada, de una vez, desde 21 días antes de una fiesta (2 intentos al día, silencioso si GitHub no está accesible). Si falta un archivo se reproduce la animación por defecto. La animación solo se reproduce al encender: un DMD encendido de forma continua cambia en su siguiente reinicio. El Modo 1 de la caja de herramientas PC también copia los archivos de temporada en una tarjeta SD nueva.
- **Página web.** Nuevas rutas de diagnóstico: `GET /boot-season?d=AAAAMMDD` (qué animación se reproduciría en esa fecha) y `GET /boot-anim?s=<fiesta>`.
## 2026-10-22 (2) — Firmware v3.66: un reinicio ya no cancela la actualización

**Firmware v3.66**
- **Corregido — una actualización OTA cancelada por un reinicio.** Tras una actualización, la nueva versión quedaba « por verificar » durante 60 segundos, y cualquier reinicio en ese plazo (el botón « Guardar y reiniciar » de la página web, una pulsación del botón, un comando de la Recalbox) devolvía la versión anterior. Un reinicio **voluntario** ahora valida la nueva versión en cuanto el DMD lleva al menos 20 segundos funcionando. Los fallos reales al arrancar siguen protegidos: se mantiene la vuelta automática a la versión anterior.
- **Resultado de la actualización honesto.** Si funciona una versión más antigua mientras la última actualización anunciaba una más reciente, la página muestra ahora un fallo explícito (« versión más antigua en servicio ») en lugar de un falso « correcto ». Este segundo punto solo actúa a partir de un DMD que ya esté en 3.66.

## 2026-10-22 — Firmware v3.65: animación de arranque y mensajes de estado

**Firmware v3.65**
- **Animación de arranque.** Al encender, el panel reproduce una breve animación del **logotipo Shan_ayA** (el nombre gira alrededor del ojo, la pupila lo sigue); el título aparece encima durante 2,5 s y luego la animación continúa 2 s más antes del arranque normal. No hay nada que instalar a mano: en el primer arranque de este firmware, si hay una WiFi configurada, el DMD **descarga él mismo la animación** desde GitHub (unos segundos, con el panel apagado; comprobación SHA-256 y tamaño exacto; 2 intentos como máximo). El Modo 1 de la caja de herramientas PC también la copia en una tarjeta SD nueva (`gifs/_boot/`). Sin el archivo, se muestra el título clásico exactamente como antes.
- **Mensajes de estado.** Desaparecen los emoticonos de « Recalbox conectada » y « offline »; la alerta francesa « Pas de wifi / ni Recalbox » pasa a **« ni wifi / ni recalbox »**; las líneas se centran sobre las letras mismas (desaparece un desfase de 2 píxeles en « ni wifi »).
- **Fiabilidad.** Un envío por la página web ahora indica un error cuando la tarjeta SD corta una escritura, en lugar de responder « OK » con un archivo truncado; nueva ruta `GET /boot-anim` que devuelve el tamaño y la huella de la animación.

## 2026-10-21 (3) — Caja de herramientas del PC build 12775: logo Shan_ayA y enlace de apoyo

**Caja de herramientas del PC build 12775**
- El texto « GUI - Shan_ayA 2026 » al pie de la ventana se sustituye por el enlace **☕ Invítame a un café** (globo al pasar el ratón, abre la página de Buy Me a Coffee; FR/EN/ES) y el **logo Shan_ayA** se muestra a la derecha, sobre el fondo del tema. Ningún otro cambio respecto al build 12675.

## 2026-10-21 (3) — Firmware v3.60 y demonio Raspberry Pi v3.61: páginas web

**Firmware v3.60 · Demonio Raspberry Pi v3.61**
- **Páginas web.** El aviso (toolkit, firmware, scripts) empieza ahora debajo del selector de idioma y del enlace Ayuda, que ocultaban su final en pantallas estrechas; el subrayado del enlace « Invítame a un café » es más espaciado. Sin cambios de lógica (el binario del demonio es idéntico al de la 3.60).

## 2026-10-21 (2) — Demonio Raspberry Pi v3.60: botón ausente, pie de página

**Raspberry Pi**
- **Botón ausente o falsa pulsación.** Misma corrección que el firmware 3.59: la pulsación muy larga se activa solo al soltar, y las acciones « reiniciar » y « rescate Wi-Fi » provenientes del botón se ignoran durante los 5 primeros minutos tras el arranque del demonio.
- **Páginas web.** Nueva imagen de inicio y la mención « © Shan_ayA 2026 » con un enlace « Invítame a un café » al pie de cada página.
- Las fuentes de la carpeta `raspberry-pi/` corresponden exactamente a esta versión (incluyen también la actualización desde la página web añadida en la 3.59).

## 2026-10-21 — Firmware v3.59: un botón ausente ya no puede reiniciar el DMD

**Firmware v3.59**
- **Corregido — reinicios en bucle en un DMD sin botón físico.** Una tarjeta SD copiada de un DMD *con* botón (opción activada, pulsación muy larga = reiniciar) en un DMD *sin* botón entraba en bucle de reinicios: el pin del botón, flotante, pasa a nivel bajo durante la pantalla « RecalBox conectada ». La pulsación muy larga ahora se activa al **soltar**, el estado de pulsación se borra cuando el pin está bloqueado, y un **cortacircuitos** ignora el botón durante todo el arranque que sigue a un reinicio provocado por el botón menos de 5 minutos después del arranque. Una actualización OTA ya no se cancela por esta falsa pulsación.
- **Páginas web.** Nueva imagen de inicio y la mención « © Shan_ayA 2026 » con un enlace « Invítame a un café » al pie de cada página (bajo la imagen de introducción en el inicio).
## 2026-10-20 (2) — Demonio Raspberry Pi v3.59: actualización desde la página web

**Raspberry Pi**
- **Actualización del demonio desde la página web** (página *Ajustes*): aviso cuando se publica una versión más reciente (release `pi-v…`), botón **Actualizar ahora**; descarga desde GitHub, huella SHA-256 verificada, instalación, reinicio del servicio y **vuelta automática a la versión anterior** si no arranca. `config.ini` y el contenido de la tarjeta nunca se tocan. Una Pi en 3.58 pasa una primera vez a 3.59 con el Modo 17.
## 2026-10-20 — Versión Raspberry Pi (demonio pi-v3.58)

**Raspberry Pi**
- **El DMD en Raspberry Pi 3B** (validada) con dos paneles P5: mismo protocolo, mismos scripts de Recalbox, misma tarjeta SD, mismas páginas web, widgets, temas de logos, reloj, puntuaciones, modo Pinball y modo nativo de Recalbox que el ESP32. Demonio C++ bajo **GPL-2.0+** (enlazado con rpi-rgb-led-matrix), fuentes en `raspberry-pi/`, binario y carga útil en la release `pi-v3.58`. Pi 4 / 400 / CM4 / Pi 2: `gpio_slowdown` se ajusta automáticamente según el modelo, **sin probar**. Ver [RASPBERRY-PI.es.md](RASPBERRY-PI.es.md).

**Caja de herramientas del PC build 12675**
- **Destino Raspberry Pi**: **Modo 1** todo en uno desde una tarjeta virgen, **Modo 16** (preparar la tarjeta, sustituye a Raspberry Pi Imager), **Modo 17** (instalar / actualizar). El software de la Pi se descarga de GitHub (SHA-256 verificado).
- **Modo 18 — Solo tarjetas de texto**: regenera solo las tarjetas de texto de los juegos sin imagen. Los juegos sin logo reciben una tarjeta de texto (estilo sobrio sobre fondo oscuro); los no-juegos se excluyen.
- **Conversión fiel al original**: pixel-perfect, con retorno a la escala exacta cuando el divisor entero reduce el logo más de un 3 %. Los scrapes ilegibles se reparan o se señalan.
- Perfil de Recalbox **« 11.x-10.x »** (antes « 10.x »). Aviso antes de la conversión: la descripción mostrada en el DMD está en el idioma del scrape de Recalbox. Botones **Actualizar** para la detección de tarjetas SD, panel de copia SD que ya no se recorta, botón Stop de la copia y ventana de error grave.

## 2026-10-20 — Firmware v3.58: mensajes superpuestos más grandes y del mismo tamaño, « RecalBox conectada » parpadea

**Firmware v3.58**
- **Mensajes superpuestos.** Todos los mensajes dibujados sobre la imagen (RecalBox conectada, sin conexión, sin Wi-Fi, alertas de RetroAchievements…) tienen ahora el mismo tamaño en francés, inglés y español, tan grandes como permite el panel (se reducen solo si un idioma se desbordaría).
- **« RecalBox conectada ».** El mensaje permanece 5 segundos sobre la imagen por defecto **parpadeando**, y después el logo queda solo.
- **Ajustes por defecto.** El **modo Pinball (VPX)** y las **alertas de RetroAchievements** vienen marcados por defecto, como en la versión Raspberry Pi (un `config.ini` sin la clave = activo; `feat_vpinball_dmd=0` / `feat_ra_window=0` los desactiva).
## 2026-10-18 (2) — Firmware v3.56: insignia « Actualización » en el botón Ajustes

**Firmware v3.56**
- **Insignia « ⬆ Actualización ».** Cuando se publica un firmware o un lote de scripts de Recalbox más reciente, aparece ahora una insignia naranja en el botón **Ajustes** de la página de inicio y en el enlace Ajustes del menú de cada página (en francés, inglés o español), además de la barra de avisos. La barra conserva su comprobación cada 5 minutos de la v3.55.
## 2026-10-18 — Firmware v3.55: los avisos de actualización aparecen enseguida en todas las páginas

**Firmware v3.55**
- **Corregido — sin aviso de actualización en la página de inicio.** La barra de avisos mostrada en todas las páginas (firmware, scripts de Recalbox, toolkit del PC más reciente) solo releía la versión publicada cada 6 horas: un nuevo firmware se anunciaba en la página de *Ajustes* (que comprueba cada vez) pero no en las demás. La barra vuelve a comprobar ahora cada 5 minutos.
## 2026-10-17 (2) — Firmware v3.54 y caja de herramientas del PC build 12572: los avisos de actualización ya no piden un Modo 9

**Firmware v3.54**
- El aviso de actualización del firmware (página *Ajustes*) ya no pide ejecutar un **Modo 9** tras cada actualización — los scripts de Recalbox no cambian con cada firmware. La indicación del Modo 9 solo aparece en el aviso de **scripts de Recalbox**, mostrado cuando se publica un nuevo lote de scripts. Ese aviso es ahora independiente del aviso de firmware (antes se ocultaba mientras se anunciaba un firmware más reciente).

**Caja de herramientas del PC build 12572**
- El mismo cambio en la ventana de avisos del toolkit: la frase « haz también un Modo 9 » ya no se añade a cada aviso de firmware; solo la lleva el aviso de scripts.
## 2026-10-17 — Firmware v3.53 y caja de herramientas del PC build 12472: 10 eventos de cuenta atrás, avisos de actualización con notas de versión

**Firmware v3.53**
- **Cuenta atrás: 10 eventos** (en lugar de 5), cada uno con una casilla **Activo** para ponerlo en pausa sin borrarlo, y nombres de hasta 40 caracteres: un nombre de más de 14 caracteres se desplaza ahora en el widget. Una fila incompleta (nombre sin fecha, fecha sin nombre, año fuera de 2000–2100) muestra una alerta en lugar de ignorarse en silencio.
- **Corregido — el fondo no seguía a la playlist.** Elegir una playlist podía dejar el fondo en *Solo widgets* si había otra página *Widgets* abierta en otra pestaña (borraba la elección). Una página solo escribe ahora lo que ha cambiado ella misma.
- **Corregido — la misma temperatura para todos los lugares en la vista previa del tiempo.** Los valores guardados no estaban ligados a su lugar, y la vista previa usaba el lugar guardado en vez del escrito en la página *Lugar*. Ambos corregidos.
- **Inicio y Ajustes.** Una página de inicio abierta escribiendo la dirección pone ahora el DMD en modo configuración (la petición especulativa del navegador se ignoraba y la llamada posterior usaba el método equivocado). El inicio recibe *Guardar y reiniciar* y *Reanudar DMD*; los Ajustes reciben *Reanudar DMD*.
- **Avisos de actualización.** Los avisos de firmware y scripts tienen un enlace **Notas de versión**; al pasar el ratón por encima, una burbuja muestra las últimas entradas del changelog. Las páginas web muestran también un aviso (cerrable) cuando se publica un toolkit del PC más reciente.

**Caja de herramientas del PC build 12472**
- Todos los avisos de actualización (toolkit, firmware, scripts de Recalbox, temas de citas) usan ahora una sola ventana con botones con nombre, un enlace **Notas de versión** y las últimas entradas del changelog en una burbuja al pasar el ratón. Ayuda integrada actualizada.
## 2026-10-15 — Firmware v3.52 y caja de herramientas PC build 12372: instalación nueva, widgets por defecto, lista ⇄ fondo

**Firmware v3.52**
- **Instalación nueva corregida.** Un `config.ini` ausente ahora se crea (la página AP decía « OK » y daba vueltas sin escribir nada); se muestra un error claro si la tarjeta SD falta o está protegida; la lista de redes Wi-Fi ya no sale vacía a la primera.
- **Primer arranque.** La configuración web siempre es obligatoria. Ajustes propuestos si no hay lista ni widget: **solo widgets + reloj aleatorio** (duraciones: reloj 60 s, fecha 10, efemérides 15, cuenta atrás 10, tiempo 15).
- **Regla de arranque.** Tras el primer arranque, la configuración web solo se impone si no hay nada que mostrar: *solo widgets* sin widget, o *lista de GIFs* sin lista. La IP de Recalbox ya no es obligatoria.
- **Lista ⇄ fondo.** Elegir una lista pone el fondo en *Lista de GIFs*; elegir *Solo widgets* deselecciona la lista (se recuerda); volver a lista la reactiva (el DMD se reinicia para cargarla). *Solo widgets* se rechaza si no hay ningún widget seleccionado.
- **Los submenús conservan sus ajustes.** Lugar, eventos, colores del reloj y widgets guardan los cambios sin guardar; **un solo Guardar, desde cualquier página, guarda todo**.
- La vista previa del tiempo / efemérides sin lugar propone elegir uno; pulsar un color desactiva *Auto*; la vista previa del brillo ya no cambia el ajuste guardado; la página Wi-Fi indica *MQTT/UDP*; la ventana de ayuda de la primera conexión se ha reescrito.

**Caja de herramientas PC build 12372**
- **Vistas previas al pasar el ratón** en el menú *Download from GitHub* (Modos 2, 11, 13, 15); el **Modo 15 informa** de lo copiado; el botón **Salir** ya no sale de la zona visible en la pestaña Avanzado; ayuda integrada al día.

## 2026-10-15 — Caja de herramientas PC, build 12072: temas de citas (Modo 15), varias Recalbox, nuevos nombres de archivo

- **Modo 15 — temas de citas listos para usar** (francés, inglés, español): 15 temas de 50 entradas publicados en GitHub, listados con su estado en la tarjeta SD (por instalar / al día / actualización disponible / modificado por usted), instalados a petición con verificación de la suma de control; un archivo modificado se guarda antes de ser reemplazado y no se borra nada. El **Modo 1** lo ofrece con una vista previa de cada tema; la caja de herramientas avisa al abrirse de las nuevas revisiones del paquete.
- Los Modos 1 y 9 aceptan **varias Recalbox** (hasta 4) para el cambio automático del firmware 3.x.
- Ayuda integrada actualizada (Modos 1 y 15, FR/EN/ES); las ventanas del Modo 14 y de elección de actualización eran ilegibles en tema oscuro (corregido).
- Archivos de release renombrados `RecalBoxDMD_Toolkit_<build>_Setup.exe` / `_Portable.exe` / `_Source.zip`; los binarios del firmware se publican sin versión en el nombre (`binaries/RecalBoxDMD_app.bin`, `RecalBoxDMD_merged.bin`).

## 2026-10-15 — Firmware v3.50: widgets, ambientes, nuevos relojes, varias Recalbox, página Ajustes, botón físico

**Añadido**
- **Widgets** (página *Widgets*): fecha, efemérides, cuenta atrás, tiempo, ambiente (8 estilos), citas y quiz, y tres widgets Recalbox (desafío, recompensas, salud), mezclados con la lista de GIF — *desactivado / en lugar del reloj / además*, disparador cada N GIF o N minutos, o **solo widgets** (ningún GIF). Un botón **Vista previa** reproduce cualquier widget al instante.
- **Cielo** que sigue el amanecer/atardecer real de tu lugar y el tiempo en directo tras los widgets fecha, tiempo, efemérides y cuenta atrás.
- **5 nuevos relojes animados**: Plasma, Life, Stars, Rain, Lava.
- **Citas y quiz**: 4 formatos de línea incluido un quiz de 3 opciones (cuenta atrás, la respuesta correcta se queda en pantalla), crear / editar / importar / borrar temas desde la web, fondos ilustrados (integrados en el firmware, escritos en la SD si faltan).
- **Widgets Recalbox** alimentados por `dmd_rbwidgets` (script de Recalbox, UDP `CMD=rbw` cada 2 min), cada uno con un fondo ilustrado; recompensas 8 s por página, duraciones por defecto 15 / **30** / 15 s.
- **Varias Recalbox, un solo DMD**: hasta 4 IP (`recalbox_ips`, `recalbox_target`), cambio automático a la primera que responde, paquetes de la otra Recalbox de la lista ignorados; los Modos 1 y 9 de la caja de herramientas aceptan varias IP.
- **Botón físico** (GPIO 21): pulsación corta / doble / larga / muy larga, cada una ligada a una acción desde la página *Botón*.
- **Página ⚙ Ajustes** (justo después de *Inicio* en el menú): brillo, arranque silencioso, modo Pinball, alertas RetroAchievements, modo Recalbox nativo y versión del firmware con su botón *Actualizar* (OTA), sacados de la página de inicio — que pasa a ser un **menú sin más**.
- **Banner de actualización en la parte superior de cada página**: un firmware más reciente (enlace a *Ajustes*) y / o un **lote de scripts de Recalbox** más reciente (enlace a la caja de herramientas de PC, que los instala: Modo 9) se anuncian en cualquier página que abras. Lo comprueba tu navegador — el DMD no necesita acceso a Internet — como máximo cada 6 horas.
- **Quiz**: una respuesta larga pasa ahora a **2 líneas** en lugar de cortarse.
- **Temas de citas listos para usar** (**Modo 15** de la caja de herramientas): 15 temas de 50 entradas — citas célebres, galleta de la fortuna, chistes, adivinanzas, quiz de retrogaming — en **francés, inglés y español**, publicados en GitHub (`widgets/quotes/`). El Modo 15 los lista con su estado en la tarjeta SD (por instalar / al día / actualización disponible / modificado por usted), instala los que marque (suma de control verificada, un archivo que usted haya editado se guarda antes de ser reemplazado, nunca se borra nada), y la caja de herramientas avisa al abrirse cuando se publica una nueva revisión. El **Modo 1** también lo ofrece, con una vista previa de cada tema.

**Cambiado**
- Las páginas web se envían con un retraso sin progreso acotado (2 s) en lugar de congelar el bucle principal hasta 19 s con un cliente lento.
- Se eliminó el widget *Estadísticas*.
- Las páginas web comparten su estilo, la ayuda, las traducciones y una cola de peticiones mediante dos archivos en caché (`/cfg.css`, `/cfg.js`): páginas entre un 20 y un 60 % más ligeras y el navegador pide al DMD **una petición cada vez**.
- Una página web pedida mientras corre un widget o el reloj **los detiene primero y libera su memoria, y luego se sirve** — el modo web config descarga lo que puede antes de abrir una página.
- Las listas de carpetas y de playlists cargan **unas 16 veces más rápido** (nombres leídos directamente del directorio de la SD).
- Se eliminó el atajo *Continuar* de la página de inicio.

**Corregido**
- **Fiabilidad de `config.ini`**: escrituras atómicas con reparación al arrancar; guardados verificados antes de responder *OK*; campos Wi-Fi / lista vacíos rechazados; ajustes Wi-Fi aplicados solo por una página *Wi-Fi* cargada (borradores caducados del navegador podían apagar el Wi-Fi y la IP fija); **el modo solo widgets, el disparador, el orden y el número de extras nunca se escribían** en `config.ini` y volvían a los valores por defecto en cada reinicio.
- Widgets con cielo omitidos («cielo imposible (heap)») tras un guardado: la asignación reintenta con bandas más finas.
- **«No se pudo cargar la configuración» y guardados que no terminaban**: la memoria estática había superado un umbral (≈ 90 KB) con los ambientes líquido / arena, tras lo cual el servidor web ya no podía enviar. Los búferes de los widgets solo se reservan mientras corre un widget (memoria estática 98 → 88 KB) y se liberan al abrir la config web.
- **Congelación del Wi-Fi ante una ráfaga de cargas de página** (se servía una página desde dentro de un widget en curso con muy poca memoria libre).
- La pila de la tarea principal pasa a 12 KB (8 KB se desbordaban durante los widgets), y las conexiones inactivas del navegador se descartan a los 0,6 s en lugar de 5 s.

## 2026-10-12 — Firmware v2.64: elección de los temas de reloj del sorteo aleatorio

- **Reloj: temas admitidos en el sorteo.** Cuando el tema es *Aleatorio*, la página Reloj muestra 10 casillas (una por tema): el reloj solo sortea entre los temas marcados (al menos uno). Un tema fijo no cambia; por defecto se admiten todos.
- **Nunca el mismo tema dos veces seguidas.** El sorteo recuerda ahora el último tema de una aparición del reloj a la siguiente (la regla no se aplicaba entre dos apariciones sucesivas).

## 2026-10-11 (2) — Firmware v2.61: modo Recalbox nativo, Visual Pinball por ZeDMD WiFi (lote de scripts 5)

- **Modo Recalbox nativo** (nueva casilla en la página web del panel, sección propia bajo *Pantalla*). Recalbox 11 sabe manejar un DMD por sí mismo: marca la casilla y el panel se comporta como un **ZeDMD WiFi** — Recalbox decide todo lo que se muestra (marquee del sistema y del juego, mesas de Visual Pinball y, en la alfa Patreon de Recalbox 11, hi-scores y RetroAchievements). Desmárcala: todas las funciones del firmware vuelven exactamente como las habías configurado (playlist de espera, reloj, fichas de información, RB Challenge, comandos de scripts). Indica la dirección del DMD en los ajustes DMD de Recalbox (*ZeDMD WiFi*).
- **Visual Pinball en el DMD en modo nativo.** La configuración de Visual Pinball de Recalbox no pasa la dirección del ZeDMD WiFi al emulador; el script `dmd_vpx_config` (v3, **lote de scripts 5 — ejecuta una vez el Modo 9 de la caja de herramientas**) copia ahora el ajuste `dmd.zedmd.wifi` de Recalbox cuando se elige *external DMD: zedmd* en las opciones de Visual Pinball de Recalbox. Medido: unas 100 imágenes por segundo desde una mesa.
- **Última imagen conservada.** En modo nativo el panel vuelve a mostrar al reiniciar la última imagen vista durante la navegación (no se guarda durante una partida).
- **Correcciones encontradas probando en hardware:** la recepción del flujo ZeDMD podía congelarse (sustituida por un socket normal: el paso marquee ↔ mesa es inmediato); el panel ya no entra en modo configuración cuando el navegador solo *precarga* la dirección que escribes; la página Wi-Fi rellena la IP fija, la puerta de enlace, la máscara y los DNS desde la conexión actual y rechaza una IP fija incompleta (provocaba *IP CFG ERR* al reiniciar); la página web vuelve a mostrar su mensaje en el panel y restaura la imagen después.
- También en esta versión: la opción experimental *Alertas RetroAchievements de ES* (modo normal, desactivada por defecto).

## 2026-10-11 — Caja de herramientas PC, build 11469: compatibilidad con Recalbox 11, logos más nítidos y fieles

- **Logos reducidos como lo hace Recalbox 11 en su propio DMD (render 21).** Recalbox 11 puede manejar un DMD de forma nativa: EmulationStation rasteriza cada logo directamente al tamaño de la pantalla, con un anti-aliasing exacto. La caja de herramientas reduce ahora los logos igual (área exacta) en lugar de forzar cada LED a todo o nada: las letras ya no se deforman, los textos pequeños y los detalles conservan sus niveles de gris. Se reconstruyeron todo el paquete de logos (11 temas) y las imágenes por defecto.
- **Contornos oscuros que siguen oscuros.** En *Multi-game compilation*, *Board game*, *Rhythm & music*, *Platformer* y *Platform shooter* el contorno es azul oscuro, violeta o marrón, no negro; se aclaraba hasta parecerse a las letras. Ahora queda casi negro y las letras destacan.
- **Tres logos que faltaban.** *recalboxtv*, *online* (Recalbox Online) y *wheel* (volante), presentes en la Recalbox 11.0-patron-1.1 pero no en el archivo de la 11.0-patron-1, forman ahora parte de la caja de herramientas y del paquete (también como imágenes por defecto).

## 2026-10-11 — Caja de herramientas PC, build 11369: texto fino legible, logos de Recalbox 11, alternativa para GitLab

- **Los trazos finos ya no se cortan en rayitas (render 19).** Los trazos más finos que media LED (texto fino como *TECHNOLOGIES*, *MULTIPLE ARCADE MACHINE EMULATOR*, *PlayStation Portable*, contornos como la elipse de PC Engine) se engrosan un poco antes de la reducción. Medido en 311 logos: **88 LED aisladas encendidas de más antes, 16 ahora**. Los trazos gruesos y las superficies no se tocan.
- **Logos de Recalbox 11.0-patron-1.** Los logos integrados en Recalbox vienen ahora de la 11.0-patron-1: **32 sistemas nuevos** (Sega Model 1 / 2, Namco System 22, Hyper Neo Geo 64, Jaguar CD, N-Gage, Game.com, Archimedes, FM Towns…), logos existentes sin cambios. Las imágenes por defecto los incluyen.
- **Alternativa para GitLab.** Desde el 10/10 GitLab responde a la petición de versión de los temas propios de Recalbox con una página anti-robot (HTTP 403); la caja de herramientas lee ahora la versión de la rama principal, así que *recalbox-next* y *recalbox-240p* siguen apareciendo en el Modo 12 incluso sin caché local.

## 2026-10-09 — Caja de herramientas PC, build 11269: copia a la tarjeta SD más segura, columna *Idiomas | zonas* más clara

- **Copia a la tarjeta SD con reanudación.** En el Modo 12, cada tema se **prepara primero en la carpeta de trabajo de la caja de herramientas y luego se copia a la tarjeta SD**. Si la copia se interrumpe (tarjeta retirada, error de escritura, fallo), no se pierde nada: el botón **Copiar a la SD (n)** — desactivado cuando no hay nada pendiente — continúa donde se detuvo, y la tarjeta nunca muestra un tema a medio escribir como actualizado (el marcador de versión se escribe el último y el anterior se retira antes). Los temas preparados en una sesión anterior se listan al abrir la ventana.
- **Columna Idiomas | zonas** (antes *Variantes*): lista **todos** los idiomas y zonas que ofrece un tema, base inglés / US incluida (por ejemplo *en, fr | us, eu, jp*).
- Docs: la página de inicio y el README presentan ahora las **actualizaciones del firmware por Wi-Fi** (sin cable USB desde el firmware 2.44: página web de configuración, teléfono incluido, y Modo 14 de la caja de herramientas).
- **Correcciones de logos (render 16)**: **Data East Classics** faltaba en las imágenes por defecto (existe con un nombre con espacio duro, el que envía Recalbox) — añadido; el contorno oscuro de los géneros cargados (*Platformer*, *Platform Shooter*, *Board Game*, *Multi-game Compilation*) es ahora casi negro para que las letras destaquen; *SNK Classics* ya no tiene un punto blanco en la A; *Atari ST* pierde la marca ® que aparecía como un cuadrado luminoso; **Philips Videopac G7000** — la variante europea de la Odyssey 2 se encuentra ahora (el tema la escribía con otro nombre que el que envía Recalbox), y los demás logos de región integrados en Recalbox (por ejemplo *Genesis* para EE. UU.) también se instalan.
- **Logos más nítidos (render 18)**: la reducción a 128×32 se rehízo. Medido en 74 logos, **el 34 % de los LED de borde estaban medio encendidos** (trazo borroso) con el método anterior; ahora son el **10 %**, sin cambiar la cantidad de materia encendida (1,02 × el promedio simple) y **conservando los trazos muy finos** en lugar de perderlos. Cada LED toma el color de la materia encendida de su bloque, y solo los LED de borde de una forma sólida se cortan (encendido o apagado). Además, convertir un tema es unas **10 veces más rápido** (un tema entero en segundos) y el símbolo de Atari conserva sus brazos finos. Las imágenes por defecto y el paquete de 11 temas se regeneraron.

## 2026-10-08 — Caja de herramientas PC, builds 10768 → 11169: logos del DMD más cercanos a lo que muestra Recalbox, Modo 12 más rápido

- **Temas propios de Recalbox** (*recalbox-next*, el tema por defecto, y *recalbox-240p*): la caja de herramientas también convierte los logos **integrados en Recalbox** (géneros, Favoritos, Último jugado, Ports…) con sus variantes en francés. Los logos de género siguen el idioma de tu Recalbox (*Multijoueur* en lugar de *Multiplayer*) y los logos propios de una región (Super Nintendo EU / JP / US) siguen tu región. Ambos temas están en el paquete de GitHub, que ahora contiene **11 temas**.
- **Logos más nítidos y legibles**: reducción «pixel art» (Kopf et al. 2013) en lugar de un simple promedio; «240p TEST SUITE» legible; variantes del Theme Studio (`<path.fr>`, `<path.EU>`) detectadas. Una **placa** oscura detrás de texto blanco sigue negra (Dragon 32, Lynx, *CLASSICS* de Midway / Sammy, VIC-20, Textual Adventure, el búho de BBC Micro); un **contorno** oscuro sigue siendo un gris oscuro visible en lugar de un halo blanco; vuelve el **degradado de Dashboard-X**; los azules puros siguen azules (Vectrex, lutro, SAM Coupé); retoques para EXL100, Mitchell y ScummVM.
- **Como el renderizado cambió (render 15), los temas ya convertidos aparecen *por actualizar* en el Modo 12** — basta un *Actualizar los obsoletos*.
- **Modo 12 (build 11169)**: un tema cuya versión es la del paquete de GitHub se actualiza **descargando los logos ya preparados** (segundos) en lugar de convertirlo (minutos); solo convierte desde tu Recalbox si la versión difiere, si el tema no está en el paquete o si sus logos se modificaron. Una **barra de progreso** muestra el avance, cada tema pasa a *AL DÍA* en cuanto termina, y el mensaje de verificación de la tarjeta SD indica que los temas instalados en la Recalbox se comparan con la Recalbox (la referencia).
- **Modos 12 / 13**: el tema activo de tu Recalbox se ofrece primero; una sola pregunta a la vez; verificación más rápida. El **Modo 9** propone reiniciar la Recalbox tras instalar los scripts; se corrigió la falsa alerta *scripts por actualizar* (`dmd_udp_resync` v13 — reinstala los scripts con el Modo 9).
- Detalle del comportamiento del Modo 12: pestaña Ayuda (*Temas de Recalbox*).

## 2026-10-05 (2) — Firmware v2.47: nueva opción «Idioma prioritario» para el seguimiento del tema

- **Novedad**: página de configuración web, sección «Tema de Recalbox»: una nueva casilla **Idioma prioritario (tema sin variante)**, **desmarcada por defecto** (no cambia nada). Marcada, si el tema no tiene variante para el idioma de Recalbox (por ejemplo Midnight en español), el DMD prefiere la imagen por defecto traducida (francés o español, instalada por el Modo 2 de la caja de herramientas) al logo base del tema, a menudo en inglés. El DMD puede entonces diferir de la pantalla de Recalbox. Una variante de idioma del propio tema siempre tiene prioridad. Se aplica en el próximo cambio de sistema.
- Actualización desde la página de configuración web (botón **Actualizar ahora (Wi-Fi)**) o la caja de herramientas PC (**Modo 14**). No hay que reinstalar nada en la tarjeta SD.

## 2026-10-05 (1) — Firmware v2.46: el DMD muestra lo que muestra la Recalbox

- **Cambio**: el orden de elección de los logos vuelve a ser el de la pantalla de la Recalbox. Para un sistema, el DMD usa, en este orden: el logo del tema para su **idioma**, luego para su **región**, luego el **logo base** del tema. La imagen por defecto traducida (francés, español) solo se usa si el tema **no tiene ningún logo** para ese sistema. Esto revierte la v2.45, que ponía la imagen por defecto traducida antes de los logos base del tema y podía hacer que el DMD fuera distinto de la pantalla de la Recalbox.
- Consecuencia: con un tema sin variante para su idioma, el DMD muestra el mismo logo (a menudo en inglés) que la pantalla de la Recalbox. Los autores de temas pueden añadir variantes de idioma (`path.fr`, `path.es`, `path.en`) y ambas pantallas las seguirán.
- Actualización desde la página de configuración web (botón **Actualizar ahora (Wi-Fi)**) o la caja de herramientas PC (**Modo 14**). No hay que reinstalar nada en la tarjeta SD. Las imágenes por defecto de `systems/_defaults/es` y `fr` también se han rehecho (logos nuevos, sin errores de texto): ejecute el **Modo 2** para actualizarlas.

## 2026-10-04 (9) — Firmware v2.45: las imágenes traducidas de Favoritos / Último jugado / géneros ganan a las del tema, en inglés

- **Corrección**: con un idioma de Recalbox que tiene imágenes por defecto traducidas (francés, español) y un tema que aporta sus propios logos de *Favoritos*, *Último jugado* o de géneros **sin variante para ese idioma** (por ejemplo Midnight en español: solo existe una variante francesa), el DMD mostraba el logo en inglés del tema aunque la imagen traducida estuviera en la tarjeta SD. Ahora se usa la imagen traducida; las consolas conservan el logo del tema, y una variante de idioma del propio tema sigue teniendo prioridad (Midnight en francés no cambia para Favoritos y Último jugado).
- Actualización desde la página de configuración web (botón **Actualizar ahora (Wi-Fi)**) o la caja de herramientas PC (**Modo 14**). No hay que reinstalar nada en la tarjeta SD.

## 2026-10-04 (8) — Firmware v2.44 y caja de herramientas PC build 10567: actualización del DMD por Wi-Fi

- **Nuevo**: el DMD se actualiza ahora solo desde GitHub. El aviso « nueva versión disponible » de su página web incluye un botón **Actualizar ahora (Wi-Fi)**, y la caja de herramientas PC un nuevo **Modo 14 — Firmware del DMD (Wi-Fi)**, que encuentra el DMD, compara versiones e inicia la actualización. El DMD descarga él mismo el firmware (unos 2 minutos, pantalla apagada mientras tanto, varios reinicios), comprueba su tamaño y su SHA-256 antes de instalarlo y vuelve solo al firmware anterior si la descarga falla o si el nuevo no arranca.
- **Hace falta una reinstalación por USB para pasar a la 2.44** (Web Installer): ha cambiado el reparto de la memoria flash (dos ranuras de firmware en lugar de una). Su `config.ini` y la tarjeta SD no se tocan; después, sin cable. Véase [Actualización](UPGRADING.es.md). Compilación propia: esquema de particiones **Minimal SPIFFS (1.9MB APP with OTA/190KB SPIFFS)**.
- **Eliminado**: el puerto serie Bluetooth clásico (desactivado por defecto, ~660 KB de flash y ~40 KB de RAM). El DMD dispone ahora de unos 58–72 KB de memoria libre en uso normal en lugar de 12–24 KB.

## 2026-10-04 (7) — Firmware v2.43: los logos de tema de Recalbox también se aplican a los sistemas de género

- **Corrección**: en Recalbox 10.1, los sistemas de género (Deportes, Estrategia, Plataformas de acción…) y sistemas virtuales como *Últimos jugados* conservaban las imágenes por defecto del DMD aunque hubiera un tema seleccionado. EmulationStation los anuncia como `genre-<nombre>` pero busca su logo de tema como `auto-<nombre>`. Ahora el DMD prueba `auto-<nombre>` cuando el tema no tiene logo con el nombre anunciado (incluidas las variantes de idioma y región). No hay que reinstalar nada: los paquetes de temas ya contienen estos logos (Midnight incluye, por ejemplo, `auto-sports`, `auto-strategy`…).
- Actualice desde la página de configuración web (aviso «nueva versión disponible») o el instalador web.

## 2026-10-04 (6) — Firmware v2.42, script v11: la comprobación de actualizaciones cubre también los scripts de Recalbox

- **Novedad**: la página web del DMD y la caja de herramientas del PC (build `10466`, al arrancar) avisan también cuando los **scripts de Recalbox** no están al día, e indican qué hacer: **ejecute la caja de herramientas del PC y haga un Modo 9, luego reinicie la Recalbox**. El aviso de nuevo firmware también lo recuerda.
- Cómo: los scripts (`dmd_udp_resync` v11, reinstálelos con el **Modo 9**) anuncian su número al DMD, que lo muestra en su página web y se lo da a la caja de herramientas por Wi-Fi. No se lee nada en la propia Recalbox. Los scripts anteriores a la v11 no anuncian nada: el DMD los reconoce cuando la Recalbox lleva encendida un minuto y medio.
- Actualice el firmware desde la página de configuración web o el instalador web y haga un **Modo 9** una vez.

## 2026-10-04 (5) — Firmware v2.41 y script v10: «Reanudar DMD» muestra el estado actual de la Recalbox

- **Corrección** (script `dmd_udp_resync` v10 — reinstálelo con el **Modo 9** y reinicie la Recalbox): tras **Reanudar DMD**, el DMD podía quedarse con la pantalla vacía hasta que se moviera por la Recalbox. Cuando la Recalbox mostraba un **sistema** (no un juego), respondía «playlist». Ahora envía el sistema actual y su logo aparece enseguida.
- **Firmware** (v2.41): cerrar o salir de la configuración web ya no fuerza la pantalla de configuración una vez reanudado el DMD; una vista previa del reloj lanzada tras reanudar ya no se queda congelada en pantalla.
- Actualice desde la página de configuración web (aviso «nueva versión disponible») o el instalador web.

## 2026-10-04 (4) — Firmware v2.40: la configuración web conserva sus cambios entre páginas

- **Corrección**: en la configuración web del DMD, un ajuste cambiado en una página (por ejemplo el **modo Pinball** en la página de inicio) se perdía si pulsaba Guardar en otra página. Ahora los cambios hechos en cualquier página se conservan mientras navega, y **un solo Guardar / Guardar y reiniciar (en cualquier página) los guarda todos**.
- Al salir con **Reanudar DMD** o **Reiniciar** con cambios sin guardar, un cuadro de diálogo se lo indica y ofrece **Guardar** / **Salir de todos modos** (o Cancelar). Nada más le interrumpe: moverse entre páginas sigue siendo libre.
- Actualice desde la página de configuración web (aviso «nueva versión disponible») o el instalador web.

## 2026-10-04 (3) — Firmware v2.39 y script v9: el cambio de tema en Recalbox llega al DMD

- **Corrección** (script `dmd_udp_resync` v9 — reinstálelo con el **Modo 9** y reinicie la Recalbox): al cambiar de tema en Recalbox, el DMD podía quedarse con los logos del tema anterior. Los dos mensajes (idioma/región y luego tema) se enviaban en el mismo milisegundo y el DMD solo conservaba uno.
- **Firmware** (v2.39): los mensajes de tema e idioma/región se aplican en cuanto llegan (ya no se puede perder ninguno); se **memorizan el último tema, idioma y región**, así que tras un arranque en frío el DMD muestra enseguida los logos correctos en lugar de los predeterminados; el logo en pantalla se **redibuja de inmediato** al cambiar de tema, idioma o región.
- Actualice el firmware del DMD desde la página de configuración web (aviso «nueva versión disponible») o el instalador web.

## 2026-10-04 (2) — Caja de herramientas PC build 10365: logos de consolas por defecto (US) corregidos

- **Corrección**: con las variantes de idioma / región, los **logos de base** de un tema se tomaban de la ruta *neutra* del tema en lugar de su variante **US**. En los temas donde ambas difieren (por ejemplo **Midnight**: el logo neutro de la Super Nintendo es el *Super Famicom* japonés), el DMD mostraba el logo japonés para la región US por defecto. Corregido en el paquete (**10 temas reconstruidos**, cambian unos pocos logos de consolas por tema) y en las conversiones propias de la caja de herramientas (Modo 12).
- **Para tenerlo**: reinstala / actualiza tus temas una vez más (el Modo 12 los marca como desactualizados; o Modo 1 / 13).
- **Recordatorio**: tras el **Modo 9** (scripts de Recalbox), **reinicia la Recalbox** — los scripts antiguos siguen ejecutándose en memoria hasta entonces, así que el DMD no seguiría el idioma y la región de la Recalbox.

## 2026-10-04 — Firmware v2.38 y caja de herramientas PC build 10364: el idioma y la región siguen a tu Recalbox, en directo

- **Firmware** (v2.38) + **script de Recalbox `dmd_udp_resync` v8** (reinstálalo con el **Modo 9**): el DMD usa ahora el **idioma** y la **región del tema** de tu Recalbox. La **región** elige los logos de las consolas (*Super Famicom* / *Super Nintendo*, *Mega Drive* / *Genesis*…), el **idioma** elige los textos traducidos (*Favoritos* / *Favorites*…). Cambia uno u otro en Recalbox y el DMD lo sigue en pocos segundos — sin reinstalar, sin reiniciar. También funciona para las imágenes por defecto (inglés, francés, español) cuando no hay tema activo.
- **Caja de herramientas PC** (build `10364`): **nada que elegir** — la pregunta de idioma de los Modos 1, 2 y 13 y las listas de idioma / región del Modo 12 desaparecen. La caja de herramientas instala la base inglés / US más **todas las variantes** (temas: subcarpetas `l_<idioma>/` y `r_<región>/`; imágenes por defecto: `_defaults/fr/` y `_defaults/es/`), unos cientos de KB más por tema.
- **Paquete de temas** reconstruido en el nuevo formato (10 temas). **Hace falta reinstalar una vez** para obtener las variantes: Modo 1, 12 o 13 para los temas, Modo 1 o 2 para las imágenes por defecto. Hasta entonces todo sigue funcionando con los logos en inglés / US. Las cajas de herramientas antiguas solo instalan los logos US de base.
- Motivo: la región del tema es un ajuste propio de Recalbox (US por defecto, independiente del idioma), mientras que el paquete antiguo ataba el idioma a la región — nueve logos de consolas de `recalbox-next` diferían de lo que mostraba Recalbox.

## 2026-10-03 (7) — Caja de herramientas PC build 10263: panel de copia a la SD corregido tras el Modo 13, columna SD en el Modo 12

- **Corrección**: tras el **Modo 13** (y los Modos 2 y 11) lanzado desde la pestaña Avanzado, el **panel «copiar a la tarjeta SD»** se ocultaba justo al terminar la descarga. Ahora permanece visible, para copiar los archivos a la tarjeta SD enseguida.
- **Modo 12** (Gestión de temas de Recalbox): una nueva columna **SD**, junto a *Recalbox*, indica si cada tema ya está en la tarjeta SD del DMD (✓ presente, — ausente, ? si no se detecta la tarjeta).

## 2026-10-03 (6) — El tema por defecto de Recalbox (recalbox-next) ya funciona: caja de herramientas PC build 10163 + script de Recalbox v7

- **Script de Recalbox `dmd_udp_resync.py` v7** (reinstálalo con el **Modo 9**): si nunca cambiaste de tema en Recalbox, el script anuncia ahora el tema por defecto de Recalbox, **`recalbox-next`**. Antes anunciaba «ningún tema» en ese caso, así que la mayoría de los usuarios nunca veía los logos de tema.
- **Paquete de logos**: **`recalbox-next`** (tema por defecto) y **`recalbox-240p`** se unen al paquete, que cuenta ahora **10 temas**. Se redistribuyen con el permiso de Recalbox (véase `NOTICE.txt` en el paquete). Instálalos con los Modos 1, 12 o 13 (aparecen en la lista; el tema por defecto aparece marcado de antemano cuando es el de tu Recalbox).
- **Caja de herramientas PC** (build `10163`): también puede descargar y convertir directamente de GitLab los temas que vienen con Recalbox cuando no están en el paquete (solución de reserva para futuros temas); la pestaña Ayuda lo explica.
- Nada que flashear: el firmware no cambia (v2.37).

## 2026-10-03 (5) — Caja de herramientas PC build 10062: el aviso de actualización compara con el firmware flasheado en tu DMD

- **Caja de herramientas PC** (build `10062`): unos segundos después de abrirse, lee la **versión del firmware de tu DMD por Wi-Fi** (encuentra el DMD en tu red sola — sin USB) y te avisa si hay un firmware más reciente publicado, una vez por versión publicada. El DMD debe tener el firmware **2.37 o posterior** para indicar su versión; uno más antiguo se reconoce como «anterior a la v2.37». DMD apagado o en otra red: el aviso sigue siendo informativo, como antes. Es cuidadosa con el DMD (una sola petición al arrancar, se recuerda su dirección). Para desactivar las comprobaciones: `"update_check": false` en `RecalBoxDMD_prefs.json`.
- **Sitio web**: una etiqueta verde **«Novedad»** marca ahora la última funcionalidad en la página de inicio (temas de Recalbox).

## 2026-10-03 (4) — Firmware v2.37 y caja de herramientas PC build 9961: te avisan cuando sale una nueva versión

- **Firmware** (v2.37): la página de inicio de la configuración web muestra ahora la **versión del firmware** y, cuando se publica una más reciente, un aviso **«Nueva versión disponible»** con un enlace al Web Installer. La comprobación la hace **tu navegador** (el DMD no necesita acceso a Internet ni usa memoria adicional); sin conexión, no se muestra nada.
- **Caja de herramientas PC** (build `9961`): unos segundos después de abrirse, consulta la última caja de herramientas y el último firmware publicados. Si existe una caja de herramientas más reciente, una ventana ofrece abrir la página de descarga (una sola vez por versión). El aviso del firmware es solo informativo: la caja de herramientas no puede saber qué versión está flasheada en tu DMD, mira la versión en la página web del DMD. Para desactivar la comprobación: `"update_check": false` en `RecalBoxDMD_prefs.json`.
- **Web Installer**: la página muestra ahora la versión que va a instalar, y ese número se actualiza automáticamente a partir del propio archivo del firmware (el firmware lleva su propio número de versión).
- **Mantente informado**: en GitHub, *Watch → Custom → Releases* (o el feed de releases).

## 2026-10-03 (3) — Caja de herramientas PC build 9860: elegir los temas de Recalbox que instalar

- **Caja de herramientas PC** (build `9860`): tú decides qué temas de Recalbox van al DMD.
  - El **Modo 1** ahora pregunta si se activa el seguimiento de los temas de Recalbox (la nueva opción del firmware 2.35), y luego lista los temas instalados en tu Recalbox junto a los disponibles en GitHub, con casillas para marcar: **solo se copian los temas marcados**. Un tema ya **actualizado en la tarjeta SD** no se descarga ni se reescribe. ¿Recalbox inaccesible? Obtienes la lista completa de temas disponibles.
  - **Nuevo Modo 13 — Temas Recalbox** (categoría *DOWNLOAD FROM GITHUB*): descarga en la carpeta de trabajo los temas que elijas, con las mismas preguntas que el Modo 1.
  - **Nuevo Modo 12 — Gestión de temas** (categoría propia, se lanza con INICIAR): compara GitHub, los temas instalados en tu Recalbox y la **tarjeta SD del DMD**, señala los temas obsoletos o nunca convertidos, los actualiza y convierte los que GitHub no ofrece. La lista se rellena sola al abrir, con un botón *Actualizar*.
  - El panel de copia a la tarjeta SD ahora preselecciona la unidad llamada **RECALBOXDMD**; su botón *Iniciar la copia* sigue visible tras el Modo 13; el menú Avanzado es más compacto (el botón Salir quedaba cortado). La pestaña Ayuda documenta los nuevos modos.
- **Para tener toda la función**: firmware **2.35** (casilla para activar o no los logos de temas) + esta caja de herramientas. El paquete de 8 temas se mantiene al día desde el hub de temas de Recalbox mediante una comprobación semanal automática en GitHub.

## 2026-10-03 (2) — Firmware v2.35: una casilla para los logos de los temas de Recalbox

- **Firmware** (v2.34 y v2.35): nueva sección **«Tema de Recalbox»** en la página web (*Pantalla y listas*) con una casilla **«Seguir el tema de Recalbox»**, marcada por defecto (mismo comportamiento que en la v2.33). Desmarcada, el DMD muestra siempre los logos por defecto. El tema anunciado por Recalbox se recuerda: volver a marcar la casilla lo aplica al instante. El ajuste se guarda en `config.ini` (`feat_theme_follow=`).
- **Corrección**: cuando el tema cambia **mientras se reproduce una animación**, ahora se carga el índice de logos del tema (`_index.bin`) (antes se omitía por falta de un bloque de memoria libre suficientemente grande, y un logo ausente del tema tardaba cerca de 1 segundo en volver al logo por defecto).
- **Nada que cambiar en la Recalbox**: el `dmd_udp_resync.py` v6 de la v2.33 sigue siendo el correcto. La instalación de los paquetes de temas desde la caja de herramientas de PC llegará con su próxima versión.

## 2026-10-03 — Firmware v2.33: logos de los temas de Recalbox en el DMD

- **Firmware** (v2.33): el DMD ahora puede mostrar los **logos de sistema del tema seleccionado en Recalbox** (Midnight, Recalbox Next, Dashboard-X...) en lugar de los logos por defecto. Los scripts de Recalbox envían el nombre del tema; el firmware busca `/systems/_defaults/_themes/<tema>/<sistema>.raw565` en la tarjeta SD y, si el logo no está, vuelve al logo por defecto. Un pequeño archivo `_index.bin` por tema evita búsquedas lentas de logos ausentes. Sin carpeta de tema en la SD = no cambia nada.
- **Scripts de Recalbox**: `dmd_udp_resync.py` v6 (en `tools/recalbox_scripts/dmd_helpers/`) envía el tema al DMD al arrancar, al cambiar de tema y tras cada reinicio del DMD. **Actualice este script en su Recalbox** para que la función funcione.
- **Tarjeta SD**: los logos por defecto de `carte SD/systems/_defaults/` se regeneraron a partir de los logos vectoriales (SVG) de Recalbox, y hay un **paquete de logos de temas** (8 temas, variantes inglés/francés/español) en `carte SD/systems/_defaults/_themes/`: copie los temas que use en el mismo lugar de su tarjeta SD. La instalación de este paquete por el toolkit (Modo 1) y la ventana de actualización llegarán con la próxima versión del PC Toolkit.

## 2026-09-30 — Herramienta PC: tarjeta SD reconocida por Windows pero ausente de la herramienta

- **Herramienta PC** (build `8056`): corregida la detección de la tarjeta SD (Modos 1, 6 y 8). Algunas tarjetas que Windows ve como una unidad extraíble FAT32 normal **faltaban en la lista sin ningún mensaje**: la herramienta pedía las unidades a PowerShell, y cualquier fallo de lectura (carácter con acento en el nombre del volumen, arranque lento de PowerShell, error de WMI) daba una lista vacía en silencio. Ahora la salida se lee en UTF-8, la espera es mayor y, si PowerShell sigue fallando, la herramienta **consulta directamente a Windows** (llamada Win32 nativa) en lugar de rendirse.
- **Si tu tarjeta sigue sin aparecer**: pulsa *Actualizar* en la ventana de unidades e indica la letra, el sistema de archivos y el tamaño que muestra Windows.

## 2026-09-27 — Firmware v2.32: se acabaron los reinicios en bucle al arrancar con una playlist muy larga

- **Firmware** (v2.32): corregido un **reinicio en bucle nada más arrancar** cuando la playlist elegida es muy larga (varias decenas de miles de líneas). La reconstrucción de la caché de la playlist ocupaba el procesador el tiempo suficiente para disparar el watchdog del ESP32, que reiniciaba el DMD antes de guardar la caché — y cada reinicio volvía a empezar. Ahora la reconstrucción deja respirar al sistema con regularidad: probado con una playlist de 23 842 líneas, la caché se construye una vez (unos cincuenta segundos, con el reloj de arena en pantalla) y se reutiliza al instante en los arranques siguientes.
- **Si su DMD está atascado en este bucle**: flashee la v2.32 con el Web Installer o, mientras tanto, ponga la tarjeta SD en un PC y haga que `playlist=` en `config.ini` apunte a una playlist más corta.

## 2026-09-26 (2) — Scripts de Recalbox: dos copias del mismo script podían ejecutarse a la vez

- **Scripts de Recalbox** (`dmd_helpers/singleton_lock.sh`, compartido por `marquee`, `dmd_score` y `dmd_achievement`): corregida una carrera poco frecuente en el bloqueo «una sola copia a la vez». Durante una ráfaga de eventos de EmulationStation (los scripts se relanzan en cada evento), una copia nueva podía tomar el bloqueo de una copia que acababa de arrancar, y **ambas seguían ejecutándose** — mensajes duplicados o desordenados en el DMD. Medido en una Recalbox Raspberry Pi muy cargada: 1 ráfaga de 40 antes, 0 después. La comprobación también es más ligera (ya no se lanza ningún proceso en cada relanzamiento de EmulationStation).
- **Para actualizar**: ejecute el Modo 9 del Toolkit PC (instala los scripts desde GitHub) y reinicie la Recalbox.

## 2026-09-26 — Toolkit PC: imágenes animadas de juegos de vuelta en la navegación rápida, Modo 4 en una carpeta plana

- **Toolkit PC** (build `8055`): **corregida una regresión del build 8053** — la caché de sistemas marcaba todos los sistemas como «imagen fija», así que el DMD ya no probaba nunca la imagen animada (`.raw565pack`) de un juego en la navegación rápida. El tipo de cada sistema (fijo, animado o ambos) vuelve a deducirse de sus **imágenes de juegos**, subcarpetas incluidas; las imágenes aún no convertidas cuentan como lo que serán (`.png` = fija, `.gif` = animada), así que el Modo 7 sigue funcionando justo después de un Modo 3. La entrada del 2026-09-24 más abajo era errónea en este punto: el tipo no viene de `systems/_defaults/`.
- **Toolkit PC**: el **Modo 4** convierte ahora las imágenes colocadas directamente en la carpeta elegida (sin subcarpeta de sistema) — antes indicaba «0 PNG, 0 GIF» sin ningún error. Se escriben en `systems/<nombre de la carpeta>/`.

## 2026-09-24 — Toolkit PC: caché de sistemas corregida, carpetas por defecto de los Modos 2/3/6/7/11

- **Toolkit PC** (build `8053`): corregido el **Modo 7**, que indicaba «0 sistemas encontrados» en una carpeta cuyas imágenes de juegos aún no están convertidas (por ejemplo justo después de un Modo 3). El tipo de cada sistema (imagen fija, animación o ambas) se lee ahora de su imagen por defecto en `systems/_defaults/`, exactamente como hace el firmware del DMD — antes se deducía por error de las imágenes de juegos de la carpeta del sistema. También se aplica al Modo 1. La caché de sistemas solo lista las carpetas de sistemas realmente presentes (más `default`), nunca más de lo que el DMD puede guardar.
- **Toolkit PC**: el indicador «lento» de la caché de sistemas cuenta también las imágenes aún sin convertir (un `.png` cuenta como su futuro `.raw565`, un `.gif` como su futuro `.raw565pack` + `.meta`): una carpeta grande como `mame/S` queda marcada como lenta incluso antes de la conversión.
- **Toolkit PC**: los Modos 2, 3 y 11 abren la carpeta de trabajo al terminar; los Modos 6 y 7 apuntan por defecto a la carpeta `systems` de la carpeta de trabajo si existe (una carpeta elegida a mano se conserva).

## 2026-09-23 (2) — Toolkit PC: diseño del Modo 9 corregido, limpieza de scripts

- **Toolkit PC** (build `7951`): los botones Pausar / Reanudar / Saltar / Parar del marco Progreso ya no desaparecen por debajo de la ventana durante el Modo 9 (se desplazaban al aparecer el texto de resultado). El marco Progreso conserva siempre su sitio, el resultado del Modo 9 tiene una altura fija y la descripción del Modo 9 es más corta (ahora menciona la copia de los `.hi`).
- **Toolkit PC**: tras instalar los scripts, el mensaje pide **reiniciar la Recalbox** — reiniciar solo EmulationStation deja funcionando los scripts antiguos.
- **Scripts de Recalbox** (`dmd_score` v54, `dmd_achievement` v8): eliminados restos de código MQTT (el DMD ya no usa MQTT); el registro del puente de RetroAchievements es ahora `dmd_achievement.log`. Sin cambios de comportamiento. Reinstala con el Modo 9 y reinicia la Recalbox.

## 2026-09-23 — Récords independientes de la versión de MAME, tablas verificadas de MAME corregidas

- **Scripts de Recalbox** (`dmd_hiscore_verified.py` v2): corregidas las tablas de récords verificadas a mano **que nunca se mostraban en los juegos MAME** — la búsqueda usaba el nombre del sistema (`mame`) mientras que las claves llevan la versión de MAME (`mame0278_…`). Unos 2270 juegos MAME muestran ahora su tabla cuando no existe un `.hi` real. Reinstala los scripts con el Modo 9.
- **Scripts de Recalbox** (`dmd_hiscore_generic.py` v6): la carpeta de récords de MAME ya no está fija en el código — el script usa el núcleo MAME que Recalbox ejecuta realmente (`mame.core` en `recalbox.conf`, si no la carpeta donde MAME escribió por última vez). Un futuro núcleo MAME no requiere actualizar el script.
- **Toolkit PC** (build `7651`): los `.hi` de MAME se copian en la carpeta del núcleo MAME en uso en la Recalbox (misma regla), en lugar de una carpeta `mame0278` fija. Un `.hi` existente sigue sin sobrescribirse nunca.
- **Datos**: en [`tools/hiscore_recalbox/`](tools/hiscore_recalbox/), los archivos MAME pasan a `hi/mame/hiscore/` (sin versión) y el Toolkit usa un nuevo `hiscore_hi_pack_v2.zip`; el zip antiguo se mantiene para el build 7550.

## 2026-09-22 — La caja de herramientas copia los archivos de récords, nueva carpeta de datos

- **Toolkit PC** (build `7550`): **el Modo 1 y el Modo 9 ahora también copian los archivos de récords (`.hi`)** — unos 3000 archivos de FBNeo y MAME 0.278 — en `/recalbox/share/saves` de la Recalbox, para que el DMD tenga puntuaciones que mostrar de juegos nunca jugados. **Un `.hi` ya presente en la Recalbox nunca se sobrescribe**; solo se añaden los que faltan. Por el recurso compartido de red, con SSH como alternativa. Las tablas de récords (JSON) ya se instalaban con los scripts.
- **Toolkit PC**: la pestaña Ayuda menciona ahora la copia de los `.hi` (3 idiomas).
- **Docs / datos**: nueva carpeta [`tools/hiscore_recalbox/`](tools/hiscore_recalbox/) — 3161 archivos `.hi` (FBNeo 2491, MAME 0.278 670), los dos archivos JSON de récords, un manifiesto de sumas de comprobación y un README, listos para entregar al equipo de Recalbox. La tabla `verified_default_scores.json` se actualiza (3941 entradas: 2277 mame0278 + 1664 fbneo); reinstala los scripts con el Modo 9 para obtenerla.

## 2026-09-20 (2) — Modo Visual Pinball (VPX) sin reinicio, nueva página de inicio de la configuración web, opciones de reposo de Recalbox

- **Firmware**: nuevo **Modo Pinball (VPX)** — una mesa de Visual Pinball lanzada desde Recalbox se muestra en directo en el DMD (protocolo ZeDMD-WiFi, plugin DMDUtil en el lado de Recalbox). **Sin reinicio del DMD**: cambia sobre la marcha al lanzar la mesa y vuelve a la normalidad al terminar la partida (o unos 5 s después del último fotograma). Mientras corre la mesa, la playlist y las pantallas de Recalbox («RecalBox conectada»…) quedan suspendidas para no dibujar nada encima. Desactivado por defecto; el brillo se restaura al salir. Por ahora solo probado con mesas 128×32.
- **Firmware**: para hacerle sitio se retocó el presupuesto de memoria — un descompresor zlib mínimo integrado (solo en pila) sustituye al anterior, más pesado, los búferes solo se reservan si el modo está activado, y el índice de sistemas/juegos en memoria se redimensionó (300 → 160 entradas; una línea de log lo indica si una colección enorme alcanza el límite). La memoria libre gana unos 12 KB.
- **Configuración web**: el menú principal (página de inicio) se abre ahora con el marco **Pantalla** — brillo, arranque silencioso e interruptor **Modo Pinball (VPX)**. Su botón Guardar muestra una confirmación en la línea 2 del DMD. La página Pantalla conserva las opciones de las superposiciones en juego.
- **Firmware**: el título de arranque del DMD muestra ahora la **versión real del firmware** (p. ej. `RawEdition v2.31`) en lugar de un `v2.0` fijo; la insignia del README y el Web Installer muestran el mismo número.
- **Firmware + script de Recalbox**: la opción Modo Pinball **autoriza** ahora un nuevo script de Recalbox, `dmd_vpx_config`, a comprobar y escribir los ajustes de Visual Pinball que necesita el DMD (DMDUtil / ZeDMD WiFi, AlphaDMD) en `VPinballX-configgen.ini` en cada arranque de la Recalbox y después de cada partida — nunca mientras corre una mesa, y sin sobrescribir una IP que hayas escrito. Sin marcar, el script no hace nada. Un aviso en la burbuja de ayuda de la opción (config web) lo indica. Requiere reinstalar los scripts con el Modo 9.
- **Firmware**: corregido el modo Pinball en mesas coloreadas (Serum) — las grandes actualizaciones de color se perdían en parte, con fondos dibujados unos sobre otros y textos ausentes. El emisor parte un mensaje en dos paquetes UDP cuando supera 1400 bytes; el DMD ahora reensambla esos mensajes en vez de descartarlos. Las mesas coloreadas (Diner…) se muestran correctamente.
- **Firmware**: corregida la ausencia de las superposiciones hi-score / info del juego / descripción cuando el DMD se enciende *antes* que la Recalbox (solo reiniciar el DMD lo arreglaba) — el DMD reenvía ahora sus ajustes a la Recalbox en la primera respuesta tras el arranque o tras un corte.
- **Docs**: las mesas antiguas con display de segmentos (alfanumérico) requieren activar el plugin VPX **AlphaDMD** en el lado de Recalbox — ver el README (sección Pinball). Probado con 8 mesas: 6 funcionan; dos (Black Hole, Farfalla) tienen una disposición de display que ese plugin no soporta.
- **Firmware**: corregida la pantalla *RecalBox conectada* que aparecía con la Recalbox apagada (y luego se sustituía por *RecalBox sin conexión*) tras «Reanudar DMD», el botón Guardar de la página de inicio o al salir del modo Pinball — ahora solo aparece cuando la Recalbox ha respondido de verdad.
- **Configuración web**: un botón **Inicio** figura ahora en primer lugar en la barra de menú de todas las páginas de configuración (Pantalla, Playlist, Wi-Fi y BT, Reloj, Medios).
- **Configuración web**: nueva sección **Reposo de Recalbox** — durante los salvapantallas «demos de juegos» / «clips de vídeo de juegos», elige entre seguir el logo del juego (como antes, por defecto) o la playlist simple, como los demás reposos.
- **Scripts de Recalbox** (`marquee` v54, `dmd_score` v53): las opciones de reposo anteriores y una salida inmediata del Modo Pinball al terminar una partida. Reinstala los scripts con el Modo 9 para tenerlos.
- **Docs**: el README (3 idiomas) documenta el Modo Pinball, la página de inicio y las nuevas claves de `config.ini` (`feat_vpinball_dmd`, `feat_demo_follow`, `feat_clip_follow`).
- **Toolkit PC** (build `7449`): la pestana Ayuda es ahora un manual de uso real (primer arranque, Modo 1 paso a paso, cada modo de la pestana Avanzado, pestana Playlist, scripts de Recalbox incluido `dmd_vpx_config`, resolucion de problemas) en lugar de una copia del README; sin menciones a MQTT.

## 2026-09-20 — IP del DMD descubierta automáticamente, Toolkit PC adaptado al DPI de Windows, imagen shuffle instalada, renombrado de etiqueta SD restablecido

- **Scripts de Recalbox**: corregido el DMD que se quedaba atascado en su playlist de reposo durante una partida — los scripts tenían la dirección IP del DMD escrita a fuego (`192.168.0.51`) y hablaban al vacío en cualquier red donde el DMD tuviera otra dirección. Ahora usan la dirección desde la que el DMD se anuncia realmente (recurren al valor antiguo mientras no se haya visto ninguna). Nace de un informe real de un probador.
- **Firmware**: el renombrado de la etiqueta de la tarjeta SD vuelve a estar activo — se había quedado desactivado tras una sesión de diagnóstico.
- **Toolkit PC**: toda la interfaz sigue ahora la escala de pantalla de Windows (125 %, 150 %...) y no solo las fuentes — al 125 % en una pantalla 4K la parte inferior de la ventana (la sección Progreso) quedaba cortada. Se aplica al volver a iniciar sesión si la escala se acaba de cambiar.
- **Toolkit PC**: el número de build se muestra ahora en la barra de título de la ventana (actualmente `7349`), para saber fácilmente qué versión usa alguien.
- **Toolkit PC**: el Modo 9 recuerda ahora reiniciar EmulationStation tras instalar los scripts de usuario — el menú *Scripts de usuario* sigue en gris hasta que EmulationStation vuelve a leer sus scripts al arrancar.
- **Toolkit PC**: la creación de la tarjeta SD instala también la imagen de interferencia CRT del modo shuffle (`_shuffle.raw565pack` + `_shuffle.meta`); antes estos dos archivos se omitían y el DMD mostraba una pantalla vacía en modo shuffle. Si tu SD se creó con un build anterior, copia esos dos archivos desde `carte SD/systems/_defaults/` a `systems/_defaults/` en la tarjeta.
## 2026-09-14 — MQTT eliminado por completo, crash del watchdog corregido, IP fija opcional, página de FAQ

- **Firmware**: el subsistema MQTT (código de conexión/tarea, ~800 líneas) ahora se ha eliminado por completo del código fuente — no solo desactivado por defecto como el día anterior. Si tenías algo conectado a los antiguos topics MQTT del DMD, consulta [UPGRADING.md](UPGRADING.es.md) para saber qué implica.
- **Firmware**: corregida una pantalla de "RecalBox conectada" que podía aparecer incluso con la Recalbox apagada — antes se activaba con el simple ENVÍO de un mensaje UDP, sin confirmación de que realmente se hubiera recibido; ahora espera una respuesta real antes de mostrarse.
- **Firmware**: corregido un crash real — una simple visita normal a la página de configuración web podía, en ocasiones, activar el watchdog por hardware del ESP32 y forzar un reinicio (`WebServer::_parseRequest()` podía quedarse esperando activamente hasta 5 segundos sin ceder el control, justo al límite de la ventana de 5 segundos del propio watchdog de la plataforma). Corregido y confirmado en hardware real: 300 solicitudes rápidas reproduciendo exactamente el patrón que antes lo hacía fallar, cero fallos.
- **PC Toolkit**: el paso de configuración WiFi del Modo 1 ahora también puede establecer una IP fija en el DMD (opcional, desactivado por defecto) — incluye una advertencia explícita contra configurar a la vez una reserva DHCP en el router Y una IP estática en el DMD (puede causar problemas de conexión reales), y rellena previamente los campos de red a partir de la configuración de este PC para reducir el riesgo de errores de escritura.
- **PC Toolkit**: corregido un falso error de "no se puede conectar con la Recalbox" en el Modo 1 incluso con la IP correcta — la comprobación de accesibilidad solo intentaba una conexión TCP directa al puerto SMB, que algunas reglas de firewall/antivirus bloquean para un proceso no reconocido, aunque el propio cliente SMB del Explorador de Windows accede sin problema al mismo recurso compartido; ahora recurre a un intento real de acceso al recurso compartido (lo mismo que hace el Explorador) antes de rendirse.
- **PC Toolkit**: intento de corrección para la desaparición de la parte inferior de la interfaz (la sección de Progreso) en pantallas de alta resolución (reportado por un usuario en una pantalla 4K al 125% de escala) — informes posteriores mostraron que no cubría todos los casos; hay una corrección adicional en curso.
- **Docs**: nueva página dedicada de [FAQ y solución de problemas](FAQ.es.md) — sensibilidad a la alimentación USB (brillo frente a consumo de corriente), notas sobre la revisión del chip ESP32, calidad de la tarjeta microSD, bucles de configuración WiFi, orientación sobre la IP fija, y más — enlazada desde la sección de solución de problemas del README.

## 2026-09-13 — MQTT → UDP: fusión de `dev/dmd-udp-transport` en master

- **Firmware**: el enlace en tiempo real entre Recalbox y el DMD pasa de **MQTT a UDP** — el transporte anterior chocaba con un muro a nivel de plataforma, dentro de la pila TCP/IP del ESP32 (un `TCP_SND_BUF` fijo de unos 5,7 KB, grabado en el core de Arduino precompilado, sin ninguna palanca posible a nivel de aplicación) que podía bloquear un `SUBSCRIBE` MQTT varios segundos tras una reconexión; UDP no tiene ese apretón de manos que bloquear. El soporte MQTT todavía estaba presente en el firmware en ese momento, desactivado por defecto, como vía de reversión — eliminado por completo al día siguiente, ver arriba.
- **Firmware**: caza de varios meses a un congelamiento de recepción UDP severo reportado históricamente (12 a 90s+) — nunca reproducido tras una campaña de instrumentación intensiva (sonda activa de congelamiento, medición del peor caso por llamada, tráfico real sostenido), aunque en el camino aparecieron y se corrigieron cerca de diez errores reales sin relación (ver abajo). Conclusión actual: los reportes originales eran muy probablemente un efecto colateral benigno de un umbral de detección demasiado agresivo frente a la pérdida normal de paquetes UDP, no un congelamiento real de recepción — detallado en `DECISIONS.md`.
- **Firmware**: corrige una falsa alerta de "Recalbox fuera de línea" disparada por la pérdida de un solo paquete UDP (normal y esperado en UDP) — ahora exige dos pérdidas consecutivas antes de avisar.
- **Firmware**: corrige la resincronización tras reconexión, que podía quedarse atascada en el modo de repliegue en caché (`MODE_PNG`) en lugar de ponerse al día con el estado real de Recalbox.
- **Firmware**: corrige "Reanudar DMD" (página de configuración web), que forzaba siempre la playlist de espera sin importar lo que Recalbox estuviera haciendo realmente (en juego, demo, gameclip...) — una comprobación obsoleta de la era MQTT dejaba la rama correcta inalcanzable desde el cambio a UDP; ahora resincroniza el estado real, igual que lo hace una reconexión.
- **Firmware**: reduce el número de aperturas SD por cambio de juego (hasta 6 antes, tan solo 1 en el mejor de los casos ahora) al recordar cuál de las dos convenciones de nombres de carpeta usa la tarjeta SD en lugar de probar ambas cada vez — también reduce la exposición a un raro fallo de asignación de memoria dentro del controlador del sistema de archivos SD; se añadió un reintento automático para la variante recuperable de ese mismo fallo.
- **Scripts de Recalbox**: corrige un proceso zombi del round-robin de hi-score que podía sobrevivir a un despertar del salvapantallas y seguir dibujando una puntuación antigua sobre el marquee indefinidamente.
- **Scripts de Recalbox**: corrige el modo `gameclip`/demo, que mostraba la playlist genérica en lugar del marquee del propio juego del clip (resto de una solución alternativa de la era MQTT que lo había desactivado en exceso).
- **Documentación**: el master anterior queda archivado como `archive/mqtt-pre-udp-transport-final` — último estado del proyecto antes de este cambio de transporte, conservado para poder volver atrás.
- **Marca**: la edición de firmware del proyecto se renombra **Raw565 Edition → RawEdition v2.0** (el formato de píxeles `raw565` en sí, y todo lo que se basa en él, no cambia — solo cambian el nombre de producto y la insignia de versión).

## 2026-09-06 — `dev/core-reassignment` fusionada a master: superposiciones en juego, Challenge RB, pestaña Playlist

La fusión más grande en la historia del proyecto — meses de trabajo en una rama separada, reconciliados con todo lo publicado en master mientras tanto, y luego probados punto por punto (cada conflicto resuelto y vuelto a probar individualmente) antes de llegar aquí. ¿Ya usas una versión anterior? Consulta **[UPGRADING.es.md](UPGRADING.es.md)**.

- **Firmware**: nuevo **sistema de superposiciones en juego** — mientras un juego está realmente en marcha, el panel puede alternar automáticamente el marquee con el verdadero **Hi-Score de MAME/FBNeo** (manifiesto comunitario, ~2758 juegos, decodificado desde el propio archivo de puntuación guardado por el emulador, sin lectura de RAM en vivo), la **Info del juego** (descripción/género/desarrollador/año desde `gamelist.xml`), los **RetroAchievements** desbloqueados, y la clasificación mensual del **Challenge** oficial de Recalbox. Totalmente pasivo en el lado del DMD — toda la lógica de tiempos vive en los scripts del lado de Recalbox, el firmware simplemente muestra lo que se le envía y vuelve solo al marquee con su propio temporizador local, para que un script lento o fallido nunca pueda dejar el panel bloqueado. Ver la [sección dedicada del README](https://github.com/shan-aya/RecalBoxDMD/blob/main/README.es.md#superposiciones-en-juego--hi-score-info-del-juego-logros-y-challenge-rb).
- **Caja de herramientas de PC**: el **Modo 9** (y la instalación automática integrada en el Modo 1) ahora también instala los scripts de Hi-Score/Info del juego/Logros/Challenge (`dmd_helpers/`) y limpia los nombres de scripts antiguos de una instalación anterior — antes solo el paso de preparación separado del Modo 1 se encargaba de esto, no el propio Modo 9.
- **Caja de herramientas de PC**: el indicador «lento» del sistema de máscara (**«L»**, activa la pantalla de espera en colecciones enormes) ahora se calcula **por subcarpeta alfabética («bucket»)** en lugar de por sistema entero — un sistema con una subcarpeta grande y varias pequeñas ya no penaliza innecesariamente a las pequeñas. El umbral por defecto de la pestaña Ajustes cambia en consecuencia (5000 → 800, vuelve a tener sentido ahora que se aplica por bucket).
- **Caja de herramientas de PC**: **pestaña Playlist** — crea tus propias rotaciones en modo atracción combinando el pack de 600 GIFs y tus propios GIFs (arrastra una carpeta del PC); ahora también posible **en pleno Modo 1**, antes incluso de copiar la carpeta de trabajo a la tarjeta SD, y no solo después desde una tarjeta ya insertada.
- **Caja de herramientas de PC**: el idioma de la interfaz por defecto ahora es el del **sistema Windows** en el primer inicio (en lugar de siempre inglés) — una elección explícita en la pestaña Ajustes sigue teniendo siempre prioridad después.
- **Caja de herramientas de PC**: varios errores encontrados probando la fusión en vivo — un panel de «copia a SD» que quedaba visible podía empujar la barra de Progreso fuera de la ventana fija en algunos modos de la pestaña Avanzado, el sorteo aleatorio de tema podía caer en el tema «default» sin más, y cerrar la app en pleno proceso de añadir GIFs propios (paso de playlist del Modo 1) ahora retoma el proceso en lugar de cerrar la aplicación.
- **Firmware / MQTT**: los 12 topics separados `marquee/cmd/*` se consolidaron en un único topic `marquee/cmd` (payload compacto `CMD=/ARG=`) — reduce el número de suscripciones MQTT por (re)conexión de 12 a 2, limitando la exposición a una condición rara de la pila WiFi del ESP32 en la que una suscripción podía silenciosamente no salir nunca del dispositivo.

## 2026-08-19 — Detección de unidades extraíbles y posicionamiento de ventanas emergentes

- **Caja de herramientas de PC**: corregida la detección de tarjeta SD que fallaba silenciosamente en las builds recientes de Windows 11 — el listado de unidades dependía por completo de `wmic.exe`, retirado por defecto por Microsoft en las versiones recientes de Windows 11; un usuario veía su tarjeta SD en el Explorador de Windows pero nunca aparecía en la herramienta (Modo 1/6/8), sin ningún mensaje de error. La detección ahora pasa por `Get-CimInstance` (PowerShell), conservando la antigua llamada a `wmic` solo como último recurso para entornos poco habituales.
- **Caja de herramientas de PC**: corregidas varias ventanas emergentes (fin de copia, selección de unidad de tarjeta SD, confirmación de cierre) que aparecían fuera de pantalla o fuera de la ventana principal, sobre todo en configuraciones multi-monitor. Doble causa: la ventana principal nunca tenía una posición explícita al iniciar (ahora centrada explícitamente en la pantalla primaria al arrancar), y las builds `.exe`/`.msi` compiladas carecían de un manifiesto de Windows que declarara conciencia de DPI — presente de forma nativa al ejecutar desde el código fuente Python, pero ausente por defecto en la salida de PyInstaller/cx_Freeze, lo que podía falsear las coordenadas de ventana reportadas por Windows. El centrado de las ventanas emergentes ahora también se confina al monitor real que Windows reporta para la ventana principal, en lugar del tamaño de pantalla primaria que es lo único que Tk conoce.

## 2026-08-16 — Imágenes de sistemas/géneros multilingües (FR/ES)

- **Caja de herramientas de PC**: el pack de respaldo `systems/_defaults` (insignias de género, pseudo-sistemas como Favoritos/Últimos Jugados/Portados/Todos los Juegos) ya está disponible en **francés y español**, 60/60 cada uno — el icono se conserva píxel por píxel (vectorizado, no solo ampliado), solo el texto se ha vuelto a renderizar y traducir. Los géneros aún no traducidos simplemente quedan en inglés, nunca falta ninguno.
- **Caja de herramientas de PC**: nuevo selector de **idioma de las imágenes de sistemas** (EN/FR/ES, con vista previa comparativa lado a lado) tanto en el Modo 1 (pipeline automático) como en el Modo 2 (pestaña Avanzado, descarga solo de `_defaults`) — `download_defaults()` siempre descarga primero el conjunto base en inglés (respaldo garantizado) y luego superpone los archivos traducidos del idioma elegido.
- **Caja de herramientas de PC**: el Modo 2 ahora siempre ofrece la galería de imagen de respaldo (cerrarla sin elegir vuelve al visual predeterminado del proyecto) en lugar de una pregunta sí/no condicionada a "aún no definido"; también se eliminaron los popups de confirmación tras elegir una (la elección ya es visible/se aplica de inmediato).
- **Caja de herramientas de PC**: corregido un problema real de lentitud en `_parallel_download_batch()` — `urlretrieve()` no tenía timeout, así que una sola conexión atascada dentro del pool de 16 hilos podía bloquear su hueco indefinidamente; ahora se establece un timeout de socket acotado durante el lote.
- **Recursos del firmware**: 15 logotipos de sistemas/géneros añadidos a `_defaults` — 10 que faltaban respecto al conjunto oficial de logos de Recalbox, más 5 incorporaciones muy recientes del canal alpha de Recalbox (Cassette Vision, EXL 100, ST-V, Vircon32, y el nuevo pseudo-sistema **Challenges**).

## 2026-08-13 — Preparación del lanzamiento público

- **Documentación**: reescritura completa del README en inglés/francés/español — capturas de pantalla, imágenes reales del dispositivo, referencia de modos, guía de hardware.
- **Firmware**: [instalador web](https://shan-aya.github.io/RecalBoxDMD/) — flashea el ESP32 directamente desde Chrome/Edge, sin Arduino IDE.
- **Caja de herramientas de PC**: instalador de Windows (`.exe` vía Inno Setup) y `.msi` (vía cx_Freeze), además de un `install_and_run.bat` de un clic para ejecutar desde el código fuente.

## 2026-08-11 — Vistas previas en vivo, pack de GIFs y acordeón de la pestaña Avanzado

- **Firmware / Config web**: elegir un tema de reloj o mover el control de brillo en la página de config web ahora **se muestra al instante en el panel físico**, antes incluso de guardar.
- **Firmware**: corrección del error «Reanudar DMD» ignorado mientras una vista previa de tema de reloj seguía activa; registro de diagnóstico del motivo del último reinicio al arrancar.
- **Caja de herramientas de PC**: los 8 radios planos de la pestaña Avanzado reorganizados en **5 categorías plegables** (descargas de GitHub / Gamelist / Imágenes / Cachés / Scripts); se añadieron el **Modo 10** (definir/generar la imagen de respaldo global) y el **Modo 11** (descarga en un clic del pack de ~600 GIFs); el umbral «L» de sistemas lentos pasó a ser un valor ajustable en la pestaña Configuración en vez de una constante fija.

## 2026-08-09 – 2026-08-10 — Ronda de estabilidad en hardware real

- **Firmware**: varias correcciones encontradas solo mediante pruebas directas en hardware, en torno a la máscara de sistemas lentos y la búsqueda rápida de juegos.
- **Caja de herramientas de PC**: el trabajo sobre el umbral del flag «L» comenzó aquí (ver arriba), motivado por diferencias reales de velocidad de tarjeta SD reportadas por usuarios.

## 2026-08-06 – 2026-08-07 — Estabilidad de memoria (heap)

- **Firmware**: dos correcciones independientes de fragmentación de memoria (un paso dedicado de generación de playlist, desactivación de la reconexión automática de WiFi) — sin incidentes después bajo pruebas reales intensivas, incluyendo un corte/reinicio del router en pleno uso.

## 2026-08-05 — Fusión de `dev/tous-txt-filter`

- **Caja de herramientas de PC**: herramientas de playlist y la base del banco de GIFs de GitHub fusionadas a la rama principal.

## 2026-08-03 — Revisión del flujo de primer arranque

- **Firmware / Config web**: la página de configuración de primer arranque / punto de acceso WiFi ampliamente reelaborada tras pruebas reales de primer uso.
- **Caja de herramientas de PC**: actualizaciones correspondientes en el selector de imagen de respaldo y en los popups relacionados con mensajes de primer uso/reinicio.

## 2026-08-01 – 2026-08-02 — La reescritura de `cache_master_gifs`

- **Firmware + Config web + Caja de herramientas de PC**: reescritura en tres partes del pipeline de playlists de GIFs en torno a `cache_master_gifs.dat`, un índice maestro de todos los GIFs ya presentes en la tarjeta SD — acelera la navegación de carpetas en la página web Medios y la construcción de playlists en la pestaña Playlist de la caja de herramientas, y hizo mucho más fiables las subidas masivas desde la página web (ajuste de tamaño de búfer, serialización de subidas para evitar `ERR_INVALID_CHUNKED_ENCODING`).

## 2026-07-26 – 2026-07-29 — Ronda de depuración en hardware real

- **Firmware**: investigaciones sobre el uso de memoria y la conexión MQTT en hardware real; varias regresiones encontradas y corregidas de este modo.
- **Caja de herramientas de PC**: el Modo 9 (instalar scripts de Recalbox) reforzado tras diagnosticar un caso real de fallo SMB/inicio de sesión de invitado en una Recalbox real.

## 2026-07-22 – 2026-07-23 — Pipeline del Modo 1 y detección de red

- **Caja de herramientas de PC**: `detect_recalbox_share()` (detección automática por NetBIOS de `\\RECALBOX\share`) y `resolve_recalbox_ip()`; el flujo de instalación de scripts de Recalbox reelaborado de principio a fin tras pruebas reales.

## 2026-07-20 – 2026-07-21 — Auditoría de traducción e instalador de scripts

- **Caja de herramientas de PC**: auditoría completa de traducción FR/EN/ES con paridad estricta de claves entre los tres idiomas; se lanzó el **Modo 9** — instala los scripts de usuario de Recalbox (puente marquee, recuperación WiFi, sincronización de config web) directamente por el recurso compartido de red de la Recalbox, sustituyendo un enfoque FTP anterior que la Recalbox de destino en realidad no soportaba.

## 2026-07-14 — 10º tema de reloj

- **Firmware**: «Level 1-1» — una recreación con scroll del primer nivel de Super Mario Bros — añadido como 10º tema de reloj.

## 2026-07-13 — Interfaz trilingüe

- **Firmware + Config web + Caja de herramientas de PC**: francés/inglés/español añadidos en todas partes — la página de config web del DMD y la caja de herramientas de Windows comparten el mismo idioma, enviado automáticamente al DMD al principio del Modo 1.

## 2026-07-11 — Imágenes de respaldo y detección de la versión de Recalbox

- **Caja de herramientas de PC**: selector de imagen de respaldo personalizada (elige qué se muestra cuando nada más coincide); se introduce el **selector «Versión de Recalbox»** (10.x / 9.x / legacy), para que la herramienta lea la etiqueta correcta de `gamelist.xml` (`<logo>`/`<thumbnail>`/`<image>`) y la carpeta de medios adecuada según tu configuración.

## 2026-07-10 — Llega la interfaz gráfica

- **Caja de herramientas de PC**: `RecalBoxDMD_GUI.py` v1 — una interfaz Tkinter que envuelve la herramienta de consola; copia a la SD reanudable tras una interrupción; refinamiento constante de diseño/UX en los días siguientes (pestaña Avanzado, panel de progreso, popup de exploración de la tarjeta SD).

## 2026-07-08 — Nace la caja de herramientas de PC

- **Caja de herramientas de PC**: versión base de `RecalBoxDMD_tool.py` (consola) — extracción de `gamelist.xml`, conversión PNG→raw565/GIF→raw565pack, construcción de la caché. El Modo 8 (verificación de imágenes faltantes) se lanzó desde el primer día.

## 2026-07-02 — Nace la página de configuración web

- **Firmware / Config web**: primera versión de la página de configuración en el navegador — FR/EN/ES con detección automática del idioma del navegador, tooltips en cada campo, subida/subida múltiple/eliminación de GIFs, regeneración automática de playlists, y el DMD pausándose con un mensaje de estado durante las operaciones de SD. Le siguió una serie densa de correcciones de fiabilidad el mismo día: evitar timeouts del watchdog en bucles largos de SD, workarounds de `mkdir`/`rmdir` para las peculiaridades de FAT32 de solo lectura, un mensaje de estado flotante persistente.

## 2026-07-01 — Llegan los temas de reloj

- **Firmware**: integración de `retro_clock` — 9 temas de reloj en pixel-art (Super Mario, Tetris, Pac-Man, Space Invaders, Pong, Neon, Matrix, Fire, Rainbow), sustituyendo el antiguo renderizador de dígitos simple.

## 2026-06-11 – 2026-06-29 — Primeros refuerzos

- **Firmware**: optimizaciones de renderizado raw565/raw565pack; subcarpetas alfabéticas `A..Z/#` añadidas específicamente para evitar las ralentizaciones de FAT32 a partir de ~800 archivos por carpeta; primer reloj multi-estilo con brillo configurable; corregido un error de bloqueo de playlist.

## 2026-06-10 — Nace el proyecto: el fork Raw565

- **Firmware**: fork de [RetroBoxLED de Jamyz](https://github.com/Jamyz/RetroBoxLED). El pipeline original de decodificación PNG/GIF se sustituye por un formato propio **raw565**/**raw565pack**, una **caché de juegos indexada por bigramas** (`games_cache.bin`), y la **máscara «L»** de sistemas lentos — la base que permite que un fullset MAME de 30 000 juegos se muestre en milisegundos, sin pantalla negra entre juegos.

---

*Las fechas provienen de las cabeceras de versión que se mantienen al principio de cada archivo fuente (`RecalBox_DMD.ino`, `web_config.h`, `RecalBoxDMD_tool.py`, `RecalBoxDMD_GUI.py`) — la convención interna de changelog del proyecto, condensada aquí para mayor legibilidad.*
