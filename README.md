<p align="center"><img src="medias/branding/shan_aya_logo.png" width="260" alt="Shan_ayA logo"></p>

<h1 align="center">RecalBoxDMD — RawEdition</h1>

<p align="center">
  <b>A real LED marquee for your Recalbox arcade cabinet.<br>Every game's logo lights up in 15 ms — even with a 30,000-game MAME fullset.</b>
</p>

<p align="center">
  <img alt="Firmware: v4.59" src="https://img.shields.io/badge/firmware-v4.59-blueviolet.svg">
  <img alt="PC tool: v253132" src="https://img.shields.io/badge/PC%20tool-v253132-blueviolet.svg">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-green.svg"></a>
  <img alt="Platforms: ESP32 and Raspberry Pi" src="https://img.shields.io/badge/platforms-ESP32%20%7C%20Raspberry%20Pi-blue.svg">
  <img alt="Panel: HUB75 128x32" src="https://img.shields.io/badge/panel-HUB75%20128x32-blue.svg">
  <img alt="Recalbox: 11 / 10.x / 9.x / legacy" src="https://img.shields.io/badge/recalbox-11%20%7C%2010.x%20%7C%209.x%20%7C%20legacy-orange.svg">
  <img alt="UI languages: FR EN ES" src="https://img.shields.io/badge/UI-FR%20%7C%20EN%20%7C%20ES-purple.svg">
  <a href="https://discord.gg/CYAyGJSvp4"><img alt="Join the Discord: help and community" src="https://img.shields.io/badge/Discord-join%20the%20community-5865F2?logo=discord&logoColor=white"></a>
  <a href="https://buymeacoffee.com/shan_aya"><img alt="Support the project: Buy Me a Coffee" src="https://img.shields.io/badge/Buy%20Me%20a%20Coffee-support-FFDD00?logo=buymeacoffee&logoColor=black"></a>
</p>

<p align="center">
  🇬🇧 <b>English</b> · <a href="README.fr.md">🇫🇷 Français</a> · <a href="README.es.md">🇪🇸 Español</a>
</p>

> ## 🧪 ALPHA branch — test builds
> This branch holds the **alpha** versions (firmware, Raspberry Pi daemon, PC Toolkit) for the **Recalbox alpha testers**. Features here can be unfinished or change without notice. **Do not install them on a stable Recalbox.** The full user manual is on the [stable branch](https://github.com/shan-aya/RecalBoxDMD/blob/main/README.md).

## 🔭 What is new and needs testing

- 📟 **ESP32 firmware**
  - Panel **colour order** (6 orders) with a **live R, G, B preview** on the DMD — T01, tidied **Settings page** — T03
  - **Channel switch** alpha ↔ stable — T04, update notices limited to the alpha channel — T06
  - **Game GIFs while playing** (option *Basic*, `/gifs_jeux`, exclusions) — T10
  - Web pages that come back by themselves after an update — T07, **settings that survive restarts** (`config.ini` protected) — T08, **Wi-Fi change** — T09
  - Web pages that **stay responsive**, deleting a GIF folder without restart — T23
  - **Game-name cards in the colours of the active theme** (ESP32, Pi and toolkit) — T25
  - **Brightness preview** (start-up animation while adjusting) and brightness applied from start-up — T26
  - **RetroAchievements** with EmulationStation alerts, and their **display delay** — T29
- 🍓 **Raspberry Pi daemon**
  - Colour order with live preview — T02, **accented file names** (UTF-8 media partition) — T18, Settings page — T03, channel switch — T05, update button staying on alpha — T16
  - Game GIFs and **Playlist over Wi-Fi** — T10, T12
  - Web pages, deleting a GIF folder — T23
  - Brightness preview — T26
  - **RetroAchievements** and display delay — T28
- 🧰 **PC Toolkit**
  - **Logo customization** — T11, **target badge** and Playlist over Wi-Fi — T12
  - **Installation** tab — T13, **Advanced** tab — T21, **Format as FAT32** — T14
  - **Mode 1**: Recalbox version check and **logos found by name** after a rewritten gamelist — T22
  - **Compatibility notices** (⚠ badge) — T15, Recalbox themes (Modes 12 / 13) — T17, **Mode 17 and Mode 1 on a Pi card** — T19

## 🙋 Take part in the alpha tests

1. Join the Discord: https://discord.gg/CYAyGJSvp4
2. Press the 🧪 button in the alpha message (or type `/alpha`) to get the **Tester** role — it opens `#support-alpha` and `#alpha-tests`.
3. Install the alpha: https://shan-aya.github.io/RecalBoxDMD/install-alpha/ (or switch channel in the web page *Settings*).
4. Pick tests in `#alpha-tests` (or the table below), do them, report with `/alphatest`.

## 📮 Report a result (on Discord)

- Type **`/alphatest`** in any channel and fill in: **test** (T01…), **result** (✅ works · ⚠️ works with a problem · ❌ does not work · ⏭️ cannot test), **device**, a **comment** (required unless ✅: versions, what you did, what happened) and an optional **screenshot / log**.
- The bot posts your result in the test's post in `#alpha-tests` and counts it: **`/alphaprogress`** shows what you have done.
- A bug that goes beyond a test: open a post in `#support-alpha` with versions (firmware / Pi / toolkit / Recalbox), steps, expected, observed (a `/diag` log helps).

## ✅ Test plan

Details of each test (steps and expected result): [ALPHA-TESTS.md](ALPHA-TESTS.md).

| Test | Area | What |
|---|---|---|
| **T01** | ESP32 | Panel colour order and live preview (ESP32) |
| **T02** | Raspberry Pi | Panel colour order and live preview (Raspberry Pi) |
| **T03** | ESP32 / Pi / Toolkit | Settings page layout |
| **T04** | ESP32 | Switch channel alpha ↔ stable (ESP32) |
| **T05** | Raspberry Pi | Switch channel alpha ↔ stable (Raspberry Pi) |
| **T06** | ESP32 / Pi / Toolkit | Update notices stay in the alpha channel |
| **T07** | ESP32 | Web pages come back after a firmware update |
| **T08** | ESP32 | Settings survive restarts |
| **T09** | ESP32 | Change the Wi-Fi network |
| **T10** | ESP32 / Pi / Toolkit | Game GIFs while playing |
| **T11** | Toolkit | Logo customization |
| **T12** | Toolkit | Target badge and Playlist over Wi-Fi |
| **T13** | Toolkit | Installation tab (Mode 1, guided) |
| **T14** | Toolkit | Format an SD card as FAT32 |
| **T15** | Toolkit | Compatibility notices (⚠ badge) in the toolkit |
| **T16** | Raspberry Pi | Pi update button stays on alpha |
| **T17** | Toolkit | Recalbox themes (Modes 12 / 13) |
| **T18** | Raspberry Pi | Accented file names (UTF-8 media partition) |
| **T19** | Toolkit | Mode 17 and Mode 1 on a Raspberry Pi card |
| **T20** | Toolkit | Game GIFs: « Rebuild snapshot » button |
| **T21** | Toolkit | Advanced tab (home, tools inside the page, tab lock) |
| **T22** | Toolkit | Mode 1: version check, logos by name |
| **T23** | ESP32 / Pi / Toolkit | Responsive web pages, GIF folder deletion |
| **T24** | ESP32 / Pi / Toolkit | Commented config.ini (readable by hand) |
| **T25** | ESP32 / Pi / Toolkit | Text cards in the colours of the active theme |
| **T26** | ESP32 / Pi / Toolkit | Brightness preview and brightness at start-up |
| **T27** | ESP32 | Widget scheduling |
| **T28** | Raspberry Pi | RetroAchievements and display delay (Raspberry Pi) |
| **T29** | ESP32 | RetroAchievements and display delay (ESP32) |
| **T30** | ESP32 / Pi / Toolkit | Several time windows per widget |

## ⚠️ Good to know

- Wait **60 seconds** of normal running between two channel switches or updates (an update that has not run 60 s is rolled back by the bootloader).
- T14 **erases** the SD card: use a spare card.
- Alpha builds can be replaced several times a day; the version numbers are in the badges above and in the [CHANGELOG](CHANGELOG.md).
- **Anonymous count**: firmware 4.42 and Pi daemon 4.08 report themselves anonymously (board fingerprint, version, branch) after each update, then at most once every 30 days. To turn it off: `anon_stats=0` in `config.ini`. The figures help decide the future of the alpha.

## 📚 Documents of this branch

[ALPHA-TESTS](ALPHA-TESTS.md) (test plan) · [CHANGELOG](CHANGELOG.md) (what changed) · [CHANNELS](CHANNELS.md) (stable vs alpha) · [QUICK-START](QUICK-START.md) · [UPGRADING](UPGRADING.md) · [FAQ](FAQ.md) · [RASPBERRY-PI](RASPBERRY-PI.md) · full manual: [stable README](https://github.com/shan-aya/RecalBoxDMD/blob/main/README.md)
