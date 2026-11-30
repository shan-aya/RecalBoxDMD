# 📶 Connecting the DMD to Wi-Fi, finding and fixing its IP

**🇬🇧 English** · [🇫🇷 Français](wifi-dmd.fr.md) · [🇪🇸 Español](wifi-dmd.es.md)

> Three ways to set up Wi-Fi: toolkit **Mode 1** (most reliable), the DMD's own **portal** on first boot, or the DMD **web page**. Then give it a **fixed IP** so the Recalbox scripts always find it.

## Setting up Wi-Fi

**① Toolkit Mode 1 (recommended)**: the Wi-Fi step scans networks, tests the password and writes it to the SD card: the DMD connects on its very first boot.  
**② The DMD's portal**: without a valid Wi-Fi it creates its own network **`RecalBox-DMD-Config`**; connect to it from a phone and enter your network.  
**③ Web page**: type the DMD's IP (shown at boot) in a browser → **Wi-Fi & Bluetooth** page: scan, password, static IP, Recalbox IP.

## The Wi-Fi & Bluetooth page

![The Wi-Fi & Bluetooth page](img/wifi-dmd/en/01_wifi.png)

Network scan and choice, password, **static IP** (gateway, mask, DNS), Bluetooth switch (useful if your pad, like the 8BitDo Pro 3, conflicts) and the **Recalbox IP** for the UDP link.

## Fixed IP: ONE method, never both

The Recalbox scripts reach the DMD by its IP: if it changes (DHCP) they silently stop. Two ways to fix it:  
• **DHCP reservation** on your router/box (the DMD's Wi-Fi MAC → fixed address): usually the simplest;  
• **Static IP** in the DMD (web page, or `wifi_static_enabled` / `wifi_static_ip` in `config.ini`).  
⚠️ Do not combine both: conflicting addresses, hard to diagnose.

## Frequently asked questions

**The DMD keeps looping on its own access point**

Skip the portal: use the **Mode 1** Wi-Fi step. Otherwise check the password (a typo is cause no. 1) and the **microSD card**: a failing card prevents saving the Wi-Fi.

**The web page is slow or does not load**

The DMD handles one connection at a time: do not hammer refresh. Wait for the browser's own error, retry **once**, then restart the DMD if needed.

**How do I check Wi-Fi and the link to Recalbox?**

A **short press on the ESP32 BOOT button** (or the **Diagnostic** web page) runs the Wi-Fi / Recalbox diagnostic.

**A short Wi-Fi drop desynchronises the display**

Nothing to do: the firmware reconnects and resyncs with Recalbox within seconds.

---

*This sheet is also available on the project's Discord server: type `/fiche`.*
