# 42. 🖼️ El DMD muestra imágenes fijas aunque tengo animaciones

[🇬🇧 English](still-images.md) · [🇫🇷 Français](still-images.fr.md) · **🇪🇸 Español**

> Copió archivos `.raw565pack` (marquees animados) a la tarjeta, pero el DMD sigue mostrando la imagen fija. Casi siempre: el **índice no se reconstruyó**, los archivos están **mal colocados** o el DMD no se **reinició**.

## Las 3 causas habituales

![Las 3 causas habituales](img/images-fixes/es/01_mode6.png)

**1.** **`games_cache.bin` sin reconstruir ni copiar**: toolkit → **Avanzado** → **MODO 6** (carpeta « systems » = la de la tarjeta) y copie el nuevo `games_cache.bin` **en la raíz** de la tarjeta. No use el « Iniciar copia » de esa ventana: copiaría toda la carpeta de trabajo.  
**2.** **Archivos mal colocados**: los packs deben estar en `systems\<sistema>\<Letra>\` con su `.meta`.  
**3.** **DMD sin reiniciar** tras la copia: apáguelo y enciéndalo.

## Comprobar el Modo 6

![Comprobar el Modo 6](img/images-fixes/es/02_mode6_done.png)

El Modo 6 termina con un mensaje final en los logs; si no lo ve, vuélvalo a lanzar.

## Otros síntomas

• **El Modo 4 lista `A`, `B`, `C` como sistemas**: eligió `neogeo` en lugar de su carpeta **padre**.  
• **Archivos renombrados `juego_scroll.gif`**: en DMD GIF Creator, pestaña **AJUSTES**, desmarque « Añadir el tipo de animación al nombre » y repita la conversión.  
• **Quitar la animación de un juego**: borre su `.raw565pack` **y** su `.meta`, y repita el Modo 6.  
• Un logo fijo produce un pack de **8 192 bytes**, inútil: bórrelo (con su `.meta`).

## Preguntas frecuentes

**¿El tutorial completo?**

Vea el hilo **Marquees animados — DMD GIF Creator + Toolkit** del foro, o el comando `/tuto`.

---

*Esta ficha también está en el servidor de Discord del proyecto: escriba `/fiche`.*
