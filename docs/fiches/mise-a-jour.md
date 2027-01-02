# 29. ⬆️ Updating the DMD firmware (no cable)

**🇬🇧 English** · [🇫🇷 Français](mise-a-jour.fr.md) · [🇪🇸 Español](mise-a-jour.es.md)

> The USB cable is only for the **first** flash (and as a last resort). After that, the DMD updates **by itself over Wi-Fi**: it downloads the new version from GitHub on its own. You can start it from the **DMD web page** or from the **PC toolkit**. In every case: **never cut the power** during the operation.

▶️ **Watch the video**: <https://youtu.be/hFFyOSV0ZAo?t=48>

*Screenshots taken with toolkit **253130 (stable)** and a real ESP32 DMD on stable firmware 4.45.*

## 1 · What the update does

1. The DMD asks GitHub and finds the latest version **of its channel** (stable or alpha).
2. It **downloads** it, then checks its **size** and its **SHA-256 fingerprint**.
3. It installs it in a **second slot** of its memory and restarts on it.
4. **If the new version does not start, it automatically goes back to the old one.**

Your settings and the microSD card's content are kept. The update takes about **2 minutes**: the **screen goes dark for a while** and the DMD **restarts several times**. This is normal.

## 2 · From the DMD web page

DMD web page → **Settings**. Under the title, the “**Firmware vX.XX**” line gives the installed version. When a newer version is available **in your channel**, a “**⬆ New version available**” block appears with **Update now (Wi-Fi)**. During the update, the page shows “DMD SCREEN OFF – DO NOT UNPLUG”, then “Updated to vX” and reloads. If it fails, the page shows “Update failed” and **the DMD keeps its old firmware**. If the DMD does not answer **after 6 minutes**, the page asks you to check the power and the Wi-Fi.

The **Firmware channel** block, on the same page, lets you switch from **stable** to **alpha** and back (the DMD then downloads the other channel's firmware, which may be an **older** version). Everything is detailed in the guide “The DMD Settings page”.

![The Firmware channel block](img/reglages-dmd/en/reglages_bloc_canal.png)

## 3 · From the toolkit: Mode 14 (ESP32)

In the toolkit: **Advanced** tab → card **14 · DMD firmware (Wi-Fi)**. The page describes the tool and its steps:

![Mode 14 in the toolkit](img/mise-a-jour/en/mise-a-jour_mode14_page.png)

1. The DMD must be **on** and on the **same network** as the PC.
2. Click the big green button: the window **looks for the DMD** on the network and **compares its version with the latest published one**.
3. If a new version exists, **Update now** becomes active (about 2 minutes, screen dark for a while).

Mode 14 is a **standalone action**: no ROMs folder, no pipeline. It only concerns the **ESP32** (with the Raspberry Pi target, the card disappears from the home page and the toolkit help lists it as greyed out).

### What the window can answer

Here is the result obtained with a DMD that is already up to date: the **Update now** button stays **greyed out**.

![Mode 14 result: DMD up to date](img/mise-a-jour/en/mise-a-jour_mode14_resultat.png)

| Message | What it means | What to do |
|---|---|---|
| “Looking for the DMD on the network and for the latest published version…” | Check in progress. | Wait. |
| “DMD not found on the network.” | The toolkit cannot find the DMD. | Check that it is on and on the same network, then run again. If needed, enter its address in **Settings → DMD address (IP or name)**. |
| “DMD … found (firmware …), but the latest published version cannot be reached (PC offline?)” | The PC cannot reach GitHub. | Check the **PC's** Internet connection. |
| “No newer version is published (latest: …): nothing to do.” | The DMD is up to date. | Nothing. |
| “Version … is published. The update takes about 2 minutes…” | An update is available. | **Update now**. |
| “This DMD's channel (stable / alpha) differs from this toolkit's: Wi-Fi update is disabled.” | A **stable** toolkit facing an **alpha** DMD (or the reverse). | Use the toolkit **of the DMD's channel**, or change channel from the DMD's Settings page. |
| “This version cannot update over Wi-Fi (its flash has no update slot)” | Firmware **2.43 or older**. | **One** USB reinstall with the **Web Installer** (**Open the Web Installer** button); after that, no more cable. |
| “The DMD … did not accept the request” | It does not answer, or its firmware is too old. | Check its power and Wi-Fi, then run again. |

### During the update

The window shows “Update in progress…” with the elapsed time, and a **“DMD SCREEN OFF — DO NOT UNPLUG”** alert. At the end, it announces “Update complete: the DMD now runs firmware …”. If it gets no answer **after 6 minutes**, it asks you to check the power and the Wi-Fi. On failure: “The DMD kept its previous firmware”.

## 4 · Raspberry Pi

Mode 14 is **greyed out** with the Raspberry Pi target. For a Pi:

- **Web page** → **Settings**: the previous version of this guide described the same “New version available” block as for the ESP32 (about 1 minute); **I have not re-checked it on a Pi**.
- **Toolkit Mode 17** (“Install on the Pi”): installs or updates the DMD software on a Pi that is **already running**, over SSH, and copies the DMD card's content. The Pi's configuration is never overwritten.

## 5 · After the update

- Your settings and the microSD card are kept.
- If the web page or the toolkit announces **new Recalbox scripts**, run **Mode 9** of the Advanced tab again (or Mode 1), then **restart the Recalbox**: scripts are only picked up at startup.
- A **⚠ badge** next to the toolkit's target indicator flags outdated firmware, scripts or toolkit; one click gives the details and the solution.

## 6 · Something not working?

### The update fails

Check the **DMD's Wi-Fi** and its **Internet access** (it is the one that downloads). The DMD **keeps its old firmware**: there is nothing to repair. Try again; as a last resort, reflash over **USB** with the Web Installer.

### Mode 14 is greyed out, or mentions a channel

Your toolkit and your DMD are not on the same channel (stable/alpha), or the target is Raspberry Pi. Get the toolkit of the DMD's channel (guide “Stable or alpha channel”).

### The DMD does not answer after the update

Wait **6 minutes** without unplugging anything: it restarts several times. Beyond that, check the power and the Wi-Fi.

### In native Recalbox mode, the update fails (firmware 3.84 or older)

Untick native mode on the Settings page, update, then tick it again. As a last resort, reflash over USB.

→ To go further: guides “Settings page”, “Stable or alpha channel”, “The Advanced tab”, “Send everything over Wi-Fi”.
