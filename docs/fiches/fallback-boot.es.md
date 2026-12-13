# 18. 🖼️ Imagen de reserva y animaciones de arranque

[🇬🇧 English](fallback-boot.md) · [🇫🇷 Français](fallback-boot.fr.md) · **🇪🇸 Español**

> Dos pequeños toques de personalización: la **imagen de reserva** que se muestra cuando ninguna imagen corresponde al juego, y la **animación de arranque** (con versiones festivas).

## La imagen de reserva (Modo 10)

![La imagen de reserva (Modo 10)](img/secours-boot/es/01_default.png)

Cuando nada corresponde a un juego (ni imagen ni tarjeta de texto), el DMD muestra la imagen de reserva. **Se suministran 4** (Recalbox, JAMMA, RGB Dual, RGB Dual 2), o **importe la suya** (se redimensiona sola a 128×32).  
Toolkit → **Avanzado** → **Modo 10**: elija o restablezca la imagen; se **envía al DMD por Wi-Fi** (ESP32 y Pi), sin sacar la tarjeta SD. También se puede elegir en el Modo 1.

## Las otras imágenes suministradas

![Las otras imágenes suministradas](img/secours-boot/es/02_jamma.png)

Ejemplo: el tema **JAMMA**.

## La animación de arranque (Modo 19)

Al arrancar, el DMD reproduce la animación **Shan_ayA** y su **versión festiva** en torno a **Halloween, Navidad, Año Nuevo, San Valentín y Pascua**. En la Pi, los seis archivos (`gifs/_boot/`) llegan con la actualización del demonio. En ESP32, o para reenviarlos: toolkit → **Modo 19** los envía por Wi-Fi, verificados (tamaño y huella).

## Preguntas frecuentes

**Quiero un arranque silencioso**

Página web del DMD → **Ajustes** → arranque **silencioso** o normal.

**La imagen de reserva aparece en todos mis juegos**

Las imágenes de los juegos no están en la tarjeta: repita el **Modo 1** (o compruebe con el **Modo 8**) y vea la ficha **Logos de sistemas**.

---

*Esta ficha también está en el servidor de Discord del proyecto: escriba `/fiche`.*
