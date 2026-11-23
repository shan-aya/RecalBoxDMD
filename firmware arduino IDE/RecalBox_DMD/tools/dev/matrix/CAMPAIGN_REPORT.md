# Campagne de tests de compatibilite — rapport (2026-11-23)

Rejouer toute la partie automatique : `python dev/matrix/run_all.py` (Python du build, depuis `tools/`). 1 258 verifications hors ligne + 43 sur materiel reel en lecture seule : **0 ecart**.

## Ce qui est couvert
| Phase | Quoi | Resultat |
|---|---|---|
| Tests unitaires | profils, canaux, promotion, Mode 9, avis, badge, grisage, maturite, garde-fou | 30 OK |
| **P1 matrice de decision** | 978 cas = toolkit (stable/alpha) x 15 ensembles de DMD (8 profils de firmware, 6 paires, aucun) x 6 versions de Recalbox x 5 etats du lot de scripts ; oracle ecrit a part ; avis, bons boutons, mise a jour du bon canal, grisage, visibilite des fonctions experimentales, scripts du Mode 9, canal des donnees | 0 ecart (valide par mutation : 4 fautes volontaires detectees) |
| **P2 robustesse** | /load illisible, vide, 500, gele, port ferme, valeurs aberrantes, hors ligne, Recalbox injoignable, fuzz de 800 cas | 849 controles, 0 ecart |
| **P3 fonctions** | Mode 14 (OTA) pour les 8 profils, Mode 17 (choix de charge utile), sources des scripts par canal, Mode 1, logos et playlists d'un Pi, controles statiques | 81 controles, 0 ecart (mutation : 6 et 10 ecarts) |
| **P4 materiel reel (lecture seule)** | routes alpha-seules sur l'ESP32 stable = 404 sans redemarrage, Pi alpha, Mode 14 / playlists / logos / canal / Mode 17 / preflight Mode 9 sur les vrais appareils | 43 controles, 0 ecart |
| **P5 scripts Recalbox** | scripts shell REELLEMENT publies (lot 10 stable, lot 11 alpha) executes avec bash sur des caches FEATURES simules | 68 controles, 0 ecart (mutation : 7 et 25 ecarts) |

## Defauts REELS trouves par la campagne (corriges)
1. **Scripts du Mode 9 pris sur `main` en dur** : un toolkit alpha installait le lot 10 stable (corrige plus tot, GUI v187).
2. **Badge permanent sans DMD** : un utilisateur sans DMD sur le reseau (carte SD seule) aurait eu « dernier firmware publie / DMD introuvable » a chaque lancement (GUI v195).
3. **Mode 14 et Pi** : il comparait la version d'un Pi (3.98) au numero de firmware ESP32 publie (4.33) et proposait une « mise a jour » a un Pi a jour (GUI v196, outil v112).

## Ce que la campagne NE couvre PAS (necessite du materiel ou votre accord)
- **Une vraie Recalbox 10.x stable** : toutes les validations reelles sont en profil `rb11` (RB1 et RB2 en 11.0-patron-3.2). Le profil `rb10` n'est couvert que par simulation.
- **Une commande inconnue envoyee a un firmware stable** (ex. `CMD=gamegif` vers l'ESP32 stable) : on a prouve qu'aucun script ne l'envoie sans que le firmware l'annonce (P5), pas que le firmware l'ignorerait.
- **Les actions qui ECRIVENT** sur vos appareils : Mode 9 reel (copie de scripts sur une Recalbox), Mode 14 / Mode 17 reels (mise a jour), Mode 1 sur une vraie carte SD : testes par simulation seulement.
- **Les executables empaquetes** (toolkit stable / alpha construits par PyInstaller) : le canal est simule en changeant `ACTIVE_CHANNEL`.
- **L'interface graphique en detail** : validee en vraie fenetre pour le badge et le grisage ; pas les autres onglets.
- **Les toolkits deja publies (176102 / 177102)** face aux firmwares recents : leur code n'a pas change, non rejoue.
- **A surveiller** : le pack de hi-scores (`GITHUB_HISCORE_PACK_URL`) est pris sur `main` pour toutes les Recalbox (les cœurs MAME different entre Recalbox 10 et 11) ; le contenu partage (images par defaut, quotes, boot anim, gifs) est volontairement independant du canal.

## Reste a faire avec vous
1. Mettre **RB1 en stable 10.x** (RB2 reste en alpha) pour rejouer P4 avec un vrai cas `rb10` (le script `run_p4_real.py --rb ...` est pret).
2. Accord pour **envoyer une commande `gamegif` a l'ESP32 stable** (verifier qu'elle est ignoree, sans redemarrage).
3. Accord pour **changer, le temps des essais, la Recalbox rattachee a chaque DMD**.
## P4 reel avec 2 Recalbox (2026-11-23)
- RB1 10.1.1 (rb10) + RB2 11.0-patron-3.2 (rb11), ESP32 stable 4.27, Pi alpha 3.98 : 43 controles, 0 ecart ; gamegif envoye a l'ESP32 stable : ignore, sans redemarrage.
- run_p4b_gui.py : handler GUI reel x 4 rattachements DMD/RB. DEFAUT REEL trouve et corrige (GUI v197) : faux avis � scripts en retard 10 / 11 � sur une Recalbox stable (lot de reference pris sur le canal du DMD au lieu du profil de la Recalbox active). Oracle P1 aligne : 978 cas, 0 ecart.


## P6 ecritures reelles (2026-11-23)
- Mode 1 (ressources, dossier temporaire, canaux stable ET alpha) : 18 fichiers chacun, 0 echec, 2e passage idempotent.
- Mode 9 reel : RB1 10.1.1 (lot 10 stable, 21/21, hash identiques) ; RB2 11.0-patron-3.2 (lot 10 -> 11 alpha, 21/21, hash identiques). Sauvegardes prealables dans %TEMP%\rb_scripts_backup_*. Aucune relance.
- Mode 14 / Mode 17 reels NON lances : firmwares du banc (ESP32 4.27, Pi 3.98) plus recents que les versions publiees (4.25 / 3.96) = retour en arriere ; decisions deja couvertes par P3/P4 (etat uptodate, payload_decision).

