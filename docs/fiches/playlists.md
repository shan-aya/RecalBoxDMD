# 15. 🎞️ Playlists: what the DMD plays when nothing is going on

**🇬🇧 English** · [🇫🇷 Français](playlists.fr.md) · [🇪🇸 Español](playlists.es.md)

> A **playlist** is the list of GIFs the DMD plays in standby. You can build it in two ways: in the **PC toolkit** (recommended for big folders) or directly in the DMD's **Playlist web page**. The web page also lets you choose the active playlist, the play order and the **seasonal playlists** (Christmas, Halloween…).

▶️ **Watch the video**: <https://youtu.be/yqZJnccHoSc?t=77>

*Web page screenshots from the **stable** version.*

<a name="ch1"></a>

## 1 · The “Playlist” web page

### Default playlist and shuffle

![Default playlist and shuffle](img/playlists/en/pl_defaut.png)

- **Default playlist**: the playlist played in normal times. Choosing a playlist automatically enables the “**GIF playlist**” background of the Widgets page (if you were on “Widgets only”, it goes back to the playlist).
- **Shuffle**: ticked, the GIFs play in a mixed order; unticked, in the playlist's order.

These two settings are kept by the **Save** button at the bottom of the page (§ 4).

### Playlist management: create, edit, delete

![Playlist management](img/playlists/en/pl_gestion.png)

**Create a playlist**

1. Tick the SD card **folders** (`/gifs/`) to include; **Select all** / **Select none** help. The list scrolls: not all folders appear on screen at once.
2. Type a **Playlist name** (for example *MyPlaylist*).
3. **Generate playlist**. A message shows the progress on the page **and on the DMD**; a button stops the generation in progress. Only one generation can run at a time.

⚠️ Creation only performs well on folders with **few files**. For big folders (Arcade, complete packs), use the **toolkit** (§ 2).

**Edit an existing playlist**: choose it in the “Edit an existing playlist” list: its name and folders are loaded (the folders are ticked). Adjust the boxes, then **Generate playlist** to replace it.

**Delete**: choose it in the *Delete* list, then **Delete playlist**. A confirmation is asked; it is reinforced if it is the default playlist, or if a seasonal period uses it (the period would then be ignored and the DMD would play the default playlist).

### Seasonal playlists

![Two seasonal periods](img/playlists/en/pl_periodes.png)

To play a playlist automatically on certain dates, **every year**. Click **+ Add a period** (8 at most), then set the row:

| Field | Role |
|---|---|
| Holiday | **Christmas**, **Halloween**, **New Year**, **Valentine's Day**, **Easter**, or **Custom dates**. |
| from … to … | Pre-filled (greyed) for a holiday: Halloween 15/10 → 02/11, Christmas 10/12 → 26/12, New Year 27/12 → 03/01, Valentine's Day 07/02 → 14/02, Easter: the week before to the day after (computed each year). You can type your dates as **DD/MM**; with “Custom dates”, both dates are required. A period may cross 31/12. |
| Playlist | The one played during the period. |
| Mode | **Exclusive**: replaces the default playlist. **Mixed**: is added to the default playlist. |
| Delete | Removes the period. |

Then **Save periods**. The DMD takes them into account **at the day change or at restart**. In the playlist lists, a small clock 🕒 marks those used by a period.

![Two overlapping exclusive periods](img/playlists/en/pl_conflit.png)

**Overlaps**: two **exclusive** periods that overlap are **refused** (red message, the Save periods button is blocked). An overlap with a **mixed** period is only an orange warning: the exclusive one wins.

<a name="ch2"></a>

## 2 · Building a playlist in the toolkit

> ℹ️ The folders and files in the screenshots (arcade, demos, noel, mes_gifs…) are **examples**.

![The Playlist tab with an example selection](img/playlists/en/toolkit_playlist.png)

The **Playlist** tab reads like this:

1. **Target** (top right): the **DMD's microSD card** (ESP32) or the **Raspberry Pi**. The **microSD card** area lists the drives detected (here “E:\ [DMD] 14.8 GB”); **Refresh** restarts detection. The text on the right recalls the instructions.
2. **Folders (gifs/)**: the card's folders, with their GIF count. **All** / **None** tick or untick everything.
   - **Tick a folder** to take all its GIFs (here *noel*).
   - **Click its name** to see its files on the right and tick them **one by one**: the folder name is then **underlined**, and hovering a file gives an **animated preview**. If you tick only some, the folder row turns **orange**: it is a **partial** selection (here *mes_gifs*, 4 GIFs out of 12).
3. **Files (tick those to include)**: the open folder's GIFs, with their own **All** / **None**.
4. **Playlist name (existing or new)**: a new name creates the playlist, an existing name **replaces** it. Choosing a name from the list **reloads** that playlist: its whole folders and files are re-ticked, and you can edit them and rebuild it. A small clock 🕒 before a name marks a playlist used by a seasonal period. If **only one** folder is ticked, its name is proposed automatically; click in the field to replace it with your own. (Here two folders are ticked: the field stays empty.)
5. **Build the playlist** (green button): saves the selection under that name, **directly on the target**.

Other buttons:

- **Delete** (right of the name): deletes the chosen **playlist** (the GIFs are not touched), after confirmation. If a seasonal period uses it, an extra warning appears before the confirmation. On a Pi reached over Wi-Fi, the playlist is also deleted on the Pi.
- **Add a PC folder**: imports one or more GIF folders from your computer onto the target. Untick the files you don't want before confirming.
- **Delete** (under the folder list): erases the **ticked folders and files** from the card. **It is permanent**: a confirmation is asked, and the playlists that used them are updated.
- **Regenerate playlist cache** (orange button): rebuilds `cache_master_gifs.dat`, the index the DMD reads to find its GIFs. Use it **after a big addition or removal of GIFs**.
- **Seasonal playlists** (purple button): opens the periods window (below).
- **Progress** (bottom): the bar and the **Pause**, **Resume**, **Stop** buttons follow long operations (copy, build).

Playlists of **whole folders** are the easiest to maintain: future GIFs arriving in those folders are added by themselves.

With no card detected, the list stays empty:

![No card read: the list is empty](img/playlists/en/toolkit_playlist_vide.png)

> Writes (build, delete, add a PC folder) happen **immediately** on the target: there is no separate “save” step. Eject the card before removing it.

### Seasonal playlists in the toolkit

![The Seasonal playlists window](img/playlists/en/saisonnieres.png)

Same rules as the web page (holiday or custom dates, exclusive or mixed, overlaps, 8 periods at most). The bottom buttons:

- **+ Add a period**;
- **Save to the microSD card** (green): writes the periods to the DMD's card;
- **Send to the DMD (Wi-Fi)** (orange): sends them over the network;
- **Read from the DMD**: re-reads the periods already saved;
- **Close**.

The window's text states that the DMD takes them into account **from firmware 4.01**, at the day change or at restart; a 🕒 dial in the playlist list marks those used by a period.

<a name="ch3"></a>

## 3 · On a Raspberry Pi

Choose **Raspberry Pi** in **Target**. The tab is the same, with two differences:

- **Regenerate playlist cache** is **greyed out**: the Pi re-reads its folders directly.
- The technical `_boot` folder (boot animations) is hidden.

**How the write reaches the Pi:**

- If an **`RBPIDMD` card** is inserted in the PC, it is used first.
- Otherwise, if the Pi answers on the network, the tab can work **over Wi-Fi**. The list then shows “Raspberry Pi … (Wi-Fi)”. **This feature is ALPHA**: it needs the Pi daemon in version **3.92 or later**, and the names sent are converted to ASCII (é becomes e).
- With a Pi on the **stable** daemon, the list shows “ALPHA feature — Pi found (…): daemon…” and the list stays empty: use the `RBPIDMD` card in the PC.

![Stable Pi: the tab's Wi-Fi feature is ALPHA (address masked)](img/playlists/en/toolkit_playlist_pi.png)

As for operation, on ESP32 the DMD restarts once if the day's playlist changes; on Raspberry Pi, it changes live.

<a name="ch4"></a>

## 4 · The bottom buttons of the page

| Button | Effect |
|---|---|
| **Save** | Keeps the default playlist and shuffle. |
| **Save & Restart** | Saves then restarts the DMD. |
| **Restart** | Restarts the DMD without saving anything. |
| **Resume DMD** | When the page shows a message on the DMD (generation, preview), the DMD is in “configuration” mode: this button puts it back to normal playback. |

![The 4 buttons](img/playlists/en/pl_boutons.png)

<a name="ch5"></a>

## 5 · Not working?

### The DMD no longer shows anything in standby
Its active playlist is empty (for example deleted with an old pack). Rebuild it, then select it in the web page.

### Generation is very slow or fails on a big folder
Normal: the web page is not made for that. Use the toolkit.

### `_2`, `_3` files appear
A file with the same name but different existed: the toolkit renames instead of silently overwriting.

### My seasonal playlist does not trigger
It is only taken into account at the **day change** or at **restart**; check the dates (DD/MM), that the period is **saved**, and that no other exclusive one doubles it.

### A very big pack (about 11,000 GIFs)
Use the toolkit, never Explorer, and follow the ULTIMATE tutorial (`/tuto` on Discord).

→ To go further: guides “Sending your GIFs: the Media page and the toolkit” (sending GIFs), “Making a GIF for the DMD with DMD GIF Creator” (preparing them), “DMD widgets: clock, weather, scores, quotes…” (the “GIF playlist” background).
