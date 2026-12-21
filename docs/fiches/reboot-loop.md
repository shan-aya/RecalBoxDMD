# 41. 🔄 The DMD restarts in a loop or by itself

**🇬🇧 English** · [🇫🇷 Français](reboot-loop.fr.md) · [🇪🇸 Español](reboot-loop.es.md)

> A restart has a **cause**, and the log says which: brownout (power), firmware freeze, or a normal software restart. Capture a log **from boot**, then read the cause with the table below or with `/diag`.

## Read the cause

![Read the cause](img/reboots-boucle/en/01_causes.png)

In the log, the `rst:0x… (CAUSE)` line gives the reason for the last boot:  
🔴 **BROWNOUT**: the voltage dropped → power, see the « Nothing displays » sheet.  
🔴 **TASK_WDT / INT_WDT / PANIC**: the firmware froze or crashed → attach the **whole log** to a post (it contains an **ELF SHA** the developer uses to find the faulty line).  
🟠 **SW_CPU_RESET ×4 or more**: something keeps restarting it.  
🟢 **POWERON_RESET** and a **single SW_CPU_RESET** (settings save, OTA update, button) are **normal**.

## Capture the log from boot

Toolkit → **Diagnostics** tab → **USB (serial)** → **Connect** (115200 baud), then **Restart the board**: the capture then shows the boot banner (firmware version and reset cause). With another serial monitor, opening the port often restarts the DMD by itself. Reproduce the problem, stop, save the `.txt` (**TXT** button → **Copy**), then `/diag` (« Using /diag » sheet).

## The other culprits

• **Low memory** (big playlist, many active widgets): `/diag` flags « Low margin » or « Critical ». Reduce the number of widgets or very heavy GIFs.  
• **GPIO 21 button**: actions set without a wired button can cause **phantom presses** (see the Button sheet).  
• A failing **microSD card**: reseat it, try another.

## Frequently asked questions

**A single restart after a setting, is that bad?**

No: saving some settings, an OTA update or the button restart the DMD on purpose.

---

*This sheet is also available on the project's Discord server: type `/fiche`.*
