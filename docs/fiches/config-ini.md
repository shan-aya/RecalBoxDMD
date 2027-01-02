# 33. 📄 config.ini: the settings on the SD card

**🇬🇧 English** · [🇫🇷 Français](config-ini.fr.md) · [🇪🇸 Español](config-ini.es.md)

> All the DMD's settings are stored in a single text file, **`config.ini`**, at the root of the microSD card. It is commented line by line. This guide explains its structure, each group of settings, what to edit by hand and what to leave alone. (Valid for ESP32 stable firmware 4.45; for the Pi, see the end of the guide.)

▶️ **Watch the video**: <https://youtu.be/hFFyOSV0ZAo?t=111>

> Most settings are much easier to change from the DMD's web page (guides “Settings page”, “Wi-Fi page”, “Widgets”…). The file is mostly for **troubleshooting**, for **copying a configuration** from one DMD to another, and for a few settings that have no box on the web page.

*The screenshots of the file are in French: the comments of `config.ini` are written in French by the firmware, in every language.*

## 1 · Editing it by hand

1. Turn the DMD off, remove the microSD card, put it in the PC.
2. Open `config.ini` with Notepad (not with Word).
3. Change the value you want, save.
4. Put the card back and power on. **A change made by hand is only read at startup**: if you make it while the DMD is on (over Wi-Fi for example), restart it afterwards.

The file's rules:

- A line starting with `#` is a comment, ignored.
- `1` = enabled, `0` = disabled.
- One line = `name=value`, with no spaces around the `=`.
- **Use neither `#` nor `;` in a value**, Wi-Fi password included: everything after it would be ignored.
- The file is plain text, with no accents in the comments (this is intentional).

![Start of config.ini: the header, the language, the brightness](img/config-ini/fr/config_entete.png)

The header you see here is the one the DMD writes itself. It recalls the rules above.

## 2 · What the web page does to the file

At every save from the web page, the file is **rewritten entirely**:

- the **values are kept**;
- your **comments are replaced** by the DMD's;
- the **lines the page does not know are deleted**.

Consequence: if you add a personal line by hand, it will disappear at the next web save. “Usage” settings (for example `recalbox_ip`, `mqtt_event_topic`) are known and kept.

Some settings (the “targeted” ones, such as choosing a playlist or a clock theme from the screen or the toolkit) rewrite **only their line**: the rest of the file and its comments stay intact.

## 3 · The settings, group by group

The groups are in this order in the file. The **“by hand”** settings are the ones you can change. Those marked **“automatic memory”** are written by the DMD to remember something: **do not edit them**.

### Info, language, brightness

| Key | Values | Role |
|---|---|---|
| `info` | 0 / 1 | Shows the game information on the screen. |
| `language` | `fr`, `en`, `es` | Language of the web page and of the DMD's texts. |
| `brightness` | 0 to 100 | Brightness in percent. Applied from startup, before the launch animation (fixed in 4.33). |

### Recalbox features (what is shown during games and browsing)

Each feature has two switches: **`_ingame`** (during a game) and **`_browse`** (while you browse the games list).

| Keys | Role |
|---|---|
| `feat_hiscore_ingame` / `feat_hiscore_browse` | High scores. |
| `feat_info_ingame` / `feat_info_browse` | Game sheet (name, system, year…). |
| `feat_description_ingame` / `feat_description_browse` | Game description text. |
| `feat_ra_ingame` / `feat_ra_browse` | RetroAchievements. |
| `feat_ra_window` | RetroAchievements alerts (Settings page option, “Startup and modes” block). |
| `feat_vpinball_dmd` | Pinball mode (VPX): the screen follows the pinball's DMD. |

Pace of the screen rotation:

| Key | Values | Role |
|---|---|---|
| `feat_repeat_cycles` | 0 to 20 | How many times the game screens repeat during a game. |
| `feat_repeat_browse_cycles` | 0 to 20 | Same while browsing. |
| `feat_dwell_seconds` | 3 to 30 | How long each screen is shown, in seconds. |

### Following the Recalbox

| Key | Role |
|---|---|
| `feat_demo_follow` | The DMD follows the Recalbox demo mode / screensaver (“Follow the Recalbox” block of the web page). |
| `feat_clip_follow` | It follows the Recalbox video clips. |
| `feat_theme_follow` | It follows the Recalbox theme. |
| `feat_lang_priority` | Gives priority to the Recalbox's language over `language`. |
| `recalbox_native_mode` | Native Recalbox mode (Settings page option; see the guide “Native Recalbox mode”). Restart required. |

### System logos

| Key | Role |
|---|---|
| `feat_reels_mode` | Display mode of the system logos (see the guide “System logos”). |
| `reels_auto_new` | Automatically adds new logo sets. |
| `reels_themes` | Active logo sets. |
| `reels_seen` | **Automatic memory**: logo sets already seen. |

### Playlist

| Key | Role |
|---|---|
| `playlist` | Chosen playlist. |
| `random` | Random playback (see the guide “Playlists”). |
| `playlist_last` | **Automatic memory**: last playlist played. |

### Wi-Fi, fixed IP

![Anonymity, Wi-Fi, fixed IP, MQTT (illustration values)](img/config-ini/fr/config_wifi_mqtt.png)

| Key | Role |
|---|---|
| `wifi_enabled` | 1 = Wi-Fi is on. |
| `wifi_ssid` | Name of your network. |
| `wifi_password` | Password, **in clear text**. |
| `wifi_static_enabled` | 1 = fixed IP, 0 = address given by the router (DHCP). |
| `wifi_static_ip`, `wifi_gateway`, `wifi_subnet`, `wifi_dns1`, `wifi_dns2` | Fixed address, gateway, mask, DNS. Read only if the fixed IP is on. |
| `bluetooth_enabled`, `bluetooth_name` | Bluetooth and its name. |

> ⚠️ The values in the image (MonReseau, 192.168.1.50…) are examples. Yours are those of your network.

### Link with the Recalbox (MQTT)

| Key | Role |
|---|---|
| `recalbox_ip` | Address of the main Recalbox. |
| `recalbox_ips` | List of known Recalboxes (several, separated by commas; see “Several Recalboxes”). |
| `recalbox_target` | Number (starting at 0) of the Recalbox followed in this list. |
| `mqtt_event_topic` | MQTT topic listened to. **No field on the web page**: it is only changed here, and almost never. |

### Clock `[CLOCK]`

| Key | Role |
|---|---|
| `CLOCK_ENABLED` | Clock on. |
| `CLOCK_THEME` | `-1` = random; otherwise 0 Tetris, 1 Pac-Man, 2 Space Invaders, 3 Pong, 4 Neon, 5 Plasma, 6 Life, 7 Stars, 8 Rain. |
| `CLOCK_THEMES_MASK` | Which themes enter the random draw (511 = all 9). |
| `CLOCK_NEON_STYLE` | Variant of the Neon theme, 0 to 3. |
| `CLOCK_INTERVAL` / `CLOCK_INTERVAL_MIN` | How often the clock appears (see the guide “Clocks”). |
| `CLOCK_DURATION` | How long the clock is shown. |
| `CLOCK_COLOR` | Colour `#RRGGBB`, or empty for the theme's colour. |
| `CLOCK_ANIM_0` to `4`, `CLOCK_DIGIT_0` to `4` | Animations and digits of the themes that offer them. |
| `TZ` | Time zone in POSIX format (e.g. `CET-1CEST,M3.5.0,M10.5.0/3` for France). |
| `CLOCK_SCHEMA` | **Do not touch** (format version). |

### Physical button `[BUTTON]`

`BTN_ENABLED`, `BTN_PIN` (pin), `BTN_ACT_SHORT` / `DOUBLE` / `LONG` / `VLONG` (action of a short, double, long, very long press), `BTN_LONG_MS` and `BTN_VLONG_MS` (durations in milliseconds). See the guide “Brightness, schedule and colour order” for the button's use.

### Brightness schedule

`BRIGHT_SCHED_ON` (1 = on) and `BRIGHT_SCHED` (the time ranges and their brightness).

### Widgets `[WIDGETS]`

| Key | Role |
|---|---|
| `WIDGET_MODE_i` | For each widget *i*: 0 off, 1 replaces the clock, 2 in addition to the clock. |
| `WIDGET_DUR_i` | Duration of widget *i*. |
| `WIDGET_WIN_i` | Activation periods: up to 3 ranges `hh:mm-hh:mm` and the days (1 = Monday to 7 = Sunday). |
| `WIDGET_BG` | 0 = widgets are interleaved in the playlist; 1 = widgets only. |
| `WIDGET_TRIGGER`, `WIDGET_MAIN_ORDER`, `WIDGET_ADD_MODE`, `WIDGET_ADD_COUNT` | When and in what order they appear. |
| `WIDGET_LAT`, `WIDGET_LON`, `WIDGET_PLACE` | Weather location. |
| `WIDGET_SPORTS_LEAGUES` (3 max), `WIDGET_SPORTS_TEAMS` (4 max), `WIDGET_SPORTS_NEXT` | Live scores. |
| `WIDGET_AMB`, `WIDGET_AMBC_n_a/b`, `WIDGET_LIQ_OBJ`, `WIDGET_LAVA_OIL/WAX` | Ambience and lava lamp. |
| `WIDGET_EV_n` | Countdown event: `name|date|yearly|active`. |
| `WIDGET_QTHEME` | Quotes theme. |

Widget numbers: 0 clock, 1 date, 2 ephemeris, 3 countdown, 4 ambience, 5 weather, 7 quotes, 8 challenge, 9 rewards, 10 health, 11 live scores (6 is reserved).

### Seasonal playlists

One line per holiday, in the format: `fete=…|start=MMDD|end=MMDD|playlist=…|mode=…` (start and end of the period, playlist to play). They are set from the web page or the toolkit.

### Anonymous census

| Key | Role |
|---|---|
| `anon_stats` | 1 (default): the anonymous signal is sent; 0: nothing is sent. See the guide “Anonymous census”. |

### Automatic memory (do not edit)

These lines let the DMD remember its state: `theme_last`, `lang_last`, `region_last`, `last_date`, `rgb_order`, `boot_anim_ver`, `boot_ver_<holiday>`, `boot_anim_try`, `boot_anim_tryfw`, `boot_anim_tryday`, `ota_last`.

### The last line: `first_boot`

`first_boot` is always **the last line** of the file. It acts as a marker: as long as the file is not complete, the DMD does not consider it valid. Do not move it.

## 4 · How the DMD protects this file

- **Safe writing**: the file is first written under a temporary name, then replaces the old one. A power cut in the middle of a save does not leave it half-written.
- **Backup copy**: a `config.bak` copy is made on the card (once per startup, only if a Wi-Fi is set). If `config.ini` is missing or almost empty (under 100 bytes) at startup, the DMD **restores** the copy.
- **No default re-creation**: as long as `config.bak` exists, a missing `config.ini` is not re-created “from scratch”.
- **Targeted settings**: an isolated setting rewrites only its line, comments kept.

## 5 · Something not working?

### My change is not taken into account

Restart the DMD: the file is only read at startup. Also check that there is neither `#` nor `;` in the value, and that the line is really `name=value` with no space.

### The lines I added have disappeared

Normal: a save from the web page rewrote the file (see § 2).

### Can I share my config.ini?

**Not as is**: it contains your Wi-Fi name and your **password in clear text**. Erase `wifi_ssid`, `wifi_password` (and your IP addresses) before sending it on Discord or to support.

### Does the Pi have a config.ini?

Yes, the Pi has its own `config.ini`, in the same spirit but **in the DMD program folder on the Pi**, not on a screen microSD card. The easiest way to change it is the DMD web page or the toolkit.
