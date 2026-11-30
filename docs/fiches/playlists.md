# ▶️ Playlists: choose, build, schedule

**🇬🇧 English** · [🇫🇷 Français](playlists.fr.md) · [🇪🇸 Español](playlists.es.md)

> A **playlist** = the GIFs the DMD plays when nothing is happening on Recalbox. You build it in the toolkit's **Playlist** tab, then **pick the active one** on the DMD web page.

## Build a playlist

![Build a playlist](img/playlists/en/01_playlist.png)

Toolkit → **Playlist** tab, pick the SD card (ESP32) or the Pi.  
• Tick a **whole folder**, or click its name to pick **file by file** (hover = animated preview).  
• **Add a PC folder…** imports your GIFs.  
• Type a **Playlist name** (new name = create, existing name = replace) then **Build the playlist**.  
**Whole-folder** playlists are easiest to maintain: future GIFs join them by themselves.

## Choose the one that plays

![Choose the one that plays](img/playlists/en/02_build.png)

DMD web page → **Display & Playlists**: **default playlist** + **random** play. You can also create, edit or delete playlists there from the SD folders (for big folders, prefer the toolkit).  
After a big add or removal of GIFs: the toolkit's orange **Regenerate playlist cache** button (rewrites `cache_master_gifs.dat`).

## Seasonal playlists

Toolkit → **Seasonal playlists…** (or the *Playlist* web page): schedule a playlist over a period that **repeats every year**: a calendar holiday (Halloween, Christmas, New Year, Valentine's Day, Easter) or free dates. **Exclusive** mode (replaces the default playlist) or **mixed** (added to it). Two exclusive periods cannot overlap.  
ESP32: restarts once if the day's playlist changes. Raspberry Pi: switches live.

## Frequently asked questions

**The DMD shows nothing when idle**

Its active playlist is empty (e.g. deleted along with an old pack). Rebuild it, then select it on the web page.

**`_2`, `_3` files appear**

A same-named but different file existed: the toolkit renames instead of overwriting silently.

**A very big pack (~11,000 GIFs)?**

Use the toolkit (never Explorer) and follow the ULTIMATE tutorial: `/tuto`.

---

*This sheet is also available on the project's Discord server: type `/fiche`.*
