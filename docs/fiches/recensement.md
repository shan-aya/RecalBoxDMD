# 34. 📊 The anonymous DMD census

**🇬🇧 English** · [🇫🇷 Français](recensement.fr.md) · [🇪🇸 Español](recensement.es.md)

> To know how many DMDs are running and on which versions, each DMD sends a tiny **anonymous ping**. You can turn it off.

## What is sent

A **scrambled identifier** (a fingerprint computed from the chip, never the MAC address itself), the platform (ESP32 or Pi), the version and the channel (stable or alpha). No name, no stored IP address, no link with your Discord account.

## When

Only when the version or channel changes, or once every 30 days. Never during a game. Built into the ESP32 since firmware 4.32; for an older DMD, the toolkit may count it instead.

## Turning it off

In `config.ini` on the SD card: `anon_stats=0`, then restart the DMD. Nothing is sent any more.

## Frequently asked questions

**Is it mandatory?**

No: with `anon_stats=0` the DMD works exactly the same.

---

*This sheet is also available on the project's Discord server: type `/fiche`.*
