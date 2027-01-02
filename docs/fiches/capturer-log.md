# 43. 🧾 Capturing the DMD log

**🇬🇧 English** · [🇫🇷 Français](capturer-log.fr.md) · [🇪🇸 Español](capturer-log.es.md)

> The **serial log** tells what the DMD is doing: version, cause of the last restart, Wi-Fi, SD card, memory. It is the most useful item for support. This guide explains how to get it **cleanly**, and above all **which file** to send.

▶️ **Watch the video**: <https://youtu.be/dUsHbUhF978?t=141>

## 1 · With the toolkit (ESP32 over USB)

![The USB monitor of the Diagnostics tab (address masked)](img/capturer-log/en/diag_usb_connecte.png)

Toolkit → **Diagnostics** tab. The **log** is the right-hand frame.

1. Plug the ESP32 into the PC with a **data** cable (not “charge only”).
2. **Source**: choose **USB (serial)**. The other choice, **Wi-Fi (events)**, does **not** give the raw log: it reconstructs events (restart, Wi-Fi disconnections, memory…) from the DMD's measurements, because neither the ESP32 nor the Pi exposes its log over the network.
3. **Port**: choose the board's (here “COM4 — Silicon Labs CP210x”). **Refresh** re-reads the list of ports. **Baud**: **115200** (default value).
4. **Connect**. The green message says “Connected to COM4 (115200 baud) — **the board is NOT rebooted**”: the log displays from now on, nothing is restarted. The button becomes **Disconnect**.
5. **Reboot the board**: use it if you want to see the **startup banner** (firmware version, cause of the last restart). This is the right moment to capture a problem that happens **at startup**.
6. Reproduce the problem. **Clear** empties the display if you need to start from zero.

### The “Hide lines containing” filter

The field contains **`WIFIPS`** by default: some lines (up to several thousand per second on some DMDs) would drown the log, so they are not kept. The counter on the right shows the number of lines discarded. You can change the keyword or empty it. In the screenshot above, the filter was also extended to hide lines containing IP addresses, so that none appears in the image.

## 2 · Getting the file to send

This is the step where people most often go wrong. The buttons at the bottom of the toolkit:

- **Show report: HTML / TXT**: opens the diagnostic **report** (PC, USB ports, DMD, measurements). It is **not** the raw log.
- **Copy (notepad)**: copies this **report** to the clipboard.
- **Export (.zip)**: writes a complete folder. **This is the one you need for support.** The zip notably contains:
  - `report.html` and `report.txt`: the report;
  - **`serial_log.txt`**: the **full serial log**;
  - `wifi_samples.csv`: the Wi-Fi measurements as a table;
  - configuration files of the DMD and of the PC's network (passwords masked).

> **For `/diag` on Discord**, open the zip and send **`serial_log.txt`**: it is the one the bot can read (it looks in it for the startup and crash lines). The report alone is not enough.

If the Recalbox version could not be read, the toolkit tells you at export: turn the Recalbox on and export again, support needs it.

## 3 · Sending it

- **Immediate analysis**: on Discord, `/diag` + `serial_log.txt` (guide “Using /diag”).
- **Asking for help**: in the Diagnostics tab, **Discord** block: type `/dmdlink` on the Discord server to get a **pairing code**, enter it, then **Support request**. The window shows **exactly what is sent** (IP addresses, MAC addresses and Wi-Fi name removed), with the zip as an attachment, and **nothing is sent without your click on Send**. The post created is **public** (title, description, versions); the detailed report is only readable by the support team (guide “Support request”).

## 4 · On a Raspberry Pi

The Pi does not expose a raw serial log over the network. Use the **Wi-Fi measurement** of the same tab (**Detect**, then **Start measuring**), then **Export (.zip)**.

## 5 · No serial port?

The list shows “No serial port (plug the ESP32 in over USB)”: change the cable (**data**), install the **CP2102** or **CH340/CH341** driver, and close any program already using the port. The “pyserial is missing” message means the serial-reading module is not installed in the Python used by the toolkit.
