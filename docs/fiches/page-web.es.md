# 10. 🌐 La página web del DMD: visita guiada

[🇬🇧 English](page-web.md) · [🇫🇷 Français](page-web.fr.md) · **🇪🇸 Español**

> El DMD se configura desde un navegador, en un teléfono o un PC, sin instalar nada. Escriba su **dirección IP** (se muestra al arrancar). La página existe en francés, inglés y español (lista arriba a la derecha). Esta guía recorre las ocho páginas, una por una.

▶️ **Ver el vídeo**: <https://youtu.be/vPMAR-cS9hI?t=353>

<a name="ch1"></a>

## 1 · La página de inicio

![La página de inicio de la página web](img/page-web/es/accueil.png)

| Página | Qué se ajusta | Detalle |
|---|---|---|
| ⚙ Ajustes | versión y canal del firmware, colores, brillo, arranque, pinball, modo nativo | capítulo 5 |
| 💡 Pantalla | hi-score, info del juego, logros, reposo, tema de Recalbox | capítulo 6 |
| 💿 Playlist | playlist predeterminada, reproducción aleatoria, creación, temporadas | capítulo 7 |
| 📶 Wi-Fi | red, dirección fija, direcciones de las Recalbox | capítulo 8 |
| ✨ Widgets y Reloj | reloj, tiempo, marcadores, citas | capítulo 9 |
| 💿 Medios | carpetas de GIF y envío de archivos | capítulo 10 |
| 🔘 Botón | acciones del botón físico | capítulo 11 |
| 🩺 Diagnóstico | calidad del Wi-Fi y del enlace | capítulo 12 |

Una fila de botones en la parte superior de cada página permite pasar de una a otra.

<a name="ch2"></a>

## 2 · Mientras ajusta

La pantalla del DMD pasa a **modo configuración**: la playlist se detiene. Algunos ajustes tienen vista previa en directo (brillo, colores, reloj).

<a name="ch3"></a>

## 3 · Guardar

| Botón | Efecto |
|---|---|
| **Guardar** | conserva los ajustes |
| **Guardar y reiniciar** | conserva y reinicia, para lo que solo se aplica al arrancar |
| **Reiniciar** | reinicia |
| **▶ Reanudar DMD** | sale de la configuración y relanza la pantalla |

Los cambios hechos en varias páginas quedan pendientes y salen **juntos** al primer **Guardar**. Si pulsa **Reanudar DMD** sin haber guardado, un cuadro le propone guardar, salir igualmente o cancelar.

<a name="ch4"></a>

## 4 · Buenas costumbres

- **Una sola pestaña** a la vez: el DMD solo atiende una conexión.
- Nada de recargas en ráfaga.
- Página lenta: espere y reintente una vez.

<a name="ch5"></a>

## 5 · Ajustes

![La página Ajustes](img/page-web/es/reglages.png)

- **Canal del firmware**: la versión instalada y un botón para pasar de la versión **estable** a la versión **alpha** (y a la inversa). El DMD descarga el firmware del otro canal y luego reinicia.
- **Pantalla**: el **orden de colores** (véase la ficha de brillo y colores), el **brillo** con vista previa en directo en el DMD y el **programador de brillo** (casilla y luego **Configurar**).
- **Arranque y modos**: **arranque silencioso** (el DMD no muestra su dirección al arrancar), **modo Pinball (VPX)** y **alertas RetroAchievements de ES** (experimental).
- **Modo Recalbox nativo**: la casilla que cambia del funcionamiento por scripts al modo nativo (véase la ficha «Scripts o modo nativo»).

En la parte superior de la página, un aviso señala también una nueva versión del firmware y propone instalarla por Wi-Fi.

Detalles: [Brillo, programación y orden de colores](luminosite.es.md) · [Scripts o modo nativo](recalbox-native-mode.es.md).

<a name="ch6"></a>

## 6 · Pantalla

![La página Pantalla](img/page-web/es/affichage.png)

- **Hi-score / Info / RetroAchievements**: para cada contenido (hi-score, info del juego, descripción, logros), dos casillas: **En juego** y **Navegación** (cuando recorre los juegos). La Recalbox decide cuándo enviar: estas casillas solo **autorizan** o no cada tipo de contenido. Tres controles deslizantes ajustan la **repetición en juego**, la **repetición en navegación** («cada 3 ciclos», por ejemplo) y el **retardo de inmovilidad** antes de mostrar cuando se detiene en un juego.
- **Reposo de Recalbox**: lo que muestra el DMD durante los reposos «juego» de la Recalbox. Marcado (**Demos de juegos**, **Clips de vídeo de juegos**), se sigue el logo del juego mostrado en reposo. Desmarcado, el DMD reproduce su playlist y sus widgets o su reloj.
- **Tema de Recalbox**: **Seguir el tema de Recalbox** (el DMD muestra los logos de sistema del tema elegido en la Recalbox, si están en la tarjeta SD; desmarcado, usa siempre los logos por defecto), **Idioma prioritario** para un tema sin variante y **Logos reales de consolas** (elección de los temas que se usan).

<a name="ch7"></a>

## 7 · Playlist

![La página Playlist](img/page-web/es/playlist.png)

- **Lista predeterminada** y **Reproducción aleatoria**. Elegir una playlist activa automáticamente el fondo «Playlist de GIF» de la página Widgets.
- **Gestión de listas**: marque carpetas de GIF, dé un **nombre** y pulse **Generar lista**. También puede **editar** una playlist existente o **eliminarla**. La creación está pensada para carpetas con pocos archivos; para carpetas grandes, use el toolkit en el PC.
- **Listas de temporada**: una playlist ligada a un período que se repite cada año (fiestas del calendario o fechas libres). **Exclusiva**, sustituye a la playlist predeterminada; **mixta**, se añade a ella. **+ Añadir un período** y luego **Guardar períodos**.

<a name="ch8"></a>

## 8 · Wi-Fi

La página Wi-Fi sirve para elegir la red, fijar una dirección e indicar las direcciones de las Recalbox. Se describe en detalle en [Conectar el DMD al Wi-Fi](wifi-dmd.es.md), que también muestra la captura de la página.

<a name="ch9"></a>

## 9 · Widgets y Reloj

![La página Widgets y Reloj](img/page-web/es/widgets.png)

El DMD reproduce una **secuencia** cada vez que se activa el ciclo: un **espacio principal** (un único elemento entre los ajustados «en lugar de»), y luego los elementos ajustados «además de». El reloj es un widget como los demás.

- **Fondo**: la playlist de GIF, o solo los widgets (entonces no se reproduce ningún GIF).
- **Disparador del ciclo**: cada N GIF, o cada N minutos.
- **Los widgets**: reloj, fecha, efemérides, cuenta atrás, tiempo, marcadores en directo, ambiente (animaciones decorativas), citas y tres widgets alimentados por la Recalbox: desafío, recompensas y salud. Cada uno tiene un modo (desactivado, «en lugar de», «además de»), una duración, un botón **Vista previa** en el DMD y, según el widget, un botón de ajustes (**Ajustes del reloj**, **Lugar**, **Eventos**, **Equipos**, **Citas**).
- **Programación de widgets**: elegir los días y las horas de visualización de cada widget. **Restablecer duraciones** devuelve las duraciones originales.
- Abajo, un resumen del **ciclo** muestra lo que se reproducirá.

Cada widget tiene su propia ficha.

<a name="ch10"></a>

## 10 · Medios

![La página Medios](img/page-web/es/media.png)

- **Carpetas (/gifs/)**: la lista de carpetas de GIF de la tarjeta SD. Marque algunas para **eliminarlas**.
- **Subir GIF**: enviar archivos `.gif` desde el navegador a una carpeta existente, o a una carpeta nueva cuyo nombre escribe. Está pensado para pocos archivos: con muchos archivos la velocidad es lenta y hay riesgo de error de escritura, use el toolkit.

<a name="ch11"></a>

## 11 · Botón

![La página Botón](img/page-web/es/bouton.png)

Para activar el **botón físico**: casilla **Activado**, **pin (GPIO)** (21 por defecto), luego la acción de cada gesto (**pulsación corta**, **doble pulsación**, **pulsación larga**, **pulsación muy larga**) y los umbrales en milisegundos (1500 y 10000 por defecto). Un cambio de pin requiere reiniciar. Todo el cableado y las acciones están en [El botón físico](physical-button.es.md).

<a name="ch12"></a>

## 12 · Diagnóstico

La página **Diagnóstico** da la calidad del Wi-Fi (señal), del enlace con la Recalbox (dirección, pérdidas, latencia, jitter) y el estado del sistema, con un **informe** que se puede generar, copiar o descargar para pedir ayuda. Se describe con su captura en [Conectar el DMD al Wi-Fi](wifi-dmd.es.md), capítulo «Comprobar el enlace».

<a name="ch13"></a>

## 13 · 🥧 En una Raspberry Pi

¿Tiene un ESP32? Pase a la siguiente parte.

- Son las mismas páginas.
- La actualización se hace desde **Ajustes** → **Actualizar ahora** (aproximadamente 1 minuto, vuelta automática a la versión anterior si el arranque falla).

<a name="ch14"></a>

## 14 · ¿No funciona?

### El DMD ya no muestra nada

Es el modo configuración: pulse **▶ Reanudar DMD**.

### La página no se abre

Compruebe que está en la misma red que el DMD y que su dirección no ha cambiado.
