# 8. 📜 Install the Recalbox scripts (Mode 9)

**🇬🇧 English** · [🇫🇷 Français](recalbox-scripts.fr.md) · [🇪🇸 Español](recalbox-scripts.es.md)

> The scripts run on the Recalbox and tell the DMD what is going on: game selected, game launched, sleep… Without them, the DMD only plays its playlist. The guided installation already puts them in place; this sheet is for installing them on their own or **updating** them.

▶️ **Watch the video**: <https://youtu.be/vLLwTVWQPJs?t=241>

<a name="ch1"></a>

## 1 · Before you start

- The Recalbox is **on**, on the same network as the PC.
- The DMD is connected to Wi-Fi (Wi-Fi sheet).

<a name="ch2"></a>

## 2 · Install

1. Toolkit → **Advanced** tab → **Install Recalbox scripts** (Mode 9).
2. Check the **address or name of the Recalbox**. The toolkit detects it by itself (“Recalbox detected automatically” box). You can enter **several addresses separated by a comma** to equip several Recalboxes at once.
3. Click **Install / Update**.

![Mode 9 with its step-by-step guide](img/scripts-recalbox/en/m9_marche_a_suivre.png)

Before copying anything, the toolkit runs a **read-only check** on each Recalbox (over SSH): it reads its **version** and its **channel** (stable or alpha), takes the scripts from **the branch that matches that Recalbox**, and compares the **installed script set** with the one offered. If the installed set is **newer** than the one offered (installing would roll the scripts back), it asks for an **explicit confirmation**; if you decline, that Recalbox is skipped.

![Mode 9 of the toolkit: Recalbox scripts installation](img/scripts-recalbox/en/m9_fenetre.png)

4. **Restart the Recalbox**: once **all** the files are copied (message “✅ n/n file(s) installed”), the toolkit asks whether it may restart the Recalbox now. The default answer is **No**, and **a game in progress would be interrupted**: answer **Yes** only if nobody is playing. It restarts it over SSH; it is back about a minute later. If the restart fails, do it from its menu. The scripts are only taken into account at startup.

If the message is “⚠️ n/m file(s) installed”, the copy is **incomplete**: run Mode 9 again. If the Recalbox cannot be reached, the toolkit says so instead of copying.

![The question to restart the Recalbox](img/scripts-recalbox/en/m9_reboot.png)

The scripts are copied to the Recalbox’s `userscripts` folder (through the **network share** first, otherwise over **SSH**), and the old versions are removed. The toolkit also copies the missing hi-score files (`.hi`), **never overwriting** yours, and reports the result in the Progress frame.

<a name="ch3"></a>

## 3 · What gets installed

**Automatic** (nothing to do):

| Script | Role |
|---|---|
| marquee | game and system logo, sleep, shutdown |
| dmd_score | hi-score and game info |
| dmd_achievement | RetroAchievements |
| dmd_rbwidgets | current Challenge, rewards, health |
| dmd_vpx_config | Visual Pinball settings useful to the DMD |

These scripts rely on a folder of **support files**, `userscripts/dmd_helpers` (score calculations, Recalbox widgets, resynchronisation after a drop…): do not delete it.

**Manual** (`userscripts/manual` folder): six scripts, all named “DMD …” so they stay grouped in the list: **DMD Config Web** (configuration page), **DMD Diagnostic** (Wi-Fi and Recalbox link diagnostic on the DMD), **DMD Luminosite +10%** and **DMD Luminosite -10%**, **DMD Reboot** (restarts the DMD), **DMD WiFi Recovery** (Wi-Fi recovery). To run them: **Main menu** (Start) → **Advanced settings** → **User scripts**.

![The User scripts menu](img/scripts-recalbox/en/rb_scripts.png)

<a name="ch4"></a>

## 4 · How the DMD and the Recalbox find each other

The DMD contacts the addresses typed in **Recalbox IP** (Wi-Fi page). The automatic scripts then remember its address: they find it again even if it changes. Several DMDs can follow the same Recalbox.

<a name="ch5"></a>

## 5 · Update

After a firmware update, the DMD web page may tell you the scripts need updating: run Mode 9 again, then restart the Recalbox.

<a name="ch6"></a>

## 6 · 🥧 On a Raspberry Pi

Have an ESP32? Skip to the next part.

- These are the **same scripts** and the same Mode 9: nothing more to install.
- Type the Recalbox address in the Pi's **Wi-Fi** page. Without it, the Pi does not announce itself and no script reaches it.

<a name="ch7"></a>

## 7 · It does not work?

### The DMD stays on its playlist

1. Did you **restart the Recalbox** after the installation?
2. Is the **Recalbox IP** right (Wi-Fi page)?
3. Does the **Diagnostics** page get an answer from the Recalbox?
4. Is the **Native Recalbox mode** box unticked?

### A manual script does nothing

The manual scripts find the DMD by themselves. If they show “Aucun DMD trouve” (no DMD found), check that the DMD is on and on the same network, then restart the Recalbox. If a script still has no effect, run the toolkit's Mode 9 again to install the up-to-date scripts.
