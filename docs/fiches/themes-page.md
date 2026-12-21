# 16. 🎨 Themes: sending, updating, deleting

**🇬🇧 English** · [🇫🇷 Français](themes-page.fr.md) · [🇪🇸 Español](themes-page.es.md)

> The toolkit's **Themes** page shows where each theme of your Recalbox stands and lets you **send** it to the DMD, **update** it or **delete** it, without a command line. It replaces the old Modes 12 and 13.

> ℹ️ The screenshots in this guide are taken **without an SD card**: the theme names (“es-theme-exemple-…”) and sizes are **examples** to show each case. At home, you will see your real themes.

<a name="ch1"></a>

## 1 · Before you start

- **Toolkit up to date.**
- **Recalbox on**, on the same network: the page reads your installed themes from it.
- **ESP32 DMD**: the **DMD's SD card in the PC**. **Raspberry Pi**: the Pi on and on Wi-Fi (themes are sent without a card).
- Choose your DMD with **Target** at the top right (marker 1): “ESP32 DMD (microSD card)” or “Raspberry Pi”.
- The page has **no Start button**: it fills **by itself** when opened, when the target changes and when you come back to the tab.

> The **Customisation** tab of the stable version only contains the **Themes** page. The alpha version adds other pages (see “Stable or alpha channel: which to use?”).

<a name="ch2"></a>

## 2 · Opening the page

![The Themes page (example themes)](img/themes/en/themes_page.png)

Toolkit → **Customisation** → **Themes**.

1. **Target**: the ESP32 DMD's SD card or Raspberry Pi. The badge is orange for the ESP32, green for the Pi.
2. **Recalbox**: the address of the Recalbox read (change it in the list if needed), and the **Search for the Recalbox and the hub…** button that looks for it on the network. Once found, a badge shows its address.
3. The **action buttons** (section 4).
4. The **list** of your themes: name, **state** and **detail**. Rows are sorted: updates first, then “to send”, then the rest.
5. The **progress bar** and the **status bar** at the very bottom.

In the picture, two rows are selected (dark blue): a click selects one theme, **Ctrl** or **Shift** selects several.

<a name="ch3"></a>

## 3 · Understanding the states

The row colour sums up the state:

- 🟢 **On the DMD and the Recalbox**: all good. The detail gives the version and the space used.
- 🔵 **To send**: installed on the Recalbox, not yet on the DMD. The detail says how it will be prepared:
  - **quick download**: the logos are already ready on GitHub;
  - **conversion on your PC (≈ 30 s)**: the toolkit builds them;
  - **default theme (GitHub)**: Recalbox's default theme, downloaded.
- 🟠 **Update available**: the DMD's copy is older (same detail: download or conversion).
- 🟤 **To update on the Recalbox**: it is the **Recalbox itself** that has an older version than the latest published. The detail says “v1.0 → v1.1: via the Recalbox theme manager”: update it in the Recalbox first. These themes are **not** touched by “Update outdated”.
- 🟣 **On the DMD only**: the theme is installed on none of your Recalboxes; you can **delete** it to free space (the size is shown).
- 🔵 **On the DMD · other Recalbox**: it is installed on another Recalbox of your list than the selected one.
- **No logos**: this theme has no usable system logo (nothing to send).
- **Error**: reading or conversion failed.
- **Target missing**: SD card not detected or Pi unreachable.

![Without an SD card: message and greyed buttons](img/themes/en/themes_cible_absente.png)

When the target is missing, a pink banner explains it (here: “No ESP32 DMD SD card detected: insert it in the PC, then click Refresh”) and the send buttons are **greyed**: the state on the DMD is then unknown. For a Pi, the message is “The Raspberry Pi does not answer (…). Check that it is on and on Wi-Fi, then click Refresh”.

<a name="ch4"></a>

## 4 · The buttons

- **Update outdated (n)**: updates all the 🟠 themes at once; **n** is their number (here 1).
- **Send selection to the DMD**: select one or more themes, then this button. On an SD card, **eject the card before removing it**.
- **Refresh**: re-reads the Recalbox and the target. Use it after inserting the card or switching the Pi on.
- **Preview**: a **contact sheet** of the chosen theme's logos.
- **Delete from the DMD**: after a confirmation, which lists the themes, the **space freed** and warnings:
  - if the theme is still on the Recalbox, you can send it again later;
  - if it is **no longer** installed on the Recalbox, deletion is **permanent**;
  - if Recalbox's default theme is part of the selection, the DMD falls back to its default images;
  - if a Recalbox of your list does not answer, the message asks you to check before deleting.
- **Technical details ▸**: shows extra columns: **Hub** (official online catalogue), **Recalbox**, **SD**, and **Languages | regions**.

Recalbox's **default** theme may show a warning banner when it has been updated (new logos and new systems): click **Update outdated** to download it again.

<a name="ch5"></a>

## 5 · Language and region: nothing to choose

All variants are installed on the DMD. It takes those of your Recalbox settings and follows if you change them. Recalbox 10 and 11 each have their own set of logos: the toolkit picks the right one from the Recalbox's **profile** (see “Toolkit settings”).

<a name="ch6"></a>

## 6 · Not working?

### All my themes switch to “Update available”

Normal after a new version of the logo package: click **Update outdated** once.

### The list is empty

Look at the pink banner: SD card missing or Pi unreachable (**Refresh** after fixing). Also check that the **Recalbox** is on: without it, the page cannot find your installed themes (the **Search for the Recalbox and the hub…** button looks for it).

### The DMD does not show my theme's logos

Look at the state: **To send** → send it. **Target missing** → plug the card in (or switch the Pi on) then **Refresh**. The DMD only shows the theme that is **active in Recalbox**.

### A theme is “To update on the Recalbox”

The DMD is not the one lagging: update the theme with the Recalbox theme manager, then **Refresh**.

### My SD card is full

Delete the 🟣 themes (**On the DMD only**) first.

### A message mentions missing dependencies (resvg-py)

Logo conversion needs the **resvg-py** module (the message gives the command to run): `pip install resvg-py numpy pillow`.
