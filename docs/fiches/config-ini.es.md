# 33. 📄 config.ini: los ajustes en la tarjeta SD

[🇬🇧 English](config-ini.md) · [🇫🇷 Français](config-ini.fr.md) · **🇪🇸 Español**

> Todos los ajustes del DMD están guardados en un único archivo de texto, **`config.ini`**, en la raíz de la tarjeta microSD. Está comentado línea por línea. Esta guía explica su estructura, cada grupo de ajustes, qué conviene modificar a mano y qué hay que dejar en paz. (Válida para el firmware ESP32 estable 4.45; para la Pi, vea el final de la guía.)

▶️ **Ver el vídeo**: <https://youtu.be/a67crZAiOVI?t=111>

> La mayoría de los ajustes se cambian mucho más fácilmente desde la página web del DMD (guías «Página Ajustes», «Página Wi-Fi», «Widgets»…). El archivo sirve sobre todo para **resolver problemas**, para **copiar una configuración** de un DMD a otro y para algunos ajustes que no tienen casilla en la página web.

*Las capturas del archivo están en francés: el firmware escribe en francés los comentarios de `config.ini`, en todos los idiomas.*

## 1 · Modificarlo a mano

1. Apague el DMD, retire la tarjeta microSD y póngala en el PC.
2. Abra `config.ini` con el Bloc de notas (no con Word).
3. Cambie el valor deseado y guarde.
4. Vuelva a poner la tarjeta y encienda. **Un cambio hecho a mano solo se lee al arrancar**: si lo hace con el DMD encendido (por Wi-Fi, por ejemplo), reinícielo después.

Las reglas del archivo:

- Una línea que empieza por `#` es un comentario y se ignora.
- `1` = activado, `0` = desactivado.
- Una línea = `nombre=valor`, sin espacios alrededor del `=`.
- **No use ni `#` ni `;` en un valor**, contraseña Wi-Fi incluida: todo lo que siga se ignoraría.
- El archivo es texto simple, sin acentos en los comentarios (es intencionado).

![Inicio del config.ini: la cabecera, el idioma, el brillo](img/config-ini/fr/config_entete.png)

La cabecera que ve aquí es la que escribe el propio DMD. Recuerda las reglas anteriores.

## 2 · Lo que la página web hace con el archivo

En cada guardado desde la página web, el archivo se **reescribe por completo**:

- los **valores se conservan**;
- sus **comentarios se sustituyen** por los del DMD;
- las **líneas que la página no conoce se eliminan**.

Consecuencia: si añade a mano una línea personal, desaparecerá en el siguiente guardado web. Los ajustes «de uso» (por ejemplo `recalbox_ip`, `mqtt_event_topic`) sí son conocidos y se conservan.

Algunos ajustes (los «dirigidos», como elegir una playlist o un tema de reloj desde la pantalla o el toolkit) reescriben **solo su línea**: el resto del archivo y sus comentarios quedan intactos.

## 3 · Los ajustes, grupo por grupo

Los grupos están en este orden en el archivo. Los ajustes **«a mano»** son los que puede cambiar. Los marcados como **«memoria automática»** los escribe el DMD para recordar algo: **no los modifique**.

### Info, idioma, brillo

| Clave | Valores | Función |
|---|---|---|
| `info` | 0 / 1 | Muestra la información del juego en la pantalla. |
| `language` | `fr`, `en`, `es` | Idioma de la página web y de los textos del DMD. |
| `brightness` | 0 a 100 | Brillo en porcentaje. Se aplica desde el arranque, antes de la animación de inicio (corregido en la 4.33). |

### Funciones de Recalbox (lo que se muestra durante los juegos y la navegación)

Cada función tiene dos interruptores: **`_ingame`** (durante una partida) y **`_browse`** (mientras recorre la lista de juegos).

| Claves | Función |
|---|---|
| `feat_hiscore_ingame` / `feat_hiscore_browse` | Mejores puntuaciones. |
| `feat_info_ingame` / `feat_info_browse` | Ficha del juego (nombre, sistema, año…). |
| `feat_description_ingame` / `feat_description_browse` | Texto de descripción del juego. |
| `feat_ra_ingame` / `feat_ra_browse` | RetroAchievements (logros). |
| `feat_ra_window` | Alertas de RetroAchievements (ajuste de la página Ajustes, bloque «Arranque y modos»). |
| `feat_vpinball_dmd` | Modo Pinball (VPX): la pantalla sigue el DMD del pinball. |

Cadencia de la alternancia de pantallas:

| Clave | Valores | Función |
|---|---|---|
| `feat_repeat_cycles` | 0 a 20 | Cuántas veces se repiten las pantallas de juego durante una partida. |
| `feat_repeat_browse_cycles` | 0 a 20 | Lo mismo durante la navegación. |
| `feat_dwell_seconds` | 3 a 30 | Duración de cada pantalla, en segundos. |

### Seguir la Recalbox

| Clave | Función |
|---|---|
| `feat_demo_follow` | El DMD sigue el modo demo / salvapantallas de la Recalbox (bloque «Seguir la Recalbox» de la página web). |
| `feat_clip_follow` | Sigue los clips de vídeo de la Recalbox. |
| `feat_theme_follow` | Sigue el tema de la Recalbox. |
| `feat_lang_priority` | Da prioridad al idioma de la Recalbox sobre `language`. |
| `recalbox_native_mode` | Modo Recalbox nativo (ajuste de la página Ajustes; vea la guía «Modo Recalbox nativo»). Requiere reiniciar. |

### Logos de sistemas

| Clave | Función |
|---|---|
| `feat_reels_mode` | Modo de visualización de los logos de sistemas (vea la guía «Logos de sistemas»). |
| `reels_auto_new` | Añade automáticamente los nuevos juegos de logos. |
| `reels_themes` | Juegos de logos activos. |
| `reels_seen` | **Memoria automática**: juegos de logos ya vistos. |

### Playlist

| Clave | Función |
|---|---|
| `playlist` | Playlist elegida. |
| `random` | Reproducción aleatoria (vea la guía «Listas de reproducción»). |
| `playlist_last` | **Memoria automática**: última playlist reproducida. |

### Wi-Fi, IP fija

![Anonimato, Wi-Fi, IP fija, MQTT (valores de ilustración)](img/config-ini/fr/config_wifi_mqtt.png)

| Clave | Función |
|---|---|
| `wifi_enabled` | 1 = el Wi-Fi está activo. |
| `wifi_ssid` | Nombre de su red. |
| `wifi_password` | Contraseña, **en claro**. |
| `wifi_static_enabled` | 1 = IP fija, 0 = dirección dada por el router (DHCP). |
| `wifi_static_ip`, `wifi_gateway`, `wifi_subnet`, `wifi_dns1`, `wifi_dns2` | Dirección fija, puerta de enlace, máscara, DNS. Solo se leen si la IP fija está activa. |
| `bluetooth_enabled`, `bluetooth_name` | Bluetooth y su nombre. |

> ⚠️ Los valores de la imagen (MonReseau, 192.168.1.50…) son ejemplos. Los suyos son los de su red.

### Enlace con la Recalbox (MQTT)

| Clave | Función |
|---|---|
| `recalbox_ip` | Dirección de la Recalbox principal. |
| `recalbox_ips` | Lista de las Recalbox conocidas (varias, separadas por comas; vea «Varias Recalbox»). |
| `recalbox_target` | Número (a partir de 0) de la Recalbox seguida en esta lista. |
| `mqtt_event_topic` | Tema MQTT escuchado. **No hay campo en la página web**: solo se cambia aquí, y casi nunca. |

### Reloj `[CLOCK]`

| Clave | Función |
|---|---|
| `CLOCK_ENABLED` | Reloj activo. |
| `CLOCK_THEME` | `-1` = al azar; si no, 0 Tetris, 1 Pac-Man, 2 Space Invaders, 3 Pong, 4 Neón, 5 Plasma, 6 Life, 7 Estrellas, 8 Lluvia. |
| `CLOCK_THEMES_MASK` | Qué temas entran en el sorteo al azar (511 = los 9). |
| `CLOCK_NEON_STYLE` | Variante del tema Neón, 0 a 3. |
| `CLOCK_INTERVAL` / `CLOCK_INTERVAL_MIN` | Frecuencia de aparición del reloj (vea la guía «Relojes»). |
| `CLOCK_DURATION` | Duración de la visualización del reloj. |
| `CLOCK_COLOR` | Color `#RRGGBB`, o vacío para el color del tema. |
| `CLOCK_ANIM_0` a `4`, `CLOCK_DIGIT_0` a `4` | Animaciones y dígitos de los temas que los ofrecen. |
| `TZ` | Zona horaria en formato POSIX (p. ej. `CET-1CEST,M3.5.0,M10.5.0/3` para Francia y España peninsular). |
| `CLOCK_SCHEMA` | **No tocar** (versión del formato). |

### Botón físico `[BUTTON]`

`BTN_ENABLED`, `BTN_PIN` (pin), `BTN_ACT_SHORT` / `DOUBLE` / `LONG` / `VLONG` (acción de una pulsación corta, doble, larga, muy larga), `BTN_LONG_MS` y `BTN_VLONG_MS` (duraciones en milisegundos). Vea la guía «Brillo, programación y orden de colores» para el uso del botón.

### Programación del brillo

`BRIGHT_SCHED_ON` (1 = activo) y `BRIGHT_SCHED` (los tramos horarios y su brillo).

### Widgets `[WIDGETS]`

| Clave | Función |
|---|---|
| `WIDGET_MODE_i` | Para cada widget *i*: 0 apagado, 1 sustituye al reloj, 2 además del reloj. |
| `WIDGET_DUR_i` | Duración del widget *i*. |
| `WIDGET_WIN_i` | Períodos de activación: hasta 3 tramos `hh:mm-hh:mm` y los días (1 = lunes a 7 = domingo). |
| `WIDGET_BG` | 0 = los widgets se intercalan en la playlist; 1 = solo widgets. |
| `WIDGET_TRIGGER`, `WIDGET_MAIN_ORDER`, `WIDGET_ADD_MODE`, `WIDGET_ADD_COUNT` | Cuándo y en qué orden aparecen. |
| `WIDGET_LAT`, `WIDGET_LON`, `WIDGET_PLACE` | Lugar del tiempo. |
| `WIDGET_SPORTS_LEAGUES` (3 máx.), `WIDGET_SPORTS_TEAMS` (4 máx.), `WIDGET_SPORTS_NEXT` | Resultados en directo. |
| `WIDGET_AMB`, `WIDGET_AMBC_n_a/b`, `WIDGET_LIQ_OBJ`, `WIDGET_LAVA_OIL/WAX` | Ambiente y lámpara de lava. |
| `WIDGET_EV_n` | Evento de la cuenta atrás: `nombre|fecha|anual|activo`. |
| `WIDGET_QTHEME` | Tema de las citas. |

Números de los widgets: 0 reloj, 1 fecha, 2 efeméride, 3 cuenta atrás, 4 ambiente, 5 tiempo, 7 citas, 8 desafío, 9 recompensas, 10 salud, 11 resultados en directo (el 6 está reservado).

### Listas de temporada

Una línea por fiesta, con el formato: `fete=…|start=MMDD|end=MMDD|playlist=…|mode=…` (inicio y fin del período, playlist que reproducir). Se ajustan desde la página web o el toolkit.

### Censo anónimo

| Clave | Función |
|---|---|
| `anon_stats` | 1 (por defecto): se envía la señal anónima; 0: no se envía nada. Vea la guía «Censo anónimo». |

### Memoria automática (no modificar)

Estas líneas sirven al DMD para recordar su estado: `theme_last`, `lang_last`, `region_last`, `last_date`, `rgb_order`, `boot_anim_ver`, `boot_ver_<fiesta>`, `boot_anim_try`, `boot_anim_tryfw`, `boot_anim_tryday`, `ota_last`.

### La última línea: `first_boot`

`first_boot` es siempre **la última línea** del archivo. Sirve de referencia: mientras el archivo no esté completo, el DMD no lo considera válido. No la mueva.

## 4 · Cómo protege el DMD este archivo

- **Escritura segura**: el archivo se escribe primero con un nombre temporal y luego sustituye al antiguo. Un corte de corriente en pleno guardado no lo deja a medio escribir.
- **Copia de seguridad**: se hace una copia `config.bak` en la tarjeta (una vez por arranque, solo si hay un Wi-Fi indicado). Si `config.ini` falta o está casi vacío (menos de 100 bytes) al arrancar, el DMD **restaura** la copia.
- **Sin recreación por defecto**: mientras exista `config.bak`, un `config.ini` ausente no se recrea «desde cero».
- **Ajustes dirigidos**: un ajuste aislado solo reescribe su línea, con los comentarios conservados.

## 5 · ¿No funciona?

### Mi modificación no se tiene en cuenta

Reinicie el DMD: el archivo solo se lee al arrancar. Compruebe también que no hay ni `#` ni `;` en el valor y que la línea es realmente `nombre=valor` sin espacios.

### Mis líneas añadidas han desaparecido

Es normal: un guardado desde la página web reescribió el archivo (vea § 2).

### ¿Puedo compartir mi config.ini?

**No tal cual**: contiene el nombre de su Wi-Fi y su **contraseña en claro**. Borre `wifi_ssid`, `wifi_password` (y sus direcciones IP) antes de enviarlo por Discord o al soporte.

### ¿Tiene la Pi un config.ini?

Sí, la Pi tiene su propio `config.ini`, con el mismo espíritu pero **en la carpeta del programa del DMD en la Pi**, no en una tarjeta microSD de la pantalla. Lo más sencillo para modificarlo es la página web del DMD o el toolkit.
