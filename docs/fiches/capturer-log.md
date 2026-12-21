# 43. 🧾 Capturing the DMD log

**🇬🇧 English** · [🇫🇷 Français](capturer-log.fr.md) · [🇪🇸 Español](capturer-log.es.md)

> The **serial log** tells what the DMD is doing: version, cause of the last restart, Wi-Fi, SD card. It is the most useful thing for support.

## With the toolkit (ESP32 over USB)

**1.** Plug the ESP32 into the PC with a **data** cable.  
**2.** Toolkit → **Diagnostics** → **USB (serial)** → **Connect** (115200 baud).  
**3.** Click **Restart the board** to see the boot banner.  
**4.** Reproduce the problem, then the **TXT** button → **Copy** and save it in a `.txt` file.

## The full bundle for support

**Export (.zip)** gathers the report (PC, USB ports, DMD, readings), the full serial log and the readings. Passwords are masked. On a **Raspberry Pi**, use the **Wi-Fi** measurement of the same tab, then export.

## Sending it

On Discord: `/diag` + the `.txt` or `.log` file for an instant analysis, then attach it to your support post.

## Frequently asked questions

**No serial port**

Change the cable (data), install the **CP2102** or **CH340/CH341** driver, and close any program already using the port.

---

*This sheet is also available on the project's Discord server: type `/fiche`.*
