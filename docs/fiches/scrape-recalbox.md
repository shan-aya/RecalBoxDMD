# 4. 🔎 Scraping your games on Recalbox for the DMD

**🇬🇧 English** · [🇫🇷 Français](scrape-recalbox.fr.md) · [🇪🇸 Español](scrape-recalbox.es.md)

> The DMD shows each game's **logo**: Recalbox must have downloaded ("scraped") it **into the right field** before you run the toolkit's **Mode 1**. The right setting depends on what your **SCRAPER** menu offers.

## 1. Which setting is yours?

![1. Which setting is yours?](img/scraper-recalbox/en/00_acces.png)

In Recalbox, open the menu (**START**) then **SCRAPER**, and look at the options:  
  
• You have **SELECT LOGO TYPE** (Recalbox 10.1 and later) → section 2, toolkit profile **11.x-10.x**.  
• You do **not** have that field (Recalbox 9.x, but also 10.0.x) → section 3, profile **9.x**.  
• Your logos are already in the **image** field → section 4, profile **legacy**.  
  
The version number is written at the bottom of the menu.  
*Screenshots show a French Recalbox menu.*

## 2. With "SELECT LOGO TYPE" (profile 11.x-10.x)

![2. With "SELECT LOGO TYPE" (profile 11.x-10.x)](img/scraper-recalbox/en/v10_logo.png)

Set **SELECT LOGO TYPE** to **CLEAR** (red box).  
Do not use « Select image type » (dotted box) for this: it drives the main picture, not the logo.  
  
Logos go to each system's `media/wheels/` (`<logo>` tag in `gamelist.xml`).

## 3. Without that field (profile 9.x)

![3. Without that field (profile 9.x)](img/scraper-recalbox/en/v9_marquee.png)

Set **Select thumbnail type** to **MARQUEE** (red box), not the « image type » (dotted box).  
  
Logos go to `media/thumbnails/` (`<thumbnail>` tag).

## 4. Logos in the image field (legacy profile)

![4. Logos in the image field (legacy profile)](img/scraper-recalbox/en/v9_image_type.png)

**Select image type** set to the **cut-out logo** (LOGO DÉTOURÉ) or **MARQUEE**: `media/images/` folder, `<image>` tag.  
Use it only if that is really where your logos are; otherwise prefer the **9.x** profile.

## 5. Run it, then go to the toolkit

![5. Run it, then go to the toolkit](img/scraper-recalbox/en/05_lancer.png)

**1.** In **SYSTEMS**, pick the systems to scrape.  
**2.** If those games were already scraped with another setting, check the **FILTER**: "only non scraped" would skip them.  
**3.** **SCRAPE NOW** → **START**, and wait until it ends.  
**4.** Toolkit → **Installation** tab → **Start the installation**: pick the **same** Recalbox version profile and your games folder.  
  
The toolkit's **« How to scrape? »** button shows these screenshots. **Clean folders before scraping** deletes the old images of the chosen profile (neither ROMs nor `gamelist.xml`): it cannot be undone.

## Frequently asked questions

**The DMD shows a cover or screenshot instead of the logo**

The toolkit profile does not match the field you scraped. Go back to section 1, then run **Mode 1** again.

**The toolkit says almost no logo was found**

Either the version selector is wrong or the logos have not been scraped yet. If you continue anyway, games without a logo get a text card with their name.

**How do I check what was scraped?**

**Mode 8** (Advanced tab) lists what actually exists per system and game.

---

*This sheet is also available on the project's Discord server: type `/fiche`.*
