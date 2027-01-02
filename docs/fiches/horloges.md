# 19. 🕰️ Clocks: 9 arcade-inspired themes

**🇬🇧 English** · [🇫🇷 Français](horloges.fr.md) · [🇪🇸 Español](horloges.es.md)

> The clock is a **widget** of the DMD, with **9 themes**: Tetris, Pac-Man, Space Invaders, Pong, Neon, Plasma, Life, Stars and Rain. It is set on two pages: **Clock** (time zone, theme, random draw) and **Clock colors** (colors of each theme). Both show the result **live on the DMD** while you change it.

▶️ **Watch the video**: <https://youtu.be/uxiKZuTZIgk?t=20>

*Screenshots use the **stable** version. The "DMD" images are recordings of the firmware simulator: on a real screen the look is the same.*

## 1 · Where to find the clock

DMD web page → **Widgets & Clock** → **Clock** row → **Clock settings** button. On that row you also choose *when* the clock appears: mode ("Instead of" by default) and duration (60 s by default). All of this is explained in the "Widgets" guide.

## 2 · The 9 themes

![The clock themes](img/horloges/en/dmd_horloges.png)

| Theme | What you see |
|---|---|
| **Tetris** | A game of Tetris plays in a frame while the time is shown beside it. |
| **Pac-Man** | Pac-Man eats pellets in a corridor, ghosts go by; the time is shown big. |
| **Space Invaders** | The invaders move down, a cannon fires; the digits sit between the shelters. |
| **Pong** | Two paddles bounce the ball around the digits. |
| **Neon** | Glowing digits, 4 **styles**: Neon, Matrix, Fire, Rainbow (§ 3). |
| **Plasma** | Animated colored plasma background, white digits. |
| **Life** | A "game of life" background evolving around the digits. |
| **Stars** | Starry sky, yellow digits. |
| **Rain** | Green digital rain (Matrix-style) running down the digits. |

## 3 · The Clock page

![The Clock page](img/horloges/en/page_clock.png)

| Setting | Role |
|---|---|
| **Timezone** | Time of the clock **and of the date**. A list of 18 zones (France / Spain / Germany / Italy by default…). It is also set on the **Place** page: it is the same setting. |
| **Theme** | **Random** (one theme drawn among those ticked below) or a fixed theme. The preview is shown live on the DMD as long as the page is open. |
| **Neon style** | Only for the Neon theme: Neon, Matrix, Fire or Rainbow. |
| **Random draw themes** | 9 check boxes: the themes the *Random* draw may pick. **At least one** is required. |

Buttons at the bottom:

- **Save**: keeps the theme, the style, the time zone and the draw.
- **Back to widgets**: returns to the Widgets & Clock page.
- **Colors**: opens the colors page (§ 4).
- **Restart**: restarts the DMD (useful if the display stays frozen).
- **Resume DMD**: leaves configuration mode and goes back to normal playback.

## 4 · Clock colors

![The Clock colors page](img/horloges/en/page_clockcolors.png)

For each theme that allows it, two colors:

- **Animation**: the color of the animated background (plasma, life, stars, rain).
- **Digits**: the color of the digits.
- **Neon** only has digits; the colon automatically takes the **complementary** color.

Each color has an **Auto** box: when ticked, the DMD keeps the theme's **original colors**. Untick it to choose a color with the picker. While you change colors the DMD shows the theme **live**; **Preview** forces the display of that row's theme. **Save** keeps the colors, **Back to the clock** returns to the Clock page.

The Tetris, Pac-Man, Space Invaders and Pong themes keep their original game colors: they have no color setting.

## 5 · It doesn't work?

### The time is wrong
Fix the **time zone**. The time comes from the network: without Wi-Fi it may not be up to date.

### A theme never shows up in Random mode
It is unticked in **Random draw themes**.

### My colors are not kept
You must click **Save** (Colors page), then go back to the clock. A ticked **Auto** box ignores the chosen color.

### The clock doesn't appear often enough
See the "Widgets" guide: mode, duration, cycle trigger and time scheduling.

→ To go further: the "Widgets" guide.
