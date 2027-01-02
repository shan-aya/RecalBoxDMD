# 20. 🧩 Widgets: clock, date, weather, scores and more

**🇬🇧 English** · [🇫🇷 Français](widgets.fr.md) · [🇪🇸 Español](widgets.es.md)

> Between two GIFs, the DMD can show **widgets**: clock, date, ephemeris, countdown, weather, live scores, ambience, quotes and info from your Recalbox. Everything is set on the **Widgets & Clock** web page. Each widget has a **Preview** button to play it on the DMD right away. This guide goes through the page block by block, then details the pages attached to it (Place, Events, Teams, Scheduling).

▶️ **Watch the video**: <https://youtu.be/uxiKZuTZIgk?t=41>

*Screenshots show the **stable** firmware. No setting on this page is alpha-only. The page title is still shown in French ("Widgets & Horloge") in English and Spanish: that is a firmware label, not a screenshot error.*

## 1 · The principle: a cycle

![Background and cycle trigger](img/widgets/en/widgets_bloc_fond.png)

The DMD plays your GIFs as usual. At each **cycle trigger**, it plays a sequence of widgets, then goes back to the GIFs. The text at the top of the page sums up the rule:

1. a **main slot**: **a single** widget, chosen among those set to "**Instead of**";
2. then the widgets set to "**In addition to**", one after the other.

**The clock is a widget like the others**: by default it is "Instead of" with 60 seconds, so it is the one holding the main slot.

A running game, a score or an alert from the Recalbox always takes the screen back: widgets never come in front.

## 2 · "Background" block and trigger

| Setting | What it does |
|---|---|
| **Background** | **GIF playlist**: the DMD plays your GIFs and slips widgets in between. **Widgets only (no playlist)**: no GIF is played any more, widgets run back to back (the trigger is ignored). The current playlist is remembered and reactivated when you switch back to "GIF playlist". Recalbox games, scores and alerts keep priority. |
| **Cycle trigger** | **Number of GIFs**: one widget cycle after N GIFs. **Elapsed time**: one cycle every N minutes. |
| **Every (GIFs)** | The N of the previous line, from 1 to 999 (10 by default). |

## 3 · The widgets, row by row

Every row follows the same pattern: a **mode**, a **duration**, a **Preview** button, and sometimes a button leading to a settings page.

- **Mode**: *Disabled* (never played), *Instead of* (candidate for the main slot), *In addition to* (played at each cycle, after the main one).
- **Duration**: in seconds, from 1 to 120 (for quotes: number of quotes, from 1 to 10).
- **Preview**: plays the widget right away, with the settings shown (even unsaved). It ignores time scheduling (§ 6).

### Clock, date, ephemeris, countdown, weather

![Clock, date, ephemeris, countdown, weather](img/widgets/en/widgets_bloc_liste1.png)

*In this screenshot the clock is "Instead of" for 60 s and the other widgets "In addition to": it is only an example.*

| Widget | What it shows | What it needs |
|---|---|---|
| **Clock** | The time, with 9 arcade-inspired themes. **Clock settings** button (§ 4). | Network time (Wi-Fi) |
| **Date** | Day, month, week number, French public holidays. The sky behind follows the real sunrise and sunset and the weather. | Network time; position for the sky |
| **Ephemeris** | Sunrise and sunset, day length, moon phase. **Place** button. | Your position |
| **Countdown** | Days left before the nearest event. **Events** button. | At least one event |
| **Weather** | Temperature, min/max, sky (Open-Meteo source). **Place** button. | Internet + position |

The original duration of each widget is a good starting point; **Reset widget durations** (§ 5) restores it.

![DMD: the date](img/widgets/en/dmd_date.png)
![DMD: the ephemeris](img/widgets/en/dmd_ephemeride.png)
![DMD: the countdown](img/widgets/en/dmd_compte.png)
![DMD: the weather](img/widgets/en/dmd_meteo.png)

### Live scores and ambience

![Live scores and ambience](img/widgets/en/widgets_bloc_liste2.png)

- **Live scores**: scores of your favorite teams or of your national team, live, finished or upcoming. **Teams** button (§ 4). Internet required.
- **Ambience**: decorative animation. To the right of the Preview button, a menu chooses the **style**: *Random*, *Plasma*, *Rain*, *Stars*, *Life* (game of life), *Liquid*, *Sand*, *Sand 2 (layers)*, *Lava lamp*. The preview uses the displayed style. The **Floating object** box applies to the Liquid style: an object floats on the surface.

![The 8 ambiences](img/widgets/en/dmd_ambiances.png)

### Quotes and Recalbox widgets

![Quotes and Recalbox widgets](img/widgets/en/widgets_bloc_liste3.png)

- **Quotes**: one quote or riddle per run, scrolling vertically, drawn from a theme (text file). The "duration" here is a **number of quotes** (1 by default). The **Quotes** button opens the management page; the small "All themes" menu lists the themes to tick for the draw. Details in the "Quotes" guide.
- **Recalbox: challenge**: days left, leaderboard (top 3 and moves), your rank and your GGs. Data sent by the Recalbox.
- **Recalbox: rewards**: rewards to win in the current challenge (icon, name, condition).
- **Recalbox: health**: temperature, power, clock, network, disk and memory lights plus the Recalbox's key figures.

The three Recalbox widgets need the **Mode 9 scripts** installed on the Recalbox. With no data received, they are silently skipped.

![DMD: the challenge](img/widgets/en/dmd_challenge.png)
![DMD: the rewards](img/widgets/en/dmd_recompenses.png)
![DMD: Recalbox health](img/widgets/en/dmd_sante.png)
![DMD: a quote](img/citations/en/dmd_citation.png)
![DMD: a quiz](img/citations/en/dmd_quiz.png)
![DMD: the scores](img/widgets/en/dmd_scores.png)

## 4 · The attached pages

### Clock settings

**Clock settings** button → **Clock** page. See the "Clocks" guide: time zone, theme, Neon style, random draw themes, colors.

### Place

![The Place page](img/widgets/en/page_place.png)

*The place shown (Paris) is an example.* Opened by the **Place** buttons of the ephemeris and the weather. You set:

- **Search**: type a city or postal code. The search is made by **your browser** (Internet); the DMD does not need it for this step. Pick the result.
- **Displayed name**, **Latitude**, **Longitude**: editable by hand. The DMD only keeps these three values.
- **Time zone**: the same as on the Clock page.

### Events

![The Events page](img/widgets/en/page_events.png)

Feeds the **countdown**: up to **10 events**.

- A menu of preset dates (public holidays for FR/EN/ES) + **Add** creates the row in one click.
- Each event has a **name** (above 14 characters it scrolls), a **date**, **Active** and **Every year**.
- The DMD shows the nearest active event: "12 DAYS", "TOMORROW" or "TODAY".

### Teams (live scores)

![The Teams page](img/widgets/en/page_sports.png)

- Up to **3 competitions** among a list of 16.
- Up to **4 favorite teams**, given by their 2 to 5 letter code.
- **Also show upcoming matches** option.
- During a match, ESPN data is refreshed every minute.
- **Save**, **Preview**, **Back** and **Resume DMD** buttons.

## 5 · Scheduling, order and summary

![Scheduling and reset](img/widgets/en/widgets_bloc_planif.png)

- **Widget scheduling**: a page that limits each widget to certain days and hours (see § 6).
- **Reset widget durations**: restores the original durations. Nothing is kept until you click **Save**.

![Main slot and "in addition to" items](img/widgets/en/widgets_bloc_creneau.png)

- **Main slot**: *Random* (one of the "Instead of" widgets at random) or *In order (round robin)* (each in turn).
- **"In addition to" items**: *All, in order*, or *Random* with a number (1 to 10) of items drawn at each cycle among those set to "In addition to".

![Cycle summary](img/widgets/en/widgets_bloc_cycle.png)

The **Cycle** block updates live: "every 10 GIFs", the main slot, then "Date + Ephemeris + …". Read it again before saving: it is exactly what the DMD will do.

Buttons at the bottom: **Save** (keeps the settings) and **Resume DMD** (see below).

> **Resume DMD**: when the page shows a message on the DMD or plays a preview, the DMD is in "configuration" mode. This button puts it back to normal playback.

## 6 · Scheduling: when to show each widget

![The Scheduling page](img/widgets/en/planif_page.png)

![Limit a widget to time ranges](img/widgets/en/planif_limiter.png)

*Example: the clock is only shown from 8:00 to 12:00 Monday to Friday, and from 18:00 to 22:00 on the weekend.*

Each widget has a **Limit** box. When ticked, it opens up to **3 time ranges**, each with the days of the week (Mo to Su).

- A range may **go past midnight** (e.g. 22:00 → 02:00).
- Start = end: the range covers the **whole day**.
- Outside all its ranges, the widget is skipped. If **all** widgets are out of range, the GIFs keep playing alone.
- A disabled widget is followed by "(disabled)" in the list.
- The **Preview** button and the DMD's physical button **ignore** the ranges.
- Hours follow the time zone of the Clock page.

## 7 · It doesn't work?

### A widget never shows up

Check in order: its **mode** is not Disabled; its **duration** is valid; it is not **limited** by scheduling; its prerequisites are there (place, Internet, Mode 9 scripts). If the main slot is drawn at random, an "Instead of" widget may take several cycles to come out. **Preview** plays it right away.

### The time is wrong

Set the **time zone** on the Clock (or Place) page: the time comes from the network.

### Nothing changes on the DMD after a setting

Click **Save**. A preview or a message on screen puts the DMD in configuration mode: **Resume DMD** to go back to normal playback.

### Weather or scores stay empty

They need Internet from the DMD. Check the Wi-Fi (Wi-Fi guide) then **Preview**.

→ To go further: the "Clocks", "Quotes", "Brightness" (brightness scheduler) and "Recalbox scripts" (Mode 9) guides.
