# 13. 🎞️ Making a GIF for the DMD with DMD GIF Creator

**🇬🇧 English** · [🇫🇷 Français](gif-creator.fr.md) · [🇪🇸 Español](gif-creator.es.md)

> **DMD GIF Creator** (Windows, free, no install) turns images, logos, videos and text into **128×32** GIFs that read well on the DMD. It judges what stays legible by itself and handles whole folders.

## Get it

**Releases** page: https://github.com/shan-aya/DMD_GIF_creator/releases/latest  
A standalone executable: download, run, done. FR/EN/ES manual on the project page.

## AUTO tab: one logo, six proposals

![AUTO tab: one logo, six proposals](img/gif-creator/en/01_loaded.png)

Load an image or a folder. For each, two 128×32 renderings are computed: **Resize** (whole image shrunk) and **Fill** (a larger image that **scrolls**), scored on legibility; the best is refined and three artistic variants complete the six proposals.  
**A detailed logo almost always does better scrolling (Fill)** than being squashed (Resize).

## Profiles and result

![Profiles and result](img/gif-creator/en/02_done.png)

A **profile** has the final say: *Generic*, *Recalbox logos (browsing)* (wide logos forced to scroll, round trip ≤ 30 s, 15 fps) or *DMD playlist* (20 fps). **Process all** writes the GIFs to a **different, empty** output folder; sources are never modified. Failures go to `_a_revoir`, never deleted.  
Other tabs: **MANUAL** (pixel-level editing), **VIDEO** (a video clip as a GIF), **TEXTSCROLL** (animated text).

## Getting it onto the DMD

• A few GIFs: DMD web page → **Media** (one by one).  
• Many: toolkit → **Playlist** tab → **Add a PC folder…** (see the Playlists sheet).  
• For game marquees: see the « animated marquees » tutorial.  
⚠️ Each frame weighs ~**8 KB** on the SD and in heap: a very long or very smooth GIF has a cost.

## Frequently asked questions

**My GIF looks bad or unreadable**

Prefer **Fill/scroll** over **Resize** for a detailed logo, turn on **Pixel-perfect**, and check the LED preview (×8 magnifier) before exporting.

**File names change (`game_scroll.gif`)**

**SETTINGS** tab: keep « Add animation type to filename » **unticked**, or the DMD will not find the files.

---

*This sheet is also available on the project's Discord server: type `/fiche`.*
