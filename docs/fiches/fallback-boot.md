# 18. 🌟 Fallback image and boot animation

**🇬🇧 English** · [🇫🇷 Français](fallback-boot.fr.md) · [🇪🇸 Español](fallback-boot.es.md)

> Two personalisation treats, both sent by the **toolkit**: the **fallback image** (Mode 10), shown when nothing matches the game, and the **boot animation** (Mode 19), with festive versions.

<a name="ch1"></a>

## 1 · The fallback image (Mode 10)

![The default fallback image](img/secours-boot/en/secours_defaut.png)

### When is it shown?

When the DMD has **nothing** to show for a game: no game image, no text card. It is the last resort of the display chain (see the guide “System logos: Recalbox theme, real logos, text cards”). It is stored on the DMD in `systems/_defaults/default.raw565` (8,192 bytes, 128×32 image).

**Four images are provided**: Recalbox, JAMMA, RGB Dual, RGB Dual 2. You can also **import your own** (PNG or other): it is **automatically resized to 128×32**.

![Mode 10](img/secours-boot/en/mode10.png)

### Mode 10, step by step

1. Toolkit → **Advanced** → **Mode 10 · Fallback image**.
2. **Choose** one of the four images, or **Import my image**. A reset is possible.
3. Two ways to apply it:
   - **Send the chosen image to the DMD (Wi-Fi)**: it goes **without taking the SD card out**, on ESP32 (firmware 3.95 or later) and on Raspberry Pi (3.69 or later). On older firmware, the toolkit answers “not supported” without sending anything. The DMD writes a temporary file, checks it is exactly 8,192 bytes, then replaces `default.raw565`;
   - or **write to the DMD's SD card** (card in the PC).

It can also be chosen during the **installation** (Mode 1, “Fallback image” question: *No* keeps the current one). It is always replaced by your latest choice, even when the rest of the default images is not downloaded again.

![Example: the JAMMA image](img/secours-boot/en/secours_jamma.png)

<a name="ch2"></a>

## 2 · The boot animation (Mode 19)

At startup, the DMD plays the **Shan_ayA** animation, and its **festive version** during a window around each holiday:

| Holiday | Window |
|---|---|
| Halloween | 15/10 → 02/11 |
| Christmas | 10/12 → 26/12 |
| New Year | 27/12 → 03/01 |
| Valentine's Day | 07/02 → 14/02 |
| Easter | the week before Easter Sunday → the day after (computed each year) |

Outside the window, or if the holiday file is missing or invalid, the **default** animation plays. The files are `boot_<name>.raw565pack` in `gifs/_boot/` (the normal animation is called `boot_anim.raw565pack`).

### Installing them

- **Raspberry Pi**: the six files arrive with the daemon update.
- **ESP32**, or to send them again: toolkit → **Advanced** → **Mode 19** → **Send the boot animations** (the DMD must be on, on the same network). Each file is **checked** (size and fingerprint) after sending; those the DMD already has are not sent again.
- The DMD can also fetch a missing holiday file by itself during an **update**, at the earliest **21 days before** the holiday window.

<a name="ch3"></a>

## 3 · Not working?

### I want a silent start
DMD web page → **Settings** → **Silent start** (guide “The DMD Settings page”).

### The fallback image appears for all my games
The games' images are not on the card: redo **Mode 1**, or check with **Mode 8** (see the guide “System logos: Recalbox theme, real logos, text cards”).

### My custom fallback image has disappeared
A Mode 1 or Mode 2 may have put a default image back: choose it again in Mode 10.

### The holiday version does not play
Check the date (windows above) and that **Mode 19** did send the file; without it, the default animation plays.

→ To go further: guides “System logos: Recalbox theme, real logos, text cards”, “The DMD Settings page”.
