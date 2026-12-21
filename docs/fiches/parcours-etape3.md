# 🗺️ Path B: connect and set up your DMD

**🇬🇧 English** · [🇫🇷 Français](parcours-etape3.fr.md) · [🇪🇸 Español](parcours-etape3.es.md)

> Is your DMD built and its card ready? Here is the **full route in 5 steps**, in order, to connect it to your network, then to your Recalbox, and set it up. Each step has its own detailed sheet; the 11-minute video goes through all of them.

## The 5 steps

**1. Wi-Fi** (everyone) : connect the DMD to your network, find its IP and fix it.  
[Sheet 7](https://discord.com/channels/1566550819065561199/1575399691859001409) · [guide](https://shan-aya.github.io/RecalBoxDMD/fiches/wifi-dmd.html) · [video 0:26](https://youtu.be/vLLwTVWQPJs?t=26)  
  
**2. The Recalbox scripts** (with Recalbox) : let the DMD know what is going on in the Recalbox: game selected, game launched, sleep.  
[Sheet 8](https://discord.com/channels/1566550819065561199/1575399676256198683) · [guide](https://shan-aya.github.io/RecalBoxDMD/fiches/recalbox-scripts.html) · [video 4:01](https://youtu.be/vLLwTVWQPJs?t=241)  
  
**3. The DMD web page** (everyone) : set up the DMD from a browser, page by page.  
[Sheet 9](https://discord.com/channels/1566550819065561199/1581387391585878100) · [guide](https://shan-aya.github.io/RecalBoxDMD/fiches/page-web.html) · [video 6:10](https://youtu.be/vLLwTVWQPJs?t=370)  
  
**4. Brightness and colours** (everyone) : display strength, screen off at night, colour order.  
[Sheet 10](https://discord.com/channels/1566550819065561199/1581387361328037955) · [guide](https://shan-aya.github.io/RecalBoxDMD/fiches/luminosite.html) · [video 7:58](https://youtu.be/vLLwTVWQPJs?t=478)  
  
**5. Native mode** (with Recalbox, optional) : let the Recalbox draw the screen. If in doubt, keep the scripts.  
[Sheet 11](https://discord.com/channels/1566550819065561199/1575399655989182468) · [guide](https://shan-aya.github.io/RecalBoxDMD/fiches/recalbox-native-mode.html) · [video 9:33](https://youtu.be/vLLwTVWQPJs?t=573)

## Who does what

• **ESP32 with Recalbox**: all 5 steps. Native mode is optional.  
• **ESP32 without Recalbox**: steps 1, 3 and 4.  
• **Raspberry Pi**: Wi-Fi is chosen when the toolkit writes the card; after that, the same steps depending on whether you have a Recalbox.  
  
Each chapter of the video says who it is for: skip the ones that are not for you. Not built or flashed yet? Start with sheets 1 to 6.

## Frequently asked questions

**Where do I start?**

With step 1, Wi-Fi: without a network the DMD can neither be opened in a browser nor receive what the Recalbox does.

**Scripts or native mode?**

If in doubt, keep the scripts (step 2). Native mode (step 5) is an option: the Recalbox draws the screen and the DMD only displays.

**Which video version should I watch?**

The one in your language: the links of each step above already point to the right timestamp.

---

*This sheet is also available on the project's Discord server: type `/fiche`.*
