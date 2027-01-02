# 23. 🏆 Pantallas en juego: hi-score, info, descripción, logros, GIF del juego y desafío

[🇬🇧 English](in-game-screens.md) · [🇫🇷 Français](in-game-screens.fr.md) · **🇪🇸 Español**

> Mientras un juego está en marcha, o cuando recorre sus listas de juegos, el DMD puede alternar el **marquee** (el logo del juego) con **paneles**: **Hi-score**, **Info del juego**, **Descripción** y, aparte, los **logros de RetroAchievements** y el **Desafío**. Una opción más, los **GIF del juego**, de momento solo existe en la versión **ALFA** del firmware. Todo se ajusta en la página **Pantalla** del DMD. Esta guía repasa cada ajuste.

▶️ **Ver el vídeo**: <https://youtu.be/DnQDkZfL2Ms?t=24>

## 1 · Antes de empezar

- Los scripts de la Recalbox deben estar instalados **y al día** (**Modo 9** de la herramienta de PC, véase la guía « Scripts Recalbox »). **La Recalbox decide cuándo enviar** un panel: sin los scripts, las casillas no sirven de nada.
- El DMD debe conocer la dirección de la Recalbox (página **Wi-Fi**, campo « IP de Recalbox »). Cuando guarda la página Pantalla, el DMD **envía enseguida sus ajustes** a la Recalbox. También los reenvía con cada mensaje de presencia. No hace falta reiniciar.
- Solo existen **tres tipos de contexto**: **En juego** (hay una partida en marcha), **Navegación** (recorre una lista de juegos) y **reposo** (demo o clips, véase la guía « Reposo de la Recalbox »).

## 2 · Cómo funciona la rotación

El DMD no muestra todos los paneles a la vez. Sigue siempre el mismo ciclo:

1. El **marquee del juego** se queda en pantalla.
2. Pasado el retardo ajustado (véase « Repetición »), se muestra el **primer panel**, se reproduce y vuelve el marquee.
3. El retardo vuelve a transcurrir, se muestra el **panel siguiente**, y así en bucle mientras el juego siga en marcha o seleccionado.

**El orden es fijo**: Hi-score → Descripción → Info del juego → GIF del juego *(solo alfa, y solo en juego, nunca en navegación)*.

Tres reglas que conviene conocer:

- **Un panel sin contenido se salta.** Si un juego no tiene descripción en su `gamelist.xml`, el panel Descripción no aparece para él y no « gasta » un turno de rotación en balde.
- **Un solo panel a la vez, nunca junto con la playlist.** Estos paneles solo se muestran durante un juego (o la navegación), nunca durante la playlist ni los widgets.
- **El marquee vuelve siempre** solo entre dos paneles.

![El primer bloque de la página Pantalla](img/ecrans-en-jeu/es/affichage_hiscore_bloc.png)

*Las casillas mostradas son los ajustes del DMD usado para la captura: los suyos pueden ser distintos.*

## 3 · Fila por fila: el bloque « Hi-score / Info / RetroAchievements »

Cada fila tiene un botón **?**: al pasar el ratón por encima (o al tocarlo en el móvil), una burbuja explica la función. Esto es lo que dice cada una y lo que hay que recordar.

### Las cuatro filas con dos columnas

Para **Hi-score**, **Info del juego**, **Descripción** y **RetroAchievements**, la fila tiene dos casillas: **En juego** y **Navegación**. Marque el contexto en el que quiere ver ese panel.

| Fila | En juego | Navegación |
|---|---|---|
| Hi-score | sí | sí |
| Info del juego | sí | sí |
| Descripción | sí | sí |
| RetroAchievements | sí | **en gris**: aún no disponible |

La casilla **Navegación** de RetroAchievements está **en gris** a propósito: mostrar, para un juego simplemente resaltado en la lista, el número de logros obtenidos sobre el total aún no está hecho.

### 🏆 Hi-score

![Burbuja de ayuda Hi-score](img/ecrans-en-jeu/es/affichage_aide_hiscore.png)

Muestra la **mejor puntuación registrada** del juego: una clasificación de varios puestos, con el título **HI-SCORE**, el puesto, las iniciales y la puntuación. El **puesto 1 se muestra más grande**.

**Importante: no es su puntuación en directo.** Es la clasificación **registrada** para ese juego, nunca la puntuación de la partida que se está jugando.

¿De dónde sale la clasificación? El DMD busca en **tres niveles**, en este orden, y se detiene en el primero que responde:

1. **El verdadero archivo de puntuaciones del emulador** (archivo `.hi`), leído y descodificado gracias a un manifiesto de unos **3 100 juegos de arcade** (FBNeo y MAME). Es el caso ideal: son **sus** puntuaciones reales, actualizadas en cada partida.
2. **Una tabla de puntuaciones verificada a mano**, para los juegos cuyo emulador nunca escribe un archivo de puntuaciones. Estos valores se leyeron directamente en la pantalla del juego. Son **fijos**: son las puntuaciones de fábrica, no las suyas.
3. **Una tabla de reserva**: para un juego de arcade (FBNeo o MAME) sin archivo ni tabla, el DMD muestra una clasificación ficticia (**ShaN 2026 / RecalBox 2026**), para que el panel exista de todos modos. **No son puntuaciones reales.** En cuanto el juego obtiene un archivo de puntuaciones real o una tabla verificada, esta reserva desaparece sola.

Las **consolas** (NES, Mega Drive…) no tienen equivalente: **no se muestra ningún panel Hi-score** para ellas.

![El panel Hi-score en el DMD](img/ecrans-en-jeu/es/01_hiscore.png)

### ℹ️ Info del juego

![Burbuja de ayuda Info del juego](img/ecrans-en-jeu/es/affichage_aide_info.png)

Muestra el **desarrollador, editor, año, número de jugadores y nota** del juego (el **género** también forma parte de la información leída), tal como figuran en su base de Recalbox (`gamelist.xml`, rellenada por el **scrape**). Solo se leen los campos **rellenados**; si el juego no tiene ninguno, el panel se salta. La nota se convierte en una nota sobre 5, y el año es solo el año. Ejemplo de visualización dado por la burbuja:

```
Desarrollador: Capcom
Editor: Capcom
Año: 1990
Jugadores: 1-2
Nota: 4/5
```

![El panel Info del juego en el DMD](img/ecrans-en-jeu/es/02_infos.png)

### 📖 Descripción

![Burbuja de ayuda Descripción](img/ecrans-en-jeu/es/affichage_aide_description.png)

Muestra el **resumen del juego** (la sinopsis del scrape), con **desplazamiento vertical**, una palabra entera por línea. Se muestra **tal cual, en el único idioma que usted rastreó**: el DMD no lo traduce. Los acentos se sustituyen por la letra simple (el DMD no muestra caracteres acentuados). Un resumen demasiado largo se **corta hacia los 450 caracteres**, al final de una palabra, y termina con « ... ». Sin descripción en la base, este panel se salta.

### 🎖️ RetroAchievements

![Burbuja de ayuda RetroAchievements](img/ecrans-en-jeu/es/affichage_aide_ra.png)

Muestra el **nombre del logro** en el instante exacto en que lo desbloquea, durante la partida. Este panel no entra en la rotación: **se muestra en cuanto ocurre el evento** y luego vuelve el marquee. Hace falta una cuenta de RetroAchievements configurada en la Recalbox.

![Un logro en el DMD](img/ecrans-en-jeu/es/03_achievement.png)

Para reproducir la **alerta exacta dibujada por EmulationStation** (la imagen del logro con su título), existe un ajuste experimental en la página **Ajustes**: « Alertas RetroAchievements de ES ». Véanse la guía « Ajustes » y la sección 8 más abajo.

## 4 · Los tres deslizadores de ritmo

### Repetición en juego

![Burbuja de ayuda Repetición en juego](img/ecrans-en-jeu/es/affichage_aide_repeat.png)

Deslizador de **0 a 10**. Ajusta **cuánto tiempo se queda el marquee en pantalla entre dos paneles**, en « ciclos » de marquee (un ciclo ≈ **7 segundos**).

- **3** (por defecto): « cada 3 ciclos » = unos **21 segundos** de marquee antes de cada panel.
- **1**: un panel cada 7 segundos más o menos (rotación muy rápida).
- **10**: unos 70 segundos de marquee antes de cada panel.
- **0**: **ninguna rotación de paneles** en juego. Solo queda el marquee. Excepción *(solo alfa)*: si los **GIF durante el juego** están activados (véase la sección 5), siguen reproduciéndose solos.

El ajuste se expresa en ciclos y no en segundos para **no solapar nunca** dos visualizaciones.

### Repetición en navegación

![Burbuja de ayuda Repetición en navegación](img/ecrans-en-jeu/es/affichage_aide_repeat_browse.png)

Mismo principio, pero para la **navegación por las listas** de juegos. Es un **ajuste independiente**, con su propio valor, de 0 a 10. Elija un valor distinto del de juego si quiere un ritmo más rápido al recorrer la lista.

### Retardo de inmovilidad (navegación)

![Burbuja de ayuda Retardo de inmovilidad](img/ecrans-en-jeu/es/affichage_aide_dwell.png)

Deslizador de **3 a 20 segundos** (5 por defecto). Es el tiempo que hay que **quedarse quieto sobre un juego** de la lista antes de que empiecen a mostrarse los paneles hi-score / info / descripción. El mínimo de **3 segundos** se impone para que un panel **no se active nunca durante un desplazamiento normal**: mientras recorre los juegos, solo se muestra el marquee.

## 5 · 🎞 El bloque « GIF del juego » (🧪 solo ALFA)

> 🧪 **Esta función aún no existe en la versión ESTABLE del firmware.** En la versión estable, la página Pantalla no tiene este bloque. Solo lo verá en el canal **ALFA** (página **Ajustes** → canal del firmware). No aparece en las capturas de esta guía, que usan la versión estable.

Este bloque añade a la rotación **GIF animados vinculados al juego**. Después de las demás pantallas (logo, hi-score, info…), el DMD reproduce el número de GIF elegido y vuelve al logo.

### GIF durante el juego

- **Marcado**: durante una partida, el DMD reproduce GIF del juego. Funciona **incluso con la repetición en juego a 0** (la rotación solo contiene entonces los GIF). **En reposo « demo de juegos », se reproduce un único GIF en cada pasada.**
- **Desmarcado (por defecto)**: ningún GIF del juego.

¿Dónde encuentra el DMD estos GIF? **Busca automáticamente en la carpeta `/gifs`** de la tarjeta SD los GIF cuyo **nombre es exactamente el título del juego**. Por eso un GIF mal nombrado no se encuentra nunca.

### Modo mixto

Aquí interviene una segunda carpeta, **`/gifs_jeux`**, que usted rellena.

- **Desmarcado (por defecto), modo « exclusivo »**: si `/gifs_jeux` contiene **al menos un GIF**, el DMD **solo lee esa carpeta**. Un juego sin ningún GIF en ella **no tiene GIF en absoluto**. Sin carpeta, o con la carpeta vacía: búsqueda automática en `/gifs`.
- **Marcado, modo mixto**: un juego con GIF en `/gifs_jeux` lee **solo esos**. Un juego que **no tiene ninguno** en esa carpeta **recurre a la búsqueda automática** en `/gifs`. Sin efecto si `/gifs_jeux` está vacía o no existe.

### GIF por pasada

Deslizador de **1 a 5**. En cada pasada por la rotación, el DMD reproduce **tantos GIF** antes de volver al logo.

> Para **corregir una mala detección** (un juego que toma el GIF equivocado), el texto de la página remite a la **herramienta de PC, pestaña de personalización** (véanse la guía « Crear sus GIF » y la guía « Logos personalizados »).

## 6 · 📅 El Desafío de Recalbox

El **Desafío** es un caso aparte que **sustituye** a la rotación normal:

- **Lanza un juego desde el menú « Desafíos » de EmulationStation** (una verdadera sesión de desafío): durante la partida, el DMD muestra **solo el tablero del desafío** (la clasificación del mes) con el marquee. Hi-score, info y descripción quedan **suspendidos**.
- **Recorre el sistema « challenges »**: lo mismo, el tablero del desafío se muestra para cada juego.
- **El mismo juego lanzado normalmente** (desde su lista habitual, favoritos incluidos): **comportamiento normal**, nunca el tablero del desafío.

La clasificación viene del uso compartido de su Recalbox. Para ver el desafío **fuera de una partida**, use el widget **Recalbox: desafío** (véase la guía « Widgets »).

![El tablero del desafío en el DMD](img/ecrans-en-jeu/es/04_challenge.png)

## 7 · Los cuatro botones de abajo

![Los botones Guardar, Guardar y reiniciar, Reiniciar y Reanudar DMD](img/ecrans-en-jeu/es/affichage_theme_bloc.png)

Estos botones son los mismos en todas las páginas de ajustes:

- **💾 Guardar**: escribe sus ajustes en el archivo `config.ini` de la tarjeta SD y los envía a la Recalbox. **No hace falta reiniciar** para las casillas de esta página.
- **🔄 Guardar y reiniciar**: guarda y luego reinicia el DMD. Úselo para los ajustes que piden un reinicio (no los de esta página).
- **🔄 Reiniciar**: reinicia el DMD **sin guardar nada**.
- **▶ Reanudar DMD**: cuando guarda (o aparece un mensaje en la página), la página **copia ese mensaje en la pantalla del DMD** y lo pone en modo « pausa / configuración »: la visualización normal se interrumpe. Este botón **reanuda la visualización normal**.

## 8 · Ajustes vecinos en la página Ajustes

Dos opciones de la página **Ajustes** afectan directamente a estas pantallas:

- **Alertas RetroAchievements de ES (experimental)**: muestra en el DMD **la alerta de logro dibujada por la propia EmulationStation**. En la Recalbox hay que poner `dmd.zedmd.wifi` en la **dirección IP del DMD**, y luego reiniciar el DMD y la Recalbox. Mientras EmulationStation no se haya conectado al DMD, el logro se muestra **en texto**. Durante **Pinball**, solo en una partida de VPinball. Si no se ve ES, la página muestra el aviso « ES no visto: logros en texto (¿ZeDMD WiFi?) ».
- **Modo Recalbox nativo**: el DMD **ya no ejecuta ninguna** de estas funciones (ni hi-score, ni info, ni logros) y pasa a ser un simple visor controlado por la Recalbox. Véase la guía « Modo Recalbox nativo ».

## 9 · ¿No funciona?

### No aparece ningún panel

1. ¿Están al día los **scripts de la Recalbox**? Un banner naranja en la parte superior de la página web lo indica (« Actualización de los scripts de Recalbox disponible »). Ejecute el **Modo 9** de la herramienta de PC y luego **reinicie la Recalbox**.
2. ¿Está marcada la casilla del panel **para el contexto correcto** (En juego ≠ Navegación)?
3. **Repetición** a 0: ya no hay rotación, véase más arriba.
4. ¿Está activado el **modo Recalbox nativo** en la página Ajustes?

### No hay panel Hi-score para mi juego

Es una consola, o el juego es desconocido: solo los juegos **de arcade** (FBNeo, MAME) tienen panel hi-score. Para un juego de arcade desconocido, verá la tabla de reserva **ShaN / RecalBox 2026**, véase más arriba.

### La puntuación mostrada no es la de mi partida

Es normal: es la clasificación **registrada**, no la puntuación en directo. Se actualiza cuando el emulador escribe su archivo de puntuaciones, por lo general al terminar la partida.

### No hay descripción, o está en otro idioma

La descripción viene de su `gamelist.xml`: vuelva a lanzar un **scrape** en el idioma deseado (véase la guía « Rastrear su Recalbox »). El DMD no cambia su idioma.

### El panel tarda muchísimo en llegar

Es el ajuste de **repetición** (3 por defecto ≈ 21 s). Bájelo en la página Pantalla. En navegación, también cuenta el **retardo de inmovilidad** (5 s por defecto).

### Ninguna pantalla en reposo ni en demo

Estos paneles solo funcionan **durante un juego en marcha o en navegación**. Para el reposo, véase la guía « Reposo de la Recalbox ».

## 10 · Para ir más lejos

- Los logos de sistemas y el tema: guía « Logos de sistemas » y guía « Temas ».
- Crear sus GIF de juegos: guía « Crear sus GIF ».
- Scripts y actualizaciones de la Recalbox: guía « Scripts Recalbox ».
