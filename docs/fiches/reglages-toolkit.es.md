# 32. ⚙️ Toolkit: la pestaña Configuración

[🇬🇧 English](reglages-toolkit.md) · [🇫🇷 Français](reglages-toolkit.fr.md) · **🇪🇸 Español**

> La pestaña **Configuración** del toolkit de PC reúne cinco ajustes que se hacen **una vez por todas**: el idioma, el aspecto, la versión de su Recalbox, el umbral de los sistemas «lentos» y la dirección del DMD. Esta guía los repasa y después indica dónde mirar cuando algo va mal (pestañas **Logs** y **Ayuda**). Los ajustes del **propio DMD** se hacen en su página web (vea la guía «Página Ajustes»).

▶️ **Ver el vídeo**: <https://youtu.be/a67crZAiOVI?t=90>

*Capturas hechas con el toolkit **253130 (estable)**.*

## 1 · La pestaña Configuración

![La pestaña Configuración](img/reglages-toolkit/es/reglages_toolkit.png)

Sus elecciones se **memorizan** en un archivo de preferencias: junto a la aplicación si puede escribir allí (versión portable); si no, en la carpeta `%APPDATA%\RecalBoxDMD`. Se recuperan, pues, en cada inicio.

### Idioma

**Français, English o Español.** El cambio es **inmediato**: los nombres de las pestañas, los botones, los textos y el enlace de café/Discord pasan al nuevo idioma sin reiniciar. La pestaña **Ayuda** también sigue este idioma. Los informes de diagnóstico y algunos archivos que la herramienta escribe por usted se quedan en su idioma de origen.

### Tema

El tema es el **aspecto de la ventana**: colores e imagen de fondo. La opción **Aleatorio** (por defecto) elige uno al azar, por eso el fondo cambia de un inicio a otro. Las demás opciones llevan el nombre de una consola: `atari2600`, `default`, `dreamcast`, `gameboy`, `megadrive`, `n64`, `neogeo`, `playstation` y `snes`. El cambio se aplica enseguida a todas las páginas. Un tema solo cambia el aspecto: ninguna herramienta funciona de otro modo.

### Versión de Recalbox (scrape de marquee/logo)

Es el **perfil de lectura de sus logos**. Las versiones de Recalbox no guardan la marquee en el mismo sitio: el toolkit debe saber dónde buscar en el `gamelist.xml` y en las carpetas de medios. Tres perfiles:

| Perfil | Etiqueta leída en el gamelist | Carpeta de imágenes | Usar con |
|---|---|---|---|
| **11.x-10.1** | `logo` | `media/wheels/` (PNG) | Recalbox 11 y Recalbox 10.1 |
| **9.x** | `thumbnail` | `media/thumbnails/` (PNG, GIF) | Recalbox 9 (hacer el scrape en el campo «miniatura») |
| **legacy** | `image` | `media/images/` (PNG, GIF) | versiones antiguas |

Este ajuste es **el mismo** que la pregunta «Versión de Recalbox» de los modos 1, 3, 8 y 18: modificarlo aquí lo modifica en todas partes. Si duda de qué marcar en el scraper de su Recalbox, el botón **¿Cómo hacer el scrape?** de esos modos lo explica con capturas.

### Umbral flag L (sistemas lentos)

Cuando el toolkit fabrica el índice de sistemas (`systems_cache.dat`), marca con un **flag L** («lento») una parte de un sistema en cuanto contiene **más archivos convertidos** que este número (el recuento se hace **por tramo alfabético** de los juegos del sistema, no sobre el sistema entero). El DMD muestra entonces una **imagen de espera** mientras se carga la imagen real. Valor por defecto **800**, ajustable de **100 a 50 000** de 100 en 100.

- **Súbalo** si su tarjeta microSD es rápida: se marcarán menos sistemas como lentos.
- **Bájelo** si es lenta.

El valor se guarda al validar (Intro) o al salir del campo. Se tiene en cuenta **la próxima vez que reconstruya** el índice (modos 1 y 7), no en una tarjeta ya preparada.

### Dirección del DMD (IP o nombre)

El toolkit busca solo su DMD en la red. Este campo **solo hay que rellenarlo si no lo encuentra** (red particular, varios DMD, un nombre que no se resuelve). **Déjelo vacío para la detección automática.** Una dirección escrita aquí tiene **prioridad** sobre la detección. El toolkit quita por usted un posible `http://` al principio y las `/` del final. La usan las herramientas que hablan con el DMD por la red: diagnóstico, actualización del firmware, animaciones de arranque, envío de la imagen de reserva, pestañas Playlist y Personalizar con una Raspberry Pi…

⚠️ Una dirección **fija** escrita aquí deja de ser válida si el DMD cambia de dirección (DHCP). Si el toolkit «ya no encuentra» un DMD que funciona, **vacíe este campo** para devolver el control a la detección.

## 2 · Dónde mirar cuando algo va mal

### La pestaña Logs

Todo lo que el toolkit escribe mientras trabaja está ahí. El filtro **Nivel** muestra **Todo**, **Avisos + Errores** o solo **Errores**. Es el primer sitio donde mirar en caso de problema, y lo que hay que copiar para comunicar un fallo. Los botones **Copiar** y **Exportar** sirven para sacarlo, **⤒ Inicio** y **⤓ Final** para navegar por un registro largo. Durante un proceso, esta pestaña **parpadea** si llega un aviso o un error.

### La pestaña Ayuda

El manual del toolkit (`HELP`), en el idioma elegido más arriba. **Abrir en el navegador** lo muestra a gran tamaño, con su índice clicable.

### El número de compilación

Está en la **barra de título** de la ventana (por ejemplo *build 253130*). Indíquelo siempre al pedir ayuda: dice qué versión del toolkit usa.

## 3 · ¿No funciona?

### El toolkit no encuentra mi DMD

Compruebe que está **encendido** y en la **misma red** que el PC y escriba su dirección IP en **Dirección del DMD**. Si ya había escrito una dirección, compruebe que sigue siendo la correcta (o vacíe el campo).

### No se encuentran mis logos («imágenes que faltan»)

Compruebe el perfil **Versión de Recalbox**: un perfil equivocado hace buscar los logos en un sitio equivocado. 11 y 10.1 → *11.x-10.1*; 9 → *9.x*.

### La ventana ha cambiado de idioma o de aspecto sola

Es normal con el tema **Aleatorio**: elija un tema fijo en la lista. En cuanto al idioma, se memoriza el último que eligió aquí.

### Quiero empezar de cero

Cierre el toolkit y elimine el archivo de preferencias (junto a la aplicación, o en `%APPDATA%\RecalBoxDMD`): se recreará con los valores por defecto en el siguiente inicio.

→ Para ir más lejos: guías «La pestaña Avanzado», «Página Diagnóstico», «Página Ajustes» (ajustes del DMD).
