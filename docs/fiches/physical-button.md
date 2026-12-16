# 22. 🔘 The physical button — wiring, settings and troubleshooting

**🇬🇧 English** · [🇫🇷 Français](physical-button.fr.md) · [🇪🇸 Español](physical-button.es.md)

> A plain push button lets you control the DMD without opening the web page: next GIF, pause, clock, brightness, info screen… It is **optional**, and **disabled** until you tick it. Works on the ESP32 DMD and on the Raspberry Pi.

▶️ **Watch the video**: <https://youtu.be/GW1LhOkLrHg>

<a name="ch1"></a>

## 1 · What you need

- A **normally open push button** (the contact only closes while you press). Any simple model works, an arcade button included.
- **Two wires**.
- **Nothing else**: no resistor, no power supply. The pull-up resistor is already on the board.

<a name="ch2"></a>

## 2 · Wire the button

![Wiring between GPIO 21 and GND](img/bouton/en/01_cablage.png)

1. **Unplug the power** of the DMD.
2. Connect one leg of the button to **GPIO 21**.
3. Connect the other leg to **GND** (ground). Direction does not matter.
4. Plug it back in.

**On the Raspberry Pi**, GPIO 21 is physical pin **40** of the header, and a ground sits right next to it, on pin **39**. Depending on your daughter board, these pins may be brought out elsewhere: follow its markings.

⚠️ Send **no voltage** to GPIO 21 (neither 3.3 V nor 5 V): the button only connects the pin to ground.

<a name="ch3"></a>

## 3 · Open the “Button” page

![The DMD home page, Button line](img/bouton/en/02_menu.png)

1. On a phone or a PC on the same network, open the **DMD web page** (type its IP address in the browser).
2. Choose **🔘 Button**.

<a name="ch4"></a>

## 4 · Enable the button

![The Enabled box and the pin choice](img/bouton/en/03_activer.png)

1. Tick **Enabled**. Without it, no press is taken into account.
2. Leave **Pin (GPIO)** on **21** if you followed the wiring above. The list also offers **0 (BOOT)**, to use the button already soldered on the ESP32 board, and **2**. On the Raspberry Pi, keep **21**.
3. Click **💾 Save**. If you changed the pin, use **Save & Reboot**.
4. Click **▶ Resume DMD** before trying the button: while you are configuring, the display is paused and some actions do not respond.

<a name="ch5"></a>

## 5 · The four gestures

![How long each gesture lasts](img/bouton/en/04_gestes.png)

| Gesture | How to do it | Default action |
|---|---|---|
| **Short** | one quick press | Next GIF |
| **Double** | two presses close together | Widgets sequence now |
| **Long** | hold 1.5 s, then release | Pause / resume |
| **Very long** | hold 10 s, then release | Info screen |

- The action fires **when you release**, not while you are holding.
- If a double press is set, the short press waits **0.35 s** to see whether a second one comes. Set the double press to “No action” to make the short press immediate.
- Both durations are set at the bottom of the page: long press from **500 to 5000 ms**, very long from **3000 to 30000 ms**.

<a name="ch6"></a>

## 6 · Choose the actions

![One list per gesture](img/bouton/en/05_reglages.png)

![The available actions](img/bouton/en/06_actions.png)

| Action | What it does |
|---|---|
| No action | the gesture is ignored |
| Next GIF | moves to the next GIF of the playlist |
| Pause / resume | freezes the display on “PAUSE”; the same gesture resumes |
| Widgets sequence now | starts your widgets right away, without waiting for their turn |
| Clock only now (forced) | shows the clock, even if it is disabled |
| Brightness (cycle 25-100 %) | 25, 50, 75, 100 % then starts over; the setting is **kept** |
| Screen off / on | blacks out the screen without stopping anything; **not kept** after a reboot |
| Info screen (IP, version, Wi-Fi) | IP address and uptime; on ESP32, also the version, Wi-Fi signal and free memory, on two screens that a press closes |
| Show config URL | writes the address of its web page on the DMD |
| Resume DMD | leaves the pause or the configuration screen |
| Wi-Fi / Recalbox diagnostics | shows the signal and the link with Recalbox; another press leaves it |

**If your Recalbox drives the screen itself** (native mode), only brightness, screen off, info screen, config URL, diagnostics and maintenance work.

<a name="ch7"></a>

## 7 · Maintenance actions (very long press)

![The two extra actions](img/bouton/en/07_maintenance.png)

Only the very long press also offers:

- **Rescue Wi-Fi mode (AP)**: the DMD creates its own Wi-Fi network, so you can reconfigure it when it no longer joins yours.
- **Reboot**.

As a safeguard, a reboot requested by the button **less than 5 minutes after power-on** cannot loop: on ESP32, the button is ignored at the next start; on the Raspberry Pi, these two actions are ignored for the first 5 minutes.

<a name="ch8"></a>

## 8 · The ESP32 BOOT button

![The BOOT button on the board](img/bouton/en/08_boot.png)

The ESP32 board already has a **BOOT** button. A **short press** (less than one second) starts the **Wi-Fi / Recalbox diagnostics**, even if Enabled is not ticked. The Raspberry Pi has none: assign the diagnostics action to a gesture of the GPIO 21 button.

<a name="ch9"></a>

## 9 · It does not work?

### No press does anything

1. Is **Enabled** ticked, and did you **save**?
2. Did you click **Resume DMD**?
3. Does the chosen pin match your wiring?
4. The button must be **released for at least one second** after power-on before it is taken into account.
5. Check both wires, and that the button really is *normally open*.

### The button worked, then stopped responding

If it stays pressed far longer than a very long press (stuck button, wire touching ground), it is set aside. Free it: it comes back after one second at rest.

### The DMD reacts by itself or reboots for no reason

This is usually a pin with no button, or a loose wire. If no button is wired, **untick Enabled**.

### A double press is read as two short presses

Press faster: the second press must come less than 0.35 s after the first.
