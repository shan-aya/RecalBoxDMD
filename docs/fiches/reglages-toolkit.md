# 32. ⚙️ Toolkit: the Settings tab

**🇬🇧 English** · [🇫🇷 Français](reglages-toolkit.fr.md) · [🇪🇸 Español](reglages-toolkit.es.md)

> The **Settings** tab of the PC toolkit gathers five settings you make **once and for all**: the language, the look, your Recalbox version, the “slow systems” threshold and the DMD's address. This guide goes through them, then says where to look when something is wrong (the **Logs** and **Help** tabs). Settings of the **DMD itself** are made on its web page (see the guide “Settings page”).

▶️ **Watch the video**: <https://youtu.be/hFFyOSV0ZAo?t=91>

*Screenshots taken with toolkit **253130 (stable)**.*

## 1 · The Settings tab

![The Settings tab](img/reglages-toolkit/en/reglages_toolkit.png)

Your choices are **remembered** in a preferences file: next to the application if it can write there (portable version), otherwise in the `%APPDATA%\RecalBoxDMD` folder. They are therefore restored at every launch.

### Language

**Français, English or Español.** The change is **immediate**: tab names, buttons, texts and the coffee/Discord link switch to the new language without restarting. The **Help** tab follows this language too. Diagnostic reports and some files the tool writes for you stay in their original language.

### Theme

The theme is the **look of the window**: colours and background image. The **Random** choice (default) picks one at random, which is why the background changes from one launch to the next. The other choices are named after a console: `atari2600`, `default`, `dreamcast`, `gameboy`, `megadrive`, `n64`, `neogeo`, `playstation` and `snes`. The change applies immediately to all pages. A theme only changes the appearance: no tool works differently.

### Recalbox version (marquee/logo scrape)

This is the **reading profile for your logos**. Recalbox versions do not store the marquee in the same place: the toolkit must know where to look in the `gamelist.xml` and in the media folders. Three profiles:

| Profile | Tag read in the gamelist | Image folder | Use with |
|---|---|---|---|
| **11.x-10.1** | `logo` | `media/wheels/` (PNG) | Recalbox 11 and Recalbox 10.1 |
| **9.x** | `thumbnail` | `media/thumbnails/` (PNG, GIF) | Recalbox 9 (to be scraped in the “thumbnail” field) |
| **legacy** | `image` | `media/images/` (PNG, GIF) | older versions |

This setting is **the same** as the “Recalbox version” question in modes 1, 3, 8 and 18: changing it here changes it everywhere. If you are unsure what to tick in your Recalbox's scraper, the **How to scrape?** button of those modes explains it with screenshots.

### Slow-flag threshold (slow systems)

When the toolkit builds the systems index (`systems_cache.dat`), it marks part of a system with an **L flag** (“slow”) as soon as it contains **more converted files** than this number (the count is made **per alphabetical slice** of the system's games, not on the whole system). The DMD then displays a **waiting image** while the real image loads. Default value **800**, adjustable from **100 to 50,000** in steps of 100.

- **Raise it** if your microSD card is fast: fewer systems will be marked slow.
- **Lower it** if it is slow.

The value is saved when you confirm (Enter) or leave the field. It is taken into account **the next time you rebuild** the index (modes 1 and 7), not on an already prepared card.

### DMD address (IP or name)

The toolkit looks for your DMD on the network by itself. This field is **to be filled in only if it does not find it** (special network, several DMDs, a name that does not resolve). **Leave it empty for automatic detection.** An address entered here **takes priority** over detection. The toolkit removes for you any leading `http://` and trailing `/`. It is used by the tools that talk to the DMD over the network: diagnostics, firmware update, boot animations, fallback image sending, Playlist and Customize tabs with a Raspberry Pi…

⚠️ A **fixed** address entered here becomes wrong if the DMD changes address (DHCP). If the toolkit “no longer finds” a DMD that works, **empty this field** to hand control back to detection.

## 2 · Where to look when something is wrong

### The Logs tab

Everything the toolkit writes while working is there. The **Level** filter shows **All**, **Warnings + Errors** or **Errors** only. It is the first place to look in case of a problem, and what to copy when reporting an issue. The **Copy** and **Export** buttons get it out, **⤒ Top** and **⤓ End** navigate a long log. During processing, this tab **blinks** when a warning or an error arrives.

### The Help tab

The toolkit's manual (`HELP`), in the language chosen above. **Open in browser** shows it full size, with its clickable table of contents.

### The build number

It is in the window's **title bar** (for example *build 253130*). Always give it when you ask for help: it tells which toolkit version you are using.

## 3 · Something not working?

### The toolkit does not find my DMD

Check that it is **on** and on the **same network** as the PC, then enter its IP address in **DMD address**. If you had already entered an address, check that it is still the right one (or empty the field).

### My logos are not found (“missing images”)

Check the **Recalbox version** profile: a wrong profile makes the toolkit look for logos in the wrong place. 11 and 10.1 → *11.x-10.1*; 9 → *9.x*.

### The window changed language or look on its own

Normal with the **Random** theme: choose a fixed theme in the list. For the language, the last one you chose here is the one remembered.

### I want to start from scratch

Close the toolkit and delete the preferences file (next to the application, or in `%APPDATA%\RecalBoxDMD`): it will be recreated with default values at the next launch.

→ To go further: guides “The Advanced tab”, “Diagnostics page”, “Settings page” (DMD settings).
