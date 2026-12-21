# 18. 🌟 Imagen de reserva y animación de arranque

[🇬🇧 English](fallback-boot.md) · [🇫🇷 Français](fallback-boot.fr.md) · **🇪🇸 Español**

> Dos gustos de personalización, ambos enviados por el **toolkit**: la **imagen de reserva** (Modo 10), que se muestra cuando nada corresponde al juego, y la **animación de arranque** (Modo 19), con versiones festivas.

<a name="ch1"></a>

## 1 · La imagen de reserva (Modo 10)

![La imagen de reserva por defecto](img/secours-boot/es/secours_defaut.png)

### ¿Cuándo se muestra?

Cuando el DMD **no tiene nada** que mostrar para un juego: ni imagen del juego, ni tarjeta de texto. Es el último recurso de la cadena de visualización (vea la guía «Los logos de sistemas: tema de Recalbox, logos reales, tarjetas de texto»). Se guarda en el DMD en `systems/_defaults/default.raw565` (8 192 bytes, imagen de 128×32).

**Se proporcionan cuatro imágenes**: Recalbox, JAMMA, RGB Dual, RGB Dual 2. También puede **importar la suya** (PNG u otra): se **redimensiona automáticamente a 128×32**.

![El Modo 10](img/secours-boot/es/mode10.png)

### Modo 10, paso a paso

1. Toolkit → **Avanzado** → **Modo 10 · Imagen de reserva**.
2. **Elija** una de las cuatro imágenes, o **Importar mi imagen**. Es posible restablecer.
3. Dos formas de aplicarla:
   - **Enviar la imagen elegida al DMD (Wi-Fi)**: se envía **sin sacar la tarjeta SD**, en ESP32 (firmware 3.95 o superior) y en Raspberry Pi (3.69 o superior). Con un firmware más antiguo, el toolkit responde «no compatible» sin enviar nada. El DMD escribe un archivo temporal, comprueba que mide exactamente 8 192 bytes y sustituye `default.raw565`;
   - o **escribir en la tarjeta SD** del DMD (tarjeta en el PC).

También se elige durante la **instalación** (Modo 1, pregunta «Imagen de reserva»: *No* conserva la actual). Siempre se sustituye por su última elección, incluso cuando el resto de imágenes por defecto no se vuelve a descargar.

![Ejemplo: la imagen JAMMA](img/secours-boot/es/secours_jamma.png)

<a name="ch2"></a>

## 2 · La animación de arranque (Modo 19)

Al arrancar, el DMD reproduce la animación **Shan_ayA**, y su **versión festiva** durante una ventana alrededor de cada fiesta:

| Fiesta | Ventana |
|---|---|
| Halloween | 15/10 → 02/11 |
| Navidad | 10/12 → 26/12 |
| Año Nuevo | 27/12 → 03/01 |
| San Valentín | 07/02 → 14/02 |
| Semana Santa | la semana anterior al Domingo de Pascua → el día siguiente (calculado cada año) |

Fuera de la ventana, o si el archivo de la fiesta falta o no es válido, se reproduce la animación **por defecto**. Los archivos son `boot_<nombre>.raw565pack` en `gifs/_boot/` (la animación normal se llama `boot_anim.raw565pack`).

### Instalarlas

- **Raspberry Pi**: los seis archivos llegan con la actualización del demonio.
- **ESP32**, o para reenviarlos: toolkit → **Avanzado** → **Modo 19** → **Enviar las animaciones de arranque** (el DMD debe estar encendido, en la misma red). Cada archivo se **verifica** (tamaño y huella) tras el envío; los que el DMD ya tiene no se reenvían.
- El DMD también puede recuperar por sí mismo un archivo de fiesta que falte durante una **actualización**, como pronto **21 días antes** de la ventana de la fiesta.

<a name="ch3"></a>

## 3 · ¿No funciona?

### Quiero un arranque silencioso
Página web del DMD → **Ajustes** → **Arranque silencioso** (guía «La página Ajustes del DMD»).

### La imagen de reserva aparece en todos mis juegos
Las imágenes de los juegos no están en la tarjeta: repita el **Modo 1**, o compruebe con el **Modo 8** (vea la guía «Los logos de sistemas: tema de Recalbox, logos reales, tarjetas de texto»).

### Mi imagen de reserva personalizada ha desaparecido
Un Modo 1 o Modo 2 pudo volver a poner una imagen por defecto: elíjala de nuevo en el Modo 10.

### La versión festiva no se reproduce
Compruebe la fecha (ventanas de arriba) y que el **Modo 19** haya enviado el archivo; sin él, se reproduce la animación por defecto.

→ Para ir más lejos: guías «Los logos de sistemas: tema de Recalbox, logos reales, tarjetas de texto», «La página Ajustes del DMD».
