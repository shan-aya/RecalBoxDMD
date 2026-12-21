# 27. 🧪 Stable or alpha channel: which to use?

**🇬🇧 English** · [🇫🇷 Français](alpha-stable.fr.md) · [🇪🇸 Español](alpha-stable.es.md)

> The project publishes on **two channels**: **stable** (for everyone) and **alpha** (for testers, with new features early). This guide explains how to tell them apart, how to switch from one to the other, what the toolkit does when the channels do not match, and how to become a tester.

## 1 · Two channels

- **Stable**: tested releases, offered by default. It is the right choice if you are unsure.
- **Alpha**: new features early, for **testers**. An alpha may contain bugs. **If you are not a tester, stay on stable.**

The channel applies to **four items**, each with its own number: the **DMD firmware** (or the Pi daemon), the **Recalbox scripts**, the **PC toolkit** and the DMD's **web pages**. Update alerts always compare each item with the latest version **in your DMD's channel**.

### How to know which one you are on

- **DMD web page**: the title shows `STABLE` or `ALPHA` (in red) with the version number.
- **Toolkit**: on an alpha version, the window is titled `*** ALPHA ***`, the title bar is red and the build number carries the word “ALPHA”. The alpha toolkit only exists as a **portable** version (no installer).

## 2 · Changing the DMD's channel

![The “Firmware channel” block on the Settings page](img/reglages-dmd/en/reglages_bloc_canal.png)

DMD web page → **Settings** → **Firmware channel** block. **Current channel** shows the channel and the version (here “STABLE (v4.19)”), and the button on the right offers **the other** channel (“Switch to ALPHA channel…” from stable, “Switch to STABLE channel…” from alpha).

A confirmation window warns you: the DMD will **download and install** the firmware of the chosen channel (and, on a Pi, the daemon), then **restart** (about 1 minute). Be careful: **the chosen channel's version may be older than the installed one** (for example when going from alpha back to stable). Keep the DMD **powered** during the operation.

> The details of this page are in the guide “The DMD Settings page”.

## 3 · What the toolkit does

The toolkit opens no window at launch. When something **does not match**, a **⚠ n** badge appears in the target banner; one click opens the details. Each problem is followed by its **→ Solution** line and a button. With several DMDs or Recalboxes, the notice names the DMD (ESP32 or Pi, IP) and the Recalbox concerned.

The channel-related checks:

- **The DMD reports a different channel from the toolkit's**: an alert offers to download the toolkit **of the DMD's channel**. The button opens the page of the latest release of that channel.
- **The DMD's channel does not match its Recalbox**: compatibility follows the Recalbox **major version**: **10 = stable line**, **11 = alpha line**. The toolkit tells you and offers the solution.
- **Recalbox scripts out of date**: the recommended scripts follow the Recalbox profile (10 → stable bundle, 11 → alpha bundle), not just the DMD's channel.
- **Toolkit, firmware, Pi daemon or quote themes newer** than what you have: update notice, with a **Release notes** link that opens the matching entry of the changelog on GitHub (a tooltip shows it on hover).

The resources downloaded by **Mode 1** (installation) also follow the **channel of the targeted DMD**.

The alpha toolkit adds alpha-only features (Customize tab: **Logo replacement** and **Game GIF management**; sending playlists over Wi-Fi to a Pi). Features your DMD cannot do are **greyed out with the reason** and the **[ALPHA]** tag: click the button to see why.

## 4 · Becoming a tester on Discord

In the welcome channel, the **“Join / leave alpha testers”** button (🧪), or the **`/alpha`** command, gives you the **Tester** role. The same button removes it: it is a toggle. Discord cannot tell which channel you use: sign-up is on your word.

The role opens the **private alpha support forum** and the **test plan**:

- pick a test in **#alpha-tests** (one post per test, with the steps and the expected result);
- report the result with **`/alphatest`**;
- follow your progress with **`/alphaprogress`**.

Always give your **versions** (Recalbox, firmware, toolkit). In the alpha toolkit, **Diagnostics → Discord → Fill in the ALPHA tests** fills the plan from the tool: the result is sent with the versions actually detected, and a test only counts as “ready for stable” if it was done with those versions.

## 5 · Something not working?

### Can I put the alpha on an everyday DMD?

It is possible but not recommended: an alpha may have bugs. If you are not a tester, stay on **stable**.

### The toolkit's Mode 14 is greyed out

It is disabled when the toolkit's channel and the DMD's channel **differ**. Use the toolkit of your DMD's channel (the ⚠ alert offers it), or change the DMD's channel from its web page.

### I changed channel and the version went down

Normal: the latest stable version can be older than your alpha. The confirmation window warned you.

### I cannot see the alpha forum on Discord

Check that you have the **Tester** role (the button is a toggle: a second click removes it).
