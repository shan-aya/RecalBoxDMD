# 19. 🧩 DMD widgets: clock, weather, scores, quotes…

**🇬🇧 English** · [🇫🇷 Français](widgets.fr.md) · [🇪🇸 Español](widgets.es.md)

> Between GIFs, the DMD can show **widgets**: clock, date, weather, live scores, quotes, moods, Recalbox widgets. Everything is set on the **Widgets & Clock** web page (`/config/widgets`), with a **Preview** button to play a widget right away.

## How it works

![How it works](img/widgets/en/01_date.png)

Each widget is **off**, **instead of the clock** (it alternates with it) or **in addition** (played after), with its own **duration** in seconds. **Trigger**: every N GIFs or every N minutes. **Background**: GIF playlist or **widgets only**. A game starting takes the screen back at any time.

## Available widgets

![Available widgets](img/widgets/en/02_weather.png)

🕰️ **Clock**: 9 themes (Tetris, Pac-Man, Invaders, Pong, Neon, Plasma, Life, Stars, Rain).  
📅 **Date** · 🌅 **Ephemeris** (sunrise/sunset, moon) · ⏳ **Countdown** (10 events max).  
🌦️ **Weather**: temperature, min/max, conditions (open-meteo.com).  
⚽ **Live scores**: football, basketball, hockey, NFL, baseball, rugby, via ESPN, no key.  
🌀 **Mood**: plasma, rain, stars, life, liquid, sand, sand 2, lava lamp.  
💬 **Quotes and quiz** (see its sheet).  
🏆🎁🩺 **Recalbox**: challenge, rewards, health (Mode 9 required).

## What each one needs

![What each one needs](img/widgets/en/03_health.png)

• **Date, countdown**: the time (NTP, so Wi-Fi).  
• **Ephemeris, weather, sky**: your **location** (**Location** page); weather needs the Internet.  
• **Scores**: Internet (ESPN); up to 3 competitions and 4 favourite teams.  
• **Recalbox widgets**: the Mode 9 scripts; with no data received they are silently skipped.  
The **sky** behind date/weather follows the real sunrise/sunset and the weather.

## Scheduling widgets (hours and days)

Each widget, clock included, can be shown only at certain hours and on certain days. This needs **firmware 4.39** (alpha: 4.46) or **Pi daemon 4.10** (alpha: 4.11).

1. On the **Widgets & Clock** page, click **Widget scheduling**.
2. Tick **Limit** for the widget you want.
3. Choose the start time (**from**), the end time (**to**) and the days.
4. For another range with its own days, click **+ Add a range** (3 at most); the ✕ button removes one.
5. Click **Save**.

• Unticked, the widget is always active.  
• Several ranges (firmware **4.45**, alpha: 4.52, or Pi daemon **4.19**, alpha: 4.20): the widget is shown as soon as any one of them matches.  
• An end earlier than the start goes past midnight: from 22:00 to 06:00, the ticked day is the starting one.  
• Start equal to end: all day; with all 7 days ticked, this range replaces the widget's other ranges.  
• If every widget is out of its range, the GIFs keep playing; in **widgets only** mode, the clock stays on.  
• The **Preview** button and the physical button ignore schedules, and schedules do not apply until the DMD has received the time from the network.  
• If you go back to an older version and save settings there, the schedules are erased.

## Live scores

![Live scores](img/widgets/en/04_sports.png)

Matches **live** (score, minute), **upcoming** (the ball spins) and **finished**.

## Frequently asked questions

**A widget never shows up**

Check it is not **off**, its **duration** is not 0, the **trigger** makes sense, its **time range** (**Widget scheduling**) covers the present moment and its prerequisites are there (location, Internet, Mode 9). The **Preview** button plays it right away.

**The time is wrong**

Set the **time zone** on the **Widgets & Clock** page; time comes from the network (NTP), so from Wi-Fi.

---

*This sheet is also available on the project's Discord server: type `/fiche`.*
