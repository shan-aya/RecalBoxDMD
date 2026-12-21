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
2. Vérifiez l'**adresse ou le nom de la Recalbox**. Le toolkit la détecte tout seul (case « Recalbox détectée automatiquement »). Vous pouvez saisir **plusieurs adresses séparées par une virgule** pour équiper plusieurs Recalbox d'un coup.
3. Cliquez **Installer / Mettre à jour**.

![Le Mode 9 avec sa marche à suivre](img/scripts-recalbox/fr/m9_marche_a_suivre.png)

Avant de copier quoi que ce soit, le toolkit fait un **contrôle en lecture seule** sur chaque Recalbox (par SSH) : il lit sa **version** et son **canal** (stable ou alpha), prend les scripts de **la branche qui correspond à cette Recalbox**, et compare le **lot de scripts installé** au lot proposé. Si le lot installé est **plus récent** que celui proposé (l'installation ferait reculer les scripts), il vous **demande une confirmation explicite** ; si vous refusez, cette Recalbox est ignorée.

![Le Mode 9 du toolkit : Installation des scripts Recalbox](img/scripts-recalbox/fr/m9_fenetre.png)

4. **Redémarrez la Recalbox** : quand **tous** les fichiers sont copiés (message « ✅ n/n fichier(s) installé(s) »), le toolkit demande s'il peut redémarrer la Recalbox maintenant. La réponse proposée par défaut est **Non**, et **une partie en cours serait interrompue** : répondez **Oui** seulement si personne ne joue. Il la redémarre par SSH ; elle est de nouveau disponible environ une minute plus tard. Si le redémarrage échoue, faites-le depuis son menu. Les scripts ne sont pris en compte qu'au démarrage.

Si le message est « ⚠️ n/m fichier(s) installé(s) », la copie est **incomplète** : relancez le Mode 9. Si la Recalbox est injoignable, le toolkit le dit au lieu de copier.

![La question de redémarrage de la Recalbox](img/scripts-recalbox/fr/m9_reboot.png)

Les scripts sont copiés dans le dossier `userscripts` de la Recalbox (par le **partage réseau** en priorité, sinon par **SSH**), et les anciennes versions sont retirées. Le toolkit copie aussi les fichiers de hi-score (`.hi`) manquants, **sans jamais écraser** les vôtres, et en donne le bilan dans le cadre Progression.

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

Ces scripts s'appuient sur un dossier de **fichiers d'appui** `userscripts/dmd_helpers` (calculs de scores, widgets Recalbox, resynchronisation après coupure…) : ne le supprimez pas.

**Manuels** (dossier `userscripts/manual`) : six scripts, tous nommés « DMD … » pour rester groupés dans la liste : **DMD Config Web** (page de configuration), **DMD Diagnostic** (diagnostic Wi-Fi et liaison Recalbox sur le DMD), **DMD Luminosite +10%** et **DMD Luminosite -10%**, **DMD Reboot** (redémarrage du DMD), **DMD WiFi Recovery** (récupération Wi-Fi). Pour les lancer : **Menu principal** (Start) → **Paramètres avancés** → **Scripts utilisateurs**.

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
