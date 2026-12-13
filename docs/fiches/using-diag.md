# 41. 🩺 Using /diag: getting a log analysed

**🇬🇧 English** · [🇫🇷 Français](using-diag.fr.md) · [🇪🇸 Español](using-diag.es.md)

> Type `/diag` and attach your serial log: the bot **analyses it right away** and sorts what it finds (🔴 serious, 🟠 to watch, 🟢 normal). Nothing is **stored**: the file is read in memory then forgotten, and IP/MAC addresses are never copied.

## Run an analysis

**1.** Capture a log: toolkit → **Diagnostics** tab → **USB (serial)** → **Connect**, then **Restart the board** to see the version and the last reset cause (or a serial monitor at **115200 baud**).  
**2.** Reproduce the problem, then the **TXT** button → **Copy** and save it as `.txt` (8 MB max).  
**3.** On Discord: `/diag` + the file. Then attach the same file to your support post.

## What /diag looks at

• **Firmware version** compared with the latest published.  
• **Crashes** (Guru Meditation, watchdog…) with the ELF SHA.  
• **Cause of each restart** (brownout, watchdog, software…).  
• **Memory**: lowest free and largest block (indicative thresholds).  
• **Wi-Fi**: disconnect reasons (wrong password, network not found, signal lost) and weak signal (≤ −78 dBm).  
• **OTA update**: the server's HTTP answer.  
• **SD card**: absent or unreadable messages.

## The on-panel diagnostic

![The on-panel diagnostic](img/diag-log/en/01_panel.png)

Without a PC: a **short press on the ESP32 BOOT button** (or the **Diagnostic** web page) runs a diagnostic that measures the **Wi-Fi signal**, **loss**, **latency** and **jitter** to Recalbox, and shows it on 4 panel pages. On the Pi: the « diagnostic » action of the GPIO 21 button, or the **Diagnostic** page.

## Frequently asked questions

**The bot says « Nothing abnormal » but I have a problem**

The log may not have contained the moment of the problem. Capture again **until it happens**, and describe what you see and when in your post.

**Does the bot keep my log?**

No: read in memory then forgotten. Still, never post a Wi-Fi password or a token.

---

*This sheet is also available on the project's Discord server: type `/fiche`.*
