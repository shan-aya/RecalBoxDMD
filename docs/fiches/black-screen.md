# 36. 🌑 Nothing displays: the decision tree

**🇬🇧 English** · [🇫🇷 Français](black-screen.fr.md) · [🇪🇸 Español](black-screen.es.md)

> Follow these checks **in order**, from the quickest (30 seconds, nothing to dismantle) to the rarest. At each step, if the problem goes away, stop there. Steps 1 and 2 rule out “false failures”: a DMD that works perfectly but is set, or paused, so that it shows nothing.

▶️ **Watch the video**: <https://youtu.be/dUsHbUhF978?t=21>

## 1 · Is the DMD alive?

Open the **DMD web page** (`http://` followed by its address, see the guide “The DMD Wi-Fi page”) or open the toolkit: **Diagnostics** tab, which looks for the DMD.

- **The page opens, or the toolkit detects the DMD**: the DMD is running, it is a **display or settings** problem → step 2.
- **Nothing answers**: power, assembly or microSD card → steps 3 to 5.

> A **frozen** DMD (still image, web page no longer answering) is also, most of the time, a power problem: see step 3.

## 2 · Settings that turn the screen off without breaking anything

The DMD answers but the screen is black? Check in this order:

1. **The “pause / configuration” mode**: after a save from the web page, the page copies its message to the DMD and pauses it; it may stay frozen on that message or go black. Click **▶ Resume DMD** (Settings, Playlist, Diagnostics pages…). This is the most frequent cause.
2. **The brightness**: is the slider on the Settings page at **0 %**? And does the **brightness scheduler** (box ticked in Settings) have a slot set to **“off”** (0 %) covering the current time? Open **Configure** and check the slots (example: 23:30 → off). See the guide “The DMD Settings page”.
3. **A Wi-Fi update in progress**: for **about 2 minutes**, the screen is off and the page shows “DMD SCREEN OFF – DO NOT UNPLUG”. **Do not cut the power.** See “Updating the DMD over Wi-Fi”.
4. **An empty playlist**: if the DMD shows nothing at idle, its active playlist may be empty (deleted or never built). Rebuild it (guide “Playlists”), then choose it in the web page.
5. **A Recalbox sleep with a black screen**: the DMD then **stays on its playlist** (see “Recalbox sleep”). If it is black too, go back to points 1 to 4.

## 3 · Power (the no. 1 cause of real failures)

![The wiring](img/ecran-noir/en/01_cablage.png)

The DMD draws **all** its current from the USB cable. A bright image lights more LEDs: on a thin cable or a weak port, the display **freezes**, gets **corrupted**, the **web page stops answering** or the COM port **disappears** from the PC. On a PC USB port this is typical: **at full brightness** freezes and network silences appear, whereas the same DMD at about **35 %** works normally.

- Power supply **5 V, 4 A or more**.
- **Short, thick** USB cable.
- Try a **powered hub** or a 5 V charger.
- **Lower the brightness** in the web page (or in the `config.ini` file, `brightness=` line, value from 0 to 100).

**Reflashing changes nothing**: it is the USB power budget.

## 4 · The assembly

![The final assembly](img/ecran-noir/en/02_final.png)

- The **ribbon** between the two panels is properly plugged in.
- The DMDos board is on the **input** connector (not output).
- Power wires **red on red, black on black**.
- The ESP32 is properly seated on the board.

If the image displays but with **inverted colours** (red instead of blue…), it is not a failure: set the **colour order** in the Settings page.

## 5 · The microSD card

`config.ini` must be **at the root** of a **FAT32** card from a reputable brand. A doubtful card causes strange symptoms: return to the Wi-Fi config screen, settings not saved, frozen image. **Power off, remove and firmly reinsert** the card; if needed try another card.

With no image on the card, the DMD shows its **fallback image** (see “Fallback image and boot animation”). A **totally black screen** is therefore not just a missing image: it is rather power, assembly or an off setting.

> A damaged `config.ini` is restored from its `config.bak` copy at startup (see the guide “config.ini”). If you edit this file by hand, restart the DMD afterwards.

## 6 · The firmware and the COM port

No COM port on the PC? Change the cable (**data**, not charge-only) and install the **CP2102** or **CH340/CH341** driver. To (re)flash: see the guide “Flashing the firmware”.

To see what the board is doing, read its **serial log**: toolkit → **Diagnostics** → **USB (serial)** (the port opens **without restarting** the board); or capture it to a file (guide “Capturing the DMD log”).

## 7 · Still nothing?

Open a post in #support-en with a **photo** of the assembly, the **versions**, the **board** (ESP32 or Pi) and the **boot log** (guide “Support request”). Say what you have already tried among the steps above.
