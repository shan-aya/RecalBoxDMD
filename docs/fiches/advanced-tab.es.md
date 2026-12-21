# 31. 🧰 La pestaña Avanzado del toolkit: encontrar y lanzar una herramienta

[🇬🇧 English](advanced-tab.md) · [🇫🇷 Français](advanced-tab.fr.md) · **🇪🇸 Español**

> La pestaña **Avanzado** guarda todas las herramientas a la carta del toolkit: descargar contenido, preparar imágenes, crear cachés, instalar scripts, actualizar el DMD, preparar una Raspberry Pi. Esta guía recorre la página de inicio y después **cada herramienta (modo)** con su página. Para una primera instalación, el **Modo 1** (pestaña Instalación) hace solo lo esencial: la pestaña Avanzado sirve para **rehacer una sola parte del trabajo**.

*Capturas hechas con el toolkit **253130 (estable)**. Las direcciones, redes y carpetas que se ven son ficticias.*

## 1 · El destino: ESP32 o Raspberry Pi

A la derecha de la fila de pestañas, un **indicador de color** muestra el dispositivo al que se apunta: **ámbar = DMD ESP32** (tarjeta microSD), **verde = Raspberry Pi**. Puede cambiarlo en cualquier momento. Decide:

- qué herramientas se **muestran**: una herramienta que solo concierne al otro dispositivo se oculta (el **14** está reservado al ESP32, el **16** y el **17** a la Pi);
- lo que dicen los textos de ayuda de cada modo;
- el destino por defecto de algunas herramientas (tarjeta SD del PC, o envío por Wi-Fi a la Pi).

Al iniciar, el destino se preselecciona: una tarjeta del DMD insertada en el PC tiene prioridad; si no, una Pi accesible en la red; si no, el último destino usado. Lanzar uno de los modos 2, 3, 11, 18 o 20 comprueba que el destino coincide con lo que está conectado (tarjeta del otro dispositivo insertada, Pi inaccesible) y propone corregirlo.

Junto al indicador, una pequeña insignia **⚠ n** aparece solo cuando algo realmente no coincide (una versión de firmware, de scripts de Recalbox o de toolkit desactualizada, por ejemplo). Un clic abre el detalle, con una línea **→ Solución** y su botón para cada problema. Ya no hay ventana de alerta al iniciar.

## 2 · La página de inicio: las herramientas por intención

![La página de inicio de la pestaña Avanzado, parte superior](img/onglet-avance/es/avance_tuiles_haut.png)

Las herramientas son **tarjetas**, agrupadas por intención, de arriba abajo:

| Grupo | Herramientas |
|---|---|
| **Obtener contenido** (desde GitHub, sin preparar nada) | 2 `_defaults` · 15 Temas de citas · 11 Pack 600 GIF · 20 Logos reales (consolas) |
| **Preparar mis imágenes de juegos** (desde mis gamelist o mis archivos) | 3 Extracción (gamelist) · 8 Imágenes que faltan · 18 Solo tarjetas de texto · 4 PNG/GIF → raw565 · 5 128×32 · 10 Imagen de reserva |
| **Cachés de la tarjeta** | 6 `games_cache.bin` · 7 `systems_cache.dat` |
| **Recalbox · scripts y hi-scores** | 9 Instalar los scripts de Recalbox |
| **Mi DMD por Wi-Fi** (actualizaciones sin sacar la tarjeta) | 14 Firmware del DMD (solo ESP32) · 19 Animaciones de arranque |

![La página de inicio de la pestaña Avanzado, parte inferior](img/onglet-avance/es/avance_tuiles_bas.png)

Cada tarjeta lleva su **número**, su título, **una frase** que dice lo que hace la herramienta y **etiquetas azules** que dicen lo que necesita: *Internet*, *Wi-Fi*, *Tarjeta SD*, *Carpeta ROMs* o *Red*. La etiqueta **Solo DMD ESP32** señala una herramienta reservada a ese dispositivo.

### Con el destino Raspberry Pi

![La página de inicio con el destino Raspberry Pi](img/onglet-avance/es/avance_tuiles_pi.png)

Para una Pi, las tarjetas reservadas al ESP32 desaparecen y aparecen los **modos 16 y 17** (grupo *Raspberry Pi*). El filtro *Wi-Fi* pasa a ser **Ethernet / Wi-Fi**: una Pi se encuentra igual por cable que por Wi-Fi, y una Pi conectada de las dos maneras se cuenta una sola vez.

## 3 · Buscar, filtrar, volver

- El campo de búsqueda (la lupa) encuentra una herramienta por **una palabra** (*caché*, *logo*, *wifi*…) o por su **número** (*14*).
- Los botones **Internet · Wi-Fi · Tarjeta SD · Carpeta ROMs** solo conservan las herramientas para las que tiene a mano lo necesario.
- **Ver también el otro destino** muestra las herramientas del otro dispositivo (las ocultas).
- Las herramientas ya usadas vuelven arriba, en *Usados recientemente*.
- Hacer clic en una tarjeta abre **la página de la herramienta**. Muestra a la izquierda **solo las herramientas del mismo grupo** y el botón **‹ Todas las herramientas** para volver al inicio.

## 4 · Obtener contenido desde GitHub

### Modo 2 · `_defaults`

![Modo 2](img/onglet-avance/es/avance_mode2.png)

Descarga **únicamente** las imágenes de la carpeta `systems/_defaults` (imágenes de sistema/género e imagen de reserva) desde GitHub. No hace ninguna extracción ni conversión de sus imágenes y **no necesita carpeta de ROMs**.

La página se lee así: (1) haga clic directamente en **▸ Descargar las imágenes por defecto**; (2) elija el idioma de las imágenes de sistema/género (EN/FR/ES, con vista previa comparativa); los géneros aún no traducidos al idioma elegido quedan en inglés; (3) la galería de imagen de reserva se abre **siempre**: elija una, o cierre sin elegir para volver al visual por defecto del proyecto. Para una Raspberry Pi existe el envío directo por Wi-Fi: elija el destino Raspberry Pi en el indicador.

### Modo 11 · Pack 600 GIF

![Modo 11](img/onglet-avance/es/avance_mode11.png)

Descarga **únicamente** el pack gratuito de 600 GIF (temas variados) en la carpeta `gifs/`. Independiente del Modo 2. No necesita carpeta de ROMs. Tras la copia en la tarjeta microSD del DMD, la caché de GIF y la playlist se recalculan automáticamente: los nuevos GIF aparecen sin más pasos. La página cita también el pack más completo de la comunidad (~11 000 animaciones pixel-perfect para DMD) en el foro Neo-Arcadia. Para una Pi existe el envío directo por Wi-Fi.

### Modo 15 · Temas de citas

![Modo 15](img/onglet-avance/es/avance_mode15.png)

Instala los temas del widget **Citas** (citas célebres, galleta de la fortuna, chistes, adivinanzas, quiz de retrogaming; en francés, inglés y español), publicados en GitHub. La ventana indica para cada tema si está por instalar o actualizado; **sus propios archivos nunca se eliminan**. Los temas **propuestos por la comunidad de Discord** (validados por el equipo) figuran en la misma ventana. Acción autónoma: ni carpeta de ROMs ni proceso. El botón verde abre la ventana de selección.

### Modo 20 · Logos reales (consolas)

![Modo 20](img/onglet-avance/es/avance_mode20.png)

Descarga **únicamente** la carpeta de logos reales de las consolas (logos oficiales «mundo» + variantes USA / Europa / Japón) en la carpeta de trabajo, **sin tocar el resto de la tarjeta**: después copia la carpeta en la tarjeta microSD. Con una Raspberry Pi accesible, los logos se le **envían directamente por Wi-Fi**. Solo se **muestran** si la opción *Logos reales de las consolas* está marcada en la página web del DMD (página Pantalla).

## 5 · Preparar mis imágenes de juegos

Los modos 3, 4, 5, 8 y 18 comparten la misma disposición: a la izquierda la **detección de sistemas** (lista «*Sistemas a procesar (clic para seleccionar)*»), en el centro la descripción del modo, a la derecha sus opciones y abajo el **botón de elección de carpeta**, **INICIAR** y **SALIR**. Bajo la descripción, **▸ Pasos** despliega los pasos.

### Modo 3 · Extracción (gamelist)

![Modo 3](img/onglet-avance/es/avance_mode3.png)

Recupera **solo** las imágenes presentes en su carpeta de ROMs, basándose en el archivo `gamelist.xml`. Elija primero la **Versión de Recalbox** (11.x–10.1, 9.x o legacy): determina qué etiqueta del `gamelist.xml` se usa (marquee/logo). **¿Cómo hacer el scrape?** explica qué marcar en la pestaña Scraper de la Recalbox, y **Limpiar carpetas antes del scrape** prepara sus carpetas antes de un nuevo scrape.

![Modo 3, pasos desplegados](img/onglet-avance/es/avance_mode3_marche.png)

Pasos: **Elegir carpeta ROMs** → **Detectar sistemas (gamelist.xml)** → seleccione los sistemas a procesar → **Iniciar**.

### Modo 8 · Imágenes que faltan

![Modo 8](img/onglet-avance/es/avance_mode8.png)

Recorre los `gamelist.xml` de la carpeta de ROMs y **lista los juegos sin imagen** con la ruta esperada según el perfil de Recalbox elegido. Tres botones se encadenan: **Iniciar verificación** (que escribe el informe), **Abrir informe** y después una comparación con la tarjeta SD («Detectar las imágenes que faltan en la SD») y **Abrir informe final**. Estos dos últimos quedan atenuados mientras no se haga el paso anterior; la tarjeta SD no es, pues, indispensable para el primer informe.

![Modo 8, pasos desplegados](img/onglet-avance/es/avance_mode8_marche.png)

### Modo 18 · Solo tarjetas de texto

![Modo 18](img/onglet-avance/es/avance_mode18.png)

Regenera **únicamente** las tarjetas de texto (el nombre del juego) de los juegos cuya imagen falta, con la lista del Modo 8, y las escribe directamente en `.raw565` en la carpeta de salida. Las tarjetas ya presentes se sustituyen, los no-juegos se excluyen y no se toca nada más.

![Modo 18, pasos desplegados](img/onglet-avance/es/avance_mode18_marche.png)

Para el destino Raspberry Pi, las tarjetas regeneradas se envían por Wi-Fi a la Pi (demonio 3.75 o superior), sin pasar por su tarjeta microSD.

### Modo 4 · PNG/GIF → raw565

![Modo 4](img/onglet-avance/es/avance_mode4.png)

Convierte los **PNG a raw565** y los **GIF a raw565pack** (acompañados de metadatos): es el formato que lee el DMD. Esta conversión solo afecta a esos formatos.

![Modo 4, pasos desplegados](img/onglet-avance/es/avance_mode4_marche.png)

Pasos: **Elegir carpeta IMÁGENES** → **Selección de carpetas de imágenes** → marque las que quiera convertir → **Iniciar** (se le pide una carpeta de salida).

### Modo 5 · 128×32

![Modo 5](img/onglet-avance/es/avance_mode5.png)

Solo redimensiona las imágenes PNG y raw565 a **128×32 píxeles**, el tamaño de la pantalla. Mismos pasos que el Modo 4.

![Modo 5, pasos desplegados](img/onglet-avance/es/avance_mode5_marche.png)

### Modo 10 · Imagen de reserva

![Modo 10](img/onglet-avance/es/avance_mode10.png)

La imagen de reserva (`default.raw565`) se muestra cuando **no existe ninguna imagen específica** para un juego o un sistema. La página se abre directamente en una **galería**: *Visual por defecto del proyecto*, `default_jamma`, `default_rgbdual` y `default_rgbdual2`, cada uno con su botón **Elegir**. **Importar mi imagen** toma una imagen de su PC (se redimensiona) y **Enviar la imagen elegida al DMD (Wi-Fi)** la envía directamente al DMD, sin sacar la tarjeta. Acción autónoma e inmediata, sin carpeta de ROMs ni proceso. El envío por Wi-Fi requiere un firmware ESP32 3.95 o superior, o un demonio Pi 3.69 o superior.

## 6 · Las cachés de la tarjeta

### Modo 6 · `games_cache.bin`

![Modo 6](img/onglet-avance/es/avance_mode6.png)

Reconstruye el archivo `games_cache.bin`, que corresponde a la caché de juegos. Ejecute primero el **Modo 3** (extracción gamelist) **o** elija directamente la carpeta `systems` de una tarjeta microSD ya preparada y después haga clic en **Generar games_cache.bin**.

### Modo 7 · `systems_cache.dat`

![Modo 7](img/onglet-avance/es/avance_mode7.png)

Reconstruye `systems_cache.dat`, el índice de sistemas. Ejecute primero el **Modo 2** (descarga de `_defaults`) **o** elija directamente una carpeta `systems` que contenga `_defaults` de una tarjeta ya preparada y después haga clic en **Generar systems_cache.dat**. La carpeta elegida debe ser la que **contiene** `_defaults`.

## 7 · Recalbox: scripts y hi-scores

### Modo 9 · Instalar los scripts de Recalbox

![Modo 9](img/onglet-avance/es/avance_mode9.png)

Instala o actualiza los scripts de Recalbox del DMD y copia los hi-scores (`.hi`) que faltan. **Un `.hi` ya presente nunca se sobrescribe.** La instalación se hace directamente, por la red (recurso compartido o SSH), sin pasar por el proceso.

La página pide la **dirección de la Recalbox** (IP o nombre; se aceptan **varias direcciones separadas por una coma**). Una casilla indica **«Recalbox detectada automáticamente»** y la dirección encontrada. **Instalar / Actualizar** inicia la instalación.

![Modo 9, pasos desplegados](img/onglet-avance/es/avance_mode9_marche.png)

Pasos: **compruebe** la IP o el nombre de la Recalbox y después **Instalar / Actualizar**; **reinicie la Recalbox**: los scripts solo se tienen en cuenta al arrancar.

## 8 · Mi DMD por Wi-Fi

### Modo 14 · Firmware del DMD (ESP32)

![Modo 14](img/onglet-avance/es/avance_mode14.png)

Actualiza el DMD **por Wi-Fi**, directamente desde GitHub: el DMD descarga él mismo la última versión publicada (tamaño y SHA-256 verificados) y se reinicia con ella. Acción autónoma, sin carpeta de ROMs ni proceso. Pasos: el DMD debe estar encendido y en la misma red que este PC; haga clic en **Iniciar**: la ventana busca el DMD y compara su versión con la última publicada; con **«Actualizar ahora»** (unos 2 minutos), la pantalla del DMD se apaga un rato y se reinicia varias veces, **sin cortar la alimentación**. Para un DMD con firmware 2.43 o anterior, hace falta antes una reinstalación USB única con el Web Installer. La guía completa es «Actualizar el firmware del DMD (sin cable)».

### Modo 19 · Animaciones de arranque (Wi-Fi)

![Modo 19](img/onglet-avance/es/avance_mode19.png)

Envía por Wi-Fi al DMD la animación Shan_ayA por defecto y las cinco animaciones festivas (Halloween, Navidad, Año Nuevo, San Valentín, Pascua), descargadas desde GitHub, con **verificación de cada archivo**. Los que el DMD ya tiene no se reenvían. El DMD reproduce la que corresponde a la fecha; **Reiniciar el DMD para verla** la muestra enseguida. Pasos: el DMD encendido en la misma red que el PC; **Iniciar**; **Enviar las animaciones**. Funciona con un ESP32 (firmware 3.62 o superior) y con una Raspberry Pi.

## 9 · Raspberry Pi (solo destino Pi)

### Modo 16 · Preparar una tarjeta para la Raspberry Pi

![Modo 16](img/onglet-avance/es/avance_mode16.png)

Prepara una tarjeta microSD **completa** para una Raspberry Pi, **en lugar de Raspberry Pi Imager**: sistema (Raspberry Pi OS Lite descargado y verificado), Wi-Fi, usuario, SSH, el software del DMD y una partición de medios (etiqueta `RECALBOXDMD`) legible bajo Windows para el contenido del DMD. Pasos: inserte la tarjeta (16 GB como mínimo, 32 GB recomendados) y elíjala en la ventana; escriba nombre, usuario, contraseña y Wi-Fi; **Iniciar** y después acepte la autorización de administrador de Windows; rellene el contenido de la tarjeta con el **Modo 1** (destino Raspberry Pi); ponga la tarjeta en la Pi y aliméntela: se instala sola (unos 3 a 4 minutos). ⚠️ **Todo el contenido de la tarjeta se borra** tras la confirmación. El toolkit nunca guarda las contraseñas.

### Modo 17 · Instalar en la Pi

![Modo 17](img/onglet-avance/es/avance_mode17.png)

Instala o actualiza el software del DMD en una Pi **ya arrancada** (SSH) y copia el contenido de la tarjeta del DMD a ella (copia incremental; la configuración de la Pi nunca se sobrescribe). Pasos: la Pi encendida y en la misma red que el PC; **Iniciar**; abra después la página de configuración indicada.

## 10 · Durante un proceso

Lanzar una herramienta ya no le lleva a la pestaña Logs. Mientras el proceso está en marcha, solo son accesibles **su página y la pestaña Logs** (cambiar de pestaña en pleno trabajo podía bloquear la aplicación). Si llega una **alerta o un error**, la pestaña **Logs parpadea** hasta que la abra. Bajo la página, la barra de **Progreso** muestra el paso en curso, con **Pausar / Reanudar**, **Saltar** (salta el paso en curso) y **Parar**.

## 11 · ¿No funciona?

### Ya no encuentro una herramienta

Escriba su nombre o su **número** en la búsqueda. Si falta, concierne al **otro dispositivo**: **Ver también el otro destino**, o cambie de destino en el indicador de arriba a la derecha.

### No puedo cambiar de pestaña

Hay un proceso en curso: solo son accesibles su página y la pestaña **Logs**. Use *Pausar* o *Parar* bajo la barra de progreso si hace falta.

### El botón INICIAR está atenuado

Falta un requisito previo: en los modos 3, 4, 5, 6, 7, 8 y 18, primero hay que **elegir la carpeta** solicitada en la parte inferior de la página (ROMs, imágenes o `systems`).

### Mi Pi está en Ethernet

Nada que cambiar. Si no responde, compruebe que está encendida y en la misma red que el PC.

→ Para ir más lejos: guías «Instalación guiada» (Modo 1), «Listas de reproducción», «Logos de sistemas», «Imagen de reserva y animaciones de arranque», «Instalar los scripts de Recalbox».
