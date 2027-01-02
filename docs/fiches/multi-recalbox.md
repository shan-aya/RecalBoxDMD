# 26. 🔀 Several Recalbox, several DMDs

**🇬🇧 English** · [🇫🇷 Français](multi-recalbox.fr.md) · [🇪🇸 Español](multi-recalbox.es.md)

> A single DMD can know **up to 4 Recalbox** and switch by itself to the one that answers; several DMDs can follow the **same** Recalbox, for example an ESP32 and a Raspberry Pi at the same time. Everything is set on the **Wi-Fi** web page, **MQTT/UDP** block.

▶️ **Watch the video**: <https://youtu.be/iW8qF9vjtqo?t=122>

*Screenshots use the **stable** version. The addresses are dummy values.*

## 1 · Several Recalbox, a single DMD

![The MQTT/UDP block with two Recalbox](img/multi-recalbox/en/multi_bloc_mqtt.png)

1. DMD web page → **Wi-Fi** → **MQTT/UDP** block.
2. **Recalbox IP**: type the addresses, **separated by commas** (the DMD also accepts a semicolon or a space). **4 addresses at most**; duplicates are ignored. In the file, it is the `recalbox_ips=` line of `config.ini`.
3. **Target Recalbox**: choose the behaviour (see below).
4. **Save**.

### The two ways to choose

| Target Recalbox | Behaviour |
|---|---|
| **Automatic (first reachable)** | The DMD stays on the **active** Recalbox. If it stops answering (silence confirmed over **two checks in a row**, i.e. a few tens of seconds), it **probes the other** addresses in the list and **switches by itself** to the first one that answers. No restart or reconfiguration. |
| **1, 2, 3 or 4** | The DMD follows **only** the matching Recalbox (number in the order of the list). **No automatic switch**: if it turns off, the DMD goes back to its playlist. |

Under the list, "**Active Recalbox: …**" shows the address currently followed.

Only the **active** Recalbox drives the DMD: packets from the other listed Recalbox are **ignored**, so two consoles are never mixed. Switching rewrites nothing on the SD card (no risk of a truncated file on a power cut).

The toolkit (Modes 1 and 9) also accepts several addresses.

## 2 · Several DMDs, one Recalbox

Each DMD that announces itself to a Recalbox is fed by it (marquee, scores, achievements, widgets). An **ESP32 and a Raspberry Pi** can therefore show the same Recalbox at the same time, even with a single address.

The choice stays in the web page of **each** DMD: with 2 Recalbox and 2 DMDs, each follows its own (set "Recalbox IP" or "Target Recalbox" on each DMD). A DMD that has been silent for **2 minutes** is no longer fed.

This requires Recalbox scripts of version 10 or later (**Mode 9**).

## 3 · What it changes elsewhere

- **Scripts**: install **Mode 9** on **each** Recalbox (the toolkit accepts several addresses).
- **Pinball mode**: each Recalbox's `dmd_vpx_config` script sets the IP of the DMD that answers it.
- **Diagnostic page**: measures the link with the active Recalbox ("Recalbox tested" field).

## 4 · It doesn't work?

### Do I have to do anything when a Recalbox turns off?
No, in **Automatic** mode: the DMD switches by itself to another listed Recalbox, or goes back to its playlist. With a **forced** target (1 to 4), it goes back to its playlist.

### The DMD does not switch to the second Recalbox
Check: **Target Recalbox = Automatic**; the second address is really in the list; the second Recalbox is on and its **Mode 9** scripts are installed (without them, it does not answer the DMD's check).

### My DMD shows the other Recalbox
A forced target was left set, or the first Recalbox is off: in Automatic, it follows the one that answers. Set "Target Recalbox" to the right number.

### Do the scripts have to be installed on each Recalbox?
Yes: run **Mode 9** for each one.

→ To go further: the "Wi-Fi page" and "Diagnostic page" guides.
