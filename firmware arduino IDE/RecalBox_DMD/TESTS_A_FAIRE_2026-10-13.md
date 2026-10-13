# Tests à faire — état au 14/10/2026 (firmware v322 flashé sur DMD2)

Cocher au fur et à mesure. « Attendu » = ce qui valide le test.

## A. Avant de commencer
- [x] **A1** Flasher la **v322** (classement Challenge recalé, widget Statistiques retiré, correctif WiFi). Attendu : au boot, `firmware=322`.
- [x] **A2** DMD2 sur le WiFi, IP fixe .52 (page Réseau). Attendu : `/load` répond, `wifi_ssid` renseigné.
- [ ] **A3** Fenêtre de capture série ouverte (tools\capture_serial_window.ps1) pendant toute la session.

## B. Widgets Recalbox (script `dmd_rbwidgets`)
- [ ] **B1** Scripts installés sur la RB1 (**fait par SSH le 13/10**, pont lancé) et sur la RB2 (**à faire : RB2 éteinte**). Le Mode 9 ne les installera qu'une fois poussés sur GitHub.
- [ ] **B2** Après ≤ 2 min, le journal série affiche `[RBW] challenge`, `[RBW] recompenses`, `[RBW] sante`.
- [ ] **B3** Page Widgets : mettre Challenge, Récompenses, Santé en « en plus de l'horloge », **Aperçu** de chacun. Attendu : 3 écrans lisibles (3 lignes de classement entières).
- [ ] **B4** Mêmes widgets **en lecture de playlist** (pas en aperçu). Attendu : ciel visible, pas de widget « sauté » dans le journal.
- [ ] **B5** Mode widgets seul avec une Recalbox connectée. Attendu : enchaînement continu, aucun GIF.
- [ ] **B6** Recalbox éteinte puis DMD redémarré : les 3 widgets sont sautés proprement (journal « aucune donnée »), pas de blocage.

## C. Ciel et affichages (v314–v318)
- [ ] **C1** Ciel calé sur l'éphéméride : à l'heure du coucher réel, l'image « fin de journée » apparaît ; 2 h après, nuit + lune. (Page Lieu renseignée.)
- [ ] **C2** Fonds de citations visibles **en playlist** (quiz, citations célèbres, devinettes).
- [ ] **C3** Quiz : la bonne réponse clignote puis **reste** affichée.
- [ ] **C4** Sable 2 : remplissage final, pas de pyramides régulières. Lave : blobs de tailles variées qui fusionnent.
- [ ] **C5** Lancer un aperçu pendant qu'un autre tourne. Attendu : le 2e interrompt le 1er immédiatement.

## D. Multi-Recalbox (RB1 .35 / RB2 .49)
- [ ] **D1** Page Réseau : saisir `192.168.0.35, 192.168.0.49`, cible = Automatique, enregistrer, recharger. Attendu : les 2 IP restent, « Recalbox active » affichée.
- [ ] **D2** ✅ (déjà vu) RB active éteinte → bascule sur l'autre en 15–30 s, sans alerte « hors ligne ».
- [ ] **D3** Rallumer la première : le DMD **reste** sur celle qui répond (pas de retour).
- [ ] **D4** Éteindre celle-ci à son tour → retour sur la première, **sans redémarrage du DMD** (journal `[RBSW]`).
- [ ] **D5** Cible = 1 ou 2 (imposée) : aucune bascule même si l'autre répond ; ses paquets sont ignorés.
- [ ] **D6** Enregistrer **une autre page** (Horloge, Widgets). Attendu : `recalbox_ips=` et `recalbox_target=` toujours dans `config.ini`.
- [ ] **D7** Toolkit **Mode 9** avec 2 IP : scripts installés sur les deux, proposition de redémarrage des deux.
- [ ] **D8** Toolkit **Mode 1** (déjà validé) : `recalbox_ips=` écrit dans le `config.ini` de la SD.

## E. Fiabilité du `config.ini`
- [ ] **E1** Page Réseau chargée normalement : enregistrer sans rien changer. Attendu : « OK », WiFi et IP fixe conservés.
- [ ] **E2** Garde-fou : depuis un terminal, `POST /save` avec `wifi_ssid=` vide. Attendu : **HTTP 409**, `config.ini` inchangé.
- [ ] **E3** Coupure d'alimentation pendant un enregistrement (à tenter 2–3 fois). Attendu : au redémarrage, `config.ini` intact (ou `config.tmp` restauré, journal `[CFGWRITE]`).
- [ ] **E4** Surveiller les blocages de pages web : noter l'heure, la page, et si le DMD répond encore au ping.
- [ ] **E5** (v322) Enregistrer une autre page (Widgets, Horloge) **après avoir ouvert la page Réseau à vide** : `wifi_enabled`, IP fixe et SSID restent inchangés ; le journal affiche « réglages WiFi ignorés » si un brouillon réseau traînait.

## F. Documents (avant publication)
- [ ] **F1** Fixer le numéro de version (README « 3.x », plaquette « 3.20 », hero de la page d'accueil, manifeste).
- [ ] **F2** Confirmer ce qui est réellement publié : mises à jour GitHub (Mode 14), mode natif Recalbox, Visual Pinball.
- [ ] **F3** Relire README, plaquette et page d'accueil en **EN** et **ES** ; rendu du README sur GitHub ; page d'accueil sur téléphone.
- [ ] **F4** Valider la colonne de droite plus longue que celle de gauche (page d'accueil) ou rééquilibrer.
- [ ] **F5** Pousser les 2 scripts `dmd_rbwidgets` sur GitHub (accord explicite requis) pour que le Mode 9 les installe.

_Notes_ : le redémarrage du DMD vu à l'extinction de la RB1 est attribué à l'alimentation (non reproduit). Si D4 le reproduit avec une alimentation fiable, c'est un vrai défaut : garder le journal série.
