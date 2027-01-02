# 34. 📊 The anonymous DMD census

**🇬🇧 English** · [🇫🇷 Français](recensement.fr.md) · [🇪🇸 Español](recensement.es.md)

> To know how many DMDs are running and on which versions, each DMD can send a very short **anonymous signal**. This guide says exactly what is sent, when, and how to turn it off.

▶️ **Watch the video**: <https://youtu.be/hFFyOSV0ZAo?t=19>

## 1 · What is sent

Four pieces of information, nothing else:

| Field | Content |
|---|---|
| `id` | A **scrambled identifier**: the first 16 bytes of the result of a fingerprint calculation (SHA-256) made on the chip's factory MAC address. **The MAC itself never leaves the DMD** and it cannot be recovered from the identifier. |
| `p` | The platform: `esp32` or `pi`. |
| `fw` | The firmware version number (e.g. 4.45). |
| `ch` | The channel: stable or alpha. |

What is **not** sent: your name, your IP address (the server necessarily sees it when receiving, but it is not kept), the name or password of your Wi-Fi, your games, your scores, your Discord account.

## 2 · When

The DMD only connects if **one** of these conditions is true:

- the **version or channel changed** since the last successful send (after an update, for example);
- the last successful send is **more than 30 days** old.

Otherwise, **no connection is made**.

Other good-neighbour rules (ESP32):

- **Never during a game**: sending only happens during the playlist, on a logo (browsing, Recalbox screensaver) or on a black screen. Never either while the configuration page is open or during an SD card access.
- **Wi-Fi** and the **time** (fetched from the Internet) must be available. First attempt shortly after startup, then one check per hour.
- If a condition is missing, new attempt 30 seconds later; if the sending **fails** (no Internet, server unavailable), the DMD waits **24 hours** before trying again.
- The DMD remembers the last successful send (version, channel and date) in its internal memory, not on the SD card.

Present on ESP32 since stable firmware **4.32**; an older DMD sends nothing (the toolkit can then count it in its place).

> The message is sent over **plain HTTP** (no encryption) to a small service dedicated to the census. Since it contains no personal data, this choice avoids burdening the DMD, whose memory is tight.

## 3 · Turning it off

![The anon_stats line in config.ini](img/config-ini/fr/config_wifi_mqtt.png)

*(This screenshot of the `config.ini` file is in French because the file's comments are written in French by the firmware.)*

In `config.ini` on the SD card, set **`anon_stats=0`** (the line is visible at the top of the image), then restart the DMD. Nothing is sent any more, no connection is attempted. To restore it: `anon_stats=1` (default value). See the guide “config.ini” for how to edit the file properly.

There is **deliberately no button** for this on the web page: the setting can only be changed in the file.

## 4 · Is it mandatory?

No. With `anon_stats=0`, the DMD works **exactly the same**: no feature depends on it.

## 5 · And on the Pi?

This guide describes the **ESP32** DMD (firmware 4.45 code reviewed). The Pi has its own config.ini; its census **was not reviewed for this guide**: do not assume it is identical.
