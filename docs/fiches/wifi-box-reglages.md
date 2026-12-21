# 38. 📡 Router Wi-Fi settings: what the DMD supports, options to turn off

**🇬🇧 English** · [🇫🇷 Français](wifi-box-reglages.fr.md) · [🇪🇸 Español](wifi-box-reglages.es.md)

> The DMD (ESP32) is a small device: **a single antenna, 2.4 GHz Wi-Fi only, 802.11 b/g/n**. In the vast majority of cases, the router's default settings are fine. This guide is for when the **web page loads badly although the signal and ping are good**. The advanced options are **leads to try one by one**, not confirmed causes.

## 1 · What the DMD accepts

![The DMD Wi-Fi page (example values)](img/wifi-dmd/en/wifi_page.png)

- **2.4 GHz band only** (no 5 GHz, no Wi-Fi 6).
- **WPA2-PSK (AES)**. A **mixed WPA2/WPA3** network is fine (the DMD connects in WPA2). **WPA3 only**: not tested.
- **Refused**: open network, WEP, WPA (TKIP) only, WPA2-Enterprise, captive portal.
- The DMD chooses the access point with the **best signal** among those carrying its network name.

## 2 · Basic router settings (2.4 GHz)

- **Separate 2.4 GHz and 5 GHz** (two network names) and connect the DMD to the 2.4 GHz.
- **Channel width: 20 MHz** (not 40 MHz).
- **Fixed, uncrowded channel** (1, 6 or 11 do not overlap; another clean channel is fine too). Avoid a secondary channel.
- **802.11n mode on**; turn Wi-Fi 6 off on the 2.4 GHz if the router offers it.
- If in doubt: **WPA2 (AES) only**.
- No **client isolation**; if you filter by MAC address, allow the DMD.
- Give it a **fixed IP** (guide “Wi-Fi”).

## 3 · Advanced options to turn off, one by one

On a **Freebox**: *Freebox settings → Wi-Fi → 2.4 GHz card → Edit → advanced settings*. On another router, look for these names in the Wi-Fi advanced configuration. Try them **only if the web page loads badly**.

1. **shortgi20 / shortgi40** (short guard interval): **untick**. This is the main lead, still being verified.
2. **tx_stbc / rx_stbc**: untick or set to 0 if the first lead changed nothing.
3. **greenfield, ldpc**: leave them **unticked**.
4. **smps, delayed_ba, psmp, lsig_txop_prot, max_amsdu_7935**: no need to touch them.

## 4 · How to test without getting lost

1. **One setting at a time**, then **restart the DMD**.
2. **One tab only**: type `http://` + the DMD's IP + `/config/widgets`.
3. **Load it 20 times** (waiting each time) and note **how many display at the first try**. Compare before and after.
4. If nothing changes, **put the original value back** and go on to the next one.
5. **Give the result** in the support channel: this is what confirms or not these leads.

## 5 · Testing without the router: the rescue access point

The DMD can create its own Wi-Fi **`RecalBox-DMD-Config`** for **3 minutes** (duration read in firmware 4.45). Under **Recalbox 10**, run the manual script **DMD WiFi Recovery** (Main menu → Advanced settings → User scripts). Connect a phone to that Wi-Fi, then open `http://192.168.4.1/config/widgets`. The DMD returns to your Wi-Fi by itself after 3 minutes. If pages load fine here but not through the router, the problem is the router.

## 6 · Frequently asked questions

### Which Wi-Fi channel should I choose?

A **fixed, uncrowded** channel. In the tests done so far, **changing channel did not fix** a page that loaded badly.

### Ping is good but the page stays blue

Ping uses only very small packets; a web page asks for much more. One tab only, no reload bursts (guide “The web page is slow”), then the leads above one by one.
