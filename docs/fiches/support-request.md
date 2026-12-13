# 42. 🆘 Support request from the toolkit

**🇬🇧 English** · [🇫🇷 Français](support-request.fr.md) · [🇪🇸 Español](support-request.es.md)

> A problem? In the toolkit's **Diagnostic** tab, click **Support request**: the bot **creates your support post** on this server with your versions (firmware, toolkit, Recalbox) already attached, then sends you the link in a private message. **The post is public**; the full report (logs) stays visible to the team only.

## 1. Pair the toolkit (once)

**1.** On Discord, type `/dmdlink`: the bot gives you a **pairing code** (only you can see it).  
**2.** Toolkit → **Diagnostic** tab → **Discord** block → paste the code.  
Keep it private: `/dmdlink reset:True` generates a new one if needed.

## 2. Send the request

**1.** Toolkit → **Diagnostic** → **Support request**.  
**2.** Give a short **title** (e.g. “Black screen after update”) and describe the problem: what you were doing, what you expected, what happens.  
**3.** Click **Send**: this counts as your consent, the bot creates the post **without asking again** and notifies you by private message. The toolkit attaches your versions by itself and, if you captured one, your serial log.  
IP/MAC addresses and any passwords are **removed** from the text before publishing.

## 3. Your support post

• It is created in **#support-en** or **#support-fr** according to your language, with automatic **tags** (ESP32 / Raspberry Pi hardware, topics mentioned).  
• The **pinned 📌** message recalls your detected versions (firmware, toolkit, Recalbox): the team finds them in one click.  
• The title carries a dot: **🔴** = we are waiting for your reply, **🟢** = the team answered. It changes by itself.  
• A new send on **the same subject** completes this post instead of creating another (and refreshes the pin).  
• You can reply, add a photo or a file.

## 4. Once fixed

Type **`/solved`** in the post: it becomes **Solved** and is archived. The attached team-only report is then **deleted**. The problem is back? Reply in the archived post or ask the team to reopen it.

## Frequently asked questions

**Is my post public?**

Yes: everyone can read it and help. Only the **full report** and attached logs are team-only, kept for **90 days** at most (deleted as soon as it is marked Solved).

**The button says “team only” and no post appears**

Your toolkit is too old: versions **245123 and earlier** only send a private report. Update it, then send the request again.

**“Invalid pairing code” or nothing happens**

Type `/dmdlink` again to see your code (or `reset:True` for a new one), paste it into the **Discord** block of the Diagnostic tab, with no spaces around it.

**I'd rather write it by hand, without the toolkit**

Possible: create a post in #support-en / #support-fr with your versions (firmware, toolkit, Recalbox) and attach a log (see the “Using /diag” sheet). But the toolkit request is faster for the team: everything is already attached.

---

*This sheet is also available on the project's Discord server: type `/fiche`.*
