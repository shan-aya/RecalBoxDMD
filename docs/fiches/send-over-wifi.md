# 28. 📡 Sending content to the DMD over Wi-Fi, without removing the SD card

**🇬🇧 English** · [🇫🇷 Français](send-over-wifi.fr.md) · [🇪🇸 Español](send-over-wifi.es.md)

> Many things can go **over Wi-Fi** from the toolkit: GIFs, fallback image, boot animations, logos, firmware update. Handy when the DMD is mounted in its case.

## What can go over Wi-Fi

![What can go over Wi-Fi](img/envoi-wifi/en/01_playlist.png)

• **GIFs** (Raspberry Pi): toolkit → **Playlist** tab → **Send to Pi (Wi-Fi)…** sends your GIF folders without removing the card. For the ESP32, the **Media** web page sends a few GIFs one by one.  
• **Fallback image**: **Mode 10** (ESP32 and Pi).  
• **Boot animations**: **Mode 19** (ESP32 and Pi), checked by size and hash.  
• **Real logos**: **Mode 20** sends them straight to a **Pi** (daemon 3.74+).  
• **Recalbox themes** (Themes page): on a Pi they go over Wi-Fi.  
• **Seasonal playlists**: savable to the SD or sent to the DMD over Wi-Fi.

## Updating the firmware without a cable

**ESP32**: toolkit → **Mode 14** (or the **Update** button on the **Settings** web page). The DMD downloads the new version from GitHub (~2 minutes, screen off for a while, several restarts: **do not cut the power**). Size and SHA-256 are checked; **automatic rollback** to the old version if the new one does not start. After an update, run **Mode 9** again if new scripts are announced.  
**Raspberry Pi**: **Settings** web page → **Update now** (~1 minute), or **Mode 17**.

## Frequently asked questions

**What is the difference with copying to the SD card?**

None on the result: Wi-Fi just saves removing the card. For a very large volume (a pack of thousands of GIFs), the card stays faster.

**The sending does not find my DMD**

Check the DMD is on, on the same network as the PC, and that the toolkit **Target** (ESP32 or Pi) is right. See the Wi-Fi sheet.

---

*This sheet is also available on the project's Discord server: type `/fiche`.*
