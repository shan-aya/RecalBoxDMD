# 30. 📡 Enviar contenido al DMD por Wi-Fi, sin sacar la tarjeta SD

[🇬🇧 English](send-over-wifi.md) · [🇫🇷 Français](send-over-wifi.fr.md) · **🇪🇸 Español**

> Varias herramientas del toolkit pueden **enviar su contenido al DMD por Wi-Fi**, sin sacar la tarjeta microSD: imagen de reserva, animaciones de arranque, logos, actualización del firmware… Pero **no todo es posible en todas partes**: depende del dispositivo (ESP32 o Raspberry Pi), de la **versión del firmware o del demonio** del DMD y, para una función, del **canal alfa**. Esta guía dice, herramienta por herramienta, qué se envía por Wi-Fi y qué hace falta.

▶️ **Ver el vídeo**: <https://youtu.be/a67crZAiOVI?t=74>

*Capturas hechas con el toolkit **253130 (estable)**. Las versiones citadas proceden de la ayuda del toolkit y de sus mensajes; el **destino** (indicador ámbar ESP32 / verde Raspberry Pi) debe ser el correcto.*

## 1 · La tabla de conjunto

| Quiero enviar… | Herramienta | ESP32 | Raspberry Pi |
|---|---|---|---|
| La **imagen de reserva** | Modo 10 | ✅ firmware 3.95 o superior | ✅ demonio 3.69 o superior |
| Las **animaciones de arranque** | Modo 19 | ✅ firmware 3.62 o superior (las festivas: 3.67) | ✅ demonio 3.62 o superior |
| Los **logos reales** de las consolas | Modo 20 | ❌ copia en la tarjeta | ✅ demonio 3.74 o superior |
| Las **tarjetas de texto** (juegos sin imagen) | Modo 18 | ❌ copia en la tarjeta | ✅ demonio 3.75 o superior |
| Las **imágenes por defecto** (`_defaults`) | Modo 2 | ❌ copia en la tarjeta | ✅ envío directo |
| El **pack de 600 GIF** | Modo 11 | ❌ copia en la tarjeta | ✅ envío directo |
| Los **temas de citas** | Modo 15 | ✅ un tema cada vez, con verificación | ✅ |
| El **firmware** del DMD | Modo 14 / página web | ✅ firmware 2.44 o superior | mediante el **Modo 17** (vea § 5) |
| Los **períodos de temporada** | Playlist → *Listas de temporada* | ✅ | ✅ |
| **GIF** (playlist) | Playlist / página web *Medios* | página web *Medios* (unos pocos GIF) | ⚠️ **solo alfa** (vea § 3) |

En todos los casos, **el resultado es el mismo** que por la tarjeta: el Wi-Fi solo evita sacarla del DMD. Para un volumen muy grande (un pack de miles de GIF), la tarjeta microSD sigue siendo más rápida.

## 2 · Las herramientas de la pestaña Avanzado

Cada una se lanza desde la pestaña **Avanzado** (guía «La pestaña Avanzado»), en la página de la herramienta:

![Modo 10: imagen de reserva, con envío por Wi-Fi](img/onglet-avance/es/avance_mode10.png)

- **Modo 10 · imagen de reserva**: elija en la galería (o **Importar mi imagen**) y después **Enviar la imagen elegida al DMD (Wi-Fi)**. El toolkit redimensiona la imagen a 128×32.
- **Modo 19 · animaciones de arranque**: envía la animación Shan_ayA por defecto y las cinco festivas (Halloween, Navidad, Año Nuevo, San Valentín, Pascua) descargadas desde GitHub. **Cada archivo se verifica** (tamaño y huella); los que el DMD ya tiene no se reenvían. **Reiniciar el DMD** permite ver la animación enseguida.

![Modo 19](img/onglet-avance/es/avance_mode19.png)

- **Modo 20 · logos reales**: en una **Pi accesible**, los logos se le envían directamente; en un **ESP32**, el toolkit prepara la carpeta y usted la copia en la tarjeta. Solo se **muestran** si la opción *Logos reales de las consolas* está marcada en la página web del DMD (página Pantalla).
- **Modo 18 · tarjetas de texto**: con el destino **Raspberry Pi**, las tarjetas regeneradas se envían por Wi-Fi (demonio 3.75 o superior), sin pasar por su tarjeta microSD.
- **Modos 2 y 11**: con el destino **Raspberry Pi**, el resultado se envía directamente; en ESP32, se copia en la tarjeta.
- **Modo 15 · temas de citas**: en la ventana, elija el **destino** (tarjeta SD o DMD por Wi-Fi). En un ESP32, el envío se hace **un tema cada vez**, con verificación.

Los modos 10, 14, 15, 19 y 20 son **acciones autónomas**: ni carpeta de ROMs ni proceso, una sola página con un botón verde.

## 3 · Los GIF de la playlist

![Pestaña Playlist con el destino Raspberry Pi: mensaje sobre las listas por Wi-Fi](img/envoi-wifi/fr/envoi-wifi_playlist_pi_alpha.png)

*(Esta captura procede del toolkit alfa y solo está disponible en francés; su mensaje se traduce a continuación.)*

En la pestaña **Playlist**, para una **Raspberry Pi**, el toolkit usa en primer lugar una **tarjeta `RBPIDMD` insertada** en el PC. Sin tarjeta, busca la Pi en la red y trabaja **por Wi-Fi**: la lista de la izquierda muestra entonces «Raspberry Pi … (Wi-Fi)» y construir, eliminar o añadir una carpeta se escribe **directamente** en la Pi (ya no hay un botón «Enviar» aparte).

⚠️ **Este modo Wi-Fi es una función alfa.** Requiere un **demonio alfa 3.92 o superior**: el toolkit **sondea** la Pi (ruta `/playlist-get`) y, si falta, muestra en lugar del reproductor el mensaje **«Función ALPHA — Pi encontrada: demonio …; las listas por Wi-Fi requieren un demonio ALPHA 3.92 o superior»** (es lo que muestra la captura con una Pi en estable 4.19). En ese caso, use la **tarjeta `RBPIDMD`** insertada en el PC.

Para un **ESP32**, la pestaña Playlist trabaja sobre la **tarjeta insertada** en el PC; no envía por Wi-Fi. Para unos pocos GIF, la **página web del DMD → Medios** los envía uno a uno (guía «Página Medios»).

### Las listas de temporada

![La ventana de las listas de temporada](img/envoi-wifi/es/envoi-wifi_saisonnieres.png)

El botón violeta **Listas de temporada** abre la planificación de los períodos del año (fiestas o fechas libres). Los botones de abajo: **+ Añadir un período**, **Guardar en la tarjeta microSD**, **Enviar al DMD (Wi-Fi)**, **Leer desde el DMD** (para recuperar lo que el DMD ya tiene) y **Cerrar**. El DMD tiene en cuenta los períodos a partir del **firmware 4.01**.

## 4 · Los temas de Recalbox (página Temas)

La pestaña **Personalizar → Temas** trabaja con el dispositivo del destino: con una Pi, si no responde, la página muestra «*El Raspberry Pi no responde (?). Compruebe que está encendido y en Wi-Fi, y pulse Actualizar.*»; con un ESP32, lee la **tarjeta microSD insertada** en el PC y dice «*No se detecta la tarjeta SD del DMD ESP32*» si no hay ninguna.

## 5 · Actualizar el firmware sin cable

Vea la guía «Actualizar el DMD por Wi-Fi». En resumen: **Modo 14** (solo ESP32) o el botón «Actualizar ahora (Wi-Fi)» de la página web; para una Pi, el **Modo 17** instala o actualiza su software (por SSH). **No corte nunca la alimentación** durante la operación.

## 6 · ¿No funciona?

### El envío no encuentra mi DMD

Compruebe que el DMD está **encendido**, en la **misma red** que el PC, y que el **destino** del toolkit (ESP32 o Pi) es el correcto. Si el toolkit no lo encuentra solo, escriba su dirección en **Configuración → Dirección del DMD (IP o nombre)** (guía «Los ajustes del toolkit»). Vea también la guía «Página Wi-Fi».

### El botón está atenuado, o un mensaje habla de «Función ALPHA»

Su DMD no sabe hacer esta acción con su versión actual. El toolkit **atenúa** la función y da el motivo (versión mínima, o alfa). Actualice el DMD (guía «Actualizar el DMD por Wi-Fi») o use la tarjeta microSD.

### El envío se interrumpe o el DMD se reinicia

No corte la alimentación. Una página web que se bloquea durante un envío puede deberse a un Wi-Fi débil: lance el **Diagnóstico** (guía «Página Diagnóstico») y mire la señal y la pérdida de paquetes.

### Mi Pi está en Ethernet

Nada que cambiar: el toolkit encuentra una Pi igual por cable que por Wi-Fi.

→ Para ir más lejos: guías «La pestaña Avanzado», «Listas de reproducción», «Página Medios», «Imagen de reserva y animaciones de arranque».
