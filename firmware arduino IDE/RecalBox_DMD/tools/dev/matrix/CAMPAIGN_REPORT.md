# Campagne de tests de compatibilité — rapport final (2026-11-23)

Rejouer la partie automatique : `python dev/matrix/run_all.py` (Python du build, depuis `tools/`).
Matériel réel : `run_p4_real.py`, `run_p4b_gui.py` (lecture seule), `run_p6_write.py` (écritures, avec sauvegarde préalable).

**Bilan : 1 258 vérifications hors ligne, 43 sur matériel réel en lecture seule, 2 × 11 en écriture réelle, 4 rattachements DMD × Recalbox dans le vrai gestionnaire d'alertes, 30 tests unitaires : 0 écart.**

Banc réel : ESP32 stable 4.27 (.51), Pi alpha 3.98 (.26), RB1 10.1.1 stable (.35), RB2 11.0-patron-3.2 alpha (.49).

## Ce qui est couvert
| Phase | Quoi | Résultat |
|---|---|---|
| Tests unitaires | profils, canaux, promotion, Mode 9, avis, badge, grisage, maturité, garde-fou | 30 OK |
| **P1 matrice de décision** | 978 cas = toolkit (stable/alpha) × 15 ensembles de DMD × 6 versions de Recalbox × 5 états du lot de scripts ; oracle écrit à part ; avis, boutons, canal de mise à jour, grisage, fonctions expérimentales, scripts du Mode 9, canal des données | 0 écart (validé par mutation) |
| **P2 robustesse** | `/load` illisible, vide, 500, gelé, port fermé, valeurs aberrantes, hors ligne, Recalbox injoignable, fuzz de 800 cas | 849 contrôles, 0 écart |
| **P3 fonctions (faux appareils)** | Mode 14 (8 profils), Mode 17 (charge utile), sources des scripts par canal, Mode 1, logos et playlists d'un Pi | 81 contrôles, 0 écart (mutation) |
| **P4 matériel réel, lecture seule** | routes alpha-seules = 404 sur l'ESP32 stable sans redémarrage ; Pi alpha ; Mode 14 / playlists / logos / canal / Mode 17 / préflight Mode 9 ; **vrai cas Recalbox 10.1.1** + RB 11 | 43 contrôles, 0 écart |
| **P4 commande inconnue** | `CMD=gamegif` (puis `ARG=0`) envoyée en UDP à l'ESP32 stable 4.27 | ignorée : uptime continu, même `boot_reason`, `/load` répond |
| **P4b gestionnaire d'alertes réel** | vraies sondes + vraies versions RB, 4 rattachements (ESP32 / Pi × RB1 / RB2) | verdicts conformes ; 1 défaut trouvé et corrigé (ci-dessous) |
| **P5 scripts Recalbox** | scripts publiés (lot 10 stable, lot 11 alpha) exécutés avec bash sur des caches FEATURES simulés | 68 contrôles, 0 écart (mutation) |
| **P6 écritures réelles** | **Mode 1** (dossier temporaire, canaux stable et alpha) : 18 fichiers chacun, 0 échec, 2ᵉ passage idempotent. **Mode 9** : RB1 lot 10 (21/21), RB2 lot 10 → 11 (21/21), hash identiques aux fichiers publiés, sauvegarde préalable, aucune relance | 11 contrôles par lancement, 0 écart |

## Défauts réels trouvés par la campagne (tous corrigés)
1. **Scripts du Mode 9 pris sur `main` en dur** : un toolkit alpha installait le lot 10 stable (GUI v187).
2. **Badge permanent sans DMD** : un utilisateur sans DMD sur le réseau aurait eu « DMD introuvable » à chaque lancement (GUI v195).
3. **Mode 14 et Pi** : comparait la version d'un Pi (3.98) au firmware ESP32 publié (4.33) et proposait une mise à jour à un Pi à jour (GUI v196, outil v112).
4. **Faux avis « scripts en retard 10 / 11 » sur une Recalbox stable** (trouvé par le test réel Pi alpha + RB 10.1.1) : le lot de référence était pris sur le canal du DMD au lieu du profil de la Recalbox active (GUI v197). Oracle P1 aligné.

## Comportements à connaître (choix de conception, pas des défauts)
- Un DMD avec plusieurs Recalbox est évalué contre **toutes** ses Recalbox, pas seulement l'active : un avis peut concerner la Recalbox non active, car le DMD basculerait dessus si l'active tombait.
- Le serveur web de l'ESP32 est mono-connexion : un accès simultané (toolkit ouvert + test) peut le faire refuser `/load` quelques secondes, sans redémarrage ni perte.

## Ce que la campagne ne couvre PAS
- **Mode 14 et Mode 17 réels (mise à jour du firmware / du démon)** : non lancés, décision utilisateur « pas de retour en arrière ». Les builds du banc (ESP32 4.27, Pi 3.98) sont plus récents que les versions publiées (4.25, 3.96) ; seuls l'état « à jour » et le choix de charge utile sont validés (P3 faux appareils, P4 lecture seule sur le matériel). À tester quand une version publiée dépassera celle du banc.
- **Mode 1 sur une vraie carte SD** : testé vers un dossier temporaire uniquement.
- **Fichiers `.hi` du Mode 9** (`install_hiscore_files`) : non exécutés.
- **Exécutables empaquetés** (PyInstaller stable / alpha) : le canal est simulé via `ACTIVE_CHANNEL`.
- **Interface graphique en détail** : badge, grisage et gestionnaire d'alertes validés ; pas les autres onglets.
- **Toolkits déjà publiés (176102 / 177102)** face aux firmwares récents : code inchangé, non rejoué.
- **Bascule automatique du DMD entre deux Recalbox côté firmware** : non testée (le test GUI force la Recalbox active dans la sonde, sans modifier la config des appareils).
- **À surveiller** : le pack de hi-scores (`GITHUB_HISCORE_PACK_URL`) est pris sur `main` pour toutes les Recalbox (cœurs MAME différents entre Recalbox 10 et 11) ; le contenu partagé (images par défaut, quotes, boot anim, gifs) est volontairement indépendant du canal.

## Suite possible
- Publication du toolkit unifié (pipeline à deux pistes, numérotation des builds) : non faite, sur ordre.
- Promotion `custom_logos_tab` et bascule des tables de profil à la sortie de Recalbox 11 stable : voir `DECISIONS.md`.
