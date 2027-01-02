# 30. 📡 Sending content to the DMD over Wi-Fi, without taking out the SD card

**🇬🇧 English** · [🇫🇷 Français](send-over-wifi.fr.md) · [🇪🇸 Español](send-over-wifi.es.md)

> Several toolkit tools can **send their content to the DMD over Wi-Fi**, without taking out the microSD card: fallback image, boot animations, logos, firmware update… But **not everything is possible everywhere**: it depends on the device (ESP32 or Raspberry Pi), on the **firmware or daemon version** of the DMD and, for one feature, on the **alpha channel**. This guide says, tool by tool, what goes over Wi-Fi and what it takes.

▶️ **Watch the video**: <https://youtu.be/hFFyOSV0ZAo?t=75>

*Screenshots taken with toolkit **253130 (stable)**. The versions quoted come from the toolkit's help and messages; the **target** (amber ESP32 / green Raspberry Pi indicator) must be the right one.*

## 1 · The overview table

| I want to send… | Tool | ESP32 | Raspberry Pi |
|---|---|---|---|
| The **fallback image** | Mode 10 | ✅ firmware 3.95 or later | ✅ daemon 3.69 or later |
| The **boot animations** | Mode 19 | ✅ firmware 3.62 or later (holiday ones: 3.67) | ✅ daemon 3.62 or later |
| The **real console logos** | Mode 20 | ❌ copy to the card | ✅ daemon 3.74 or later |
| The **text cards** (games without an image) | Mode 18 | ❌ copy to the card | ✅ daemon 3.75 or later |
| The **default images** (`_defaults`) | Mode 2 | ❌ copy to the card | ✅ direct send |
| The **600-GIF pack** | Mode 11 | ❌ copy to the card | ✅ direct send |
| The **quote themes** | Mode 15 | ✅ one theme at a time, with verification | ✅ |
| The DMD **firmware** | Mode 14 / web page | ✅ firmware 2.44 or later | via **Mode 17** (see § 5) |
| The **seasonal periods** | Playlist → *Seasonal playlists* | ✅ | ✅ |
| **GIFs** (playlist) | Playlist / *Media* web page | *Media* web page (a few GIFs) | ⚠️ **alpha only** (see § 3) |

In every case, **the result is the same** as through the card: Wi-Fi just saves you from taking it out of the DMD. For a very large volume (a pack of thousands of GIFs), the microSD card remains faster.

## 2 · The Advanced tab tools

Each one is launched from the **Advanced** tab (guide “The Advanced tab”), in the tool's page:

![Mode 10: fallback image, with Wi-Fi sending](img/onglet-avance/en/avance_mode10.png)

- **Mode 10 · fallback image**: pick from the gallery (or **Import my image**), then **Send the chosen image to the DMD (Wi-Fi)**. The toolkit resizes the image to 128×32.
- **Mode 19 · boot animations**: sends the default Shan_ayA animation and the five holiday ones (Halloween, Christmas, New Year, Valentine's Day, Easter) downloaded from GitHub. **Each file is verified** (size and fingerprint); those the DMD already has are not sent again. **Restarting the DMD** lets you see the animation right away.

![Mode 19](img/onglet-avance/en/avance_mode19.png)

- **Mode 20 · real logos**: on a **reachable Pi**, the logos are sent to it directly; on an **ESP32**, the toolkit prepares the folder and you copy it to the card. They are only **displayed** if the *Real console logos* option is ticked in the DMD web page (Display page).
- **Mode 18 · text cards**: with the **Raspberry Pi** target, the regenerated cards are sent over Wi-Fi (daemon 3.75 or later), without going through its microSD card.
- **Modes 2 and 11**: with the **Raspberry Pi** target, the result is sent directly; on ESP32, it is copied to the card.
- **Mode 15 · quote themes**: in the window, choose the **destination** (SD card or DMD over Wi-Fi). On an ESP32, sending is done **one theme at a time**, with verification.

Modes 10, 14, 15, 19 and 20 are **standalone actions**: no ROMs folder and no pipeline, a single page with a green button.

## 3 · Playlist GIFs

![Playlist tab with the Raspberry Pi target: message about playlists over Wi-Fi](img/envoi-wifi/fr/envoi-wifi_playlist_pi_alpha.png)

*(This screenshot comes from the alpha toolkit and is only available in French; its message is translated below.)*

In the **Playlist** tab, for a **Raspberry Pi**, the toolkit first uses an **`RBPIDMD` card inserted** in the PC. Without a card, it looks for the Pi on the network and works **over Wi-Fi**: the list on the left then shows “Raspberry Pi … (Wi-Fi)” and building, deleting or adding a folder is written **directly** to the Pi (there is no separate “Send” button any more).

⚠️ **This Wi-Fi mode is an alpha feature.** It requires an **alpha daemon 3.92 or later**: the toolkit **probes** the Pi (route `/playlist-get`) and, if it is missing, shows in place of the player the message **“ALPHA feature — Pi found: daemon …; playlists over Wi-Fi need an ALPHA daemon 3.92 or later”** (this is what the screenshot shows with a Pi on stable 4.19). In that case, use the **`RBPIDMD` card** inserted in the PC.

For an **ESP32**, the Playlist tab works on the **card inserted** in the PC; it does not send over Wi-Fi. For just a few GIFs, the **DMD web page → Media** sends them one by one (guide “Media page”).

### Seasonal playlists

![The seasonal playlists window](img/envoi-wifi/en/envoi-wifi_saisonnieres.png)

The purple **Seasonal playlists** button opens the planning of the periods of the year (holidays or free dates). The buttons at the bottom: **+ Add a period**, **Save to microSD card**, **Send to DMD (Wi-Fi)**, **Read from DMD** (to pick up what the DMD already has) and **Close**. The DMD takes periods into account from **firmware 4.01**.

## 4 · Recalbox themes (Themes page)

The **Customize → Themes** tab works with the target's device: with a Pi, if it does not answer, the page shows “*The Raspberry Pi does not answer (?). Check that it is on and on Wi-Fi, then click Refresh.*”; with an ESP32, it reads the **microSD card inserted** in the PC and says “*No SD card of the ESP32 DMD detected*” if there is none.

## 5 · Updating the firmware without a cable

See the guide “Updating the DMD over Wi-Fi”. In short: **Mode 14** (ESP32 only) or the “Update now (Wi-Fi)” button on the web page; for a Pi, **Mode 17** installs or updates its software (over SSH). **Never cut the power** during the operation.

## 6 · Something not working?

### The sending does not find my DMD

Check that the DMD is **on**, on the **same network** as the PC, and that the toolkit's **target** (ESP32 or Pi) is the right one. If the toolkit does not find it by itself, enter its address in **Settings → DMD address (IP or name)** (guide “The toolkit settings”). See also the guide “Wi-Fi page”.

### The button is greyed out, or a message says “ALPHA feature”

Your DMD cannot do this action with its current version. The toolkit **greys out** the feature and gives the reason (minimum version, or alpha). Update the DMD (guide “Updating the DMD over Wi-Fi”) or use the microSD card.

### The sending stops or the DMD restarts

Do not cut the power. A web page that freezes during a send may come from a weak Wi-Fi signal: run the **Diagnostics** (guide “Diagnostics page”) and look at the signal and packet loss.

### My Pi is on Ethernet

Nothing to change: the toolkit finds a Pi just as well on a cable as on Wi-Fi.

→ To go further: guides “The Advanced tab”, “Playlists”, “Media page”, “Fallback image and boot animations”.
