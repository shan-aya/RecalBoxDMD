# 37. 🐢 The DMD web page is slow or does not load

**🇬🇧 English** · [🇫🇷 Français](slow-web-config.fr.md) · [🇪🇸 Español](slow-web-config.es.md)

> The DMD is not a web server: it draws, talks to the Recalbox and serves your pages **with the same resources**. A page being slow from time to time is **normal**. The right reflex: **do not hammer anything**.

## 1 · The right reflexes

![The web page](img/webconfig-lent/en/01_page.png)

- **Do not reload in bursts**: each attempt is a new request competing with what the DMD is already doing.
- **One tab, one device** at a time on the page. The DMD's server handles only **one connection at a time**: this is also why the toolkit runs only **one measurement** at a time (Diagnostics tab); close it before opening the web page.
- **Wait for your browser's error** (timeout, page unreachable) before retrying; **one** new attempt is usually enough.
- If it still does not load: **restart the DMD** (cut and restore the power).

## 2 · For large volumes

The web page suits a few settings and a few GIFs. For many files, big folders or heavy playlists, use the **PC toolkit**: it is designed for that, with resume and a progress bar.

## 3 · And if it is the network?

Check the Wi-Fi signal with the **diagnostic** (short press on BOOT, or the **Diagnostics** page): a weak signal or dropouts slow everything down (guide “Wi-Fi”). A brief dropout recovers by itself. If the signal is good but the page loads badly, see the guide “Router Wi-Fi settings”.

## 4 · My settings do not save

The DMD **refuses** to save in two cases:

- **Page badly loaded**: if the **Wi-Fi** or **playlist** fields arrive empty although a value is configured, it answers “the page did not load the configuration (empty fields) – nothing saved, reload the page”. This is a protection: a slow or interrupted page could otherwise **erase your Wi-Fi**. **Reload the page, wait until it is complete**, then save.
- **“Widgets only” background with no active widget**: enable at least one widget (the clock counts) or choose the “GIF playlist” background.

If saving fails for another reason, **reinsert the microSD card** and try **once** more (see “Nothing displays”).
