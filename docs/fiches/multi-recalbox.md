# 26. 🔁 Several Recalbox, several DMDs

**🇬🇧 English** · [🇫🇷 Français](multi-recalbox.fr.md) · [🇪🇸 Español](multi-recalbox.es.md)

> One DMD can follow **up to 4 Recalbox** (it switches by itself to the one that answers), and several DMDs can follow the **same** Recalbox (an ESP32 and a Raspberry Pi at once, for instance).

## Several Recalbox, one DMD

![Several Recalbox, one DMD](img/multi-recalbox/en/01_multi.png)

DMD web page → **Wi-Fi**: list up to **4 Recalbox IPs**, comma-separated (or `recalbox_ips=` in `config.ini`), then choose **Target = Automatic** or a forced Recalbox (1 to 4).  
The DMD stays on the one that answers; when it shuts down, it **probes the others and switches by itself**, with no reconfiguration or restart. Packets from the other listed Recalbox are ignored so two consoles never mix. The toolkit (Modes 1 and 9) accepts several IPs too.

## Several DMDs, one Recalbox

Each DMD that announces itself to a Recalbox is fed by it (marquee, scores, achievements, widgets): an **ESP32 and a Raspberry Pi** can therefore show the same Recalbox at once, even with a single address. The choice stays on **each** DMD's web page: with 2 Recalbox and 2 DMDs, each follows its own. A DMD that has been silent for **2 minutes** is no longer fed.  
Requires the version 10 Recalbox scripts (**Mode 9**).

## Frequently asked questions

**Do I need to do anything when a Recalbox shuts down?**

No in **Automatic** mode: the DMD switches to another listed Recalbox by itself, or returns to its playlist.

**Do the scripts need installing on every Recalbox?**

Yes: run **Mode 9** for each one (the toolkit accepts several IPs).

---

*This sheet is also available on the project's Discord server: type `/fiche`.*
