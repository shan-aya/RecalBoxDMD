# 10. 🌐 The DMD web page: the guided tour

**🇬🇧 English** · [🇫🇷 Français](page-web.fr.md) · [🇪🇸 Español](page-web.es.md)

> The DMD is set up from a browser, on a phone or a PC, with nothing to install. Type its **IP address** (shown at startup). The page exists in French, English and Spanish (list at the top right). This guide goes through the eight pages, one by one.

▶️ **Watch the video**: <https://youtu.be/vLLwTVWQPJs?t=370>

<a name="ch1"></a>

## 1 · The home page

![The home page of the web page](img/page-web/en/accueil.png)

| Page | What you set there | Details |
|---|---|---|
| ⚙ Settings | firmware version and channel, colours, brightness, startup, pinball, native mode | chapter 5 |
| 💡 Display | hi-score, game info, achievements, sleep, Recalbox theme | chapter 6 |
| 💿 Playlist | default playlist, random playback, creation, seasons | chapter 7 |
| 📶 Wi-Fi | network, fixed address, Recalbox addresses | chapter 8 |
| ✨ Widgets & Clock | clock, weather, scores, quotes | chapter 9 |
| 💿 Media | GIF folders and file upload | chapter 10 |
| 🔘 Button | actions of the physical button | chapter 11 |
| 🩺 Diagnostics | quality of the Wi-Fi and of the link | chapter 12 |

A row of buttons at the top of every page lets you move from one to another.

<a name="ch2"></a>

## 2 · While you are setting things up

The DMD screen goes into **configuration mode**: the playlist stops. Some settings have a live preview (brightness, colours, clock).

<a name="ch3"></a>

## 3 · Saving

| Button | Effect |
|---|---|
| **Save** | keeps the settings |
| **Save & Reboot** | keeps them and restarts, for what only applies at startup |
| **Reboot** | restarts |
| **▶ Resume DMD** | leaves configuration and restarts the display |

Changes made on several pages stay pending and are sent **together** at the first **Save**. If you click **Resume DMD** without having saved, a box offers to save, to leave anyway or to cancel.

<a name="ch4"></a>

## 4 · Good habits

- **One tab** at a time: the DMD only serves one connection.
- No bursts of reloads.
- Slow page: wait, then try once more.

<a name="ch5"></a>

## 5 · Settings

![The Settings page](img/page-web/en/reglages.png)

- **Firmware channel**: the installed version, and a button to switch from the **stable** version to the **alpha** version (and back). The DMD downloads the firmware of the other channel, then restarts.
- **Display**: the **colour order** (see the brightness and colours sheet), the **brightness** with a live preview on the DMD, and the **brightness scheduler** (tick the box, then **Configure**).
- **Startup and modes**: **silent boot** (the DMD does not show its address at startup), **Pinball mode (VPX)**, and **ES RetroAchievements alerts** (experimental).
- **Native Recalbox mode**: the box that switches from the scripts to the native mode (see the “Scripts or native mode” sheet).

At the top of the page, a banner also tells you about a new firmware version and offers to install it over Wi-Fi.

Details: [Brightness, schedule and colour order](luminosite.md) · [Scripts or native mode](recalbox-native-mode.md).

<a name="ch6"></a>

## 6 · Display

![The Display page](img/page-web/en/affichage.png)

- **Hi-score / Info / RetroAchievements**: for each kind of content (hi-score, game info, description, achievements), two boxes: **In-game** and **Browsing** (when you browse the games). The Recalbox decides when to send: these boxes only **allow** or not each kind of content. Three sliders set the **in-game repeat**, the **browse repeat** (“every 3 cycles”, for example) and the **dwell delay** before showing when you stop on a game.
- **Recalbox sleep**: what the DMD shows during the Recalbox's “game” sleep modes. Ticked (**Game demos**, **Game video clips**), the game logo shown during sleep is followed. Unticked, the DMD plays its playlist and its widgets or clock.
- **Recalbox theme**: **Follow the Recalbox theme** (the DMD shows the system logos of the theme chosen in the Recalbox, if they are on the SD card; unticked, it always uses the default logos), **Language first** for a theme without a variant, and **Real console logos** (choice of the themes to use).

<a name="ch7"></a>

## 7 · Playlist

![The Playlist page](img/page-web/en/playlist.png)

- **Default playlist** and **Random playback**. Choosing a playlist automatically turns on the “GIF playlist” background of the Widgets page.
- **Playlist management**: tick GIF folders, give a **name**, then **Generate playlist**. You can also **edit** an existing playlist or **delete** it. Creation is meant for folders that hold few files; for large folders, use the toolkit on the PC.
- **Seasonal playlists**: a playlist tied to a period that repeats every year (calendar holidays or free dates). **Exclusive**, it replaces the default playlist; **mixed**, it is added to it. **+ Add a period**, then **Save periods**.

<a name="ch8"></a>

## 8 · Wi-Fi

The Wi-Fi page is where you choose the network, set an address and enter the Recalbox addresses. It is described in detail in [Connect the DMD to Wi-Fi](wifi-dmd.md), which also shows a capture of the page.

<a name="ch9"></a>

## 9 · Widgets & Clock

![The Widgets & Clock page](img/page-web/en/widgets.png)

The DMD plays a **sequence** each time the cycle fires: a **main slot** (a single item among those set “in place of”), then the items set “in addition to”. The clock is a widget like the others.

- **Background**: the GIF playlist, or the widgets alone (no GIF is played then).
- **Cycle trigger**: every N GIFs, or every N minutes.
- **The widgets**: clock, date, ephemeris, countdown, weather, live scores, ambience (decorative animations), quotes, and three widgets fed by the Recalbox: challenge, rewards and health. Each has a mode (disabled, “in place of”, “in addition to”), a duration, a **Preview** button on the DMD and, depending on the widget, a settings button (**Clock settings**, **Place**, **Events**, **Teams**, **Quotes**).
- **Widget scheduling**: choose the days and hours each widget is shown. **Reset widget durations** restores the original durations.
- At the bottom, a **cycle** summary shows what will be played.

Each widget has its own sheet.

<a name="ch10"></a>

## 10 · Media

![The Media page](img/page-web/en/media.png)

- **Folders (/gifs/)**: the list of the SD card's GIF folders. Tick some to **delete** them.
- **GIF Upload**: send `.gif` files from the browser into an existing folder, or into a new folder whose name you type. It is meant for a few files: for many files, the speed is slow and there is a risk of write errors, use the toolkit.

<a name="ch11"></a>

## 11 · Button

![The Button page](img/page-web/en/bouton.png)

To enable the **physical button**: the **Enabled** box, the **pin (GPIO)** (21 by default), then the action of each gesture (**short press**, **double press**, **long press**, **very long press**) and the thresholds in milliseconds (1500 and 10000 by default). A pin change requires a restart. All the wiring and the actions are in [The physical button](physical-button.md).

<a name="ch12"></a>

## 12 · Diagnostics

The **Diagnostics** page gives the quality of the Wi-Fi (signal), of the link with the Recalbox (address, losses, latency, jitter) and the state of the system, with a **report** to generate, copy or download when asking for help. It is described with its capture in [Connect the DMD to Wi-Fi](wifi-dmd.md), chapter “Check the link”.

<a name="ch13"></a>

## 13 · 🥧 On a Raspberry Pi

Have an ESP32? Skip to the next part.

- These are the same pages.
- The update is done from **Settings** → **Update now** (about 1 minute, automatic return to the old version if the startup fails).

<a name="ch14"></a>

## 14 · It does not work?

### The DMD shows nothing any more

That is configuration mode: click **▶ Resume DMD**.

### The page does not open

Check that you are on the same network as the DMD, and that its address has not changed.
