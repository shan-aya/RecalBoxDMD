# 8. 📜 Installer les scripts Recalbox (Mode 9)

[🇬🇧 English](recalbox-scripts.md) · **🇫🇷 Français** · [🇪🇸 Español](recalbox-scripts.es.md)

> Les scripts tournent sur la Recalbox et racontent au DMD ce qui s'y passe : jeu choisi, jeu lancé, veille… Sans eux, le DMD ne joue que sa playlist. L'installation guidée les pose déjà ; cette fiche sert à les installer à part ou à les **mettre à jour**.

▶️ **Voir la vidéo** : <https://youtu.be/UekQZk1Md3M?t=235>

<a name="ch1"></a>

## 1 · Avant de commencer

- La Recalbox est **allumée**, sur le même réseau que le PC.
- Le DMD est connecté au Wi-Fi (fiche Wi-Fi).

<a name="ch2"></a>

## 2 · Installer

1. Toolkit → onglet **Avancé** → **Installer les scripts Recalbox** (Mode 9).
2. Vérifiez l'**adresse ou le nom de la Recalbox**.
3. Cliquez **Installer / Mettre à jour**.

![Le Mode 9 du toolkit : Installation des scripts Recalbox](img/scripts-recalbox/fr/m9_fenetre.png)

4. **Redémarrez la Recalbox** : à la fin de la copie, le toolkit vous propose de le faire (**Oui**). Les scripts ne sont pris en compte qu'au démarrage.

![La question de redémarrage de la Recalbox](img/scripts-recalbox/fr/m9_reboot.png)

Les scripts sont copiés dans le partage de la Recalbox, dossier `userscripts`, et les anciennes versions sont retirées. Le toolkit copie aussi les fichiers de hi-score manquants, sans écraser les vôtres.

<a name="ch3"></a>

## 3 · Ce qui est installé

**Automatiques** (rien à faire) :

| Script | Rôle |
|---|---|
| marquee | logo du jeu et du système, veille, arrêt |
| dmd_score | hi-score et infos du jeu |
| dmd_achievement | succès RetroAchievements |
| dmd_rbwidgets | Challenge en cours, récompenses, santé |
| dmd_vpx_config | réglages Visual Pinball utiles au DMD |

**Manuels** (dossier `userscripts/manual`) : page de configuration, diagnostic, luminosité +10 % et −10 %, redémarrage du DMD, récupération Wi-Fi. Pour les lancer : **Menu principal** (Start) → **Paramètres avancés** → **Scripts utilisateurs**.

![Le menu Scripts utilisateurs](img/scripts-recalbox/fr/rb_scripts.png)

<a name="ch4"></a>

## 4 · Comment le DMD et la Recalbox se trouvent

Le DMD contacte les adresses saisies dans **IP Recalbox** (page Wi-Fi). Les scripts automatiques retiennent alors son adresse : ils la retrouvent même si elle change. Plusieurs DMD peuvent suivre la même Recalbox.

<a name="ch5"></a>

## 5 · Mettre à jour

Après une mise à jour du firmware, la page web du DMD peut signaler que les scripts sont à mettre à jour : relancez le Mode 9, puis redémarrez la Recalbox.

<a name="ch6"></a>

## 6 · 🥧 Sur un Raspberry Pi

Vous avez un ESP32 ? Passez à la partie suivante.

- Ce sont les **mêmes scripts** et le même Mode 9 : rien à installer en plus.
- Saisissez l'adresse de la Recalbox dans la page **Wi-Fi** du Pi. Sans elle, le Pi ne s'annonce pas et aucun script ne l'atteint.

<a name="ch7"></a>

## 7 · Ça ne marche pas ?

### Le DMD reste sur sa playlist

1. Avez-vous **redémarré la Recalbox** après l'installation ?
2. L'**IP Recalbox** est-elle juste (page Wi-Fi) ?
3. La page **Diagnostic** obtient-elle une réponse de la Recalbox ?
4. La case **Mode Recalbox natif** est-elle décochée ?

### Un script manuel ne fait rien

Les scripts manuels trouvent le DMD tout seuls. S'ils affichent « Aucun DMD trouve », vérifiez que le DMD est allumé et sur le même réseau, puis redémarrez la Recalbox. Si un script reste sans effet, relancez le Mode 9 du toolkit pour installer les scripts à jour.
