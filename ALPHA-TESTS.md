# 🧪 Alpha test plan

Report each result with **`/alphatest`** on Discord (see the [README](README.md)). ⚠️ = precaution.

## T01 · Panel colour order and live preview (ESP32)  —  *ESP32*

**Steps**

1. DMD web page → **Settings** → *Colour order*.
2. Pick an order in the menu: **the DMD shows R, G, B in large letters, each in its own colour** (30 seconds at most, no restart). With the right order for your panel, R is red, G is green and B is blue; try another order and watch the letters change colour.
3. Choose the order where each letter has its own colour → *Apply and restart*.
4. Watch the boot title / a logo: the colours must be right. Restart once more.

**Expected** : The preview appears at every pick without restarting the DMD and stops after 30 seconds, at the next pick or when you close the page; after applying, the DMD restarts, the colours are right and the chosen order is kept after another restart.

## T02 · Panel colour order and live preview (Raspberry Pi)  —  *Raspberry Pi*

**Steps**

1. Pi web page → **Settings** → *Colour order*.
2. Pick an order in the menu: **the DMD shows R, G, B in large letters, each in its own colour** (30 seconds at most, no restart of the service). The right order is the one where R is red, G green and B blue.
3. Choose it → apply (the service restarts), then check the colours on the panel.

**Expected** : The preview appears at every pick; after applying, the panel comes back with the right colours; the setting survives a Pi reboot.

## T03 · Settings page layout  —  *ESP32 / Pi / Toolkit*

**Steps**

1. Open **Settings** on the ESP32 and on the Pi (phone and PC).
2. Check the sections: *Firmware channel*, *Display* (colour order above brightness), *Startup and modes*.
3. Check that the three buttons (switch channel / apply and restart / configure) have the same size and are aligned.
4. Switch the page language FR / EN / ES.

**Expected** : Same look on both devices, no overlap, texts translated, all controls usable on a phone.

## T04 · Switch channel alpha ↔ stable (ESP32)  —  *ESP32*

**Wait at least 60 seconds of normal running between two switches.**

**Steps**

1. **Settings** → *Switch to channel STABLE…* → confirm.
2. Wait about 1.5 minutes (download, restarts).
3. Check the title on the panel (`STABLE`) and the version on the page.
4. Wait 60 s, then switch back to ALPHA.

**Expected** : Both switches succeed, the web pages come back by themselves, Wi-Fi and settings are kept.

## T05 · Switch channel alpha ↔ stable (Raspberry Pi)  —  *Raspberry Pi*

**Steps**

1. Pi **Settings** → *Switch to channel STABLE…* → confirm.
2. Wait for the service to restart; check the title `Pi STABLE` and the version.
3. Switch back to ALPHA.

**Expected** : The daemon of the chosen channel is installed each time; the Pi never changes channel by itself.

## T06 · Update notices stay in the alpha channel  —  *ESP32 / Pi / Toolkit*

**Steps**

1. Open the web pages (ESP32, Pi) and the toolkit.
2. Read the update banners (firmware, Pi, toolkit).
3. Follow the links.

**Expected** : Banners only mention alpha versions (pre-releases); never a stable number or a stable download.

## T07 · Web pages come back after a firmware update  —  *ESP32*

**Steps**

1. Update the firmware by Wi-Fi (web page or toolkit Mode 14).
2. Wait 1 to 2 minutes without touching anything.
3. Reload the web page.

**Expected** : The pages are back by themselves. If you see the fallback page, report the cause line it shows (screenshot).

## T08 · Settings survive restarts  —  *ESP32*

**Steps**

1. Change a few settings (brightness, language, a widget) and save.
2. Restart the DMD three times (button / power).
3. Check the settings and that it rejoins your Wi-Fi.

**Expected** : Everything is kept; the DMD never falls back to its own access point (AP mode).

## T09 · Change the Wi-Fi network  —  *ESP32*

**Steps**

1. **Network** page → choose or re-enter your Wi-Fi → save.
2. Wait for the reconnection.
3. Reload the Settings page.

**Expected** : The DMD reconnects and the pages load; nothing else is lost.

## T10 · Game GIFs while playing  —  *ESP32 / Pi / Toolkit*

**Steps**

1. Web page *Basic* → enable *Game GIFs while playing*.
2. Re-run **Mode 9** (Recalbox scripts) of the toolkit once.
3. Launch games that have a GIF with the same name as the game (put them in `/gifs_jeux` on the SD card, or let auto mode work).
4. Watch: 1 to 5 GIFs, then the logo; leave a game in demo mode.

**Expected** : Only sure matches are played (never the wrong game); 1 GIF per pass in demo mode; an exclusion file really excludes.

## T11 · Logo customization  —  *Toolkit*

**Steps**

1. Toolkit → *Customize* tab → pick a game.
2. Replace its logo with an image, then with an animated GIF, then with a text card.
3. Use *Cancel* (back to the previous version, then the original), *Restore my logos*, and the zip backup / restore.
4. Repeat on the SD card and on a Raspberry Pi over Wi-Fi if you have one.

**Expected** : The logo changes on the DMD, every cancel returns what it should, nothing is lost.

## T12 · Target badge and Playlist over Wi-Fi  —  *Toolkit*

**Steps**

1. Open the toolkit with a card inserted, then with a Pi on the network.
2. Check the target badge (ESP32 / Pi) and the greyed-out modes.
3. *Playlist* tab: write to the card, then over Wi-Fi to a Pi without a card (seasonal playlists too).

**Expected** : The right target is preselected, inapplicable modes are greyed out, playlists arrive on the device.

## T13 · Installation tab (Mode 1, guided)  —  *Toolkit*

**Steps**

1. Toolkit → *Installation* tab: the **home page** shows two cards, *With a Recalbox* and *Without a Recalbox*, the DMD choice (**ESP32** or **Raspberry Pi**) and what you need at hand. Check that the Recalbox is found (also when renamed).
2. Pick a path and start: the panel asks every question **inside itself** (no separate window, buttons always visible at the bottom): games folder, systems and Recalbox version, Pi settings (Pi only), themes, quotes, own GIFs and playlists, microSD card.
3. Read the microSD size advice (8 GB minimum for the ESP32), then let the install run: the steps and their progress are shown one by one.
4. ESP32: at the end, copy to the microSD card **in the panel** (replace / keep existing files / later), then press *Finish*. Pi: let the card be written (administrator prompt).
5. Repeat with the other DMD choice (ESP32 / Pi) and, if you can, with *Without a Recalbox*.

**Expected** : The Recalbox is detected; no question opens a separate window; lists scroll on their own while the buttons stay visible; Next / Continue refuse an invalid ROMs folder; the copy to the card completes inside the panel and *Finish* returns to the home page (never to the old technical form).

## T14 · Format an SD card as FAT32  —  *Toolkit*

**⚠️ This ERASES the card. Use a spare card, never one you need.**

**Steps**

1. Insert a spare card (ideally larger than 32 GB).
2. Toolkit → Mode 1 → SD card window → *Format as FAT32…*.
3. Accept the administrator prompt and the two confirmations that name the drive.
4. Put the card in the DMD and check that it boots.

**Expected** : Only removable cards are offered; the card is formatted in FAT32 and works in the DMD.

## T15 · Compatibility notices (⚠ badge) in the toolkit  —  *Toolkit*

**Steps**

1. Put one DMD on the STABLE channel (T04).
2. Open the alpha toolkit with that DMD reachable.
3. Look at the target banner: a **⚠ badge** appears (no pop-up at start-up). Click it.

**Expected** : The badge only appears for a real mismatch. The details name the DMD and the Recalbox concerned; each problem is followed by its own **→ Solution** and button.

## T16 · Pi update button stays on alpha  —  *Raspberry Pi*

**Steps**

1. On the Pi (alpha) web page, use the update button when a new alpha daemon is announced.
2. Check the version and the title afterwards.

**Expected** : The Pi stays on alpha (`Pi ALPHA`), never installs a stable daemon.

## T17 · Recalbox themes (Modes 12 / 13)  —  *Toolkit*

**Steps**

1. Run Mode 12 or 13 on a Recalbox alpha.
2. Check that the default Recalbox theme logos are not overwritten by an old conversion.
3. Re-download a theme: stale files should disappear.

**Expected** : The default theme stays up to date with the Recalbox alpha; no stale leftovers.

## T18 · Accented file names (UTF-8 media partition)  —  *Raspberry Pi*

**Steps**

1. On a Pi whose media partition is still mounted in ASCII mode (a card made before daemon 3.88), open **Settings**: an announcement with an **OK** button appears.
2. Press **OK**: the DMD goes dark for about ten seconds, then comes back.
3. Put a logo whose file name has an accent or a non-breaking space (for example a Visual Pinball table) in the Pi's logos and check that the DMD displays it.
4. Alternatively let the toolkit's **Mode 17** do it: it switches the partition by itself and says so in its log.

**Expected** : After the switch accented names are found; `/etc/fstab` is backed up and no file is modified or deleted. A brand-new card is already mounted in UTF-8 (nothing to switch).

## T19 · Mode 17 and Mode 1 on a Raspberry Pi card  —  *Toolkit*

**Use a spare card: Mode 1 erases it (unless you keep the media partition).**

**Steps**

1. Mode 1 (target Raspberry Pi) on a card that was **already used**: the write must complete and the verification pass (no « Bad file descriptor »).
2. On a Pi in ASCII mode, run **Mode 17**: the log announces the switch to UTF-8 and ends with a success message.
3. Re-run Mode 17: nothing more to do, no error.

**Expected** : The card is written and verified; the media partition ends up in UTF-8 and stays so; the toolkit never announces a success that did not happen.

## T20 · Game GIFs: « Rebuild snapshot » button  —  *Toolkit*

**On the SD card or the Pi, the rebuild only rewrites `custom/games.json`; no other file is touched.**

**Steps**

1. Open the **Game GIFs** page (Customization tab) on a card or a Pi that has **no snapshot** (or after a Mode 1 that showed « snapshot missing »): an information message announces the automatic rebuild.
2. When asked, **confirm or pick the Recalbox ROMs folder** (the one holding the systems' `gamelist.xml`): the snapshot is rebuilt, the list of systems and games appears and the date of the last Mode 1 is shown in the « All » view.
3. With a **Pi** as source (daemon 4.01 or later), check the snapshot is sent over Wi-Fi (success message). Then click **Rebuild snapshot** again by hand: the ROMs folder is asked again, no error.
4. Check that the page buttons follow the toolkit theme (light and dark).

**Expected** : The snapshot is rebuilt without redoing Mode 1, from the ROMs folder you chose; no error, no other file modified. Text cards marked by a real Mode 1 are not recovered (expected).

## T21 · Advanced tab (home, tools inside the page, tab lock)  —  *Toolkit*

**Mode 11 sends 600 GIFs to the DMD / card.**

**Steps**

1. *Advanced* tab: home by purpose (6 groups). Try the search (*cache*, *14*), the filters, the ESP32 / Pi target and the mouse wheel: the theme image must not move.
2. Open a card: only the tools of the same group on the left, *‹ All tools* to go back. **Mode 10**: gallery opens straight away; pick an image, then *Import my image…*.
3. Start **Mode 11** (600 GIFs): you stay on the page (no jump to Logs); another tab is refused, only Logs opens; an alert or error makes Logs blink.
4. Tools **inside the page** (no window): 14, 15, 19, 16 / 17. Pi on **Ethernet** (and Wi-Fi): found, counted once.
5. Modes 3 / 18 with a wrong Recalbox version: a clear alert.

**Expected** : Cards follow search, filters and target; background still; everything opens inside the page; never a switch to Logs; other tabs locked during a task; Logs blinks; Pi counted once.

## T22 · Mode 1: version check, logos by name  —  *Toolkit*

**Mode 1 rewrites the logos of the DMD card / Pi; the Recalbox gamelists are only read.**

**Steps**

1. Installation tab → Mode 1 with your **real** Recalbox version in the selector: no alert (or only a « scrape first » advice if few games are scraped).
2. Run it again with a **wrong** version (for example 9.x on a 10.1 scrape): an alert proposes the right version; *Yes* switches it and continues.
3. If you have one: a gamelist rewritten by an older Recalbox (Recalbox 9.x sharing the ROMs folder) — `<logo>` tags gone but `media/wheels` still full. The toolkit explains that the gamelist was rewritten, keeps 11.x-10.1 and never proposes *legacy*.
4. After Mode 1, look in Logs for « logo found by its name » lines and check a few of those logos on the DMD.

**Expected** : Right version: silent. Wrong version: the right one is proposed. Rewritten gamelist: logos taken from media/wheels by name (only when the name is unique, otherwise a text card), never a wrong game's logo.

## T23 · Responsive web pages, GIF folder deletion  —  *ESP32 / Pi / Toolkit*

**Delete only a test folder you created for this test.**

**Steps**

1. Open the DMD web page and move quickly between pages for a few minutes (Settings, Media, Playlists, back, reload): no page stuck on a blue background or loading forever.
2. Change a few settings (theme, language, region), restart: every setting is kept.
3. Media page: create a test folder with a few GIFs, add it to a playlist, then **delete the folder**: no restart, the playlist loses only those lines and still plays.
4. Toolkit → *Diagnostic* report: the « abandoned page sends » section appears (zero or a few interruptions is normal).

**Expected** : Pages always answer; settings survive restarts; deleting a folder never restarts the DMD nor empties a playlist; the diagnostic report shows the send counters.

## T24 · Commented config.ini (readable by hand)  —  *ESP32 / Pi / Toolkit*

**Copy config.ini somewhere safe before editing it by hand.**

**Steps**

1. DMD web page → change one setting (for example the brightness) and press **Save** on any page that has a Save button. Wait for the confirmation.
2. Take the SD card out and open `config.ini` in a text editor (Notepad): it starts with a header (lines beginning with `#`), then each group of settings has a short title; the clock themes and the widget numbers are listed. The `key=value` lines are still there.
3. Edit one value by hand (for example `brightness=30`), keep the `#` lines, put the card back and restart the DMD: the new value is used. Do not put `#` or `;` inside a value (a Wi-Fi password with one of them is cut).
4. Press **Save** again on the web page: your own comments are replaced by the firmware ones (expected), your values are kept. Check that the `rgb_order=` line (and `boot_anim_ver=` if you have a boot animation) is still in the file after the save.
5. If you can: toolkit **Mode 1** on a new SD card → the `config.ini` it prepares starts with the same header.

**Expected** : config.ini is readable and explained by comments; every value and the behaviour of the DMD are unchanged; a hand edit is taken after a restart; a web save keeps your values and the `rgb_order=` line; Mode 1 writes the header.

## T25 · Text cards in the colours of the active theme  —  *ESP32 / Pi / Toolkit*

**Steps**

1. You need ESP32 firmware 4.40 (or Pi daemon 4.06) and toolkit 253125.
2. You need at least two themes on the DMD, including `recalbox-next` (already installed ones are fine). Run **Mode 18** (text cards only). ESP32: copy to the card, **overwriting** the files; Raspberry Pi: the toolkit sends everything over Wi-Fi.
3. In Recalbox, select a game that has no logo: the DMD shows its name.
4. Change the Recalbox theme and select that game again: the card takes the colour of the new theme, with no restart and no regeneration (it may stay the same if both themes give that system a close colour; try another system).
5. Select a game that has a real logo: the logo is unchanged.

**Expected** : Text cards stay readable and follow the theme; real logos and your own images are never recoloured; no restart, no black screen.

## T26 · Brightness preview and brightness at start-up  —  *ESP32 / Pi / Toolkit*

**Steps**

1. You need ESP32 firmware 4.42 (or Pi daemon 4.08).
2. Open the DMD web page, Settings page, and move the Brightness slider: the DMD plays the start-up animation at the chosen brightness.
3. Click Save: the DMD returns to the configuration screen and keeps the saved value.
4. Move the slider again, then open another page of the web configuration: the animation stops.
5. Move the slider again and leave it alone: the animation stops after about 30 seconds.
6. ESP32 only: set a low brightness (for example 10 %), save, then restart the DMD: the start-up logo and the screen use that brightness straight away.

**Expected** : The animation only appears while adjusting the brightness and always gives the screen back; the saved brightness is used from start-up; no restart, no black screen.

## T27 · Widget scheduling  —  *ESP32*

**Steps**

1. Firmware 4.46 (or Pi daemon 4.11) is required.
2. DMD web page → **Widgets** → *Widget scheduling*.
3. Give one widget a time window that does **not** include the current time, then save.
4. Watch a full round of widgets, then change the window so that it includes the current time.

**Expected** : Outside its window the widget is never shown; inside it, it is shown again. The setting survives a restart.

## T28 · RetroAchievements and display delay (Raspberry Pi)  —  *Raspberry Pi*

**Steps**

1. You need Pi daemon 4.12, the Recalbox scripts bundle **17** (toolkit **Mode 9**, then restart the Recalbox) and a RetroAchievements account set in Recalbox.
2. Recalbox: set the **ZeDMD WiFi** address to the DMD address, then restart the Recalbox (also after restarting the DMD alone). DMD web page → **Settings**: tick in-game achievements **with EmulationStation alerts**; under the box it must say that EmulationStation is connected.
3. Launch a game that has achievements and unlock one (the first level of a game you have not played yet is the easiest). Look at the DMD.
4. **Delay**: count the seconds between the achievement popup on the TV and the alert on the DMD. Do it for **2 or 3 achievements**, one of them after 10 minutes of play.
5. Untick the alerts option (keep in-game achievements), unlock another one: it must show as **text**.

**Expected** : Every achievement shows **complete** (badge and text, never empty or cut), within about **2 seconds** of the TV popup, then the screen goes back to the game. In the report give the delay in seconds; if it is over 3 seconds, say whether it went away after restarting the DMD and attach a `/diag` log.

## T29 · RetroAchievements and display delay (ESP32)  —  *ESP32*

**Steps**

1. You need ESP32 firmware 4.47, the Recalbox scripts bundle **17** (toolkit **Mode 9**, then restart the Recalbox) and a RetroAchievements account set in Recalbox.
2. Recalbox: set the **ZeDMD WiFi** address to the DMD address, then restart the Recalbox (also after restarting the DMD alone). DMD web page → **Settings**: tick in-game achievements **with EmulationStation alerts**; under the box it must say that EmulationStation is connected.
3. Launch a game that has achievements and unlock one (the first level of a game you have not played yet is the easiest). Look at the DMD.
4. **Delay**: count the seconds between the achievement popup on the TV and the alert on the DMD. Do it for **2 or 3 achievements**, one of them after 10 minutes of play.
5. Untick the alerts option (keep in-game achievements), unlock another one: it must show as **text**.

**Expected** : Every achievement shows **complete** (badge and text, never empty or cut), within about **2 seconds** of the TV popup, then the screen goes back to the game. In the report give the delay in seconds; if it is over 3 seconds, say whether it went away after restarting the DMD and attach a `/diag` log.

## T30 · Several time windows per widget  —  *ESP32 / Pi / Toolkit*

**Steps**

1. You need ESP32 firmware 4.52 or Pi daemon 4.20.
2. DMD web page → **Widgets** → *Widget scheduling*. Tick *Limit* on one widget, then press **+ Add a range** twice: the button disappears at 3 windows (maximum).
3. Give the 3 windows different hours and days: one that **includes the current time**, two that do not. Save.
4. Watch a full round of widgets: the widget must be shown. Then change the window that matched so that **none** includes the current time: the widget must no longer be shown.
5. Remove a window with the ✕ button, save, reload the page: the remaining windows are still there. Restart the DMD: they are still there too.

**Expected** : The widget is shown as soon as **any one** of its windows includes the current time, and never otherwise. 3 windows at most. The windows survive saving, reloading the page and a restart.
