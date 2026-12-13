# 25. 🎯 Modo Pinball: el DMD de las mesas de Visual Pinball

[🇬🇧 English](pinball-vpx.md) · [🇫🇷 Français](pinball-vpx.fr.md) · **🇪🇸 Español**

> Lance una mesa de **Visual Pinball (VPX)** desde Recalbox: el DMD muestra la imagen DMD de la mesa **en directo**. El DMD habla el protocolo **ZeDMD-WiFi** del plugin DMDUtil; la playlist y las pantallas de Recalbox se suspenden durante la mesa y todo vuelve al acabar la partida.

## Puesta en marcha (una vez)

![Puesta en marcha (una vez)](img/pinball-vpx/es/01_table.gif)

**1. En el DMD**: página web → **Ajustes** → marque **Modo Pinball (VPX)** → **Guardar y reiniciar** (marcado por defecto desde el firmware 3.58).  
**2. En Recalbox**, archivo `/recalbox/share/system/configs/vpinball/VPinballX-configgen.ini`:  
```  
[Plugin.DMDUtil]  
Enable = 1  
ZeDMDWiFiEnabled = 1  
ZeDMDWiFiAddr = 192.168.1.240  
```  
(`192.168.1.240` = **la IP de este DMD**, sin comentario al final de la línea.) Con los **scripts del Modo 9**, `dmd_vpx_config` escribe solo lo que falte.  
**3.** Scripts de Recalbox (Modo 9): avisan al DMD al terminar una partida para que salga del modo Pinball al instante.

## ⚠️ La trampa del archivo .ini

Modifique este `.ini` **solo cuando no haya ninguna mesa en marcha**: VPX lo **reescribe al cerrarse**. Una actualización de Recalbox también puede restablecerlo. Para comprobar: `vpinball.log` debe contener `ZeDMD WiFi enabled, connected to <IP>`.  
Para desactivar definitivamente la autoconfiguración: cree `/recalbox/share/userscripts/dmd_helpers/vpx_autoconfig.disabled`.

## Según la mesa

• **Display alfanumérico** (Bally/Williams): plugin **AlphaDMD** (`[Plugin.AlphaDMD]` → `Enable = 1`).  
• **Mesa colorizada Serum**: `[Plugin.Serum]` y `SerumPath = <carpeta de la mesa>/altcolor` en el `.ini` de la mesa (si no, `Serum: No colorization file found`).  
• Los DMD grandes (p. ej. 192×64) se **reducen a 128×32**.  
• Nada que mostrar en mesas electromecánicas ni en las que usan PinUP Player.  
Probado **solo con Recalbox** (probado: DMD 128×32, Big Bang Bar, 6 de 8 mesas alfanuméricas, una mesa colorizada).

## Preguntas frecuentes

**El DMD no se enciende durante la mesa**

Compruebe: **Modo Pinball (VPX)** marcado y DMD reiniciado, `ZeDMDWiFiAddr` = IP correcta del DMD (fija: vea la ficha de Wi-Fi) y la línea `ZeDMD WiFi enabled, connected to…` en `vpinball.log`.

**Mis ajustes del .ini han desaparecido**

VPX reescribe el archivo al cerrarse y Recalbox puede restablecerlo: repita el **Modo 9** (el script `dmd_vpx_config` los restaura).

---

*Esta ficha también está en el servidor de Discord del proyecto: escriba `/fiche`.*
