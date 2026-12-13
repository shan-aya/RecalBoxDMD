# 29. 🧰 The toolkit's Advanced tab: find and run a tool

**🇬🇧 English** · [🇫🇷 Français](advanced-tab.fr.md) · [🇪🇸 Español](advanced-tab.es.md)

> The **Advanced** tab gathers all the toolkit's à-la-carte tools (download content, prepare images, build caches, install scripts, update the DMD, prepare a Raspberry Pi…). It has been rebuilt: **no more opening menus to find something**. A home page shows the tools **by purpose**, with a **search** and **filters**; one click opens the tool **in the same page**, with no extra window.
> 
> *Available in toolkit 240119 (stable) and in alpha 240120.*

## 1 · Home: tools by purpose

![1 · Home: tools by purpose](img/onglet-avance/en/01_accueil.png)

Tools are sorted into **six groups**: *Get content* (default images, quote themes, 600-GIF pack, real logos), *Prepare my game images* (extraction, missing images, text cards, conversions, fallback image), *Card caches*, *Recalbox* (scripts and hi-scores), *My DMD over Wi-Fi* (update, boot animations) and *Raspberry Pi* (card and install).  
Each card says **in one sentence what the tool does** and what it needs (Internet, Wi-Fi, SD card, ROMs folder). Only the tools for **your device** (ESP32 or Raspberry Pi) are shown; *Also show the other target* reveals the rest.

## 2 · Search and filter

The search field (magnifier) finds a tool by a word (*cache*, *logo*, *wifi*…) or by its **number** (*14*). The **Internet / Wi-Fi / SD card / ROMs folder** buttons keep only the tools you have what's needed for. Tools you **already used** come back at the top, under *Recently used*. The mouse wheel scrolls the whole page.

## 3 · One tool = one page

Click a card: the tool's page opens, with **only the tools of the same group on the left** (to jump from one to another) and the *‹ All tools* button to go back home. Tools with no settings have **a single big green button** (*Download the default images*, *Update the DMD firmware*…).  
Tools that used to open a separate window now work **inside the page**: firmware update (14), boot animations (19), quote themes (15), fallback image (10, with its previews in two columns), Raspberry Pi card and install (16, 17).

## 4 · While a task is running

Starting a tool **no longer sends you to the Logs tab**: you stay on your page. While the task runs, only **your page and the Logs tab** are reachable (switching tabs mid-task could freeze the app). If an **alert or an error** arrives while you are elsewhere, the **Logs tab blinks** (“⚠ Logs ⚠”) until you open it.

## 5 · Raspberry Pi: Ethernet or Wi-Fi

With a **Raspberry Pi**, the network tools (sending GIFs, images, themes, logos, updates…) work **over Ethernet as well as Wi-Fi**: the toolkit finds the Pi by itself by its address, with nothing to set up. A Pi connected both ways is counted only once.

## Frequently asked questions

**I cannot find a tool anymore**

Type its name or its **number** in the search. If it is missing, it belongs to **the other device**: click *Also show the other target*, or switch the target at the top right (ESP32 / Raspberry Pi).

**I cannot switch tabs**

A task is running: only your page and the **Logs** tab are reachable until it ends. Use *Pause* / *Stop* under the progress bar if needed.

**The Logs tab is blinking**

An **alert or an error** was written to the log. Open the Logs tab to read it: the blinking stops.

**My Pi is on Ethernet: what do I need to change?**

Nothing. The tools find the Pi by themselves, over cable or Wi-Fi. If it does not answer, check that it is on and on the same network as the PC.

---

*This sheet is also available on the project's Discord server: type `/fiche`.*
