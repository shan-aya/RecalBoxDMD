# 38. 📡 Ajustes Wi-Fi del router: qué admite el DMD, opciones a desactivar

[🇬🇧 English](wifi-box-reglages.md) · [🇫🇷 Français](wifi-box-reglages.fr.md) · **🇪🇸 Español**

> El DMD (ESP32) es un aparato pequeño: **una sola antena, Wi-Fi solo de 2,4 GHz, 802.11 b/g/n**. En la gran mayoría de los casos los ajustes por defecto del router sirven. Use esta ficha si la **página web del DMD carga mal aunque la señal y el ping sean buenos**. Las opciones avanzadas de abajo son **pistas para probar una a una**, no causas confirmadas.

## Qué acepta el DMD

• **Solo banda de 2,4 GHz** (sin 5 GHz, sin Wi-Fi 6).  
• **Seguridad aceptada: WPA2-PSK (AES)**. Una red **WPA2/WPA3 mixta** sirve (el DMD se conecta en WPA2). **Solo WPA3**: no probado.  
• **Rechazados**: red abierta, WEP, WPA (TKIP) solo, WPA2-Empresa, portal cautivo.  
• El DMD elige el punto de acceso con **mejor señal** entre los que llevan el nombre de su red.

## Ajustes básicos del router (banda 2,4 GHz)

• **Separe el 2,4 GHz y el 5 GHz** (dos nombres de red) y conecte el DMD al de 2,4 GHz.  
• **Ancho de banda: 20 MHz** (no 40 MHz).  
• **Un canal fijo y poco saturado** (1, 6 y 11 son los que no se solapan; otro canal limpio también sirve). Evite un canal secundario.  
• **802.11n activado**; desactive el Wi-Fi 6 en 2,4 GHz si el router lo ofrece.  
• Si duda de la seguridad: **solo WPA2 (AES)**.  
• Sin **aislamiento de clientes**; si filtra por MAC, autorice el DMD.  
• Déle una **IP fija** (vea la ficha Wi-Fi).

## Opciones avanzadas a desactivar, una a una

Dónde encontrarlas en una **Freebox**: *Ajustes de la Freebox → Wi-Fi → tarjeta 2,4 GHz → Modificar → ajustes avanzados*. En otro router, busque estos nombres en la configuración avanzada del Wi-Fi.  
**Pruébelo solo si la página web carga mal**: el DMD funciona muy bien con los valores por defecto en la mayoría de las instalaciones.  
① **shortgi20 / shortgi40** (intervalo de guarda corto): **desmarque**. Es la pista principal, aún en verificación.  
② **tx_stbc / rx_stbc** (codificación multiantena): desmarque o ponga 0 si el ① no cambió nada.  
③ **greenfield, ldpc**: déjelos **desmarcados**.  
④ **smps, delayed_ba, psmp, lsig_txop_prot, max_amsdu_7935**: no hace falta tocarlos (sin efecto esperado en un aparato de una antena).

## Cómo probar sin perderse

1. **Un solo ajuste a la vez**, luego **reinicie el DMD** para que se reconecte.  
2. **Una sola pestaña**: escriba `http://` + la IP del DMD + `/config/widgets`.  
3. **Cargue 20 veces** (esperando cada vez) y anote **cuántas se muestran al primer intento**. Compare antes/después.  
4. Si nada cambia, **vuelva al valor original** y pase al siguiente.  
5. **Cuéntenos el resultado** en el canal de soporte: así se confirman o descartan estas pistas.

## Preguntas frecuentes

**El ping y la señal son buenos pero la página web queda azul o gira sin fin**

El ping solo usa paquetes muy pequeños; una página web necesita muchos más. Una sola pestaña, no recargue sin parar (vea la ficha de la página web lenta) y pruebe las opciones de esta ficha una a una, empezando por **shortgi**. Para saber si la causa es el DMD o el router, pruebe el **punto de acceso de rescate** del DMD (siguiente pregunta).

**¿Cómo probar sin el router (punto de acceso de rescate)?**

El DMD puede crear su propio Wi-Fi **`RecalBox-DMD-Config`** durante 3 minutos. En **Recalbox 10**, ejecute el script manual **WiFi Recovery DMD**. En Recalbox 9 (sin menú de scripts), envíe la orden desde el PC: en PowerShell, `$u = New-Object System.Net.Sockets.UdpClient; $b=[Text.Encoding]::ASCII.GetBytes("CMD=wifi_recovery"); $u.Send($b,$b.Length,"IP_DEL_DMD",5005)`. Conecte un teléfono a ese Wi-Fi y abra `http://192.168.4.1/config/widgets`. El DMD vuelve solo a su Wi-Fi tras 3 minutos. Si las páginas cargan bien aquí pero no por el router, el problema son los ajustes o el Wi-Fi del router.

**¿Qué canal Wi-Fi elegir?**

Un canal **fijo y poco saturado**: 1, 6 u 11 son los estándar, pero otro canal limpio también sirve (por ejemplo el 9 si es el menos saturado en su casa). En las pruebas hechas hasta ahora, **cambiar de canal no arregló** una página que cargaba mal.

---

*Esta ficha también está en el servidor de Discord del proyecto: escriba `/fiche`.*
