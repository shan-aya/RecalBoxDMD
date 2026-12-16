# 5. 🧭 Guided installation — from assembly to first boot

**🇬🇧 English** · [🇫🇷 Français](guided-install.fr.md) · [🇪🇸 Español](guided-install.es.md)

> The detailed, screen-by-screen guide to preparing your RecalboxDMD display on ESP32 or Raspberry Pi, with or without Recalbox: assembly, flashing, every question of the toolkit, first boot and troubleshooting. Each chapter says who it is for.

▶️ **Watch the video**: <https://youtu.be/kKSuOijbCMI>

<a name="ch0"></a>

## 0 · Choose your route

![0 · Choose your route](img/installation-guidee/en/00_1.png)

**Chapter 0 · Your route** (Everyone)  
This guide takes you to a DMD that lights up and shows something. Find your case and read only these chapters:  
• **ESP32 with Recalbox**: 1, 2, 3, 5, 6, 7, 8, 9, 11, 12, 13, 15, 16  
• **ESP32 without Recalbox**: 1, 2, 3, 5, 7, 9, 11, 12, 13, 16  
• **Raspberry Pi with Recalbox**: 1, 4, 5, 6, 8, 10, 11, 12, 14, 15, 16  
• **Raspberry Pi without Recalbox**: 1, 4, 5, 10, 11, 12, 14, 16  
**ESP32 or Raspberry Pi?** The features are the same. The ESP32 is cheaper and builds without soldering with the DMDos board; the Pi drives the panels through a HUB75 hat.  
Good to know: the installation on the PC takes about ten minutes (more with many games) and can be paused.

<a name="ch1"></a>

## 1.1 · What you need on the PC side

![1.1 · What you need on the PC side](img/installation-guidee/en/01_1.png)

**Chapter 1 · Before you start** (Everyone)  
• A **Windows PC**.  
• A **card reader**.  
• A **branded microSD card**: **8 GB or more** for the ESP32 DMD, **16 GB or more** for a Raspberry Pi. A no-name card is the first cause of odd symptoms (lost settings, frozen image, back to the Wi-Fi screen).  
• For the ESP32 DMD: a USB **data** cable for flashing.  
The card is prepared entirely on the PC, without the DMD.

## 1.2 · If you have a Recalbox

![1.2 · If you have a Recalbox](img/installation-guidee/en/01_2.png)

Before starting the toolkit, check three things:  
**1.** The Recalbox works and its games are **scraped**, with their **logos** (see the « Scraping your games » sheet if not).  
**2.** It is **switched on**.  
**3.** It is on the **same network** as the PC.  
A game without a logo gets a plain card with its name.

## 1.3 · Download the toolkit

![1.3 · Download the toolkit](img/installation-guidee/en/01_3.png)

**1.** Open the releases page: https://github.com/shan-aya/RecalBoxDMD/releases/latest  
**2.** Take the latest **stable** version, not an ALPHA pre-release.  
**3.** Choose the **Windows installer** (`…_Setup.exe`, recommended) or the **portable** version (a single file, no installation).  
**4.** Start « RecalBoxDMD Toolkit ».

<a name="ch2"></a>

## 2.1 · The parts of the ESP32 DMD

![2.1 · The parts of the ESP32 DMD](img/installation-guidee/en/02_1.png)

**Chapter 2 · Building the ESP32 DMD** (ESP32 DMD)  
*ESP32 DMD only. Already built, or Raspberry Pi: go to chapter 3 or 4.*  
• **2 HUB75 LED panels, 64×32**, in the size that suits your cabinet  
• **1 DMDos Board V3** (built-in microSD reader)  
• **1 ESP32**  
• **1 power supply, 5 V, 4 A or more**  
• **1 screwdriver** and **M3 screws** (often not supplied)  
No soldering. Allow about five minutes to build it.

## 2.2 · Step 1: join the panels

![2.2 · Step 1: join the panels](img/installation-guidee/en/02_2.png)

Lay both panels **face down**, side by side, on a surface that will not scratch them. Join them with the **connector pieces** supplied with the DMDos board, without overtightening.  
Look at the back: the markings and components must face **the same way** on both panels.

## 2.3 · Step 2: link the panels

![2.3 · Step 2: link the panels](img/installation-guidee/en/02_3.png)

Plug the **ribbon** from the **output** of the first panel to the **input** of the second.  
Push each connector fully in: a badly seated ribbon leaves half the screen black or garbled.

## 2.4 · Step 3: fit the DMDos board

![2.4 · Step 3: fit the DMDos board](img/installation-guidee/en/02_4.png)

The board goes on the **input** connector of the first panel.  
⚠️ The two connectors look alike, but the board **only works on the input**. If nothing shows at the end, check this first.

## 2.5 · Step 4: wire the power

![2.5 · Step 4: wire the power](img/installation-guidee/en/02_5.png)

Screw the power wires of **both** panels into the board's terminal block:  
• **red** wire on **+5 V** (RED)  
• **black** wire on **ground** (BLACK, GND)  
Tug each wire gently to make sure it holds. Do not power it yet: the microSD card and the ESP32 come in chapter 13.  
Assembly pictures: Jamyz Gaming's tutorial, https://youtu.be/xF8O88XXSwU

<a name="ch3"></a>

## 3.1 · Open the web installer

![3.1 · Open the web installer](img/installation-guidee/en/03_1.png)

**Chapter 3 · Flashing the ESP32** (ESP32 DMD)  
*ESP32 DMD only. Already flashed: next chapter.* Done **only once**: later updates need no cable.  
**1.** Plug the ESP32 into the PC with a USB **data** cable (a charge-only cable shows no port at all).  
**2.** Close any program using the serial port (serial monitor, toolkit).  
**3.** Open with **Chrome or Edge** (not Firefox): https://shan-aya.github.io/RecalBoxDMD/install/

## 3.2 · Flash the board

![3.2 · Flash the board](img/installation-guidee/en/03_2.png)

**1.** Click **Install RecalBoxDMD**.  
**2.** In the browser window, pick the ESP32's **COM port** (unplug and plug it back to see which one appears).  
**3.** Tick **Erase device** for a first install, or if the board had another firmware.  
**4.** Wait for the end, about a minute, without unplugging.  
**5.** Unplug the ESP32.

## 3.3 · No COM port?

![3.3 · No COM port?](img/installation-guidee/en/03_3.png)

In this order:  
**1.** Try another cable (**data**).  
**2.** Try another USB port on the PC.  
**3.** Install your board's USB driver: **CP2102** or **CH340/CH341** (links at the bottom of the installer page).  
**4.** Unplug, plug back, reload the page.  
⚠️ Do not load the DMDos firmware: only its hardware and board are used here.

<a name="ch4"></a>

## 4.1 · The parts of the Raspberry Pi DMD

![4.1 · The parts of the Raspberry Pi DMD](img/installation-guidee/en/04_1.png)

**Chapter 4 · Building the Raspberry Pi DMD** (Raspberry Pi)  
*Raspberry Pi only.*  
• **Raspberry Pi 3B or 4**  
• **1 HUB75 hat** of the RPI2DMD type (or MM Workshop « PiDMD »)  
• **2 HUB75 LED panels, 64×32**, in the size that suits your cabinet, their **ribbons** and **power supply**  
The microSD card is prepared in chapter 10: put nothing on it beforehand.

## 4.2 · Step 1: fit the hat

![4.2 · Step 1: fit the hat](img/installation-guidee/en/04_2.png)

With the Pi **unplugged**, push the hat onto the pins (GPIO), well aligned and all the way down. Being one row off stops any display.  
Picture: MM Workshop board; other models exist.

## 4.3 · Step 2: connect the ribbons

![4.3 · Step 2: connect the ribbons](img/installation-guidee/en/04_3.png)

On the back of each panel, the **arrows** give the direction.  
**1.** One ribbon goes from the hat to the **input** of the first panel.  
**2.** A second ribbon goes from the **output** of the first to the **input** of the next.

## 4.4 · Step 3: power and button

![4.4 · Step 3: power and button](img/installation-guidee/en/04_4.png)

Power the panels and the Pi following the **instructions of your hat's seller**.  
A **button** can be added between pin **GPIO 21** and ground: it is optional.  
Do not power up before the microSD card is in (chapter 10).  
Photos: RPI2DMD shop.

<a name="ch5"></a>

## 5.1 · Your two choices

![5.1 · Your two choices](img/installation-guidee/en/05_1.png)

**Chapter 5 · Home screen: two choices** (Everyone)  
Open the toolkit, **Installation** tab.  
**Step 1, your setup**  
• *Without Recalbox*: the DMD shows GIFs, a clock and widgets, on its own.  
• *With a Recalbox*: the same, plus the logos and info of your games.  
**Step 2, your device**: *ESP32 DMD* or *Raspberry Pi*. This decides which card is prepared: check it.

## 5.2 · Check, then start

![5.2 · Check, then start](img/installation-guidee/en/05_2.png)

**Step 3**: the toolkit looks for your Recalbox by itself and reminds you what to have at hand. A green « Recalbox found » is all you need. Otherwise switch it on and click **Check again**.  
The left box lists the main stages and their duration (about 10 minutes in total).  
**Step 4**: click **Start the installation**. The guide asks its questions one by one (the list is on the left), then works on its own. **Cancel installation** stays possible during the questions.

<a name="ch6"></a>

## 6.1 · Games folder and systems

![6.1 · Games folder and systems](img/installation-guidee/en/06_1.png)

**Chapter 6 · Your games** (With Recalbox)  
*With Recalbox only.*  
**Games folder**: give the **ROMS** folder of your Recalbox, on the network (share) or on a disk, with **Browse**, then **Next**.  
**Systems to process**: everything is ticked by default. Untick what you do not need (**Tick all / Untick all** help): the installation gets shorter. Then **Next**.  
If the list is empty, the folder is not the right one: go one level up or down.

## 6.2 · Your Recalbox version

![6.2 · Your Recalbox version](img/installation-guidee/en/06_2.png)

This is **the most important** question: it tells the toolkit where to look for the logos.  
• Keep the suggestion if unsure, the toolkit checks it right after.  
• **How to scrape?** shows the settings to make in Recalbox.  
• ⚠️ **Clean folders before scraping** deletes the old pictures of the chosen profile (not the games). It **cannot be undone**: only use it if you are going to scrape again.  
Then **Continue**.

## 6.3 · Recalbox 10.1 and later: « logo » field

![6.3 · Recalbox 10.1 and later: « logo » field](img/installation-guidee/en/06_3.png)

In Recalbox, **SCRAPER** menu, set **SELECT LOGO TYPE** to **CLEAR**, then run the scrape.  
If your games had already been scraped another way, check the **filter**: « only non scraped » would skip them.

## 6.4 · Older versions: « marquee »

![6.4 · Older versions: « marquee »](img/installation-guidee/en/06_4.png)

Without the « SELECT LOGO TYPE » field (Recalbox 9.x, and 10.0.x too), set **Select thumbnail type** to **MARQUEE**, not the « image type ».  
Then choose the matching profile in the toolkit.

## 6.5 · The logo check

![6.5 · The logo check](img/installation-guidee/en/06_5.png)

The toolkit checks your choice on a sample of games. If it finds few logos, it shows the counts and suggests the version that fits better.  
⚠️ This advice is only reliable after a **complete scrape**, with the same settings everywhere. If only some systems were scraped, scrape again before accepting.

## 6.6 · Description language

![6.6 · Description language](img/installation-guidee/en/06_6.png)

A game's description is shown in the **language used for the scrape**: it is never translated.  
If that is the right one, answer **Yes**. Otherwise, scrape again in Recalbox with the right language first, then come back.

<a name="ch7"></a>

## 7.1 · Choose and test the network

![7.1 · Choose and test the network](img/installation-guidee/en/07_1.png)

**Chapter 7 · The ESP32 DMD's Wi-Fi** (ESP32 DMD)  
*ESP32 DMD only (on Raspberry Pi, Wi-Fi is set in chapter 10).*  
**1.** Choose your **2.4 GHz** network in the list (5 GHz does not work). **Refresh** searches again.  
**2.** Type the password (the eye lets you read it back).  
**3.** Click **Verify**: the PC connects to it for a moment to test it.  
**4.** **Continue** becomes active when the test succeeds.  
**Skip** is possible: the DMD will create its own network **RecalBox-DMD-Config** on first boot, to be set up from a phone.

## 7.2 · An address that does not change

![7.2 · An address that does not change](img/installation-guidee/en/07_2.png)

The Recalbox scripts reach the DMD by its address: if it changes, nothing shows any more, with no error message.  
Choose **one** method only:  
• **Address reservation on your router**: the simplest.  
• **Fixed address** in the toolkit: tick the box, then fill in the fields.  
⚠️ Never both: it creates conflicts that are hard to diagnose.

<a name="ch8"></a>

## 8.1 · The detected Recalbox

![8.1 · The detected Recalbox](img/installation-guidee/en/08_1.png)

**Chapter 8 · The Recalbox and its looks** (With Recalbox)  
*With Recalbox only.*  
The toolkit shows the address it found. Check it is **the right one** (especially if several Recalbox are on), then **Yes** to install the scripts on it.

## 8.2 · Other Recalbox

![8.2 · Other Recalbox](img/installation-guidee/en/08_2.png)

Have several? Type their addresses **separated by commas**, otherwise leave empty.  
The DMD switches by itself to the one that is on.

## 8.3 · Recalbox unreachable

![8.3 · Recalbox unreachable](img/installation-guidee/en/08_3.png)

**1.** Check it is on and on the same network.  
**2.** Click **Re-enter IP** and type its address (shown in the Recalbox network settings).  
**3.** Still nothing: **Mode 9 later**, and carry on. You will install the scripts afterwards from the **Advanced** tab, or by copying them into `share/userscripts`.  
⚠️ Without the scripts, the DMD only shows the playlist and the clock.

## 8.4 · The fallback image

![8.4 · The fallback image](img/installation-guidee/en/08_4.png)

This is the picture shown when a game or a system has nothing to show.  
• **No**: the project's artwork is used.  
• **Yes**: pick a proposal, or **Import my image** (automatically resized to 128×32).  
It can be changed later from the **Advanced** tab. System pictures are installed in three languages and follow your Recalbox.

## 8.5 · Themes

![8.5 · Themes](img/installation-guidee/en/08_5.png)

The DMD can show the **console logos of the theme** you use in Recalbox.  
• **Yes**: then tick the themes to install (at least the one you use).  
• **No**: the default logos are kept; can be changed later on the DMD web page.

<a name="ch9"></a>

## 9 · Choose and format the card

![9 · Choose and format the card](img/installation-guidee/en/09_1.png)

**Chapter 9 · The ESP32 DMD's card** (ESP32 DMD)  
*ESP32 DMD only.*  
**1.** Insert the card into the PC, click **Refresh**.  
**2.** Select it: check the **letter** and the **size**.  
**3.** New card, exFAT or larger than 32 GB: **Format as FAT32**.  
⚠️ Formatting **erases everything**: check the drive letter twice.  
**4.** **OK**.  
Card not listed? Reinsert it, refresh, try another reader, check it shows in Windows Explorer.

<a name="ch10"></a>

## 10.1 · The card to write

![10.1 · The card to write](img/installation-guidee/en/10_1.png)

**Chapter 10 · The Raspberry Pi's card** (Raspberry Pi)  
*Raspberry Pi only.*  
Insert a card of **at least 16 GB** and choose it in « microSD card to write ».  
⚠️ It will be **completely erased**: check it is the right one.  
**System image**: leave *Automatic*, Raspberry Pi OS Lite is downloaded and verified by itself.

## 10.2 · The Pi settings

![10.2 · The Pi settings](img/installation-guidee/en/10_2.png)

**Pi name**: `rbpidmd` is fine.  
**User** and **password** (six characters at least), to be confirmed. Write them down.  
**Wi-Fi**: **Scan**, choose your network, type its password. With an Ethernet cable, **leave empty**.  
**Wi-Fi country**: yours.  
**Recalbox IP**: **Detect**, or type it (up to 4, separated by commas). Without Recalbox, leave empty.

## 10.3 · Writing

![10.3 · Writing](img/installation-guidee/en/10_3.png)

Windows asks for **administrator permission** to write the card: accept.  
Let the writing finish without removing the card.

<a name="ch11"></a>

## 11.1 · Quotes

![11.1 · Quotes](img/installation-guidee/en/11_1.png)

**Chapter 11 · Quotes, animations and playlists** (Everyone)  
Famous quotes, jokes, riddles, quizzes: the DMD scrolls them when nothing is happening.  
**Yes**: tick the themes you like (the preview shows how they look). **No**: you can add them later.

## 11.2 · The 600-animation pack

![11.2 · The 600-animation pack](img/installation-guidee/en/11_2.png)

A **free** pack of 600 GIFs on various themes. **Yes** starts the download right away, in the background, while you answer what follows.  
The next question offers to add **your own GIFs** (a PC folder): **Yes** or **Later**.

## 11.3 · Playlists

![11.3 · Playlists](img/installation-guidee/en/11_3.png)

The **ALL** playlist (every GIF) already exists: this step is **optional**.  
To create one: give it a **name**, tick folders, then **Create the playlist**. Otherwise **Later**: the **Playlist** tab stays available.  
The active playlist is then chosen on the DMD web page.

<a name="ch12"></a>

## 12.1 · Follow the progress

![12.1 · Follow the progress](img/installation-guidee/en/12_1.png)

**Chapter 12 · The toolkit at work** (Everyone)  
The questions are over. On the left the list of steps, on the right the current one.  
You can **minimise** the window, **but do not close it**: that would interrupt the installation.  
**Pause**, **Resume** and **Stop** are at the bottom; **Show technical details** shows what is going on.  
Reading your games list is the longest step when they are on a NAS.

## 12.2 · Without Recalbox: shorter

![12.2 · Without Recalbox: shorter](img/installation-guidee/en/12_2.png)

Without Recalbox there are no scripts or logos to convert: only a few steps (work folder, start-up animations, GIF pack, copy).

<a name="ch13"></a>

## 13.1 · Copy to the card

![13.1 · Copy to the card](img/installation-guidee/en/13_1.png)

**Chapter 13 · Copy and first boot: ESP32** (ESP32 DMD)  
*ESP32 DMD only.* Check the chosen card is still in the PC.  
• **Copy (replace existing files)**: new card or update.  
• **Copy (keep existing files)**: only new ones are added.  
• **Finish (copy later)**: the prepared folder stays on the PC.  
Do not remove the card during the copy. If it fails: push the card back in, then **Retry**.

## 13.2 · Finish the build

![13.2 · Finish the build](img/installation-guidee/en/13_2.png)

**1.** Eject the card from Windows.  
**2.** Slide it into the DMDos board's reader.  
**3.** Plug the ESP32 on top, the right way round, with no pin offset.  
**4.** Power it through its **USB-C port** with a **short, solid** cable, on a charger or a powered hub.  
A weak supply freezes or garbles the display: reflashing changes nothing. You can also lower the brightness on the web page.

## 13.3 · First boot

![13.3 · First boot](img/installation-guidee/en/13_3.png)

The DMD plays its **start-up animation** (name and firmware version), then its playlist.  
**Wi-Fi not set?** It opens the **RecalBox-DMD-Config** network: connect a phone and follow the page (address 192.168.4.1).  
**Black screen?** Power, then DMDos board on the **input**, then ribbon, then microSD card fully in.

<a name="ch14"></a>

## 14.1 · Insert the card and boot

![14.1 · Insert the card and boot](img/installation-guidee/en/14_1.png)

**Chapter 14 · First boot: Raspberry Pi** (Raspberry Pi)  
*Raspberry Pi only.* The card is already written, **nothing to copy**.  
Put it in the Pi, then power it. It finishes installing on its own, in **three to four minutes**: do not unplug it.

## 14.2 · The configuration page

The DMD then shows the **address of its configuration page** (or try http://rbpidmd.local/). Open it on your PC or phone and save your settings.  
**No valid Wi-Fi?** The Pi opens the **RecalBox-DMD-Config** network: join it from a phone (192.168.4.1).  
**Picture flickering?** Adjust `gpio_slowdown` (1 to 4) in `config.ini`.

<a name="ch15"></a>

## 15.1 · The test

![15.1 · The test](img/installation-guidee/en/15_1.png)

**Chapter 15 · Testing with the Recalbox** (With Recalbox)  
*With Recalbox.* Switch on the Recalbox and the DMD, then browse a game list: the **logo of the selected game** must appear on the DMD.  
**Nothing changes?** Check, in order: scripts installed (**Mode 9**), Recalbox address entered in the DMD, DMD address unchanged.

## 15.2 · A box cover instead of the logo?

![15.2 · A box cover instead of the logo?](img/installation-guidee/en/15_2.png)

The Recalbox version you chose does not match your scrape.  
**Mode 8** (**Advanced** tab) lists what actually exists for each system and game. Fix the setting, then run the installation again.

<a name="ch16"></a>

## 16 · Asking for help

![16 · Asking for help](img/installation-guidee/en/16_1.png)

**Chapter 16 · Need help?** (Everyone)  
Toolkit **Diagnostics** tab:  
**1.** On the project's Discord (https://discord.gg/CYAyGJSvp4), type `/dmdlink` to get a **pairing code**.  
**2.** Enter it, then **Support request**. Nothing is sent without your click and passwords are masked.  
**Export (.zip)** also lets you attach the report to a message yourself.  
Always say which device you use (ESP32 or Raspberry Pi) and add a photo of the build.

## Frequently asked questions

**The toolkit does not find my Recalbox**

It must be on and on the same network as the PC. Click *Check again* on the home page. If it is still not found, the panel lets you type its IP address by hand.

**My microSD card is not in the list**

Insert it then click *Refresh*. For the ESP32 as for the Pi, allow at least 8 GB. A new card, or one already used for a Pi, is accepted; the *Format as FAT32* button is offered if needed.

**I have to start over: is it risky?**

No. Run the installation again; choose *Copy (keep existing files)* to leave what is already on the card.

**I want to stop or pause**

*Pause* / *Stop* at the bottom of the window, or *Cancel installation* during the questions. Do not close the window while it is working.

**Nothing works after an update**

The Recalbox scripts may be too old: run **Mode 9** again (Advanced tab).

**Some games have no logo**

Scrape them in Recalbox with the right setting (chapter 6), then run the installation again.

---

*This sheet is also available on the project's Discord server: type `/fiche`.*
