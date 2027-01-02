# 24. 😴 Reposo de la Recalbox: ¿qué muestra el DMD?

[🇬🇧 English](veille-recalbox.md) · [🇫🇷 Français](veille-recalbox.fr.md) · **🇪🇸 Español**

> Cuando su Recalbox pasa a **reposo** (el salvapantallas), puede lanzar **demos de juegos** o reproducir **clips de vídeo de juegos**. Esta guía explica qué muestra el DMD durante estos reposos, cómo elegirlo y cómo añadir **GIF del juego** durante las demos.

▶️ **Ver el vídeo**: <https://youtu.be/DnQDkZfL2Ms?t=74>

## 1 · Antes de empezar

- Los scripts de la Recalbox deben estar instalados y al día (**Modo 9** de la herramienta de PC). Son ellos los que avisan al DMD de que la Recalbox se duerme, se despierta o lanza un juego de demostración.
- El **tipo de reposo** (demo de juegos, clips de vídeo, etc.) y el **retardo antes del reposo** se ajustan **en la propia Recalbox**, no en el DMD. El DMD no elige el reposo: se adapta al que usted haya elegido. El camino se detalla justo debajo.
- El ajuste del DMD está en la página web **Pantalla**, en el bloque **Reposo de Recalbox**.

## 2 · ¿Dónde se ajusta el reposo en la Recalbox?

En la Recalbox, con su mando (o el mando virtual de la interfaz web de la Recalbox):

1. Pulse **START** para abrir el **Menú principal**.

   ![El menú principal de la Recalbox](img/veille-recalbox/es/rb_menu_principal.png)

2. Elija **Configuración de la interface**.

   ![El menú Configuración de la interface](img/veille-recalbox/es/rb_menu_interface.png)

3. Elija **Protector de pantalla**. Aparecen tres ajustes:

   ![La pantalla Protector de pantalla](img/veille-recalbox/es/rb_menu_economiseur.png)

   - **Salvapantallas a los**: el retardo de inactividad antes de que empiece el reposo (10 minutos en la captura).
   - **Comportamiento del salvapantallas**: el **tipo de reposo** (aquí « gameclip video only »). Este ajuste es el que determina lo que seguirá el DMD.
   - **Sistemas para mostrar en demo/juego…**: la selección de sistemas afectados.

4. Pulse **START** para cerrar el menú.

> Esta captura se hizo en una Recalbox 11 (build « patron »). Los nombres pueden variar un poco de una versión a otra.

## 3 · ¿Qué ocurre con cada tipo de reposo?

| Reposo de la Recalbox | Lo que hace el DMD |
|---|---|
| **Demo de juegos** (la Recalbox lanza juegos al azar) | Muestra el **logo (marquee) del juego lanzado** y cambia con cada juego nuevo. Opcionalmente *(solo alfa)*, añade **un GIF del juego**. |
| **Clips de vídeo de juegos** (la Recalbox reproduce extractos de vídeo) | Muestra el **logo del juego del clip en curso**. |
| **Otros reposos** (logos que rebotan, pantalla negra…) | Se **queda en su playlist**, con los widgets y el reloj según sus ajustes. |

Al **salir del reposo**, el DMD vuelve a la visualización de navegación.

## 4 · El bloque « Reposo de Recalbox » de la página Pantalla

![El bloque Reposo de Recalbox](img/veille-recalbox/es/affichage_veille_bloc.png)

Abra la página web del DMD, pestaña **Pantalla**, y baje hasta el bloque **Reposo de Recalbox**. El texto de introducción del bloque resume la regla: **marcado**, se sigue el logo del juego mostrado en reposo; **desmarcado**, es la playlist con los widgets y el reloj, como en los demás reposos.

Pase el ratón (o toque) sobre cada botón **?** para leer su burbuja de ayuda. Estas son las burbujas de este bloque.

### Demos de juegos

![Burbuja de ayuda Demos de juegos](img/veille-recalbox/es/affichage_aide_demo_follow.png)

En la versión **estable**, la fila solo tiene **una casilla: Logo**. En la versión **alfa** tiene **dos**: **Logo** y **GIFs**.

- **Logo marcado (por defecto)**: cuando la Recalbox está en reposo « demo de juegos », el DMD muestra el **logo (marquee) del juego lanzado en la demo** y **cambia con cada juego nuevo**.
- **Logo desmarcado**: el DMD **se queda en la playlist** (con widgets y reloj según sus ajustes), como en los demás reposos, **sin seguir** los juegos de la demo.

### Demos de juegos: la casilla « GIFs » (🧪 solo ALFA)

> 🧪 Esta casilla **no existe en la versión estable**. Solo aparece en el canal **ALFA**, por lo que no se muestra en las capturas de esta guía.

Esta casilla está **a la derecha** de la casilla Logo, con su propio **?**.

- **Marcada**: tras el logo del juego, el DMD reproduce **un GIF cuyo nombre coincide con el título del juego** y luego **vuelve al logo**, en bucle.
- **Desmarcada (por defecto)**: solo el logo.

Conviene saber:

- La cantidad es **fija: 1 GIF** por pasada. No hay ajuste de cantidad en las demos.
- La casilla **Logo debe estar marcada**: los GIF se añaden al logo, no lo sustituyen.
- Los GIF se buscan en la carpeta **`/gifs`** de la tarjeta SD (nombre del GIF = título exacto del juego) y en **`/gifs_jeux`** si la usa: véase la guía « Pantallas en juego », bloque « GIF del juego ».
- Los **clips de vídeo no tienen esta opción**: son demasiado cortos.

### Clips de vídeo de juegos

![Burbuja de ayuda Clips de vídeo](img/veille-recalbox/es/affichage_aide_clip_follow.png)

- **Marcado (por defecto)**: cuando la Recalbox está en reposo « clips de vídeo de juegos » (extractos de vídeo pregrabados), el DMD muestra el **logo (marquee) del juego del clip en curso**.
- **Desmarcado**: el DMD se queda en la playlist (con widgets y reloj según sus ajustes), como en los demás reposos.

## 5 · Guardar

Haga clic en **💾 Guardar** en la parte inferior de la página. El DMD envía enseguida sus ajustes a la Recalbox: **no hace falta reiniciar**. Los botones **Guardar y reiniciar**, **Reiniciar** y **Reanudar DMD** se explican en la guía « Pantallas en juego » (sección « Los cuatro botones de abajo »).

> Tras guardar, la página **copia su mensaje en la pantalla del DMD** (« Guardando… »): el DMD pasa entonces a modo « pausa / configuración » y puede quedarse congelado en ese mensaje. Haga clic en **▶ Reanudar DMD** para que retome su visualización normal.

## 6 · Algunos casos típicos

- **Quiero un DMD « vivo » durante el reposo**: deje marcado **Demos de juegos: Logo** (y, en la versión alfa, marque también **GIFs** si tiene GIF con el nombre de sus juegos).
- **Prefiero el reloj y mis widgets por la noche**: desmarque **Demos de juegos** y **Clips de vídeo de juegos**. El DMD reproduce entonces su playlist, sus widgets y su reloj, incluso según los **periodos de activación** de cada widget (véase la guía « Widgets »).
- **El reposo de mi Recalbox es una pantalla negra**: nada que ajustar aquí, el DMD se queda en la playlist.

## 7 · ¿No funciona?

### El DMD no sigue el reposo

1. Compruebe la **casilla correspondiente** en el bloque Reposo de Recalbox y luego haga clic en **Guardar**.
2. Compruebe que el **tipo de reposo** de la Recalbox es el que espera (demo o clips). El DMD no puede seguir una demo si la Recalbox está en pantalla negra.
3. ¿Están al día los **scripts del Modo 9**? Un banner naranja en la parte superior de las páginas web lo indica. Ejecute el Modo 9 de la herramienta de PC y luego **reinicie la Recalbox**.
4. ¿Está activado el **modo Recalbox nativo** en la página Ajustes? En ese modo, el DMD ya no ejecuta ninguna de sus funciones.

### El DMD se queda en el mensaje « Guardando… »

Es el modo « pausa / configuración »: haga clic en **▶ Reanudar DMD** en la página web.

### No hay GIF en la demo (solo alfa)

¿Está en el canal **ALFA**? ¿Está marcada la casilla **GIFs**? ¿Y la casilla **Logo**? ¿El GIF lleva **exactamente el título del juego**? Sin un GIF que coincida, solo se muestra el logo.
