# 3. 🥧 The DMD on a Raspberry Pi — installing with the toolkit

**🇬🇧 English** · [🇫🇷 Français](raspberry-pi.fr.md) · [🇪🇸 Español](raspberry-pi.es.md)

> The same DMD with a **Raspberry Pi** instead of the ESP32: same Recalbox scripts, same card content, same web pages, widgets and themes. The toolkit prepares the **Pi's whole SD card** in one go (**Mode 1**, Raspberry Pi target).

## Hardware

![Hardware](img/raspberry-pi/en/01_pi.png)

• **Raspberry Pi 3B or Pi 4** (validated; Pi 400/CM4, Pi 2, Zero 2 planned but untested).  
• A **HUB75 interface board** of the RPI2DMD type (rpi2dmd.fr, or MM Workshop « PiDMD »).  
• **2 P5 64×32 panels** chained (128×32).  
• An optional physical button between GPIO 21 and GND.  
If the picture flickers, adjust `gpio_slowdown` (1 to 4) in `config.ini`; the software picks a value per model.

## Install

**1.** PC toolkit → at the top, **Target: Raspberry Pi**.  
**2.** **Mode 1**: the wizard starts from a **blank SD card** and builds a ready card: formatting, Raspberry Pi OS Lite, your Wi-Fi / user / SSH, the DMD software and your logos in an `RBPIDMD` partition. Windows asks for administrator rights; **the card is erased** after confirmation.  
**3.** Put the card in the Pi, power on, wait **2 to 3 minutes**: the DMD shows **Configuration page** and its address (or `http://rbpidmd.local/`).  
**4.** Enter the Recalbox IP in the Wi-Fi settings, then run **Mode 9**: the scripts are **the same** as for the ESP32.  
  
Without a valid Wi-Fi the Pi opens the **RecalBox-DMD-Config** network (address 192.168.4.1).

## Updating the Pi

• **DMD web page** → **Settings**: a notice appears when a version is published, **Update now** button (~1 minute, SHA-256 checked, **automatic rollback** to the previous version if startup fails).  
• Or toolkit **Mode 17** (install / update on an already running Pi).  
Your `config.ini` and the card content are never overwritten. **Mode 16** only prepares a card (replaces Raspberry Pi Imager).

## Frequently asked questions

**ESP32 or Raspberry Pi?**

Same features. The ESP32 is cheaper and builds without soldering with the DMDos board (P4 panels); the Pi drives P5 panels through a HUB75 board. In your support post, always say which one you use.

**The Pi has no working Wi-Fi, how do I configure it?**

Connect a phone to the **RecalBox-DMD-Config** network (192.168.4.1) created by the Pi and enter your network. Better: enter it already in Mode 1.

---

*This sheet is also available on the project's Discord server: type `/fiche`.*
