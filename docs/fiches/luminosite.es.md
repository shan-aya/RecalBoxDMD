# 10. ☀️ Brillo, programación y orden de colores

[🇬🇧 English](luminosite.md) · [🇫🇷 Français](luminosite.fr.md) · **🇪🇸 Español**

> Ajuste la fuerza de la pantalla, apáguela por la noche y corrija los colores invertidos. Todo parte de la página **⚙ Ajustes** del DMD.

▶️ **Ver el vídeo**: <https://youtu.be/loG5fLdHedw?t=457>

<a name="ch1"></a>

## 1 · Ajustar el brillo

![La página Ajustes](img/luminosite/es/reglages.png)

1. Página web → **⚙ Ajustes** → control deslizante **Brillo (%)**: el efecto se ve enseguida en el DMD.
2. Pulse **Guardar**.

Empiece hacia el 35 – 50 %: se lee bien y la fuente de alimentación se esfuerza menos.

<a name="ch2"></a>

## 2 · Programar franjas horarias

![La página Programador de brillo](img/luminosite/es/planning.png)

1. **Ajustes** → marque **Programador de brillo** → **Configurar**.
2. **+ Añadir un tramo**: una hora y un porcentaje.
3. **Guardar**.

- Cada tramo dura hasta el siguiente; el último llega hasta el primero del día siguiente.
- **0 %** apaga la pantalla.
- 24 tramos como máximo.
- La hora sigue la zona horaria configurada para el reloj.
- Un ajuste manual sigue valiendo hasta el siguiente tramo.

Ejemplo: 09:00 → 60 %, 20:00 → 30 %, 23:30 → 0 %.

<a name="ch3"></a>

## 3 · Cambiar el brillo sin la página web

- **Botón físico**: la acción «Brillo» recorre 25, 50, 75 y 100 %.
- **Desde la Recalbox**: los scripts manuales «DMD Luminosite +10%» y «-10%»: encuentran el DMD por sí solos.

<a name="ch4"></a>

## 4 · Colores invertidos

![El menú Orden de colores](img/luminosite/es/couleurs.png)

Si el rojo sale verde o azul:

1. **Ajustes** → **Orden de colores**.
2. Elija un orden: el DMD muestra **R, G, B** en grande durante 30 segundos.
3. Quédese con el orden en el que **R es rojo, G verde, B azul**.
4. **Aplicar y reiniciar**.

<a name="ch5"></a>

## 5 · 🥧 En una Raspberry Pi

¿Tiene un ESP32? Pase a la siguiente parte.

- Los ajustes y el programador son los mismos.
- Cambiar el orden de colores reinicia el software del DMD, no toda la Pi.
- Si la imagen parpadea, añada `gpio_slowdown=` (de 1 a 4) en `config.ini`.

<a name="ch6"></a>

## 6 · ¿No funciona?

### La pantalla se congela o el DMD se reinicia con imágenes claras

Suele ser la alimentación: baje el brillo, o use una fuente de 5 V más potente y un cable corto.

### El brillo cambia solo

El programador está marcado: revise sus tramos.
