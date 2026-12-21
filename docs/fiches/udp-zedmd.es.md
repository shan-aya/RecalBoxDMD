# 35. 🔌 Bajo el capó: los enlaces UDP y ZeDMD-WiFi

[🇬🇧 English](udp-zedmd.md) · [🇫🇷 Français](udp-zedmd.fr.md) · **🇪🇸 Español**

> Ficha **técnica** para entender (y diagnosticar) la comunicación entre Recalbox y el DMD. Hay **dos enlaces** distintos: los **scripts RecalboxDMD** (pequeños mensajes de texto por UDP, puerto **5005**) y el flujo **ZeDMD-WiFi** (imágenes por UDP, puerto **3333**), usado por el **modo nativo** y las **mesas de Visual Pinball**.

## Dos enlaces, dos usos

![Dos enlaces, dos usos](img/udp-zedmd/es/01_links.png)

**① Scripts → DMD (UDP 5005).** Los scripts instalados en Recalbox (Modo 9) envían **mensajes de texto**: `CMD=<nombre> ARG=<resto>`. El DMD busca la imagen en su propia tarjeta SD. UDP es « enviar y olvidar »: no hay conexión que mantener.  
**② EmulationStation / Visual Pinball → DMD (ZeDMD-WiFi).** El cliente hace primero un **`GET /handshake`** HTTP al DMD: la respuesta anuncia el tamaño (128×32) y el **puerto UDP** a usar (3333 por defecto). Después envía las **imágenes ya renderizadas** por UDP. El DMD se presenta así como un ZeDMD inalámbrico.

## Los mensajes de los scripts

![Los mensajes de los scripts](img/udp-zedmd/es/02_messages.png)

Ejemplos: `CMD=game ARG=mame/kof98` (mostrar el marquee de ese juego), `CMD=system`, `CMD=ingame ARG=1`. El DMD **no responde** a esas órdenes; en cambio envía él mismo un **`PING` cada 15 s** (y un mensaje de bienvenida al arrancar) y el demonio `dmd_udp_resync.py` de Recalbox responde **`PONG`** y le **reenvía el último estado conocido**. Eso es lo que resincroniza el DMD tras un corte de Wi-Fi o un reinicio.

## El flujo ZeDMD-WiFi

• Solo está **activo si** *Modo Pinball (VPX)* o *modo Recalbox nativo* está marcado en **Ajustes**; el receptor UDP solo se abre **al arrancar**: **reinicie** el DMD tras marcarlo.  
• En Recalbox, la dirección del DMD es la de la opción ZeDMD (`dmd.zedmd.wifi`, o `ZeDMDWiFiAddr` en el `.ini` de Visual Pinball): dé al DMD una **IP fija**.  
• Los nombres `.local` (mDNS) **no se resuelven** en Recalbox: use la **dirección IP**.  
• En nuestras pruebas este flujo va por **Wi-Fi**; el ZeDMD por **USB** no fue utilizable con un ESP32 clásico.

## Comprobar que funciona

• **Misma red**: Recalbox y DMD en la misma subred; un cortafuegos o el « aislamiento de clientes Wi-Fi » de la box bloquea UDP.  
• **Scripts (5005)**: la página **Ajustes** muestra la antigüedad del último mensaje de Recalbox; el **diagnóstico** (BOOT corto, o la página Diagnóstico) mide pérdida y latencia del PING/PONG.  
• **ZeDMD (3333)**: `vpinball.log` debe contener `ZeDMD WiFi enabled, connected to <IP>`; desde un PC, `http://<IP del DMD>/handshake` debe responder.  
• Registro serie (USB): toolkit → **Diagnóstico** → **USB (serie)**.

## Preguntas frecuentes

**¿Se pueden usar los dos enlaces a la vez?**

Sí: los scripts (5005) siguen siendo útiles junto al flujo ZeDMD (3333). En **modo nativo**, los comandos de pantalla de los scripts se **ignoran** para que solo EmulationStation controle la pantalla; los scripts siguen sirviendo para alertas y resincronización.

**¿Se pueden cambiar los puertos?**

El puerto de los scripts (**5005**) es fijo: debe seguir siendo idéntico en el firmware y en los scripts. Para ZeDMD, el puerto realmente usado es el **anunciado por el DMD** en la respuesta `/handshake` (3333 por defecto).

---

*Esta ficha también está en el servidor de Discord del proyecto: escriba `/fiche`.*
