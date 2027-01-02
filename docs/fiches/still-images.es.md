# 42. 🖼️ El DMD muestra imágenes fijas aunque tengo animaciones

[🇬🇧 English](still-images.md) · [🇫🇷 Français](still-images.fr.md) · **🇪🇸 Español**

> Ha copiado `.raw565pack` (marquees animados) en la tarjeta, pero el DMD sigue mostrando la imagen fija. Casi siempre: el **índice no se ha reconstruido**, los archivos están **mal colocados**, o el DMD no se **reinició**.

▶️ **Ver el vídeo**: <https://youtu.be/5nCNKx1bQX8?t=117>

## 1 · Las 3 causas habituales

![El Modo 6](img/images-fixes/es/01_mode6.png)

1. **`games_cache.bin` sin reconstruir ni copiar**: toolkit → **Avanzado** → **MODO 6** (carpeta «systems» = la de la tarjeta) y después copie el nuevo `games_cache.bin` en la **raíz** de la tarjeta. No use «Iniciar la copia» de esta ventana: copiaría toda la carpeta de trabajo.
2. **Archivos mal colocados**: los packs deben estar en `systems\<sistema>\<Letra>\` con su `.meta`.
3. **DMD sin reiniciar** tras la copia: apáguelo y vuelva a encenderlo.

## 2 · Comprobar el Modo 6

![El Modo 6 terminado](img/images-fixes/es/02_mode6_done.png)

El Modo 6 termina con un mensaje de fin en los registros; si no lo ve, vuelva a lanzarlo.

## 3 · Otros síntomas

- **El Modo 4 lista `A`, `B`, `C` como sistemas**: ha elegido `neogeo` en lugar de su carpeta **padre**.
- **Archivos renombrados `juego_scroll.gif`**: en DMD GIF Creator, pestaña **AJUSTES**, desmarque «Añadir el tipo de animación al nombre» y repita la conversión.
- **Quitar la animación de un juego**: elimine su `.raw565pack` **y** su `.meta` y después repita el Modo 6.
- Un logo fijo produce un pack de **8192 bytes**, inútil: elimínelo (con su `.meta`).

## 4 · El tutorial completo

Vea el hilo **Marquees animados — DMD GIF Creator + Toolkit** del foro, o el comando `/tuto`.
