# 18. 🖼️ Fallback image and boot animations

**🇬🇧 English** · [🇫🇷 Français](fallback-boot.fr.md) · [🇪🇸 Español](fallback-boot.es.md)

> Two small customisations: the **fallback image** shown when no image matches the game, and the **boot animation** (with festive versions).

## The fallback image (Mode 10)

![The fallback image (Mode 10)](img/secours-boot/en/01_default.png)

When nothing matches a game (no image, no text card), the DMD shows the fallback image. **4 are supplied** (Recalbox, JAMMA, RGB Dual, RGB Dual 2), or **import your own** (automatically resized to 128×32).  
Toolkit → **Advanced** → **Mode 10**: pick or reset the image; it is **sent to the DMD over Wi-Fi** (ESP32 and Pi), without removing the SD card. It can also be chosen in Mode 1.

## The other supplied images

![The other supplied images](img/secours-boot/en/02_jamma.png)

Example: the **JAMMA** theme.

## The boot animation (Mode 19)

At startup the DMD plays the **Shan_ayA** animation, and its **festive version** around **Halloween, Christmas, New Year, Valentine's Day and Easter**. On the Pi, the six files (`gifs/_boot/`) come with the daemon update. On ESP32, or to resend them: toolkit → **Mode 19** sends them over Wi-Fi, verified (size and hash).

## Frequently asked questions

**I want a silent start**

DMD web page → **Settings** → **silent** or normal start.

**The fallback image shows for all my games**

The game images are not on the card: run **Mode 1** again (or check with **Mode 8**), and see the **System logos** sheet.

---

*This sheet is also available on the project's Discord server: type `/fiche`.*
