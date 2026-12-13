# 35. 🌑 Nothing displays: the decision tree

**🇬🇧 English** · [🇫🇷 Français](black-screen.fr.md) · [🇪🇸 Español](black-screen.es.md)

> Black, garbled or frozen panel? Follow these checks **in order**, from the most common (power) to the rarest. At each step, if the problem goes away, stop there.

## 1️⃣ Power (cause no. 1)

![1️⃣ Power (cause no. 1)](img/ecran-noir/en/01_cablage.png)

The DMD draws **all** its current from the USB cable. A bright image lights more LEDs: on a thin cable or weak port the display **freezes**, **corrupts**, or the COM port vanishes from the PC.  
• **5 V, 4 A or more** supply.  
• **Short, thick** USB cable.  
• Try a **powered hub** or a 5 V charger.  
• **Lower the brightness** on the web page.  
**Reflashing changes nothing**: it is the USB power budget.

## 2️⃣ The build

![2️⃣ The build](img/ecran-noir/en/02_final.png)

• The **ribbon** between the two panels is firmly seated.  
• The DMDos board is on the **input** connector (not output).  
• Power wires **red↔red, black↔black**.  
• The ESP32 is firmly plugged onto the board.

## 3️⃣ The microSD card

`config.ini` must be **at the root** of a branded **FAT32** card. A dubious card causes odd symptoms: back to the Wi-Fi setup screen, settings not saved, frozen image. **Power off, remove and firmly reseat** the card; if needed try another card.

## 4️⃣ Firmware and COM port

No COM port on the PC? Change the cable (**data**, not charge-only) and install the **CP2102** or **CH340/CH341** driver. To (re)flash: see the « Flashing the firmware » sheet. To see what the board is doing, capture its serial log: toolkit → **Diagnostics** → **USB (serial)**.

## Frequently asked questions

**Still nothing after all that**

Open a post in #support-en with a **photo** of the build, the **versions**, the **board** (ESP32 / Pi) and the **boot log** (« How to capture a log » sheet).

---

*This sheet is also available on the project's Discord server: type `/fiche`.*
