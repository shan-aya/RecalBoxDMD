# 🎮 Caja de herramientas PC RecalBoxDMD — Ayuda

🇪🇸 **Español** · 🇬🇧 English (`HELP.md`) · 🇫🇷 Français (`HELP.fr.md`) — el idioma de esta página sigue el idioma elegido en la pestaña **Configuración**.

> Este es el **manual de uso de la caja de herramientas PC** (la aplicación de Windows que estás usando ahora). Para el proyecto en sí — firmware, página de configuración web, soporte de Visual Pinball, hardware — consulta la [página del proyecto en GitHub](https://github.com/shan-aya/RecalBoxDMD) y su [FAQ](https://github.com/shan-aya/RecalBoxDMD/blob/main/FAQ.es.md).

---

## 📋 Contenido

1. [Qué hace la caja de herramientas](#1-qué-hace-la-caja-de-herramientas)
2. [Antes de empezar](#2-antes-de-empezar)
3. [La ventana de un vistazo](#3-la-ventana-de-un-vistazo)
4. [Primer uso — la forma fácil (Modo 1)](#4-primer-uso--la-forma-fácil-modo-1)
5. [El Modo 1 en detalle](#5-el-modo-1-en-detalle)
6. [La pestaña Avanzado — Modos 2 a 23](#6-la-pestaña-avanzado--modos-2-a-23)
7. [La pestaña Playlist](#7-la-pestaña-playlist)
8. [Las pestañas Configuración, Logs y Ayuda](#8-las-pestañas-configuración-logs-y-ayuda)
9. [Scripts de Recalbox (Modo 9)](#9-scripts-de-recalbox-modo-9)
10. [Tras la copia — primer arranque del DMD](#10-tras-la-copia--primer-arranque-del-dmd)
11. [Solución de problemas](#11-solución-de-problemas)

---

## 1. Qué hace la caja de herramientas

El DMD es un panel LED de 128 × 32 controlado por un ESP32. Lee sus imágenes de una tarjeta microSD, en un formato compacto que no necesita decodificación en el panel. La caja de herramientas **construye esa tarjeta SD por ti**:

- lee los archivos `gamelist.xml` de tu Recalbox y toma la imagen **marquee / logo** de cada juego (la que has obtenido con el scraper);
- lo convierte todo al formato del panel (`.raw565` para imágenes fijas, `.raw565pack` + `.meta` para GIFs) y construye los dos archivos de índice del firmware (`games_cache.bin`, `systems_cache.dat`);
- descarga las imágenes por defecto (logos de sistemas, géneros, imagen de respaldo) y, si quieres, el pack gratuito de unos 600 GIFs para las playlists de reposo;
- puede configurar el WiFi del DMD, instalar los **scripts de Recalbox** que enlazan el juego que lanzas con el panel, y copiarlo todo a la tarjeta SD.

**No** necesitas conocer los formatos de archivo: el **Modo 1** automático lo hace todo y te hace algunas preguntas por el camino.

---

## 2. Antes de empezar

- **Windows 10 u 11.** La caja de herramientas existe en versión portable o instalada; ambas funcionan igual.
- **Una tarjeta microSD de al menos 8 GB, formateada en FAT32** (la caja de herramientas comprueba ambas cosas y rechaza lo demás).
- **Tu carpeta de ROMs de Recalbox**, accesible desde este PC — un recurso de red (`\\RECALBOX\share\roms`, o tu NAS) o una copia en un disco. Los sistemas deben haberse **escrapeado** para que cada juego tenga una imagen marquee/logo (ver [Scraping](#scraping--obtener-las-imágenes-marquee)).
- **Tu Recalbox encendida y en la misma red** si quieres que la caja de herramientas instale los scripts por ti (si no, puedes copiarlos a mano, ver el [Modo 9](#9-scripts-de-recalbox-modo-9)).
- **El nombre y la contraseña de tu WiFi** — una red de **2,4 GHz**; el ESP32 no puede usar 5 GHz.

### Scraping — obtener las imágenes marquee

La caja de herramientas lee la imagen declarada en cada `gamelist.xml`. Dónde la guarda Recalbox depende de tu versión — elige el perfil correspondiente en **Versión de Recalbox** (pestaña Main o Configuración) y usa el botón **Como hacer el scrape?** para ver las capturas exactas del menú:

| Perfil | Ajuste del scraper de Recalbox | Carpeta / etiqueta leída |
|---|---|---|
| **11.x-10.1** (recomendado, Recalbox **10.1 o posterior**) | campo **SELECCIONAR TIPO DE LOGO** = **CLEAR** | `media/wheels/`, etiqueta `<logo>` |
| **9.x** (y Recalbox 10.0.x) | tipo de miniatura = **MARQUEE** | `media/thumbnails/`, etiqueta `<thumbnail>` |
| **legacy** | tipo de imagen = **LOGO RECORTADO** (Clear Logo) o **MARQUEE** | `media/images/`, etiqueta `<image>` |

El botón **Limpiar carpetas antes del scrape** borra las imágenes ya obtenidas de los sistemas seleccionados (solo esas imágenes — nunca las ROMs ni los `gamelist.xml`), útil antes de repetir el scraping con otro ajuste. Pide confirmación.

---

## 3. La ventana de un vistazo

La ventana tiene **ocho pestañas**:

| Pestaña | Para qué sirve |
|---|---|
| **Instalación** | El **Modo 1** guiado: una página de inicio (con o sin Recalbox, DMD ESP32 o Raspberry Pi, lo que hay que tener a mano), y luego la **guía** paso a paso. El formulario original (carpeta de ROMs, sistemas, versión de Recalbox) queda debajo. |
| **Playlist** | Construir tus propias playlists de reposo con los GIFs de la tarjeta SD o de carpetas de GIFs de tu PC. |
| **Personalización** | La página **Temas**: los logos de los temas de tu Recalbox en el DMD (ver el capítulo 6). |
| **Avanzado** | Los modos 2 a 23 por separado, agrupados por tema (descargas de GitHub, gamelist, herramientas de imágenes, cachés, scripts, temas de Recalbox). |
| **Logs** | Toda la salida de texto de lo que hace la caja de herramientas, con un filtro de nivel. |
| **Configuración** | Idioma (francés / inglés / español), tema de colores, perfil de versión de Recalbox, umbral flag L (sistemas lentos). |
| **Ayuda** | Esta página. |
| **Diagnóstico** | Mide la calidad del enlace Wi-Fi con el DMD (ESP32 o Raspberry Pi), **prueba las páginas web reales del DMD**, monitor serie USB e informe para enviar al pedir ayuda (ver el capítulo 8). |

<!--ALPHA-->
> **Versión ALPHA**: la pestaña **Personalización** añade dos páginas, **Reemplazo de logo** y **Gestión de los GIFs de los juegos** (ver el capítulo 7), y la pestaña **Diagnóstico** añade los botones **Detección de versiones…** y **Pruebas alpha…** (ver el capítulo 8).
<!--/ALPHA-->

Abajo, el panel **Progreso** muestra el paso actual con cuatro botones: **Pausar / Reanudar**, **Saltar** (salta el paso actual) y **Parar**. El número de la barra de título es el **número de compilación** de tu caja de herramientas — indícalo al pedir ayuda.

Una carpeta de trabajo temporal (`sd_card`) sirve para preparar todo antes de copiarlo a la tarjeta SD. Al salir, la caja de herramientas ofrece borrarla (marca *Conservar la carpeta temporal* para mantenerla).

### El destino: DMD ESP32 o Raspberry Pi

Una **pastilla de color**, a la derecha de la fila de pestañas, indica el dispositivo elegido: **ámbar = DMD ESP32** (tarjeta SD), **verde = Raspberry Pi**.

- En la pestaña **Main** muestra **Carpeta de trabajo (sin tarjeta)** en gris: es solo una indicación. El **Modo 1** te pide el dispositivo en una ventana de alerta al pulsar INICIAR (una vez elegida la carpeta de ROMs).
- En las demás pestañas, la pastilla ofrece ESP32 y Raspberry Pi. Al iniciar queda **preseleccionada**: una tarjeta insertada en el PC tiene prioridad (`RECALBOXDMD` → ESP32, `RBPIDMD` → Pi), si no una Pi accesible en la red, si no el último destino. Puedes cambiarla en cualquier momento: Pi con una tarjeta del ESP32 insertada → confirmación; ESP32 sin tarjeta → alerta.
- El destino ajusta el texto de la ayuda de los modos, el título del panel de copia y el origen por defecto de las páginas Personalización y GIFs, y **atenúa** lo que no corresponde al dispositivo (modos 16 y 17 para la Pi, modo 14 para el ESP32: pasa el ratón para saber por qué).
- Al INICIAR los modos 2, 3, 11, 18 y 20, la caja de herramientas comprueba que el destino coincide con lo conectado (tarjeta del otro dispositivo insertada, o Pi inaccesible) y propone corregirlo.

---

## 4. Primer uso — la forma fácil (Modo 1)

**DMD ESP32: primero el firmware.** La instalación empieza por el **firmware**: conecte el DMD al PC con un cable USB **de datos** y pulse **Instalar el firmware** (u **Omitir** si ya está instalado). La primera vez, la caja de herramientas descarga la herramienta de grabación oficial de Espressif (unos 61 MB). Después **el cable USB ya no sirve**: desconecte el DMD, saque su tarjeta microSD y métala en el PC. Las imágenes, los ajustes y los GIF pasan solo por esa tarjeta. Las siguientes actualizaciones se hacen por Wi-Fi (Modo 14); el cable solo vuelve a hacer falta con un firmware demasiado antiguo o un DMD que ya no arranca. La Raspberry Pi no se ve afectada.

1. Abre la pestaña **Instalación**. La página de inicio hace dos preguntas:
   - **Tu situación** — dos tarjetas: **Con una Recalbox** (el DMD muestra también los logos y la información de tu Recalbox) o **Sin Recalbox** (GIF, reloj y widgets, de forma autónoma);
   - **Tu dispositivo** — **DMD ESP32** (una tarjeta microSD que pondrás en el DMD) o **Raspberry Pi** (una tarjeta preparada para la Pi). Es la única bifurcación: la pastilla de destino sigue tu elección.
2. La página muestra lo que hace la instalación (pasos y duraciones, unos 10 minutos en total) y **comprueba sola, en segundo plano**, lo que hay que tener a mano: Recalbox encontrada en la red, tarjeta microSD del DMD o de la Pi detectada en este PC. **Comprobar de nuevo** repite las comprobaciones; nada es obligatorio (*Puedes empezar igualmente: la guía te ayudará*). **Detalles técnicos** da la versión detallada.
3. **Empezar la instalación** abre la **guía**: una tarjeta hace las preguntas una a una (*Pregunta i de n*) y el mismo panel recorre después la instalación paso a paso (marcas, tiempo transcurrido y restante, tareas en paralelo). El registro técnico está tras **Ver el detalle técnico**. Si las ROMs están en un NAS que pide usuario, aparece un cuadro **Credenciales del NAS**: escribe el usuario y la contraseña.
4. Al final, la pantalla **Terminado** resume lo hecho y responde a **¿Y ahora?**: con un DMD ESP32, **Copiar en la tarjeta microSD** (reemplazando o conservando los archivos ya presentes) se hace directamente en este panel; luego pon la tarjeta en el DMD y enciéndelo (ver [Primer arranque](#10-tras-la-copia--primer-arranque-del-dmd)); con una Raspberry Pi, la tarjeta ya está escrita: insértala en la Pi y enchúfala (termina de instalarse sola en 3 o 4 minutos).

---

## 5. El Modo 1 en detalle

### Las preguntas de la guía

La guía hace primero las preguntas básicas: **Tus juegos** (la carpeta de ROMs), **Sistemas a procesar** (haz clic para elegir, o **Seleccionar todo**; sin selección, la guía te lo dice), **Versión de la Recalbox** (perfil de scraping, ver [Scraping](#scraping--obtener-las-imágenes-marquee)), **Tu dispositivo** e **Idioma de la descripción**. Con la opción **Sin Recalbox**, estas preguntas desaparecen. Después, en este orden:

1. **WiFi del DMD (opcional)** — elige la red de **2,4 GHz**, escribe la contraseña y pulsa **Verificar**: el PC se conecta brevemente a esa red para comprobar que la contraseña es correcta. *Omitir (configurar más tarde)* es válido: el DMD ofrecerá entonces su propio punto de acceso en el primer arranque.
   - **Definir también una IP fija para el DMD (avanzado)** — solo si tu router *no* da ya una dirección fija al DMD. Usa **uno solo** de los dos métodos (una reserva en el router, **o** esta IP fija), nunca ambos. Los campos se rellenan según la red de tu PC, a modo orientativo: compruébalos.
2. **Recalbox** — la caja de herramientas busca tu Recalbox en la red y muestra su **dirección IP** para confirmarla (importante si hay varias Recalbox encendidas). *No* / no encontrada → escribe su IP o nombre a mano; si no se puede alcanzar, puedes **reintroducir la IP** o elegir **Modo 9 más tarde**.
   - **Varias Recalbox (opcional)** — una vez confirmada la Recalbox (o escrita a mano), una segunda ventana propone **añadir otras Recalbox**: escribe sus direcciones IP **separadas por comas** (4 como máximo en total), o déjalo vacío si no hay. El DMD **cambia solo** a la que esté encendida cuando la activa se apaga; los scripts se instalan en cada una y la lista se escribe en el `config.ini` del DMD (`recalbox_ips`). En la entrada manual también puedes escribir varias direcciones a la vez.
3. **Imagen de respaldo** — la imagen que muestra el panel cuando un juego no tiene ninguna. Sí → elige una de las propuestas o importa la tuya (se redimensiona sola). No → se mantiene la actual.
4. **Imágenes de sistemas** — nada que elegir: se instalan las versiones en inglés, francés y español, y el DMD muestra la del idioma de tu Recalbox (aunque lo cambies después).
5. **Temas de Recalbox** — *¿Activar el seguimiento de los temas de Recalbox?* No: no se instala ningún tema y la opción queda desactivada en el DMD. Sí: la caja de herramientas lista los temas instalados en tu Recalbox, los compara con los de GitHub y los muestra con casillas para marcar (los de tu Recalbox vienen premarcados) — **solo se copian los marcados**. Un tema ya **actualizado en la tarjeta SD** no se marca. Si no se alcanza la Recalbox, obtienes la lista de todos los temas disponibles sin nada marcado; los temas de tu Recalbox que GitHub no ofrece se convierten después con el [Modo 12](#6-la-pestaña-avanzado--modos-2-a-23).
6. **Tarjeta SD** — elige la unidad (**Actualizar** si no aparece). FAT32 y 8 GB como mínimo.
7. **Temas de citas** — *¿Instalar ahora los temas de citas del DMD?* Una ventana muestra una vista previa de cada tema (citas célebres, galleta de la fortuna, chistes, adivinanzas, quiz). Sí → se abre una ventana (temas oficiales **y** temas propuestos por la comunidad de Discord, con su número de entradas y su autor) sobre la tarjeta SD que acaba de elegir (véase abajo); No → no se instala nada y podrá lanzar el Modo 15 más tarde.
8. **Pack de GIFs gratuito** — descarga los ~600 GIFs (arcade, consolas, ordenadores, pinball, Halloween, Navidad, …) desde GitHub para las playlists de reposo. La descarga empieza enseguida en segundo plano.
9. **GIFs personalizados** — *Sí* te lleva a la pestaña **Playlist** en modo temporal: **Añadir una carpeta del PC…**, **Copiar selección**, opcionalmente **Construir playlist**, y luego pulsa el botón naranja parpadeante **Continuar** para reanudar.
10. **Playlists** — la guía propone construir una playlist con tus carpetas de GIF; su nombre toma el de la carpeta marcada.

### Lo que hace después el proceso automático

1. **Prepara** la carpeta de trabajo y escribe el idioma y el indicador de «primer arranque» en el `config.ini` del DMD.
2. **Instala los scripts de Recalbox** (ver [Modo 9](#9-scripts-de-recalbox-modo-9)) — primero una copia local en `recalbox_userscripts`, luego en la propia Recalbox si se confirmó. La IP de la Recalbox se escribe en el `config.ini` para que la página web del DMD venga rellenada. Después copia los archivos de récords (ver [Modo 9](#9-scripts-de-recalbox-modo-9)).
3. **Extrae** la imagen marquee de cada juego de los `gamelist.xml` (la lista de imágenes que faltan se guarda en `images_manquantes.txt`).
4. **Convierte** al formato bruto de 128 × 32 y elimina los `.png`/`.gif` originales que se convirtieron.
5. **Construye `games_cache.bin`**, descarga las imágenes **`_defaults`** (en los tres idiomas, más tu imagen de respaldo), los **logos de temas** marcados, el **pack de GIFs** y las **playlists** (una playlist por defecto más `ALL.txt`), y después construye **`systems_cache.dat`**. También copia las **animaciones de arranque** (la de por defecto Shan_ayA y las cinco de fiesta — Halloween, Navidad, Año Nuevo, San Valentín, Pascua — en `gifs/_boot/`): el DMD reproduce la que corresponde a la fecha, y un DMD con WiFi las descarga de todos modos por sí mismo.
6. **Copia a la tarjeta SD.** Si ya hay archivos, se te pregunta si *sobrescribir* u *omitir*; una copia interrumpida se puede **reanudar** la próxima vez.

Según el tamaño de tu colección, puede tardar desde unos minutos hasta un buen rato (un set de MAME de 30 000 juegos es el caso lento). Puedes **pausar**, **saltar** un paso o **detener** en cualquier momento.

---

## 6. La pestaña Avanzado — Modos 2 a 23

La columna izquierda agrupa los modos en seis categorías desplegables; el centro muestra las opciones del modo elegido; **Detalles del modo** lo explica. Úsala para rehacer solo una parte del trabajo.

| Categoría | Modo | Qué hace |
|---|---|---|
| **DOWNLOAD FROM GITHUB** | **2 — `_defaults`** | Extrae los marquees *y* descarga las imágenes por defecto (`systems/_defaults`) desde GitHub. Pregunta si se sobrescriben los archivos existentes. |
| | **15 — Temas de citas** | Descarga los temas de citas listos para usar (citas célebres, galleta de la fortuna, chistes, adivinanzas, quiz de retrogaming; francés, inglés, español) directamente en la tarjeta SD del DMD (véase abajo). Los temas **propuestos por la comunidad de Discord** (validados por el equipo, publicados en GitHub) están en la **misma ventana**, bajo los oficiales, con su **número de entradas** y su **autor**. Destino a elegir: la tarjeta SD, o el DMD **por Wi-Fi** (Raspberry Pi; ESP32 un tema cada vez, con verificación). El DMD lee 24 temas por idioma como máximo. |
| | **11 — Pack de 600 GIFs** | Descarga el pack de GIFs gratuito en `gifs/`. |
| | **20 — Logos reales (consolas)** | Descarga únicamente la carpeta de logos reales de las consolas desde GitHub a la carpeta de trabajo (copia a la tarjeta SD después). Con una Raspberry Pi accesible (demonio 3.74 o posterior), los logos se le envían por Wi-Fi: nada que copiar. |
| **GAMELIST.XML** | **3 — Extracción** | Solo extrae las imágenes marquee de los `gamelist.xml` (eliges la carpeta de ROMs y los sistemas). |
| | **8 — Imágenes faltantes** | Comprueba qué juegos **no** tienen imagen y escribe un informe (`mode8_report_*.txt`); un segundo botón compara ese informe con la carpeta de trabajo y la tarjeta SD (`mode8_final_report_*.csv/.txt`). |
| | **18 — Solo tarjetas de texto** | Regenera **solo** las tarjetas de texto (nombre del juego) de los juegos sin imagen — la lista del Modo 8 más los juegos con la etiqueta logo vacía — directamente en `.raw565` en la carpeta de salida. Las tarjetas existentes se reemplazan, los no-juegos se excluyen, no se toca nada más. **Colores del tema (ALPHA):** las tarjetas se escriben con los colores de Recalbox de cada sistema; con un DMD en firmware 4.40 o posterior (Raspberry Pi 4.06 o posterior) toman los colores del tema de Recalbox activo. Las tarjetas ya existentes solo cambian al regenerarlas (vuelva a copiarlas **sobrescribiendo** los archivos de la tarjeta). Los colores de los temas ya instalados en el DMD se escriben de paso: al copiar a la tarjeta, en la tarjeta insertada en el PC o por Wi-Fi en una Raspberry Pi. |
| **IMAGES TOOLS** | **4 — PNG/GIF → raw565** | Convierte los PNG (→ `.raw565`) y GIF (→ `.raw565pack` + `.meta`) de la carpeta que elijas. |
| | **5 — 128×32** | Solo redimensiona/convierte las imágenes a 128 × 32. |
| | **10 — Imagen de respaldo** | Elige (o restablece) la imagen que se muestra cuando nada más coincide. |
| **CACHES** | **6 — `games_cache.bin`** | Reconstruye el índice de juegos a partir de la carpeta `systems`. |
| | **7 — `systems_cache.dat`** | Reconstruye el índice de sistemas (requiere la carpeta `systems` que contiene `_defaults`). |
| **SCRIPTS RECALBOX** | **9 — Instalar scripts** | Instala / actualiza los scripts de Recalbox (ver más abajo). |

Cada modo tiene su propio botón **Elegir carpeta …** y su propio botón **INICIAR**. Los modos 3, 4, 5, 6 y 7 trabajan sobre la carpeta de trabajo actual salvo que los apuntes a otra.

**Temas de Recalbox (página Temas).** El DMD puede mostrar los logos de sistema del tema que usas en Recalbox (firmware 2.33 o posterior). La página **Temas** de la pestaña *Personalización*: compara GitHub, los temas instalados en tu Recalbox y el contenido de la **tarjeta SD del DMD** (la referencia), señala los temas más antiguos que GitHub o nunca convertidos, y permite actualizarlos (**Actualizar los obsoletos**) o convertir los que GitHub no ofrece (**Convertir selección**). Un tema ya actualizado en la tarjeta SD nunca se vuelve a descargar ni a escribir. **Para actualizar un tema, la caja de herramientas descarga los logos ya preparados del paquete de GitHub** cuando tiene la misma versión que el tema instalado en tu Recalbox (unos segundos); **convierte desde tu Recalbox** solo si la versión difiere, si el tema no está en el paquete o si sus logos se modificaron (tu Recalbox sigue siendo la referencia). Una barra de progreso muestra el avance, y cada tema pasa a *Al día* en la lista en cuanto termina. Cada tema se **prepara primero en la carpeta de trabajo de la caja de herramientas y luego se copia a la tarjeta SD**: si la copia se interrumpe (tarjeta retirada, error de escritura, fallo), no se pierde nada — el botón **Copiar a la SD (n)**, desactivado cuando no hay nada pendiente, continúa donde se detuvo, y la tarjeta nunca muestra un tema a medio escribir como actualizado. La columna *Idiomas | zonas* lista todos los idiomas y zonas que ofrece el tema (base inglés / US incluida). **Los temas propios de Recalbox** (el tema por defecto **recalbox-next**, y también **recalbox-240p**) también están en el paquete de GitHub, y el Modo 1 y la página Temas los listan («tema incluido en Recalbox»); cuando el paquete no sirve, se descargan de GitLab y se convierten en tu PC para uso personal (su licencia prohíbe redistribuir los logos convertidos). Si nunca cambiaste de tema en Recalbox, el tema por defecto aparece marcado de antemano. **El idioma y la región son automáticos**: cada tema se instala con todas sus variantes (idiomas de los textos, regiones de las consolas) y el DMD usa las de tu Recalbox (ajuste *Idioma* y ajuste *Región* del tema) — cámbialos en Recalbox y el DMD los sigue en pocos segundos, sin reinstalar nada. Requiere el firmware 2.38 y el script de Recalbox `dmd_udp_resync` v8 (Modo 9). Los logos se reducen como lo hace Recalbox 11 en su propio DMD (área exacta: letras sin deformar, niveles de gris conservados); la caja de herramientas incluye además los logos *recalboxtv*, *online* y *wheel* de la Recalbox 11.0-patron-1.1.

**Actualización del firmware por Wi-Fi (Modo 14).** A partir del firmware 2.44, el DMD se actualiza solo desde GitHub: el **Modo 14** (categoría « FIRMWARE DEL DMD ») busca el DMD en la red, compara su versión con la última publicada y, con « Actualizar ahora », le pide que descargue la nueva versión (unos 2 minutos; la pantalla se apaga un rato y el DMD se reinicia varias veces, no corte la alimentación). El DMD comprueba el tamaño y la huella SHA-256 del archivo antes de instalarlo y vuelve solo a la versión anterior si la nueva no arranca. La misma actualización se ofrece con el botón « Actualizar ahora (Wi-Fi) » de la página web del DMD. **Hace falta una sola reinstalación por USB (Web Installer) para pasar a la 2.44**, porque cambia el reparto de la memoria del DMD; después, sin cable. Tras una actualización del firmware, haga también un Modo 9 si se anuncian nuevos scripts de Recalbox.

**Actualizar mi instalación (pestaña Instalación).** El recuadro bajo el botón verde completa una tarjeta SD, una carpeta o una Raspberry Pi **ya instalada**, sin borrar nada: elige las consolas y después *solo lo que falta* o *reemplazar todo*. Una simulación muestra lo que se va a copiar. Puedes indicar **varias carpetas de ROMs**; si un juego está en varias, se conserva la imagen de la **primera carpeta de la lista**. El Modo 1 hace la misma pregunta.

**Una consola cada vez (Modos 22 y 23, categoría «CACHES»).** El **Modo 22** añade, actualiza o quita una consola sin rehacer toda la tarjeta: los archivos `systems_cache.dat` y `games_cache.bin` se actualizan, nunca se crean de nuevo desde cero. El **Modo 23** comprueba y limpia esos archivos. Las cachés anteriores se guardan como `.bak`.

**Recalbox 10 y 11 en el mismo DMD.** El tema predeterminado de Recalbox no usa los mismos logotipos en la versión 10 y en la 11 (*Favoritos*, por ejemplo). La caja de herramientas instala ambos, en `recalbox-next` y `recalbox-next__rb10`, y el DMD elige según la Recalbox activa. Hace falta el firmware **4.51** (estable) o **4.59** (alpha), o el demonio de Raspberry Pi **4.23** (estable) o **4.24** (alpha), y los scripts de Recalbox al día (**Modo 9**).

**Animaciones de arranque (Modo 19).** El DMD reproduce una animación de arranque (logotipo Shan_ayA) y su versión festiva en torno a Halloween, Navidad, Año Nuevo, San Valentín y Pascua. El **Modo 19** (categoría « FIRMWARE DEL DMD ») busca el DMD en la red (ESP32 con firmware 3.62 o posterior, o Raspberry Pi), descarga de GitHub la animación predeterminada y las cinco festivas, las envía por Wi-Fi y verifica cada archivo (tamaño y huella); las que el DMD ya tiene no se vuelven a enviar. El botón « Reiniciar el DMD » permite verla enseguida. Las animaciones festivas requieren un firmware ESP32 3.67 o posterior (Raspberry Pi 3.62 o posterior). El Modo 1 también las copia en una tarjeta SD de ESP32; una Raspberry Pi las recibe con la actualización de su software.

**DMD en una Raspberry Pi (Modos 16 y 17).** El DMD también existe en una Raspberry Pi 3B con dos paneles P5 (mismos scripts de Recalbox, mismo contenido de la tarjeta SD). El **Modo 16** (categoría «RASPBERRY PI») sustituye a Raspberry Pi Imager: descarga Raspberry Pi OS Lite de 32 bits (Bookworm) y comprueba su SHA-256, lo escribe en la tarjeta que elija, añade su Wi-Fi, usuario y SSH, y copia el software del DMD con un `config.ini` de *primer arranque*. Windows pide permiso de administrador (el disco se escribe directamente); solo se ofrecen soportes extraíbles USB / SD de 7 a 260 GB, la tarjeta se borra tras confirmar, y luego se relee y verifica. Ponga la tarjeta en la Pi, conéctela, espere 2 o 3 minutos y lance el **Modo 17**: encuentra la Pi en la red (`rbpidmd.local`, si no un barrido), instala o actualiza el software (servicio iniciado al arrancar) y copia el contenido de la tarjeta SD del DMD (copia incremental; la configuración de la Pi nunca se sobrescribe). En el primer arranque el DMD muestra *Página de configuración* y su dirección, y se queda ahí hasta un guardado válido. Sin Wi-Fi válido la Pi abre la red **RecalBox-DMD-Config** (dirección 192.168.4.1) para configurarla desde un teléfono; el mismo modo de rescate se lanza con el comando `wifi_recovery` de los scripts de Recalbox o el botón físico. La caja de herramientas nunca guarda contraseñas. El software del DMD para la Pi se **descarga de GitHub** (última versión publicada, huella SHA-256 verificada) al abrir las ventanas de la Pi; sin red se usa la copia ya presente en el PC. **Nombres de archivo con acentos**: en una Pi cuya partición de medios está montada en modo ASCII, el **Modo 17** la pasa solo a UTF-8 y lo indica en su registro (el DMD se apaga unos diez segundos, se hace copia de `/etc/fstab`, no se modifica ni borra nada), para que se encuentren los logos cuyo nombre contiene un acento o un espacio de no separación. Para una Pi, el **Modo 1** encadena todo (tarjeta virgen → tarjeta lista para insertar); en una tarjeta ya usada escribe la tabla de particiones al final, para que Windows no monte la tarjeta durante la escritura.

**Temas de citas (Modo 15).** El widget *Citas* lee sus temas de la tarjeta SD (`widgets/quotes/<idioma>/`). El **Modo 15** descarga desde GitHub 15 temas listos para usar de 50 entradas — citas célebres, galleta de la fortuna, chistes, adivinanzas y quiz de retrogaming, cada uno en francés, inglés y español. La ventana los lista por idioma con su estado en la tarjeta SD: *por instalar*, *al día*, *actualización disponible* o *modificado por usted* (nunca premarcado). Marque los que quiera y pulse **Instalar la selección**: cada archivo se verifica antes de escribirse, un archivo que usted haya editado se copia antes a `widgets/quotes/_backup/<fecha>/`, y nunca se borra nada — sus propios temas no se tocan. El DMD usa los nuevos temas enseguida, sin reiniciar. La caja de herramientas también le avisa, una sola vez al abrirse, cuando se publica una nueva revisión del paquete. Al terminar, una ventana resume lo copiado (temas, carpeta de la tarjeta SD, errores, copias de seguridad). **Pase el ratón** sobre los Modos 2, 11, 13 y 15 del menú *Download from GitHub* para ver una **vista previa** (logos de sistemas, fotogramas de GIFs del pack, el logo de Super Nintendo de cada tema, los temas de citas).

**Avisos de compatibilidad y de actualización.** La caja de herramientas ya no abre ninguna ventana al iniciar: aparece una **insignia ⚠ n** en la barra del destino solo cuando algo realmente no coincide, y un clic abre el detalle. Con varios DMD o varias Recalbox, cada aviso nombra el DMD (ESP32 / Pi, IP) y la Recalbox afectados, y cada problema va seguido de su propia línea **→ Solución** y de su botón. Las comprobaciones cubren un toolkit, un firmware, un demonio Pi, scripts de Recalbox o temas de citas más recientes, un DMD cuyo canal (estable / alfa) no coincide con su Recalbox (la compatibilidad sigue la versión mayor de la Recalbox: 10 = línea estable, 11 = línea alfa) y scripts atrasados. Cada aviso incluye un enlace **Notas de versión** que abre su propia entrada del changelog en GitHub; al pasar el ratón por encima, una burbuja la muestra. Las páginas web del DMD muestran los mismos enlaces. **Las funciones que su DMD no puede ejecutar** aparecen atenuadas con el motivo y la mención **[ALPHA]**: pulse el botón para saber por qué.

**Umbral flag L (sistemas lentos)** (pestaña Configuración): los sistemas con más archivos convertidos que este número se marcan como *lentos*; el panel muestra entonces una imagen por defecto mientras carga la real. Súbelo si tu tarjeta SD es rápida, bájalo si es lenta.

---

## 7. La pestaña Playlist

Una **playlist** es la lista de GIFs que reproduce el DMD cuando no ocurre nada en la Recalbox (reposo / modo atracción).

- **Tarjeta SD** — elige la unidad (🔄 *Actualizar*). La pestaña muestra las carpetas `gifs/` y sus archivos.
- **Marca una carpeta entera** para tomar todos sus GIFs, o **haz clic en su nombre** para marcar archivos uno a uno (pasar el ratón por un archivo = vista previa animada). Una fila **naranja** indica una selección parcial; la carpeta mostrada aparece subrayada.
- **Añadir una carpeta del PC…** importa una o varias carpetas de GIFs de tu ordenador (varias a la vez es posible). Desmarca los archivos que no quieras y pulsa **Copiar selección**.
- **Escritura automática** — con el destino **ESP32** o **Raspberry Pi**, la pestaña actúa directamente: construir, borrar, añadir una carpeta del PC… se escriben al instante en la tarjeta elegida. Para la Pi se usa primero una **tarjeta `RBPIDMD` insertada** en el PC; si no, y si la Pi responde en la red, la pestaña trabaja **por Wi-Fi** (la lista muestra «Raspberry Pi … (Wi-Fi)»; demonio **3.92 o posterior**). Por Wi-Fi, los nombres enviados se convierten a ASCII (é pasa a e). La carpeta técnica `_boot` (animaciones de arranque) está oculta.
- **Eliminar** quita las carpetas/archivos marcados (definitivo, con confirmación; las playlists que los usaban se actualizan).
- **Nombre de la playlist** + **Construir playlist** guarda tu selección con ese nombre (existente o nuevo).
- **Regenerar caché de playlist** (botón naranja) reconstruye `cache_master_gifs.dat`, un resumen de todos los GIFs de la tarjeta (uso interno). No hace falta para una Raspberry Pi, que lee sus carpetas directamente: el botón está atenuado.

En la página web del DMD (página Playlist) se elige **cuál** playlist está activa.

---

### Personalización

La pestaña **Personalización** contiene la página **Temas** (los logos de los temas de tu Recalbox: ver *Temas de Recalbox* en el capítulo 6).

<!--ALPHA-->
### Personalización — Gestión de los GIFs de los juegos

La pestaña **Personalización** contiene, en esta versión ALPHA, dos páginas además de **Temas**: **Reemplazo de logo** y **Gestión de los GIFs de los juegos**. La segunda elige los GIFs que el DMD reproduce durante una partida (y en reposo demo) para **el juego en curso**: elija la **fuente** (la tarjeta SD del DMD o una Raspberry Pi por Wi-Fi), un sistema (o **Todos**) y un juego. La zona de casillas muestra los GIFs del juego: los ya copiados en la carpeta **/gifs_jeux** (marcados), los de la tarjeta / de la Pi y los candidatos aproximados.

- **Reemplazo de logo** — la lista de juegos admite **selección múltiple** (Ctrl o Mayús + clic): **Tarjeta de texto** y **Cancelar (N)** se aplican entonces a todo el grupo. La pestaña se abre en **Todos los sistemas**. Menú **Herramientas**: **Restaurar mis logos** (reescribe tus personalizaciones en la tarjeta, o las reenvía a la Pi por Wi-Fi; si ni la tarjeta ni el PC tienen ninguna, ofrece tu última copia), **Guardar todas mis personalizaciones (zip)** y **Restaurar desde una copia (zip)**.
  Para importar una **carpeta de imágenes** (un sistema a la vez, no «Todos los sistemas»), cada imagen debe llevar el nombre de la ROM o del juego; los archivos de wheels terminados en una huella (`Nombre_de_la_rom_e5e457eebf83da.png`) también se reconocen, incluso sin paréntesis ni comas. Los archivos sin juego se ofrecen después para asociarlos a mano, con propuestas y una búsqueda limitada al sistema elegido.

- **Importar un GIF**: toma una imagen o un GIF de su PC, lo convierte a 128×32 (vista LED en bucle) y lo guarda en la carpeta para este juego.
- **Añadir auto**: copia de una vez todos los GIFs cuyo nombre coincide **con seguridad** con el título de un juego. **Exclusiones**: GIFs que nunca se reproducen para un juego. **Borrar todo**: vacía la carpeta (vuelta al modo auto).
- **Copiar / Quitar / Renombrar / Excluir** actúan sobre los GIFs marcados. Los originales de /gifs nunca se modifican.
- **Recrear la instantánea**: la lista de juegos procede de la *instantánea* del último Modo 1 (`custom/games.json` en la tarjeta o en la Pi). Si falta, el toolkit propone recrearla **sin repetir el Modo 1**: le pide elegir (o confirmar) la **carpeta ROMs** de Recalbox, lee sus `gamelist.xml` y escribe la instantánea en la tarjeta SD o la envía a la Pi por Wi-Fi (demonio Pi 4.01 o posterior; con un demonio más antiguo, conecte la tarjeta al PC y recréela allí). El mismo botón fuerza una recreación en cualquier momento. Las tarjetas de texto marcadas por un Modo 1 real no se pueden recuperar así.

**Tres modos de reproducción en el DMD**, según el contenido de /gifs_jeux:

- **Auto** — sin carpeta, o carpeta sin GIF: el DMD busca en /gifs los GIFs cuyo nombre es **exactamente** el título del juego.
- **Exclusivo** — la carpeta tiene al menos un GIF (casilla desmarcada): el DMD lee **solo** la carpeta; un juego ausente de ella no tiene GIF.
- **Mixto** — casilla **« Modo mixto »** marcada en la configuración web del DMD (página *Pantalla* > *GIFs del juego*, con su « ? »): un juego que tiene GIFs en la carpeta reproduce **solo esos**; un juego sin ninguno en la carpeta vuelve a la búsqueda automática en /gifs.

El ajuste « mixto » está en el DMD (o la Pi), no en la caja de herramientas: la página solo muestra el contenido de la carpeta. El botón **? Ayuda** de la página recuerda estos tres modos.
<!--/ALPHA-->

## 8. Las pestañas Configuración, Logs y Ayuda

- **Configuración** — *Idioma* (Français / English / Español, se aplica a toda la aplicación), *Tema* (colores de la ventana), *Versión de Recalbox* (el perfil de scraping, compartido con la pestaña Main) y el *Umbral flag L (sistemas lentos)*. Tus elecciones se recuerdan.
- **Logs** — todo lo que la caja de herramientas escribe mientras trabaja. El filtro **Nivel** muestra *Todo*, *Alertas+Errores* o solo *Errores*. Cuando algo va mal, es el primer sitio donde mirar y lo que hay que copiar al informar de un problema.
- **Ayuda** — este manual. **Abrir en el navegador** lo muestra en tu navegador web.
- **Diagnóstico** (última pestaña) — mide de forma continua el enlace con el DMD: **señal**, **latencia** y **pérdida de paquetes** (tres tarjetas coloreadas según la calidad), dos curvas con su historial en color, valores actuales y estadísticas. Incluye también un **monitor serie USB** (abrir el puerto no reinicia la placa) y un botón de **exportar .zip** (informe del PC, puertos USB, información del DMD sin contraseñas, registro serie, mediciones en CSV) para adjuntar a una solicitud de soporte. La medición se detiene al salir de la pestaña.

  El **informe** (copia, página HTML o exportación .zip) empieza por un **análisis** (puntos de atención) y no se limita a las mediciones Wi-Fi: al crearse **carga por completo las páginas web reales del DMD** (inicio, `cfg.js`, *basic*, *widgets*, ajustes) e indica de cada una si está completa o **cortada a mitad** — el síntoma de una página de configuración que se queda azul o vacía. Comprueba también el **paquete de páginas** del DMD, compara el **ping de paquetes pequeños y grandes** (un Wi-Fi que pierde las tramas grandes corta las páginas aunque el ping normal sea bueno), señala una IP asignada por **DHCP** (puede cambiar en cada reinicio) y, si el monitor serie está abierto, resume las líneas `[WEB]` del registro (bloqueos de envío, páginas abandonadas, mayor bloque de memoria libre). Durante esta prueba el DMD se pausa brevemente (*WEB DMD CONFIG*) y se reanuda solo. Un registro tomado por USB da una señal más fuerte que en el uso normal: el cable acerca el DMD al PC (a menudo al router).

  El bloque **Discord** envía una **Solicitud de soporte**: tras una vista previa de lo que sale y un clic en *Enviar*, el bot crea su publicación **pública** en el foro de soporte del servidor de Discord del proyecto (su mensaje y sus versiones) y le envía el enlace por mensaje privado; solo el equipo de soporte puede leer el informe y el registro serie (direcciones IP, direcciones MAC y nombre del Wi-Fi eliminados). El código de emparejamiento es el comando `/dmdlink` del servidor; no sale nada sin tu clic.

<!--ALPHA-->
### Lo que añade la versión ALPHA

- **Identificación**: título de ventana `*** ALPHA ***`, barra de título roja, « ALPHA » en el número de compilación. La pre-release solo existe en versión **portable**.
- **Canal alpha**: las alertas (firmware, demonio Pi, scripts de Recalbox, caja de herramientas) siguen el canal alpha. Si el DMD anuncia un canal distinto del de esta caja de herramientas, una alerta propone descargar la del canal del DMD, y el **Modo 14** (actualización Wi-Fi) solo se desactiva en ese caso. Los recursos del Modo 1 siguen el canal del DMD de destino, y el perfil de temas por defecto es el de la Recalbox 11.
- **Personalización**: las páginas **Reemplazo de logo** y **Gestión de los GIFs de los juegos** (capítulo 7).
- **Diagnóstico → Discord**: **Detección de versiones…** envía las versiones realmente detectadas (caja de herramientas, firmware o demonio Pi, scripts, Recalbox) para las pruebas alpha; **Pruebas alpha…** abre el plan de pruebas de Discord, para rellenar desde la caja de herramientas: el resultado sale con las versiones detectadas, y una prueba cuenta como « lista para estable » solo si se hizo con esas versiones reales.
<!--/ALPHA-->

---

## 9. Scripts de Recalbox (Modo 9)

El DMD solo muestra lo que la Recalbox le dice. El enlace es un conjunto de pequeños **scripts** que Recalbox ejecuta en sus eventos (juego seleccionado, juego iniciado, juego terminado, salvapantallas…). **El Modo 1 los instala por ti**; el **Modo 9** los instala o los **actualiza** en cualquier momento (hazlo tras cada actualización de la caja de herramientas).

**Cómo:** pestaña *Avanzado* → *SCRIPTS RECALBOX* → **Modo 9**, escribe la **IP o el nombre de red** de la Recalbox y pulsa **Instalar / Actualizar**. La caja de herramientas copia los archivos a la carpeta `share/userscripts` de la Recalbox — por el recurso de red, o automáticamente por SSH si el recurso está bloqueado.

El campo de dirección acepta **varias Recalbox separadas por comas** (por ejemplo `192.168.0.35, 192.168.0.49`): los scripts se instalan en **cada una** (una Recalbox apagada se señala sin bloquear las demás) y la oferta de reinicio se aplica a todas.

**Qué se instala**

- **Scripts de eventos** (se ejecutan solos): el puente *marquee*, el script de *hi-score / info del juego / Challenge RB*, el script de *RetroAchievements* y `dmd_vpx_config`, que ajusta los parámetros de DMD de Visual Pinball **solo si** la opción **Modo Pinball (VPX)** está marcada en la página web del DMD. Sus archivos auxiliares van en `dmd_helpers/`.
- **Widgets Recalbox** (se ejecutan solos): `dmd_rbwidgets[watch](permanent).sh` y `dmd_helpers/dmd_rbwidgets.py` envían al DMD cada 2 minutos un resumen del **desafío en curso**, de las **recompensas por ganar** y de la **salud** de la Recalbox (temperatura, alimentación, reloj, red, disco, memoria); los tres widgets Recalbox de la página web *Widgets* del DMD los muestran. Mientras no llegue nada, esos widgets simplemente se omiten.
- **Scripts manuales** (en el menú de Recalbox **Scripts de usuario**): *DMD Config Web*, *DMD Brillo +10 % / −10 %*, *DMD Reboot* y *DMD WiFi Recovery*.
- **Archivos de récords (`.hi`)**: el Modo 1 y el Modo 9 también copian unos 3000 archivos de récords (FBNeo y MAME 0.278) en la carpeta `share/saves` de la Recalbox, para que el DMD tenga puntuaciones que mostrar de juegos que aún no has jugado. **Un `.hi` que ya existe en tu Recalbox nunca se sobrescribe** — solo se añaden los que faltan. El registro termina con una línea del tipo *N .hi copiados, M ya presentes*. Las tablas de récords (JSON) viajan con los scripts, en `dmd_helpers/`.

**Varios DMD en una misma Recalbox** (por ejemplo un ESP32 y una Raspberry Pi): cada DMD que se anuncia a la Recalbox es alimentado por sus scripts (marquesina, marcadores, logros, widgets), incluso con una sola dirección. Cada DMD elige su Recalbox en su propia página web (lista de direcciones Recalbox y objetivo); con 2 Recalbox y 2 DMD, cada uno sigue la suya. Un DMD callado durante 2 minutos deja de recibir datos. Esta función requiere los scripts de la versión 10: vuelve a ejecutar el Modo 9.

> **Reinicia EmulationStation** (o la Recalbox) tras instalar, si no el menú **Scripts de usuario** sigue en gris: Recalbox solo busca los scripts al arrancar.

**Si la Recalbox no es alcanzable** (apagada, IP equivocada…), la caja de herramientas conserva una versión lista para copiar en la carpeta `recalbox_userscripts` de la carpeta de trabajo: copia su contenido tú mismo en `share/userscripts` de tu Recalbox.

---

## 10. Tras la copia — primer arranque del DMD

1. Pon la tarjeta en el DMD y enciéndelo. Muestra su título (`RawEdition v…`) y el panel inicia la playlist de reposo.
2. Si introdujiste el WiFi en el Modo 1, el DMD se une solo a tu red. Si no, abre su propio punto de acceso WiFi: conéctate y sigue la página (elegir la red y la IP de la Recalbox).
3. Abre la **página de configuración web** del DMD (su IP se muestra en el panel) para ajustar el brillo, la playlist, el reloj y el enlace con la Recalbox. La página del proyecto explica cada opción.
   - **Widgets y Reloj**: widgets (fecha, tiempo, efemérides, cuenta atrás, ambientes, citas y quiz, widgets Recalbox), su mezcla con la lista de GIF y el modo **solo widgets** — cada widget tiene un botón **Vista previa**. Indica tu **lugar** para el cielo, las efemérides y el tiempo.
   - **Citas** (crear o importar tus temas), **Botón** (acciones del botón físico en GPIO 21) y **Wi-Fi** (varias IP de Recalbox + destino).
4. Inicia un juego en la Recalbox: el panel debe cambiar al marquee de ese juego.

---

## 11. Solución de problemas

| Problema | Qué hacer |
|---|---|
| **La tarjeta SD no aparece / se rechaza** | Debe ser **FAT32** y **≥ 8 GB**. Pulsa **Actualizar**. Reformatea en FAT32 si hace falta (una tarjeta de 64 GB o más debe formatearse con una herramienta FAT32). |
| **«Ningún sistema detectado»** | La carpeta de ROMs es incorrecta (elige la que contiene las carpetas de sistemas) o faltan las carpetas de imágenes. Con un NAS, introduce **usuario / contraseña del NAS** y vuelve a pulsar *Detectar sistemas*. |
| **Muchos juegos sin imagen** | El perfil de scraping no coincide con cómo lo hiciste (ver [Scraping](#scraping--obtener-las-imágenes-marquee)) — cambia la **Versión de Recalbox** y usa **Como hacer el scrape?**. El Modo 8 lista las que faltan. |
| **«Recalbox inalcanzable»** | Comprueba que está encendida y en la misma red, y su IP. Reintenta con la IP, o termina y usa el **Modo 9** más tarde, o copia `recalbox_userscripts` a mano. Sin los scripts, el DMD solo muestra la playlist y el reloj. |
| **El menú Scripts de usuario está en gris** | Reinicia EmulationStation (o la Recalbox) — ver [Modo 9](#9-scripts-de-recalbox-modo-9). |
| **El DMD no se conecta al WiFi** | Usa una red de **2,4 GHz** y comprueba la contraseña (el Modo 1 puede verificarla). Si definiste una IP fija, asegúrate de que el router no reserve otra (un solo método). |
| **El DMD no muestra nada al iniciar un juego** | Scripts ausentes o antiguos → vuelve a ejecutar el **Modo 9** y reinicia EmulationStation. Comprueba la IP de la Recalbox en la página web del DMD. |
| **La ventana se corta / texto demasiado pequeño (pantalla de alta densidad)** | La interfaz sigue la escala de pantalla de Windows; cierra sesión y vuelve a entrar tras cambiar la escala. El número de compilación de la barra de título nos ayuda a reproducir un problema. |
| **Una copia a la tarjeta SD se detuvo** | Vuelve a lanzar la copia del Modo 1: la caja de herramientas ofrece **reanudar** donde se detuvo. |
| **La página de configuración del DMD se queda azul o vacía** | Escribe completo `http://` seguido de la IP **que muestra el DMD** (con DHCP puede cambiar de un reinicio a otro: no uses un favorito antiguo), con una sola pestaña, y pulsa F5. Si se repite, pestaña **Diagnóstico → Informe**: la sección *Páginas web del DMD* indica qué página se corta, el estado del paquete de páginas, si el Wi-Fi pierde los paquetes grandes, si el corte es intermitente (cada página se carga 5 veces, y 2 páginas a la vez como un navegador) y la sección *Red del PC* (subred, VPN, proxy, cortafuegos). Reserva la IP del DMD en el router. |

**¿Sigues atascado?** Copia el contenido de la pestaña **Logs** y el número de compilación de la barra de título, y abre una incidencia en la [página de GitHub](https://github.com/shan-aya/RecalBoxDMD) — o lee antes la [FAQ](https://github.com/shan-aya/RecalBoxDMD/blob/main/FAQ.es.md) (alimentación USB, calidad de la tarjeta SD, bucles de WiFi, IP fija…).
