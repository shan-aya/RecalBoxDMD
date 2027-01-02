# 25. 🎰 Virtual pinball (VPX): the table's DMD, live

**🇬🇧 English** · [🇫🇷 Français](pinball-vpx.fr.md) · [🇪🇸 Español](pinball-vpx.es.md)

> Launch a **Visual Pinball (VPX)** table from Recalbox: the DMD shows the table's DMD image **live**. It behaves like a **ZeDMD-WiFi** display for VPX's DMDUtil plugin. During the table, the playlist and the Recalbox screens are suspended; when it ends, everything comes back by itself. Valid for the DMD on ESP32 and on Raspberry Pi.

▶️ **Watch the video**: <https://youtu.be/iW8qF9vjtqo?t=95>

![A table on the DMD](img/pinball-vpx/en/01_table.gif)

## 1 · How it works

1. You launch a table from EmulationStation. Visual Pinball sends the table's DMD images, over the network, to the DMD's IP address (this is the **DMDUtil** plugin, set for a "ZeDMD WiFi").
2. **At the first valid packet**, the DMD switches **on the spot**: no restart. The playlist is suspended, the screen shows the table.
3. **At the end of the game**, the Recalbox tells the DMD (`marquee` script, end-of-game event): it leaves Pinball mode **right away**. Safety net: if the images stop, it resumes by itself after **5 seconds** of silence.
4. During the table, the "Recalbox connected / offline" alerts are set aside, so they do not show over the table. Your brightness is restored on exit.

## 2 · Setting up

### DMD side: the "Pinball mode (VPX)" option

![The Startup and modes block](img/pinball-vpx/en/pinball_bloc_demarrage.png)

Web page → **Settings** → **Startup and modes** block → **Pinball mode (VPX)** box. It is **ticked by default** (firmware 3.58 and later); on an older DMD or if you unticked it, tick it, **Save & Reboot**. The setting only takes effect **at the DMD's restart**.

![The help bubble](img/pinball-vpx/en/pinball_aide.png)

⚠️ **Read the bubble's warning**: ticking this option **allows a Recalbox script to automatically modify** Visual Pinball's configuration file (`VPinballX-configgen.ini`) when the Recalbox starts and after each game. Unticked, the script is **inactive** and no Recalbox file is touched.

> In this firmware version, the bubble text still says "disabled by default": that is a text error, the box is indeed ticked by default.

### Recalbox side: the `dmd_vpx_config` script (Mode 9)

With the **Mode 9 scripts** installed, there is **nothing to type by hand**: the `dmd_vpx_config` script takes care of it. It acts:

- when EmulationStation **starts**, and **after each end of game**;
- never while a table is running: it waits for VPX to exit (3 minutes at most).

It guarantees in `VPinballX-configgen.ini`:

```
[Plugin.DMDUtil]
Enable = 1
ZeDMDWiFiEnabled = 1
ZeDMDWiFiAddr = <DMD IP>

[Plugin.AlphaDMD]
Enable = 1
```

- **The DMD's IP** is that of the DMD that really answers this Recalbox. If the file contains an **outdated** one (old DMD replaced), it is **corrected**.
- It touches **only these keys**. A copy of the original file is made **only once**: `VPinballX-configgen.ini.bak-dmd-autoconfig`.
- **Before each game launch**, it also sets `pinball.externaldmd=zedmd` in `recalbox.conf` (copy: `recalbox.conf.bak-dmd-externaldmd`). Without this line, Recalbox **erases** DMDUtil's `Enable` setting at each launch and VPX would send nothing. It never overwrites another choice of yours (Pixelcade, dmdserver…).
- Log: `/recalbox/share/system/logs/dmd_vpx_config.log` (one line only when it fixes something or has to wait).
- To turn auto-configuration off **for good**: create the file `/recalbox/share/userscripts/dmd_helpers/vpx_autoconfig.disabled`.

### If you prefer to set everything by hand

Edit `/recalbox/share/system/configs/vpinball/VPinballX-configgen.ini` with the lines above (`ZeDMDWiFiAddr` = this DMD's IP, with no comment at the end of the line).

## 3 · ⚠️ The .ini file trap

Edit this `.ini` **only when no table is running**: VPX **rewrites it when it closes**, from its memory; any change made during a table is lost. A Recalbox update can also reset it: the script puts it back at the next start.

To check: `vpinball.log` must contain `ZeDMD WiFi enabled, connected to <IP>`.

## 4 · With native Recalbox mode

If your Recalbox drives the screen itself (**Native Recalbox mode**, dedicated guide), the DMD's **Pinball mode (VPX)** option is **greyed out**: the DMD announces "pinball disabled" to the Recalbox. In that case, the Recalbox setting rules: Visual Pinball's **external DMD: zedmd** option and the **ZeDMD WiFi** address (`dmd.zedmd.wifi`) = the DMD's IP. The `dmd_vpx_config` script aligns on that address, so you only enter it **in one place**.

## 5 · Depending on the table

- **Alphanumeric display** (Bally, Williams): **AlphaDMD** plugin (enabled by the script).
- **Serum-colorized table**: `[Plugin.Serum]` and `SerumPath = <table folder>/altcolor` in the table's `.ini` (otherwise `Serum: No colorization file found`).
- Big DMDs (for example 192×64) are **scaled down to 128×32**. 256×64 tables have not been tested.
- Nothing to show for electromechanical tables or those using PinUP Player.

Tested **only with Recalbox** (DMD 128×32, Big Bang Bar, 6 alphanumeric tables out of 8, one colorized table, Batman).

## 6 · It doesn't work?

### The DMD does not light up during the table
Check in order:
1. **Pinball mode (VPX)** ticked and DMD **restarted**;
2. the **Mode 9** scripts are installed (otherwise, set the `.ini` by hand);
3. `ZeDMDWiFiAddr` equals the DMD's right IP (fixed address: see the "Wi-Fi" guide);
4. the line `ZeDMD WiFi enabled, connected to…` in `vpinball.log`;
5. the `dmd_vpx_config.log` log: "DMD IP unknown" means the DMD has not yet shown itself to the Recalbox.

### My .ini settings disappeared
VPX rewrites the file when it closes, and Recalbox can reset it: run **Mode 9** again or restart EmulationStation (the `dmd_vpx_config` script puts them back).

### The DMD stays on the table after the game
It must resume right at the end of the game, or 5 seconds after the images stop. If not, check that the Mode 9 scripts are up to date (it is the `marquee` script that tells the DMD).

### I want the Recalbox to stop touching these files
Untick **Pinball mode (VPX)** (then restart the DMD), or create `vpx_autoconfig.disabled`.

→ To go further: the "DMD settings", "Native Recalbox mode" and "Wi-Fi" guides.
