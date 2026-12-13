# 31. 📄 config.ini: the settings on the SD card

**🇬🇧 English** · [🇫🇷 Français](config-ini.fr.md) · [🇪🇸 Español](config-ini.es.md)

> All DMD settings live in a text file, **`config.ini`**, at the root of the microSD card. It is readable and commented (firmware 4.31 and later).

## Editing it by hand

Power off the DMD, put the card in the PC, open `config.ini` with Notepad, then put the card back and power on.  
• A line starting with `#` is a comment.  
• `1` = on, `0` = off.  
• Use neither `#` nor `;` in a value, Wi-Fi password included: the rest would be ignored.

## The web page rewrites the file

Every save from the web page **rewrites** the file: values are kept, but your comments are replaced and lines the page does not know are removed.

## Frequently asked questions

**Can I share my config.ini?**

Not as is: it holds your Wi-Fi credentials. Remove them before sending it.

---

*This sheet is also available on the project's Discord server: type `/fiche`.*
