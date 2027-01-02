# 12. 🖼️ DMD GIF Creator: making your 128×32 GIFs

**🇬🇧 English** · [🇫🇷 Français](gif-creator.fr.md) · [🇪🇸 Español](gif-creator.es.md)

> **DMD GIF Creator** (Windows, free, no install) turns images, logos, videos, existing GIFs and text into **128×32** GIFs that read well on the DMD. It scores the legibility of each result itself and handles whole folders. This guide walks through the **8 tabs**. The full manual (FR/EN/ES) is in the project repository.

▶️ **Watch the video**: <https://youtu.be/yqZJnccHoSc?t=29>

*Screenshots taken with version **3.2.8** (dark-theme window, French interface), with sample logos made for the occasion. One exception: the “Review” window (§ 3) could not be recaptured, it is described from the manual.*

At the bottom left of the window, under the **Quit** button, you will find the author's logo, a **☕ Buy me a coffee** link and a **Join the Discord** link. At the bottom, a **status bar** (“Ready”, “2 images | 0 manual”…) and a **progress bar** during processing.

<a name="ch1"></a>

## 1 · Getting it

The project's **Releases** page: <https://github.com/shan-aya/DMD_GIF_creator/releases/latest>. It is a standalone executable: download it, run it, that's all.

⚠️ The executable is **not signed**: on first launch, Windows SmartScreen may show “Windows protected your PC”: **More info** then **Run anyway**. During a big batch, the application launches several copies of itself and writes many files; an anti-ransomware antivirus may wrongly react (false positive): restore from quarantine and add the application to the exclusions.

The tabs: **AUTO · MANUAL · VIDEO · GIF · TEXTSCROLL · SETTINGS · DEBUG · HELP**. Hovering over a non-obvious setting shows a tooltip; the HELP tab contains the full manual.

<a name="ch2"></a>

## 2 · AUTO tab: one image, six proposals

![The AUTO tab](img/gif-creator/en/gc_auto.png)

This is the tab for processing many images quickly. In the screenshot, two sample logos are loaded and the first is selected: on the left the **image list** and the **Image information** frame (name, format, dimensions, mode, weight); on the right the **original image** with the application's decision (“✓ Optimised kept (score 3.46), base Fill (scrolling): wide logo → Fill imposed”), the **main DMD preview** in round LEDs, and the **six proposals** with their score. Before anything is loaded, these areas stay black with “Waiting…” and “Drag and drop a folder or images here”.

### The global settings (top band)

| Setting | Role |
|---|---|
| **FPS** | Frames per second (1 to 60). |
| **Duration (s)** | Target duration of the animation. |
| **Scroll speed** | Scrolling speed (0.1 to 10). |
| **Contrast / Saturation** | Applied with a protection that avoids “burning” already light pixels to white. |
| **GIF colours** | Final palette: 8 to 256 colours. |
| **DMD mode / Force pixel-perfect** | Exact alignment to the LED grid and round-LED preview. **One shared box** for the AUTO, MANUAL, VIDEO and TEXTSCROLL tabs. |
| **Profile** | See below. |

Changing a setting restarts the analysis of the selected image.

### The profiles

A **profile** groups these settings and three options. Three are supplied:

| Profile | For what | Settings |
|---|---|---|
| **Generic** | Any use | No scroll rule, no cap, dark-logo inversion on, 10 fps. |
| **Recalbox logos (browsing)** | Logos shown while browsing | Scroll imposed from 2:1, round trip 30 s at most, 15 fps. |
| **DMD playlist** | GIFs played in a playlist | Scroll imposed from 2:1, no cap, 20 fps. |

The three options, editable by hand:

- **Scroll imposed from (W/H)**: a logo at least N times wider than tall scrolls (**Fill**) instead of being squashed (**Resize**). Nothing is cropped.
- **Invert dark logos**: a dark logo on a transparent background is invisible on a black DMD; the application tries its inverted version and only keeps it if it clearly wins. Inversion also changes the colours (an orange outline becomes blue).
- **Round-trip cap (s)**: beyond it, the scrolling is sped up (nothing is cropped).

Buttons: **➕** creates a profile, **✏** opens the profile, **💾** saves it, **🗑** deletes a custom profile or resets a supplied profile to its original values.

### Loading images

- **📁** a whole folder (always scanned recursively), **🖼️** files, or **drag and drop** into the window.
- Formats: **PNG, JPG, BMP, GIF and raw565**. Additions accumulate and are de-duplicated.
- **✓ / ✗ / ⇄**: select all / deselect / invert; **🗑 Clear**; **🔓 Re-allow** puts an already exported image back in play. Right-click or **Del** removes an image from the list.
- Clicking an image starts its analysis. Tens of thousands of images load in a few seconds.

### The six proposals

For each image, six renderings are computed:

1. **Resize**: the whole image, shrunk.
2. **Fill (scrolling)**: the larger image, which **scrolls**.
3. **Optimised**: the best of the two by score, with cleaning and pixel-perfect kept if they improve the result. **This is the one kept by default for a batch.**
4. to 6. **Artistic**: an effect (fade, wave, glitch…) on top of no. 3. **🔄 New proposal** draws another one.

Clicking a thumbnail chooses it. **🔒 Lock for batch** (proposals 1 to 3) imposes that proposal on **all** the images of the batch; only one at a time. The **DMD preview** shows what the panel will show; the **magnifier** and the **💡 LED brightness** slider appear on hover when pixel-perfect mode is ticked.

**A detailed logo almost always does better scrolling (Fill)** than being squashed.

### Processing a batch

- **🚀 Process all** or **✅ Process selection**; **⛔ Interrupt** stops.
- Choose a **different, empty** output folder: your sources are **never modified**. The sources' tree is reproduced.
- Images are processed **in parallel** (up to 12 at a time) at low priority: the PC stays usable.

<a name="ch3"></a>

## 3 · The quality score and the “Review” window

Each GIF gets a score from **0 to 100** (lit pixels, contrast, screen occupation, number of frames, duration) with its **reasons** (“screen almost empty”, “low contrast”…):

| Rating | Score |
|---|---|
| Excellent | 86 to 100 |
| Good | 71 to 85 |
| Acceptable | 51 to 70 |
| Weak | 31 to 50 |
| Bad | 0 to 30 |

It is a **review aid**, not a decision: the score does not measure brightness, judge by eye. At the end of a batch, the **🔍 Review** button (or the end-of-batch proposal) opens the review window. Its tooltip says: list of the last batch's GIFs, **sorted from the weakest to the best score**, with LED preview; an **Other folder…** button lets you review another one; weak GIFs can be **moved (never deleted)** to the sole `_a_revoir` folder. Without a processed batch, the button opens nothing. Here is the window (screenshot of version 3.2.2, same layout according to the manual):

![The Review window](img/gif-creator/en/gc_review.png)

- The list goes from the **weakest to the best**. Clicking a row shows the GIF in LED rendering and the **source image** on a grey checkerboard.
- **Threshold** (30 by default) + **Move ≤ threshold to _a_revoir**: weak GIFs are **moved, never deleted** (into `_a_revoir` of the output folder).
- **🪄 Suggest fixes ≤ threshold**: for each weak GIF, the application tries fixes of the **source image** (empty area removed, dark pixels lightened, gamma/levels, inversion) and rebuilds the GIF. The **Fix** column announces the gain (🪄 +40). **✓ Keep this version** replaces the GIF (the original goes to `_a_revoir/_avant_correction`); **✗ Refuse** changes nothing. A proposal must gain at least 10 points.
- **✎ Edit in MANUAL**: touch up by hand with the batch's settings.

The scores are saved in `dmd_scores.json` in the output folder.

<a name="ch4"></a>

## 4 · MANUAL tab: set everything yourself

![The MANUAL tab](img/gif-creator/en/gc_manual.png)

No automation: you choose each effect. Toolbar: **Load**, **Crop 128×32** (a 4:1 frame to the pixel), **Zone** (limit the effects to part of the image), **Undo / Redo** (full history), **Export GIF**, **Multi-image** and **Morphing** (fade between several images).

- **4 real-time sliders**: Brightness, Contrast, Saturation, Sharpness (no clipping protection: at high contrast you can “burn” the white, this is intended).
- **Filters**: blur, edges, emboss, invert, mirrors, 90° rotation, B&W, posterise, solarise, equalise, auto-contrast. **Zoom −/+/100%** enlarges the logo on the panel.
- **Drawing**: **Fill** (paint bucket) and **Magic eraser**, with a colour **Tolerance**.
- **Animation**: 18 types (scroll, fades, zoom, wave, bounce, spiral, glitch…), direction, FPS, speed, duration, **loop** (normal, ping-pong, infinite) and **advanced controls** (easing, start delay, reversal, bounce at edges, opacity).
- **Preview** regenerates the preview.

<a name="ch5"></a>

## 5 · VIDEO tab: a video passage as a GIF

![The VIDEO tab](img/gif-creator/en/gc_video.png)

Accepts MP4, MOV, AVI, MKV, WEBM… (drag and drop possible).

1. **📹 Load video**. For a very heavy video, a window offers to **cut** the passage you want; an alert warns if the selection exceeds 60% of the PC's free memory.
2. **Selection**: on the thumbnail strip, the **green handle** (start) and the **red** one (end) delimit the passage; the **cyan line** is the framing time (to look at a moment without changing the selection).
3. **Area of interest**, three modes: **🎯 Automatic tracking** (you draw a rectangle on the subject, it is tracked), **🪄 Auto framing (zoom)** (a single framing), **✋ Manual** (points in time, with area and zoom; **➕ Point here**, **🔍 Zoom here**).
4. Set FPS, duration, colours and **🪄 Automatic quality** (adjusts contrast, saturation, brightness from a few frames).
5. **🎬 Generate preview**, then **💾 Export GIF**. The **estimated weight** shows live.

<a name="ch6"></a>

## 6 · GIF tab: converting an existing GIF

![The GIF tab](img/gif-creator/en/gc_gif.png)

The screenshot shows a sample GIF (320×180, 24 frames) with **Framing: Fill (crop)**, **smart scroll**, **round trip** and **manual 128×32 frame** (Start / End).

It is **the same engine as the Discord bot** (`/gif`). Open a GIF (button, drag and drop, or **From a link…** for an http/https address of 25 MB at most): a line says whether it is **to be converted** (with the reasons) or **already in the right format**.

- **Automatic mode** (default): the application chooses settings and framing, compares the whole image with black bars against a **full-screen scroll**, and keeps the scroll if it wins by at least 5 points.
- **Unticked**: manual settings (contrast, saturation, brightness, black threshold, cleaning, colours, pixel perfect).
- **Framing**: Automatic, **Follow the subject**, **Black bars**, **Fill (crop)** with **smart scroll**, **Round trip**, speed ×0.5 to ×3, and **manual 128×32 frame** (green Start frame, orange End frame).
- **Export the DMD GIF…** (`name_dmd.gif`) or **the black-bars variant** (`name_dmd_bandes.gif`).
- Limits: 25 MB, 600 frames, 4096×4096 px.

<a name="ch7"></a>

## 7 · TEXTSCROLL tab: animated text

![The TEXTSCROLL tab](img/gif-creator/en/gc_textscroll.png)

In the screenshot: text “BIENVENUE SUR MON DMD”, Arial 20, **scroll_horizontal** animation, 10 fps, 4.5 s, i.e. “312 frames” and an estimated weight shown under the preview (**Animation: 312 frames @ 10 FPS · Duration 4.5 s · Estimated size 3744 KB**).

Type the text (several lines possible), choose the font (size 8 to 48, bold, italic, colour), an **effect** (3d, fire, snow, ice, metal, neon, graffiti, pixel_art, outline, shadow), a **colour effect** (rainbow, matrix, fire, gradient, with the “normal” effect) and an **animation** (horizontal or vertical scroll, wave, starwars, bounce, typewriter, explosion, matrix rain, spiral, glitch, fade, fixed). **Auto-fit** lengthens the duration for texts of more than 50 characters. **🎬 Generate preview**, then **💾 Export GIF**.

<a name="ch8"></a>

## 8 · SETTINGS, DEBUG, HELP

![The SETTINGS tab](img/gif-creator/en/gc_parametres.png)

- **SETTINGS**: language (FR/EN/ES, restart needed), dark or light theme, default GIF colours, **cores for batch processing** (Auto = cores − 2, 12 at most), AI cache, logs, and the “**Add the animation type to the file name**” box. ⚠️ Leave it **unticked**: otherwise files become `game_scroll.gif` and the DMD no longer finds them.
- **Watermark**: at the very bottom of the SETTINGS page (under “Logs”, outside the screenshot), the **DGC Watermark** frame explains that the GIFs created carry an invisible mark (no visible pixel modified; a clue, not proof: it disappears if the GIF is recoloured or re-encoded). **🔍 Check a GIF…** looks for this mark in a GIF or a raw565 file.
- **Clear cache**: erases the AI analysis cache (the **Enable AI cache** box speeds it up when you rerun the same image). **Export logs** saves the log to a file; **Save logs automatically** enables saving without going through the button.
- **Cores for batch processing**: the page shows the PC's number of logical cores (20 in the screenshot, “Auto (12)”) and recalls that the batch runs at low priority.

![The DEBUG tab](img/gif-creator/en/gc_debug.png)

- **DEBUG**: the live activity log. **Clear logs** empties the screen, **Auto-scroll** follows new lines, **Filter** keeps one level (ALL, INFO, WARNING, ERROR). The screenshot shows, after an animated text, the lines “Animated text: scroll_horizontal, 312 frames”. Useful for a bug report.

![The HELP tab](img/gif-creator/en/gc_aide.png)

- **HELP**: the manual in your language (`lisezmoi.md`) with a clickable table of contents (overview, one chapter per tab, the cross-cutting notion “DMD mode / Force pixel-perfect”). **Open in browser** shows it large. The built-in manual itself notes that its own images come from older versions: rely on this guide for the current look.

<a name="ch9"></a>

## 9 · Putting it on the DMD

- A few GIFs: DMD web page → **Media** (guide “Sending your GIFs: the Media page and the toolkit”).
- Many: toolkit → **Playlist** tab → **Add a PC folder…** (guide “Playlists: what the DMD plays when nothing is going on”).
- For game marquees: “animated marquees” tutorial.
- To share: guide “Sharing a GIF with the community” (Discord).

⚠️ Each frame weighs about **8 KB** on the SD card and in the DMD's heap: a very long or very smooth GIF has a cost. A scrolling logo lights more LEDs: on a panel powered from a simple USB port, a very bright image may cause restarts.

<a name="ch10"></a>

## 10 · Not working?

### My GIF is ugly or unreadable
Prefer **Fill / scroll** to **Resize** for a detailed logo, tick **Pixel-perfect**, look at the LED preview, and go through **Review** for the automatic fixes.

### My black logo is invisible
Enable **Invert dark logos** (profile) or use the **Review** fixes (“dark pixels lightened”).

### File names change (`game_scroll.gif`)
**SETTINGS** tab: untick “Add the animation type to the file name”.

### The antivirus blocks the application during a batch
Known false positive (see § 1).

→ To go further: guides “Sending your GIFs: the Media page and the toolkit”, “Playlists: what the DMD plays when nothing is going on”, “Sharing a GIF with the community”.
