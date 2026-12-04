# 📶 Conectar el DMD al Wi-Fi, encontrar y fijar su IP

[🇬🇧 English](wifi-dmd.md) · [🇫🇷 Français](wifi-dmd.fr.md) · **🇪🇸 Español**

> Tres caminos para el Wi-Fi: el **Modo 1** del toolkit (el más fiable), el **portal del DMD** en el primer arranque o la **página web** del DMD. Después dele una **IP fija** para que los scripts de Recalbox siempre lo encuentren.

## Configurar el Wi-Fi

**① Modo 1 del toolkit (recomendado)**: el paso Wi-Fi escanea las redes, prueba la contraseña y la escribe en la tarjeta SD: el DMD se conecta en el primer arranque.  
**② Portal del DMD**: sin Wi-Fi válido crea su propia red **`RecalBox-DMD-Config`**; conéctese desde un móvil e introduzca su red.  
**③ Página web**: escriba la IP del DMD (se muestra al arrancar) en un navegador → página **Wi-Fi & Bluetooth**: escaneo, contraseña, IP estática, IP de Recalbox.

## La página Wi-Fi & Bluetooth

![La página Wi-Fi & Bluetooth](img/wifi-dmd/es/01_wifi.png)

Escaneo y elección de red, contraseña, **IP estática** (puerta de enlace, máscara, DNS), interruptor Bluetooth (útil si su mando, como el 8BitDo Pro 3, entra en conflicto) e **IP de Recalbox** para el enlace UDP.

## IP fija: UN método, nunca los dos

Los scripts de Recalbox llegan al DMD por su IP: si cambia (DHCP) se detienen sin avisar. Dos formas de fijarla:  
• **Reserva DHCP** en su router/box (MAC Wi-Fi del DMD → dirección fija): normalmente la más sencilla;  
• **IP estática** en el DMD (página web, o `wifi_static_enabled` / `wifi_static_ip` en `config.ini`).  
⚠️ No combine ambas: direcciones en conflicto, avería difícil de diagnosticar.

## Preguntas frecuentes

**El DMD vuelve una y otra vez a su punto de acceso**

Evite el portal: use el paso Wi-Fi del **Modo 1**. Si no, compruebe la contraseña (una errata es la causa n.º 1) y la **tarjeta microSD**: una tarjeta defectuosa impide guardar el Wi-Fi.

**La página web es lenta o no carga**

El DMD atiende una conexión a la vez: no recargue sin parar. Espere el error del navegador, reintente **una vez** y reinicie el DMD si hace falta.

**¿Cómo compruebo el Wi-Fi y el enlace con Recalbox?**

Una **pulsación corta del botón BOOT** del ESP32 (o la página web **Diagnóstico**) lanza el diagnóstico Wi-Fi / Recalbox.

**Un corte breve de Wi-Fi desincroniza la imagen**

No hay que hacer nada: el firmware se reconecta y se resincroniza con Recalbox en unos segundos.

---

*Esta ficha también está en el servidor de Discord del proyecto: escriba `/fiche`.*
