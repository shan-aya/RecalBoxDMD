# 39. 📶 The DMD Wi-Fi page, field by field

**🇬🇧 English** · [🇫🇷 Français](page-wifi.fr.md) · [🇪🇸 Español](page-wifi.es.md)

> The web page's **Wi-Fi** page sets how the DMD connects to your box and **the address of the Recalbox(es)** it must follow. This guide details every field. To *connect* a new DMD, or for the rescue network, see the guide “Connecting the DMD to Wi-Fi”.

*Screenshots from the **stable** version. The addresses and password shown are dummy values: yours will differ.*

<a name="ch1"></a>

## 1 · The Wi-Fi block

![The Wi-Fi block, static IP ticked](img/page-wifi/en/wifi_bloc_wifi.png)

| Field | Role |
|---|---|
| **Enabled** | Wi-Fi on or off. Leave it **ticked**: unticked, the DMD has no network (no web page, no Recalbox). |
| **Network** | List of the **2.4 GHz** networks the DMD sees (the ESP32 only uses 2.4 GHz). The list fills after a scan of a few seconds; “Select” = no choice. |
| **Password** | The box's password. Retype it if you change network. |
| **Static IP** | Box **unticked by default**: the DMD gets its address from the box (DHCP). |
| **Fixed IP / Gateway / Mask / DNS 1 / DNS 2** | Shown when Static IP is ticked. Typically: a free address on your network, gateway = the box's address, mask `255.255.255.0`, DNS = the box. DNS 2 is optional. |

⚠️ **Do not tick Static IP** if your box already reserves a fixed address for the DMD (DHCP reservation): normal DHCP is enough. A wrong IP, gateway or mask can make the DMD **unreachable**; in that case the **Wi-Fi rescue mode** (*RecalBox-DMD-Config* network, physical button or script) lets you reconfigure it.

Choose **one** method to keep the same address: DHCP reservation **or** static IP, not both.

<a name="ch2"></a>

## 2 · The MQTT/UDP block: where the Recalbox is

![The MQTT/UDP block](img/page-wifi/en/wifi_bloc_mqtt.png)

This is how the DMD receives what the Recalbox is doing (game launched, scores, alerts).

- **Recalbox IP (one or several, comma-separated)**: your Recalbox's address, for example `192.168.1.20`. You can enter **up to 4** (several Recalboxes for one DMD). Left empty, the field fills itself if the Recalbox answers to the name “recalbox” on your network.
- **Target Recalbox**: *Automatic (first reachable)* or the number 1 to 4 of the address **this** DMD must follow. Under the list, “**Active Recalbox: …**” shows the address currently followed.

A typical case for “Target Recalbox”: two Recalboxes on the network and two DMDs, each attached to its own Recalbox (see the guide “Several Recalbox, several DMDs”).

<a name="ch3"></a>

## 3 · The buttons

![The four buttons](img/page-wifi/en/wifi_boutons.png)

- **Save**: keeps the settings. A network or IP change only applies after a **restart**.
- **Save & Restart**: the most useful here: saves, restarts, and the DMD reconnects with the new settings.
- **Restart**: restarts without saving.
- **Resume DMD**: leaves “configuration” mode (see the guide “The DMD web page”).

After a restart, wait a few seconds: the DMD shows **WIFI OK** then its address. If the address has changed (switch to static IP), reopen the page at the new address.

<a name="ch4"></a>

## 4 · Not working?

### After saving, the page no longer responds
Normal if the address changed. Look for the new one (shown by the DMD, or in the box's device list). If the DMD stays unreachable after a static IP, restart the **Wi-Fi rescue mode** and start over with DHCP.

### “Active Recalbox” stays empty or is not the right one
Check the address you entered, that the Recalbox is on and that the **Mode 9** scripts are installed; test with the **Diagnostic** page (next guide).

### My network does not appear in the list
It is 5 GHz only: enable 2.4 GHz on the box.

→ To go further: guides “Connecting the DMD to Wi-Fi”, “The Diagnostic page”, “Several Recalbox, several DMDs”.
