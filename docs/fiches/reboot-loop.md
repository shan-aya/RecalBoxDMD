# 41. 🔄 The DMD restarts in a loop or by itself

**🇬🇧 English** · [🇫🇷 Français](reboot-loop.fr.md) · [🇪🇸 Español](reboot-loop.es.md)

> A restart has a **cause**, and the log tells it: voltage drop (brownout), firmware freeze, or a normal software restart. Capture a log **from startup**, then read the cause with the table below or with `/diag`.

▶️ **Watch the video**: <https://youtu.be/dUsHbUhF978?t=122>

## 1 · Reading the cause

![The restart causes](img/reboots-boucle/en/01_causes.png)

In the log, the `rst:0x… (CAUSE)` line gives the reason for the last startup. The causes `/diag` recognises:

- 🔴 **BROWNOUT_RESET** (and **RTCWDT_BROWN_OUT_RESET**): the supply voltage dropped. Solid 5 V power supply (enough amps), short thick cables: see the guide “Nothing displays”.
- 🔴 **TASK_WDT**, **INT_WDT**, **TG0WDT_SYS_RESET**, **TG1WDT_SYS_RESET**, **RTCWDT_RTC_RESET**, **RTCWDT_SYS_RESET**: the firmware **froze** (watchdog). Attach the **full** log to a post: it contains an **ELF SHA** the developer uses to find the faulty line.
- 🔴 **PANIC_RESET**: crash (panic), then automatic restart. Same advice.
- 🟠 **SW_CPU_RESET ×4 or more** in the same log: something keeps restarting the DMD in a loop. And a **SW_CPU_RESET right after a crash** is rated 🔴.
- 🟢 **POWERON_RESET** (power-on, normal after unplugging), **DEEPSLEEP_RESET**, and an **isolated SW_CPU_RESET** or **SW_RESET** (saving settings, OTA update, button) are **normal**.

## 2 · Capturing the log from startup

1. Toolkit → **Diagnostics** tab → **Source: USB (serial)** → choose the **port** → **Connect** (115200 baud). Connecting does **not** restart the board.
2. Click **Reboot the board**: the capture shows the startup banner (firmware version and reset cause). With another serial monitor, opening the port often restarts the DMD by itself.
3. Reproduce the problem (let it run until the next restart), then **Export (.zip)**.
4. In the zip, **`serial_log.txt`** is the full log: send it with `/diag` (guide “Using /diag”).

> For a DMD that **restarts in a loop**, let the capture run long enough to contain several restarts: `/diag` counts the causes.

## 3 · The other culprits

- **Low memory** (big playlist, many active widgets): `/diag` flags “Low margin” or “Critical”. Reduce the number of widgets or very heavy GIFs, or restart the DMD.
- **GPIO 21 button**: actions set with no button connected can cause **phantom presses** (guide “Physical button”).
- **Faulty microSD card**: reinsert it, try another (guide “Nothing displays”).
- **PC USB power**: on some ports, the DMD at **full brightness** freezes or loses its Wi-Fi although it works fine at reduced brightness.

## 4 · A single restart after a setting?

It is not serious: saving some settings, an OTA update or the button restart the DMD on purpose (isolated **SW_CPU_RESET**).
