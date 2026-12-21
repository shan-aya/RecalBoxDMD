# 37. 🐢 La página web del DMD es lenta o no carga

[🇬🇧 English](slow-web-config.md) · [🇫🇷 Français](slow-web-config.fr.md) · **🇪🇸 Español**

> El DMD no es un servidor web: dibuja, habla con la Recalbox y sirve sus páginas **con los mismos recursos**. Que una página sea lenta de vez en cuando es **normal**. El buen reflejo: **no machacar nada**.

## 1 · Los buenos reflejos

![La página web](img/webconfig-lent/es/01_page.png)

- **No recargue en ráfaga**: cada intento es una nueva petición que compite con lo que ya hace el DMD.
- **Una sola pestaña, un solo dispositivo** a la vez en la página. El servidor del DMD solo gestiona **una conexión a la vez**: es también la razón por la que el toolkit lanza **una sola medición** a la vez (pestaña Diagnóstico); ciérrela antes de abrir la página web.
- **Espere el error de su navegador** (tiempo agotado, página inaccesible) antes de reintentar; **un** nuevo intento suele bastar.
- Si sigue sin cargar: **reinicie el DMD** (corte y restablezca la alimentación).

## 2 · Para grandes volúmenes

La página web sirve para unos pocos ajustes y unos pocos GIF. Para muchos archivos, carpetas grandes o playlists pesadas, use el **toolkit de PC**: está pensado para eso, con reanudación y barra de progreso.

## 3 · ¿Y si es la red?

Compruebe la señal Wi-Fi con el **diagnóstico** (pulsación corta en BOOT, o la página **Diagnóstico**): una señal débil o cortes lo ralentizan todo (guía «Wi-Fi»). Un corte breve se recupera solo. Si la señal es buena pero la página carga mal, vea la guía «Ajustes Wi-Fi del router».

## 4 · Mis ajustes no se guardan

El DMD **se niega** a guardar en dos casos:

- **Página mal cargada**: si los campos **Wi-Fi** o **playlist** llegan vacíos aunque haya un valor configurado, responde «la página no cargó la configuración (campos vacíos) – no se guardó nada, recargue la página». Es una protección: una página lenta o interrumpida podría, si no, **borrar su Wi-Fi**. **Recargue la página, espere a que esté completa** y guarde.
- **Fondo «Solo widgets» sin ningún widget activo**: active al menos un widget (el reloj cuenta) o elija el fondo «Playlist de GIF».

Si el guardado falla por otra razón, **vuelva a insertar la tarjeta microSD** y reinténtelo **una** vez (vea «No se muestra nada»).
