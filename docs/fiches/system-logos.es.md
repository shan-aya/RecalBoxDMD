# 17. 🕹️ Los logos de sistemas: tema de Recalbox, logos reales, tarjetas de texto

[🇬🇧 English](system-logos.md) · [🇫🇷 Français](system-logos.fr.md) · **🇪🇸 Español**

> Al navegar por sus juegos, el DMD muestra un logo. ¿De dónde viene y cómo se cambia? Tres fuentes: el **tema activo de Recalbox**, los **logos reales de las consolas** y una **tarjeta de texto** cuando un juego no tiene imagen.

## El tema de Recalbox, seguido en vivo

![El tema de Recalbox, seguido en vivo](img/logos-systemes/es/01_themes.png)

El DMD muestra los **logos del tema activo de su Recalbox**, en el **idioma y la región** de su Recalbox; si los cambia, sigue en unos segundos (firmware ≥ 2.38, scripts del Modo 9 al día). Ajuste: página web **Pantalla** → **Tema de Recalbox** → *Seguir el tema de Recalbox* (sin marcar: logos por defecto). Envío y actualización de temas: vea la ficha **Temas**.

## Los logos reales de las consolas (Modo 20)

![Los logos reales de las consolas (Modo 20)](img/logos-systemes/es/02_reels.png)

En lugar de los logos dibujados por el tema, el DMD puede mostrar los **logos de marca reales**: **137 sistemas**, con variantes **USA / Europa / Japón** según la **región configurada en su Recalbox**.  
**1.** Toolkit → **Modo 20** (o márquelo en el Modo 1 / 13): descarga la carpeta `logos-reels`. En una **Raspberry Pi** se envía directamente por Wi-Fi.  
**2.** Página web del DMD → **Pantalla** → *Logos reales de las consolas*: **Todos los temas** o **Solo los temas marcados**.  
Los logos que no estén en el conjunto (géneros, favoritos…) conservan el del tema.

## Un juego sin imagen

El DMD muestra una **tarjeta de texto** con el nombre del juego (el **Modo 18** regenera solo esas), si no una **imagen de reserva** (vea la ficha Imagen de reserva).

## Preguntas frecuentes

**El DMD muestra la carátula en lugar del logo**

**Perfil de scrapeo** equivocado: elija la versión de Recalbox correcta en el toolkit y vuelva a scrapear (tipo de logo **CLEAR** en Recalbox 10/11). El **Modo 8** lista lo que existe realmente.

**El logo no está en el idioma o región correctos**

El DMD sigue los de **su Recalbox**: cámbielos en Recalbox y sigue solo. Si no se mueve nada, repita el **Modo 9** (script `dmd_udp_resync`).

---

*Esta ficha también está en el servidor de Discord del proyecto: escriba `/fiche`.*
