# 38. 🐢 The DMD web page is slow or does not load

**🇬🇧 English** · [🇫🇷 Français](slow-web-config.fr.md) · [🇪🇸 Español](slow-web-config.es.md)

> The DMD is not a web server: it draws, talks to Recalbox and serves your pages **with the same resources**. A page being slow now and then is **normal**. The right reflex: **do not hammer it**.

## The right reflexes

![The right reflexes](img/webconfig-lent/en/01_page.png)

• **Do not refresh in bursts**: each attempt is a new request competing with what the DMD is already doing.  
• **One tab, one device** at a time on the page.  
• **Wait for your browser's own error** (timeout, page unreachable) before retrying; **one** retry is usually enough.  
• If it still does not load: **restart the DMD** (cut and restore the power).

## For large volumes

The web page suits a few settings and a few GIFs. For many files, big folders or heavy playlists, use the **PC toolkit**: it is built for that, with resume and a progress bar.

## What if it is the network?

Check the Wi-Fi signal with the **diagnostic** (short press on BOOT, or the **Diagnostic** page): a weak signal or drops slow everything down. See the Wi-Fi sheet. A brief drop recovers by itself.

## Frequently asked questions

**My settings do not save**

The DMD only answers OK once the save to the card is verified, and refuses empty Wi-Fi or playlist fields. If it fails, **reseat the microSD card** (a marginal card prevents writing) and retry once.

---

*This sheet is also available on the project's Discord server: type `/fiche`.*
