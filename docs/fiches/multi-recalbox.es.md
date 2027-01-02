# 26. 🔀 Varias Recalbox, varios DMD

[🇬🇧 English](multi-recalbox.md) · [🇫🇷 Français](multi-recalbox.fr.md) · **🇪🇸 Español**

> Un solo DMD puede conocer **hasta 4 Recalbox** y cambiar solo a la que responde; varios DMD pueden seguir a la **misma** Recalbox, por ejemplo un ESP32 y una Raspberry Pi a la vez. Todo se ajusta en la página web **Wi-Fi**, bloque **MQTT/UDP**.

▶️ **Ver el vídeo**: <https://youtu.be/DnQDkZfL2Ms?t=114>

*Las capturas son de la versión **estable**. Las direcciones son valores ficticios.*

## 1 · Varias Recalbox, un solo DMD

![El bloque MQTT/UDP con dos Recalbox](img/multi-recalbox/es/multi_bloc_mqtt.png)

1. Página web del DMD → **Wi-Fi** → bloque **MQTT/UDP**.
2. **IP de Recalbox**: escriba las direcciones, **separadas por comas** (el DMD también acepta el punto y coma o el espacio). **4 direcciones como máximo**; los duplicados se ignoran. En archivo, es la línea `recalbox_ips=` de `config.ini`.
3. **Recalbox destino**: elija el comportamiento (véase más abajo).
4. **Guardar**.

### Las dos formas de elegir

| Recalbox destino | Comportamiento |
|---|---|
| **Automático (la primera accesible)** | El DMD se queda en la Recalbox **activa**. Si deja de responder (silencio confirmado en **dos comprobaciones seguidas**, es decir, unas decenas de segundos), **sondea las demás** direcciones de la lista y **cambia solo** a la primera que responde. Sin reinicio ni reconfiguración. |
| **1, 2, 3 o 4** | El DMD sigue **únicamente** a la Recalbox correspondiente (n.º en el orden de la lista). **Sin cambio automático**: si se apaga, el DMD vuelve a su playlist. |

Bajo la lista, « **Recalbox activa: …** » indica la dirección que se está siguiendo.

Solo la Recalbox **activa** controla el DMD: los paquetes de las demás Recalbox de la lista se **ignoran**, para no mezclar nunca dos consolas. El cambio no reescribe nada en la tarjeta SD (ningún riesgo de archivo truncado si se corta la corriente).

El toolkit (Modos 1 y 9) también acepta varias direcciones.

## 2 · Varios DMD, una misma Recalbox

Cada DMD que se anuncia a una Recalbox recibe de ella sus datos (marquee, puntuaciones, logros, widgets). Un **ESP32 y una Raspberry Pi** pueden por tanto mostrar la misma Recalbox a la vez, incluso con una sola dirección.

La elección sigue en la página web de **cada** DMD: con 2 Recalbox y 2 DMD, cada uno sigue la suya (ajuste « IP de Recalbox » o « Recalbox destino » en cada DMD). Un DMD que lleva **2 minutos** en silencio ya no recibe datos.

Esto requiere los scripts de Recalbox de la versión 10 o posterior (**Modo 9**).

## 3 · Lo que cambia en otros sitios

- **Scripts**: instale el **Modo 9** en **cada** Recalbox (el toolkit acepta varias direcciones).
- **Modo Pinball**: el script `dmd_vpx_config` de cada Recalbox pone la IP del DMD que le responde.
- **Página Diagnóstico**: mide el enlace con la Recalbox activa (campo « Recalbox probada »).

## 4 · ¿No funciona?

### ¿Hay que volver a hacer algo cuando se apaga una Recalbox?
No, en modo **Automático**: el DMD cambia solo a otra Recalbox de la lista, o vuelve a su playlist. Con un destino **impuesto** (1 a 4), vuelve a su playlist.

### El DMD no cambia a la segunda Recalbox
Compruebe: **Recalbox destino = Automático**; la segunda dirección está en la lista; la segunda Recalbox está encendida y sus scripts del **Modo 9** están instalados (sin ellos, no responde a la comprobación del DMD).

### Mi DMD muestra la otra Recalbox
Se quedó ajustado un destino impuesto, o la primera Recalbox está apagada: en Automático, sigue a la que responde. Ajuste « Recalbox destino » al número correcto.

### ¿Hay que instalar los scripts en cada Recalbox?
Sí: ejecute el **Modo 9** para cada una.

→ Para ir más lejos: guías « Página Wi-Fi » y « Página Diagnóstico ».
