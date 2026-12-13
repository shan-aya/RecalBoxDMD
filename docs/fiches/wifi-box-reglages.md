# 39. 📡 Router Wi-Fi settings: what the DMD supports, options to turn off

**🇬🇧 English** · [🇫🇷 Français](wifi-box-reglages.fr.md) · [🇪🇸 Español](wifi-box-reglages.es.md)

> The DMD (ESP32) is a small device: **a single antenna, 2.4 GHz Wi-Fi only, 802.11 b/g/n**. In most cases the router's default settings are fine. Use this sheet if the **DMD web page loads badly although signal and ping are good**. The advanced options below are **leads to try one at a time**, not confirmed causes.

## What the DMD accepts

• **2.4 GHz band only** (no 5 GHz, no Wi-Fi 6).  
• **Accepted security: WPA2-PSK (AES)**. A **mixed WPA2/WPA3** network works (the DMD connects in WPA2). **WPA3 only**: not tested.  
• **Refused**: open network, WEP, WPA (TKIP) only, WPA2-Enterprise, captive portal.  
• The DMD picks the access point with the **best signal** among those carrying its network name.

## Basic router settings (2.4 GHz band)

• **Separate 2.4 GHz and 5 GHz** (two network names) and connect the DMD to the 2.4 GHz one.  
• **Channel width: 20 MHz** (not 40 MHz).  
• **A fixed, uncrowded channel** (1, 6 and 11 are the non-overlapping ones; another clean channel is fine too). Avoid a secondary channel.  
• **802.11n enabled**; turn off Wi-Fi 6 on 2.4 GHz if the router offers it.  
• If in doubt about security: **WPA2 (AES) only**.  
• No **client isolation**; if you filter by MAC address, allow the DMD.  
• Give it a **fixed IP** (see the Wi-Fi sheet).

## Advanced options to turn off, one at a time

Where to find them on a **Freebox**: *Freebox settings → Wi-Fi → 2.4 GHz card → Edit → advanced settings*. On another router, look for these names in the advanced Wi-Fi configuration.  
**Only try this if the web page loads badly**: the DMD works fine with default values in most setups.  
① **shortgi20 / shortgi40** (short guard interval): **uncheck**. It is the main lead, still being verified.  
② **tx_stbc / rx_stbc** (multi-antenna coding): uncheck or set to 0 if ① changed nothing.  
③ **greenfield, ldpc**: keep them **unchecked**.  
④ **smps, delayed_ba, psmp, lsig_txop_prot, max_amsdu_7935**: no need to touch (no effect expected on a single-antenna device).

## How to test without getting lost

1. **One setting at a time**, then **restart the DMD** so it reconnects.  
2. **A single tab**: type `http://` + the DMD IP + `/config/widgets`.  
3. **Load 20 times** (waiting each time) and note **how many display on the first try**. Compare before/after.  
4. If nothing changes, **put the original value back** and move to the next.  
5. **Tell us the result** in the support channel: that is how these leads get confirmed or not.

## Frequently asked questions

**Ping and signal are good but the web page stays blue or spins forever**

Ping only uses tiny packets; a web page needs many more. Use one tab, do not refresh in bursts (see the slow web page sheet), then try this sheet's options one by one, starting with **shortgi**. To find out whether the DMD or the router is the cause, try the DMD's **recovery access point** (next question).

**How to test without the router (recovery access point)?**

The DMD can create its own Wi-Fi **`RecalBox-DMD-Config`** for 3 minutes. On **Recalbox 10**, run the manual script **WiFi Recovery DMD**. On Recalbox 9 (no scripts menu), send the command from the PC: in PowerShell, `$u = New-Object System.Net.Sockets.UdpClient; $b=[Text.Encoding]::ASCII.GetBytes("CMD=wifi_recovery"); $u.Send($b,$b.Length,"DMD_IP",5005)`. Connect a phone to that Wi-Fi and open `http://192.168.4.1/config/widgets`. The DMD returns to your Wi-Fi by itself after 3 minutes. If pages load fine here but not through the router, the problem is the router's settings or Wi-Fi.

**Which Wi-Fi channel should I pick?**

A **fixed, uncrowded** channel: 1, 6 or 11 are the standards, but another clean channel is fine too (for example 9 if it is the least crowded at your place). In the tests done so far, **changing channel did not fix** a page that loaded badly.

---

*This sheet is also available on the project's Discord server: type `/fiche`.*
