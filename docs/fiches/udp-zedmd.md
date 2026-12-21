# 35. 🔌 Under the hood: the UDP and ZeDMD-WiFi links

**🇬🇧 English** · [🇫🇷 Français](udp-zedmd.fr.md) · [🇪🇸 Español](udp-zedmd.es.md)

> A **technical** sheet to understand (and troubleshoot) the Recalbox ↔ DMD communication. There are **two separate links**: the **RecalboxDMD scripts** (small text messages over UDP, port **5005**) and the **ZeDMD-WiFi** stream (images over UDP, port **3333**), used by **native mode** and **Visual Pinball tables**.

## Two links, two uses

![Two links, two uses](img/udp-zedmd/en/01_links.png)

**① Scripts → DMD (UDP 5005).** The scripts installed on Recalbox (Mode 9) send **text messages**: `CMD=<name> ARG=<rest>`. The DMD finds the image on its own SD card. UDP is « fire and forget »: no connection to maintain.  
**② EmulationStation / Visual Pinball → DMD (ZeDMD-WiFi).** The client first makes an HTTP **`GET /handshake`** to the DMD: the reply announces the size (128×32) and the **UDP port** to use (3333 by default). It then sends the **already rendered frames** over UDP. The DMD therefore presents itself as a wireless ZeDMD.

## The scripts' messages

![The scripts' messages](img/udp-zedmd/en/02_messages.png)

Examples: `CMD=game ARG=mame/kof98` (show that game's marquee), `CMD=system`, `CMD=ingame ARG=1`. The DMD **does not answer** those orders; instead it sends a **`PING` every 15 s** (and a hello message at startup) and the Recalbox's `dmd_udp_resync.py` daemon answers **`PONG`** and **replays the last known state**. That is what resyncs the DMD after a Wi-Fi drop or a restart.

## The ZeDMD-WiFi stream

• It is **only active if** *Pinball mode (VPX)* or *native Recalbox mode* is ticked in **Settings**; the UDP receiver only opens **at startup**: **restart** the DMD after ticking.  
• On the Recalbox side, the DMD's address is the ZeDMD option's (`dmd.zedmd.wifi`, or `ZeDMDWiFiAddr` in Visual Pinball's `.ini`): give the DMD a **fixed IP**.  
• `.local` names (mDNS) are **not resolved** on Recalbox: use the **IP address**.  
• In our tests this stream goes over **Wi-Fi**; ZeDMD over **USB** was not usable with a classic ESP32.

## Checking it works

• **Same network**: Recalbox and DMD on the same subnet; a firewall or « Wi-Fi client isolation » on the box blocks UDP.  
• **Scripts (5005)**: the **Settings** page shows the age of the Recalbox's last message; the **diagnostic** (short BOOT press, or the Diagnostic page) measures PING/PONG loss and latency.  
• **ZeDMD (3333)**: `vpinball.log` must contain `ZeDMD WiFi enabled, connected to <IP>`; from a PC, `http://<DMD IP>/handshake` must answer.  
• Serial log (USB): toolkit → **Diagnostics** → **USB (serial)**.

## Frequently asked questions

**Can both links be used at once?**

Yes: the scripts (5005) stay useful next to the ZeDMD stream (3333). In **native mode**, the scripts' display commands are **ignored** so only EmulationStation drives the screen; the scripts still serve alerts and resync.

**Can the ports be changed?**

The scripts' port (**5005**) is fixed: it must stay identical in the firmware and in the scripts. For ZeDMD, the port actually used is the one **announced by the DMD** in the `/handshake` reply (3333 by default).

---

*This sheet is also available on the project's Discord server: type `/fiche`.*
