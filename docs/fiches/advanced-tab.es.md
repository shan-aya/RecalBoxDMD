# 31. 🧰 La pestaña Avanzado del toolkit: encontrar y lanzar una herramienta

[🇬🇧 English](advanced-tab.md) · [🇫🇷 Français](advanced-tab.fr.md) · **🇪🇸 Español**

> La pestaña **Avanzado** reúne todas las herramientas a la carta del toolkit (descargar contenido, preparar imágenes, crear cachés, instalar scripts, actualizar el DMD, preparar una Raspberry Pi…). Se ha rehecho: **ya no hay que abrir menús para encontrar algo**. Una página de inicio muestra las herramientas **por intención**, con **búsqueda** y **filtros**; un clic abre la herramienta **en la misma página**, sin ventanas aparte.
> 
> *Disponible en el toolkit 240119 (estable) y en el alpha 240120.*

## 1 · Inicio: las herramientas por intención

![1 · Inicio: las herramientas por intención](img/onglet-avance/es/01_accueil.png)

Las herramientas están en **seis grupos**: *Obtener contenido* (imágenes por defecto, temas de citas, pack de 600 GIF, logos reales), *Preparar mis imágenes de juegos* (extracción, imágenes que faltan, tarjetas de texto, conversiones, imagen de reserva), *Cachés de la tarjeta*, *Recalbox* (scripts y hi-scores), *Mi DMD por Wi-Fi* (actualización, animaciones de arranque) y *Raspberry Pi* (tarjeta e instalación).  
Cada tarjeta dice **en una frase lo que hace la herramienta** y lo que necesita (Internet, Wi-Fi, tarjeta SD, carpeta de ROMs). Solo se muestran las herramientas de **su dispositivo** (ESP32 o Raspberry Pi); *Ver también el otro dispositivo* muestra el resto.

## 2 · Buscar y filtrar

El campo de búsqueda (la lupa) encuentra una herramienta por una palabra (*cache*, *logo*, *wifi*…) o por su **número** (*14*). Los botones **Internet / Wi-Fi / Tarjeta SD / Carpeta ROMs** dejan solo las herramientas para las que tiene lo necesario. Las que **ya usó** vuelven arriba, en *Usados recientemente*. La rueda del ratón desplaza toda la página.

## 3 · Una herramienta = una página

Pulse una tarjeta: se abre la página de la herramienta, con **solo las herramientas del mismo grupo a la izquierda** (para pasar de una a otra) y el botón *‹ Todas las herramientas* para volver al inicio. Las herramientas sin ajustes tienen **un solo botón verde grande** (*Descargar las imágenes por defecto*, *Actualizar el firmware del DMD*…).  
Las herramientas que abrían una ventana aparte ahora funcionan **dentro de la página**: actualización del firmware (14), animaciones de arranque (19), temas de citas (15), imagen de reserva (10, con sus vistas previas en dos columnas), preparación e instalación de la Raspberry Pi (16, 17).

## 4 · Durante un proceso

Lanzar una herramienta **ya no le lleva a la pestaña Logs**: se queda en su página. Mientras el proceso se ejecuta, solo son accesibles **su página y la pestaña Logs** (cambiar de pestaña a mitad podía bloquear la aplicación). Si llega una **alerta o un error** mientras está en otra parte, la pestaña **Logs parpadea** («⚠ Logs ⚠») hasta que la abra.

## 5 · Raspberry Pi: Ethernet o Wi-Fi

Con una **Raspberry Pi**, las herramientas de red (envío de GIF, imágenes, temas, logos, actualización…) funcionan **tanto por Ethernet como por Wi-Fi**: el toolkit encuentra la Pi por su dirección, sin nada que configurar. Una Pi conectada de las dos formas solo se cuenta una vez.

## Preguntas frecuentes

**No encuentro una herramienta**

Escriba su nombre o su **número** en la búsqueda. Si falta, es del **otro dispositivo**: pulse *Ver también el otro dispositivo*, o cambie el destino arriba a la derecha (ESP32 / Raspberry Pi).

**No puedo cambiar de pestaña**

Hay un proceso en curso: solo su página y la pestaña **Logs** son accesibles hasta que termine. Use *Pausa* / *Stop* bajo la barra de progreso si hace falta.

**La pestaña Logs parpadea**

Se escribió una **alerta o un error** en el registro. Abra la pestaña Logs para leerla: el parpadeo se detiene.

**Mi Pi está en Ethernet: ¿qué debo cambiar?**

Nada. Las herramientas encuentran la Pi solas, por cable o por Wi-Fi. Si no responde, compruebe que está encendida y en la misma red que el PC.

---

*Esta ficha también está en el servidor de Discord del proyecto: escriba `/fiche`.*
