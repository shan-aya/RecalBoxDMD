# 2. ⚡ Flashing the firmware onto the ESP32 (web installer)

**🇬🇧 English** · [🇫🇷 Français](flash-esp32.fr.md) · [🇪🇸 Español](flash-esp32.es.md)

> The easy way: the **web installer**, in about a minute, from Chrome or Edge. No Arduino IDE, nothing to install. Do it **once**; later updates go over the air (see « How to update the firmware »).

## Option A — web installer (recommended)

![Option A — web installer (recommended)](img/flash-esp32/en/01_installer.png)

**1.** Open https://shan-aya.github.io/RecalBoxDMD/ with **Chrome or Edge** (not Firefox).  
**2.** Plug the ESP32 into the PC by USB (a **data** cable, not a charge-only one).  
**3.** Click the blue **« Install the firmware for ESP32 »** button (the Pi button is for the Raspberry Pi; the page has an EN toggle at the top right): the web installer page opens.  
**4.** Click **« ⚡ Install RecalBoxDMD »**, then pick the COM port.  
**5.** Tick **« Erase device »** for a first install, or if the ESP32 comes from another firmware (e.g. DMDos).  
**6.** Wait for the end (~1 minute), then unplug.  
  
The latest precompiled firmware is flashed as is from the repository.

## Other methods

• **esptool** (command line): `esptool.py --chip esp32 --port COM3 write_flash 0x0 RecalBox_DMD.ino.merged.bin` (merged image, `binaries/` folder of the repository).  
• **Arduino IDE** (build it yourself): board **ESP32 Dev Module**, **4 MB** flash, partition scheme **Huge APP**. Only for those who want to change the code.

## What next?

Mount the flashed ESP32 on the DMDos board with the SD card prepared by the toolkit **Mode 1** (see the SD card sheet), then power on: the first boot guides you through Wi-Fi.  
The line `Chip is ESP32-D0WD-V3 (revision vX.X)` shown while flashing gives the chip revision; some revisions are more sensitive to marginal power.

## Frequently asked questions

**No COM port appears**

Try another cable (a **data** cable), then install the USB driver of your chip: **CP2102** (Silicon Labs) or **CH340/CH341** depending on your board.

**The Install button does nothing**

Use Chrome or Edge (the browser must support the serial port) and close any program already using the COM port (serial monitor, toolkit).

---

*This sheet is also available on the project's Discord server: type `/fiche`.*
