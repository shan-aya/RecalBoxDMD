# 9. 🎮 Scripts or Recalbox 11 native mode: which to choose?

**🇬🇧 English** · [🇫🇷 Français](recalbox-native-mode.fr.md) · [🇪🇸 Español](recalbox-native-mode.es.md)

> Two ways to link Recalbox and the DMD. With the **scripts** (Mode 9), our scripts drive the display: logos, hi-scores, achievements. With **native mode** (Recalbox 11), **EmulationStation** itself drives the panel, which the DMD presents as a **ZeDMD-WiFi**.

## Compare

![Compare](img/recalbox-natif/en/01_natif.png)

**Scripts (Mode 9)**: works with the Recalbox versions the toolkit supports; the DMD plays logos, widgets and in-game screens (hi-score, game info, achievements, RB Challenge).  
**Native mode**: **Recalbox 11** only; EmulationStation sends images straight to the DMD. If Recalbox shuts down or stops answering, the DMD **returns to its playlist by itself**.  
  
If unsure: stay on the **scripts**, it is the most complete path.

## Turn native mode on

**1.** DMD web page → **Settings** → tick **native Recalbox mode** → **Save & Restart**.  
**2.** On Recalbox 11, in EmulationStation's DMD menu, enable the DMD screen and enter the **DMD's IP** as the Wi-Fi address (the DMD speaks ZeDMD-WiFi, UDP port 3333). Give the DMD a **fixed IP** (Wi-Fi sheet).  
**3.** Your settings (clock, brightness, playlist) are kept if you go back to scripts mode: untick and restart.

## Frequently asked questions

**The firmware update fails in native mode (`echec:heure`)**

Affects firmware **3.84 and older**: time is not synced in this mode. Untick native mode, **Save & Restart**, run the update, then tick it again. Since 3.85, nothing to do.

**What about Recalbox 10?**

Native mode needs a Recalbox whose EmulationStation can drive a DMD (Recalbox 11). On Recalbox 10, use the **scripts** (Mode 9).

---

*This sheet is also available on the project's Discord server: type `/fiche`.*
