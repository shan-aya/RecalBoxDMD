# 38. 🐢 La página web del DMD es lenta o no carga

[🇬🇧 English](slow-web-config.md) · [🇫🇷 Français](slow-web-config.fr.md) · **🇪🇸 Español**

> El DMD no es un servidor web: dibuja, habla con Recalbox y sirve sus páginas **con los mismos recursos**. Que una página sea lenta de vez en cuando es **normal**. El buen reflejo: **no insistir sin parar**.

## Los buenos reflejos

![Los buenos reflejos](img/webconfig-lent/es/01_page.png)

• **No recargue sin parar**: cada intento es una petición nueva que compite con lo que ya hace el DMD.  
• **Una pestaña, un dispositivo** a la vez en la página.  
• **Espere el error de su navegador** (tiempo agotado, página inaccesible) antes de reintentar; **un** reintento suele bastar.  
• Si sigue sin cargar: **reinicie el DMD** (corte y restablezca la alimentación).

## Para grandes volúmenes

La página web sirve para unos pocos ajustes y unos pocos GIF. Para muchos archivos, carpetas grandes o playlists pesadas, use el **toolkit del PC**: está hecho para eso, con reanudación y barra de progreso.

## ¿Y si es la red?

Compruebe la señal Wi-Fi con el **diagnóstico** (pulsación corta de BOOT, o la página **Diagnóstico**): una señal débil o cortes lo ralentizan todo. Vea la ficha de Wi-Fi. Un corte breve se recupera solo.

## Preguntas frecuentes

**Mis ajustes no se guardan**

El DMD solo responde OK cuando se verifica el guardado en la tarjeta, y rechaza campos Wi-Fi o de playlist vacíos. Si falla, **vuelva a insertar la tarjeta microSD** (una tarjeta justa impide escribir) y reintente una vez.

---

*Esta ficha también está en el servidor de Discord del proyecto: escriba `/fiche`.*
