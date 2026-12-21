# 42. 🖼️ The DMD shows still images although I have animations

**🇬🇧 English** · [🇫🇷 Français](still-images.fr.md) · [🇪🇸 Español](still-images.es.md)

> You copied `.raw565pack` files (animated marquees) to the card, but the DMD keeps showing the still image. Almost always: the **index was not rebuilt**, the files are **misplaced**, or the DMD was not **restarted**.

## The 3 usual causes

![The 3 usual causes](img/images-fixes/en/01_mode6.png)

**1.** **`games_cache.bin` not rebuilt or not copied**: toolkit → **Advanced** → **MODE 6** (« systems » folder = the card's), then copy the new `games_cache.bin` **to the card root**. Do not use this window's « Start copy »: it would copy the whole work folder.  
**2.** **Misplaced files**: packs must be in `systems\<system>\<Letter>\` with their `.meta`.  
**3.** **DMD not restarted** after the copy: power it off and on.

## Check Mode 6

![Check Mode 6](img/images-fixes/en/02_mode6_done.png)

Mode 6 ends with a completion message in the logs; if you do not see it, run it again.

## Other symptoms

• **Mode 4 lists `A`, `B`, `C` as systems**: you picked `neogeo` instead of its **parent** folder.  
• **Files renamed `game_scroll.gif`**: in DMD GIF Creator, **SETTINGS** tab, untick « Add animation type to filename », then redo the conversion.  
• **Removing a game's animation**: delete its `.raw565pack` **and** `.meta`, then redo Mode 6.  
• A still logo gives an **8,192-byte** pack, useless: delete it (with its `.meta`).

## Frequently asked questions

**The whole tutorial?**

See the **Animated marquees — DMD GIF Creator + Toolkit** thread in the forum, or the `/tuto` command.

---

*This sheet is also available on the project's Discord server: type `/fiche`.*
