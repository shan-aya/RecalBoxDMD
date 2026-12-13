# 11. 💡 Brightness, schedule and colour order

**🇬🇧 English** · [🇫🇷 Français](luminosite.fr.md) · [🇪🇸 Español](luminosite.es.md)

> Set how bright the panel is, schedule time slots and fix swapped colours: it is all under **Settings** on the web page.

## Brightness

![Brightness](img/luminosite/en/01_reglages.png)

Web page → **Settings** → **Brightness (%)**: the preview applies live on the DMD.  
From Recalbox, the manual scripts **DMD Luminosite +10%** and **-10%** (installed by Mode 9) do the same.

## The scheduler

**Settings** → tick **Scheduler** → **Configure** → **+ Add a slot**.  
Each slot lasts from its time until the next one; **0 %** turns the screen off; 24 slots at most. Time follows the clock's timezone. A manual change holds until the next slot.

## Colour order

If red comes out green or blue, change the order under **Settings** (RGB, RBG, GRB, GBR, BRG, BGR). The DMD then shows a large **R, G, B** for 30 seconds: keep the order where R is red, G is green and B is blue, then **Apply and restart**.

## Frequently asked questions

**The display freezes on bright images**

It is usually the power supply: lower the brightness, or use a stronger 5 V supply and a short cable.

---

*This sheet is also available on the project's Discord server: type `/fiche`.*
