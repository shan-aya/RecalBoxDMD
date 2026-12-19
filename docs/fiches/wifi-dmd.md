# 7. 📶 Connect the DMD to Wi-Fi and find its address

**🇬🇧 English** · [🇫🇷 Français](wifi-dmd.fr.md) · [🇪🇸 Español](wifi-dmd.es.md)

> Wi-Fi is how you open the DMD web page, how it receives what the Recalbox is doing, and how it gets updated. The ESP32 only uses **2.4 GHz**. On a Raspberry Pi, Wi-Fi is chosen when the toolkit writes the card.

▶️ **Watch the video**: <https://youtu.be/jcElkeZlaO0?t=26>

<a name="ch1"></a>

## 1 · Set up Wi-Fi with the toolkit (the easiest way)

![The Wi-Fi question of the guided installation](img/wifi-dmd/en/wifi_toolkit.png)

During the guided installation, at the **DMD WiFi** question:

1. Choose your **2.4 GHz** network (**Refresh** if it does not show up).
2. Type the password.
3. Click **Verify**, then **Continue**.

The setting is written to the card: the DMD connects as soon as it first boots.

<a name="ch2"></a>

## 2 · Or through the DMD's rescue network

The DMD creates its own network, **RecalBox-DMD-Config** (no password), in these cases:

- **no network is saved**: new card, `config.ini` missing or unreadable, empty network name;
- a wrong password (or a network that cannot be found) **as long as the configuration has never been saved** from the web page;
- you ask for the **rescue Wi-Fi mode**, which lasts 3 minutes: the “DMD WiFi Recovery” script, the physical button (very long press) or a `force_ap_recovery=1` line in `config.ini`.

1. With a phone, join **RecalBox-DMD-Config**.
2. Open **http://192.168.4.1** (the DMD alternately shows the network name and this address).
3. Choose your network (or type its name), the password, then **Save & Restart**.

![The Wi-Fi setup page of the rescue network](img/wifi-dmd/en/page_secours.png)

This page offers the **WiFi network** (a list, with **Scan networks**, or type the name by hand), the **Password** (the eye shows it) and an optional **Static IP**: left empty, the DMD takes an automatic address (DHCP).

⚠️ **Wrong password: it all depends on when.**

- **First setup** (card just prepared): the DMD opens its rescue network, type the password again.
- **DMD already configured** (for example after you changed the password on your router): it does not open this network by itself and keeps trying. Redo the Wi-Fi with the toolkit, or start the rescue mode with the button or the `force_ap_recovery=1` line (the Recalbox script cannot reach a DMD that is off the network).

<a name="ch3"></a>

## 3 · Find the DMD's address

- At startup, the DMD shows **WIFI OK** followed by its address (unless **Silent boot** is ticked).
- Your router's device list also gives it.
- The toolkit finds the DMD by itself on the network.

Type this address in a browser: the DMD web page opens.

<a name="ch4"></a>

## 4 · The Wi-Fi page

![The Wi-Fi page of the web page](img/wifi-dmd/en/wifi_page.png)

- **Network** and **Password**.
- **Static IP**: address, gateway, subnet mask, DNS.
- **Recalbox IP**: one or more addresses (4 at most), separated by commas. Left empty, the field fills itself in if the Recalbox answers to the name “recalbox” on your network.
- **Target Recalbox**: “Automatic”, or the one this DMD must follow.

<a name="ch5"></a>

## 5 · Keep the same address

The Recalbox scripts find the DMD by themselves, but a stable address is still useful for the web page, the **native mode** and the **manual scripts**. **Only one** of the two methods:

- a **DHCP reservation** on your router (the simplest);
- a **static IP** in the DMD.

⚠️ Do not use both: the addresses would conflict.

<a name="ch6"></a>

## 6 · Check the link

![The Diagnostics page](img/wifi-dmd/en/diag.png)

A **short press on the ESP32's BOOT button**, or the **🩺 Diagnostics** page, measures the Wi-Fi signal, the latency and the losses with the Recalbox. A signal above −67 dBm is good; below −75 dBm, move the DMD closer to the router.

<a name="ch7"></a>

## 7 · 🥧 On a Raspberry Pi

Have an ESP32? Skip to the next part.

- Wi-Fi is entered when the toolkit prepares the card (Mode 1). The page then opens at the address the DMD shows, or at `http://rbpidmd.local/`.
- The rescue network is the same (**RecalBox-DMD-Config**, `192.168.4.1`): at first boot without a connection, or on request for 3 minutes (button, “DMD WiFi Recovery” script).
- A Pi that is already configured and loses its Wi-Fi does not open this network: it keeps retrying by itself.
- The Pi has no BOOT button: for the diagnostic, use the **Diagnostics** page or the optional button.

<a name="ch8"></a>

## 8 · It does not work?

### The DMD does not connect

1. Is the network really **2.4 GHz**?
2. Type the password again: a typo is the most common cause.
3. Try another microSD card: a worn card does not save the setting.

### The web page is slow or does not load

Use **a single tab**. Wait for the browser's error, try once more, then restart the DMD.
