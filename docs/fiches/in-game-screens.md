# 23. 🏆 In-game screens: hi-score, game info, achievements, RB Challenge

**🇬🇧 English** · [🇫🇷 Français](in-game-screens.fr.md) · [🇪🇸 Español](in-game-screens.es.md)

> While a game runs, the DMD alternates the marquee with up to **four screens**: **Hi-Score**, **Game info**, **RetroAchievements** and **RB Challenge**. They are **non-blocking** and return to the marquee by themselves. Install the scripts (Mode 9), then pick the screens you want on the **Display** web page.

## Choose what shows

DMD web page → **Display** → **Hi-score / Info / RetroAchievements**: tick **Hi-score**, **Game info**, **Description** and **RetroAchievements**.  
Hi-score and info can also show **while browsing** the lists (**Browsing** column), after a short pause. Sliders set how often they repeat.

## 🏆 Hi-Score (MAME / FBNeo)

![🏆 Hi-Score (MAME / FBNeo)](img/ecrans-en-jeu/en/01_hiscore.png)

The DMD reads **the emulator's own score file** (`.hi`) through a community manifest converted from **hi2txt-xml** (4,087 games). No memory reading, no per-game recipe.  
**If a game is not covered, or its file is missing, nothing is shown: never a wrong score.**

## ℹ️ Game info

![ℹ️ Game info](img/ecrans-en-jeu/en/02_infos.png)

Description, genre, developer and year, taken from your **`gamelist.xml`** (so from the scrape).

## 🎖️ RetroAchievements

![🎖️ RetroAchievements](img/ecrans-en-jeu/en/03_achievement.png)

Shows up as soon as an **achievement is unlocked**. The **RetroAchievements alerts** option is set on the DMD web page → **Settings**.

## 📅 RB Challenge

![📅 RB Challenge](img/ecrans-en-jeu/en/04_challenge.png)

The **official monthly Recalbox Challenge ranking**, read from your Recalbox share. The Recalbox **challenge** widget also shows the top 3, your rank and your GG (see the Widgets sheet).

## Frequently asked questions

**I get no hi-score screen for my game**

The game may not be covered by the manifest, or its `.hi` file does not exist yet (it is only written after a game). Also check the **Mode 9** scripts are installed and up to date.

**Does it work in idle or demo?**

No: these screens only show while a game is really running, never in idle or playlist.

---

*This sheet is also available on the project's Discord server: type `/fiche`.*
