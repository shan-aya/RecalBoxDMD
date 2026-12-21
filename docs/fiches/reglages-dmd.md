# 28. ⚙ The DMD Settings page: everything it contains

**🇬🇧 English** · [🇫🇷 Français](reglages-dmd.fr.md) · [🇪🇸 Español](reglages-dmd.es.md)

> The **Settings** page gathers everything about the DMD itself: its firmware **version** and **channel**, its **colours**, its **brightness** (with a time scheduler), its **startup** and its **special modes** (Pinball, RetroAchievements alerts, native Recalbox mode). This guide walks through the page from top to bottom, leaving nothing out.

<a name="ch1"></a>

## 1 · Opening the page

In a browser, type the **DMD's IP address** (it is shown when the DMD starts, unless “silent start” is ticked, and in your box's device list). Click the **⚙ Settings** tab.

![The whole Settings page](img/reglages-dmd/en/reglages_page.png)

The page opens with the same interface as all the other configuration pages (see section 2), then its four blocks: **Firmware channel**, **Display**, **Startup and modes**, **Native Recalbox mode**. The bottom buttons are explained in section 8.

<a name="ch2"></a>

## 2 · What is common to all pages

### The top bar

- **Help** (link at the top right): opens a welcome window that summarises the interface. Close it with the **×** cross.

  ![The help window](img/reglages-dmd/en/aide_modale.png)

  It reminds you that the DMD works without any setup (widgets and a random clock by default), that the page is always reachable by typing the DMD's IP, and what each page does: **Media** (add GIFs), **Widgets** (clock, date, weather…), **Settings**, **Display** (hi-score, info), **Playlist**, **Wi-Fi** (Recalbox IP, up to 4, and network).

- **FR / EN / ES**: the interface language. Your choice is remembered.

### The orange banners

Three banners may appear at the top of the pages.

- **“Latest PC toolkit published: build …”**: the DMD tells you the latest published version of the **PC tool** (the toolkit). It is information: update only if yours is older. **Release notes** and **Download the toolkit** buttons. The **✕** cross hides it.
- **“Recalbox scripts update available: set N (set M installed · Recalbox …)”**: the **scripts** running on your Recalbox are older than those shipped with the latest version. Procedure: download the toolkit, run **Mode 9**, then **restart the Recalbox** (see the guide “Installing the Recalbox scripts (Mode 9)”). A small **“⬆ Update”** badge also appears next to the **Settings** tab to send you there.
- On the Settings page itself, the same warning appears under the firmware version: “**Recalbox scripts to update**: run the RecalBoxDMD_toolkit application on PC and do a Mode 9, then restart the Recalbox.” with the **Download RecalBoxDMD_toolkit** and **Release notes** links.

<a name="ch3"></a>

## 3 · The firmware version and updates

Under the title, the line **“Firmware v4.19”** gives the installed version.

When a newer version is available **in your channel**, a block appears:

- **“⬆ New version available: vX”**
- **Update now (Wi-Fi)**: the DMD downloads and installs the new version itself. **About 2 minutes.** Meanwhile, the **DMD screen is off** and the page shows “DMD SCREEN OFF – DO NOT UNPLUG”. **Never cut the power.** At the end, the page announces “Updated to vX” and reloads.
- **or by USB (Web Installer)**: the other method, from the PC, if the Wi-Fi update fails.

If the update fails, the page shows “Update failed” and **the DMD keeps its old firmware**: there is nothing to repair. If the DMD no longer answers **after 6 minutes**, the page asks you to check the power and the Wi-Fi before trying again. If the DMD is already up to date: “The DMD is already up to date.”

<a name="ch4"></a>

## 4 · 🔄 The “Firmware channel” block

![The Firmware channel block](img/reglages-dmd/en/reglages_bloc_canal.png)

The DMD exists in two **channels**:

- **STABLE**: the proven version, for everyday use.
- **ALPHA**: the trial version, which contains the new features **before** everyone else, with more risks.

**Current channel** shows the channel and the version, for example “STABLE (v4.19)”. The button on the right offers to **switch to the other channel** (“Switch to ALPHA channel…” from stable, “Switch to STABLE channel…” from alpha).

When you click, a **confirmation window** warns you: the DMD will download and install the firmware of the chosen channel, then restart (**about 1 minute**), and **the chosen channel's version may be older than the installed one**. Real example: from alpha 4.20 to stable 4.19. If you confirm, the DMD goes off for a moment then restarts on the other channel.

> Your settings (Wi-Fi, brightness, ticked boxes) were **kept** when going from alpha to stable, observed on a real DMD. Some features only exist in alpha (for example the “Game GIFs” block of the Display page): when you go back to stable, they disappear from the page.

<a name="ch5"></a>

## 5 · 💡 The “Display” block

![The Display block of the Settings page](img/reglages-dmd/en/reglages_bloc_affichage.png)

### Colour order

If the colours are **swapped** (red shows as blue or green, for example), change the colour order of the LED matrix.

1. Open the **Colour order** list: **RGB, RBG, GRB, GBR, BRG, BGR**.
2. Choose an order: the DMD immediately shows the letters **R, G, B large for 30 seconds**. **Each letter must have its colour**: R red, G green, B blue. The DMD **does not restart** at this stage.
3. If the colours are right, click **Apply and restart**. A confirmation is asked, the DMD restarts with this new order, and the page reloads.

If the letters are wrong, try another order. Nothing is saved until you click **Apply and restart**.

### Brightness (%)

The slider goes from **0 to 100**. **The effect is visible immediately on the DMD** (“💡 Preview applied live on the DMD screen”): move the slider and watch the screen. Click **💾 Save** at the bottom to keep the value.

> Tip: start between 35 and 50%. It is readable, and the power supply works less hard. A DMD powered from a PC's USB port copes badly with 100% (freezes, silent web page).

### Brightness scheduler

The **Brightness scheduler** box enables the time programme. The **Configure** button opens the scheduler page.

![The brightness scheduler, with three slots](img/reglages-dmd/en/luminosite_plages.png)

On this page:

- **+ Add a slot** creates a line: a **time** (hh:mm field with clock) and a **0 to 100% slider**. The percentage is shown on the right; at 0% it shows **“off”** (the screen is off).
- The **✕** cross deletes a slot.
- **Each slot applies from its time until the next one.** The **last one runs until the first of the next day.**
- **24 slots at most**. Two slots cannot have the **same time** (a message warns you).
- The time is that of the **time zone set in Clock** (Widgets & Clock page).
- A **manual** brightness setting (Settings slider, physical button, scripts) **stays valid until the next slot**.
- With no slot at all: “the brightness stays the one from the Settings page”.
- **💾 Save** keeps the slots. **← Settings** goes back to the previous page. **▶ Resume DMD** restarts the normal display.

Example from the screenshot: **09:00 → 60%**, **20:00 → 30%**, **23:30 → off**.

> The scheduler only works if the **Brightness scheduler** box is **ticked on the Settings page** (and saved). The scheduler page's message talks about ticking “Enable”: it is this box.

To change brightness **without the web page** (physical button, scripts from the Recalbox), see the guide “Brightness, schedule and colour order”.

<a name="ch6"></a>

## 6 · 🚀 The “Startup and modes” block

![The Startup and modes block](img/reglages-dmd/en/reglages_bloc_demarrage.png)

Each row has a **?** button: hover over it (or tap it on a phone) to read the help bubble.

### Silent start

![Silent start help bubble](img/reglages-dmd/en/reglages_aide_silent_boot.png)

- **Ticked**: at startup, the DMD shows **only the title/logo**, without technical details.
- **Unticked (default)**: it also shows the **detected IP address**, the time synchronisation, etc. This is **useful to diagnose a connection problem** at startup.

If you struggle to find the DMD's address, untick it: it is the address to type in the browser.

### Pinball mode (VPX)

![Pinball mode help bubble](img/reglages-dmd/en/reglages_aide_vpinball.png)

- **Ticked**: the DMD shows **live the DMD screen of the Visual Pinball (VPX) tables** launched from the Recalbox, like a ZeDMD-WiFi.
- On the Recalbox side, you must declare the DMD: **DMDUtil plugin, `ZeDMDWiFiAddr` = this DMD's IP address**.
- **No DMD restart when a table starts**: the table's image shows directly. At the end of the game (or about **5 seconds** after the image stops), the DMD **resumes by itself** its normal operation. During the table, the playlist and the Recalbox screens are suspended.
- **Unticked**: no change of behaviour.
- **Takes effect at the next DMD restart**: use **Save & Restart**.

⚠️ **Warning, read this**: ticking this option **allows a Recalbox script to automatically modify Visual Pinball's configuration file** (`VPinballX-configgen.ini`: DMDUtil/ZeDMD WiFi and AlphaDMD plugins), when the Recalbox starts and after each game. **Unticked, the script is inactive and no Recalbox file is touched.** See the guide “Pinball mode: the DMD of Visual Pinball tables”.

### ES RetroAchievements alerts (experimental)

![ES RetroAchievements alerts help bubble](img/reglages-dmd/en/reglages_aide_ra_window.png)

Shows on the DMD **the achievement alert drawn by EmulationStation itself**, instead of the DMD's simple line of text.

1. On the Recalbox side, set **`dmd.zedmd.wifi` = this DMD's IP address**.
2. **Restart the DMD, then the Recalbox.**

Under the box, a **status light** informs you:

- **“✅ ES connected”**: EmulationStation is seen by the DMD, the graphic alert is shown.
- **“⚠️ ES not seen: achievements as text (ZeDMD WiFi?)”**: EmulationStation has **not connected yet**. Meanwhile, the achievement is shown **as text**. Check the `dmd.zedmd.wifi` setting.

During Pinball, the alert only appears during a **VPinball** game. The feature is **experimental**.

<a name="ch7"></a>

## 7 · 🖥 The “Native Recalbox mode” block

![The Native Recalbox mode block](img/reglages-dmd/en/reglages_bloc_natif.png)

![Native Recalbox mode help bubble](img/reglages-dmd/en/reglages_aide_native.png)

- **Ticked**: the DMD runs **none** of its functions any more (playlist, hi-scores, info, RetroAchievements, clock, scripts) and becomes a **simple display driven by the Recalbox itself** (EmulationStation and libdmdutil, ZeDMD-WiFi protocol). **Only the web page, Wi-Fi and update stay active.**
- When you tick the box, a **confirmation window** reminds you of everything that is disabled and that a restart is needed. You can decline.
- **A restart is needed** to apply (**Save & Restart** button).
- **To go back to normal mode**: untick the box, save and restart.

See the guide “Scripts or native Recalbox mode: which to choose?” to know when to use it.

<a name="ch8"></a>

## 8 · The bottom buttons

- **💾 Save**: saves the page's settings (brightness, scheduler, silent start, Pinball, RetroAchievements, native mode). A **“Saved”** message appears. Some settings apply **immediately**, others **at the next restart** (Pinball, native mode).
- **🔄 Save & Restart**: saves, then restarts the DMD. Use it for **Pinball** and for **native Recalbox mode**.
- **▶ Resume DMD**: after a save, the page **copies its message to the DMD screen** and puts it in “pause / configuration” mode. This button makes it **resume its normal display**.

The **colour order** and the **channel change** have their own button: they do not go through **Save**.

<a name="ch9"></a>

## 9 · A block reserved for the Raspberry Pi

On the **Raspberry Pi** version of the DMD, an extra block may appear: **“File names: accents and spaces”**. It says that the **media partition** is in ASCII mode: logos whose name contains an accent or a non-breaking space (some Pinball tables, for example) do not show. The **OK** button switches the partition to **UTF-8**: the screen goes off for about ten seconds, the `/etc/fstab` file is **backed up**, **no file is modified or deleted**. If it fails, the original mount is kept. It only appears on the Raspberry Pi version.

<a name="ch10"></a>

## 10 · Not working?

### The colours are wrong

See section 5, “Colour order”. Choose the order where R is red, G green, B blue, then **Apply and restart**.

### The screen freezes or the web page stops responding

A DMD powered from a PC USB port at **100%** brightness suffers: lower the brightness to 35–50%, or use a stronger 5 V power supply.

### The brightness changes by itself

The **scheduler** is ticked: open **Configure** and check the slots.

### I can no longer find the DMD's address

Untick **silent start** (section 6), restart: the address is shown at startup. See also the guide “Connecting the DMD to Wi-Fi and finding its address”.

### The DMD stayed on a message after saving

It is the “pause / configuration” mode: click **▶ Resume DMD**.

### The Wi-Fi update fails

The DMD keeps its old firmware. Try again, checking the Wi-Fi, or go through USB (**Web Installer**).

### After a channel change, a feature has disappeared

It only exists in the other channel (this is the case for “alpha” features). Go back to the channel that contains it, or wait until it reaches stable.

<a name="ch11"></a>

## 11 · To go further

- Colour order, schedule, physical button: guide “Brightness, schedule and colour order”.
- Choosing between stable and alpha: guide “Stable or alpha channel: which to use?”.
- Native mode features: guide “Scripts or native Recalbox mode: which to choose?”.
- Scheduling **widgets** by time slots: guide “DMD widgets: clock, weather, scores, quotes…”.
