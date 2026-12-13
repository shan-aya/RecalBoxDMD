# 8. 📜 Installer les scripts Recalbox (Mode 9)

[🇬🇧 English](recalbox-scripts.md) · **🇫🇷 Français** · [🇪🇸 Español](recalbox-scripts.es.md)

> Les **scripts Recalbox** préviennent le DMD de ce qui se passe (jeu lancé, navigation, veille…). Ils s'installent avec le **Mode 9** du toolkit (ou le Mode 1, qui le fait aussi) et se **réinstallent après chaque mise à jour**.

## À quoi ils servent

Quand vous lancez un jeu, un script Recalbox (`marquee[rungame,endgame,…].sh`) envoie l'événement en **UDP** au DMD, qui cherche et affiche le logo du jeu. D'autres scripts gèrent la récupération Wi-Fi, la config web, la luminosité, les hi-scores / infos jeu / succès RetroAchievements et le Challenge RB.

## Les installer

![Les installer](img/scripts-recalbox/fr/01_advanced.png)

**1.** Recalbox **allumée** et visible sur le réseau (partage réseau accessible depuis le PC).  
**2.** Toolkit → onglet **Avancé** → **MODE 9 — Installer scripts Recalbox** → **Démarrer**.  
Le mode copie les scripts dans `/recalbox/share/userscripts/` et **retire au passage les anciennes versions**.  
**3.** Vérifiez que l'**IP de la Recalbox** est bien renseignée côté DMD (page Wi-Fi) et que l'IP du DMD est joignable depuis la Recalbox.  
À la main : copiez les fichiers `marquee[...].sh` dans ce dossier.

## Questions fréquentes

**Plus rien ne marche après une mise à jour**

Les scripts installés sont peut-être trop anciens (certaines mises à jour changent le protocole). Relancez le **Mode 9** (ou le Mode 1), puis voyez UPGRADING.md si vous veniez d'une version très ancienne.

**Recalbox ne pilote pas le DMD**

Vérifiez : scripts présents dans `userscripts`, IP de la Recalbox saisie dans le DMD, IP du DMD **stable** (voir la fiche Wi-Fi) et joignable. Sur Recalbox 11, essayez le **mode natif** (fiche dédiée).

---

*Cette fiche est aussi disponible sur le serveur Discord du projet : tapez `/fiche`.*
