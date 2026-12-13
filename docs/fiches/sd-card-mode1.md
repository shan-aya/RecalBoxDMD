# 6. 💾 Preparing the SD card with toolkit Mode 1

**🇬🇧 English** · [🇫🇷 Français](sd-card-mode1.fr.md) · [🇪🇸 Español](sd-card-mode1.es.md)

> **Mode 1** (**Installation** tab) does it all: it reads your Recalbox games, converts the logos to the DMD format, builds the indexes, installs the Recalbox-side scripts and copies everything to the **DMD's SD card**. It is the first thing to do, even before powering the DMD.

## Install the toolkit

Project **Releases** page: https://github.com/shan-aya/RecalBoxDMD/releases  
• **Windows installer** (recommended): `RecalBoxDMD_Toolkit_Setup.exe`.  
• **Portable**: `RecalBoxDMD_GUI.exe`, a single file, no installation or Python needed.  
Then start « RecalBoxDMD Toolkit ».

## Run Mode 1

![Run Mode 1](img/carte-sd-mode1/en/01_main.png)

**1.** In Recalbox, **scrape** your games (see the « Scraping your games » sheet).  
**2.** Toolkit → **Installation** tab: choose **Without** or **With a Recalbox**, then your device (**ESP32 DMD** or **Raspberry Pi**).  
**3.** Click **Start the installation**.  
**4.** Answer the questions in the panel: games folder, systems, Recalbox version, Wi-Fi, microSD card…  
**5.** Insert the SD card: at the end, the copy happens in the same panel.  
  
Mode 1 chains: gamelist extraction → raw565 conversion → indexes → fallback images → Recalbox scripts → SD copy.

## Wi-Fi is set here too

The Mode 1 Wi-Fi step **scans your networks**, tests the password with a real connection from the PC and writes it to `config.ini` **before** the card goes into the DMD: the DMD joins your network on its very first boot, without its setup portal.

## What the card contains

**FAT32** card (ESP32):  
• `config.ini` at the root  
• `systems/<system>/`: one `.raw565` per game (+ `.raw565pack`/`.meta` for animated ones) and `_defaults/` (fallback images)  
• `gifs/`: the idle playlists · `playlists/`  
• `games_cache.bin` and `systems_cache.dat`: the indexes  
Size: leave headroom, an animated logo weighs ~8 KB per frame.

## Frequently asked questions

**No removable drive detected**

Check the card shows up in Windows Explorer. The device chosen in the toolkit (ESP32 or Raspberry Pi) must match your card.

**The DMD shows the wrong image (cover art instead of the logo)**

Check the **Recalbox version** you picked and scrape again as « How to scrape? » shows. **Mode 8** (Advanced tab) lists what actually exists per system and game.

**Slow display or black screen between games**

Confirm **Mode 1** ran to the end. If your card is fast, you can raise the slow-system threshold (Settings tab).

---

*This sheet is also available on the project's Discord server: type `/fiche`.*
