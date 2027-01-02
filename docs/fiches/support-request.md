# 45. 🆘 Support request from the toolkit

**🇬🇧 English** · [🇫🇷 Français](support-request.fr.md) · [🇪🇸 Español](support-request.es.md)

> From the toolkit's **Diagnostics** tab, **Support request** has the bot create your support post, with your versions (firmware, toolkit, Recalbox) already attached. It sends you the link in a private message. **The post is public**; the full report (logs) stays reserved for the team.

▶️ **Watch the video**: <https://youtu.be/dUsHbUhF978?t=141>

## 1 · Pairing the toolkit (once)

![The Discord block and the Support request button, at the bottom of the Diagnostics tab](img/demande-support/en/diag_toolkit.png)

1. On Discord, type `/dmdlink`: the bot gives you a **pairing code** (visible only to you).
2. Toolkit → **Diagnostics** tab → **Discord** block (bottom bar) → paste the code in **Pairing code**. Nothing is sent without your click.

Keep it to yourself: `/dmdlink reset:True` generates a new one if needed.

## 2 · Sending the request

1. Toolkit → **Diagnostics** → **Support request**.
2. In the window that opens, give a **title** (**8 to 90 characters**, a counter is shown; the button stays blocked below 8) and a **description** of **900 characters at most**: what you were doing, what happened, what you expected, since when. Do not write any password.
3. The window reminds you that the post will be **public** (title, description and versions) and shows live **what will be sent**, with IP addresses, MAC addresses and the Wi-Fi name **removed**. The attachment is **diagnostic.zip** (report + serial log) with its size.
4. **Send** (or **Cancel**): the bot creates the post and notifies you by private message. If sending fails, your text is **kept** in the window.

Two sendings must be at least **30 seconds** apart.

> The **“Not detected: …”** line tells you what the toolkit could not read (empty DMD address, DMD unreachable, **Recalbox unreachable: its version is not read**). Turn the Recalbox on before sending: the team needs its version.

Any IP addresses, MAC addresses and passwords are **removed** from the text before publication.

## 3 · Your support post

- Created in **#support-fr** or **#support-en** depending on your language, with automatic **tags** (hardware, topics mentioned).
- The **pinned 📌** message recalls your detected versions.
- The title carries a dot: **🔴** = your answer is awaited, **🟢** = the team has answered. It changes by itself.
- A new sending on **the same subject** completes this post instead of creating another.
- You can reply to it, add a photo or a file.

## 4 · Once solved

Type **`/solved`** in the post: it becomes **Solved** and is archived. The attached team-only report is then **deleted**. The problem is back? Reply in the archived post or ask for it to be reopened.

## 5 · Something not working?

### Is my post public?

Yes: everyone can read it and help you. Only the **full report** and the attached logs are team-only, and kept for **90 days** at most (deleted as soon as it is Solved).

### The toolkit says it is “too old for sending”

Update the toolkit (guide “Stable or alpha channel” for the right channel), then send the request again.

### “Invalid pairing code”

The message is “Invalid pairing code”. Type `/dmdlink` again to see your code (or `reset:True` to create a new one), paste it in the **Discord** block of the Diagnostics tab, with no space around it.

### I prefer to write by hand

Create a post in #support-fr or #support-en with your versions and a log (guide “Using /diag”). The request from the toolkit remains quicker for the team.
