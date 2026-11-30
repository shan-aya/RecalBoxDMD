# ▶️ Las playlists: elegir, crear, planificar

[🇬🇧 English](playlists.md) · [🇫🇷 Français](playlists.fr.md) · **🇪🇸 Español**

> Una **playlist** = los GIF que el DMD reproduce cuando no pasa nada en Recalbox. Se compone en la pestaña **Playlist** del toolkit y luego se **elige la activa** en la página web del DMD.

## Componer una playlist

![Componer una playlist](img/playlists/es/01_playlist.png)

Toolkit → pestaña **Playlist**, elija la tarjeta SD (ESP32) o la Pi.  
• Marque una **carpeta entera**, o haga clic en su nombre para elegir **archivo por archivo** (al pasar el ratón, vista previa animada).  
• **Añadir una carpeta del PC…** importa sus GIF.  
• Escriba un **Nombre de la playlist** (nombre nuevo = crear, existente = reemplazar) y **Construir la playlist**.  
Las playlists de **carpetas enteras** son las más fáciles de mantener: los GIF futuros se añaden solos.

## Elegir la que suena

![Elegir la que suena](img/playlists/es/02_build.png)

Página web del DMD → **Pantalla y Playlists**: **playlist predeterminada** + reproducción **aleatoria**. También puede crear, editar o borrar playlists a partir de las carpetas de la SD (para carpetas grandes, prefiera el toolkit).  
Tras añadir o quitar muchos GIF: botón naranja **Regenerar la caché de playlists** del toolkit (reescribe `cache_master_gifs.dat`).

## Playlists estacionales

Toolkit → **Playlists estacionales…** (o la página web *Playlist*): programe una playlist en un periodo que **se repite cada año**: una festividad (Halloween, Navidad, Año Nuevo, San Valentín, Pascua) o fechas libres. Modo **exclusivo** (sustituye a la predeterminada) o **mixto** (se suma). Dos periodos exclusivos no pueden solaparse.  
ESP32: se reinicia una vez si cambia la playlist del día. Raspberry Pi: cambia en caliente.

## Preguntas frecuentes

**El DMD no muestra nada en reposo**

Su playlist activa está vacía (p. ej. borrada con un pack antiguo). Reconstrúyala y selecciónela en la página web.

**Aparecen archivos `_2`, `_3`**

Existía un archivo con el mismo nombre pero distinto: el toolkit renombra en lugar de sobrescribir en silencio.

**¿Un pack muy grande (~11 000 GIF)?**

Use el toolkit (nunca el Explorador) y siga el tutorial ULTIMATE: `/tuto`.

---

*Esta ficha también está en el servidor de Discord del proyecto: escriba `/fiche`.*
