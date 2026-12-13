# 1. 🔧 First assembly — panels, DMDos board, ESP32 and power

**🇬🇧 English** · [🇫🇷 Français](first-assembly.fr.md) · [🇪🇸 Español](first-assembly.es.md)

> Building the DMD takes about **5 minutes, no soldering**, with just a screwdriver. This sheet lists the parts, the 4 steps and the power pitfalls. The physical build is the one from **dmdos.net**; only the **firmware** comes from RecalboxDMD.

## The parts

• **ESP32 DevKit V1 USB-C** (38 pins), ~€5.  
• **2 HUB75 RGB LED panels, P4, 64×32, 256×128 mm**, side by side → **128×32**, ~€15-25 each.  
• **DMDos Board V3** (recommended: built-in SD reader, no soldering), ~€15.  
• A **branded microSD card** (see below).  
• **5 V power supply, 4 A or more**, ~€10.  
• M3 screws (not supplied) and a screwdriver.

## 1️⃣ Join the two panels

![1️⃣ Join the two panels](img/premier-montage/en/01.png)

Use the connector pieces supplied with the DMDos board. Screws are not included: any M3 screw will do.

## 2️⃣ Position the DMDos board

![2️⃣ Position the DMDos board](img/premier-montage/en/02.png)

Keep the rear components facing the same way on both sides. The two connectors look alike: one is **input**, the other **output**. The board only works on the **input** side.

## 3️⃣ Wire the power

![3️⃣ Wire the power](img/premier-montage/en/03.png)

Red/black wires of each panel to the board terminals, **red↔red, black↔black** as silk-screened. Then link the two panels with the supplied ribbon.

## 4️⃣ SD card, ESP32, power

![4️⃣ SD card, ESP32, power](img/premier-montage/en/04.png)

Insert the SD card prepared with the toolkit, plug the **already flashed** ESP32 on top, then power through its USB-C port.  
  
⚠️ **Do not flash the DMDos firmware**: only the hardware and the assembly guide are reused. Illustrated guide: https://www.dmdos.net/#montaje

## Power and SD card: the two pitfalls

• The DMD draws **all** its current from the USB port/cable. A bright image lights many more LEDs than a dark one: on a thin cable or a weak port the animation **freezes**, the display **corrupts** or the COM port vanishes from the PC. This is **not** a firmware bug: reflashing changes nothing.  
  In order: a **short, good-quality USB cable** → a **powered hub** or a 5 V charger → **lower the brightness** on the web page.  
• A dubious or no-name **microSD** is the no. 1 cause of odd symptoms (back to the Wi-Fi setup screen, settings not saved, frozen image). Use a recent branded card. When in doubt: power off, remove and firmly reseat the card.

## Frequently asked questions

**The panel stays black or garbled**

Check the power (5 V, enough amps), the ribbon between panels, the input/output side of the DMDos board and that `config.ini` is at the SD root. Post a photo and the boot log in #support-en.

**Do I need to solder?**

No, with the DMDos Board V3: everything screws or plugs in.

**P4 or P5 panels?**

ESP32 build: 2 **P4 64×32** panels. **P5 64×32** panels are for the Raspberry Pi port (see the Raspberry Pi sheet).

---

*This sheet is also available on the project's Discord server: type `/fiche`.*
