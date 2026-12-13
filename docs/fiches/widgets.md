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

## Live scores

![Live scores](img/widgets/en/04_sports.png)

Matches **live** (score, minute), **upcoming** (the ball spins) and **finished**.

## Frequently asked questions

**A widget never shows up**

Check it is not **off**, its **duration** is not 0, the **trigger** makes sense and its prerequisites are there (location, Internet, Mode 9). The **Preview** button plays it right away.

**The time is wrong**

Set the **time zone** on the **Widgets & Clock** page; time comes from the network (NTP), so from Wi-Fi.

---

*This sheet is also available on the project's Discord server: type `/fiche`.*
