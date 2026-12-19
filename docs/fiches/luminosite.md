# 11. ☀️ Brightness, schedule and colour order

**🇬🇧 English** · [🇫🇷 Français](luminosite.fr.md) · [🇪🇸 Español](luminosite.es.md)

> Set how strong the display is, turn the screen off at night and fix swapped colours. It all starts from the DMD's **⚙ Settings** page.

▶️ **Watch the video**: <https://youtu.be/jcElkeZlaO0?t=478>

<a name="ch1"></a>

## 1 · Set the brightness

![The Settings page](img/luminosite/en/reglages.png)

1. Web page → **⚙ Settings** → **Brightness (%)** slider: the effect shows right away on the DMD.
2. Click **Save**.

Start around 35 to 50 %: it is readable, and the power supply works less hard.

<a name="ch2"></a>

## 2 · Schedule time slots

![The Brightness scheduler page](img/luminosite/en/planning.png)

1. **Settings** → tick **Brightness scheduler** → **Configure**.
2. **+ Add a slot**: a time and a percentage.
3. **Save**.

- Each slot lasts until the next one; the last one runs until the first of the next day.
- **0 %** turns the screen off.
- 24 slots at most.
- The time follows the timezone set for the clock.
- A manual setting stays valid until the next slot.

Example: 09:00 → 60 %, 20:00 → 30 %, 23:30 → 0 %.

<a name="ch3"></a>

## 3 · Change the brightness without the web page

- **Physical button**: the “Brightness” action steps through 25, 50, 75 and 100 %.
- **From the Recalbox**: the manual scripts “DMD Luminosite +10%” and “-10%”: they find the DMD by themselves.

<a name="ch4"></a>

## 4 · Swapped colours

![The Colour order menu](img/luminosite/en/couleurs.png)

If red comes out green or blue:

1. **Settings** → **Colour order**.
2. Choose an order: the DMD shows **R, G, B** in large letters for 30 seconds.
3. Keep the order where **R is red, G green, B blue**.
4. **Apply and restart**.

<a name="ch5"></a>

## 5 · 🥧 On a Raspberry Pi

Have an ESP32? Skip to the next part.

- The settings and the scheduler are the same.
- Changing the colour order restarts the DMD software, not the whole Pi.
- If the picture flickers, add `gpio_slowdown=` (from 1 to 4) to `config.ini`.

<a name="ch6"></a>

## 6 · It does not work?

### The display freezes or the DMD restarts on bright images

It is usually the power supply: lower the brightness, or use a stronger 5 V supply and a short cable.

### The brightness changes by itself

The scheduler is ticked: check its slots.
