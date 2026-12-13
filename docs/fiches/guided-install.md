# 5. 🧭 Guided install in the toolkit (Mode 1)

**🇬🇧 English** · [🇫🇷 Français](guided-install.fr.md) · [🇪🇸 Español](guided-install.es.md)

> The toolkit's **Installation** tab guides you from start to finish: a home page, then a panel that asks every question and shows progress step by step, up to the **microSD card ready** for the DMD. Everything happens in the same panel, with no extra windows.
> 
> *Available in toolkit 238118 (stable) and in alpha 238119.*

## 1 · Home: your situation and your device

![1 · Home: your situation and your device](img/installation-guidee/en/01_accueil.png)

**Step 1**: *Without a Recalbox* (the DMD shows GIFs, a clock and widgets on its own) or *With a Recalbox* (same thing, but connected to your Recalbox it also shows its logos and info).  
**Step 2**: *ESP32 DMD* (a microSD card you slide into the DMD) or *Raspberry Pi* (a microSD card prepared for the Pi).  
**Step 3**: the toolkit looks for your Recalbox by itself (even renamed) and reminds you what to have at hand: a **microSD card of 8 GB or more** for the ESP32 (the toolkit can format it as FAT32).  
Then **Start the installation**. Total time: about 10 minutes, you can pause.

## 2 · The questions, inside the panel

![2 · The questions, inside the panel](img/installation-guidee/en/02_questions.png)

On the left, the list of steps with what you have already answered. On the right, the current question: **games folder**, **systems to process**, Recalbox version, description language, the DMD's Wi-Fi (ESP32), your Recalbox, fallback image, themes, microSD card, quotes, GIF pack, own GIFs, playlists.  
The **buttons always stay visible at the bottom**; long lists (systems, themes, drives…) scroll on their own. For a Raspberry Pi, the Pi settings are asked here too.

## 3 · Quotes, own GIFs and playlists

![3 · Quotes, own GIFs and playlists](img/installation-guidee/en/03_citations.png)

The **quote themes** (famous quotes, jokes, riddles, quiz…) are shown with a **preview** before you choose. You can also add your **own GIFs** (a PC folder), then build your **playlists** from your folders and those of the 600-GIF pack: the ticked folder's name is suggested.

## 4 · Progress

![4 · Progress](img/installation-guidee/en/04_avancement.png)

Each step is shown with its progress: preparation, scripts installed on your Recalbox, **reading your games list** (the longest step when your games are on a NAS), image conversion, indexes, default images, theme logos, boot animations, GIF pack, copy preparation.  
You can **minimise the window**; closing the application would interrupt the installation. Pause, resume and stop are available.

## 5 · The microSD card is ready

![5 · The microSD card is ready](img/installation-guidee/en/05_carte_prete.png)

**ESP32**: at the end, the copy to the card happens **inside the panel**: *Copy (replace existing files)*, *Copy (keep existing files)* or *later*. A card that was already used for a Raspberry Pi is offered too (it is reformatted if needed). When done, *Finish* takes you back to the home page. Put the card in the DMD and power it on.  
**Raspberry Pi**: the toolkit writes the card itself (a Windows administrator prompt appears).

## Frequently asked questions

**The toolkit does not find my Recalbox**

It must be on and on the same network as the PC. Click *Check again* on the home page. If it is still not found, the panel lets you type its IP address by hand.

**My microSD card is not in the list**

Insert it then click *Refresh*. For the ESP32 as for the Pi, allow at least 8 GB. A new card, or one already used for a Pi, is accepted; the *Format as FAT32* button is offered if needed.

**I want to stop or pause**

Use *Pause* / *Stop* under the progress bar, or *Cancel the installation* during the questions. Do not close the window while it is running.

---

*This sheet is also available on the project's Discord server: type `/fiche`.*
