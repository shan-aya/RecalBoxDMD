# Brouillon de message pour Adrien Beudin (NON ENVOYE — à relire et envoyer par l'utilisateur)

Salut Adrien,

Je développe un firmware d'afficheur DMD HUB75 128×32 sur ESP32 (RecalBoxDMD, https://github.com/shan-aya/RecalBoxDMD) et je viens de le faire fonctionner **avec ton intégration DMD d'EmulationStation (MR !3685)** : le firmware a un « mode Recalbox natif » qui se comporte comme un ZeDMD-WiFi (HTTP `/handshake` sur le port 80 + trames UDP 3333). ES l'affiche tel quel (marquees, hi-scores, succès RetroAchievements), validé en réel sur une Recalbox `11.0` (build `feat-add-dmd-support`).

Quelques retours issus de la lecture de ton code et de nos essais, au cas où ça t'aide :

1. **ESP32 « classique » en USB** : l'USB est inutilisable avec libzedmd (les acquittements arrivent en ~50 ms, au-delà du délai de 16 ms), alors que sur ESP32-S3 ça passe. Le WiFi contourne le problème. Je n'ai pas trouvé la cause (je peux fournir les mesures).
2. **`dmd.zedmd.wifi` et les noms `.local`** : sur la Recalbox, `nsswitch.conf` est `hosts: files dns` (pas de `nss-mdns`), donc `zedmd-wifi.local` ne se résout pas (même `recalbox.local` échoue avec `ping`) ; avahi tourne mais seulement pour annoncer. Seule une IP, ou un nom que le DNS de la box connaît, fonctionne. Peut-être à documenter (IP fixe conseillée) ou à régler côté image (`libnss-mdns`).
3. **Fermeture/réouverture du DMD** : `DmdMarquee::Run` ferme puis rouvre l'afficheur à chaque `EndGame`/`EndDemo` (`Show(..., reopen = ending)`), ce qui relance la poignée de main HTTP + la connexion UDP en WiFi (on l'observe environ toutes les 95 s pendant les démos). Pour un afficheur WiFi, ne pas fermer sur ces événements éviterait des reconnexions inutiles sur un petit microcontrôleur.
4. **Valeurs de hi-score par défaut** : ta MR s'appuie sur notre `verified_default_scores.json` (MIT). Il est enrichi régulièrement (campagnes de vérification) ; dis-moi comment tu préfères le synchroniser (copie manuelle, lien vers le dépôt, version figée…) et si le format doit rester strictement identique.

Merci pour le travail sur l'intégration DMD, c'est exactement ce qui manquait !
