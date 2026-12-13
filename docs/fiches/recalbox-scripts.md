# 8. 📜 Installing the Recalbox scripts (Mode 9)

**🇬🇧 English** · [🇫🇷 Français](recalbox-scripts.fr.md) · [🇪🇸 Español](recalbox-scripts.es.md)

> The **Recalbox scripts** tell the DMD what is happening (game launched, browsing, sleep…). They are installed with toolkit **Mode 9** (or Mode 1, which does it too) and must be **reinstalled after each update**.

## What they do

When you launch a game, a Recalbox script (`marquee[rungame,endgame,…].sh`) sends the event over **UDP** to the DMD, which looks up and displays the game's logo. Other scripts handle Wi-Fi recovery, web config, brightness, hi-scores / game info / RetroAchievements and the RB Challenge.

## Install them

![Install them](img/scripts-recalbox/en/01_advanced.png)

**1.** Recalbox **switched on** and visible on the network (network share reachable from the PC).  
**2.** Toolkit → **Advanced** tab → **MODE 9 — Install Recalbox scripts** → **Start**.  
The mode copies the scripts into `/recalbox/share/userscripts/` and **removes old versions** on the way.  
**3.** Check the **Recalbox IP** is set on the DMD side (Wi-Fi page) and that the DMD's IP is reachable from Recalbox.  
By hand: copy the `marquee[...].sh` files into that folder.

## Frequently asked questions

**Nothing works after an update**

The installed scripts may be too old (some updates change the protocol). Run **Mode 9** (or Mode 1) again, and see UPGRADING.md if you came from a very old version.

**Recalbox does not drive the DMD**

Check: scripts present in `userscripts`, Recalbox IP entered in the DMD, DMD IP **stable** (see the Wi-Fi sheet) and reachable. On Recalbox 11, try **native mode** (dedicated sheet).

---

*This sheet is also available on the project's Discord server: type `/fiche`.*
