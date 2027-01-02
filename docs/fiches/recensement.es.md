# 34. 📊 El censo anónimo de los DMD

[🇬🇧 English](recensement.md) · [🇫🇷 Français](recensement.fr.md) · **🇪🇸 Español**

> Para saber cuántos DMD están funcionando y con qué versiones, cada DMD puede enviar una **señal anónima** muy breve. Esta guía dice exactamente qué se envía, cuándo y cómo desactivarlo.

▶️ **Ver el vídeo**: <https://youtu.be/a67crZAiOVI?t=19>

## 1 · Qué se envía

Cuatro datos, nada más:

| Campo | Contenido |
|---|---|
| `id` | Un **identificador revuelto**: los 16 primeros bytes del resultado de un cálculo de huella (SHA-256) hecho sobre la dirección MAC de fábrica del chip. **La MAC en sí nunca sale** y no se puede recuperar a partir del identificador. |
| `p` | La plataforma: `esp32` o `pi`. |
| `fw` | El número de versión del firmware (p. ej. 4.45). |
| `ch` | El canal: estable o alfa. |

Lo que **no** se envía: su nombre, su dirección IP (el servidor la ve necesariamente al recibir, pero no se conserva), el nombre o la contraseña de su Wi-Fi, sus juegos, sus puntuaciones, su cuenta de Discord.

## 2 · Cuándo

El DMD solo se conecta si se cumple **una** de estas condiciones:

- la **versión o el canal han cambiado** desde el último envío correcto (tras una actualización, por ejemplo);
- el último envío correcto tiene **más de 30 días**.

En caso contrario, **no se hace ninguna conexión**.

Otras reglas de buena vecindad (ESP32):

- **Nunca durante una partida**: el envío solo ocurre durante la playlist, sobre un logo (navegación, salvapantallas de Recalbox) o en pantalla negra. Tampoco mientras está abierta la página de configuración ni durante un acceso a la tarjeta SD.
- Hace falta que el **Wi-Fi** y la **hora** (obtenida de Internet) estén disponibles. Primer intento poco después del arranque y después una comprobación por hora.
- Si falta una condición, nuevo intento 30 segundos después; si el envío **falla** (sin Internet, servidor no disponible), el DMD espera **24 horas** antes de reintentar.
- El DMD recuerda el último envío correcto (versión, canal y fecha) en su memoria interna, no en la tarjeta SD.

Presente en ESP32 desde el firmware estable **4.32**; un DMD más antiguo no envía nada (el toolkit puede entonces contarlo en su lugar).

> El mensaje se envía en **HTTP simple** (sin cifrado), a un pequeño servicio dedicado al censo. Como no contiene ningún dato personal, esta elección evita sobrecargar el DMD, cuya memoria es justa.

## 3 · Desactivarlo

![La línea anon_stats en config.ini](img/config-ini/fr/config_wifi_mqtt.png)

*(Esta captura del archivo `config.ini` está en francés porque el firmware escribe los comentarios del archivo en francés.)*

En `config.ini`, en la tarjeta SD, ponga **`anon_stats=0`** (la línea se ve arriba en la imagen) y reinicie el DMD. Ya no se envía nada y no se intenta ninguna conexión. Para restablecerlo: `anon_stats=1` (valor por defecto). Vea la guía «config.ini» para modificar el archivo correctamente.

**Deliberadamente no hay ningún botón** para esto en la página web: el ajuste solo se cambia en el archivo.

## 4 · ¿Es obligatorio?

No. Con `anon_stats=0`, el DMD funciona **exactamente igual**: ninguna función depende de ello.

## 5 · ¿Y en la Pi?

Esta guía describe el DMD **ESP32** (código del firmware 4.45 revisado). La Pi tiene su propio config.ini; su censo **no se ha revisado para esta guía**: no dé por supuesto que sea idéntico.
