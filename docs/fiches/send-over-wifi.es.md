# 30. 📡 Enviar contenido al DMD por Wi-Fi, sin sacar la tarjeta SD

[🇬🇧 English](send-over-wifi.md) · [🇫🇷 Français](send-over-wifi.fr.md) · **🇪🇸 Español**

> Muchas cosas pueden ir **por Wi-Fi** desde el toolkit: GIF, imagen de reserva, animaciones de arranque, logos, actualización del firmware. Práctico cuando el DMD está montado en su caja.

## Qué puede ir por Wi-Fi

![Qué puede ir por Wi-Fi](img/envoi-wifi/es/01_playlist.png)

• **GIF** (Raspberry Pi): toolkit → pestaña **Playlist** → **Enviar a la Pi (Wi-Fi)…** envía sus carpetas de GIF sin sacar la tarjeta. En el ESP32, la página web **Medios** envía unos pocos GIF uno a uno.  
• **Imagen de reserva**: **Modo 10** (ESP32 y Pi).  
• **Animaciones de arranque**: **Modo 19** (ESP32 y Pi), verificadas por tamaño y huella.  
• **Logos reales**: el **Modo 20** los envía directamente a una **Pi** (demonio 3.74+).  
• **Temas de Recalbox** (página Temas): en una Pi se envían por Wi-Fi.  
• **Playlists estacionales**: se pueden guardar en la SD o enviar al DMD por Wi-Fi.

## Actualizar el firmware sin cable

**ESP32**: toolkit → **Modo 14** (o el botón **Actualizar** de la página web **Ajustes**). El DMD descarga la nueva versión de GitHub (~2 minutos, pantalla apagada un rato, varios reinicios: **no corte la alimentación**). Se verifican tamaño y SHA-256; **vuelta automática** a la versión anterior si la nueva no arranca. Tras una actualización, repita el **Modo 9** si se anuncian scripts nuevos.  
**Raspberry Pi**: página web **Ajustes** → **Actualizar ahora** (~1 minuto), o **Modo 17**.

## Preguntas frecuentes

**¿Qué diferencia hay con copiar en la tarjeta SD?**

Ninguna en el resultado: el Wi-Fi solo evita sacar la tarjeta. Para un volumen muy grande (un pack de miles de GIF), la tarjeta sigue siendo más rápida.

**El envío no encuentra mi DMD**

Compruebe que el DMD está encendido, en la misma red que el PC, y que el **Destino** del toolkit (ESP32 o Pi) es el correcto. Vea la ficha de Wi-Fi.

---

*Esta ficha también está en el servidor de Discord del proyecto: escriba `/fiche`.*
