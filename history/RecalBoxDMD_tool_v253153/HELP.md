# 🎮 RecalBoxDMD PC Toolkit — Help

🇬🇧 **English** · 🇫🇷 Français (`HELP.fr.md`) · 🇪🇸 Español (`HELP.es.md`) — the language of this page follows the language chosen in the **Settings** tab.

> This is the **user manual of the PC Toolkit** (the Windows application you are using right now). For the project itself — firmware, web configuration page, Visual Pinball support, hardware — see the [project page on GitHub](https://github.com/shan-aya/RecalBoxDMD) and its [FAQ](https://github.com/shan-aya/RecalBoxDMD/blob/main/FAQ.md).

---

## 📋 Contents

1. [What the Toolkit does](#1-what-the-toolkit-does)
2. [Before you start](#2-before-you-start)
3. [The window at a glance](#3-the-window-at-a-glance)
4. [First run — the easy way (Mode 1)](#4-first-run--the-easy-way-mode-1)
5. [Mode 1 in detail](#5-mode-1-in-detail)
6. [The Advanced tab — Modes 2 to 23](#6-the-advanced-tab--modes-2-to-23)
7. [The Playlist tab](#7-the-playlist-tab)
8. [Settings, Logs and Help tabs](#8-settings-logs-and-help-tabs)
9. [Recalbox scripts (Mode 9)](#9-recalbox-scripts-mode-9)
10. [After the copy — first boot of the DMD](#10-after-the-copy--first-boot-of-the-dmd)
11. [Troubleshooting](#11-troubleshooting)

---

## 1. What the Toolkit does

The DMD is a 128 × 32 LED panel driven by an ESP32. It reads its pictures from a microSD card, in a compact format that needs no decoding on the panel. The Toolkit **builds that SD card for you**:

- it reads your Recalbox's `gamelist.xml` files and takes each game's **marquee / logo** picture (the one you scraped);
- it converts everything to the panel's format (`.raw565` for still images, `.raw565pack` + `.meta` for GIFs) and builds the two index files the firmware uses (`games_cache.bin`, `systems_cache.dat`);
- it downloads the default pictures (system logos, genres, fallback) and, if you want, the free pack of ~600 GIFs for the idle playlists;
- it can set the DMD's WiFi, install the **Recalbox scripts** that link the game you launch to the panel, and copy everything to the SD card.

You do **not** need to know the file formats: the automatic **Mode 1** does everything and asks you a few questions on the way.

---

## 2. Before you start

- **Windows 10 or 11.** The Toolkit is a portable program or an installed one; both work the same.
- **A microSD card of at least 8 GB, formatted FAT32** (the Toolkit checks both and refuses anything else).
- **Your Recalbox ROM folder**, reachable from this PC — a network share (`\\RECALBOX\share\roms`, or your NAS) or a copy on a disk. The systems must have been **scraped** so that each game has a marquee/logo picture (see [Scraping](#scraping--getting-the-marquee-pictures)).
- **Your Recalbox switched on and on the same network** if you want the Toolkit to install the scripts for you (otherwise you can copy them by hand, see [Mode 9](#9-recalbox-scripts-mode-9)).
- **Your WiFi name and password** — a **2.4 GHz** network; the ESP32 cannot use 5 GHz.

### Scraping — getting the marquee pictures

The Toolkit reads the picture declared in each `gamelist.xml`. Where Recalbox stores it depends on your version — pick the matching profile under **Recalbox version** (Main tab or Settings tab), and use the **How to scrape?** button for the exact menu screenshots:

| Profile | Recalbox scraper setting | Folder / tag read |
|---|---|---|
| **11.x-10.1** (recommended, Recalbox **10.1 and later**) | field **SELECT LOGO TYPE** = **CLEAR** | `media/wheels/`, tag `<logo>` |
| **9.x** (and Recalbox 10.0.x) | thumbnail type = **MARQUEE** | `media/thumbnails/`, tag `<thumbnail>` |
| **legacy** | image type = **LOGO DÉTOURÉ** (Clear Logo) or **MARQUEE** | `media/images/`, tag `<image>` |

The button **Clean folders before scraping** deletes the already-scraped pictures of the selected systems (only those pictures — never the ROMs nor the `gamelist.xml`), which is useful before re-scraping with another setting. It asks for confirmation.

---

## 3. The window at a glance

The window has **eight tabs**:

| Tab | What it is for |
|---|---|
| **Installation** | The guided **Mode 1**: a home page (with or without a Recalbox, ESP32 DMD or Raspberry Pi, what to have at hand), then the step-by-step **guide**. The original form (ROM folder, systems, Recalbox version) stays underneath. |
| **Playlist** | Build your own idle playlists from the GIFs on the SD card or from GIF folders on your PC. |
| **Customization** | The **Themes** page: the logos of your Recalbox themes on the DMD (see chapter 6). |
| **Advanced** | The individual modes 2 to 23, grouped by theme (GitHub downloads, gamelist, image tools, caches, scripts, Recalbox themes). |
| **Logs** | The full text output of what the Toolkit is doing, with a level filter. |
| **Settings** | Language (French / English / Spanish), colour theme, Recalbox version profile, "slow" threshold. |
| **Help** | This page. |
| **Diagnostic** | Measures the quality of the Wi-Fi link to the DMD (ESP32 or Raspberry Pi), **tests the real web pages of the DMD**, USB serial monitor and a report to send when you ask for help (see chapter 8). |

<!--ALPHA-->
> **ALPHA version**: the **Customization** tab adds two pages, **Logo replacement** and **Game GIFs management** (see chapter 7), and the **Diagnostic** tab adds the **Fill in the ALPHA tests** button (see chapter 8).
<!--/ALPHA-->

At the bottom, the **Progress** panel shows the current step with four buttons: **Pause / Resume**, **Skip** (skip the current step) and **Stop**. The number in the window's title bar is the **build number** of your Toolkit — quote it when you ask for help.

A temporary working folder (`sd_card`) is used to prepare everything before the copy to the SD card. When you quit, the Toolkit offers to delete it (tick *Keep the temporary folder* to keep it).

### The target: ESP32 DMD or Raspberry Pi

A **coloured badge**, at the right of the tab row, shows the device you are aiming at: **amber = ESP32 DMD** (SD card), **green = Raspberry Pi**.

- On the **Main** tab it shows **Work folder (no card)** in grey: this is only a display. **Mode 1** asks you for the device in an alert window when you press START (once the ROMs folder is chosen).
- Elsewhere the badge offers ESP32 and Raspberry Pi. At launch it is **preselected**: a card inserted in the PC has priority (`RECALBOXDMD` → ESP32, `RBPIDMD` → Pi), otherwise a Pi reachable on the network, otherwise the last target. You can change it at any time: Pi while an ESP32 card is inserted → confirmation; ESP32 with no card → alert.
- The target sets the text of the mode help, the title of the copy panel and the default source of the Personalization and GIFs pages, and **greys out** what does not apply to the device (modes 16 and 17 for the Pi, mode 14 for the ESP32: hover them to see why).
- When you START modes 2, 3, 11, 18 and 20, the toolbox checks that the target matches what is plugged in (card of the other device inserted, or Pi unreachable) and offers to fix it.

---

## 4. First run — the easy way (Mode 1)

**ESP32 DMD: firmware first.** The installation starts with the **firmware**: connect the DMD to the PC with a USB **data** cable, then **Install the firmware** (or **Skip** if it is already installed). The first time, the toolkit downloads Espressif's official flashing tool (about 61 MB). After that **the USB cable is no longer used**: unplug the DMD, remove its microSD card and put it in the PC. Images, settings and GIFs go through that card only. Later updates go over Wi-Fi (Mode 14); the cable is only needed again for a firmware that is too old or a DMD that no longer starts. The Raspberry Pi is not concerned.

1. Open the **Installation** tab. The home page asks two things:
   - **Your setup** — two cards: **With a Recalbox** (the DMD also shows the logos and info of your Recalbox) or **Without Recalbox** (GIFs, clock and widgets, on its own);
   - **Your device** — **ESP32 DMD** (a microSD card you will slide into the DMD) or **Raspberry Pi** (a card prepared for the Pi). This is the only switch: the target pill follows your choice.
2. The page shows what the installation does (steps and durations, about 10 minutes in total) and **checks by itself, in the background**, what you need at hand: Recalbox found on the network, DMD or Pi microSD card detected in this PC. **Check again** reruns the checks; nothing is mandatory (*You can start anyway: the guide will help*). **Technical details** gives the detailed version.
3. **Start the installation** opens the **guide**: a card asks the questions one by one (*Question i of n*), then the same panel runs the installation step by step (ticks, elapsed and remaining time, parallel tasks). The technical log is behind **Show technical detail**. If the ROMs are on a NAS that asks for a login, a **NAS credentials** box appears: enter the user and password.
4. At the end, the **Done** screen summarises what was done and answers **What now?**: for an ESP32 DMD, **Copy to the microSD card** (replacing or keeping the files already there) is done right in this panel, then put the card in the DMD and power it on (see [First boot](#10-after-the-copy--first-boot-of-the-dmd)); for a Raspberry Pi the card is already written: insert it in the Pi and plug it in (it finishes installing by itself in 3 to 4 minutes).

---

## 5. Mode 1 in detail

### The questions asked by the guide

The guide first asks the basic questions: **Your games** (the ROM folder), **Systems to process** (click to choose, or **Select all**; with nothing selected the guide tells you), **Recalbox version** (scraping profile, see [Scraping](#scraping--getting-the-marquee-pictures)), **Your device** and **Description language**. With **Without Recalbox** these questions disappear. Then, in this order:

1. **DMD WiFi (optional)** — pick the **2.4 GHz** network, type the password and press **Verify**: the PC briefly connects to that network to prove the password is right. *Skip (configure later)* is fine: the DMD then offers its own access point on first boot.
   - **Also set a fixed IP for the DMD (advanced)** — only if your router does *not* already give the DMD a fixed address. Do **one** of the two methods (a reservation on the router, **or** this fixed IP), never both. The fields are pre-filled from your PC's network for reference: check them.
2. **Recalbox** — the Toolkit looks for your Recalbox on the network and shows its **IP address** for confirmation (important if several Recalbox units are switched on). *No* / nothing found → type its IP or name by hand; if it cannot be reached you can **re-enter the IP** or choose **Mode 9 later**.
   - **Several Recalbox (optional)** — once the Recalbox is confirmed (or typed by hand), a second window offers to **add other Recalbox units**: type their IP addresses **separated by commas** (4 in total at most), or leave it empty if there are none. The DMD **switches by itself** to the one that is on when the active one is switched off; the scripts are installed on each one and the list is written to the DMD's `config.ini` (`recalbox_ips`). In the manual entry you can also type several addresses at once.
3. **Fallback image** — the picture shown on the panel when a game has none. Yes → choose one of the proposals or import your own (it is resized automatically). No → keeps the current one.
4. **System images** — nothing to choose any more: the English, French and Spanish versions are all installed, and the DMD shows the one matching your Recalbox's language (even if you change it later).
5. **Recalbox themes** — *Enable Recalbox theme following?* No: no theme is installed and the option is switched off in the DMD. Yes: the Toolkit lists the themes installed on your Recalbox, compares them with those on GitHub and shows them with check boxes (those of your Recalbox are pre-ticked) — **only the ticked ones are copied**. A theme already **up to date on the SD card** is not ticked. If the Recalbox cannot be reached, you get the list of every available theme with nothing ticked; the themes of your Recalbox that GitHub does not offer can be converted afterwards with [Mode 12](#6-the-advanced-tab--modes-2-to-23).
6. **SD card** — pick the drive (**Refresh** if it does not show up). It must be FAT32 and at least 8 GB.
7. **Quote themes** — *Install the DMD quote themes now?* A window shows a preview of each theme (famous quotes, fortune cookie, jokes, riddles, quiz). Yes → a window opens (official themes **and** themes proposed by the Discord community, with their entry count and author) on the SD card you just picked (see below); No → nothing is installed and you can run Mode 15 later.
8. **Free GIF pack** — download the ~600 GIFs (arcade, consoles, computers, pinball, Halloween, Xmas, …) from GitHub for the idle playlists. The download starts immediately in the background.
9. **Custom GIFs** — *Yes* takes you to the **Playlist** tab in a temporary mode: **Add a PC folder…**, **Copy selection**, optionally **Build playlist**, then press the blinking orange **Continue** button to resume.
10. **Playlists** — the guide offers to build a playlist from your GIF folders; its name is taken from the ticked folder.

### What the automatic pipeline then does

1. **Prepares** the working folder and writes the language and the "first boot" flag into the DMD's `config.ini`.
2. **Installs the Recalbox scripts** (see [Mode 9](#9-recalbox-scripts-mode-9)) — first a local copy in `recalbox_userscripts`, then onto the Recalbox itself if it was confirmed. The Recalbox IP is written to `config.ini` so the DMD web page is pre-filled. It then copies the hi-score files (see [Mode 9](#9-recalbox-scripts-mode-9)).
3. **Extracts** each game's marquee picture from the `gamelist.xml` files (a list of missing pictures is saved as `images_manquantes.txt`).
4. **Converts** to 128 × 32 raw format, then removes the original `.png`/`.gif` that were converted.
5. **Builds `games_cache.bin`**, downloads the **`_defaults`** pictures (in the three languages, plus your fallback image), the **theme logos** you ticked, the **GIF pack** and the **playlists** (a default playlist plus `ALL.txt`), then builds **`systems_cache.dat`**. It also copies the **boot animations** (the default Shan_ayA one and the five holiday ones — Halloween, Christmas, New Year, Valentine's Day, Easter — into `gifs/_boot/`): the DMD plays the one that matches the date, and a DMD with WiFi downloads them by itself anyway.
6. **Copies to the SD card.** If files already exist you are asked to *overwrite* or *skip*; an interrupted copy can be **resumed** the next time.

Depending on the size of your collection this can take from a few minutes to a long while (a 30,000-game MAME set is the slow case). You can **Pause**, **Skip** a step or **Stop** at any time.

---

## 6. The Advanced tab — Modes 2 to 23

The left column groups the modes in six collapsible categories; the centre shows the options of the chosen mode; **Mode details** explains it. Use these to redo only one part of the job.

| Category | Mode | What it does |
|---|---|---|
| **DOWNLOAD FROM GITHUB** | **2 — `_defaults`** | Extracts the marquees *and* downloads the default pictures (`systems/_defaults`) from GitHub. Asks whether to overwrite existing files. |
| | **15 — Quote themes** | Downloads the ready-made quote themes (famous quotes, fortune cookie, jokes, riddles, retro-gaming quiz; French, English, Spanish) straight onto the DMD SD card (see below). The themes **proposed by the Discord community** (validated by the team, published on GitHub) are in the **same window**, under the official ones, with their **entry count** and **author**. Destination of your choice: the SD card, or the DMD **over Wi-Fi** (Raspberry Pi; ESP32 one theme at a time, with verification). The DMD reads 24 themes per language at most. |
| | **11 — 600 GIFs pack** | Downloads the free GIF pack into `gifs/`. |
| | **20 — Real console logos** | Downloads only the folder of real console logos from GitHub into the working folder (copy to the SD card afterwards). With a reachable Raspberry Pi (daemon 3.74 or newer) the logos are sent to it over Wi-Fi: nothing to copy. |
| **GAMELIST.XML** | **3 — Extraction** | Only extracts the marquee pictures from `gamelist.xml` (choose the ROM folder and the systems). |
| | **8 — Missing images** | Checks which games have **no** picture and writes a report (`mode8_report_*.txt`); a second button compares that report with the working folder and the SD card (`mode8_final_report_*.csv/.txt`). |
| | **18 — Text cards only** | Regenerates **only** the text cards (game name) for games without a picture — the Mode 8 list plus games whose logo tag is empty — straight to `.raw565` in the output folder. Existing cards are replaced, non-games excluded, nothing else is touched. **Theme colours (ALPHA):** cards are written in Recalbox's colours for each system; with a DMD on firmware 4.40 or later (Raspberry Pi 4.06 or later) they take the colours of the active Recalbox theme. Cards you already have change only once regenerated (copy them back **overwriting** the files on the card). The colours of the themes already installed on the DMD are written along the way: when copying to the card, on the card inserted in the PC, or over Wi-Fi on a Raspberry Pi. |
| **IMAGES TOOLS** | **4 — PNG/GIF → raw565** | Converts the PNG (→ `.raw565`) and GIF (→ `.raw565pack` + `.meta`) of any folder you choose. |
| | **5 — 128×32** | Only resizes/converts pictures to 128 × 32. |
| | **10 — Fallback image** | Chooses (or resets) the picture shown when nothing else matches. |
| **CACHES** | **6 — `games_cache.bin`** | Rebuilds the game index from the `systems` folder. |
| | **7 — `systems_cache.dat`** | Rebuilds the system index (needs the `systems` folder that contains `_defaults`). |
| **SCRIPTS RECALBOX** | **9 — Install scripts** | Installs / updates the Recalbox scripts (see below). |

Each mode has its own **Choose … folder** button and its own **START** button. Modes 3, 4, 5, 6 and 7 work on the current working folder unless you point them elsewhere.

**Recalbox themes (Themes page).** The DMD can show the system logos of the theme you use in Recalbox (firmware 2.33 or later). The **Themes** page of the *Customization* tab: it compares GitHub, the themes installed on your Recalbox and the content of the **DMD SD card** (the reference), flags the themes that are older than GitHub or never converted, and lets you refresh them (**Update outdated**) or convert the ones GitHub does not offer (**Convert selection**). A theme already up to date on the SD card is never downloaded or written again. **To update a theme, the Toolkit downloads the ready-made logos from the GitHub package** when it has the same version as the theme installed on your Recalbox (a few seconds); it **converts from your Recalbox** only when the version differs, when the theme is not in the package, or when its logos were modified (your Recalbox stays the reference). A progress bar shows the work, and each theme turns to *UP TO DATE* in the list as soon as it is finished. Every theme is first **prepared in the Toolkit's working folder, then copied to the SD card**: if the copy is interrupted (card removed, write error, crash), nothing is lost — the **Copy to SD (n)** button, greyed out when nothing is waiting, resumes where it stopped, and the card never shows a half-written theme as up to date. The *Languages | regions* column lists every language and region the theme offers (the English / US base included). **Recalbox's own themes** (the default theme **recalbox-next**, also **recalbox-240p**) are in the GitHub package too, and Mode 1 and the Themes page list them ("theme shipped with Recalbox"); when the package cannot be used they are downloaded from GitLab and converted on your PC for your own use (their licence forbids redistributing the converted logos). If you never changed the theme in Recalbox, the default one is pre-ticked. **Language and region are automatic**: every theme is installed with all its variants (text languages, console regions), and the DMD uses those of your Recalbox (*Language* setting and the theme's *Region* setting) — change them in Recalbox and the DMD follows within seconds, nothing to reinstall. This needs firmware 2.38 and the Recalbox script `dmd_udp_resync` v8 (Mode 9). Logos are reduced the way Recalbox 11 does for its own DMD (exact area: no deformed letters, grey levels kept); the toolkit also ships the *recalboxtv*, *online* and *wheel* logos found in Recalbox 11.0-patron-1.1.

**Firmware update over Wi-Fi (Mode 14).** From firmware 2.44 on, the DMD updates itself from GitHub: **Mode 14** ("DMD FIRMWARE" category) looks for the DMD on the network, compares its version with the latest published one and, on "Update now", asks it to download the new version (about 2 minutes; the screen goes dark for a while and the DMD restarts several times, do not unplug the power). The DMD checks the size and SHA-256 fingerprint of the file before installing it, and goes back to the old version by itself if the new one does not start. The same update is offered by the "Update now (Wi-Fi)" button on the DMD web page. **One USB reinstall (Web Installer) is needed to move to 2.44**, because it changes how the DMD memory is split; after that, no more cable. After a firmware update, also run a Mode 9 if new Recalbox scripts are announced.

**Update my installation (Installation tab).** The frame below the green button completes an SD card, a folder or a Raspberry Pi that is **already installed**, without erasing anything: choose the consoles, then *missing files only* or *replace everything*. A simulation shows what will be copied. You can give **several ROM folders**; when a game exists in more than one, the picture from the **first folder in the list** is kept. Mode 1 asks the same question.

**One console at a time (Modes 22 and 23, "CACHES" category).** **Mode 22** adds, updates or removes one console without redoing the whole card: the `systems_cache.dat` and `games_cache.bin` files are updated, never rebuilt from scratch. **Mode 23** checks and cleans these files. The previous caches are kept as `.bak`.

**Recalbox 10 and 11 on the same DMD.** Recalbox's default theme does not use the same logos in version 10 and version 11 (*Favorites*, for example). The toolkit installs both, in `recalbox-next` and `recalbox-next__rb10`, and the DMD picks one according to the active Recalbox. This needs firmware **4.51** (stable) or **4.59** (alpha), or Raspberry Pi daemon **4.23** (stable) or **4.24** (alpha), and up-to-date Recalbox scripts (**Mode 9**).

**Boot animations (Mode 19).** The DMD plays a boot animation (Shan_ayA logo) and its holiday version around Halloween, Christmas, New Year, Valentine's Day and Easter. **Mode 19** ("DMD FIRMWARE" category) looks for the DMD on the network (ESP32 on firmware 3.62 or later, or Raspberry Pi), downloads the default animation and the five holiday ones from GitHub, sends them over Wi-Fi and checks every file (size and checksum); those the DMD already has are not sent again. The "Restart the DMD" button lets you see it right away. Holiday animations need ESP32 firmware 3.67 or later (Raspberry Pi 3.62 or later). Mode 1 also copies them to an ESP32 SD card; a Raspberry Pi receives them with its software update.

**DMD on a Raspberry Pi (Modes 16 and 17).** The DMD also exists on a Raspberry Pi 3B with two P5 panels (same Recalbox scripts, same SD card content). **Mode 16** (category “RASPBERRY PI”) replaces Raspberry Pi Imager: it downloads Raspberry Pi OS Lite 32-bit (Bookworm) and checks its SHA-256, writes it to the card you choose, adds your Wi-Fi, user and SSH, and drops the DMD software on it with a *first boot* `config.ini`. Windows asks for administrator permission (the disk is written directly); only removable USB / SD media of 7 to 260 GB are offered, the card is erased after confirmation, then read back and verified. Put the card in the Pi, power it, wait 2 to 3 minutes, then run **Mode 17**: it finds the Pi on the network (`rbpidmd.local`, otherwise a scan), installs or updates the software (service started at boot) and copies the DMD SD card content (incremental copy; the Pi's configuration is never overwritten). On first boot the DMD shows *Configuration page* and its address, and stays there until a valid save. Without a valid Wi-Fi the Pi opens the **RecalBox-DMD-Config** network (address 192.168.4.1) so you can set it up from a phone; the same recovery mode starts with the Recalbox scripts' `wifi_recovery` command or the physical button. The toolkit never stores passwords. The DMD software for the Pi is **downloaded from GitHub** (latest published version, SHA-256 checked) when the Pi windows open; offline, the copy already on the PC is used. **Accented file names**: on a Pi whose media partition is mounted in ASCII mode, **Mode 17** switches it to UTF-8 by itself and says so in its log (the DMD goes dark for about ten seconds, `/etc/fstab` is backed up, nothing is modified or deleted), so that logos whose name has an accent or a non-breaking space are found. For a Pi, **Mode 1** chains everything (blank card → card ready to insert); on a card that was already used it writes the partition table last, so that Windows does not mount the card during the write.

**Quote themes (Mode 15).** The *Quotes* widget reads its themes from the SD card (`widgets/quotes/<language>/`). **Mode 15** downloads from GitHub 15 ready-made themes of 50 entries — famous quotes, fortune cookie, jokes, riddles and a retro-gaming quiz, each in French, English and Spanish. The window lists them by language with their state on the SD card: *to install*, *up to date*, *update available*, or *modified by you* (never pre-ticked). Tick the ones you want and press **Install the selection**: each file is checked before being written, a file you edited is first copied to `widgets/quotes/_backup/<date>/`, and nothing is ever deleted — your own themes stay untouched. The DMD uses the new themes right away, no restart. The Toolkit also tells you once, at launch, when a new revision of the pack is published. When it finishes, a window sums up what was copied (themes, SD card folder, failures, backups). **Hover** the Modes 2, 11, 13 and 15 of the *Download from GitHub* menu to see a **preview** (sample system logos, frames of pack GIFs, the Super Nintendo logo of each theme, the quote themes).

**Compatibility and update notices.** The toolkit no longer opens a window at launch: a **⚠ n badge** appears in the target banner only when something really does not match, and a click opens the details. With several DMDs or several Recalbox, each notice names the DMD (ESP32 / Pi, IP) and the Recalbox it is about, and every problem is followed by its own **→ Solution** and button. The checks cover a newer toolkit, firmware, Pi daemon, Recalbox scripts or quote themes, a DMD whose channel (stable / alpha) does not match its Recalbox (compatibility follows the Recalbox major version: 10 = stable line, 11 = alpha line) and scripts that are behind. Each notice has a **Release notes** link that opens its own entry of the changelog on GitHub; hover it to read it in a bubble. The DMD web pages show the same links. **Functions your DMD cannot run** are greyed out with the reason and an **[ALPHA]** mention: click the button to see why.

**Slow-flag threshold** (Settings tab): systems with more converted files than this number are marked *slow*, so the panel shows a default picture while the real one loads. Raise it if your SD card is fast, lower it if it is slow.

---

## 7. The Playlist tab

A **playlist** is the list of GIFs the DMD plays when nothing is happening on the Recalbox (idle / attract mode).

- **SD card** — pick the drive (🔄 *Refresh*). The tab shows the `gifs/` folders and their files.
- **Check a whole folder** to take all its GIFs, or **click its name** to check files one by one (hover a file = animated preview). An **orange** row means a partial selection; the folder being displayed is underlined.
- **Add a PC folder…** imports one or more GIF folders from your computer (several at once are possible). Uncheck the files you do not want, then **Copy selection**.
- **Automatic writing** — with the **ESP32** or **Raspberry Pi** target, the tab acts directly: building, deleting, adding a PC folder… are written at once to the chosen card. For the Pi, a **`RBPIDMD` card inserted** in the PC is used first; otherwise, if the Pi answers on the network, the tab works **over Wi-Fi** (the list shows “Raspberry Pi … (Wi-Fi)”; daemon **3.92 or later**). Over Wi-Fi, the names sent are converted to ASCII (é becomes e). The technical `_boot` folder (start-up animations) is hidden.
- **Delete** removes the checked folders/files (permanent, with a confirmation; playlists that used them are updated).
- **Playlist name** + **Build playlist** saves your selection under that name (existing or new).
- **Regenerate playlist cache** (orange button) rebuilds `cache_master_gifs.dat`, a summary of all GIFs on the card (internal use). Not needed for a Raspberry Pi, which reads its folders directly: the button is greyed out.

The DMD's web page (Playlist page) is where you pick **which** playlist is active.

---

### Customization

The **Customization** tab contains the **Themes** page (the logos of your Recalbox themes: see *Recalbox themes* in chapter 6).

<!--ALPHA-->
### Customization — Game GIFs management

The **Customization** tab contains, in this ALPHA version, two pages besides **Themes**: **Logo replacement** and **Game GIFs management**. The second one chooses the GIFs the DMD plays during a game (and in demo sleep) for **the current game**: pick the **source** (the DMD SD card or a Raspberry Pi over Wi-Fi), a system (or **All**), then a game. The checkbox area lists the game's GIFs: those already copied into the **/gifs_jeux** folder (ticked), those on the card / Pi, then approximate candidates.

- **Logo replacement** — the game list accepts **multiple selection** (Ctrl or Shift + click): **Text card** and **Cancel (N)** then apply to the whole group. The tab opens on **All systems**. **Tools** menu: **Restore my logos** (rewrites your customizations to the card, or resends them to the Pi over Wi-Fi; if neither the card nor the PC has any left, offers your last backup), **Back up all my customizations (zip)** and **Restore from a backup (zip)**.
  To import a **folder of images** (one system at a time, not “All systems”), each image must be named after the ROM or the game; wheel files ending with a hash (`Rom_name_e5e457eebf83da.png`) are recognised too, even without brackets or commas. Files left without a game are then offered for manual matching, with suggestions and a search limited to the chosen system.

- **Import a GIF**: takes an image or GIF from your PC, converts it to 128×32 (looping LED preview) and stores it in the folder for this game.
- **Auto add**: copies in one go every GIF whose name **surely** matches a game title. **Exclusions**: GIFs never to play for a game. **Delete all**: empties the folder (back to auto mode).
- **Copy / Remove / Rename / Exclude** act on the ticked GIFs. The originals in /gifs are never modified.
- **Rebuild snapshot**: the game list comes from the *snapshot* of the last Mode 1 (`custom/games.json` on the card or the Pi). If it is missing, the toolkit offers to rebuild it **without redoing Mode 1**: it asks you to choose (or confirm) the Recalbox **ROMs folder**, reads its `gamelist.xml` files, then writes the snapshot to the SD card or sends it to the Pi over Wi-Fi (Pi daemon 4.01 or later; with an older daemon, put the card in the PC and rebuild it there). The same button forces a rebuild at any time. Text cards marked by a real Mode 1 cannot be recovered this way.

**Three playback modes on the DMD**, depending on what /gifs_jeux contains:

- **Auto** — no folder, or a folder with no GIF: the DMD looks in /gifs for GIFs whose name is **exactly** the game title.
- **Exclusive** — the folder holds at least one GIF (box unticked): the DMD reads **only** the folder; a game missing from it gets no GIF.
- **Mixed** — **"Mixed mode"** ticked in the DMD web configuration (*Display* page > *Game GIFs*, with its "?"): a game that has GIFs in the folder plays **only those**; a game with none in the folder falls back to the automatic search in /gifs.

The "mixed" setting lives in the DMD (or the Pi), not in the toolkit: the page only shows the folder contents. The page's **? Help** button recalls these three modes.
<!--/ALPHA-->

## 8. Settings, Logs and Help tabs

- **Settings** — *Language* (Français / English / Español, applies to the whole application), *Theme* (colour skin of the window), *Recalbox version* (the scraping profile, shared with the Main tab) and the *Slow-flag threshold*. Your choices are remembered.
- **Logs** — everything the Toolkit prints while it works. The **Level** filter shows *All*, *Warnings+Errors* or *Errors* only. When something goes wrong, this is the first place to look, and what to copy when reporting a problem.
- **Help** — this manual. **Open in browser** shows it in your web browser.
- **Diagnostic** (last tab) — continuously measures the link to the DMD: **signal**, **latency** and **packet loss** (three cards coloured by quality), two curves with a coloured history, current values and statistics. It also includes a **USB serial monitor** (opening the port does not restart the board) and an **export .zip** button (PC report, USB ports, DMD information without passwords, serial log, measurements as CSV) to attach to a support request. The measurement stops when you leave the tab.

  The **report** (copy, HTML page or .zip export) starts with an **analysis** (points that need attention) and goes beyond the Wi-Fi measurements: when it is created it **loads the real web pages of the DMD in full** (home, `cfg.js`, *basic*, *widgets*, settings) and says for each one whether it is complete or **cut midway** — the symptom of a configuration page that stays blue or empty. It also checks the DMD's **page pack**, compares **small and big ping packets** (a Wi-Fi that drops large frames cuts the pages while the ordinary ping is fine), flags an IP given by **DHCP** (it can change at each reboot) and, if the serial monitor is open, summarises the `[WEB]` lines of the log (send stalls, pages given up, largest free memory block). During this test the DMD is briefly paused (*WEB DMD CONFIG*) and then resumes by itself. A log taken over USB shows a stronger signal than in everyday use: the cable brings the DMD close to the PC (often to the router).

  The **Discord** block sends a **Support request**: after a preview of what goes out and a click on *Send*, the bot creates your **public** post in the support forum of the project's Discord server (your message and versions) and sends you its link in a direct message; the report and the serial log (IP addresses, MAC addresses and Wi-Fi name removed) are readable by the support team only. The pairing code is the server's `/dmdlink` command; nothing is sent without your click.

<!--ALPHA-->
### What the ALPHA version adds

- **Identification**: window title `*** ALPHA ***`, red title bar, “ALPHA” in the build number. The pre-release only exists as a **portable** version.
- **Alpha channel**: the alerts (firmware, Pi daemon, Recalbox scripts, toolkit) follow the alpha channel. If the DMD announces a different channel from this toolkit, an alert offers to download the toolkit of its channel, and **Mode 14** (Wi-Fi update) is switched off only in that case. Mode 1 resources follow the channel of the targeted DMD, and the default theme profile is the Recalbox 11 one.
- **Customization**: the **Logo replacement** and **Game GIFs management** pages (chapter 7).
- **Diagnostic → Discord**: **Fill in the ALPHA tests** opens the Discord test plan, to be filled in from the toolkit: the result goes out with the detected versions, and a test counts as “ready for stable” only when it was done with those real versions.
<!--/ALPHA-->

---

## 9. Recalbox scripts (Mode 9)

The DMD only shows what the Recalbox tells it. The link is a set of small **scripts** that Recalbox runs on its events (game selected, game started, game ended, screensaver…). **Mode 1 installs them for you**; **Mode 9** installs or **updates** them at any time (do it after every Toolkit update).

**How:** *Advanced* tab → *Scripts Recalbox* → **Mode 9**, type the Recalbox **IP or network name**, press **Install / Update**. The Toolkit copies the files to the Recalbox's `share/userscripts` folder — through the network share, or over SSH automatically if the share is blocked.

The address field accepts **several Recalbox units separated by commas** (for example `192.168.0.35, 192.168.0.49`): the scripts are installed on **each** one (a switched-off Recalbox is reported without blocking the others) and the reboot offer applies to all of them.

**What is installed**

- **Event scripts** (run by themselves): the *marquee* bridge, the *hi-score / game info / RB Challenge* script, the *RetroAchievements* script, and `dmd_vpx_config`, which sets up Visual Pinball's DMD settings **only if** the **Pinball mode (VPX)** option is ticked on the DMD's web page. Their helper files go in `dmd_helpers/`.
- **Recalbox widgets** (run by themselves): `dmd_rbwidgets[watch](permanent).sh` and `dmd_helpers/dmd_rbwidgets.py` send the DMD, every 2 minutes, a summary of the **current challenge**, the **rewards to win** and the Recalbox **health** (temperature, power, clock, network, disk, memory); the three Recalbox widgets of the DMD's *Widgets* web page display them. Until something has arrived those widgets are simply skipped.
- **Manual scripts** (in the Recalbox menu **Userscripts**): *DMD Config Web*, *DMD Brightness +10 % / −10 %*, *DMD Reboot* and *DMD WiFi Recovery*.
- **Hi-score files (`.hi`)**: Mode 1 and Mode 9 also copy about 3000 hi-score files (FBNeo and MAME 0.278) into the Recalbox's `share/saves` folder, so the DMD has scores to show for games you have not played yet. **A `.hi` that already exists on your Recalbox is never overwritten** — only the missing ones are added. The log ends with a line such as *N .hi copied, M already present*. The hi-score tables (JSON) travel with the scripts, in `dmd_helpers/`.

**Several DMDs on one Recalbox** (for example an ESP32 and a Raspberry Pi): every DMD that announces itself to the Recalbox is fed by its scripts (marquee, scores, achievements, widgets), even with a single address. Each DMD picks its Recalbox in its own web page (Recalbox address list and target); with 2 Recalbox and 2 DMDs, each follows its own. A DMD silent for 2 minutes is no longer fed. This needs the version 10 scripts: just re-run Mode 9.

> **Restart EmulationStation** (or reboot the Recalbox) after installing, otherwise the **Userscripts** menu stays greyed out: Recalbox only looks for scripts when it starts.

**If the Recalbox cannot be reached** (switched off, wrong IP…), the Toolkit keeps a ready-to-copy version in the `recalbox_userscripts` folder of the working directory: copy its content to `share/userscripts` on your Recalbox yourself.

---

## 10. After the copy — first boot of the DMD

1. Put the card in the DMD and power it on. It shows its title (`RawEdition v…`) and the panel starts the idle playlist.
2. If you entered the WiFi in Mode 1, the DMD joins your network by itself. Otherwise it opens its own WiFi access point: connect to it and follow the page (choose your network and give the Recalbox IP).
3. Open the DMD's **web configuration page** (its IP is shown on the panel) to set brightness, playlist, clock, and the Recalbox link. The project page explains each option.
   - **Widgets & Clock**: widgets (date, weather, ephemeris, countdown, ambiances, quotes & quizzes, Recalbox widgets), how they mix with the GIF playlist and the **widgets only** mode — each widget has a **Preview** button. Fill in your **location** for the sky, ephemeris and weather.
   - **Quotes** (create or import your themes), **Button** (actions of the physical button on GPIO 21) and **Wi-Fi** (several Recalbox IPs + target).
4. Start a game on the Recalbox: the panel should switch to that game's marquee.

---

## 11. Troubleshooting

| Problem | What to do |
|---|---|
| **The SD card is not listed / refused** | It must be **FAT32** and **≥ 8 GB**. Click **Refresh**. Reformat as FAT32 if needed (a 64 GB+ card must be formatted with a FAT32 tool). |
| **"No system detected"** | The ROM folder is wrong (choose the one that holds the system folders) or the images folders are missing. For a NAS, enter the **NAS user / password** and click *Detect systems* again. |
| **Many games have no picture** | The scraping profile does not match how you scraped (see [Scraping](#scraping--getting-the-marquee-pictures)) — change the **Recalbox version** and use **How to scrape?**. Mode 8 lists the missing ones. |
| **"Recalbox unreachable"** | Check that it is on and on the same network, and its IP. Retry with the IP, or finish and use **Mode 9** later, or copy `recalbox_userscripts` by hand. Without the scripts the DMD only shows the playlist and the clock. |
| **The Userscripts menu is greyed out** | Restart EmulationStation (or reboot) — see [Mode 9](#9-recalbox-scripts-mode-9). |
| **The DMD does not connect to WiFi** | Use a **2.4 GHz** network and check the password (Mode 1 can verify it). If you set a fixed IP, make sure the router does not also reserve one (use only one method). |
| **The DMD shows nothing when a game starts** | Scripts missing or outdated → run **Mode 9** again, then restart EmulationStation. Check the Recalbox IP on the DMD web page. |
| **The window is cut off / text too small (high-DPI screen)** | The interface follows Windows' display scaling; sign out and back in after changing the scale. The build number in the title bar helps us reproduce a problem. |
| **A copy to the SD card stopped** | Start Mode 1's copy again: the Toolkit offers to **resume** where it stopped. |
| **The DMD configuration page stays blue or empty** | Type `http://` followed by the IP **shown on the DMD** in full (with DHCP it can change from one reboot to the next: do not use an old bookmark), with a single tab, then F5. If it happens again, **Diagnostic → Report**: the *DMD web pages* section tells which page is cut, the state of the page pack, whether the Wi-Fi drops big packets, whether the cut is intermittent (each page is loaded 5 times, and 2 pages at once like a browser), and the *PC network* section (subnet, VPN, proxy, firewall). Reserve the DMD's IP on your router. |

**Still stuck?** Copy the content of the **Logs** tab and the build number from the title bar, and open an issue on the [GitHub page](https://github.com/shan-aya/RecalBoxDMD) — or read the [FAQ](https://github.com/shan-aya/RecalBoxDMD/blob/main/FAQ.md) first (USB power, SD card quality, WiFi loops, fixed IP…).
