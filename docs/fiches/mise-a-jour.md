# 27. ⬆️ Updating the DMD firmware (no cable)

**🇬🇧 English** · [🇫🇷 Français](mise-a-jour.fr.md) · [🇪🇸 Español](mise-a-jour.es.md)

> The USB cable is only needed for the **first** flash. After that, updates go over **Wi-Fi**: from the DMD web page or from the toolkit.

## From the web page (ESP32)

![From the web page (ESP32)](img/mise-a-jour/en/01_fw.png)

DMD web page → **Settings** → **Firmware** section: when a release is out, click **Update**.  
Allow about **2 minutes**: screen off for a while, several restarts. **Do not cut the power.** Size and SHA-256 are checked, and the previous version comes back by itself if the new one does not start.

## From the toolkit or on a Raspberry Pi

**ESP32**: toolkit → **Advanced** tab → **Mode 14**. It is disabled when the toolkit channel (stable or alpha) differs from the DMD's: get the toolkit of the DMD's channel.  
**Raspberry Pi**: web page → **Settings** → **Update now** (~1 minute), or toolkit **Mode 17**.

## After the update

Your settings and the microSD card content are kept. If the web page announces **new Recalbox scripts**, run **Mode 9** (or Mode 1) again.

## Frequently asked questions

**The update fails**

Check the DMD's Wi-Fi and Internet access. In **native Recalbox mode** with firmware 3.84 or older (`echec:heure`): untick native mode, update, tick it again. As a last resort, flash over USB.

---

*This sheet is also available on the project's Discord server: type `/fiche`.*
