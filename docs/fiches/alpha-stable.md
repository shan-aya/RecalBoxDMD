# 🧪 Stable or alpha channel: which to use?

**🇬🇧 English** · [🇫🇷 Français](alpha-stable.fr.md) · [🇪🇸 Español](alpha-stable.es.md)

> The project publishes on **two channels**: **stable** (for everyone) and **alpha** (for testers, with new features early and Recalbox alpha versions). Stable users should **not** install the alpha.

## Two channels

![Two channels](img/canaux-alpha/en/01_canaux.png)

• **Stable**: tested releases, offered by default. It is the right choice if you are unsure.  
• **Alpha**: new features early, for **testers** who want to help. The DMD title shows `ALPHA` (in red) or `STABLE` with the version number. An alpha may contain bugs.  
Update alerts in the toolkit and on the web page follow **your DMD's channel**.

## Switching channel

DMD web page → **Settings** → **Channel** section: choosing a channel **downloads and installs** that channel's firmware (and, on a Pi, daemon). The toolkit reads the DMD's channel, warns you of a mismatch and downloads the matching toolkit. **To go back to stable**, use the same section. Keep the DMD **powered** during the operation.

## Becoming a tester on the Discord

In the welcome channel, the **Tester** button (or the `/alpha` command) gives the **Tester** role: it opens the **private alpha support forum** and the **test plan**. Pick tests in **#alpha-tests**, report the result with **`/alphatest`** (progress: `/alphaprogress`). Always give your versions (Recalbox, firmware, toolkit).

## Frequently asked questions

**Can I put the alpha on a DMD I use daily?**

It is possible but not advised: an alpha may have bugs. If you are not a tester, stay on **stable**.

**The toolkit Wi-Fi update (Mode 14) is greyed out**

Mode 14 is disabled when the toolkit's channel and the DMD's **differ**. Put them on the same channel (toolkit Settings) or change the DMD's channel from its web page.

---

*This sheet is also available on the project's Discord server: type `/fiche`.*
