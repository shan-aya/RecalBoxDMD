# 17. 🕹️ System logos: Recalbox theme, real logos, text cards

**🇬🇧 English** · [🇫🇷 Français](system-logos.fr.md) · [🇪🇸 Español](system-logos.es.md)

> When you browse your games, the DMD shows a logo. Where does it come from, and how do you change it? Three sources: the **active Recalbox theme**, the **real console logos**, and a **text card** when a game has no image.

## The Recalbox theme, followed live

![The Recalbox theme, followed live](img/logos-systemes/en/01_themes.png)

The DMD shows the **logos of your Recalbox's active theme**, in your Recalbox's **language and region**; if you change them it follows within seconds (firmware ≥ 2.38, up-to-date Mode 9 scripts). Setting: **Display** web page → **Recalbox theme** → *Follow the Recalbox theme* (unticked: default logos). Sending and updating themes: see the **Themes** sheet.

## The real console logos (Mode 20)

![The real console logos (Mode 20)](img/logos-systemes/en/02_reels.png)

Instead of theme-drawn logos, the DMD can show the **real brand logos**: **137 systems**, with **USA / Europe / Japan** variants picked from the **region set in your Recalbox**.  
**1.** Toolkit → **Mode 20** (or tick it in Mode 1 / 13): downloads the `logos-reels` folder. On a **Raspberry Pi** it is sent straight over Wi-Fi.  
**2.** DMD web page → **Display** → *Real console logos*: **All themes** or **Only ticked themes**.  
Logos missing from the set (genres, favourites…) keep the theme's.

## A game with no image

The DMD shows a **text card** with the game name (**Mode 18** regenerates only those), otherwise a **fallback image** (see the Fallback image sheet).

## Frequently asked questions

**The DMD shows cover art instead of the logo**

Wrong **scrape profile**: pick the right Recalbox version in the toolkit and scrape again (logo type **CLEAR** on Recalbox 10/11). **Mode 8** lists what really exists.

**The logo is in the wrong language or region**

The DMD follows **your Recalbox's**: change them in Recalbox and it follows by itself. If nothing moves, run **Mode 9** again (`dmd_udp_resync` script).

---

*This sheet is also available on the project's Discord server: type `/fiche`.*
