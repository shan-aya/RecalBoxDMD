# 42. 🖼️ The DMD shows still images although I have animations

**🇬🇧 English** · [🇫🇷 Français](still-images.fr.md) · [🇪🇸 Español](still-images.es.md)

> You copied `.raw565pack` files (animated marquees) to the card, but the DMD still shows the still image. Almost always: the **index was not rebuilt**, the files are **badly arranged**, or the DMD did not **restart**.

▶️ **Watch the video**: <https://youtu.be/dUsHbUhF978?t=122>

## 1 · The 3 usual causes

![Mode 6](img/images-fixes/en/01_mode6.png)

1. **`games_cache.bin` not rebuilt or not copied**: toolkit → **Advanced** → **MODE 6** (“systems” folder = the card's), then copy the new `games_cache.bin` to the **root** of the card. Do not use this window's “Start the copy”: it would copy the whole working folder.
2. **Badly arranged files**: the packs must be in `systems\<system>\<Letter>\` with their `.meta`.
3. **DMD not restarted** after the copy: power it off and on again.

## 2 · Checking Mode 6

![Mode 6 finished](img/images-fixes/en/02_mode6_done.png)

Mode 6 ends with a completion message in the logs; if you do not see it, run it again.

## 3 · Other symptoms

- **Mode 4 lists `A`, `B`, `C` as systems**: you chose `neogeo` instead of its **parent** folder.
- **Files renamed `game_scroll.gif`**: in DMD GIF Creator, **SETTINGS** tab, untick “Add animation type to filename”, then redo the conversion.
- **Removing a game's animation**: delete its `.raw565pack` **and** its `.meta`, then redo Mode 6.
- A still logo produces an **8,192-byte** pack, which is useless: delete it (with its `.meta`).

## 4 · The full tutorial

See the **Animated marquees — DMD GIF Creator + Toolkit** thread in the forum, or the `/tuto` command.
