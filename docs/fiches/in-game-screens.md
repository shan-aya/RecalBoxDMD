# 23. 🏆 In-game screens: hi-score, info, description, achievements, game GIFs and challenge

**🇬🇧 English** · [🇫🇷 Français](in-game-screens.fr.md) · [🇪🇸 Español](in-game-screens.es.md)

> While a game is running, or while you browse your game lists, the DMD can alternate the **marquee** (the game's logo) with **panels**: **Hi-score**, **Game info**, **Description**, and, separately, **RetroAchievements** and the **Challenge**. One more option, **game GIFs**, only exists in the **ALPHA** firmware for now. Everything is set on the DMD's **Display** page. This guide goes through each setting.

▶️ **Watch the video**: <https://youtu.be/iW8qF9vjtqo?t=25>

## 1 · Before you start

- The Recalbox scripts must be installed **and up to date** (**Mode 9** of the PC tool, see the "Recalbox scripts" guide). **The Recalbox decides when to send** a panel: without the scripts, the check boxes do nothing.
- The DMD must know the Recalbox's address (**Wi-Fi** page, "Recalbox IP" field). When you save the Display page, the DMD **immediately sends its settings** to the Recalbox. It also sends them again with every presence message. No restart is needed.
- There are only **three kinds of context**: **In-game** (a game is running), **Browsing** (you scroll through a game list) and **sleep** (demo or clips, see the "Recalbox sleep" guide).

## 2 · How the rotation works

The DMD does not show every panel at once. It always follows the same cycle:

1. The **game's marquee** stays on screen.
2. After the set delay (see "Repeat"), the **first panel** is shown, plays, then the marquee comes back.
3. The delay runs again, then the **next panel** is shown, and so on in a loop as long as the game is running or selected.

**The order is fixed**: Hi-score → Description → Game info → Game GIFs *(alpha only, and only in-game, never while browsing)*.

Three rules to know:

- **A panel with no content is skipped.** If a game has no description in your `gamelist.xml`, the Description panel does not appear for it, and does not "use up" a rotation turn for nothing.
- **One panel at a time, never together with the playlist.** These panels only appear during a game (or browsing), never during the playlist or the widgets.
- **The marquee always comes back** by itself between two panels.

![The first block of the Display page](img/ecrans-en-jeu/en/affichage_hiscore_bloc.png)

*The check boxes shown are the settings of the DMD used for the screenshot: yours may differ.*

## 3 · Row by row: the "Hi-score / Info / RetroAchievements" block

Each row has a **?** button: hover over it (or tap it on a phone) and a bubble explains the function. Here is what each says, and what to remember.

### The four rows with two columns

For **Hi-score**, **Game info**, **Description** and **RetroAchievements**, the row has two boxes: **In-game** and **Browsing**. Tick the context where you want to see that panel.

| Row | In-game | Browsing |
|---|---|---|
| Hi-score | yes | yes |
| Game info | yes | yes |
| Description | yes | yes |
| RetroAchievements | yes | **greyed out**: not available yet |

The **Browsing** box of RetroAchievements is deliberately **greyed out**: showing, for a game merely highlighted in the list, the number of achievements earned out of the total is not implemented yet.

### 🏆 Hi-score

![Hi-score help bubble](img/ecrans-en-jeu/en/affichage_aide_hiscore.png)

Shows the **best recorded score** for the game: a multi-rank table with the **HI-SCORE** title, the rank, the initials and the score. **Rank 1 is shown bigger**.

**Important: this is not your live score.** It is the **recorded** table for this game, never the score of the game being played right now.

Where does the table come from? The DMD looks in **three levels**, in this order, and stops at the first that answers:

1. **The emulator's real score file** (`.hi` file), read and decoded thanks to a manifest of about **3,100 arcade games** (FBNeo and MAME). This is the ideal case: these are **your** real scores, updated after each game.
2. **A hand-verified score table**, for games whose emulator never writes a score file. These values were read directly from the game screen. They are **fixed**: they are the factory scores, not yours.
3. **A fallback table**: for an arcade game (FBNeo or MAME) with neither a file nor a table, the DMD shows a fake table (**ShaN 2026 / RecalBox 2026**), so that the panel exists anyway. **These are not real scores.** As soon as the game gets a real score file or a verified table, this fallback disappears by itself.

**Consoles** (NES, Mega Drive…) have no equivalent: **no Hi-score panel** is shown for them.

![The Hi-score panel on the DMD](img/ecrans-en-jeu/en/01_hiscore.png)

### ℹ️ Game info

![Game info help bubble](img/ecrans-en-jeu/en/affichage_aide_info.png)

Shows the game's **developer, publisher, year, number of players and rating** (the **genre** is also among the information read), as they appear in your Recalbox database (`gamelist.xml`, hence filled in by the **scrape**). Only **filled-in** fields are read; if the game has none, the panel is skipped. The rating is converted to a rating out of 5, and the year is the year alone. Example of the display given by the bubble:

```
Developer: Capcom
Publisher: Capcom
Year: 1990
Players: 1-2
Rating: 4/5
```

![The Game info panel on the DMD](img/ecrans-en-jeu/en/02_infos.png)

### 📖 Description

![Description help bubble](img/ecrans-en-jeu/en/affichage_aide_description.png)

Shows the **game's summary** (the scrape's synopsis), **scrolling vertically**, a whole word on each line. It is shown **as is, in the only language you scraped**: the DMD does not translate it. Accents are replaced by the plain letter (the DMD does not display accented characters). A summary that is too long is **cut at about 450 characters**, at the end of a word, and ended with "...". With no description in the database, this panel is skipped.

### 🎖️ RetroAchievements

![RetroAchievements help bubble](img/ecrans-en-jeu/en/affichage_aide_ra.png)

Shows the **name of the achievement** at the exact moment you unlock it, during play. This panel is not part of the rotation: it **appears as soon as the event happens**, then the marquee comes back. A RetroAchievements account must be set up on the Recalbox.

![An achievement on the DMD](img/ecrans-en-jeu/en/03_achievement.png)

To reproduce the **exact alert drawn by EmulationStation** (the achievement image with its title), an experimental setting exists on the **Settings** page: "ES RetroAchievements alerts". See the "Settings" guide and section 8 below.

## 4 · The three rhythm sliders

### In-game repeat

![In-game repeat help bubble](img/ecrans-en-jeu/en/affichage_aide_repeat.png)

A slider from **0 to 10**. It sets **how long the marquee stays on screen between two panels**, in marquee "cycles" (one cycle ≈ **7 seconds**).

- **3** (default): "every 3 cycles" = about **21 seconds** of marquee before each panel.
- **1**: one panel about every 7 seconds (very fast rotation).
- **10**: about 70 seconds of marquee before each panel.
- **0**: **no panel rotation** in-game. Only the marquee stays on. Exception *(alpha only)*: if **in-game GIFs** are enabled (see section 5), they keep playing on their own.

The setting is expressed in cycles and not in seconds so that two displays **never overlap**.

### Browse repeat

![Browse repeat help bubble](img/ecrans-en-jeu/en/affichage_aide_repeat_browse.png)

Same principle, but for **browsing game lists**. It is an **independent setting**, with its own value, from 0 to 10. Pick a value different from the in-game one if you want a faster rhythm while scrolling the list.

### Dwell delay (browsing)

![Dwell delay help bubble](img/ecrans-en-jeu/en/affichage_aide_dwell.png)

A slider from **3 to 20 seconds** (5 by default). It is how long you must **stay still on a game** in the list before the hi-score / info / description panels start showing. The **3-second** minimum is imposed so that a panel **never fires during normal scrolling**: as long as you scroll through games, only the marquee is shown.

## 5 · 🎞 The "Game GIFs" block (🧪 ALPHA only)

> 🧪 **This feature does not exist yet in the STABLE firmware.** On the stable version, the Display page has no such block. You only see it on the **ALPHA** channel (**Settings** page → firmware channel). It is not shown in the screenshots of this guide, which use the stable version.

This block adds **animated GIFs linked to the game** to the rotation. After the other screens (logo, hi-score, info…), the DMD plays the chosen number of GIFs, then goes back to the logo.

### In-game GIFs

- **Ticked**: during a game, the DMD plays GIFs of the game. Works **even when the in-game repeat is 0** (the rotation then contains only the GIFs). **In "game demos" sleep, a single GIF is played on each pass.**
- **Unticked (default)**: no game GIFs.

Where does the DMD find these GIFs? It **automatically searches the `/gifs` folder** of the SD card for GIFs whose **name is exactly the game's title**. That is why a badly named GIF is never found.

### Mixed mode

A second folder comes in here, **`/gifs_jeux`**, which you fill yourself.

- **Unticked (default), "exclusive" mode**: if `/gifs_jeux` contains **at least one GIF**, the DMD **reads only that folder**. A game with no GIF in it has **no GIF at all**. With no folder, or an empty one: automatic search in `/gifs`.
- **Ticked, mixed mode**: a game with GIFs in `/gifs_jeux` reads **only those**. A game with **none** in that folder **falls back to the automatic search** in `/gifs`. No effect if `/gifs_jeux` is empty or missing.

### GIFs per pass

A slider from **1 to 5**. At each pass through the rotation, the DMD plays **that many GIFs** before going back to the logo.

> To **fix a wrong detection** (a game picking the wrong GIF), the page text points to the **PC tool, customization tab** (see the "Create your GIFs" guide and the "Custom logos" guide).

## 6 · 📅 The Recalbox Challenge

The **Challenge** is a special case that **replaces** the normal rotation:

- **You launch a game from EmulationStation's "Challenges" menu** (a real challenge session): during the game, the DMD shows **only the challenge board** (the month's ranking) with the marquee. Hi-score, info and description are **suspended**.
- **You browse the "challenges" system**: same thing, the challenge board is shown for each game.
- **The same game launched normally** (from its usual list, favorites included): **normal behaviour**, never the challenge board.

The ranking comes from your Recalbox's sharing. To see the challenge **outside a game**, use the **Recalbox: challenge** widget (see the "Widgets" guide).

![The challenge board on the DMD](img/ecrans-en-jeu/en/04_challenge.png)

## 7 · The four buttons at the bottom

![The Save, Save & Reboot, Reboot and Resume DMD buttons](img/ecrans-en-jeu/en/affichage_theme_bloc.png)

These buttons are the same on all settings pages:

- **💾 Save**: writes your settings to the `config.ini` file on the SD card, and sends them to the Recalbox. **No restart needed** for the boxes of this page.
- **🔄 Save & Reboot**: saves then restarts the DMD. Use it for settings that need a restart (not those of this page).
- **🔄 Reboot**: restarts the DMD **without saving anything**.
- **▶ Resume DMD**: when you save (or a message shows on the page), the page **copies that message onto the DMD screen** and puts it in "pause / configuration" mode: normal display stops. This button **restarts normal display**.

## 8 · Neighbouring settings on the Settings page

Two options of the **Settings** page directly concern these screens:

- **ES RetroAchievements alerts (experimental)**: shows on the DMD **the achievement alert drawn by EmulationStation itself**. On the Recalbox side, set `dmd.zedmd.wifi` to the **DMD's IP address**, then restart the DMD and the Recalbox. As long as EmulationStation has not connected to the DMD, the achievement is shown **as text**. During **Pinball**, only in a VPinball game. If ES is not seen, the page shows the warning "ES not seen: achievements as text (ZeDMD WiFi?)".
- **Native Recalbox mode**: the DMD **no longer runs any** of these functions (no hi-score, no info, no achievements) and becomes a simple display driven by the Recalbox. See the "Native Recalbox mode" guide.

## 9 · It doesn't work?

### No panel appears at all

1. Are the **Recalbox scripts** up to date? An orange banner at the top of the web page says so ("Recalbox scripts update available"). Run **Mode 9** of the PC tool, then **restart the Recalbox**.
2. Is the panel's box ticked **for the right context** (In-game ≠ Browsing)?
3. **Repeat** at 0: no more rotation, see above.
4. Is **native Recalbox mode** enabled on the Settings page?

### No Hi-score panel for my game

It is a console, or the game is unknown: only **arcade** games (FBNeo, MAME) have a hi-score panel. For an unknown arcade game, you see the **ShaN / RecalBox 2026** fallback table, see above.

### The score shown is not the one from my game

That is normal: it is the **recorded** table, not the live score. It updates when the emulator writes its score file, usually at the end of the game.

### No description, or in the wrong language

The description comes from your `gamelist.xml`: run a **scrape** again in the language you want (see the "Scrape your Recalbox" guide). The DMD does not change its language.

### The panel takes a very long time to arrive

That is the **repeat** setting (3 by default ≈ 21 s). Lower it on the Display page. While browsing, the **dwell delay** (5 s by default) also applies.

### No screen during sleep or demos

These panels only run **during a running game or while browsing**. For sleep, see the "Recalbox sleep" guide.

## 10 · To go further

- System logos and the theme: "System logos" guide and "Themes" guide.
- Creating your game GIFs: "Create your GIFs" guide.
- Recalbox scripts and updates: "Recalbox scripts" guide.
