# 17. 🕹️ Logos de sistemas: de dónde viene el logo mostrado

[🇬🇧 English](system-logos.md) · [🇫🇷 Français](system-logos.fr.md) · **🇪🇸 Español**

> Al recorrer sus juegos, el DMD muestra un logo. Tres fuentes: el **tema de Recalbox activo**, los **logos reales de las consolas** y una **tarjeta de texto** cuando un juego no tiene imagen. Todo se ajusta en el bloque **Tema Recalbox** de la página web **Pantalla**; los logos en sí los envía el **toolkit**.

*Capturas de la versión **stable**.*

<a name="ch1"></a>

## 1 · El bloque «Tema Recalbox» de la página Pantalla

![El bloque Tema Recalbox](img/logos-systemes/es/affichage_theme_bloc.png)

Página web del DMD → **Pantalla** → bloque **🎨 Tema Recalbox**. Tres ajustes, cada uno con una burbuja «?» (pase el ratón por encima para leerla):

### Seguir el tema de Recalbox (marcado por defecto)

![Burbuja: seguir el tema](img/logos-systemes/es/affichage_aide_theme_follow.png)

- **Marcado**: cuando la Recalbox anuncia su tema, el DMD muestra los logos de sistema de ese tema **presentes en la tarjeta SD** (carpeta `systems/_defaults/_themes`). Un logo ausente vuelve al logo por defecto.
- **Desmarcado**: el DMD ignora el tema y muestra siempre los logos por defecto. El tema anunciado por la Recalbox se **conserva** y se aplica en cuanto vuelva a marcar la casilla.

También sigue el **idioma y la región** de su Recalbox; si los cambia, el DMD los sigue en unos segundos (scripts al día).

### Idioma prioritario (tema sin variante): desmarcado por defecto

![Burbuja: idioma prioritario](img/logos-systemes/es/affichage_aide_lang_priority.png)

Solo cuenta para un tema que **no tiene variante** en el idioma de su Recalbox.

- **Desmarcado**: el DMD hace como la Recalbox: logo del tema para su idioma, luego para su región, luego logo base del tema (a menudo en inglés). La imagen por defecto traducida solo se usa si el tema **no** tiene ningún logo para ese sistema.
- **Marcado**: el DMD prefiere la **imagen por defecto traducida** (carpeta `systems/_defaults/fr` o `es`, instalada por el **Modo 2** del toolkit) al logo base del tema. El DMD puede entonces **diferir de la pantalla de la Recalbox**.

Una variante de idioma proporcionada por el tema **siempre tiene prioridad**. El ajuste se aplica en el próximo cambio de sistema.

### Logos reales de las consolas

![Burbuja: logos reales](img/logos-systemes/es/affichage_aide_reels.png)

Menú de tres valores: **Desactivado**, **Todos los temas**, **Solo los temas marcados**. Sustituye los logos de región y base del tema por los **logos reales de las consolas** (§ 3).

![El modo «Solo los temas marcados»](img/logos-systemes/es/affichage_theme_reels_sel.png)

En el modo **Solo los temas marcados** aparecen dos elementos:

- **Marcar automáticamente los temas nuevos**: cualquier tema nuevo que anuncie la Recalbox se marca por usted.
- La lista **Temas afectados**: los temas instalados en la tarjeta SD **o ya anunciados por la Recalbox**. Marque los que deben recibir los logos reales. Si no se conoce ningún tema, un mensaje le pide que seleccione un tema en Recalbox.

Termine con **Guardar** (abajo de la página).

<a name="ch2"></a>

## 2 · El tema de Recalbox, seguido al vuelo

![El tema de Recalbox en el DMD](img/logos-systemes/es/logos_themes.png)

El DMD muestra los logos del **tema activo de su Recalbox**, en su **idioma y región**. Para que el DMD tenga esos logos hay que **enviarlos** desde el toolkit: página **Temas** (guía «Temas: enviar, actualizar, borrar»). Sin eso, un logo ausente vuelve al logo por defecto.

<a name="ch3"></a>

## 3 · Los logos reales de las consolas

![Logos del tema y logos reales](img/logos-systemes/es/logos_reels.png)

En lugar de los logos dibujados por el tema, el DMD puede mostrar los **logos reales de marca**: un gran número de sistemas (no se ha vuelto a contar la cifra exacta), con variantes **USA / Europa / Japón** elegidas según la **región ajustada en su Recalbox**. La variante de idioma del tema mantiene la prioridad.

![El Modo 20 del toolkit](img/logos-systemes/es/mode20.png)

1. Toolkit → **Avanzado** → **Modo 20 — Logos reales (consolas)** (categoría «Obtener contenido»). Pulse **Descargar los logos reales**: **no hay nada que elegir** (ni carpeta de ROM ni sistemas). El modo descarga **solo** la carpeta `logos-reels` desde GitHub, sin tocar el resto de la tarjeta:
   - **DMD ESP32**: los archivos llegan a la carpeta de trabajo (`systems/_defaults/_themes/logos-reels`); cópiela luego en la tarjeta microSD con el panel habitual.
   - **Raspberry Pi** (demonio **3.74 o superior**): si responde en la red, los archivos se le envían **directamente por Wi-Fi**, sin tarjeta microSD.
   - El **firmware 3.98 o superior** usa estos logos cuando la opción está activada en la página Pantalla. El Modo 20 también se puede marcar en el Modo 1.
2. Página web → **Pantalla** → *Logos reales de las consolas*: **Todos los temas** o **Solo los temas marcados**.

Los logos ausentes del conjunto (géneros, favoritos…) conservan el del tema.

<a name="ch4"></a>

## 4 · Un juego sin imagen

El DMD muestra una **tarjeta de texto** con el nombre del juego (el **Modo 18** las regenera solo). En su defecto, muestra la **imagen de reserva**: vea su guía.

<a name="ch5"></a>

## 5 · ¿No funciona?

### El DMD muestra la carátula en lugar del logo
**Perfil de scrape** incorrecto: elija la versión correcta de Recalbox en el toolkit y repita el scrape (tipo de logo **CLEAR** en Recalbox 10/11). El **Modo 8** lista lo que existe de verdad.

### El logo no está en el idioma o la región correctos
El DMD sigue los de **su Recalbox**: cámbielos en Recalbox. Si no se mueve nada, repita el **Modo 9** (script `dmd_udp_resync`). Si su tema no tiene variante para su idioma, pruebe **Idioma prioritario** (§ 1).

### El DMD no muestra los logos de mi tema
El tema no se ha enviado al DMD (guía «Temas: enviar, actualizar, borrar»), o **Seguir el tema de Recalbox** está desmarcado.

### Los logos reales no se muestran
El **Modo 20** no se ha lanzado, el menú está en **Desactivado**, o el tema no está marcado en el modo «Solo los temas marcados».

→ Para ir más lejos: guías «Temas: enviar, actualizar, borrar» e «Imagen de reserva y animación de arranque».
