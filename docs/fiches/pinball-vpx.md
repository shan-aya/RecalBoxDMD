# 25. 🎯 Pinball mode: the DMD of Visual Pinball tables

**🇬🇧 English** · [🇫🇷 Français](pinball-vpx.fr.md) · [🇪🇸 Español](pinball-vpx.es.md)

> Launch a **Visual Pinball (VPX)** table from Recalbox: the DMD shows the table's DMD image **live**. The DMD speaks the **ZeDMD-WiFi** protocol of the DMDUtil plugin; the playlist and Recalbox screens are suspended during the table, then everything returns when the game ends.

## Setup (once)

![Setup (once)](img/pinball-vpx/en/01_table.gif)

**1. On the DMD**: web page → **Settings** → tick **Pinball mode (VPX)** → **Save & Restart** (ticked by default since firmware 3.58).  
**2. On Recalbox**, file `/recalbox/share/system/configs/vpinball/VPinballX-configgen.ini`:  
```  
[Plugin.DMDUtil]  
Enable = 1  
ZeDMDWiFiEnabled = 1  
ZeDMDWiFiAddr = 192.168.1.240  
```  
(`192.168.1.240` = **this DMD's IP**, no trailing comment.) With the **Mode 9 scripts**, `dmd_vpx_config` writes whatever is missing by itself.  
**3.** Recalbox scripts (Mode 9): they tell the DMD when a game ends so it leaves Pinball mode at once.

## ⚠️ The .ini file pitfall

Edit this `.ini` **only when no table is running**: VPX **rewrites it on exit**. A Recalbox update can also reset it. To check: `vpinball.log` must contain `ZeDMD WiFi enabled, connected to <IP>`.  
To turn the autoconfiguration off for good: create `/recalbox/share/userscripts/dmd_helpers/vpx_autoconfig.disabled`.

## Depending on the table

• **Alphanumeric display** (Bally/Williams): **AlphaDMD** plugin (`[Plugin.AlphaDMD]` → `Enable = 1`).  
• **Serum colourised table**: `[Plugin.Serum]` and `SerumPath = <table folder>/altcolor` in the table's `.ini` (otherwise `Serum: No colorization file found`).  
• Big DMDs (e.g. 192×64) are **scaled down to 128×32**.  
• Nothing to show for electromechanical tables or those using PinUP Player.  
Tested **only with Recalbox** (tested: 128×32 DMD, Big Bang Bar, 6 of 8 alphanumeric tables, one colourised table).

## Frequently asked questions

**The DMD does not light up during the table**

Check: **Pinball mode (VPX)** ticked and the DMD restarted, `ZeDMDWiFiAddr` = the DMD's correct IP (fixed: see the Wi-Fi sheet), and the `ZeDMD WiFi enabled, connected to…` line in `vpinball.log`.

**My .ini settings vanished**

VPX rewrites the file on exit, and Recalbox may reset it: run **Mode 9** again (the `dmd_vpx_config` script restores them).

---

*This sheet is also available on the project's Discord server: type `/fiche`.*
