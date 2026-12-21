# 17. 🕹️ System logos: where the displayed logo comes from

**🇬🇧 English** · [🇫🇷 Français](system-logos.fr.md) · [🇪🇸 Español](system-logos.es.md)

> While you browse your games, the DMD shows a logo. Three sources: the **active Recalbox theme**, the **real console logos**, and a **text card** when a game has no image. Everything is set in the **Recalbox theme** block of the **Display** web page; the logos themselves are sent by the **toolkit**.

*Screenshots from the **stable** version.*

<a name="ch1"></a>

## 1 · The “Recalbox theme” block of the Display page

![The Recalbox theme block](img/logos-systemes/en/affichage_theme_bloc.png)

DMD web page → **Display** → **🎨 Recalbox theme** block. Three settings, each with a “?” bubble (hover it to read it):

### Follow the Recalbox theme (ticked by default)

![Bubble: follow the theme](img/logos-systemes/en/affichage_aide_theme_follow.png)

- **Ticked**: when the Recalbox announces its theme, the DMD shows that theme's system logos **present on the SD card** (`systems/_defaults/_themes` folder). A missing logo falls back to the default logo.
- **Unticked**: the DMD ignores the theme and always shows the default logos. The theme announced by the Recalbox is **kept** and applies as soon as you tick the box again.

It also follows your Recalbox's **language and region**; if you change them, the DMD follows within a few seconds (scripts up to date).

### Priority language (theme without a variant): unticked by default

![Bubble: priority language](img/logos-systemes/en/affichage_aide_lang_priority.png)

It only matters for a theme that has **no variant** in your Recalbox's language.

- **Unticked**: the DMD does as the Recalbox does: theme logo for your language, then for your region, then the theme's base logo (often in English). The translated default image is only used if the theme has **no** logo for that system.
- **Ticked**: the DMD prefers the **translated default image** (`systems/_defaults/fr` or `es` folder, installed by toolkit **Mode 2**) over the theme's base logo. The DMD may then **differ from the Recalbox screen**.

A language variant supplied by the theme **always keeps priority**. The setting applies at the next system change.

### Real console logos

![Bubble: real logos](img/logos-systemes/en/affichage_aide_reels.png)

A three-value menu: **Off**, **All themes**, **Only the ticked themes**. It replaces the theme's region and base logos with the **real console logos** (§ 3).

![The “Only the ticked themes” mode](img/logos-systemes/en/affichage_theme_reels_sel.png)

In **Only the ticked themes** mode, two items appear:

- **Automatically tick new themes**: any new theme the Recalbox announces is ticked for you.
- The **Themes concerned** list: the themes installed on the SD card **or already announced by the Recalbox**. Tick those that should get the real logos. If no theme is known, a message asks you to select a theme in Recalbox.

Finish with **Save** (bottom of the page).

<a name="ch2"></a>

## 2 · The Recalbox theme, followed on the fly

![The Recalbox theme on the DMD](img/logos-systemes/en/logos_themes.png)

The DMD shows the logos of your Recalbox's **active theme**, in its **language and region**. For the DMD to have these logos, they must be **sent** from the toolkit: **Themes** page (guide “Themes: sending, updating, deleting”). Without that, a missing logo falls back to the default logo.

<a name="ch3"></a>

## 3 · The real console logos

![Theme logos and real logos](img/logos-systemes/en/logos_reels.png)

Instead of the logos drawn by the theme, the DMD can show the **real brand logos**: a large number of systems (the exact number has not been recounted), with **USA / Europe / Japan** variants chosen according to the **region set in your Recalbox**. The theme's language variant keeps priority.

![Toolkit Mode 20](img/logos-systemes/en/mode20.png)

1. Toolkit → **Advanced** → **Mode 20 — Real logos (consoles)** (category “Get content”). Click **Download the real logos**: there is **nothing to choose** (no ROM folder, no systems). The mode downloads **only** the `logos-reels` folder from GitHub, without touching the rest of the card:
   - **ESP32 DMD**: the files arrive in the working folder (`systems/_defaults/_themes/logos-reels`); then copy it onto the microSD card with the usual panel.
   - **Raspberry Pi** (daemon **3.74 or later**): if it answers on the network, the files are sent to it **directly over Wi-Fi**, without a microSD card.
   - **Firmware 3.98 or later** uses these logos when the option is enabled in the Display page. Mode 20 can also be ticked in Mode 1.
2. Web page → **Display** → *Real console logos*: **All themes** or **Only the ticked themes**.

Logos missing from the set (genres, favourites…) keep the theme's one.

<a name="ch4"></a>

## 4 · A game without an image

The DMD shows a **text card** with the game's name (**Mode 18** regenerates them on their own). Failing that, it shows the **fallback image**: see its guide.

<a name="ch5"></a>

## 5 · Not working?

### The DMD shows the cover art instead of the logo
Wrong **scrape profile**: choose the right Recalbox version in the toolkit and scrape again (logo type **CLEAR** on Recalbox 10/11). **Mode 8** lists what really exists.

### The logo is not in the right language or region
The DMD follows those of **your Recalbox**: change them in Recalbox. If nothing moves, redo **Mode 9** (`dmd_udp_resync` script). If your theme has no variant for your language, try **Priority language** (§ 1).

### The DMD does not show my theme's logos
The theme was not sent to the DMD (guide “Themes: sending, updating, deleting”), or **Follow the Recalbox theme** is unticked.

### The real logos do not show
**Mode 20** was not run, the menu is on **Off**, or the theme is not ticked in “Only the ticked themes” mode.

→ To go further: guides “Themes: sending, updating, deleting” and “Fallback image and boot animation”.
