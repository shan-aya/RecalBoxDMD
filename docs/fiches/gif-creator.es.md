# 12. 🎞️ Crear un GIF para el DMD con DMD GIF Creator

[🇬🇧 English](gif-creator.md) · [🇫🇷 Français](gif-creator.fr.md) · **🇪🇸 Español**

> **DMD GIF Creator** (Windows, gratuito, sin instalación) convierte imágenes, logos, vídeos y texto en GIF de **128×32** legibles en el DMD. Juzga por sí mismo lo que sigue siendo legible y procesa carpetas enteras.

## Obtenerlo

Página **Releases**: https://github.com/shan-aya/DMD_GIF_creator/releases/latest  
Un ejecutable autónomo: descargue, ejecute y listo. Manual FR/EN/ES en la página del proyecto.

## Pestaña AUTO: un logo, seis propuestas

![Pestaña AUTO: un logo, seis propuestas](img/gif-creator/es/01_loaded.png)

Cargue una imagen o una carpeta. Para cada una se calculan dos versiones 128×32: **Resize** (la imagen entera reducida) y **Fill** (la imagen más grande, que **se desplaza**), puntuadas por legibilidad; la mejor se refina y tres variantes artísticas completan las seis propuestas.  
**Un logo detallado casi siempre queda mejor desplazándose (Fill)** que aplastado (Resize).

## Perfiles y resultado

![Perfiles y resultado](img/gif-creator/es/02_done.png)

Un **perfil** tiene la última palabra: *Genérico*, *Logos Recalbox (navegación)* (desplazamiento forzado en logos anchos, ida y vuelta ≤ 30 s, 15 i/s) o *DMD playlist* (20 i/s). **Procesar todo** escribe los GIF en una carpeta de salida **distinta y vacía**; los originales nunca se modifican. Los fallidos van a `_a_revoir`, nunca se borran.  
Otras pestañas: **MANUAL** (retoque píxel a píxel), **VIDEO** (un fragmento de vídeo como GIF), **TEXTSCROLL** (texto animado).

## Llevarlo al DMD

• Pocos GIF: página web del DMD → **Medios** (uno a uno).  
• Muchos: toolkit → pestaña **Playlist** → **Añadir una carpeta del PC…** (vea la ficha Playlists).  
• Para marquees de juegos: vea el tutorial « marquees animados ».  
⚠️ Cada imagen pesa ~**8 KB** en la SD y en el heap: un GIF muy largo o muy fluido tiene un coste.

## Preguntas frecuentes

**Mi GIF se ve mal o ilegible**

Prefiera **Fill/scroll** a **Resize** para un logo detallado, active **Pixel-perfect** y mire la vista previa LED (lupa ×8) antes de exportar.

**Los nombres cambian (`juego_scroll.gif`)**

Pestaña **AJUSTES**: deje « Añadir el tipo de animación al nombre » **sin marcar**, o el DMD no encontrará los archivos.

---

*Esta ficha también está en el servidor de Discord del proyecto: escriba `/fiche`.*
