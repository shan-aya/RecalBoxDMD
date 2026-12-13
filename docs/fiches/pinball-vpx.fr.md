# 25. 🎯 Mode Pinball : le DMD des tables Visual Pinball

[🇬🇧 English](pinball-vpx.md) · **🇫🇷 Français** · [🇪🇸 Español](pinball-vpx.es.md)

> Lancez une table **Visual Pinball (VPX)** depuis Recalbox : le DMD affiche l'image DMD de la table **en direct**. Le DMD parle le protocole **ZeDMD-WiFi** du plugin DMDUtil ; la playlist et les écrans Recalbox sont suspendus pendant la table, puis tout revient à la fin de la partie.

## Mise en place (une seule fois)

![Mise en place (une seule fois)](img/pinball-vpx/fr/01_table.gif)

**1. Sur le DMD** : page web → **Réglages** → cochez **Mode Pinball (VPX)** → **Enregistrer & Redémarrer** (coché par défaut depuis le firmware 3.58).  
**2. Sur la Recalbox**, fichier `/recalbox/share/system/configs/vpinball/VPinballX-configgen.ini` :  
```  
[Plugin.DMDUtil]  
Enable = 1  
ZeDMDWiFiEnabled = 1  
ZeDMDWiFiAddr = 192.168.1.240  
```  
(`192.168.1.240` = **l'IP de ce DMD**, sans commentaire en fin de ligne.) Avec les **scripts du Mode 9**, le script `dmd_vpx_config` écrit tout seul ce qui manque.  
**3.** Scripts Recalbox (Mode 9) : ils préviennent le DMD à la fin d'une partie pour qu'il quitte le mode Pinball tout de suite.

## ⚠️ Le piège du fichier .ini

Modifiez ce `.ini` **uniquement quand aucune table ne tourne** : VPX le **réécrit à sa fermeture**. Une mise à jour de Recalbox peut aussi le réinitialiser. Pour vérifier : `vpinball.log` doit contenir `ZeDMD WiFi enabled, connected to <IP>`.  
Pour couper définitivement l'autoconfiguration : créez `/recalbox/share/userscripts/dmd_helpers/vpx_autoconfig.disabled`.

## Selon la table

• **Afficheur alphanumérique** (Bally/Williams) : plugin **AlphaDMD** (`[Plugin.AlphaDMD]` → `Enable = 1`).  
• **Table colorisée Serum** : `[Plugin.Serum]` et `SerumPath = <dossier de la table>/altcolor` dans le `.ini` de la table (sinon `Serum: No colorization file found`).  
• Les grands DMD (ex. 192×64) sont **réduits à 128×32**.  
• Rien à afficher pour les tables électromécaniques ni celles qui utilisent PinUP Player.  
Testé **uniquement avec Recalbox** (testé : DMD 128×32, Big Bang Bar, 6 tables alphanumériques sur 8, une table colorisée).

## Questions fréquentes

**Le DMD ne s'allume pas pendant la table**

Vérifiez : **Mode Pinball (VPX)** coché et DMD redémarré, `ZeDMDWiFiAddr` = bonne IP du DMD (fixe : voir la fiche Wi-Fi), et la ligne `ZeDMD WiFi enabled, connected to…` dans `vpinball.log`.

**Mes réglages .ini ont disparu**

VPX réécrit le fichier à sa fermeture, et Recalbox peut le réinitialiser : relancez le **Mode 9** (le script `dmd_vpx_config` les remet).

---

*Cette fiche est aussi disponible sur le serveur Discord du projet : tapez `/fiche`.*
