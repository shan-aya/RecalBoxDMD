# 22. 🔘 The physical button (GPIO 21) and its gestures

**🇬🇧 English** · [🇫🇷 Français](physical-button.fr.md) · [🇪🇸 Español](physical-button.es.md)

> A plain button between **GPIO 21 and GND** (internal pull-up, nothing else to add) lets you control the DMD: next GIF, pause, clock now, brightness… Each **gesture** gets the action you choose.

## Wiring

![Wiring](img/bouton/en/01_wiring.png)

A **normally open** push button between pin **GPIO 21** and **GND**. Same wiring on **ESP32** and **Raspberry Pi**. The pull-up is internal: add no resistor and no voltage.

## Gestures and actions

DMD web page → **Button** (`/config/button`): first tick **Enabled**, then one action per gesture.  
• **Short** · **Double** · **Long** (1.5 s) · **Very long** (10 s). Both durations are set at the bottom of the page.  
• **11 actions** for each gesture: no action, next GIF, pause/resume, widgets sequence now, brightness (cycle 25-100 %), screen off/on, info screen (IP, version, Wi-Fi), show config URL, resume DMD, clock only now, **Wi-Fi / Recalbox diagnostics**.  
• The **very long** press adds **2 maintenance** actions: rescue Wi-Fi mode (AP) and reboot.  
If a double press is set, the short press waits 0.35 s before firing.

## And the ESP32 BOOT button?

It is a different button, already on the board: a **short press** starts the **Wi-Fi / Recalbox diagnostic** (see the Wi-Fi sheet). The Pi has none: use the « diagnostic » action of the GPIO 21 button.

## Frequently asked questions

**The DMD reacts by itself / restarts for no reason**

If actions are set on the button **while no button is wired**, the floating pin can produce **phantom presses**. Stop using the button (actions set to « none ») or actually wire one, and check the firmware version.

**Which button to buy?**

Any simple normally-open push button works (wires on GPIO 21 and GND).

---

*This sheet is also available on the project's Discord server: type `/fiche`.*
