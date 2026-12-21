# 31. 🧰 The toolkit's Advanced tab: finding and launching a tool

**🇬🇧 English** · [🇫🇷 Français](advanced-tab.fr.md) · [🇪🇸 Español](advanced-tab.es.md)

> The **Advanced** tab stores all the toolkit's à-la-carte tools: downloading content, preparing images, building caches, installing scripts, updating the DMD, preparing a Raspberry Pi. This guide tours the home page, then **each tool (mode)** with its page. For a first installation, **Mode 1** (Installation tab) does the essentials by itself: the Advanced tab is for **redoing just one part of the job**.

*Screenshots taken with toolkit **253130 (stable)**. The addresses, networks and folders you see are fictitious.*

## 1 · The target: ESP32 or Raspberry Pi

To the right of the row of tabs, a **coloured indicator** shows the targeted device: **amber = ESP32 DMD** (microSD card), **green = Raspberry Pi**. You can change it at any time. It decides:

- which tools are **shown**: a tool that only concerns the other device is hidden (**14** is reserved for the ESP32, **16** and **17** for the Pi);
- what the help text of each mode says;
- the default destination of some tools (the PC's SD card, or sending over Wi-Fi to the Pi).

At launch, the target is preselected: a DMD card inserted in the PC takes priority, otherwise a Pi reachable on the network, otherwise the last target used. Launching one of modes 2, 3, 11, 18 or 20 checks that the target matches what is plugged in (card of the other device inserted, Pi unreachable) and offers to correct it.

Next to the indicator, a small **⚠ n** badge appears only when something really does not match (an outdated firmware, Recalbox scripts or toolkit version, for example). One click opens the details, with a **→ Solution** line and its button for each problem. There is no longer an alert window at launch.

## 2 · The home page: tools by intention

![The Advanced tab home page, top of the page](img/onglet-avance/en/avance_tuiles_haut.png)

The tools are **cards**, grouped by intention, from top to bottom:

| Group | Tools |
|---|---|
| **Get content** (from GitHub, nothing to prepare) | 2 `_defaults` · 15 Quote themes · 11 600-GIF pack · 20 Real logos (consoles) |
| **Prepare my game images** (from my gamelists or my own files) | 3 Extraction (gamelist) · 8 Missing images · 18 Text cards only · 4 PNG/GIF → raw565 · 5 128×32 · 10 Fallback image |
| **Card caches** | 6 `games_cache.bin` · 7 `systems_cache.dat` |
| **Recalbox · scripts and hi-scores** | 9 Install the Recalbox scripts |
| **My DMD over Wi-Fi** (updates without removing the card) | 14 DMD firmware (ESP32 only) · 19 Boot animations |

![The Advanced tab home page, bottom of the page](img/onglet-avance/en/avance_tuiles_bas.png)

Each card shows its **number**, its title, **one sentence** saying what the tool does, and **blue tags** saying what it needs: *Internet*, *Wi-Fi*, *SD card*, *ROMs folder* or *Network*. The **ESP32 DMD only** tag flags a tool reserved for that device.

### With the Raspberry Pi target

![The home page with the Raspberry Pi target](img/onglet-avance/en/avance_tuiles_pi.png)

For a Pi, the ESP32-only cards disappear and **modes 16 and 17** (*Raspberry Pi* group) appear. The *Wi-Fi* filter becomes **Ethernet / Wi-Fi**: a Pi is found just as well on a cable as on Wi-Fi, and a Pi connected both ways is counted only once.

## 3 · Searching, filtering, going back

- The search field (the magnifying glass) finds a tool by **a word** (*cache*, *logo*, *wifi*…) or by its **number** (*14*).
- The **Internet · Wi-Fi · SD card · ROMs folder** buttons keep only the tools for which you have what is needed at hand.
- **Also show the other target** shows the other device's tools (the hidden ones).
- Tools you have already used come back at the top, in *Recently used*.
- Clicking a card opens **the tool's page**. It shows on the left **only the tools of the same group** and the **‹ All tools** button to go back to the home page.

## 4 · Getting content from GitHub

### Mode 2 · `_defaults`

![Mode 2](img/onglet-avance/en/avance_mode2.png)

Downloads **only** the images of the `systems/_defaults` folder (system/genre images and the fallback image) from GitHub. It does no extraction or conversion of your images, and needs **no ROMs folder**.

The page reads like this: (1) click directly on **▸ Download the default images**; (2) choose the language of the system/genre images (EN/FR/ES, with a side-by-side preview); genres not yet translated into the chosen language stay in English; (3) the fallback image gallery opens **systematically**: pick one, or close without choosing to go back to the project's default visual. For a Raspberry Pi, direct sending over Wi-Fi exists: choose the Raspberry Pi target in the indicator.

### Mode 11 · 600-GIF pack

![Mode 11](img/onglet-avance/en/avance_mode11.png)

Downloads **only** the free pack of 600 GIFs (varied themes) into the `gifs/` folder. Independent of Mode 2. It needs no ROMs folder. After copying to the DMD's microSD card, the GIF cache and the playlist are recalculated automatically: the new GIFs appear with no further steps. The page also mentions the community's bigger pack (~11,000 pixel-perfect animations for DMD) on the Neo-Arcadia forum. For a Pi, direct sending over Wi-Fi exists.

### Mode 15 · Quote themes

![Mode 15](img/onglet-avance/en/avance_mode15.png)

Installs the themes of the **Quotes** widget (famous quotes, fortune cookie, jokes, riddles, retro-gaming quiz; in French, English and Spanish) published on GitHub. The window shows for each theme whether it is to be installed or up to date; **your own files are never deleted**. The themes **suggested by the Discord community** (validated by the team) appear in the same window. Standalone action: no ROMs folder, no pipeline. The green button opens the selection window.

### Mode 20 · Real logos (consoles)

![Mode 20](img/onglet-avance/en/avance_mode20.png)

Downloads **only** the real console logos folder (official “world” logos + USA / Europe / Japan variants) into the working folder, **without touching the rest of the card**: you then copy the folder to the microSD card. With a reachable Raspberry Pi, the logos are **sent directly over Wi-Fi**. They are only **displayed** if the *Real console logos* option is ticked in the DMD web page (Display page).

## 5 · Preparing my game images

Modes 3, 4, 5, 8 and 18 share the same layout: on the left the **system detection** (list “*Systems to process (click to select)*”), in the centre the mode description, on the right its options, at the bottom the **folder choice button**, **START** and **QUIT**. Under the description, **▸ Steps** unfolds the steps.

### Mode 3 · Extraction (gamelist)

![Mode 3](img/onglet-avance/en/avance_mode3.png)

Retrieves **only** the images present in your ROMs folder, based on the `gamelist.xml` file. First choose the **Recalbox version** (11.x–10.1, 9.x or legacy): it determines which `gamelist.xml` tag is used (marquee/logo). **How to scrape?** explains what to tick in the Recalbox's Scraper tab, and **Clean folders before scraping** prepares your folders before a new scrape.

![Mode 3, steps unfolded](img/onglet-avance/en/avance_mode3_marche.png)

Steps: **Choose ROMs folder** → **Detect systems (gamelist.xml)** → select the systems to process → **Start**.

### Mode 8 · Missing images

![Mode 8](img/onglet-avance/en/avance_mode8.png)

Goes through the `gamelist.xml` files of the ROMs folder and **lists the games without an image** with the path expected for the chosen Recalbox profile. Three buttons follow one another: **Start check** (which writes the report), **Open report**, then a comparison with the SD card (“Detect the missing images on the SD”) and **Open final report**. The last two stay greyed out until the previous step is done; the SD card is therefore not needed for the first report.

![Mode 8, steps unfolded](img/onglet-avance/en/avance_mode8_marche.png)

### Mode 18 · Text cards only

![Mode 18](img/onglet-avance/en/avance_mode18.png)

Regenerates **only** the text cards (the game's name) of games whose image is missing, using Mode 8's list, then writes them directly as `.raw565` in the output folder. Cards already present are replaced, non-games are excluded, nothing else is touched.

![Mode 18, steps unfolded](img/onglet-avance/en/avance_mode18_marche.png)

For the Raspberry Pi target, the regenerated cards are sent over Wi-Fi to the Pi (daemon 3.75 or later), without going through its microSD card.

### Mode 4 · PNG/GIF → raw565

![Mode 4](img/onglet-avance/en/avance_mode4.png)

Converts **PNGs to raw565** and **GIFs to raw565pack** (with metadata): this is the format the DMD reads. This conversion only concerns these formats.

![Mode 4, steps unfolded](img/onglet-avance/en/avance_mode4_marche.png)

Steps: **Choose IMAGES folder** → **Select image folders** → tick those to convert → **Start** (an output folder is asked).

### Mode 5 · 128×32

![Mode 5](img/onglet-avance/en/avance_mode5.png)

Only resizes PNG and raw565 images to **128×32 pixels**, the screen's size. Same steps as Mode 4.

![Mode 5, steps unfolded](img/onglet-avance/en/avance_mode5_marche.png)

### Mode 10 · Fallback image

![Mode 10](img/onglet-avance/en/avance_mode10.png)

The fallback image (`default.raw565`) is displayed when **no specific image** exists for a game or system. The page opens directly on a **gallery**: *Project default visual*, `default_jamma`, `default_rgbdual` and `default_rgbdual2`, each with its **Choose** button. **Import my image** takes an image from your PC (it is resized), and **Send the chosen image to the DMD (Wi-Fi)** pushes it straight to the DMD, without removing the card. Standalone and immediate action, with no ROMs folder or pipeline. Sending over Wi-Fi requires ESP32 firmware 3.95 or later, or Pi daemon 3.69 or later.

## 6 · The card caches

### Mode 6 · `games_cache.bin`

![Mode 6](img/onglet-avance/en/avance_mode6.png)

Rebuilds the `games_cache.bin` file, which is the games cache. First run **Mode 3** (gamelist extraction) **or** directly choose the `systems` folder of an already prepared microSD card, then click **Build games_cache.bin**.

### Mode 7 · `systems_cache.dat`

![Mode 7](img/onglet-avance/en/avance_mode7.png)

Rebuilds `systems_cache.dat`, the systems index. First run **Mode 2** (download of `_defaults`) **or** directly choose a `systems` folder containing `_defaults` from an already prepared card, then click **Build systems_cache.dat**. The chosen folder must be the one that **contains** `_defaults`.

## 7 · Recalbox: scripts and hi-scores

### Mode 9 · Install the Recalbox scripts

![Mode 9](img/onglet-avance/en/avance_mode9.png)

Installs or updates the DMD's Recalbox scripts and copies the missing hi-scores (`.hi`). **A `.hi` already present is never overwritten.** Installation is done directly, over the network (share or SSH), without going through the pipeline.

The page asks for the **Recalbox address** (IP or name; **several addresses separated by a comma** are accepted). A box says **“Recalbox auto-detected”** with the address found. **Install / Update** starts the installation.

![Mode 9, steps unfolded](img/onglet-avance/en/avance_mode9_marche.png)

Steps: **check** the Recalbox's IP or name, then **Install / Update**; **restart the Recalbox**: scripts are only picked up at startup.

## 8 · My DMD over Wi-Fi

### Mode 14 · DMD firmware (ESP32)

![Mode 14](img/onglet-avance/en/avance_mode14.png)

Updates the DMD **over Wi-Fi**, straight from GitHub: the DMD downloads the latest published version itself (size and SHA-256 verified) and restarts on it. Standalone action, no ROMs folder or pipeline. Steps: the DMD must be on and on the same network as this PC; click **Start**: the window looks for the DMD and compares its version with the latest published one; on **“Update now”** (about 2 minutes), the DMD screen goes dark for a while and it restarts several times, **without cutting the power**. For a DMD running firmware 2.43 or older, a one-time USB reinstall with the Web Installer is needed first. The full guide is “Updating the DMD firmware (no cable)”.

### Mode 19 · Boot animations (Wi-Fi)

![Mode 19](img/onglet-avance/en/avance_mode19.png)

Sends over Wi-Fi to the DMD the default Shan_ayA animation and the five holiday animations (Halloween, Christmas, New Year, Valentine's Day, Easter), downloaded from GitHub, with **verification of each file**. Those the DMD already has are not sent again. The DMD plays the one matching the date; **Restart the DMD to see it** shows it right away. Steps: the DMD on and on the same network as the PC; **Start**; **Send the animations**. It works for an ESP32 (firmware 3.62 or later) as well as for a Raspberry Pi.

## 9 · Raspberry Pi (Pi target only)

### Mode 16 · Prepare a card for the Raspberry Pi

![Mode 16](img/onglet-avance/en/avance_mode16.png)

Prepares a **complete** microSD card for a Raspberry Pi, **instead of Raspberry Pi Imager**: system (Raspberry Pi OS Lite downloaded and verified), Wi-Fi, user, SSH, the DMD software, and a media partition (label `RECALBOXDMD`) readable under Windows for the DMD's content. Steps: insert the card (16 GB minimum, 32 GB recommended) and choose it in the window; enter name, user, password and Wi-Fi; **Start**, then accept Windows' administrator prompt; fill the card's content with **Mode 1** (Raspberry Pi target); put the card in the Pi and power it: it installs itself (about 3 to 4 minutes). ⚠️ **The whole content of the card is erased** after confirmation. The toolkit never stores passwords.

### Mode 17 · Install on the Pi

![Mode 17](img/onglet-avance/en/avance_mode17.png)

Installs or updates the DMD software on a Pi that is **already running** (SSH), and copies the DMD card's content to it (incremental copy; the Pi's configuration is never overwritten). Steps: the Pi on and on the same network as the PC; **Start**; then open the configuration page shown.

## 10 · During processing

Launching a tool no longer sends you to the Logs tab. While processing runs, only **your page and the Logs tab** are accessible (switching tabs in the middle of work could freeze the application). If an **alert or an error** arrives, the **Logs tab blinks** until you open it. Under the page, the **Progress** bar shows the current step, with **Pause / Resume**, **Skip** (skips the current step) and **Stop**.

## 11 · Something not working?

### I can no longer find a tool

Type its name or its **number** in the search. If it is missing, it concerns **the other device**: **Also show the other target**, or change the target in the indicator at the top right.

### I cannot switch tabs

A processing is running: only your page and the **Logs** tab are accessible. Use *Pause* or *Stop* under the progress bar if needed.

### The START button is greyed out

A prerequisite is missing: on modes 3, 4, 5, 6, 7, 8 and 18, you first need to **choose the folder** requested at the bottom of the page (ROMs, images or `systems`).

### My Pi is on Ethernet

Nothing to change. If it does not answer, check that it is on and on the same network as the PC.

→ To go further: guides “Guided installation” (Mode 1), “Playlists”, “System logos”, “Fallback image and boot animations”, “Install the Recalbox scripts”.
