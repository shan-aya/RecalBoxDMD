# 11. 🖥️ Scripts or Recalbox native mode: which one to choose?

**🇬🇧 English** · [🇫🇷 Français](recalbox-native-mode.fr.md) · [🇪🇸 Español](recalbox-native-mode.es.md)

> There are two ways to link the Recalbox to the DMD. With the **scripts**, the DMD keeps its features and the Recalbox tells it what is going on. With the **native mode**, the Recalbox draws the screen itself and the DMD only displays. **If in doubt, keep the scripts.**

▶️ **Watch the video**: <https://youtu.be/vLLwTVWQPJs?t=573>

> The native mode is an **option**, offered to stay compatible with the way Recalbox itself handles a DMD.

<a name="ch1"></a>

## 1 · Compare

| | Scripts (Mode 9) | Native mode |
|---|---|---|
| Who draws the screen | the DMD | the Recalbox (EmulationStation) |
| Recalbox | versions supported by the toolkit | Recalbox 11 |
| Playlist, clock, widgets | yes | no |
| Hi-scores | the DMD's own | the ones the Recalbox publishes |
| The DMD's game info and RetroAchievements | yes | no |
| Web page, Wi-Fi, update | yes | yes |
| To install on the Recalbox | the scripts | nothing, one setting |

<a name="ch2"></a>

## 2 · Turn on native mode

![The Native Recalbox mode section](img/recalbox-natif/en/natif.png)

1. Give the DMD a **fixed address** (Wi-Fi sheet).
2. DMD web page → **⚙ Settings** → tick **Native Recalbox mode** and confirm.
3. Click **Save & Reboot**.
4. On Recalbox 11: **Main menu** (Start) → **Advanced settings** → **DMD settings**. Leave **DMD marquee** ON and type the DMD's address in **ZEDMD WIFI ADDRESS**.

![The DMD settings menu of Recalbox 11](img/recalbox-natif/en/rb_options_dmd.png)

The Pinball and RetroAchievements alerts boxes are greyed out: they keep their value.

<a name="ch3"></a>

## 3 · What changes

- The **hi-scores** stay displayed: they are the ones the Recalbox publishes.
- The physical button only keeps brightness, screen off, the info screen, the config URL, the diagnostic and maintenance.
- The scripts' commands are ignored.

<a name="ch4"></a>

## 4 · Go back to the scripts

1. Web page → **Settings** → untick **Native Recalbox mode**.
2. **Save & Reboot**.

Your settings (clock, brightness, playlist) are back.

<a name="ch5"></a>

## 5 · 🥧 On a Raspberry Pi

Have an ESP32? Skip to the next part.

- Native mode works too: same box in **Settings**, same menu on the Recalbox.
- The Pi shows the last image it received again at startup.

<a name="ch6"></a>

## 6 · It does not work?

### The screen stays blank

1. Is the address typed on the Recalbox the DMD's, and has it not changed?
2. Did the DMD restart after you ticked the box?

### Update impossible (`echec:heure`)

Only with firmware 3.84 or older: untick native mode, restart, update, then tick it again.
