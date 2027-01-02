# 12. 🖼️ DMD GIF Creator: fabricar sus GIF de 128×32

[🇬🇧 English](gif-creator.md) · [🇫🇷 Français](gif-creator.fr.md) · **🇪🇸 Español**

> **DMD GIF Creator** (Windows, gratuito, sin instalación) convierte imágenes, logos, vídeos, GIF existentes y textos en GIF de **128×32** legibles en el DMD. Puntúa él mismo la legibilidad de cada resultado y procesa carpetas enteras. Esta guía recorre las **8 pestañas**. El manual completo (FR/EN/ES) está en el repositorio del proyecto.

▶️ **Ver el vídeo**: <https://youtu.be/cDK3jHI1laY?t=30>

*Capturas hechas con la versión **3.2.8** (ventana en tema oscuro, interfaz en francés), con logos de ejemplo fabricados para la ocasión. Una excepción: la ventana «Revisar» (§ 3) no se pudo volver a capturar, se describe según el manual.*

Abajo a la izquierda de la ventana, bajo el botón **Salir**, encontrará el logo del autor, un enlace **☕ Invíteme a un café** y un enlace **Unirse al Discord**. Abajo, una **barra de estado** («Listo», «2 imágenes | 0 manuales»…) y una **barra de progreso** durante los procesos.

<a name="ch1"></a>

## 1 · Conseguirlo

Página **Releases** del proyecto: <https://github.com/shan-aya/DMD_GIF_creator/releases/latest>. Es un ejecutable autónomo: descargue, ejecute y listo.

⚠️ El ejecutable **no está firmado**: en el primer arranque, Windows SmartScreen puede mostrar «Windows protegió su PC»: **Más información** y luego **Ejecutar de todas formas**. Durante un lote grande, la aplicación lanza varias copias de sí misma y escribe muchos archivos; un antivirus anti-ransomware puede alarmarse por error (falso positivo): restaure desde la cuarentena y añada la aplicación a las exclusiones.

Las pestañas: **AUTO · MANUAL · VIDEO · GIF · TEXTSCROLL · AJUSTES · DEBUG · AYUDA**. Pasar el ratón por un ajuste poco evidente muestra una información emergente; la pestaña AYUDA contiene el manual completo.

<a name="ch2"></a>

## 2 · Pestaña AUTO: una imagen, seis propuestas

![La pestaña AUTO](img/gif-creator/es/gc_auto.png)

Es la pestaña para procesar muchas imágenes rápido. En la captura hay dos logos de ejemplo cargados y el primero está seleccionado: a la izquierda la **lista de imágenes** y el marco **Información de la imagen** (nombre, formato, dimensiones, modo, peso); a la derecha la **imagen original** con la decisión de la aplicación («✓ Optimizado elegido (puntuación 3,46), base Fill (scrolling): logo ancho → Fill impuesto»), la **vista previa DMD principal** en LED redondos y las **seis propuestas** con su nota. Antes de cargar nada, estas zonas quedan negras con «Esperando…» y «Arrastre y suelte una carpeta o imágenes aquí».

### Los ajustes globales (banda superior)

| Ajuste | Función |
|---|---|
| **FPS** | Fotogramas por segundo (1 a 60). |
| **Duración (s)** | Duración objetivo de la animación. |
| **Velocidad de scroll** | Velocidad de desplazamiento (0,1 a 10). |
| **Contraste / Saturación** | Aplicados con una protección que evita «quemar» a blanco los píxeles ya claros. |
| **Colores GIF** | Paleta final: de 8 a 256 colores. |
| **Modo DMD / Forzar pixel-perfect** | Alineación exacta con la rejilla de LED y vista previa en LED redondos. **Una sola casilla compartida** por las pestañas AUTO, MANUAL, VIDEO y TEXTSCROLL. |
| **Perfil** | Vea más abajo. |

Cambiar un ajuste relanza el análisis de la imagen seleccionada.

### Los perfiles

Un **perfil** agrupa estos ajustes y tres opciones. Se suministran tres:

| Perfil | Para qué | Ajustes |
|---|---|---|
| **Genérico** | Cualquier uso | Sin regla de desplazamiento, sin límite, inversión de logos oscuros activa, 10 i/s. |
| **Logos Recalbox (navegación)** | Logos mostrados durante la navegación | Desplazamiento impuesto desde 2:1, ida y vuelta de 30 s como máximo, 15 i/s. |
| **DMD playlist** | GIF reproducidos en playlist | Desplazamiento impuesto desde 2:1, sin límite, 20 i/s. |

Las tres opciones, modificables a mano:

- **Desplazamiento impuesto desde (An/Al)**: un logo al menos N veces más ancho que alto se desplaza (**Fill**) en lugar de aplastarse (**Resize**). No se recorta nada.
- **Invertir los logos oscuros**: un logo oscuro sobre fondo transparente es invisible en un DMD negro; la aplicación prueba su versión invertida y solo la conserva si gana claramente. La inversión cambia también los colores (un contorno naranja pasa a azul).
- **Límite de ida y vuelta (s)**: más allá, el desplazamiento se acelera (no se recorta nada).

Botones: **➕** crea un perfil, **✏** abre el perfil, **💾** lo guarda, **🗑** borra un perfil personal o devuelve un perfil suministrado a sus valores de origen.

### Cargar las imágenes

- **📁** una carpeta entera (siempre escaneada de forma recursiva), **🖼️** archivos, o **arrastrar y soltar** en la ventana.
- Formatos: **PNG, JPG, BMP, GIF y raw565**. Las adiciones se acumulan y se eliminan los duplicados.
- **✓ / ✗ / ⇄**: seleccionar todo / deseleccionar / invertir; **🗑 Vaciar**; **🔓 Reautorizar** vuelve a poner en juego una imagen ya exportada. Clic derecho o **Supr** quita una imagen de la lista.
- Pulsar una imagen lanza su análisis. Decenas de miles de imágenes se cargan en unos segundos.

### Las seis propuestas

Para cada imagen se calculan seis renderizados:

1. **Resize**: la imagen entera, reducida.
2. **Fill (scrolling)**: la imagen más grande, que **se desplaza**.
3. **Optimizado**: el mejor de los dos según la puntuación, con limpieza y pixel-perfect conservados si mejoran el resultado. **Es el que se elige por defecto en un lote.**
4. a 6. **Artístico**: un efecto (fundido, onda, glitch…) sobre la 3. **🔄 Nueva propuesta** saca otro.

Pulsar una miniatura la elige. **🔒 Bloquear para el lote** (propuestas 1 a 3) impone esa propuesta a **todas** las imágenes del lote; solo una a la vez. La **vista previa DMD** muestra lo que verá el panel; la **lupa** y el deslizador **💡 Brillo LED** aparecen al pasar el ratón cuando el modo pixel-perfect está marcado.

**Un logo detallado casi siempre gana desplazándose (Fill)** en lugar de aplastarse.

### Procesar un lote

- **🚀 Procesar todo** o **✅ Procesar selección**; **⛔ Interrumpir** detiene.
- Elija una carpeta de salida **distinta y vacía**: sus fuentes **nunca se modifican**. Se reproduce el árbol de las fuentes.
- Las imágenes se procesan **en paralelo** (hasta 12 a la vez) con prioridad baja: el PC sigue siendo utilizable.

<a name="ch3"></a>

## 3 · La puntuación de calidad y la ventana «Revisar»

Cada GIF recibe una nota de **0 a 100** (píxeles encendidos, contraste, ocupación de la pantalla, número de fotogramas, duración) con sus **motivos** («pantalla casi vacía», «contraste bajo»…):

| Nota | Puntuación |
|---|---|
| Excelente | 86 a 100 |
| Bueno | 71 a 85 |
| Aceptable | 51 a 70 |
| Débil | 31 a 50 |
| Malo | 0 a 30 |

Es una **ayuda para la revisión**, no una decisión: la puntuación no mide el brillo, juzgue a ojo. Al final de un lote, el botón **🔍 Revisar** (o la propuesta de fin de lote) abre la ventana de revisión. Su información emergente dice: lista de los GIF del último lote, **ordenados de la puntuación más débil a la mejor**, con vista previa LED; un botón **Otra carpeta…** permite revisar otra; los GIF débiles pueden **moverse (nunca borrarse)** a la única carpeta `_a_revoir`. Sin lote procesado, el botón no abre nada. Esta es la ventana (captura de la versión 3.2.2, misma disposición según el manual):

![La ventana Revisar](img/gif-creator/es/gc_review.png)

- La lista va del **más débil al mejor**. Pulsar una fila muestra el GIF en renderizado LED y la **imagen fuente** sobre un damero gris.
- **Umbral** (30 por defecto) + **Mover ≤ umbral a _a_revoir**: los GIF débiles se **mueven, nunca se borran** (a `_a_revoir` de la carpeta de salida).
- **🪄 Proponer correcciones ≤ umbral**: para cada GIF débil, la aplicación prueba correcciones de la **imagen fuente** (vacío eliminado, oscuros aclarados, gamma/niveles, inversión) y rehace el GIF. La columna **Corrección** anuncia la ganancia (🪄 +40). **✓ Conservar esta versión** sustituye el GIF (el original va a `_a_revoir/_avant_correction`); **✗ Rechazar** no cambia nada. Una propuesta debe ganar al menos 10 puntos.
- **✎ Editar en MANUAL**: retocar a mano con los ajustes del lote.

Las puntuaciones se guardan en `dmd_scores.json` de la carpeta de salida.

<a name="ch4"></a>

## 4 · Pestaña MANUAL: ajustarlo todo usted mismo

![La pestaña MANUAL](img/gif-creator/es/gc_manual.png)

Ningún automatismo: usted elige cada efecto. Barra de herramientas: **Cargar**, **Recorte 128×32** (un marco 4:1 al píxel), **Zona** (limitar los efectos a una parte), **Deshacer / Rehacer** (historial completo), **Exportar GIF**, **Multi-imagen** y **Morphing** (fundido entre varias imágenes).

- **4 deslizadores en tiempo real**: Brillo, Contraste, Saturación, Nitidez (sin protección anti-recorte: con contraste alto se puede «quemar» el blanco, es intencionado).
- **Filtros**: desenfoque, contornos, relieve, invertir, espejos, rotación de 90°, B/N, posterizar, solarizar, ecualizar, auto-contraste. **Zoom −/+/100 %** agranda el logo en el panel.
- **Dibujo**: **Relleno** (bote de pintura) y **Borrador mágico**, con una **Tolerancia** de color.
- **Animación**: 18 tipos (desplazamiento, fundidos, zoom, onda, rebote, espiral, glitch…), dirección, FPS, velocidad, duración, **bucle** (normal, ping-pong, infinito) y **controles avanzados** (easing, retardo de inicio, inversión, rebote en los bordes, opacidad).
- **Previsualizar** regenera la vista previa.

<a name="ch5"></a>

## 5 · Pestaña VIDEO: un pasaje de vídeo como GIF

![La pestaña VIDEO](img/gif-creator/es/gc_video.png)

Acepta MP4, MOV, AVI, MKV, WEBM… (se puede arrastrar y soltar).

1. **📹 Cargar vídeo**. Para un vídeo muy pesado, una ventana propone **cortar** el pasaje deseado; una alerta avisa si la selección supera el 60 % de la memoria libre del PC.
2. **Selección**: en la tira de miniaturas, el **tirador verde** (inicio) y el **rojo** (fin) delimitan el pasaje; la **línea cian** es el tiempo de encuadre (para mirar un instante sin cambiar la selección).
3. **Zona de interés**, tres modos: **🎯 Seguimiento automático** (usted dibuja un rectángulo sobre el sujeto, se sigue), **🪄 Encuadre auto (zoom)** (un solo encuadre), **✋ Manual** (puntos en el tiempo, con zona y zoom; **➕ Punto aquí**, **🔍 Zoom aquí**).
4. Ajuste FPS, duración, colores y **🪄 Calidad automática** (ajusta contraste, saturación, brillo a partir de unos fotogramas).
5. **🎬 Generar vista previa** y luego **💾 Exportar GIF**. El **peso estimado** se muestra en directo.

<a name="ch6"></a>

## 6 · Pestaña GIF: convertir un GIF existente

![La pestaña GIF](img/gif-creator/es/gc_gif.png)

La captura muestra un GIF de ejemplo (320×180, 24 fotogramas) con **Encuadre: Rellenar (recortar)**, **scroll inteligente**, **ida y vuelta** y **marco 128×32 manual** (Inicio / Fin).

Es **el mismo motor que el bot de Discord** (`/gif`). Abra un GIF (botón, arrastrar y soltar, o **Desde un enlace…** para una dirección http/https de 25 MB como máximo): una línea dice si está **por convertir** (con los motivos) o **ya en el formato correcto**.

- **Modo automático** (por defecto): la aplicación elige ajustes y encuadre, compara la imagen entera con bandas negras con un **scroll a pantalla completa** y conserva el scroll si gana al menos 5 puntos.
- **Desmarcado**: ajustes manuales (contraste, saturación, brillo, umbral de negro, limpieza, colores, pixel perfect).
- **Encuadre**: Automático, **Seguir al sujeto**, **Bandas negras**, **Rellenar (recortar)** con **scroll inteligente**, **Ida y vuelta**, velocidad ×0,5 a ×3, y **marco 128×32 manual** (marco verde Inicio, naranja Fin).
- **Exportar el GIF DMD…** (`nombre_dmd.gif`) o **la variante con bandas negras** (`nombre_dmd_bandes.gif`).
- Límites: 25 MB, 600 fotogramas, 4096×4096 px.

<a name="ch7"></a>

## 7 · Pestaña TEXTSCROLL: texto animado

![La pestaña TEXTSCROLL](img/gif-creator/es/gc_textscroll.png)

En la captura: texto «BIENVENUE SUR MON DMD», Arial 20, animación **scroll_horizontal**, 10 i/s, 4,5 s, es decir «312 fotogramas» y un peso estimado mostrado bajo la vista previa (**Animación: 312 fotogramas @ 10 FPS · Duración 4,5 s · Tamaño estimado 3744 KB**).

Escriba el texto (se admiten varias líneas), elija la fuente (tamaño 8 a 48, negrita, cursiva, color), un **efecto** (3d, fire, snow, ice, metal, neon, graffiti, pixel_art, outline, shadow), un **efecto de color** (rainbow, matrix, fire, gradient, con el efecto «normal») y una **animación** (desplazamiento horizontal o vertical, onda, starwars, rebote, máquina de escribir, explosión, lluvia matrix, espiral, glitch, fundido, fijo). **Autoajustar** alarga la duración para textos de más de 50 caracteres. **🎬 Generar vista previa** y luego **💾 Exportar GIF**.

<a name="ch8"></a>

## 8 · AJUSTES, DEBUG, AYUDA

![La pestaña AJUSTES](img/gif-creator/es/gc_parametres.png)

- **AJUSTES**: idioma (FR/EN/ES, requiere reinicio), tema oscuro o claro, colores GIF por defecto, **núcleos para el procesamiento por lotes** (Auto = núcleos − 2, 12 como máximo), caché IA, registros, y la casilla «**Añadir el tipo de animación al nombre del archivo**». ⚠️ Déjela **desmarcada**: si no, los archivos pasan a ser `juego_scroll.gif` y el DMD ya no los encuentra.
- **Marca de agua**: abajo del todo de la página AJUSTES (bajo «Registros», fuera de la captura), el marco **Marca de agua DGC** explica que los GIF creados llevan una marca invisible (ningún píxel visible modificado; un indicio, no una prueba: desaparece si el GIF se recolorea o se recodifica). **🔍 Comprobar un GIF…** busca esta marca en un GIF o en un archivo raw565.
- **Vaciar caché**: borra la caché del análisis IA (la casilla **Activar caché IA** la acelera al relanzar la misma imagen). **Exportar registros** guarda el registro en un archivo; **Guardar registros automáticamente** activa el guardado sin pasar por el botón.
- **Núcleos para el procesamiento por lotes**: la página indica el número de núcleos lógicos del PC (20 en la captura, «Auto (12)») y recuerda que el lote funciona con prioridad baja.

![La pestaña DEBUG](img/gif-creator/es/gc_debug.png)

- **DEBUG**: el registro de actividad en directo. **Borrar registros** vacía la pantalla, **Auto-scroll** sigue las líneas nuevas, **Filtrar** conserva un nivel (ALL, INFO, WARNING, ERROR). La captura muestra, tras un texto animado, las líneas «Texto animado: scroll_horizontal, 312 fotogramas». Útil para un informe de error.

![La pestaña AYUDA](img/gif-creator/es/gc_aide.png)

- **AYUDA**: el manual en su idioma (`lisezmoi.md`) con un índice clicable (visión general, un capítulo por pestaña, la noción transversal «Modo DMD / Forzar pixel-perfect»). **Abrir en el navegador** lo muestra en grande. El propio manual integrado recuerda que sus imágenes proceden de versiones más antiguas: fíese de esta guía para el aspecto actual.

<a name="ch9"></a>

## 9 · Ponerlo en el DMD

- Unos pocos GIF: página web del DMD → **Medios** (guía «Enviar sus GIF: la página Medios y el toolkit»).
- Muchos: toolkit → pestaña **Playlist** → **Añadir una carpeta del PC…** (guía «Playlists: lo que reproduce el DMD cuando no pasa nada»).
- Para marquesinas de juegos: tutorial «marquesinas animadas».
- Para compartir: guía «Compartir un GIF con la comunidad» (Discord).

⚠️ Cada fotograma pesa unos **8 KB** en la tarjeta SD y en el heap del DMD: un GIF muy largo o muy fluido tiene un coste. Un logo que se desplaza enciende más LED: en un panel alimentado por un simple puerto USB, una imagen muy luminosa puede provocar reinicios.

<a name="ch10"></a>

## 10 · ¿No funciona?

### Mi GIF es feo o ilegible
Prefiera **Fill / scroll** a **Resize** para un logo detallado, marque **Pixel-perfect**, mire la vista previa LED y pase por **Revisar** para las correcciones automáticas.

### Mi logo negro es invisible
Active **Invertir los logos oscuros** (perfil) o use las correcciones de **Revisar** («oscuros aclarados»).

### Los nombres de archivo cambian (`juego_scroll.gif`)
Pestaña **AJUSTES**: desmarque «Añadir el tipo de animación al nombre del archivo».

### El antivirus bloquea la aplicación durante un lote
Falso positivo conocido (vea § 1).

→ Para ir más lejos: guías «Enviar sus GIF: la página Medios y el toolkit», «Playlists: lo que reproduce el DMD cuando no pasa nada», «Compartir un GIF con la comunidad».
