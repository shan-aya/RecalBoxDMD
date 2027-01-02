# 25. 🎰 Flipper virtuel (VPX) : le DMD de la table en direct

[🇬🇧 English](pinball-vpx.md) · **🇫🇷 Français** · [🇪🇸 Español](pinball-vpx.es.md)

> Lancez une table **Visual Pinball (VPX)** depuis Recalbox : le DMD affiche l'image DMD de la table **en direct**. Il se comporte comme un afficheur **ZeDMD-WiFi** pour le plugin DMDUtil de VPX. Pendant la table, la playlist et les écrans Recalbox sont suspendus ; à la fin, tout revient tout seul. Valable pour le DMD sur ESP32 et sur Raspberry Pi.

▶️ **Voir la vidéo** : <https://youtu.be/FzdHW02J6tI?t=89>

![Une table sur le DMD](img/pinball-vpx/fr/01_table.gif)

## 1 · Comment ça marche

1. Vous lancez une table depuis EmulationStation. Visual Pinball envoie les images du DMD de la table, par le réseau, à l'adresse IP du DMD (c'est le plugin **DMDUtil**, réglé pour un « ZeDMD WiFi »).
2. **Au premier paquet valide**, le DMD bascule **sur place** : pas de redémarrage. La playlist est suspendue, l'écran affiche la table.
3. **À la fin de la partie**, la Recalbox prévient le DMD (script `marquee`, événement fin de jeu) : il quitte le mode Pinball **tout de suite**. Filet de sécurité : si les images s'arrêtent, il reprend de lui-même au bout de **5 secondes** de silence.
4. Pendant la table, les alertes « Recalbox connectée / hors ligne » sont mises de côté, pour ne pas s'afficher par-dessus la table. Votre luminosité est restaurée à la sortie.

## 2 · Mise en place

### Côté DMD : l'option « Mode Pinball (VPX) »

![Le bloc Démarrage et modes](img/pinball-vpx/fr/pinball_bloc_demarrage.png)

Page web → **Réglages** → bloc **Démarrage et modes** → case **Mode Pinball (VPX)**. Elle est **cochée par défaut** (firmware 3.58 et suivants) ; sur un DMD plus ancien ou si vous l'avez décochée, cochez-la, **Enreg. & Redémarrer**. Le réglage ne prend effet qu'**au redémarrage** du DMD.

![La bulle d'aide](img/pinball-vpx/fr/pinball_aide.png)

⚠️ **Lisez l'avertissement de la bulle** : cocher cette option **autorise un script de la Recalbox à modifier automatiquement** le fichier de configuration de Visual Pinball (`VPinballX-configgen.ini`) au démarrage de la Recalbox et après chaque partie. Décochée, le script est **inactif** et aucun fichier de la Recalbox n'est touché.

> Dans cette version du firmware, le texte de la bulle dit encore « désactivé par défaut » : c'est une erreur du texte, la case est bien cochée par défaut.

### Côté Recalbox : le script `dmd_vpx_config` (Mode 9)

Avec les **scripts du Mode 9** installés, il n'y a **rien à saisir à la main** : le script `dmd_vpx_config` s'en charge. Il agit :

- au **démarrage** d'EmulationStation, et **après chaque fin de partie** ;
- jamais tant qu'une table tourne : il attend la sortie de VPX (3 minutes au plus).

Il garantit dans `VPinballX-configgen.ini` :

```
[Plugin.DMDUtil]
Enable = 1
ZeDMDWiFiEnabled = 1
ZeDMDWiFiAddr = <IP du DMD>

[Plugin.AlphaDMD]
Enable = 1
```

- **L'IP du DMD** est celle du DMD qui répond réellement à cette Recalbox. Si le fichier en contient une **périmée** (ancien DMD remplacé), elle est **corrigée**.
- Il ne touche **que ces clés**. Une copie du fichier d'origine est faite **une seule fois** : `VPinballX-configgen.ini.bak-dmd-autoconfig`.
- **Avant chaque lancement de jeu**, il pose aussi `pinball.externaldmd=zedmd` dans `recalbox.conf` (copie : `recalbox.conf.bak-dmd-externaldmd`). Sans cette ligne, Recalbox **efface** le réglage `Enable` de DMDUtil à chaque lancement et VPX n'enverrait rien. Il n'écrase jamais un autre choix de votre part (Pixelcade, dmdserver…).
- Journal : `/recalbox/share/system/logs/dmd_vpx_config.log` (une ligne seulement quand il corrige quelque chose ou doit attendre).
- Pour couper **définitivement** l'autoconfiguration : créez le fichier `/recalbox/share/userscripts/dmd_helpers/vpx_autoconfig.disabled`.

### Si vous préférez tout régler à la main

Éditez `/recalbox/share/system/configs/vpinball/VPinballX-configgen.ini` avec les lignes ci-dessus (`ZeDMDWiFiAddr` = l'IP de ce DMD, sans commentaire en fin de ligne).

## 3 · ⚠️ Le piège du fichier .ini

Modifiez ce `.ini` **uniquement quand aucune table ne tourne** : VPX le **réécrit à sa fermeture**, depuis sa mémoire ; toute modification faite pendant une table est perdue. Une mise à jour de Recalbox peut aussi le réinitialiser : le script le remet au démarrage suivant.

Pour vérifier : `vpinball.log` doit contenir `ZeDMD WiFi enabled, connected to <IP>`.

## 4 · Avec le mode Recalbox natif

Si votre Recalbox pilote elle-même l'écran (**Mode Recalbox natif**, guide dédié), l'option **Mode Pinball (VPX)** du DMD est **grisée** : le DMD annonce « pinball désactivé » à la Recalbox. Dans ce cas, c'est le réglage de Recalbox qui fait foi : option **external DMD : zedmd** de Visual Pinball et adresse **ZeDMD WiFi** (`dmd.zedmd.wifi`) = l'IP du DMD. Le script `dmd_vpx_config` s'aligne sur cette adresse, vous ne la saisissez qu'**à un seul endroit**.

## 5 · Selon la table

- **Afficheur alphanumérique** (Bally, Williams) : plugin **AlphaDMD** (activé par le script).
- **Table colorisée Serum** : `[Plugin.Serum]` et `SerumPath = <dossier de la table>/altcolor` dans le `.ini` de la table (sinon `Serum: No colorization file found`).
- Les grands DMD (par exemple 192×64) sont **réduits à 128×32**. Les tables 256×64 n'ont pas été testées.
- Rien à afficher pour les tables électromécaniques ni celles qui utilisent PinUP Player.

Testé **uniquement avec Recalbox** (DMD 128×32, Big Bang Bar, 6 tables alphanumériques sur 8, une table colorisée, Batman).

## 6 · Ça ne marche pas ?

### Le DMD ne s'allume pas pendant la table
Vérifiez dans l'ordre :
1. **Mode Pinball (VPX)** coché et DMD **redémarré** ;
2. les scripts du **Mode 9** sont installés (sinon, régler le `.ini` à la main) ;
3. `ZeDMDWiFiAddr` égale à la bonne IP du DMD (adresse fixe : voir le guide « Wi-Fi ») ;
4. la ligne `ZeDMD WiFi enabled, connected to…` dans `vpinball.log` ;
5. le journal `dmd_vpx_config.log` : « IP du DMD inconnue » veut dire que le DMD ne s'est pas encore manifesté à la Recalbox.

### Mes réglages .ini ont disparu
VPX réécrit le fichier à sa fermeture, et Recalbox peut le réinitialiser : relancez le **Mode 9** ou redémarrez EmulationStation (le script `dmd_vpx_config` les remet).

### Le DMD reste sur la table après la partie
Il doit reprendre tout de suite à la fin de partie, ou 5 secondes après l'arrêt des images. Sinon, vérifiez que les scripts du Mode 9 sont à jour (c'est le script `marquee` qui prévient le DMD).

### Je veux que la Recalbox ne touche plus à ces fichiers
Décochez **Mode Pinball (VPX)** (puis redémarrez le DMD), ou créez `vpx_autoconfig.disabled`.

→ Pour aller plus loin : guides « Réglages du DMD », « Mode Recalbox natif », « Wi-Fi ».
