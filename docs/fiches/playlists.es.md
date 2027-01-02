# 15. 🎞️ Playlists: lo que reproduce el DMD cuando no pasa nada

[🇬🇧 English](playlists.md) · [🇫🇷 Français](playlists.fr.md) · **🇪🇸 Español**

> Una **playlist** es la lista de GIF que el DMD reproduce en reposo. Puede componerla de dos formas: en el **toolkit del PC** (recomendado para carpetas grandes) o directamente en la **página web Playlist** del DMD. La página web sirve también para elegir la playlist activa, el orden de reproducción y las **playlists estacionales** (Navidad, Halloween…).

▶️ **Ver el vídeo**: <https://youtu.be/cDK3jHI1laY?t=79>

*Capturas de la página web de la versión **stable**.*

<a name="ch1"></a>

## 1 · La página web «Playlist»

### Playlist por defecto y reproducción aleatoria

![Playlist por defecto y reproducción aleatoria](img/playlists/es/pl_defaut.png)

- **Playlist por defecto**: la playlist que se reproduce normalmente. Elegir una playlist activa automáticamente el fondo «**Playlist de GIF**» de la página Widgets (si estaba en «Solo widgets», vuelve a la playlist).
- **Aleatorio**: marcado, los GIF pasan en orden mezclado; desmarcado, en el orden de la playlist.

Estos dos ajustes se guardan con el botón **Guardar** de abajo de la página (§ 4).

### Gestión de playlists: crear, modificar, borrar

![Gestión de playlists](img/playlists/es/pl_gestion.png)

**Crear una playlist**

1. Marque las **carpetas** de la tarjeta SD (`/gifs/`) que quiera incluir; **Seleccionar todo** / **No seleccionar nada** ayudan. La lista se desplaza: no todas las carpetas aparecen a la vez en pantalla.
2. Escriba un **Nombre de playlist** (por ejemplo *MiPlaylist*).
3. **Generar playlist**. Un mensaje indica el progreso en la página **y en el DMD**; un botón permite detener la generación en curso. Solo puede ejecutarse una generación a la vez.

⚠️ La creación solo rinde bien con carpetas de **pocos archivos**. Para carpetas grandes (Arcade, packs completos), use el **toolkit** (§ 2).

**Modificar una playlist existente**: elíjala en la lista «Modificar una playlist existente»: se cargan su nombre y sus carpetas (las carpetas quedan marcadas). Ajuste las casillas y luego **Generar playlist** para sustituirla.

**Borrar**: elíjala en la lista *Borrar* y luego **Borrar playlist**. Se pide una confirmación; se refuerza si es la playlist por defecto, o si un periodo estacional la usa (el periodo se ignoraría entonces y el DMD reproduciría la playlist por defecto).

### Playlists estacionales

![Dos periodos estacionales](img/playlists/es/pl_periodes.png)

Para reproducir automáticamente una playlist en ciertas fechas, **cada año**. Pulse **+ Añadir un periodo** (8 como máximo) y ajuste la fila:

| Campo | Función |
|---|---|
| Fiesta | **Navidad**, **Halloween**, **Año Nuevo**, **San Valentín**, **Semana Santa**, o **Fechas libres**. |
| del … al … | Rellenados (en gris) para una fiesta: Halloween 15/10 → 02/11, Navidad 10/12 → 26/12, Año Nuevo 27/12 → 03/01, San Valentín 07/02 → 14/02, Semana Santa: la semana anterior hasta el día siguiente (calculado cada año). Puede escribir sus fechas en formato **DD/MM**; con «Fechas libres», las dos fechas son obligatorias. Un periodo puede cruzar el 31/12. |
| Playlist | La que se reproduce durante el periodo. |
| Modo | **Exclusivo**: sustituye a la playlist por defecto. **Mezclado**: se suma a la playlist por defecto. |
| Borrar | Quita el periodo. |

Luego **Guardar los periodos**. El DMD los tiene en cuenta **al cambiar de día o al reiniciar**. En las listas de playlists, un pequeño reloj 🕒 marca las usadas por un periodo.

![Dos periodos exclusivos que se solapan](img/playlists/es/pl_conflit.png)

**Solapamientos**: dos periodos **exclusivos** que se solapan son **rechazados** (mensaje rojo, el botón Guardar los periodos se bloquea). Un solapamiento con un periodo **mezclado** es solo un aviso naranja: gana el exclusivo.

<a name="ch2"></a>

## 2 · Componer una playlist en el toolkit

> ℹ️ Las carpetas y archivos de las capturas (arcade, demos, noel, mes_gifs…) son **ejemplos**.

![La pestaña Playlist con una selección de ejemplo](img/playlists/es/toolkit_playlist.png)

La pestaña **Playlist** se lee así:

1. **Destino** (arriba a la derecha): la **tarjeta microSD del DMD** (ESP32) o la **Raspberry Pi**. La zona **Tarjeta microSD** lista las unidades detectadas (aquí «E:\ [DMD] 14,8 GB»); **Actualizar** relanza la detección. El texto de la derecha recuerda el modo de empleo.
2. **Carpetas (gifs/)**: las carpetas de la tarjeta, con su número de GIF. **Todo** / **Nada** marcan o desmarcan todo.
   - **Marque una carpeta** para tomar todos sus GIF (aquí *noel*).
   - **Pulse su nombre** para ver sus archivos a la derecha y marcarlos **uno a uno**: el nombre de la carpeta queda entonces **subrayado**, y al pasar por encima de un archivo aparece una **vista previa animada**. Si solo marca algunos, la fila de la carpeta se pone **naranja**: es una selección **parcial** (aquí *mes_gifs*, 4 GIF de 12).
3. **Archivos (marque los que incluir)**: los GIF de la carpeta abierta, con sus propios **Todo** / **Nada**.
4. **Nombre de la playlist (existente o nueva)**: un nombre nuevo crea la playlist, un nombre existente la **sustituye**. Elegir un nombre de la lista **recarga** esa playlist: se vuelven a marcar sus carpetas enteras y sus archivos, y puede modificarlos y reconstruirla. Un pequeño reloj 🕒 delante de un nombre señala una playlist usada por un periodo estacional. Si **una sola** carpeta está marcada, su nombre se propone automáticamente; pulse en el campo para sustituirlo por el suyo. (Aquí hay dos carpetas marcadas: el campo queda vacío.)
5. **Construir la playlist** (botón verde): guarda la selección con ese nombre, **directamente en el destino**.

Otros botones:

- **Borrar** (a la derecha del nombre): borra la **playlist** elegida (los GIF no se tocan), tras confirmación. Si un periodo estacional la usa, aparece un aviso adicional antes de la confirmación. En una Pi alcanzada por Wi-Fi, la playlist también se borra en la Pi.
- **Añadir una carpeta del PC**: importa una o varias carpetas de GIF de su ordenador al destino. Desmarque los archivos que no quiera antes de validar.
- **Borrar** (bajo la lista de carpetas): elimina las **carpetas y archivos marcados** de la tarjeta. **Es definitivo**: se pide confirmación, y las playlists que los usaban se actualizan.
- **Regenerar la caché de playlists** (botón naranja): reconstruye `cache_master_gifs.dat`, el índice que el DMD lee para encontrar sus GIF. Úselo **tras una gran adición o retirada de GIF**.
- **Playlists estacionales** (botón violeta): abre la ventana de los periodos (abajo).
- **Progreso** (abajo): la barra y los botones **Pausa**, **Reanudar**, **Parar** siguen las operaciones largas (copia, construcción).

Las playlists de **carpetas enteras** son las más fáciles de mantener: los futuros GIF que lleguen a esas carpetas se añaden solos.

Sin tarjeta detectada, la lista queda vacía:

![Ninguna tarjeta leída: la lista está vacía](img/playlists/es/toolkit_playlist_vide.png)

> Las escrituras (construir, borrar, añadir una carpeta del PC) se hacen **inmediatamente** en el destino: no hay un paso «guardar» aparte. Expulse la tarjeta antes de sacarla.

### Playlists estacionales en el toolkit

![La ventana Playlists estacionales](img/playlists/es/saisonnieres.png)

Mismas reglas que la página web (fiesta o fechas libres, exclusivo o mezclado, solapamientos, 8 periodos como máximo). Los botones de abajo:

- **+ Añadir un periodo**;
- **Guardar en la tarjeta microSD** (verde): escribe los periodos en la tarjeta del DMD;
- **Enviar al DMD (Wi-Fi)** (naranja): los envía por la red;
- **Leer desde el DMD**: vuelve a leer los periodos ya guardados;
- **Cerrar**.

El texto de la ventana precisa que el DMD los tiene en cuenta **a partir del firmware 4.01**, al cambiar de día o al reiniciar; un cuadrante 🕒 en la lista de playlists marca las usadas por un periodo.

<a name="ch3"></a>

## 3 · En una Raspberry Pi

Elija **Raspberry Pi** en **Destino**. La pestaña es la misma, con dos diferencias:

- **Regenerar la caché de playlists** está **atenuado**: la Pi vuelve a leer directamente sus carpetas.
- La carpeta técnica `_boot` (animaciones de arranque) está oculta.

**Cómo llega la escritura a la Pi:**

- Si hay una **tarjeta `RBPIDMD`** insertada en el PC, se usa en primer lugar.
- Si no, y la Pi responde en la red, la pestaña puede trabajar **por Wi-Fi**. La lista muestra entonces «Raspberry Pi … (Wi-Fi)». **Esta función es ALPHA**: requiere el demonio de la Pi en versión **3.92 o superior**, y los nombres enviados se convierten a ASCII (é pasa a e).
- Con una Pi en el demonio **stable**, la lista muestra «Función ALPHA — Pi encontrada (…): demonio…» y la lista queda vacía: use la tarjeta `RBPIDMD` en el PC.

![Pi stable: la función Wi-Fi de la pestaña es ALPHA (dirección enmascarada)](img/playlists/es/toolkit_playlist_pi.png)

En cuanto al funcionamiento, en ESP32 el DMD se reinicia una vez si cambia la playlist del día; en Raspberry Pi, cambia en caliente.

<a name="ch4"></a>

## 4 · Los botones de abajo de la página

| Botón | Efecto |
|---|---|
| **Guardar** | Conserva la playlist por defecto y el modo aleatorio. |
| **Guardar y reiniciar** | Guarda y luego reinicia el DMD. |
| **Reiniciar** | Reinicia el DMD sin guardar nada. |
| **Reanudar DMD** | Cuando la página muestra un mensaje en el DMD (generación, vista previa), el DMD está en modo «configuración»: este botón lo devuelve a la reproducción normal. |

![Los 4 botones](img/playlists/es/pl_boutons.png)

<a name="ch5"></a>

## 5 · ¿No funciona?

### El DMD ya no muestra nada en reposo
Su playlist activa está vacía (por ejemplo borrada con un pack antiguo). Reconstrúyala y selecciónela en la página web.

### La generación es muy lenta o falla en una carpeta grande
Normal: la página web no está hecha para eso. Use el toolkit.

### Aparecen archivos `_2`, `_3`
Existía un archivo con el mismo nombre pero distinto: el toolkit renombra en lugar de sobrescribir en silencio.

### Mi playlist estacional no se activa
Solo se tiene en cuenta al **cambiar de día** o al **reiniciar**; compruebe las fechas (DD/MM), que el periodo esté **guardado** y que ningún otro exclusivo la duplique.

### Un pack muy grande (unos 11 000 GIF)
Use el toolkit, nunca el Explorador, y siga el tutorial ULTIMATE (`/tuto` en Discord).

→ Para ir más lejos: guías «Enviar sus GIF: la página Medios y el toolkit» (enviar GIF), «Crear un GIF para el DMD con DMD GIF Creator» (prepararlos), «Los widgets del DMD: reloj, tiempo, marcadores, citas…» (el fondo «Playlist de GIF»).
