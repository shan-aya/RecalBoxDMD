# 40. 🩺 The Diagnostic page: measuring Wi-Fi and the Recalbox link

**🇬🇧 English** · [🇫🇷 Français](page-diagnostic.fr.md) · [🇪🇸 Español](page-diagnostic.es.md)

> The **Diagnostic** page shows live the quality of the DMD's Wi-Fi and of its link with the Recalbox, one measurement per second. The same figures appear on the DMD panel. It tells you whether late logos or scores come from the **Wi-Fi**, the **Recalbox** or the **network**, and generates a **report** to attach to a support request.

▶️ **Watch the video**: <https://youtu.be/dUsHbUhF978?t=72>

*Screenshots from the **stable** version. The address and access point shown are dummy values.*

<a name="ch1"></a>

## 1 · Opening the page and what it triggers

DMD home page → **🩺 Diagnostic** button (in the menu, with Settings, Display, Playlist… Button), or the “Diagnostic” action of a physical-button gesture. On ESP32, a **short press on the BOOT button** also starts the diagnostic **on the panel**.

![Page header](img/page-diagnostic/en/diag_haut.png)

As soon as the page opens, the DMD enters **diagnostic mode**: it shows its measurements on the panel and sends them to the page (green badge “Diagnostic mode active on the DMD”). The mode **stops** when you leave the page, switch tab or close the browser; pressing the BOOT button stops it too. So keep the page **open and visible** while measuring.

<a name="ch2"></a>

## 2 · The Wi-Fi block

![The Wi-Fi block](img/page-diagnostic/en/diag_wifi.png)

| Value | Meaning |
|---|---|
| **Signal** (dBm) and **Quality** | Closer to 0 = better. ≥ −55 excellent · −55 to −67 good · −67 to −75 fair (losses possible) · −75 to −82 weak · < −82 very weak, disconnections likely. |
| **Network**, **Channel** | The network joined and its channel. On 2.4 GHz, channels 1, 6 and 11 do not overlap. A crowded channel increases losses: change the box's channel. |
| **Access point** | The address of the access point joined. |
| **DMD IP / gateway** | The addresses of the DMD and of the box. |
| **Curve** | The signal history over the last 20 measurements. |
| **Reconnections** | Number of Wi-Fi drops since startup (0 = stable). **Last disconnection**: when. |
| **Wi-Fi history** | Recent events, newest on top. Two access-point addresses alternating = the DMD hops between access points (mesh, repeater): move it closer to the right one. |

Disconnection reasons the history may show: “beacons lost” or “access point not found” (signal too weak or radio interference: speakers, power supplies, neighbours), “key exchange expired” (borderline signal).

<a name="ch3"></a>

## 3 · The Recalbox link block

![Recalbox link](img/page-diagnostic/en/diag_liaison.png)

The DMD “queries” the Recalbox once per second.

| Value | Meaning |
|---|---|
| **Recalbox tested** | The address queried (the one on the Wi-Fi page). |
| **Loss** (last 20 tests) | Share of tests with no answer. 0% healthy · 1 to 10% to watch · > 10% degraded link. |
| **Latency** min / avg / max | DMD ↔ Recalbox round trip. < 80 ms good (< 20 ms excellent, typical of a wired Recalbox) · 80 to 200 ms fair · > 200 ms bad: logos and scores arrive late. |
| **Jitter** | Latency difference from one test to the next. < 10 ms stable · 10 to 40 ms uneven · > 40 ms stutter likely (game, native mode, Pinball). |
| **Last packet received** | Should stay under 2 s; if it keeps growing, the Recalbox is no longer answering. |
| **UDP drops** | Silences longer than 15 s since the DMD started. 0 = stable; a figure that keeps rising = unstable Wi-Fi. |

<a name="ch4"></a>

## 4 · The System block and the report

![System](img/page-diagnostic/en/diag_systeme.png)

**Free memory (minimum)**: the available memory and its lowest level since startup; **Uptime**: the time since the last startup (a low number that keeps coming back = restarts, see the guide “The DMD restarts in a loop or by itself”).

![Report](img/page-diagnostic/en/diag_rapport.png)

**Report**: generates a text (measurements, history, curves) to attach to a support request. **Generate** creates it, **Copy** puts it on the clipboard, **Download** saves it as a file. Check that it contains nothing personal before posting it publicly.

<a name="ch5"></a>

## 5 · What to conclude?

![How to read these values](img/page-diagnostic/en/diag_lire.png)

The “How to read these values” block is unfolded at the bottom of the page. Typical conclusions:

- **Good signal but high losses**: the problem comes from the Recalbox or the network (box, repeater, powerline), not from the DMD's Wi-Fi.
- **Weak signal with losses**: move the DMD closer to the box, away from metal and power supplies, or change channel.
- **No answer from the Recalbox**: Recalbox off or asleep, wrong IP (Wi-Fi page), or Recalbox scripts not installed (toolkit **Mode 9**).

<a name="ch6"></a>

## 6 · The bottom buttons

![Buttons](img/page-diagnostic/en/diag_boutons.png)

- **Stop**: stops diagnostic mode (the panel goes back to its display).
- **Back**: returns to the previous page.
- **Resume DMD**: puts the DMD back in normal playback.

<a name="ch7"></a>

## 7 · Not working?

### The values stay empty
Diagnostic has not started: reload the page and wait a few seconds (one measurement per second). There is no BOOT button on a Raspberry Pi: open the page or use the button's “Diagnostic” action.

### The panel stays on the measurements
Click **Stop** or **Resume DMD**, or press BOOT once.

### Nothing answers on the Recalbox side
See § 5, then the guide “Router Wi-Fi settings: what the DMD supports, options to turn off”.

→ To go further: guides “The DMD Wi-Fi page”, “Using /diag: getting a log analysed” and “Support request from the toolkit”.
