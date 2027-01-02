# 24. 😴 Recalbox sleep: what does the DMD show?

**🇬🇧 English** · [🇫🇷 Français](veille-recalbox.fr.md) · [🇪🇸 Español](veille-recalbox.es.md)

> When your Recalbox goes to **sleep** (the screensaver), it can start **game demos** or play **game video clips**. This guide explains what the DMD shows during these sleeps, how to choose it, and how to add **game GIFs** during demos.

▶️ **Watch the video**: <https://youtu.be/iW8qF9vjtqo?t=78>

## 1 · Before you start

- The Recalbox scripts must be installed and up to date (**Mode 9** of the PC tool). They are what tell the DMD that the Recalbox is falling asleep, waking up, or starting a demo game.
- The **sleep type** (game demo, video clips, etc.) and the **delay before sleep** are set **on the Recalbox itself**, not on the DMD. The DMD does not choose the sleep: it adapts to the one you chose. The path is detailed just below.
- The DMD setting is on the **Display** web page, in the **Recalbox sleep** block.

## 2 · Where to set the sleep on the Recalbox?

On the Recalbox, with your controller (or the virtual controller of the Recalbox's web interface):

1. Press **START** to open the **Main menu**.

   ![The Recalbox main menu](img/veille-recalbox/en/rb_menu_principal.png)

2. Choose **User interface settings**.

   ![The User interface settings menu](img/veille-recalbox/en/rb_menu_interface.png)

3. Choose **Screensaver**. Three settings appear:

   ![The Screensaver screen](img/veille-recalbox/en/rb_menu_economiseur.png)

   - **Screensaver after**: the idle delay before sleep starts (10 minutes on the screenshot).
   - **Screensaver behavior**: the **sleep type** (here "gameclip video only"). This is the setting that decides what the DMD will follow.
   - **Systems to show in demo/game…**: the selection of systems concerned.

4. Press **START** to close the menu.

> This screenshot was taken on a Recalbox 11 ("patron" build). The wording may vary slightly from one version to another.

## 3 · What happens for each sleep type?

| Recalbox sleep | What the DMD does |
|---|---|
| **Game demo** (the Recalbox launches random games) | It shows the **logo (marquee) of the game launched**, and changes with each new game. Optionally *(alpha only)*, it adds **a GIF of the game**. |
| **Game video clips** (the Recalbox plays video extracts) | It shows the **logo of the game of the current clip**. |
| **Other sleeps** (bouncing logos, black screen…) | It **stays on its playlist**, with the widgets and the clock according to your settings. |

When the Recalbox **wakes up**, the DMD goes back to the browsing display.

## 4 · The "Recalbox sleep" block of the Display page

![The Recalbox sleep block](img/veille-recalbox/en/affichage_veille_bloc.png)

Open the DMD's web page, **Display** tab, and scroll down to the **Recalbox sleep** block. The block's intro text sums up the rule: **ticked**, the logo of the game shown during sleep is followed; **unticked**, it is the playlist with the widgets and the clock, like during the other sleeps.

Hover (or tap) each **?** button to read its help bubble. Here are the bubbles of this block.

### Game demos

![Game demos help bubble](img/veille-recalbox/en/affichage_aide_demo_follow.png)

On the **stable** version, the row has **a single box: Logo**. On the **alpha** version, it has **two**: **Logo** and **GIFs**.

- **Logo ticked (default)**: when the Recalbox is in "game demos" sleep, the DMD shows the **logo (marquee) of the game launched in the demo**, and **changes with each new game**.
- **Logo unticked**: the DMD **stays on the playlist** (with widgets and clock according to your settings), like during the other sleeps, **without following** the demo games.

### Game demos: the "GIFs" box (🧪 ALPHA only)

> 🧪 This box **does not exist in the stable version**. It only appears on the **ALPHA** channel, so it is not shown in the screenshots of this guide.

This box is **to the right** of the Logo box, with its own **?**.

- **Ticked**: after the game's logo, the DMD plays **a GIF whose name matches the game's title**, then **goes back to the logo**, in a loop.
- **Unticked (default)**: the logo alone.

Good to know:

- The number is **fixed: 1 GIF** per pass. There is no number setting in demos.
- The **Logo box must be ticked**: the GIFs are added to the logo, they do not replace it.
- GIFs are searched in the **`/gifs`** folder of the SD card (GIF name = exact game title), and in **`/gifs_jeux`** if you use it: see the "In-game screens" guide, "Game GIFs" block.
- **Video clips do not have this option**: they are too short.

### Game video clips

![Game video clips help bubble](img/veille-recalbox/en/affichage_aide_clip_follow.png)

- **Ticked (default)**: when the Recalbox is in "game video clips" sleep (pre-recorded video extracts), the DMD shows the **logo (marquee) of the game of the current clip**.
- **Unticked**: the DMD stays on the playlist (with widgets and clock according to your settings), like during the other sleeps.

## 5 · Saving

Click **💾 Save** at the bottom of the page. The DMD immediately sends its settings to the Recalbox: **no restart needed**. The **Save & Reboot**, **Reboot** and **Resume DMD** buttons are explained in the "In-game screens" guide (section "The four buttons at the bottom").

> After saving, the page **copies its message onto the DMD screen** ("Saving…"): the DMD then goes into "pause / configuration" mode and may stay frozen on that message. Click **▶ Resume DMD** so it goes back to normal display.

## 6 · A few typical cases

- **I want a "lively" DMD during sleep**: leave **Game demos: Logo** ticked (and, on the alpha version, also tick **GIFs** if you have GIFs named like your games).
- **I prefer the clock and my widgets at night**: untick **Game demos** and **Game video clips**. The DMD then plays its playlist, widgets and clock, including according to each widget's **activation periods** (see the "Widgets" guide).
- **My Recalbox's sleep is a black screen**: nothing to set here, the DMD stays on the playlist.

## 7 · It doesn't work?

### The DMD does not follow the sleep

1. Check the **matching box** in the Recalbox sleep block, then click **Save**.
2. Check that the Recalbox's **sleep type** is the one you expect (demo or clips). The DMD cannot follow a demo if the Recalbox is in black screen.
3. Are the **Mode 9 scripts** up to date? An orange banner at the top of the web pages says so. Run Mode 9 of the PC tool, then **restart the Recalbox**.
4. Is **native Recalbox mode** enabled on the Settings page? In that mode, the DMD no longer runs any of its functions.

### The DMD stays on the "Saving…" message

That is "pause / configuration" mode: click **▶ Resume DMD** on the web page.

### No GIF in demos (alpha only)

Are you on the **ALPHA** channel? Is the **GIFs** box ticked? The **Logo** box too? Does the GIF carry **exactly the game's title**? With no matching GIF, only the logo is shown.
