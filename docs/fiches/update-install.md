# 51. 🔄 Adding new systems without reinstalling everything

**🇬🇧 English** · [🇫🇷 Français](update-install.fr.md) · [🇪🇸 Español](update-install.es.md)

> Did you add a system to your Recalbox or redo a scrape? No need to reinstall everything: in the **Installation** tab, click **Update my installation**. The toolkit **completes** your SD card or Raspberry Pi without erasing anything. Try **Simulation** first.

## 1 · When to use it

• You **added a system** (a new console with its games) to the Recalbox.  
• You **redid a scrape** and want new images.  
• Your DMD is **already installed** and working: what works is left alone.  
If the DMD is not installed yet, follow the “Guided installation” sheet instead.

## 2 · What is kept

• Nothing is erased.  
• The cache files are **completed**, never rebuilt from scratch.  
• The old caches are kept as `.bak`.  
• By default, no existing image is modified.

## 3 · Opening the tool

1. Start the toolkit, **Installation** tab, and choose **With a Recalbox** (without a Recalbox the frame does not appear: there are no systems to add).  
2. In the **Already installed?** frame, under the two situation cards, click **Update my installation**.

## 4 · The four steps

**1. Where is the installation?** **microSD card / folder**: pick the drive letter (or the folder that holds `systems`), then **Read the target**. **Raspberry Pi**: give the Pi's address, user and password, then **Read the target**.  
  
**2. Where do the ROMs and scrapes come from?** Give your Recalbox's ROMs folder (the one holding the systems) and its version. You can add **up to 3 sources**, for example two Recalbox: for the same game, the **top** source comes first. Click **List the systems**.  
  
**3. Which systems?** Systems **already on the target** are grey; you can still tick them for a new scrape. **Tick what is new** selects what is missing in one click. Ctrl or Shift to pick several.  
  
**4. For a system that is already there.** **Only the missing ones** (default): missing images are added, nothing else changes. **Replace everything**: same-name images are replaced by those of the new scrape; a text card never replaces a real logo.

## 5 · Trying without writing anything

Tick **Simulation (write nothing)** then **Update**: the window lists what would be done, system by system, and nothing is copied. Recommended the first time.

## 6 · Running the update

1. Untick the simulation.  
2. Click **Update** and read the summary: systems, chosen policy, target.  
3. Confirm. Allow **several minutes**: image extraction and conversion, then copying and cache update.  
4. At the end, the window says how many systems were added or updated, and how many had no images.  
For a **new** system, the tool also completes the missing default images and theme logos. It never overwrites those that exist.

## 7 · After the update

• **Raspberry Pi**: the Pi's service is restarted automatically.  
• **SD card**: put the card back in the DMD, then restart it.

## 8 · Removing a system, or cleaning the caches

In the **Advanced** tab, **Card caches** category:  
• **Mode 22: Remove a system.** It disappears from the caches (updated, never rebuilt); if you ask, its image folder is deleted too, and that is **permanent**. Other systems are not touched.  
• **Mode 23: Cache cleanup.** Brings the caches back in line with what is really on the card or Pi (for example after adding or deleting a system by hand). The analysis changes nothing; the fix keeps the old caches as `.bak`.  
In both cases: pick the target, **Read the target** (mode 22) or **Analyse** (mode 23), and you can run a **Simulation** first (mode 22). To **add** a system, use “Update my installation”.

## 9 · If something goes wrong

• **“No « systems » folder”**: pick the drive or the folder that holds `systems`.  
• **“Password refused by the Pi”**: check the Pi's user and password.  
• **“Pi unreachable”**: check the Pi's address and that it is on, on the same network as this PC.  
• **“System not found in the sources”**: the chosen ROMs folder does not contain that system.  
• **“Give at least one valid ROMs folder”**: the folder must hold systems with a `gamelist.xml`. Scrape on the Recalbox first.

## Frequently asked questions

**Does it erase my images or caches?**

No. The caches are completed (old ones kept as `.bak`) and, by default, no existing image is modified.

**Can I try everything safely?**

Yes: tick **Simulation (write nothing)**, the window lists what would be done without copying anything.

---

*This sheet is also available on the project's Discord server: type `/fiche`.*
