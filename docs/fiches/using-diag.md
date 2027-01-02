# 44. 🩺 Using /diag: getting a log analysed

**🇬🇧 English** · [🇫🇷 Français](using-diag.fr.md) · [🇪🇸 Español](using-diag.es.md)

> Type `/diag` and attach your **serial log**: the bot **analyses it right away** and sorts what it finds: 🔴 serious, 🟠 to watch, 🟢 normal, ℹ️ information. Nothing is **stored**: the file is read in memory then forgotten, and IP and MAC addresses are never copied into the answer.

▶️ **Watch the video**: <https://youtu.be/dUsHbUhF978?t=141>

## 1 · Running an analysis

1. Capture the log (guide “Capturing the DMD log”): toolkit → **Diagnostics** → **USB (serial)** → **Connect**, then **Reboot the board** if the problem happens at startup.
2. Reproduce the problem, then **Export (.zip)** and open the zip: the file to send is **`serial_log.txt`** (the **full log**). The TXT and Copy buttons give the *report*, not this log.
3. On Discord: `/diag` + this file (**8 MB at most**). By default the answer is **visible only to you**; the **public** option makes it visible to everyone, for example in a support post.
4. Then attach the same file to your support post.

## 2 · What /diag looks at and how it says it

| What it looks for | Result |
|---|---|
| **Firmware version** (startup banner) | 🟢 if up to date, 🟠 if a newer version is published (“update first”). **Without a banner** (capture started after startup): it asks you to restart the DMD during the capture. |
| **Crash** (Guru Meditation, abort, Backtrace, task watchdog, corrupted memory…) | 🔴 with the **ELF SHA** (the firmware's fingerprint the developer uses to find the faulty line): attach the **full** log. |
| **Cause of each restart** (`rst:0x… (CAUSE)`) | See the guide “The DMD restarts in a loop”. |
| **Memory** | 🟢 correct; 🟠 **Low margin** if the free minimum drops below 40 KB or the largest block below 20 KB; 🔴 **Critical** below 25 KB free or a 12 KB block: crashes likely (big playlist, too many widgets?). |
| **Wi-Fi**: disconnections | The most frequent reason is translated: wrong password or weak signal (15, 202, 204), network not found (201), loss of the router's signal (200), router closing the link (8, normal if the router restarts). |
| **Wi-Fi**: signal | 🟠 if the signal drops to **−78 dBm or less**: bring the DMD or the router closer. |
| **OTA update** | 🔴 if the server answers anything other than HTTP 200: check the DMD's Internet access. |
| **SD card** | 🟠 if messages report a missing or unreadable card: reinsert it or reformat it as FAT32. |
| **System error lines** `E (…)` | 🟠 with the number of lines and the first one. |

If nothing is abnormal: “Nothing abnormal in this log”. If the problem persists, describe what you see and when.

## 3 · The diagnostic on the panel

![The diagnostic on the panel](img/diag-log/en/01_panel.png)

Without a PC: a **short press on the ESP32's BOOT button** (or the **Diagnostics** web page) starts a diagnostic that measures the **Wi-Fi signal**, the **loss**, the **latency** and the **jitter** towards the Recalbox, and shows it on 4 pages of the panel. On the Pi: the GPIO 21 button's “diagnostic” action, or the **Diagnostics** page. See the guide “The Diagnostic page”.

## 4 · Frequently asked questions

### The bot says “Nothing abnormal” but I have a problem

The log may not contain the moment of the problem. Capture again **until it happens**, and describe what you see and when in your post. Also check that you sent `serial_log.txt` and not the report.

### The bot says “No boot banner”

Your capture started after startup. Click **Reboot the board** during the capture.

### Does the bot keep my log?

No: read in memory then forgotten. Never post a Wi-Fi password or a token; the toolkit masks passwords in the zip, but re-read before sending.
