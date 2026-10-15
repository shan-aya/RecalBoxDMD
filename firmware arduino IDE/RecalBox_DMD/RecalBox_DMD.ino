// ============================================
// safe-modify — Historique des modifications
// ============================================
// Version actuelle : v264
//
// v296 - 2026-10-13 - safe-modify - (1) SABLE : l'ecran n'est efface que lorsqu'il est REMPLI a au moins 95 % (3 891 cellules sur 4 096 ; avant : 41 %), avec une securite si le haut est bloque (400 grains perdus d'affilee = plein) ; (2) CITATIONS : themes a COCHER au lieu d'une liste deroulante (WIDGET_QTHEME = liste de noms separes par des virgules, 6 au maximum) : aucun coche = tous, un seul = ce theme, plusieurs = tirage au hasard entre eux (cases dans la ligne du widget, page Widgets). FW_VERSION_NUM 295 -> 296. Test.
// v297 - 2026-10-13 - safe-modify - LIQUIDE REFAIT EN 2D (retours utilisateur) : le DMD est un bac ENTIEREMENT rempli d'EAU transparente (invisible) dans lequel on a verse une QUANTITE VARIABLE D'HUILE coloree (50 a 140 particules, tiree a chaque lancement) ; une SEULE viscosite par lancement (0 = fluide, se fragmente ; 1 = visqueuse, reste en blobs et s'etire) ; l'huile, plus dense que l'eau, tombe et se regroupe au FOND ; la GRAVITE tourne quand le DMD pivote autour de son centre (delai aleatoire) : l'huile glisse le long du fond vers le cote bas, s'etire, se fragmente, fusionne, brassee par des tourbillons d'eau declenches par la bascule. Modele : particules (gravite, trainee dans l'eau, cohesion = tension superficielle, repulsion de contact, viscosite XSPH, parois) rendues par champ de densite (metaballs) seuille ; memoire : ~11,6 Ko ALLOUES sur le tas pendant le widget puis liberes (plus de RAM statique), garde-fou maxalloc. Parametres choisis par maquette hors ligne (stabilite, etirements, fragmentation). FW_VERSION_NUM 296 -> 297. Test.
// v298 - 2026-10-13 - safe-modify - AMBIANCES + CITATIONS : (1) LIQUIDE = machine a vagues (Dolphin Wave) : nappe d'huile BLEUE (teinte tiree a chaque lancement) dans un bac d'eau invisible, modele eau peu profonde 1D (Saint-Venant) + ondelettes de surface + gouttelettes aux parois, inclinaison/vitesse variables (15 a 100 % du max) ; (2) SABLE 2 (style 7, Moving Sand Art) : reserve en zones de couleur depassant l'ecran (grille 64 lignes, 4 Ko alloues), 1 a 3 breches puis 0 a 3 nouvelles quand un cone en bouche une ; (3) CITATIONS : liste deroulante a cocher, 24 themes max (names/cand 24), la duree du widget = NOMBRE de citations (1 a 10, defaut 1) ; durees par defaut adaptees ({10,6,8,6,20,8,8,1}) + bouton Durees par defaut. FW_VERSION_NUM 297 -> 298. Test.
// v299 - 2026-10-13 - safe-modify - WIDGETS SEULS (sans playlist) : reglage « Fond » (DECO_BG / WIDGET_BG, page Widgets) ; en mode widgets seuls resumePlaylist() et openNextGif() n'ouvrent plus aucun GIF (MODE_BLACK), et le case MODE_BLACK de loop() enchaine runDecoSequence() en continu (garde-fou 600 ms) tant que ni jeu (pngDrawn), ni page web (g_sdOpInProgress), ni commande MQTT n'occupent l'ecran ; le declencheur GIFs/minutes est masque et ignore. FW_VERSION_NUM 298 -> 299. Test.
// v300 - 2026-10-13 - safe-modify - (1) LIQUIDE : 6 TYPES tires a chaque lancement (eau teintee, huile, sirop, miel, cire fondue, mercure) avec couleur, viscosite, agitation, gouttelettes ET inclinaison / vitesse / pauses propres (miel : forte pente, bascules tres lentes) ; (2) LAVA LAMP : ambiance 8 (couleurs de l'huile et de la cire au choix ou au hasard, DECO_LAVA_OIL/WAX) et theme d'horloge 14 « Lava » (15 themes, masque 0x7FFF, couleurs slot 4) ; temperature de l'huile croissante : cire plus elastique, excroissances plus hautes, pincements plus frequents ; moteur = metaballs calcules ligne par ligne, sans tampon ; (3) page Horloge : ligne de COULEURS adaptee au theme previsualise (Neon = chiffres ; ambiants = animation + chiffres), AUTO (aleatoire lisible) / RAZ, appliquee en direct, synchronisee avec la page Couleurs ; FW_VERSION_NUM 299 -> 300. Test.
// v302 - 2026-10-13 - safe-modify - WIDGETS EMBELLIS (1) : fond « CIEL » commun anime (moment de la journee x meteo : degrade horaire, soleil / lune en arc, etoiles, nuages, pluie, neige, brume, orage + eclairs ; canevas 128x32 = 8 Ko de tas, recopie d'un bloc toutes les 50 ms ; meteo injoignable = ciel clair avec soleil le jour / lune la nuit) ; widget METEO sur le ciel, temperature en grand et mini / maxi avec fleches bas (cyan) / haut (orange) ; widget DATE en carte calendrier blanche (date noire, rouge le dimanche, verte + nom de la fete les jours feries) sur le ciel ; compte a rebours anime (nombre qui defile, etincelles, feu d'artifice le jour J) ; apercu hors ligne tools/widget_preview.py. FW_VERSION_NUM 300 -> 302. Test.
// v303 - 2026-10-13 - safe-modify - WIDGETS EMBELLIS (2) : le fond CIEL est applique aux widgets COMPTE A REBOURS (nombre qui defile, unite qui respire, etincelles ; « AUJOURD'HUI » en pas serre 11 px donc 121 px : plus rogne ; feu d'artifice le jour J), EPHEMERIDE (halo de lune qui respire, fleches lever / coucher, heure du jour donnee par le ciel) et STATISTIQUES (compteurs qui montent de 0 a leur valeur) ; repli fixe conserve si le tas est insuffisant. FW_VERSION_NUM 302 -> 303. Test.
// v304 - 2026-10-13 - safe-modify - CITATIONS : FONDS D'IMAGE raw565 (128x32, 8192 o) /widgets/quotes/bg/<theme>.raw565 ou fond generique par mot du nom du theme (quiz -> quiz [Qui veut gagner des millions, emblem en filigrane 55 %], retro quiz -> quiz-retrogaming [grille arcade], biscuit/fortune/galleta, celebre/famous/citas, blague/joke/chiste, devinette/riddle/adivin) ; lu une fois par citation dans raw565FullBuf (8 Ko) ; texte avec ombre portee ; QCM et citations simples ; envoi par /upload kind=qbg (web_config.h v107). Fichiers generes par tools/gen_quote_bgs.py (sd_card/widgets/quotes/bg/). FW_VERSION_NUM 303 -> 304. Test.
// v305 - 2026-10-13 - safe-modify - FONDS DES CITATIONS : couleurs de texte PROPRES AU FOND (fichier /widgets/quotes/bg/<fond>.col = « RRGGBB RRGGBB [RRGGBB|-] » : question, reponse, ombre ou « - » sans ombre) ; fond des DEVINETTES aux couleurs d'origine de la papillote (panneau jaune, rayures rose / blanc, texte rose, sans ombre). Envoi du .col par /upload kind=qbg&ext=col. FW_VERSION_NUM 304 -> 305. Test.
// v306 - 2026-10-13 - safe-modify - SABLE 2 : (1) reserve de 32 rangees = 4 096 grains = EXACTEMENT le nombre de pixels de la dalle ; quand toutes les breches sont bouchees (ou la reserve vide) l'etagere est LEVEE : la reserve s'effondre sur les cones puis un nivellement (colonne plus haute de >= 2 -> glisse sur sa voisine) etale le sable jusqu'a un paysage ~100 % plein ; fin de cycle quand plus rien ne bouge (20 images), mesure loguee (« [DECO] sable2 cycle ») puis pause de 4 s, balayage, nouvelle reserve ; (2) IRREGULARITE (retour utilisateur « pyramides tres regulieres ») : sable plus ou moins collant selon la colonne (bruit lisse), courant lateral lent qui fait deriver le filet, grains qui continuent de rouler sur la pente. FW_VERSION_NUM 305 -> 306. Test.
// v307 - 2026-10-13 - safe-modify - CIEL : soleil ANIME en mode clair (halo qui respire, 12 rayons qui tournent et ondulent, coeur qui scintille) et halo de lune qui respire (retour utilisateur : « on dirait une image fixe »). FW_VERSION_NUM 306 -> 307.
// v308 - 2026-10-13 - safe-modify - CITATIONS : fenetre de texte propre au fond (.col : 2 champs de plus « x0 x1 ») ; devinettes : le texte reste dans la partie JAUNE (x 19..109), mise en lignes et centrage dans cette fenetre. FW_VERSION_NUM 307 -> 308.
// v309 - 2026-10-13 - safe-modify - LAVA LAMP : MASSE des blobs (r^2) : fusion de deux blobs libres qui se touchent (masses additionnees), montee plus lente et descente plus rapide quand le blob est gros, inertie thermique, blob qui retombe = fondu dans le bassin (qui grossit), naissance de petits blobs depuis le bassin chaud (toutes les 6 a 15 s). DEVINETTES : contour noir COMPLET des lettres (« .col » : ombre = oRRGGBB) et fond jaune bien present (luminosite 85 %). FW_VERSION_NUM 308 -> 309.
// v310 - 2026-10-13 - safe-modify - CIEL EN LECTURE DE PLAYLIST : les widgets date / meteo / ephemeride / compte a rebours / stats s'affichaient SANS ciel (ancien affichage) quand ils se declenchaient entre deux GIFs, car le tas libre y est bien plus bas qu'en apercu et le canevas de 8 Ko echouait ; le ciel est maintenant dessine par BANDES (classe SkyStrip, 1 / 2 / 4 bandes de 8 / 4 / 2 Ko selon maxalloc), l'etat anime (particules du feu d'artifice) n'avance qu'a la bande 0 (g_skyPass). FW_VERSION_NUM 309 -> 310.
// v311 - 2026-10-13 - safe-modify - COULEURS D'AMBIANCE pour tous les styles qui le permettent (plasma, pluie, etoiles, vie, liquide, sable 2 [2 couleurs], lava lamp [huile, cire]) : tableau decoAmbCol[9][2] (-1 = automatique), config.ini DECO_AMBC_<n>_a/b, apercu generique (couleurs du style affiche, non enregistrees). FW_VERSION_NUM 310 -> 311.
// v312 - 2026-10-13 - safe-modify - CITATIONS : fenetre VERTICALE du texte par fond (.col : 2 champs de plus « y0 y1 ») : blagues (rideau) lignes 4..28 et citations celebres 3..29 pour ne plus chevaucher les bordures claires du fond, devinettes lignes 2..32 (texte descendu d'une rangee de LED). FW_VERSION_NUM 311 -> 312.
// v313 - 2026-10-13 - safe-modify - QUIZ : la bonne reponse reste affichee (verte, soulignee) apres sa periode de clignotement au lieu de disparaitre sur la derniere image eteinte. FW_VERSION_NUM 312 -> 313.
// v350 - 2026-10-15 - safe-modify - BINAIRES PUBLIES RENOMMES SANS VERSION RecalBoxDMD_app.bin / RecalBoxDMD_merged.bin (OTA_APP_URL dans ota_update.h ; l'ancien RecalBoxDMD_v2.0_app.bin reste publie, meme contenu, pour l'OTA des firmwares 2.44 a 2.64) ; QUIZ : la derniere reponse sur 2 lignes est plus etroite de 8 px (evite le chiffre du decompte, x 119-127 / y 25-31) ; journal « [DECO] qcm reponses : lignes=... largeurs=... » pour verifier l'affichage sans voir la dalle. FW_VERSION_NUM 349 -> 350.
// v349 - 2026-10-14 - safe-modify - WEB CONFIG : LA PAGE EST SERVIE APRES L'ARRET DES ACTIVITES (demande utilisateur : le mode web config doit decharger ce qui peut l'etre avant d'ouvrir les pages). decoStop() et les 2 boucles de showClock() testent webServer->hasPendingClient() (methode ajoutee au core par apply.ps1, 4e bloc) : une requete web qui attend arrete le widget / l'horloge, qui liberent leurs tampons en sortant ; loop() sert ensuite la page avec le tas complet au lieu de la servir dans la boucle du widget (41-50 Ko libres pendant Sable 2 / Plasma, sous le seuil reseau ~53 Ko = Wi-Fi zombie). Apercus (preview) inchanges. FW_VERSION_NUM 348 -> 349.
// v348 - 2026-10-14 - safe-modify - BARRE DE MISE A JOUR (cfg.js) : couvre aussi les SCRIPTS RECALBOX / TOOLKIT (lot de scripts installe < lot publie du manifeste -> lien vers le toolkit, Mode 9) en plus du firmware ; deux lignes possibles, sur toutes les pages sauf Reglages. La version du toolkit installe sur le PC n'est pas visible du DMD : l'avis passe par le lot de scripts qu'il installe. FW_VERSION_NUM 347 -> 348.
// v347 - 2026-10-14 - safe-modify - PAGE REGLAGES (/config/settings, juste apres Accueil dans le menu) : luminosite, demarrage silencieux, mode Pinball, alertes RA, mode Recalbox natif et bloc firmware / mise a jour OTA quittent l'accueil, qui devient un MENU seul (logo + 7 boutons) ; lien Reglages dans le menu de navigation des 11 autres pages ; AVIS DE MISE A JOUR du firmware affiche en haut de CHAQUE page (cfg.js : version lue au passage de /load, manifeste GitHub interroge par le navigateur au plus toutes les 6 h). Outil : tools/web_split_settings.py. FW_VERSION_NUM 346 -> 347.
// v346 - 2026-10-14 - safe-modify - ASSISTANT « CONTINUER » SUPPRIME (demande utilisateur) : bouton vert de l'accueil (continueLink), SECTIONS, updateContinueLink(), cles de traduction cont_* (21), style .continue et memorisation dmd_last_section dans les 10 autres pages. FW_VERSION_NUM 345 -> 346.
// v345 - 2026-10-14 - safe-modify - MISE EN COMMUN DES PAGES, ETAPE 3a : 29 cles de traduction identiques (menu, boutons, messages) dans /cfg.js (web_shared/cfg_i18n.js, window.CFG_I18N, genere par tools/web_shared_step3_i18n.py) ; tr() : page -> commun -> page(fr) -> commun(fr) ; equivalence verifiee sur chaque cle/langue/page avant ecriture. FW_VERSION_NUM 344 -> 345.
// v344 - 2026-10-14 - safe-modify - MISE EN COMMUN DES PAGES, ETAPE 3b : aide commune (dictionnaire HELP_I18N + showHelpModal/closeHelpModal, 4,5 Ko recopies dans 6 pages) dans /cfg.js (web_shared/cfg_help.js, genere par tools/web_shared_step3b_help.py) ; si /cfg.js n'arrive pas la page se recharge une fois (sessionStorage cfgR). FW_VERSION_NUM 343 -> 344.
// v343 - 2026-10-14 - safe-modify - LISTES DE DOSSIERS RAPIDES : /lsgifdirs (13 dossiers : 1,1 s) et /lsplaylists (7 playlists : 0,5 s) lisaient la carte SD par openNextFile() qui OUVRE chaque entree (~70 ms/entree) et bloquaient la boucle web d'autant ; lecture directe des noms par opendir/readdir (VFS /sd), repli sur l'ancienne methode si l'ouverture echoue. FW_VERSION_NUM 342 -> 343.
// v342 - 2026-10-14 - safe-modify - PILE DE loopTask 12 Ko (16 Ko en v341 : trop de tas ; pic reel mesure 9 104 o sur 16 384 avec widgets date/ephemeride/meteo/liquide/sable/etoiles ; 8 Ko = debordement). FW_VERSION_NUM 341 -> 342.
// v341 - 2026-10-14 - safe-modify - PILE DE loopTask 16 Ko (8 Ko par defaut) : le DMD plantait (« Stack canary watchpoint triggered ») au demarrage du 1er widget depuis la v339, en boucle toutes les ~21 s ; trace decodee : decoStop (cadre ~3 Ko) -> handleUdpCommand -> NetworkUDP::parsePacket (~3,5 Ko). LOOPDIAG stackMinBytes corrige (plus de *4 : la valeur etait gonflee par 4). FW_VERSION_NUM 340 -> 341.
// v340 - 2026-10-14 - safe-modify - QUIZ (widget Citations) : une reponse trop longue passe sur 2 lignes (si la question tient sur 2 lignes au plus) au lieu d'etre tronquee ; surbrillance, grisage et soulignement suivent le bloc de 1 ou 2 lignes ; tampons de decoDrawQcm plus statiques. FW_VERSION_NUM 339 -> 340.
// v339 - 2026-10-14 - safe-modify - MEMOIRE STATIQUE DES WIDGETS A LA DEMANDE : cause de « Impossible de charger la config » = statique > ~90 Ko (v296 90,2 Ko bon ; 1c0ae168 93,6 Ko mauvais ; v338 97,9 Ko), DECISIONS.md 3.20. Liquide (3 Ko) sur le tas avec liberation automatique, lave s_lvBalls (2,7 Ko) et compte a rebours s_cdPts (0,8 Ko) alloues au 1er usage et liberes par decoScratchRelease() en fin de widget et a l'ouverture du mode config, citations / meteo (3 Ko) sur la pile. FW_VERSION_NUM 338 -> 339.
// v338 - 2026-10-14 - safe-modify - PATIENCE DES PAGES : le DMD a des episodes de 15 a 20 s ou il n'emet plus (mesure serie : 4 a 9 tentatives /load echouent d'affilee puis tout repart) ; cfg.js : 8 tentatives GET espacees de 1,2 s ; delais de /load et /lang des pages 15 s -> 45 s. Mesure Chrome headless : v336 ~97 % d'echecs, v337 (file d'attente) 3 pages sur 36 en erreur. FW_VERSION_NUM 337 -> 338.
// v337 - 2026-10-14 - safe-modify - FILE D'ATTENTE DES REQUETES DES PAGES (web_shared/cfg.js, route /cfg.js) : le serveur du DMD ne traite qu'une connexion a la fois et Chrome en ouvre jusqu'a 6 (mesure : 6 requetes simultanees = 13 echecs sur 30, 1 seule = 0 sur 5 ; avec Chrome headless 39 envois JSON sur 40 abandonnes). cfg.js passe les GET (et POST /dmd-pause) un par un, avec 4 tentatives pour les GET ; icone vide pour supprimer /favicon.ico. Diagnostic tcpSendAll (errno) conserve. FW_VERSION_NUM 336 -> 337.
// v336 - 2026-10-14 - safe-modify - MISE EN COMMUN DES PAGES, ETAPE 1 : feuille CSS partagee /cfg.css (web_shared/cfg.css, 30 regles) servie a part, cache navigateur 1 an, URL versionnee par hash du contenu (@@CFGCSS@@ remplace au build par tools/gen_web_config_gz.py) ; sendGzipHtml() -> sendGzipAsset(type, cache). Reste en ligne : *, body, ecran de chargement. FW_VERSION_NUM 335 -> 336.
// v335 - 2026-10-14 - safe-modify - CONNEXIONS VIDES DU NAVIGATEUR : le WebServer (mono-connexion) gardait une connexion sans donnees 5000 ms (HTTP_MAX_DATA_WAIT) ; mesure : ~6 s par connexion vide, /load > 12 s avec 2 connexions vides, echec a 4 (preconnect de Chrome). Patch du core (tools/vendored_patches/webserver_watchdog_fix/apply.ps1, 3e bloc) : 600 ms. FW_VERSION_NUM 334 -> 335.
// v334 - 2026-10-14 - safe-modify - REPONSES JSON BORNEES : /load et les 7 autres reponses JSON passent par sendJsonBounded() (blocs de 1 Ko, abandon par RST apres 2 s sans progres) au lieu de webServer->send() dont le write() reessaie 10 x select(1 s) et GELAIT loop() ~19 s apres chaque /load (serie 14/10 : « load: 17ms » puis 19 s sans LOOPDIAG, DMD1 et DMD2). FW_VERSION_NUM 333 -> 334.
// v333 - 2026-10-14 - safe-modify - BOUTON PHYSIQUE : ARMEMENT (repos haut >= 1 s avant toute prise en compte ; broche bloquee a l'etat bas > vlong + 3 s = desarmee) et diagnostic /load (btn_level, btn_low_ms, btn_armed). Cause : DMD1 rev 3.0 SANS bouton cable redemarrait a chaque enregistrement (A/B mesure par HTTP : bouton desactive = 0 redemarrage sur 3 sequences pause + save ; reactive = redemarrage immediat). FW_VERSION_NUM 332 -> 333.
// v332 - 2026-10-14 - safe-modify - DIAGNOSTIC DES REDEMARRAGES : tous les ESP.restart() passent par rbRestart(tag) ; le tag (fichier:ligne) est garde en memoire RTC et ajoute a boot_reason (GET /load) -> « SW (ESP.restart()) via web:6719 ». Cause : le DMD redemarre a l'enregistrement de TOUTES les pages (relevé du 14/10) alors que /save ne le demande jamais. FW_VERSION_NUM 331 -> 332.
// v331 - 2026-10-14 - safe-modify - DIAGNOSTIC SANS SERIE : GET /load expose boot_reason (cause du dernier reset : POWERON, SW, PANIC, INT_WDT, TASK_WDT, BROWNOUT...) et uptime_s ; la liaison serie du PC est souvent inutilisable (pilote : fin de ligne repetee en boucle). FW_VERSION_NUM 330 -> 331.
// v330 - 2026-10-14 - safe-modify - PLAFOND DES SYSTEMES 160 -> 100 (demande utilisateur : liberer ~4,2 Ko de heap) et TRACABLE : un seul reglage RB_MAX_SYSTEMS (SYS_CACHE_MAX et GAMES_IDX_MAX en derivent, static_assert avec BUCKET_CACHE_MAX), historique 300 -> 160 -> 100 et procedure pour le remonter dans le commentaire du reglage, journaux « [SYSMAX] plafond=... systemes en cache=... » au boot et « [SYSMAX] ATTENTION : cache tronque » si la collection depasse le plafond. FW_VERSION_NUM 329 -> 330.
// v329 - 2026-10-14 - safe-modify - WIDGET RECOMPENSES : le texte trop long defile 2 fois plus vite (1 px par image = 50 px/s, au lieu de 25 px/s) ; la duree de chaque page s'ajuste. FW_VERSION_NUM 328 -> 329.
// v328 - 2026-10-14 - safe-modify - BUG REEL (config.ini) : dans handleWebConfigSave(), un commentaire « // v311 » au MILIEU d'une ligne multi-instructions avalait les ecritures de WIDGET_BG, WIDGET_TRIGGER, WIDGET_MAIN_ORDER, WIDGET_ADD_MODE et WIDGET_ADD_COUNT : jamais ecrites depuis la v311, donc le mode « widgets seuls », le declencheur, l'ordre et le nombre d'extras REVENAIENT aux valeurs par defaut au redemarrage (« sauvegarde OK » mais perdue). Corrige + la sauvegarde releve la fin du fichier (first_boot=) avant de repondre OK. FW_VERSION_NUM 327 -> 328.
// v327 - 2026-10-14 - safe-modify - DUREES PAR DEFAUT des widgets Recalbox : recompenses 30 s (lecture de toutes les pages), challenge 15 s, sante 15 s. FW_VERSION_NUM 326 -> 327.
// v326 - 2026-10-14 - safe-modify - FONDS D'IMAGE DES WIDGETS EMBARQUES DANS LE FIRMWARE (widget_bg_data.h genere par tools/gen_widget_bg_header.py : 3 fonds Recalbox + 6 fonds de citations + .col, ~72 Ko de flash) : ecrits sur la SD /widgets/quotes/bg/ seulement s'ils sont ABSENTS (jamais d'ecrasement), au premier usage. Plan B si la partition manque de place : les confier au toolkit (voir DECISIONS.md). FW_VERSION_NUM 325 -> 326.
// v325 - 2026-10-14 - safe-modify - WIDGETS RECALBOX (challenge, recompenses, sante) : fond = une ILLUSTRATION PROPRE A CHAQUE WIDGET (rb-challenge : borne d'arcade, rb-rewards : foule et piece geante, rb-health : tournevis + cable USB ; /widgets/quotes/bg/*.raw565, assombrie a 55 %) a la place du ciel meteo (decision utilisateur) ; absent / tas insuffisant = ciel. FW_VERSION_NUM 324 -> 325.
// v324 - 2026-10-14 - safe-modify - WIDGET RECOMPENSES RECALBOX : les pages defilaient trop vite (3 s) pour etre lues -> 8 s minimum par recompense (2 s de pause, texte trop long defile a 25 px/s, 3 s de pause finale) ; la duree du widget s'etend pour que toutes les recompenses soient vues. FW_VERSION_NUM 323 -> 324.
// v323 - 2026-10-14 - safe-modify - WEB : envoi des pages par send(MSG_DONTWAIT) a delai d'absence de progres BORNE a 2 s (au lieu de NetworkClient::write() = jusqu'a 10 a 19 s de loop() gelee : pongs UDP en retard de 19 s, apercus muets, pages qui ne s'affichent pas, serie qui s'arrete) ; connexion abandonnee par RST (SO_LINGER 0) pour liberer les segments lwIP. FW_VERSION_NUM 322 -> 323.
// v322 - 2026-10-14 - safe-modify - CAUSE RACINE DES PERTES DE WIFI : allBody() (toutes les pages) fusionne les brouillons localStorage de TOUTES les pages dans chaque /save ; un brouillon Reseau perime envoyait wifi_enabled=0 / wifi_static_enabled=0 a chaque enregistrement d'une AUTRE page (champs vides omis => SSID vide invisible au garde-fou v317). Corrige des deux cotes : le client n'envoie plus les brouillons wifi_* / bluetooth_*, et le serveur n'applique les reglages WiFi / IP fixe / Bluetooth que si la requete porte un SSID non vide. FW_VERSION_NUM 321 -> 322.
// v321 - 2026-10-13 - safe-modify - WIDGET STATISTIQUES RECALBOX (id 6) RETIRE (page Widgets et lecture ; l'identifiant reste reserve). CIEL : si malloc() echoue malgre un maxalloc suffisant (tas fragmente : apercus sautes « ciel impossible (tas) » constates apres un /save), on retente avec des bandes plus fines et on journalise maxalloc / libre. FW_VERSION_NUM 320 -> 321.
// v320 - 2026-10-13 - safe-modify - WIDGET CHALLENGE RECALBOX : les 3 lignes du classement (y = 9, 17, 25) tenaient mal (la 3e etait rognee en bas : 10 + 2*8 + 7 > 32). FW_VERSION_NUM 319 -> 320.
// v319 - 2026-10-13 - safe-modify - config.ini : ECRITURE ATOMIQUE (fichier complet ecrit dans /config.tmp puis remplacement, recuperation au boot) pour writeConfigFlags() et la sauvegarde web /save ; la bascule multi-Recalbox n'ecrit plus rien sur la SD (une coupure d'alimentation pendant la reecriture laissait un config.ini tronque : WiFi perdu, DMD en mode AP). FW_VERSION_NUM 318 -> 319.
// v318 - 2026-10-13 - safe-modify - CIEL des widgets : suit les heures REELLES de lever / coucher du soleil (ephemeride, position de la page Lieu) au lieu d'un horaire fixe 6 h / 21 h (retour utilisateur : coucher passe de 2 h et toujours l'image de fin de journee). Heure reelle ramenee au modele par une fonction lineaire par morceaux (skyEffHour). Sans position : comportement inchange. FW_VERSION_NUM 317 -> 318.
// v317 - 2026-10-13 - safe-modify - GARDE-FOU /save : refus (HTTP 409, rien enregistre) quand la page envoie un SSID ou une playlist VIDES alors qu'une valeur est configuree (signature d'une page dont /load a echoue : l'enregistrer a efface le WiFi le 13/10 -> plus de WiFi ni d'AP). wifi_clear=1 pour effacer volontairement. FW_VERSION_NUM 316 -> 317.
// v316 - 2026-10-13 - safe-modify - MULTI-RECALBOX : liste de 4 IP (config.ini recalbox_ips=a,b,c ; recalbox_target 0 = auto, 1..4 = imposee) ; recalboxIP reste l'IP ACTIVE. Quand l'active ne repond plus au ping (1 cycle rate), le DMD sonde les autres IP de la liste et bascule sur la premiere qui repond (PONG identifie par remoteIP), puis HELLO + FEATURES ; pas de retour automatique a la 1re (on reste sur celle qui repond). Les paquets d'une autre Recalbox de la liste sont ignores. Page Reseau : champ IP multiple + select Cible. FW_VERSION_NUM 315 -> 316.
// v315 - 2026-10-13 - safe-modify - WIDGETS RECALBOX : 3 nouveaux widgets sur le ciel (id 8 Challenge en cours : nom, jours restants, top 3 avec fleches, rang et GG ; id 9 Recompenses a gagner : icone, nom, condition ; id 10 Sante : 6 voyants temperature / alimentation / horloge / reseau / disque / memoire + chiffres). Donnees recues par UDP « CMD=rbw ARG=C|R|H|... » (script RB dmd_rbwidgets[watch](permanent).sh + dmd_helpers/dmd_rbwidgets.py, toutes les 2 min), gardees en RAM ; widget saute tant qu'aucune donnee n'est arrivee. DECO_MAX / DECO_ITEM_COUNT 8 -> 11. FW_VERSION_NUM 314 -> 315.
// v314 - 2026-10-13 - safe-modify - CITATIONS : les FONDS n'apparaissaient plus en lecture de playlist (garde maxalloc >= 14000 trop stricte : le tas y est bien plus bas qu'en apercu alors que le tampon raw565FullBuf existe deja) -> garde reduite a l'ouverture du fichier quand le tampon existe. FW_VERSION_NUM 313 -> 314.
// v314b - 2026-10-13 - safe-modify - UNE SEULE VERSION de chaque widget (retour utilisateur : « plusieurs versions cohabitent, retours en arriere incomprehensibles ») : cause = les REPLIS sur l'ancien affichage sans ciel quand le tas etait bas (lecture de playlist) alors que l'apercu (tas plein) montrait le nouveau ; repli supprime, le ciel s'affiche jusqu'a 8 bandes de 1 Ko, sinon le widget est saute avec une ligne de journal.
// v306b - 2026-10-13 - safe-modify - LAVA LAMP : depart a FROID (retour utilisateur : l'huile froide ne permet pas cette mobilite) : temperature 0 -> 1 (ambiance : 10 % de palier froid puis chauffe ; theme d'horloge : 6 s de palier), flottabilite et derive nulles tant que tg < 0,15 puis progressives, amortissement fort a froid (0,70 -> 0,965), chauffe des blobs d'autant plus rapide que l'huile est chaude. SABLE 2 : cf. v306. DATE : numero de semaine et annee a droite (plus de vide) ; METEO : nom du lieu defilant en ping-pong dans une fenetre reduite.
// v295 - 2026-10-13 - safe-modify - LIQUIDE (retour utilisateur sur la v293 : « moins liquidien, un melange de 2 couleurs : l'eau doit rester transparente (invisible), seule l'huile coloree l'est ; faire varier la viscosite a chaque lancement ») : (1) l'EAU est maintenant NOIRE (invisible), l'huile garde UNE seule teinte (degrade de luminosite de la meme couleur, crete = la teinte pleine, plus de blanc) ; (2) VISCOSITE aleatoire a chaque lancement v dans [0 ; 1] : frottement 0,004 + 0,156 v^2 (eau -> huile -> miel), raideur de pression 0,35 - 0,15 v, bascule +/-(0,06 + 0,03 v) avec des delais plus longs quand c'est epais, remous de surface aleatoires (supprimes quand c'est visqueux) ; simulation hors ligne : eau = ~137 inversions de pente au centre, impacts de paroi frequents, profondeur max 27 ; miel = 32 inversions, aucun impact, 21 px. FW_VERSION_NUM 294 -> 295. Test.
// v294 - 2026-10-13 - safe-modify - COULEURS DES HORLOGES (demande utilisateur : « neon, vie, pluie, plasma : pouvoir changer la couleur de l'animation et/ou de l'horloge ») : pour les 4 themes ambiants (Plasma, Vie, Etoiles, Pluie) une couleur d'ANIMATION (cellules, gouttes, etoiles ; plasma = degrade monochrome de la teinte au lieu de l'arc-en-ciel) et une couleur des CHIFFRES, chacune « auto » (couleurs d'origine) ou personnalisee ; Neon : sa couleur existante (chiffres, les deux-points en couleur complementaire) est reprise dans la meme page. Changement EN DIRECT (POST /clock-color : globales clockAnimCol / clockDigitCol, compteur g_clkColorVer, le theme se re-style sans redemarrer), persistance par /save (CLOCK_ANIM_n / CLOCK_DIGIT_n). Nouvelle page /config/clockcolors (bouton « Couleurs » dans la page Horloge : aucun poids ajoute a la page Horloge). FW_VERSION_NUM 293 -> 294. Test.
// v293 - 2026-10-13 - safe-modify - LIQUIDE REFAIT (retour utilisateur : « le DMD a un pivot central, s'incline a gauche, tout le liquide s'ecoule vers la gauche avec remous, rebond et gouttes ; apres un delai aleatoire il s'incline vers la droite... ; le liquide ressemble a de l'huile coloree dans de l'eau transparente ») : equations de SAINT-VENANT 1D (profondeur d[x] >= 0 et debit aux faces, parois etanches a gauche et a droite, fond plat, volume conserve, 4 sous-pas par image) avec une acceleration laterale de bascule +/-0,06 qui s'inverse apres un delai aleatoire de 2,5 a 7 s (rampe de 1,2 s) -> l'huile s'entasse contre la paroi basse (profondeur jusqu'a ~22 px), rebondit en vagues, projette des gouttes d'huile (gravite lente, derive vers le cote bas). Simulation hors ligne : volume 1 152 constant, profondeur max 23. Rendu : fond « eau » bleu nuit transparent, huile d'une couleur tiree au hasard (ambre, magenta, emeraude, azur, corail) avec degrade et crete claire. FW_VERSION_NUM 292 -> 293. Test.
// v292 - 2026-10-13 - safe-modify - (1) PLASMA NON REPETITIF (retour utilisateur : « le motif se repete trop vite, on dirait un gif qui boucle ») : 4 termes (x, y, diagonale, distance a un centre MOBILE) dont les phases avancent a des vitesses ALEATOIRES (tirees a chaque lancement) et incommensurables, palette qui tourne a sa vitesse, frequences spatiales aleatoires -> plus de boucle de 256 images ; (2) 4 NOUVEAUX THEMES D'HORLOGE sur fond anime : Plasma, Life (jeu de la vie), Stars (etoiles), Rain (pluie), chiffres blancs 20x28 (meme police que Neon / Matrix) avec halo noir de 1 px pour la lisibilite, masque des chiffres recalcule a chaque minute ; les fonds sont ceux du widget Ambiance, tampon de travail partage (2 048 o, pas de RAM en plus) ; themes 10..13 : RETRO_THEME_COUNT n'est pas modifie (clock_themes.h est genere), CLOCK_THEME_TOTAL = RETRO_THEME_COUNT + 4 ; masque de tirage aleatoire sur 14 bits (0x3FFF). web_config.h v103. FW_VERSION_NUM 291 -> 292. Test.
// v291 - 2026-10-13 - safe-modify - LIQUIDE : les bords du DMD (cotes et bas) sont de vraies PAROIS, le haut est ouvert (retour utilisateur) : les vagues frappent les cotes, rebondissent (reflexion de l'equation d'onde), montent le long de la paroi et projettent des GOUTTES (jusqu'a 12, trajectoire balistique, gravite 0,22 px/image^2) qui retombent dans l'eau en ajoutant un remous ; bac plus anime : pente +/- 5 px sur 5 s, grande vague de 1,2 toutes les 3 s, coefficients choisis par simulation hors ligne (crete-a-crete moyen 8,9 px, max 17 px, surface entre les lignes 5 et 28, ~17 impacts de paroi par minute). Le liquide garde le volume constant. FW_VERSION_NUM 290 -> 291. Test.
// v290 - 2026-10-13 - safe-modify - CITATIONS : theme « citations celebres » (FR citations-celebres 10, EN famous-quotes 3, ES citas-celebres 3) : textes LONGS (jusqu'a ~210 caracteres, 4 a 7 lignes) + auteur et oeuvre, pour tester le DEFILEMENT VERTICAL (retour utilisateur : tout tenait sur un seul ecran) ; auteurs du domaine public (Hugo, Pascal, Descartes, Montaigne, La Fontaine, Rousseau, Moliere, Rabelais, Beaumarchais, Shakespeare, Lincoln, Cervantes, Calderon). FW_VERSION_NUM 289 -> 290. Test.
// v289 - 2026-10-13 - safe-modify - AMBIANCES (retours utilisateur apres essai de la v288) : LIQUIDE : « on dirait juste une ligne d'horizon qui s'incline » -> pente du bac reduite a +/- 2,5 px, et vraies VAGUES : un grand remous (creux / bosse alternes, ~1,4) injecte aux bords toutes les 2,4 s qui traverse et rebondit, plus des gouttes ; coefficients choisis par simulation hors ligne (K 0,45, amortissement 0,008) : crete-a-crete moyen 6,5 px, max 12,6 px, surface entre les lignes 8 et 26 ; SABLE : refait en SABLE DE COULEURS : 6 teintes (dore, terre cuite, creme, turquoise, violet, brun), chaque « coulee » a un point FIXE (distinct de la precedente) et UNE couleur, balancement horizontal leger d'amplitude (1-8 px) et de frequence aleatoires, duree / quantite de sable aleatoires (110-380 grains, 1-3 par image) ; les buttes de couleurs differentes s'empilent ; balayage et nouveau depart quand l'ecran est plein. Grille de sable en 4 bits par cellule (union partagee : 2 048 o). FW_VERSION_NUM 288 -> 289. Test.
// v288 - 2026-10-13 - safe-modify - AMBIANCES : 2 nouveaux styles (demande utilisateur) : LIQUIDE (5) = eau dans un bac qui bascule : surface 1D (equation d'onde, 128 colonnes, moyenne conservee) rappelee vers une pente qui oscille (+/- 7 px aux bords, periode ~7 s) + gouttes aleatoires, d'ou des vagues qui roulent d'un bord a l'autre, degrade bleu, ligne d'ecume ; SABLE (6) = chute et entassement de grains (automate cellulaire 128x32, 2 bits par cellule : tombe, glisse en diagonale, forme des tas a 45 degres), source qui balaie l'ecran, 3 teintes de sable, balayage et redemarrage quand l'ecran est plein. TAMPONS PARTAGES : les tampons des 6 ambiances sont maintenant UNE seule union statique de 1 152 o (avant : 3 072 o separes pour 4 ambiances) -> RAM statique en baisse malgre les 2 styles ajoutes. Styles 0..6 (page, /save, config, apercu). FW_VERSION_NUM 287 -> 288. Test.
// v287 - 2026-10-13 - safe-modify - QUIZ QCM (inspire des GIFs « Quiz_Fr » : question, 3 choix rouge / blanc / vert, barre de decompte + chiffre, bonne reponse revelee) : format de ligne « question ? | A / B / C | n » (n = numero de la bonne reponse, 2 ou 3 choix de 10 caracteres au plus) ; question en TomThumb sur 3 lignes maximum (pas de 6 px), choix repartis sur la largeur, barre bleue (rouge sur les 3 dernieres secondes) qui se vide en 7 s (+2 s si 3 lignes), chiffre des secondes, puis reponse : les mauvais choix s'eteignent, la bonne clignote en vert et reste soulignee 4,5 s ; sans ecran de repli : une ligne qui n'est pas un QCM valide retombe sur l'affichage « question | reponse » existant. 10 questions FR, 3 EN, 3 ES (themes quiz embarques, a restaurer sur la SD). Mesures du tas v286 (journal serie, DMD2) : voir DECISIONS.md. FW_VERSION_NUM 286 -> 287. Test.
// v286 - 2026-10-12 - safe-modify - QUIZ : icones inspirees du logo « QUIZ GAMES » du theme Recalbox (bulle avec « ? » puis coche) : en haut a gauche (11x11, fixe, hors defilement), bulle cyan pendant la question, coche verte quand la reponse est revelee ; texte decale de 14 px a droite et centre dans la largeur restante (110 px). Page Citations : le compteur affiche le theme en cours d'edition et un bouton « Enregistrer le theme » est place sous la zone de texte. web_config.h v101. FW_VERSION_NUM 285 -> 286. Test.
// v285 - 2026-10-12 - safe-modify - CITATIONS : theme QUIZ RETROGAMING (question, pause de reflexion de 6 s + 40 ms par caractere, puis reponse en blanc tenue 5 s ; actif pour tout theme dont le nom contient « quiz ») ; 10 questions FR d'essai (quiz-retrogaming), 3 EN (retro-quiz), 3 ES (quiz-retrogaming) embarquees ; visibles apres « Restaurer les themes d'origine » si les themes existaient deja sur la SD. FW_VERSION_NUM 284 -> 285. Test.
// v284 - 2026-10-12 - safe-modify - CITATIONS : police et style de l'ecran DESCRIPTION des jeux (TomThumb 3x5, majuscules, or, lignes centrees, pas de 8 px, 32 caracteres par ligne au lieu de 21) ; defilement 1 px / 100 ms (QUOTE_STEP_MS) ; suite (auteur / reponse) en blanc. FW_VERSION_NUM 283 -> 284. Test.
// v283 - 2026-10-12 - safe-modify - WIDGET CITATIONS (id 7, remplace le prototype v282) : themes = fichiers /widgets/quotes/<langue>/<theme>.txt (une citation par ligne, « texte | suite » : auteur, ou reponse si le texte finit par « ? » -> revelee apres une pause), tirage d'une ligne par saut aleatoire dans le fichier (rien en RAM), UTF-8 -> ASCII (accents, apostrophes, tirets), theme choisi ou « tous » ; themes d'origine EMBARQUES (flash) copies sur la SD au 1er lancement ou par « Restaurer » (contenu d'ESSAI : 10 + 5 lignes FR, 3 EN, 3 ES) ; page /config/quotes (liste, edition par zone de texte, import .txt, suppression, restauration) ; envoi en flux par /upload (kind=quote, 64 Ko max) ; GET /quotes-list /quotes-get, POST /quotes-delete /quotes-restore. RENOMMAGE visible : la page devient /config/widgets (ancienne adresse /config/deco conservee), config.ini [WIDGETS] / WIDGET_* (anciennes cles DECO_* encore lues). web_config.h v100. FW_VERSION_NUM 282 -> 283. Test.
// v282 - 2026-10-12 - safe-modify - DECOR : widget CITATION (id 7) -- PROTOTYPE JETABLE pour juger le DEFILEMENT VERTICAL sur la dalle avant de cadrer le vrai widget : 3 citations par langue codees en dur ; texte decoupe en lignes de 21 caracteres (retour a la ligne sur les espaces), dessine UNE fois dans un GFXcanvas1 (1 bit, <= 1,8 Ko, alloue puis libere), puis fenetre de 32 lignes recopiee point a point a chaque image (ecrase tous les points : ni effacement ni scintillement, comme le plasma) ; pause de 2,5 s au debut et a la fin, defilement ~18 px/s ; citation courte (<= 4 lignes) centree sans defiler ; auteur dans une autre couleur ; la duree est celle du texte (decoDur[7] ignoree). DECO_ITEM_COUNT 8. web_config.h v99. FW_VERSION_NUM 281 -> 282. Test.
// v281 - 2026-10-12 - safe-modify - DECOR : widget STATISTIQUES RECALBOX (id 6) : parties lancees aujourd'hui / au total, jeu et systeme les plus joues. Une partie = transition « ingame » 0 -> 1 recue par UDP, le jeu = dernier « game <systeme>/<rom> » (copie dans un tampon statique de 48 o, aucune allocation dans le chemin de reception). Compteurs en RAM (structure statique ~0,9 Ko : 24 jeux + 12 systemes, le moins joue est remplace quand la table est pleine), ecrits dans /stats.dat 30 s apres le dernier lancement et seulement hors partie / hors page web, garde tas >= 12000 ; charges au demarrage. POST /stats-reset les remet a zero. DECO_ITEM_COUNT 7. web_config.h v98. FW_VERSION_NUM 280 -> 281. Test.
// v280 - 2026-10-12 - safe-modify - Page d'accueil : boutons Enregistrer / Enreg. & Redemarrer en bas de page (web_config.h v97). FW_VERSION_NUM 279 -> 280. Test.
// v279 - 2026-10-12 - safe-modify - Bouton « Retour aux widgets » de la page Horloge harmonise (apres Enregistrer ; web_config.h v96). FW_VERSION_NUM 278 -> 279. Test.
// v278 - 2026-10-12 - safe-modify - COMPTE A REBOURS : la date de l'evenement chevauchait le decompte (nombre de jours en taille 3 jusqu'a y=28, date a y=24) ; la date passe en haut a droite de l'ecran (JJ/MM, MM/JJ en anglais), sur la ligne du nom, et le decompte descend d'un pixel. web_config.h v95 (dates predefinies par pays, bouton de retour aux widgets sur la page Horloge). FW_VERSION_NUM 277 -> 278. Test.
// v277 - 2026-10-12 - safe-modify - METEO : BUG REEL corrige (journal serie : « [WX] reponse inexploitable (0 o, 3503 ms) ») : la requete HTTP faisait 307 octets et le tampon 300 -> snprintf la tronquait (plus de ligne vide finale), le serveur attendait la fin de la requete et ne repondait jamais. Tampon porte a 420 octets + verification de la troncature (journal [WX] requete tronquee). FW_VERSION_NUM 276 -> 277. Test.
// v276 - 2026-10-12 - safe-modify - DECOR, ETAPE 4 : widget METEO (id 5) : Open-Meteo en HTTP simple (sans cle, sans TLS), requete GET ~740 o au plus toutes les 30 min, faite au debut du widget (bornee a ~3,5 s, ecran « METEO... »), position et nom = page Lieu ; temperature, mini/maxi du jour, etat du ciel en clair (9 classes WMO) et icone dessinee (soleil, lune, nuages, pluie, neige, orage, brume, jour/nuit) ; derniere valeur gardee 3 h en cas d'echec ; garde-fou tas (maxalloc >= 12000) ; journal [WX] (duree, tas avant/apres). DECO_ITEM_COUNT 6. web_config.h v94. FW_VERSION_NUM 275 -> 276. Test.
// v275 - 2026-10-12 - safe-modify - DECOR : l'apercu d'un widget utilise le style d'ambiance et la duree AFFICHES dans la page (arg « w<id>:<style>:<duree> », valeurs enregistrees restaurees apres l'apercu) ; avant, l'apercu lisait le reglage deja enregistre : l'ambiance restait « aleatoire » tant qu'on n'avait pas clique sur Enregistrer. web_config.h v93. FW_VERSION_NUM 274 -> 275. Test.
// v274 - 2026-10-12 - safe-modify - DECOR, ETAPE 3 : widget COMPTE A REBOURS (id 3 : evenement le plus proche parmi 5, « 12 JOURS » / DEMAIN / AUJOURD'HUI, annuel ou non, date du jour locale) et widget AMBIANCE (id 4 : plasma, pluie, etoiles, jeu de la vie, style au choix ou aleatoire ; tampons statiques, aucune allocation dynamique). decoStop() factorise les conditions d'interruption. Page /config/events. Config.ini DECO_EV_n / DECO_AMB. DECO_ITEM_COUNT 5. web_config.h v92. FW_VERSION_NUM 273 -> 274. Test.
// v273 - 2026-10-12 - safe-modify - DECOR, ETAPE 2b : widget EPHEMERIDE (id 2) : lever / coucher du soleil (equation du lever, formules de l'almanach, heure locale via le fuseau TZ), duree du jour, phase et illumination de la lune (disque dessine par geometrie, aucun bitmap), nom du lieu ; jour / nuit polaire gere ; position DECO_LAT / DECO_LON / DECO_PLACE (page /config/place, recherche par le navigateur) ; widget saute si aucune position. DECO_ITEM_COUNT 3. web_config.h v91. FW_VERSION_NUM 272 -> 273. Test.
// v272 - 2026-10-12 - safe-modify - Mise a jour OTA (page d'accueil) : popup plein ecran « ECRAN DU DMD ETEINT - NE PAS DEBRANCHER - mise a jour en cours » pendant la mise a jour (web_config.h v90). Aucun changement cote ESP32 : l'ecran est libere pendant la mise a jour, l'avertissement est donc porte par la page web et par la boite a outils (Mode 14). FW_VERSION_NUM 271 -> 272. Test.
// v271 - 2026-10-12 - safe-modify - Page Widgets & Horloge : Enregistrer affiche « Enregistrement... » sur le DMD comme les autres pages (web_config.h v89). FW_VERSION_NUM 270 -> 271. Test.
// v270 - 2026-10-12 - safe-modify - Menu renomme « Widgets & Horloge » ; page Horloge : « Aleatoire » ferme l'apercu en cours (web_config.h v88). FW_VERSION_NUM 269 -> 270. Test.
// v269 - 2026-10-12 - safe-modify - DECOR -> WIDGETS : l'horloge devient l'element 0 du decor (decoMode[0] / decoDur[0] ; clockEnabled et clockDuration en sont derives, anciens config.ini migres : CLOCK_ENABLED -> etat « a la place de », CLOCK_DURATION -> duree). Le cycle tourne des qu'au moins un element est actif ; declencheur au choix : nombre de GIFs (clockIntervalGifs) ou temps ecoule (clockIntervalMin minutes, decoTrigMode=1, mesure entre deux GIFs) -- le declencheur en minutes etait declare mais inoperant jusque-la. decoClockShown retire (DECO_CLOCK ignore). Bouton : action 3 = sequence widgets maintenant, action 11 = horloge seule forcee (g_clockForce outrepasse l'etat desactive). web_config.h v87. FW_VERSION_NUM 268 -> 269. Test.
// v268 - 2026-10-12 - safe-modify - DECOR : options de sequence (retours utilisateur) : horloge masquable (decoClockShown : le cycle continue pour les widgets ; si rien n'est actif, l'horloge s'affiche quand meme), creneau principal aleatoire (defaut, comportement v267) ou dans l'ordre des identifiants (decoMainOrder), widgets « en plus » tous dans l'ordre (defaut) ou N tires au hasard dans un ordre aleatoire (decoAddMode / decoAddCount). Config.ini DECO_CLOCK, DECO_MAIN_ORDER, DECO_ADD_MODE, DECO_ADD_COUNT. web_config.h v86 (enregistrement de la page Decor annonce aussi « Enregistre » sur le DMD). Pas de redemarrage necessaire : /save met les variables a jour en RAM. FW_VERSION_NUM 267 -> 268. Test.
// v267 - 2026-10-12 - safe-modify - DECOR, ETAPE 2a : widget DATE (jour, mois, numero de semaine ISO, jours feries francais) + sequence reelle dans runDecoSequence() (creneau principal tire parmi l'horloge et les widgets « a la place » sans repeter le meme deux fois de suite, puis widgets « en plus » dans l'ordre ; sequence interrompue par une commande MQTT / la page web). Config.ini [DECO] DECO_MODE_n (0 off, 1 a la place, 2 en plus) et DECO_DUR_n (secondes) ; apercu d'un widget depuis la page /config/deco (POST /clock-preview theme=w<id>). Sans widget active la sequence reste l'horloge seule (comportement v266). web_config.h v85. FW_VERSION_NUM 266 -> 267. Test.
// v266 - 2026-10-12 - safe-modify - DECOR, ETAPE 1 (moteur de sequence) : runDecoSequence() remplace les 2 appels planifies a showClock() (rotation de playlist et action « horloge » du bouton) ; pour l'instant la sequence = le seul creneau principal = l'horloge, comportement STRICTEMENT identique a la v265. Prepare l'ajout des widgets (creneau principal tire parmi horloge + widgets « a la place », puis widgets « en plus »). Nouvelle page web /config/deco (coquille : cycle actuel et sequence, aucun widget encore ; web_config.h v84). FW_VERSION_NUM 265 -> 266. Test.
// v265 - 2026-10-12 - safe-modify - BOUTON PHYSIQUE (optionnel, desactive par defaut) : GPIO 21 (INPUT_PULLUP, bouton vers GND, brochage RetroPixelLED-Lite), 4 gestes (appui court, double appui, appui long >= BTN_LONG_MS, appui tres long >= BTN_VLONG_MS) dont chacun est relie a une action choisie dans config.ini (BTN_ENABLED, BTN_PIN, BTN_ACT_SHORT/DOUBLE/LONG/VLONG, BTN_LONG_MS, BTN_VLONG_MS ; page web /config/button). Automate non bloquant pollPhysicalButton() appele dans loop() a cote de handleWebConfig() ; actions : 1 GIF suivant, 2 pause/reprise, 3 horloge, 4 luminosite (cycle), 5 ecran eteint/allume, 6 ecran info (IP, version, WiFi, heap), 7 URL de config, 8 reprendre DMD, 9 mode AP de secours, 10 redemarrer. FW_VERSION_NUM 264 -> 265. Valide sur DMD2 (2026-10-12).
// v264 - 2026-10-12 - safe-modify - HORLOGE ALEATOIRE :« pas deux fois le meme d'affilee » enfin applique d'une session d'horloge a la suivante (pickClockTheme() memorise le dernier theme tire ; avant, seule la rotation interne de showClock() l'evitait, or elle ne se declenche jamais car sa periode = la duree de la session). FW_VERSION_NUM 263 -> 264. Test.
//
// v263 - 2026-10-12 - safe-modify - Page Horloge : mise en page des cases de themes corrigee (web_config.h v81). FW_VERSION_NUM 262 -> 263. Test.
//
// v262 - 2026-10-12 - safe-modify - HORLOGE : themes admis au tirage « Aleatoire » (demande utilisateur) : masque clockThemeMask (config.ini CLOCK_THEMES_MASK, bit i = theme i, 1023 = tous), pickClockTheme() utilise a l'affichage et a chaque rotation ; un theme fixe reste inchange. Page Horloge : 10 cases a cocher (web_config.h v80). FW_VERSION_NUM 261 -> 262. Test.
//
// v261 - 2026-10-11 - safe-modify - Flux ZeDMD du mode natif : socket BSD (recvfrom) a la place de WiFiUDP, qui ne consommait jamais un datagramme vide et bloquait toute la reception (vpinball_dmd.h v21) -> demarrage de table et retour marquee instantanes. FW_VERSION_NUM 260 -> 261. Test.
//
// v260 - 2026-10-11 - safe-modify - Flux ZeDMD du mode natif : diagnostic de reception dans /nstat + socket recree apres 12 s sans datagramme (vpinball_dmd.h v20). FW_VERSION_NUM 259 -> 260. Test.
//
// v259 - 2026-10-11 - safe-modify - Flux ZeDMD du mode natif : flush() du socket apres chaque lecture (un datagramme plus grand que le tampon bloquait toute la reception, vpinball_dmd.h v19). FW_VERSION_NUM 258 -> 259. Test.
//
// v258 - 2026-10-11 - safe-modify - GET /nstat (etat du flux ZeDMD du mode natif, diagnostic sans redemarrer le DMD). FW_VERSION_NUM 257 -> 258. Test.
//
// v257 - 2026-10-11 - safe-modify - Mode natif (vpinball_dmd.h v18) : (1) derniere image sauvegardee UNIQUEMENT pendant la navigation (g_nativeInGame, CMD=ingame) ; (2) detection d'un NOUVEAU CLIENT ZeDMD (IP + port source) : l'ecran est efface quand un nouveau client prend la main (VPX apres ES...), la copie restauree au boot n'est gardee que pour le client qui l'a produite ; (3) le message de la page web ne suspend plus le flux d'ES que 15 s. FW_VERSION_NUM 256 -> 257. Test.
//
// v256 - 2026-10-11 - safe-modify - Mode natif : derniere image sauvegardee seulement quand elle est stable (vpinball_dmd.h v17). FW_VERSION_NUM 255 -> 256. Test.
//
// v255 - 2026-10-11 - safe-modify - Le DMD ne passe plus en mode config sur une requete speculative du navigateur (prefetch / prerender) : attend la vraie demande de la page (web_config.h v78). FW_VERSION_NUM 254 -> 255. Test.
//
// v254 - 2026-10-11 - safe-modify - Page Wi-Fi : IP statique pre-remplie par la detection, case decochee si incomplete, enregistrement refuse (web_config.h v77). FW_VERSION_NUM 253 -> 254. Test.
//
// v253 - 2026-10-11 - safe-modify - Mode natif : les messages de la page web (config + IP, enregistrement) s'affichent de nouveau, l'image d'ES est redessinee a la reprise (vpinball_dmd.h v16 ; remplace le « ne rien afficher » de la v251). FW_VERSION_NUM 252 -> 253. Test.
//
// v252 - 2026-10-11 - safe-modify - ESSAI mode natif : derniere image conservee sur la SD et reaffichee au boot (vpinball_dmd.h v15, /native_last.raw565). A reverter si le test est mauvais. FW_VERSION_NUM 251 -> 252.
//
// v251 - 2026-10-11 - safe-modify - Mode natif, retour test : (1) webDmdPause() ne fait plus rien en mode natif (ni « http://ip » dessine sur le flux d'EmulationStation, ni MODE_CONFIG) ; (2) webDmdResume() en mode natif = no-op propre (pas de playlist, pas de resync UDP ni d'ecran d'attente) : le bouton « Reprendre DMD » de la page Wi-Fi ne relance plus rien ; (3) BUG REEL du boot : la playlist (cache 597 GIF, ecran « playlist » 1,3 s, ouverture d'un GIF) demarrait en mode natif parce que force_config_boot=0, lu APRES recalbox_native_mode=1 dans config.ini, remettait g_skipPlaylistForConfig a faux (lecture precoce ET loadConfig) -> corrige + garantie apres la lecture. FW_VERSION_NUM 250 -> 251. Test.
//
// v250 - 2026-10-11 - safe-modify - Page web : un seul jeu de boutons Enregistrer, « Demarrage silencieux » non grise en mode natif (web_config.h v76). FW_VERSION_NUM 249 -> 250. Test.
//
// v249 - 2026-10-11 - safe-modify - Mode natif : le message FEATURES envoye a la Recalbox annonce vpinball_dmd=0 et ra_window=0 tant que le mode natif est actif (les valeurs enregistrees dans config.ini ne sont plus modifiees : la page web grise ces cases au lieu de les decocher). FW_VERSION_NUM 248 -> 249. Test.
//
// v248 - 2026-10-11 - safe-modify - FUSION de la branche dev/recalbox-native-mode (mode Recalbox NATIF + fenetre RetroAchievements) dans le firmware 2.47 : la Recalbox 11.0-patron-1 (RB1) pilote desormais un DMD / ZeDMD en Wi-Fi
//   (dmd.enabled, dmd.zedmd.wifi, libdmdutil 0.13.3 / libzedmd 0.10.1 constates sur RB1, « [DMD] Display connected »). Option web « Mode Recalbox natif » (recalbox_native_mode) : aucune fonction propre du DMD, ZeDMD-WiFi uniquement. Option « Alertes RA d'ES »
//   (feat_ra_window). Conflits resolus a la main : FW_VERSION_NUM 248, lecture early de recalbox_native_mode A COTE de force_ota_boot, consommation de force_vpinball_boot sauf en mode natif, message de boot « RECALBOX / Mode natif ». FW_VERSION_NUM 247 -> 248. NON TESTE SUR MATERIEL, NON FLASHE.
//
//
// v247 - 2026-10-05 - safe-modify - OPTION « LANGUE PRIORITAIRE (suivi du theme) » (demande utilisateur) : feat_lang_priority (config.ini, defaut 0 = comportement v246 : le DMD affiche ce que la Recalbox affiche).
//   A 1 : quand le theme n'a PAS de variante pour la langue de la Recalbox, l'image par defaut TRADUITE (/systems/_defaults/<langue>/, index charge) passe avant les logos de region et de BASE du theme (comportement de la v245).
//   Le DMD peut alors differer de l'ecran de la Recalbox (theme sans variante de langue) ; la variante de langue du theme (l_<langue>) reste toujours prioritaire. Case ajoutee a la page web (section « Theme Recalbox »).
//   S'applique au prochain changement de systeme. FW_VERSION_NUM 246 -> 247. NON TESTE SUR MATERIEL, NON FLASHE.
//
// v246 - 2026-10-05 - safe-modify - DEMANDE UTILISATEUR (« je voudrais que le DMD et la Recalbox affichent la meme chose ») : la priorite de l'image par defaut traduite sur le logo du theme (v245, langDefaultWins) est SUPPRIMEE.
//   Ordre d'affichage d'un systeme qui a un logo dans le theme : variante de langue du theme (l_<langue>), puis variante de region, puis logo de BASE du theme -- c'est ce que la Recalbox affiche. L'image par defaut
//   /systems/_defaults/<langue>/<nom> ne sert plus que lorsque le theme n'a AUCUN logo pour ce systeme (drawPng() sur _defaults, inchange). Consequence : un theme sans variante de langue s'affiche en anglais sur le DMD
//   comme sur la Recalbox ; les variantes l_fr / l_es / l_en proposees aux auteurs de themes les feront apparaitre sur les deux. FW_VERSION_NUM 245 -> 246. NON TESTE SUR MATERIEL, NON FLASHE.
//
// v245 - 2026-10-04 - safe-modify - BUG REEL corrige (retour utilisateur : « langue ES mais les logos Favoris / Dernier joue du theme next n'etaient pas ceux en espagnol ») : pour un systeme virtuel ou un genre
//   (favorites, lastplayed, genre-*...), le logo du theme (variante de langue, puis region, puis BASE anglaise) passait AVANT l'image par defaut traduite /systems/_defaults/<langue>/<nom>.raw565 ; un theme
//   sans variante l_<langue> pour ce nom (ex. Midnight / next en espagnol : seul l_fr existe) affichait donc son logo anglais alors que la traduction existait sur la SD. Desormais, si la langue de la Recalbox
//   a une image par defaut traduite pour ce nom (index _defaults/<langue>/_index.bin charge) ET que le theme n'a pas de variante de langue pour lui, les logos de BASE et de REGION du theme sont ignores :
//   l'image traduite est affichee (les consoles n'ont pas de traduction, elles gardent le logo du theme). Variante l_<langue> du theme presente : inchangee (prioritaire). Sans index : comportement v244.
//   FW_VERSION_NUM 244 -> 245.
//
// v244 (suite, 2026-10-04) -- OTA : le panneau est LIBERE (otaReleaseDisplay) avant la poignee de main TLS (+43 Ko de DRAM : sans cela le TLS manquait de memoire) ; resultat conserve en memoire RTC et affiche par
//   otaShowPendingResult() au demarrage suivant ; showMessage() sans effet si display==nullptr ; ota_last='en-cours' non termine (coupure) -> 'echec:interrompu' au demarrage normal.
//
// v244 - 2026-10-04 - safe-modify - MISE A JOUR OTA DEPUIS GITHUB (branche dev/ota-github, plan valide par l'utilisateur) : (1) Bluetooth classique RETIRE (662 Ko, inutile : SerialBT n'etait qu'un begin(nom)) ->
//   firmware 1,42 Mo ; (2) schema de partitions min_spiffs (2 emplacements OTA de 1,875 Mo) dans compile.ps1 / build_release.ps1 -> MIGRATION UNIQUE PAR USB (Web Installer) pour les DMD existants ;
//   (3) ota_update.h : POST /ota/start -> config.ini force_ota_boot -> redemarrage en MODE MISE A JOUR (setup() : WiFi + NTP + HTTPS GitHub, ni caches ni thème ni serveur web) -> manifeste
//   (version, app_sha256, app_size) puis app.bin ecrit dans l'emplacement inactif, SHA-256 verifie AVANT la bascule ; (4) retour arriere automatique (verifyRollbackLater + otaHealthTick, 60 s) ;
//   (5) GET /load expose ota_last (ok:<version> | a-jour | echec:<cause>). FW_VERSION_NUM 243 -> 244. NON TESTE SUR MATERIEL.
//
// v243 - 2026-10-04 - safe-modify - BUG REEL (retour utilisateur : « le DMD ne suit pas le theme » sur les systemes de GENRE, Recalbox stable 10.1.1) : ES nomme un systeme virtuel de genre « genre-<x> » (SystemId, donc notre
//   commande system) mais cherche son logo de THEME sous le dossier « auto-<x> » (SystemManager.cpp, CreateGenreSystem : SetDescriptorInformation(..., "auto-" + shortName)) ; c'est pourquoi Midnight (et les autres themes)
//   fournissent « auto-sports », pas « genre-sports ». Meme decalage pour lastplayed / allgames / ... (logo « auto-lastplayed »). Le firmware cherchait le nom brut -> logo absent -> image par defaut. Corrige : si le theme n'a
//   pas le logo sous le nom recu (aucun des 3 index : langue, region, base), on essaie « auto-<x> » (genre-<x> -> auto-<x>). Aucun nouveau logo a produire, aucun changement de paquet : seul le firmware change. FW_VERSION_NUM 242 -> 243.
// --- Entrees de la branche dev/recalbox-native-mode (numerotees v243 / v244 sur cette branche ; integrees ici dans la v248) ---
//
// v244 - 2026-10-04 - safe-modify - PROTOTYPE « FENETRE RETROACHIEVEMENTS » (branche dev/recalbox-native-mode ; objectif utilisateur : afficher les messages RA rendus par ES via libdmdutil/ZeDMD en mode NORMAL,
//   pas seulement en mode natif exclusif -- voir DECISIONS.md) : option feat_ra_window (config.ini, case de la page d'accueil, redemarrage requis) ; commande UDP « CMD=ra_window ARG=<ms> » (500-15000, defaut 8000) traitee
//   a la reception ; FEATURES + ra_window=0|1 ; /handshake et ecoute UDP 3333 actifs si l'option est cochee (vpinball_dmd.h v14). NON TESTE SUR MATERIEL. FW_VERSION_NUM 243 -> 244.
//
// v243 - 2026-10-04 - safe-modify - MODE RECALBOX NATIF (branche dev/recalbox-native-mode ; ce texte etait la v233 puis la v239 avant la fusion de master v242) (option du menu web, config.ini recalbox_native_mode) : le DMD n'execute AUCUNE de ses fonctions propres (playlist, hi-scores, infos, RA, horloge, commandes scripts) et devient un afficheur ZeDMD-WiFi pilote uniquement par la Recalbox (ES + libdmdutil). Reutilise le boot cible vpinball (g_bootForVpinball, saut playlist) rendu PERMANENT : mode Pinball actif des la connexion WiFi, sans sortie sur silence (vpinball_dmd.h v12). Web config + WiFi + mise a jour restent actifs. Redemarrage requis apres changement. Splash : la 2e ligne affiche "ZeDMD compatible" au lieu de "RawEdition vX.YY" (retour utilisateur) ; la version reste dans la ligne serie [BOOT]. Mode natif : initNTP() SAUTE (ecran "SYNC NTP... UTC+x" bloquant jusqu'a 10 s inutile -- l'horloge est desactivee dans ce mode) -> le DMD passe directement a l'ecran du mode natif.
//   FW_VERSION_NUM 242 -> 243.
//
// v242 - 2026-10-04 - safe-modify - VERSION DES SCRIPTS RECALBOX connue du DMD : nouvelle commande UDP « CMD=scriptver ARG=<numero> » (annoncee par dmd_udp_resync v11 a chaque hello), traitee a la reception comme
//   theme/themeopt ; exposee dans GET /load (scripts_bundle, rb_age = secondes depuis le 1er paquet de la Recalbox). La page d'accueil (web_config.h v70) la compare au numero publie dans manifest.json
//   et invite a lancer la boite a outils PC puis un Mode 9. FW_VERSION_NUM 241 -> 242.
//
// v241 - 2026-10-04 - safe-modify - BUG REEL (retour utilisateur : « quand je fais Reprendre DMD et que je ferme le navigateur, le DMD passe sur un ecran vide ; il faut renvoyer une commande de
//   navigation pour qu'il affiche le logo ») : la page Horloge envoie « theme=stop » (sendBeacon pagehide/beforeunload) a CHAQUE fermeture de la page, y compris APRES « Reprendre DMD ».
//   Le gestionnaire CMD_CLOCK_PREVIEW « stop » (v73) forcait alors TOUJOURS MODE_CONFIG + redessin de l'ecran de pause, en supposant le mode config encore actif (g_sdOpInProgress vrai) --
//   faux apres la reprise : le DMD retombait sur l'ecran de config vide jusqu'a la commande suivante. Corrige : « stop » ne force l'ecran de config que si g_sdOpInProgress (mode config reellement
//   actif) ; sinon no-op, SAUF si un apercu horloge etait a l'ecran (g_clockPreviewShown, lance apres la reprise) : alors webDmdResume() rend l'ecran a la Recalbox (l'horloge ne reste pas figee).
//   Passer de l'onglet Horloge (apercu actif) a un autre onglet, mode config actif : inchange (ecran de config). FW_VERSION_NUM 240 -> 241.
//
// v240 - 2026-10-04 - safe-modify - WEB CONFIG (web_config.h v69) : brouillon partage entre toutes les pages + un seul Enregistrer pour l'ensemble + alerte a la sortie (retour utilisateur :
//   la case Pinball cochee sur l'accueil etait perdue si l'on enregistrait depuis une autre page). Aucun changement de comportement cote firmware. FW_VERSION_NUM 239 -> 240.
//
// v239 - 2026-10-04 - safe-modify - DERNIER THEME / LANGUE / REGION MEMORISES (retour utilisateur : apres une extinction complete, le DMD (pret en ~30 s) affichait les logos par
//   defaut pendant ~1 min, le temps que la Recalbox demarre ses scripts, car il ne connaissait rien). Les valeurs recues (CMD=theme, CMD=themeopt) sont ecrites dans config.ini
//   (theme_last, lang_last, region_last -- UNIQUEMENT quand elles changent, donc tres rarement) et REAPPLIQUEES des loadConfig() au demarrage (themeApplyWanted() +
//   defaultsLangSelect()) ; la Recalbox les corrige ensuite si elles ont change. Ecrites aussi par la reecriture complete de config.ini de la page web (web_config.h v70), sinon
//   perdues a la 1re sauvegarde web. FW_VERSION_NUM 238 -> 239.
//   + RAFRAICHISSEMENT IMMEDIAT (retour utilisateur : theme change dans ES, le DMD gardait les logos de l'ancien theme) : quand la selection theme|langue|region CHANGE
//   alors que le DMD affiche un logo de SYSTEME (currentPngPath sous /systems/_defaults/), ce logo est redessine aussitot (meme mecanisme que CMD=system :
//   g_pendingSystem sur lastSysName). Avant, il fallait changer de systeme pour voir le nouveau theme / la nouvelle langue / la nouvelle region.
//
// v238 - 2026-10-03 - safe-modify - LANGUE ET REGION A LA VOLEE pour les logos : nouvelle commande UDP "CMD=themeopt ARG=<langue>,<region>" (ex. "fr,eu", envoyee par
//   dmd_udp_resync.py v8 depuis system.language et emulationstation.theme.region de la Recalbox). (1) THEMES : en plus des logos de base (US / anglais), la SD porte des
//   sous-dossiers <theme>/l_<langue>/ et <theme>/r_<region>/ (seulement les logos qui different, chacun avec son _index.bin). Ordre de recherche d'un logo : langue, region,
//   base (meme priorite que le paquet). (2) IMAGES PAR DEFAUT : /systems/_defaults/<langue>/ (fr, es) cherche en premier pour tout /systems/_defaults/<nom>.raw565 (hook central
//   dans drawRaw565(), index _index.bin du sous-dossier pour ne pas ouvrir un fichier absent). Plus aucune reinstallation pour changer de langue ou de region dans la Recalbox ;
//   sans themeopt (ancien script) ou sans sous-dossiers : comportement v237 inchange. FW_VERSION_NUM 237 -> 238.
//
// v237 - 2026-10-03 - safe-modify - CONFIG WEB (web_config.h v67) : la page d'accueil affiche la version du firmware (champ fw_version de GET /load, lu dans le marqueur
//   FW_VERSION_MARKER) et un avis "Nouvelle version disponible" quand le manifeste du Web Installer annonce une version plus recente (verification faite par le NAVIGATEUR,
//   le DMD n'a besoin d'aucun acces Internet). FW_VERSION_NUM 236 -> 237.
//
// v236 - 2026-10-03 - safe-modify - MARQUEUR DE VERSION LISIBLE DANS LE BINAIRE : chaine constante "RBDMD_FWVER=2.36;" (generee a la compilation a partir de
//   FW_VERSION_NUM, donc jamais desynchronisee) placee en flash (0 octet de RAM). Un workflow GitHub (sync-installer-version.yml) la lit dans
//   binaries/RecalBoxDMD_merged.bin a chaque publication et met a jour la version du manifeste du Web Installer (page d'installation + page d'accueil).
//   Aucun changement de comportement. FW_VERSION_NUM 235 -> 236.
//
// v235 - 2026-10-03 - safe-modify - INDEX DES LOGOS DE THEME : seuil de chargement realiste. Constat (DMD1, v234) : a chaque CHANGEMENT de theme pendant une
//   animation, l'index (_index.bin, 1,4 a 2,2 Ko) n'etait pas charge ("index illisible -> recherche directe") parce que le seuil exigeait
//   ESP.getMaxAllocHeap() > taille + 8192 (~10 Ko) alors que le plus grand bloc libre est ~4,6 Ko pendant un GIF. Au demarrage (tas libre) il se chargeait.
//   Fix 1/2 : seuil ramene a taille + 2048 (allocation ponctuelle, froide, a chaque changement de theme seulement). Diagnostic ajoute a la ligne
//   [THEME] : tas libre et plus grand bloc avant/apres l'allocation (pour verifier l'effet sur le tas). Fix 2/2 (cache des logos absents) : version suivante.
//   FW_VERSION_NUM 234 -> 235.
//
// v234 - 2026-10-03 - safe-modify - OPTION "SUIVI DU THEME RECALBOX" (demande utilisateur) : feat_theme_follow (defaut 1 = comportement v233).
//   1 = quand la Recalbox annonce son theme (CMD=theme), le DMD affiche les logos systeme de ce theme presents sur la SD ;
//   0 = le theme est ignore, logos par defaut uniquement. Le theme annonce par la Recalbox est TOUJOURS memorise (g_themeWanted) :
//   recocher l'option l'applique aussitot (themeApplyWanted()), sans attendre un nouvel envoi par le script. Persiste dans config.ini,
//   exposee par GET /load et reglable dans la page web "Affichage" (web_config.h v66, nouvelle section "Theme Recalbox").
//   N'est PAS ajoutee au message FEATURES (la decision est prise cote firmware). FW_VERSION_NUM 233 -> 234.
//
// v233 - 2026-10-02 - safe-modify - LOGOS DE THEME RECALBOX : commande UDP "CMD=theme ARG=<dossier du theme>" (ARG vide = desactive, caracteres [A-Za-z0-9._-] seulement, 31 max). Quand un theme est defini, le logo d'un systeme est d'abord cherche dans /systems/_defaults/_themes/<theme>/<sys>.raw565 (8192 o, genere par le toolkit a partir des logos du theme) ; absent -> logo par defaut /systems/_defaults/<sys>.raw565 (comportement inchange). Aucun buffer ajoute (1 String <=31 car.). Journal serie [THEME] <chemin> OK|absent a chaque recherche. VITESSE (mesure DMD1 : logo absent d'un dossier de 488 fichiers = 1055 ms, la SD FAT relisant tout le dossier, 2 fois) : (1) drawRaw565() n'ouvre plus 2 fois le MEME chemin quand alphaSubdirPath() le renvoie inchange (_defaults) ; (2) INDEX optionnel _themes/<theme>/_index.bin (hash FNV-1a 32 bits tries des noms, genere par l'outil PC) charge une fois au changement de theme -> un logo absent de l'index n'ouvre aucun fichier (retour au niveau du logo par defaut, ~150 ms) ; (3) dossier de theme absent de la SD -> theme ignore (log). Sans index : ancien comportement. FW_VERSION_NUM 232 -> 233.
// v232 - 2026-09-27 - safe-modify - BUG REEL (crash remonte par un utilisateur, reboot en boucle des le demarrage,
//   firmware v231 identifie par le SHA ELF 4217fe95a) : "task_wdt: IDLE0 (CPU 0) ... CPU 0: loopTask ... Aborting"
//   pendant rebuildPlaylistCache() au boot. Avec LoopCore=0 (compile.ps1), loopTask tourne sur le coeur 0 et le
//   delay(0) des boucles de lecture de playlist (vTaskDelay(0)) ne rend JAMAIS la main a la tache IDLE0 surveillee par
//   le watchdog : une playlist tres longue (calcul de signature deja 1,2 s chez lui) depasse le delai du watchdog.
//   La signature n'etant ecrite qu'APRES la reconstruction (et le cache supprime AVANT), chaque boot recommence -> boucle
//   infinie. Fix : feedIdleDuringBootLoop() -- delay(1) toutes les 100 ms (sinon delay(0) comme avant) dans les 3
//   boucles SD du demarrage (computeFileHash, rebuildPlaylistCache, buildOffsetIndex). Ici la boucle PROGRESSE : le
//   watchdog se declenchait a tort (different du cas WebServer de DECISIONS.md ou un delay() masquait un vrai blocage).
//
// v231 - 2026-09-20 - safe-modify - Le titre du DMD (splash) affiche la VRAIE version du firmware, derivee de FW_VERSION_NUM
//   (231 -> "RawEdition v2.31") au lieu de la marque figee "RawEdition v2.0" ; ligne [BOOT] firmware ... sur le port serie.
//   FW_VERSION_NUM est a mettre a jour a chaque version, avec l'en-tete (voir sa declaration).
//
// v230 - 2026-09-20 - safe-modify - Message FEATURES : + vpinball_dmd=0|1 (option Mode Pinball du DMD, ajoutee EN FIN de
//   message : les scripts Recalbox exigent seulement les 11 cles historiques). Sert de commutateur au script Recalbox
//   dmd_vpx_config[start,endgame].sh, qui n'ecrit dans les fichiers de config de VPX QUE si cette option est cochee.
//   Textes de l'option (web_config.h) : avertissement que l'activer fait modifier ces fichiers.
//
// v229 - 2026-09-20 - safe-modify - BUG REEL (mode Pinball, tables colorisees) : les messages ZeDMD coupes entre 2 datagrammes UDP (1400 o) etaient jetes (message tronque + suite ignoree) -> fonds en surimpression, textes absents. vpinball_dmd.h v11 : reassemblage. Trouve par capture des paquets cote Recalbox + decodage sur PC (28 messages perdus sur 1850 en 148 s, tous retrouves apres reassemblage).
//
// v228 - 2026-09-20 - safe-modify - vpinball_dmd.h v10 : stats etendues (rendus/effacements/zones videes/format RGB) -- diagnostic fonds colorises. Aucun changement de comportement.
//
// v227 - 2026-09-20 - safe-modify - vpinball_dmd.h v9 : ligne [VPINBALL] stats toutes les 5 s en mode Pinball (diagnostic d'un affichage glitche/lent/surimprime, table Diner). Aucun changement de comportement.
//
// v226 - 2026-09-20 - safe-modify - BUG REEL (retour utilisateur) : DMD allume
//   avant la Recalbox -> hi-score/description/RA jamais affiches ; un reboot du
//   DMD corrige. Les reglages FEATURES n'etaient envoyes qu'au boot/WiFi/
//   sauvegarde web ; perdus si la Recalbox n'ecoutait pas encore, alors que
//   /tmp/dmd_features_cache y disparait a chaque boot. Desormais renvoyes au
//   1er PONG apres le boot et apres tout cycle de ping rate (voir
//   g_resendFeaturesOnNextPong).
//
// v225 - 2026-09-20 - safe-modify - vpinball_dmd.h v8 : log (une fois par valeur) des commandes ZeDMD non gerees -- exploration tables score seul.
//   Aucun changement de comportement.
//
// v224 - 2026-09-20 - safe-modify - BUG REEL : l'ecran "RecalBox connectee"
//   s'affichait encore alors que la Recalbox etait eteinte (puis remplace par
//   "hors ligne") -- le fix v210 (ecran seulement sur un vrai PONG) ne couvrait
//   que la reconnexion WiFi ; webDmdResume() (Reprendre DMD, Enregistrer de la
//   page d'accueil web, sortie du mode Pinball) postait toujours l'ecran sans
//   preuve. Voir le commentaire dans webDmdResume().
//
// v223 - 2026-09-20 - safe-modify - web_config.h : bouton "Accueil" (premier
//   element du bandeau .topnav) sur les 5 pages de configuration (Affichage,
//   Playlist, Wi-Fi & BT, Horloge, Medias) -- retour a la page d'accueil "/"
//   sans repasser par le bouton retour du navigateur. Nouvelle cle i18n
//   nav_home (FR/EN/ES) dans le dictionnaire de chaque page. La page AP
//   (portail de premiere configuration WiFi) n'a pas de bandeau : inchangee.
//
// v222 - 2026-09-20 - safe-modify - web_config.h : bulle "?" et commentaire de
//   l'option "Mode Pinball (VPX)" (FR/EN/ES) mis a jour -- ils annoncaient
//   encore 2 redemarrages du DMD (lancement de table + retour), faux depuis le
//   mode en place (v217) : plus aucun reboot au lancement d'une table, sortie
//   a la fin de partie ou apres 5 s sans image. Seule l'activation de
//   l'option demande un redemarrage (setupVpinballDmd() ne tourne qu'au boot).
//   Texte uniquement, aucun changement de comportement.
//
// v221 - 2026-09-20 - safe-modify - Fusion master -> dev/vpinball-integration (aucun changement de comportement : reprend v211 de master
//   -- renommage d'etiquette SD, deja reactive ici depuis v215 -- et l'IP dynamique des scripts). Les v212 a v220 de cette branche (memoire,
//   mode Pinball en place, inflateur minimal, sortie immediate, log d'echec des masks _defaults) sont inchangees.
//
// v218 - 2026-09-19 - safe-modify - Mode Pinball (sans reboot, voir
//   vpinball_dmd.h v4) : retour utilisateur en test reel avec Batman -- le
//   logo "RecalBox connectee" s'affichait en alternance avec la table
//   (CMD_WAITING_MQTT / alertes "non connectee" postees pendant la partie,
//   la Recalbox chargee par VPX repondant tard aux PING). Toute commande en
//   attente non administrative est desormais abandonnee tant que le mode est
//   actif, et showRecalboxDisconnectedAlert()/showNoWifiRecalboxAlert() ne
//   dessinent plus. (v216 : sonde memoire + tableaux 300->160, v217 :
//   inflateur minimal + mode Pinball en place, voir leurs commits.)
//
// v215 - 2026-09-19 - safe-modify - Option "Mode Pinball (VPX)" ajoutee a la
//   page web "Affichage" (web_config.h) : case a cocher feat_vpinball_dmd
//   (jusqu'ici modifiable seulement en editant config.ini a la main), avec
//   sa bulle "?" FR/EN/ES qui precise que ce mode IMPLIQUE 2 REDEMARRAGES
//   RAPIDES du DMD -- un au lancement d'une table (bascule en mode vpinball,
//   reboot cible pour liberer assez de heap pour le decompresseur zlib) et
//   un 2e au retour au fonctionnement normal (5 s sans image). GET /load
//   expose desormais aussi feat_vpinball_dmd (jusqu'ici absent : la sauvegarde
//   l'ecrivait mais la page ne pouvait pas relire la valeur). Effet au
//   prochain redemarrage (setupVpinballDmd() ne s'execute qu'au boot).
//   Nouvelle section "Veille Recalbox" (meme page) : 2 reglages
//   feat_demo_follow / feat_clip_follow (defaut 1 = comportement historique :
//   le DMD suit le logo du jeu affiche pendant la veille "demo de jeux" /
//   "clips video de jeux" ; 0 = playlist simple comme pendant les autres
//   veilles, bouncing etc.). Persistes dans config.ini, exposes par GET /load,
//   diffuses aux scripts Recalbox dans le message FEATURES (demo_follow=/
//   clip_follow=, ajoutes APRES dwell_seconds) ; la decision est prise cote
//   scripts (marquee.sh v53, dmd_score.sh v53).
//   Ajoute aussi la reactivation du renommage d'etiquette SD (voir master
//   v211, meme correctif -- carte SD defectueuse a l'origine du diagnostic
//   v207, pas le firmware).
// v211 - 2026-09-19 - safe-modify - Retour utilisateur : le renommage de
//   l'etiquette de volume SD ("RecalBoxDMD") n'avait jamais ete reactive
//   apres le diagnostic v205-v208 (13/09) sur la boucle AP. A l'epoque,
//   f_setlabel() echouait (FR_DISK_ERR) sur l'unite testee et avait ete
//   desactive par prudence, le temps de confirmer si cet echec invalidait
//   le montage FatFs et causait la boucle AP -- root cause reelle trouvee
//   depuis (v208, bug distinct dans writeConfigFlags()), mais le
//   renommage d'etiquette n'avait jamais ete remis en service. Confirme
//   par l'utilisateur : le FR_DISK_ERR de l'epoque venait d'une carte SD
//   defectueuse, pas du firmware -- reactive (voir son commentaire dans
//   setup(), juste apres SD.begin()). Fonctionnalite cosmetique
//   (etiquette de volume), non bloquante en cas d'echec.
//
// v210 - 2026-09-14 - safe-modify - BUG REEL corrige (retour utilisateur en
//   direct : "RecalBox connecte" affiche alors que RB1 est eteinte).
//   L'ecran "RecalBox connectee" (CMD_WAITING_MQTT, v176) se posait des que
//   le WiFi se (re)connectait, en reaction au simple ENVOI de
//   sendUdpHello() -- fire-and-forget UDP, "reussit" meme si RB1 n'ecoute
//   pas, aucune confirmation reelle de joignabilite. Fix : nouveau drapeau
//   g_pendingConnectedScreenOnPong, pose au moment du hello (au lieu de
//   poster CMD_WAITING_MQTT directement), consomme uniquement quand un
//   vrai PONG arrive ensuite (handler PONG existant, deja utilise par
//   l'alerte "RecalBox non connectee") -- preuve reelle que RB1 a repondu.
//   Compile OK (2077733 octets flash). PAS ENCORE teste sur materiel reel
//   avec RB1 effectivement eteinte (nécessiterait de couper RB1 pour
//   verifier que l'ecran ne s'affiche plus -- pas fait ce soir).
//
// v209 - 2026-09-14 - safe-modify - Nettoyage : suppression du sous-systeme
//   MQTT entier, verifie mort en pratique (demande utilisateur explicite,
//   suite a une double confusion reelle -- moi-meme, 2 fois dans la meme
//   soiree -- sur "MQTT est-il encore actif ?" en plein diagnostic d'un
//   gel de DMD2). Chaine complete verifiee : la seule creation de
//   mqttTask() est gardee par `if(MQTT_ENABLED && ...)`, MQTT_ENABLED est
//   #define a false depuis v161 (bascule full UDP) -- donc mqttClient.
//   connect()/subscribe()/loop() ne s'executent JAMAIS. Supprime (~800
//   lignes, historique recuperable via git) : mqttTask() (#if 0, ~630
//   lignes), onMqttMessage() (#if 0, ~140 lignes, callback jamais
//   declenche puisque mqttClient.loop() ne tourne jamais), mqttSubscribeFast()
//   + socketWritableQuick() + g_fastSubMsgId (code exclusivement appele
//   par mqttTask(), supprime completement), heartbeatTask() +
//   g_heartbeatCounter (diagnostic dont le seul lecteur etait dans
//   mqttTask(), devenu sans utilite), le bloc de configuration mqttClient
//   dans setup() (setServer/setCallback/setBufferSize/setKeepAlive/
//   setSocketTimeout), et l'appel xTaskCreatePinnedToCore(mqttTask,...).
//   Conserve deliberement (risque/benefice defavorable a y toucher) :
//   les objets mqttClient/wifiClientMqtt, le #include PubSubClient.h, les
//   constantes MQTT_PORT/MQTT_CLIENT/MQTT_RETRY_MS/MQTT_ENABLED, et le
//   garde `if(mqttClient.connected())` dans broadcastFeatureStatus()
//   (toujours faux en pratique mais explicitement documente comme garde
//   de compatibilite si MQTT_ENABLED repassait un jour a true). Aucune
//   fonctionnalite perdue : tout le dispatch de commandes que contenait
//   onMqttMessage() est deja duplique et actif cote UDP (handleUdpCommand()).
//   Compile OK (2077665 octets flash, -3036 vs v208), flashe et verifie sur
//   DMD2 : boot propre, WiFi/NTP/playlist/GIF/web config tous normaux,
//   aucune regression observee.
//
// v208 - 2026-09-13 - safe-modify - BUG REEL corrige (trouve en analysant le
//   log du diagnostic v207) : writeConfigFlags() ecrivait quand meme si sa
//   propre lecture prealable de config.ini avait echoue (SD.open() en
//   lecture peut echouer independamment de l'ecriture -- observe reellement
//   sur cette session) -- le fichier resultant ne contenait alors QUE les
//   cles patchees par l'appel en cours, toutes les autres (playlist,
//   recalbox_ip, language, brightness, clock_*...) silencieusement perdues.
//   Contraire a une consigne explicite de l'utilisateur (preserver
//   l'existant, ne jamais effacer). Fix : abandonne l'ecriture si la lecture
//   a echoue (retourne sans rien ecrire) -- le mecanisme de verification/
//   retry deja en place cote appelant (handleWebConfigSaveAP()) rappelle
//   cette fonction, une carte SD qui repond a nouveau quelques ms plus tard
//   (observe aussi reellement dans ce meme log -- acces intermittents, pas
//   un echec permanent) aboutit alors normalement SANS avoir detruit le
//   fichier entretemps.
//
// v207 - 2026-09-13 - safe-modify - DIAGNOSTIC (pas un correctif definitif).
//   3 cycles d'alimentation propres consecutifs (carte SD jamais retiree,
//   capture serie a chaque fois) reproduisent IDENTIQUEMENT le bug : boot OK
//   -> "[SD] Echec renommage etiquette (code FatFs 1)" systematique juste
//   apres SD.begin() -> plus tard, SD.open() (lecture ET ecriture) echoue
//   INSTANTANEMENT (quelques ms, pas les ~5s d'une carte reellement absente)
//   des que handleWebConfigSaveAP() tente d'ecrire config.ini. f_setlabel()
//   (Partie C, plan cache_master_gifs, API FatFs brute sur "0:") est le seul
//   point du boot qui ECRIT sur le volume avant que le bug ne se manifeste
//   -- hypothese : son echec disque (FR_DISK_ERR, pas juste "carte protegee"
//   comme suppose a l'origine) invalide le montage FatFs pour le reste de la
//   session. Desactive temporairement (voir son commentaire, juste apres
//   SD.begin()) + log ajoute sur la lecture config.ini au boot -- objectif :
//   confirmer si le bug AP disparait sans ce bloc.
//
// v206 - 2026-09-13 - safe-modify - Suite de v205 : le fix v205 (batching +
//   verification/retry) n'a PAS resolu le probleme -- confirme par capture
//   serie EN DIRECT cette fois (COM4, USB branche) : "[WEB] AP save:
//   ecriture config.ini (SSID=...)" puis 2 essais "verification echouee"
//   espaces d'environ 5s CHACUN, puis "ECHEC verification apres 2 essais ->
//   reboot quand meme", puis au reboot suivant "[WIFI] No SSID -> AP mode"
//   -- confirme formellement ce que l'utilisateur avait deja constate en
//   relisant le fichier : l'ecriture echoue reellement, ce n'est pas un
//   probleme de connexion WiFi en aval ni un artefact d'horodatage SD (SD
//   sans callback date/heure, timestamp toujours fixe -- sans rapport).
//   Le delai d'environ 5s par essai rate est anormal pour une simple
//   ouverture SD (suggere un timeout/retry interne plutot qu'un echec
//   immediat) mais writeConfigFlags() n'avait AUCUN log distinguant
//   lecture/ecriture/duree de chaque etape -- impossible de savoir laquelle
//   des 2 SD.open() echoue. Ajoute une instrumentation minimale (Serial,
//   voir writeConfigFlags()) : succes/echec de chaque open(), octets lus/
//   ecrits, duree de chaque etape -- PAS encore un correctif, juste la
//   visibilite manquante pour en trouver un. Prochaine capture serie en AP
//   mode doit reveler exactement ou ca coince.
//
// v205 - 2026-09-13 - safe-modify - BUG RAPPORTE : apres avoir configure le
//   WiFi depuis l'AP de premier demarrage (192.168.4.1) et redemarre, le
//   DMD rebouclait sur l'AP au lieu de rejoindre le reseau -- config.ini
//   relu par l'utilisateur ne contenait aucune cle wifi_* (fichier
//   identique a celui cree par le PC Toolkit, jamais touche). Cause exacte
//   non confirmee formellement (unite deja installee sur la borne, plus
//   d'acces serie) ; 2 correctifs distincts appliques :
//   (1) handleWebConfigSaveAP() (web_config.h) enchainait 5 appels
//   writeConfigFlag() (10 SD.open()) pour ecrire wifi_enabled/wifi_ssid/
//   wifi_password/wifi_static_enabled/wifi_static_ip -- exposition elevee
//   au crash SD.open()/allocation heap deja documente ailleurs (v201/v202,
//   openGifImpl()). Nouvelle fonction writeConfigFlags() (patch groupe,
//   1 lecture + 1 ecriture au lieu de 5+5) + verification par relecture
//   avant de rebooter, avec un 2e essai si l'ecriture n'a visiblement pas
//   pris.
//   (2) Bug distinct trouve en chemin (non confirme comme la cause de CET
//   incident precis, mot de passe de l'utilisateur sans # ni ; -- mais
//   reel et corrige) : loadConfig() tronquait toute valeur au premier '#'
//   ou ';' rencontre, y compris pour wifi_ssid/wifi_password -- un mot de
//   passe contenant l'un de ces caracteres etait silencieusement tronque
//   a la relecture, causant un WiFi.begin() avec un mauvais mot de passe.
//   Ces 2 cles sont desormais exclues de cette troncature (donnees
//   utilisateur opaques, pas un commentaire de config).
//
// v204 - 2026-09-13 - safe-modify - RENOMMAGE de marque suite a la fusion
//   dev/dmd-udp-transport -> master (bascule transport MQTT -> UDP) :
//   RETRO_VERSION passe de "Raw565 Ed. v13UDP" a "RawEdition v2.0" (splash
//   boot, centrage recalcule : 15 x 6 = 90px -> x=19). "Raw565" reste par
//   ailleurs le nom technique du format pixel interne (drawRaw565(),
//   gifToRaw565PackPath(), etc.) -- inchange, seul le nom de PRODUIT/marque
//   est renomme. Version numerotee "v2.0" pour marquer publiquement le
//   changement de transport (le compteur safe-modify interne, lui, continue
//   sa propre numerotation en continu depuis v1).
//
// v203 - 2026-09-12 - safe-modify - BUG REEL corrige (retour utilisateur en
//   direct : "reprendre DMD -> playlist au lieu de l'etat actuel de RB1").
//   webDmdResume() ("Reprendre DMD" cote page web) verifiait
//   mqttClient.connected() -- reliquat MQTT (v50, 03/08) jamais adapte au
//   passage UDP : ce client n'est JAMAIS connecte en UDP (MQTT_ENABLED=
//   false), la condition etait donc impossible a satisfaire depuis la
//   bascule transport -- resumePlaylist() etait systematiquement appele en
//   aveugle, ignorant l'etat reel de RB1. Fix : meme mecanisme que la
//   (re)connexion WiFi -- sendUdpHello() demande un resync complet a RB1
//   (jeu/demo/gameclip/navigation, dmd_udp_resync.py deja a jour pour tous
//   ces cas) au lieu de forcer la playlist. Voir le commentaire complet au
//   point d'usage (webDmdResume()).
//
// v202 - 2026-09-12 - safe-modify - REDUCTION du nombre d'appels SD.open()
//   par changement de jeu (retour utilisateur, option 3 de la prevention du
//   crash SD.open()/make_shared<VFSFileImpl> -- voir le commentaire complet
//   pres de g_sdSubdirPreference/openWithSubdirPreference()). openGifImpl()
//   tentait TOUJOURS sous-dossier alphabetique PUIS repli plat, dans cet
//   ordre fixe, pour CHACUN des 3 fichiers (probe .gif, .raw565pack, .meta)
//   -- jusqu'a 6 SD.open() par changement de jeu dans le pire cas. La
//   convention sous-dossier/plat est une caracteristique de LA CARTE SD
//   ENTIERE (alphaSubdirPath() ne depend que du nom de fichier, pas du
//   systeme) -- une fois determinee, elle reste valable pour tous les
//   fichiers suivants. Nouvelle fonction openWithSubdirPreference()
//   factorise les 3 sites d'appel identiques, memorise le dernier choix
//   gagnant (g_sdSubdirPreference) et le tente en premier -- reduit le
//   nombre moyen d'appels SD.open() par changement de jeu de ~6 a ~3 dans
//   le cas normal. N'AURAIT PAS empeche le crash reel observe sur
//   mame/zeropnt2 cette session (celui-ci a frappe sur l'ouverture
//   NECESSAIRE, pas une tentative de repli redondante) -- reduit
//   l'exposition globale sur la duree, pas une prevention ciblee.
//
// v201 - 2026-09-12 - safe-modify - PREVENTION partielle du crash SD.open()/
//   make_shared<VFSFileImpl> (retour utilisateur : "un moyen de prevenir ou
//   de rattraper ce type de crash ?", suite au crash reel sur mame/zeropnt2,
//   maxalloc=9204 sain juste avant -- suggere une COLLISION TRANSITOIRE avec
//   une allocation concurrente WiFi/lwIP plutot qu'un etat durable de heap
//   bas). openGif() retente desormais UNE FOIS (delay(3) entre les 2) si
//   openGifImpl() leve une exception catchable (std::bad_alloc) -- bonnes
//   chances d'esquiver la meme collision, l'allocation concurrente ayant eu
//   le temps de se liberer. Piste "garde base sur un ratio de fragmentation"
//   ETUDIEE PUIS ECARTEE : un pre-check calcule quelques ms avant ne peut
//   pas predire une collision qui n'a pas encore eu lieu (maxalloc etait
//   deja sain juste avant le crash reel observe) -- ajouter ce garde
//   aurait ete un faux sentiment de securite, pas une vraie prevention.
//   SANS EFFET sur la variante non catchable (lock_init_generic() ->
//   abort() direct, jamais un retour normal a ce code) -- reste geree
//   uniquement par le reboot + la reprise deja en place (v199).
//   preloadBigramImpl() volontairement PAS modifiee (aucun crash observe
//   la ce soir, dispose deja d'un repli fonctionnel "SD directe").
//
// v200 - 2026-09-12 - safe-modify - SIMPLIFICATION suite a la chasse au bug
//   "gel de reception UDP" de cette session (retour utilisateur : "tous ces
//   ping/pong et rearm sont toujours necessaire ?") -- 2 changements :
//   (1) UDPREARM retire entierement (stop()+begin() du socket toutes les
//   30s, v10) : jamais confirme comme un vrai fix, AUCUN episode sur toute
//   la session (v195-v199, instrumentation complete) n'a montre une
//   reception reellement figee -- pire, la fenetre sans listener UDP que
//   cree stop()/begin() pourrait avoir contribue a des coupures plutot que
//   les resoudre. Voir le commentaire complet a son ancien emplacement.
//   (2) Alerte "RecalBox hors ligne" corrigee (retour utilisateur : "cette
//   alerte est fausse, le DMD n'est pas deconnecte") : declenchee avant
//   par UN SEUL ping dedie rate (evenement UDP normal, aucune garantie de
//   livraison) -- desormais exige 2 ratés CONSECUTIFS
//   (s_consecutivePingMissed) avant d'afficher quoi que ce soit, elimine
//   les faux positifs sur perte isolee sans perdre la detection d'une
//   vraie coupure prolongee. Voir DECISIONS.md pour le detail complet de
//   l'investigation.
//
// v199 - 2026-09-12 - safe-modify - BUG REEL corrige (retour utilisateur en
//   direct : "en cas de deconnexion le DMD revient en mode playlist mais
//   vu que RB1 est en demo il devrait afficher marquee du jeu... ca n'a
//   pas fonctionne sur la demo en cours, ca a fonctionne sur la demo
//   suivante") : la garde du resync automatique post-coupure (v189) ne
//   verifiait QUE currentMode==MODE_PLAYLIST -- or plusieurs jeux demo
//   consecutifs en cache-miss (CMD_GAME chemin FAST, "cached=?") retombent
//   sur /systems/_defaults/default.png (MODE_PNG, pas MODE_PLAYLIST).
//   Confirme sur materiel : currentMode reste bloque en PNG pendant la
//   coupure, le pong de reconnexion arrive dans cet etat, la garde
//   echoue, sendUdpHello() n'est jamais appele -- le DMD reste sur le
//   contenu perime jusqu'a ce qu'un TOUT NOUVEAU CMD=game arrive
//   naturellement (la demo suivante) et debloque tout par un autre
//   chemin. Fix : MODE_PNG et MODE_BLACK ajoutes a la garde (memes etats
//   de repli sans contenu reel que MODE_PLAYLIST) -- MODE_GIF/MODE_SCORE
//   volontairement PAS ajoutes (contenu deja reel affiche, resync y
//   serait redondant/intrusif). Voir le commentaire complet au point
//   d'usage (handler PONG).
//
// v198 - 2026-09-12 - safe-modify - CHASSE AU BUG "gel de reception UDP",
//   sonde active pendant un [UDPGAP] -- MESURE, aucun changement de
//   comportement. Constat en analysant les 42 premiers episodes captures
//   par v197 : environ la moitie se resolvent en <150ms apres detection
//   (tres probablement un faux positif -- rien n'avait besoin d'etre
//   envoye pendant exactement 15s, resolu des le premier ping/trafic
//   suivant), l'autre moitie montre un delai reel de 400ms a ~4.9s apres
//   detection -- mais SANS qu'aucune sonde ne soit tentee avant le
//   PROCHAIN cycle programme (15s alerte ou 30s UDPREARM) : on ne peut
//   donc pas distinguer "vraiment bloque tout ce temps" de "aucun trafic,
//   applicatif ou diagnostic, n'a eu l'occasion d'etre teste avant qu'un
//   paquet arrive par hasard". Ajoute g_lastGapProbeMs/g_udpGapProbeCount :
//   sonde DEDIEE (independante de g_lastPingSentMs, expres pour ne pas
//   perturber le rythme de detection de l'alerte "RecalBox non
//   connectee") envoyee toutes les ~1s UNIQUEMENT pendant qu'un [UDPGAP]
//   est en cours -- loggue dans la ligne "fin coupure" (champ probes=),
//   compte exact de sondes actives restees sans reponse avant la
//   resolution. Egalement confirme sur ces memes 42 episodes : sdMax/
//   frameMax (v197) restent triviaux (max ~230ms/35ms) meme sur les
//   episodes a delai reel (jusqu'a 4.9s) -- 3e generation d'instrumentation
//   (apres la somme v195/v196, puis le max v197) qui infirme l'hypothese
//   "notre code bloque loop()" ; la sonde active (ce commit) vise
//   maintenant a confirmer si la reception est reellement indisponible
//   pendant ces episodes, plutot que le temps qu'elle y reste indisponible.
//   PAS ENCORE VALIDE SUR MATERIEL au moment de ce commit.
//
// v197 - 2026-09-12 - safe-modify - CHASSE AU BUG "gel de reception UDP",
//   PISTE AFFINEE (suite a discussion sur l'ecart rawpack/GIF-decode) --
//   MESURE, aucun changement de comportement. Faille methodologique
//   identifiee dans v195/v196 : les 2 accumulateurs ne sont loggues qu'A
//   LA FIN de la coupure, sur une fenetre qui commence bien AVANT le gel
//   ET continue PENDANT tout le gel (15-50s) -- melange donc du temps
//   bloque CAUSAL (juste avant que la reception s'arrete) avec du temps
//   bloque simplement CONCOMITANT (le rendu qui continue alors que la
//   reception est deja gelee, sans lien de cause). Une somme peut aussi
//   diluer un seul appel tres long derriere plusieurs appels courts.
//   2 ajouts : (1) g_sdBlockedMaxMs/g_frameRenderMaxMs, le MAX d'un seul
//   appel (pas la somme) a cote de chaque accumulateur existant, meme
//   remise a zero (chaque paquet reellement vu) -- teste specifiquement
//   "un seul appel assez long a-t-il pu faire deborder la mailbox lwIP au
//   mauvais moment" plutot que le temps cumule total. (2) Log symetrique
//   au DEBUT de coupure (pas seulement a la fin) reprenant les 4 valeurs
//   SANS les remettre a zero -- cette ligne-la est la seule vraiment
//   causale (fenetre = dernier paquet -> instant ou le silence est
//   detecte), la ligne "fin coupure" reste utile mais melange desormais
//   explicitement fenetre causale + fenetre pendant le gel (differencier
//   les 2 par soustraction entre les 2 lignes d'un meme episode).
//   Rawpack (nav/jeu) vs GIF standard (playlist) : d'apres lecture directe
//   du code, rawpack fait 1 SEULE lecture bulk de 8192 octets/frame (gros
//   appel unique) alors que le decodage GIF LZW fait plusieurs PETITES
//   lectures entrecoupees de calcul CPU (plus d'appels, chacun plus
//   court) -- la somme peut etre proche mais le PROFIL differe, d'ou
//   l'interet du max par-appel plutot que la seule somme deja mesuree.
//   PAS ENCORE VALIDE SUR MATERIEL au moment de ce commit.
//
// v196 - 2026-09-12 - safe-modify - CHASSE AU BUG "gel de reception UDP",
//   PISTE AFFINEE -- MESURE, aucun changement de comportement. v195 a
//   REFUTE l'hypothese "ouverture de fichier" par mesure directe (max
//   339ms mesure face a des coupures de 15-20s, sans commune mesure).
//   Nouvelle cible trouvee en lisant un commentaire DEJA PRESENT dans ce
//   fichier depuis l'epoque MQTT (v128) : gifPlayFrameCompat() fait un
//   SD.read() a CHAQUE frame, en CONTINU pendant toute la duree de
//   N'IMPORTE QUELLE animation (playlist ou jeu) -- deja documente a
//   l'epoque comme "le point de contention le plus frequent... deadlock
//   mqttTask/LWIP". Contrairement a l'ouverture (evenement ponctuel), ce
//   rendu se produit en PERMANENCE des qu'un GIF est affiche (quasiment
//   tout le temps sur ce DMD) -- explique a la fois la frequence elevee
//   des coupures ET pourquoi le module isole (simple balayage de pixel,
//   pas de vrai decodage GIF) reste sain sous le meme trafic. Ajoute
//   g_frameRenderAccumMs, meme mesure/correlation que g_sdBlockedAccumMs
//   (v195) mais autour des 2 sites d'appel de gifPlayFrameCompat()
//   (MODE_PLAYLIST/MODE_GIF, les 2 seuls qui appellent cette fonction en
//   continu sans yield/poll UDP autour) -- loggue dans la meme ligne
//   [UDPGAP] fin coupure (champ frameRenderMs=), compteur separe de
//   sdBlockedMs pour ne pas melanger les 2 hypotheses dans la meme
//   donnee. PAS ENCORE VALIDE SUR MATERIEL au moment de ce commit.
//
// v195 - 2026-09-12 - safe-modify - CHASSE AU BUG "gel de reception UDP" --
//   MESURE, aucun changement de comportement. Contexte : bisection
//   decisive de la nuit -- sous trafic realiste soutenu, le module isole
//   (ecran HUB75 actif, ZERO acces SD) ne montre quasiment aucune
//   coupure UDP sur ~2h, alors que le DMD de prod (meme trafic exact) en
//   montre ~30 en 53 minutes. Hypothese de synthese : chaque changement
//   de jeu declenche jusqu'a 6 SD.open() sequentiels dans openGifImpl()
//   (potentiellement plusieurs dizaines de ms chacun), bloquant loop() --
//   si une rafale de paquets UDP arrive PENDANT ce blocage, la mailbox de
//   reception d'ESP-IDF (6 emplacements par defaut, jamais confirme
//   modifiable sur ce core) se remplit et lwIP jette silencieusement les
//   paquets suivants AVANT meme que notre code les voie -- indiscernable
//   d'un gel de reception classique. Coherent avec TOUTES les
//   observations cumulees cette nuit (localise a la reception, absent
//   sans acces SD, absent en trafic leger, present en trafic actif,
//   auto-resolu). Ajoute : g_sdBlockedAccumMs, mesure le temps reel passe
//   dans openGif()/preloadBigram() (wrappers de mesure autour de
//   openGifImpl()/preloadBigramImpl(), meme motif qu'openGif() deja
//   existant) depuis le dernier paquet UDP vu -- loggue directement dans
//   la ligne [UDPGAP] fin coupure (champ sdBlockedMs=) pour correler
//   directement duree du gel <-> temps reellement bloque sur SD juste
//   avant, sans travail d'analyse a posteriori. PAS ENCORE VALIDE SUR
//   MATERIEL au moment de ce commit.
//
// v194 - 2026-09-12 - safe-modify - MITIGATION EXPERIMENTALE pour le crash
//   recurrent abort()/bad_alloc de la famille openGifImpl()/preloadBigram()
//   (v98/v184/v187/v191, reproduit une 3e fois cette nuit AU SITE MEME
//   protege par v187 -- voir DECISIONS.md pour l'analyse complete). Piste
//   du seuil heap DEJA TENTEE ET REJETEE (commentaire v98 : maxalloc=4596
//   identique avant des dizaines d'ouvertures reussies -- pas un
//   predicteur fiable). Nouvelle piste, appuyee sur une recherche web
//   (issues ESP-IDF documentees) : le pilote WiFi alloue/libere des
//   buffers en permanence sur le MEME tas fragmente -- une collision
//   transitoire de quelques ms avec notre propre allocation SD est
//   plausible et coherente avec le timing observe (crash ~18ms apres un
//   hello+resync UDP). Ajoute delay(2) au tout debut de openGifImpl()
//   (protege TOUS les appelants -- CMD_GAME FAST/SLOW, playlist -- d'un
//   seul coup), pour laisser une eventuelle allocation WiFi transitoire
//   se liberer avant notre propre tentative. Cout quasi nul, HYPOTHESE
//   PAS CONFIRMEE -- a observer sur la duree si la frequence de ce crash
//   baisse reellement. PAS ENCORE VALIDE SUR MATERIEL au moment de ce
//   commit.
//
// v193 - 2026-09-11 - safe-modify - CAUSE RACINE TROUVEE ET CORRIGEE (a
//   valider sur duree) : le power-save WiFi mesure par v192 (juste flashe,
//   validation IMMEDIATE sur materiel en quelques minutes -- frequence
//   56,7% du temps oblige) confirme `[WIFIPS] mode=1` (WIFI_PS_MIN_MODEM)
//   EN PERMANENCE depuis la connexion, y compris pendant un [UDPGAP]
//   capture en direct. Lecture du code source WiFiGeneric.cpp du core
//   arduino-esp32 3.3.11 : `WiFi.setSleep(false)` est un NO-OP SILENCIEUX
//   tant que `WiFi.STA.started()==false` au moment de l'appel -- il se
//   contente de memoriser la valeur voulue dans une variable interne
//   (`_sleepEnabled`) JAMAIS relue ni appliquee au driver nulle part
//   ailleurs dans la lib, et renvoie `true` (faux succes, aucune erreur
//   visible). Exactement le cas de ce firmware : `WiFi.setSleep(false)`
//   pose dans `setup()` AVANT `WiFi.begin()` (STA pas encore demarree) --
//   toutes les autres reapplications du projet (maintainWiFi(), retry de
//   connexion) sont conditionnees a un evenement de RECONNEXION qui, pour
//   ce bug precis, ne se produit jamais (WiFi.status() reste WL_CONNECTED
//   en continu pendant les episodes de gel) -- donc jamais revisitees non
//   plus en pratique. Fix : bloc auto-correcteur ajoute dans la mesure
//   [WIFIPS] (v192, ~2s de cycle) -- appel DIRECT a `esp_wifi_set_ps
//   (WIFI_PS_NONE)` (contourne le wrapper Arduino defaillant) des que
//   l'etat mesure n'est pas deja WIFI_PS_NONE, reappuye tant que
//   necessaire. PAS ENCORE VALIDE SUR MATERIEL au moment de ce commit --
//   a observer si le taux de 56,7% de coupure chute reellement une fois
//   flashe (verification immediate possible, frequence tres elevee).
//
// v192 - 2026-09-11 - safe-modify - CHASSE AU BUG (etape 0 du plan) --
//   MESURE, aucun changement de comportement. Contexte : test de 2h avec
//   simulation d'activite continue a revele que le gel de reception UDP
//   est BEAUCOUP plus severe que suppose -- 110 episodes, moyenne 37s,
//   56,7% du temps total en coupure (voir DECISIONS.md pour le detail
//   complet). Piste jamais confirmee depuis v131 : le power-save WiFi
//   (WIFI_PS_MIN_MODEM, "station se reveille pour recevoir le beacon a
//   chaque periode DTIM") est deja activement combattu (WiFi.setSleep
//   (false) pose a plusieurs endroits) mais son etat REEL n'a jamais pu
//   etre observe depuis l'API Arduino seule. Ajoute : esp_wifi_get_ps()
//   (API ESP-IDF bas niveau, deja liee dans le core, aucun changement de
//   core necessaire) loggee (1) en continu dans une ligne DEDIEE
//   `[WIFIPS] mode=N` (SEPAREE de [LOOPDIAG]/[LOOPDIAG2] -- voir
//   commentaire v9 sur la corruption d'une ligne trop longue/trop
//   concatenee, ne pas repeter cette erreur) au meme rythme que
//   [LOOPDIAG2] ; (2) directement dans les lignes `[UDPGAP] debut coupure`
//   et `[UDPGAP] fin coupure` (champ `psmode=N`) pour une correlation
//   immediate sans avoir a chercher la ligne LOOPDIAG la plus proche.
//   0=WIFI_PS_NONE (sain), 1=WIFI_PS_MIN_MODEM (suspect), 2=
//   WIFI_PS_MAX_MODEM, -1=lecture echouee (WiFi pas encore pret).
//   Prochaine etape une fois flashe : observer si psmode passe a 1/2 juste
//   avant/pendant un episode -- si oui, piste confirmee, escalade vers
//   esp_wifi_set_ps(WIFI_PS_NONE) direct + reapplication en boucle dans
//   loop() ; si non (reste a 0 tout du long), piste ecartee, reoriente
//   vers la mailbox lwIP/le sketch minimal d'isolation. PAS ENCORE VALIDE
//   SUR MATERIEL au moment de ce commit.
//
// v191 - 2026-09-11 - safe-modify - BUG REEL corrige, crash reel survenu en
//   conditions reelles ("juste apres une deco et navigation pendant la
//   reprise immediate de connexion") : backtrace decode -> meme famille que
//   v184/v187 (fs::FS::open()/VFSImpl::open()/make_shared<VFSFileImpl>/
//   operator new -> std::bad_alloc non rattrapee -> abort()), cette fois
//   dans preloadBigram() (ligne de son 2e SD.open()), appelee direct depuis
//   le chemin FAST du dispatch CMD_GAME -- confirme par [UDPGAP] (v190) :
//   ~17.75s de coupure UDP juste avant, 2 commandes arrivees d'un coup a la
//   reprise (score puis game), la 2e declenchant le chargement d'une table
//   systeme jamais utilisee (gamecube) au moment le plus charge. Cause :
//   preloadBigram() n'avait NI le garde-fou heap absolu
//   (CMD_GAME_MIN_HEAP_FOR_FILE_OPEN) NI le try/catch que sa fonction soeur
//   loadBigramTable() (juste au-dessus dans le fichier) a deja depuis
//   longtemps -- seul un garde RELATIF (sliceSize > maxAlloc/2) existait,
//   insuffisant quand le heap est deja critique dans l'absolu (la petite
//   allocation fixe de make_shared<VFSFileImpl> peut echouer meme pour un
//   sliceSize minuscule). Fix : meme garde absolu + meme try/catch ajoutes
//   a preloadBigram(), alignes sur le pattern deja eprouve de
//   loadBigramTable() -- protege ses 3 sites d'appel (FAST + 2x SLOW) d'un
//   seul coup, aucun changement de comportement en heap sain. Ne couvre
//   toujours pas le chemin abort() direct non catchable (lock_init_generic(),
//   deja documente ailleurs) mais rattrape la variante bad_alloc vue ici.
//   PAS ENCORE VALIDE SUR MATERIEL au moment de ce commit.
//
// v190 - 2026-09-11 - safe-modify - BUG REEL DE LISIBILITE corrige (retour
//   utilisateur, apres un exemple concret analyse en direct : un ping
//   UDPREARM ET le ping dedie de l'alerte sont tous 2 restes sans reponse
//   ~15-17s chacun, udpSeen fige tout du long, MAIS le log affichait juste
//   "deconnexion en cours depuis ~30s" suivi 9ms plus tard d'un pong recu
//   -- lisible comme contradictoire alors que ca decrivait 2 evenements
//   distincts (l'ancien ping rate, et le nouveau ping tout juste envoye).
//   "je n'arrive pas a me rendre compte de la frequence et de la duree des
//   pertes de connexion" : le log v186/v188 ne mesurait qu'UN ping dedie
//   manque par cycle de 15s -- indiscernable d'un simple paquet UDP isole
//   perdu (banal, sans consequence) sans recouper manuellement udpSeen/
//   udpAgoMs, ce que l'utilisateur ne peut pas faire en lisant le serial
//   en direct. Remplace par un suivi d'EPISODE explicite (g_udpGapStartMs)
//   base sur g_lastUdpSeenMs (n'importe quel paquet recu, pong inclus, pas
//   seulement le ping dedie) : une ligne "[UDPGAP] debut coupure" des que
//   l'absence de TOUT trafic depasse 15s (verifiee a chaque loop(), pas
//   seulement au cycle 15s), une ligne "[UDPGAP] fin coupure, duree=Xms"
//   des le tout premier paquet qui revient (detection temps reel dans le
//   drain loop de handleUdpCommand(), pas au prochain cycle 15s) --
//   frequence (nombre de "debut") et duree (valeur "duree=") lisibles
//   directement par un grep, sans recoupement manuel. Aucun changement de
//   logique d'affichage ni de declenchement d'alerte (pingMissed/
//   s_recalboxDisconnectedAlertCount inchanges). PAS ENCORE VALIDE SUR
//   MATERIEL au moment de ce commit.
//
// v189 - 2026-09-11 - safe-modify - BUG REEL corrige (retour utilisateur
//   decisif, en analysant un vrai episode capture en direct : "c'est pire
//   que tes 5s car rien ne vient arreter la playlist pour remettre le bon
//   etat sur le dmd") : une fois le delai d'affichage de l'alerte "RecalBox
//   non connectee" ecoule, resumePlaylist() bascule currentMode en
//   MODE_PLAYLIST -- mais RIEN ne resynchronisait ensuite l'etat reel de
//   RB1 (en jeu/en survol/etc). Episode reel analyse (~30s de coupure
//   applicative reelle, 17:18:13-17:18:43) : l'affichage restait bloque en
//   playlist BIEN APRES la reconnexion effective (confirmee par pong recu
//   quasi immediatement), potentiellement indefiniment tant qu'aucune
//   VRAIE navigation ne survient sur RB1 -- le hello de reconnexion WiFi
//   (v182) ne couvre QUE le cas WiFi reellement coupe, jamais ce cas
//   applicatif (WiFi toujours up). Fix : nouveau drapeau
//   g_recalboxDisconnectedForcedPlaylist, arme au moment precis ou
//   resumePlaylist() est force par le timeout de l'alerte (PAS par un vrai
//   choix utilisateur) -- consomme au tout PROCHAIN pong recu (handler
//   PONG, temps reel, pas le cycle 15s de l'alerte) pour declencher un
//   resync complet (sendUdpHello(), meme mecanisme que la reconnexion
//   WiFi) et rattraper l'etat reel de RB1 immediatement, au lieu d'attendre
//   une navigation qui pourrait ne jamais arriver. Garde
//   currentMode==MODE_PLAYLIST au moment du pong : si une vraie navigation
//   a deja fait sortir l'affichage de la playlist entre-temps, aucun
//   resync redondant n'est demande. PAS ENCORE VALIDE SUR MATERIEL au
//   moment de ce commit.
//
// v188 - 2026-09-11 - safe-modify - BUG REEL trouve en analysant les
//   premieres donnees collectees par v186 ("bilan de surveillance") :
//   ~26% des lignes `[UDPCHK] pong recu` affichaient une latence de 11 a
//   15 SECONDES au lieu de quelques dizaines de ms. Cause : le ping
//   periodique UDPREARM (30s, outil de diagnostic du gel de reception
//   UDP, v183/v184) appelle sendUdpPing() directement SANS mettre a jour
//   g_lastPingSentMs (seul le bloc alerte "RecalBox non connectee", 15s,
//   le faisait) -- le PONG recu en reponse a CE ping calculait donc sa
//   latence par rapport au ping DEDIE precedent (jusqu'a 15s plus vieux),
//   pollution pure de la mesure, aucun rapport avec un vrai probleme
//   reseau. Fix : g_lastPingSentMs mis a jour aussi au site d'envoi
//   UDPREARM -- la latence loggee reste desormais toujours relative au
//   ping qui vient reellement d'etre envoye, quelle que soit son origine.
//   Aucun changement sur la logique de detection de coupure (pingMissed,
//   bloc alerte 15s) : un vrai episode de blocage manque de toute facon
//   les deux pings (alerte ET rearm), donc reste correctement detecte.
//   PAS ENCORE VALIDE SUR MATERIEL au moment de ce commit.
//
// v187 - 2026-09-11 - safe-modify - BUG REEL corrige (retour utilisateur en
//   conditions reelles, "crash en sortie de veille mode demo de jeu",
//   sys=fbneo rom=actfancr, backtrace confirme fs::FS::open()/
//   VFSImpl::open()/make_shared<VFSFileImpl>/operator new -> std::bad_alloc
//   non rattrapee -> abort(), meme famille que le crash de boot deja
//   corrige en v184 mais dans un contexte DIFFERENT -- ici bien apres le
//   boot, en fonctionnement normal (heap libre=6024 juste avant, donc pas
//   un heap generalement bas, une fragmentation ponctuelle). Cause :
//   le garde-fou heap CMD_GAME_MIN_HEAP_FOR_FILE_OPEN (v81/v91) ne protege
//   openGif() QUE dans le chemin SLOW du dispatch CMD_GAME -- le chemin
//   FAST (isSlow=false, cas de fbneo) appelait openGif() sans AUCUNE
//   verification de heap avant, exposant openGifImpl() et ses jusqu'a 6
//   SD.open() non gardes (dont un abort() direct via lock_init_generic(),
//   non rattrapable meme par le try/catch de openGif() -- meme lecon que
//   la bisection v183). Fix : meme garde-fou (ESP.getMaxAllocHeap() >=
//   CMD_GAME_MIN_HEAP_FOR_FILE_OPEN) ajoute avant les 2 appels openGif()
//   du chemin FAST -- si heap trop bas, openGif() n'est pas tente du tout,
//   repli immediat sur drawPng()/default.png (deja proteges via
//   drawRaw565(), meme mecanisme que le chemin SLOW). Comportement normal
//   (heap suffisant) strictement inchange. PAS ENCORE VALIDE SUR MATERIEL
//   au moment de ce commit.
//
// v186 - 2026-09-11 - safe-modify - MESURE (serial uniquement, aucun
//   affichage) demandee par l'utilisateur avant de decider d'un rattrapage
//   d'etat sur coupure applicative ("avant de decider quoi implementer sur
//   les coupures applicatives il faut effectivement les mesurer"). Ajoute :
//   (1) `[UDPCHK] pong recu, latence=Xms` a chaque PONG recu (latence
//   ping->pong) ; (2) `[UDPCHK] ping rate -- deconnexion applicative en
//   cours depuis ~Xms (alerteCount=N/3)` a chaque cycle de ping RATE, avec
//   la duree ecoulee depuis le dernier pong confirme -- log emis MEME si
//   l'alerte n'est plus declenchee (compteur sature, ecran SD occupe ou
//   MODE_PLAYLIST), pour ne pas fausser la mesure de duree/frequence
//   reelle. Aucun changement de logique d'affichage ni de declenchement
//   d'alerte. PAS ENCORE VALIDE SUR MATERIEL au moment de ce commit.
//
// v185 - 2026-09-11 - safe-modify - COSMETIQUE, demande utilisateur ("les
//   print MQTT du serial ne sont plus adaptes") : le tag "[MQTT]" affiche
//   sur 28 lignes qui n'ont plus rien a voir avec le protocole MQTT
//   (dispatch generique de `processPendingMqttCommand()`, alertes
//   "RecalBox non connectee"/"connectee", diffusion des reglages
//   hi-score/RA) renomme en "[CMD]" -- ces lignes s'affichent desormais
//   systematiquement en UDP (MQTT_ENABLED=false depuis v161), le tag
//   "[MQTT]" y etait devenu trompeur en lecture de serial. Le tag "[MQTT]"
//   reste INCHANGE sur les ~24 lignes reellement specifiques au protocole
//   MQTT lui-meme (`mqttSubscribeFast()`, `onMqttMessage()`, `mqttTask()`
//   -- connexion/subscribe/escalade TCP) : ce code existe toujours (mort
//   tant que MQTT_ENABLED=false) et redeviendrait pertinent si MQTT etait
//   un jour reactive. Les commentaires de changelog historiques citant
//   litteralement d'anciens logs "[MQTT] connecting"/"[MQTT] connected"
//   (evenements REELS d'une session passee, avant la bascule UDP)
//   volontairement laisses tels quels -- ce sont des citations d'un fait
//   passe, pas des tags a jour. Purement cosmetique (renommage de chaines
//   de log), aucun changement de logique.
//
// v184 - 2026-09-10 - safe-modify - BUG REEL corrige (retour utilisateur en
//   conditions reelles, jeu fbneo/actfancr, "j'ai un marque qui apparait
//   apres le 2eme panneau description") : le hello periodique de mesure
//   v174 (UDPREARM, 30s) declenchait un resync COMPLET cote RB1
//   (dmd_udp_resync.py renvoie le dernier CMD=game connu), redispatche
//   comme une VRAIE commande -- coupait le marquee/round-robin en cours
//   TOUTES LES 30s (currentMode force de MODE_SCORE/5 a MODE_GIF/1), meme
//   sans navigation reelle. round_robin() (v49, dmd_score.sh) confirme
//   propre sur ce meme test (log RB1 sequentiel, aucun chevauchement) --
//   ce bug etait entierement cote firmware, independant du fix v47/v49.
//   Fix : sendUdpHello() (UDPREARM) REMPLACE par sendUdpPing() -- meme
//   capacite de diagnostic (teste l'emission sur un socket potentiellement
//   fige) mais SANS redispatch, dmd_udp_resync.py repond "PONG" a un
//   "PING" au lieu d'un resync complet. Le hello COMPLET reste utilise
//   UNIQUEMENT pour les vraies (re)connexions WiFi (seul cas ou un
//   rattrapage d'etat est justifie). PAS ENCORE VALIDE SUR MATERIEL au
//   moment de ce commit.
//
// v183 - 2026-09-10 - safe-modify - RE-TENTATIVE du ping/pong pour l'alerte
//   "RecalBox non connectee" (voir v182 pour la 1ere tentative -- deja
//   validee stable en isolation, ~40s/4 cycles -- puis CRASH quand branchee
//   a l'alerte). Diagnostic depuis affine : ce crash n'etait PAS du au
//   ping/pong ni a la logique d'alerte elle-meme, mais au hello de boot qui
//   arrivait TROP TOT (avant le fix boot-delay ci-dessous) -- le
//   CMD_GAME resultant crashait dans la fenetre de heap la plus basse du
//   boot, QUELLE QUE SOIT la logique branchee dessus. Le fix boot-delay
//   (5s apres le 1er loop()) etant maintenant valide sur materiel (2 power
//   cycles reels, 0 crash), le ping/pong + l'alerte dessus peuvent
//   redevenir surs. Meme design que la 1ere tentative (voir DECISIONS.md
//   pour le detail complet du principe -- ping/pong dedie, INDEPENDANT du
//   hello de mesure v174, cadence 15s alignee sur l'ancien keepalive MQTT,
//   declenchement des le 1er cycle rate, max 3 affichages). **VALIDE SUR
//   MATERIEL** (108s, 0 crash, alerte declenchee 1 fois puis stoppee au
//   lieu de boucler).
//
// v182 - 2026-09-10 - safe-modify - BUG REEL corrige (CRASH confirme sur
//   materiel, plusieurs fois, backtrace decode 2 fois : fs::FS::open()/
//   operator new -> std::bad_alloc, puis fopen()/lock_init_generic() ->
//   abort() direct non rattrapable -- voir DECISIONS.md pour le detail
//   complet). Retour utilisateur decisif : ce comportement N'EXISTE PAS
//   sur master, donc PAS une fragilite generique ESP32/newlib qu'il
//   faudrait juste rattraper au coup par coup -- c'est une regression
//   propre a cette branche. Cause identifiee : master n'a AUCUN
//   mecanisme declenchant un CMD_GAME de facon asynchrone pendant le
//   boot -- cette branche si (sendUdpHello() au tout premier
//   setupWiFiFromConfig(), v162), et sa reponse resync (dmd_udp_resync.py
//   cote RB1, renvoie le dernier etat de navigation connu) atterrit
//   systematiquement au tout debut de loop() -- exactement le point le
//   PLUS BAS du heap de tout le cycle de boot (confirme sur materiel :
//   ~52KB apres chargement caches -> ~30KB apres WiFi -> ~24KB apres
//   playlist -> ~19KB apres 1er GIF -> ~14KB apres config web, puis
//   openGifImpl() du CMD_GAME tente d'ouvrir un fichier PAR-DESSUS cette
//   fenetre deja tendue). Fix : (1) le hello de la 1ere connexion WiFi
//   (setupWiFiFromConfig(), ligne ~8986) SUPPRIME -- deja explicitement
//   documente comme redondant avec (2) juste apres (commentaire
//   preexistant, jamais applique) ; (2) le hello de detection de
//   reconnexion en loop() (qui couvrait deja le 1er boot vu que
//   s_wifiWasConnected demarre a false) retarde de
//   BOOT_HELLO_MIN_DELAY_MS=5000 APRES le 1er appel de loop() -- laisse
//   le temps aux buffers temporaires de setup() (ecran playlist, 1er GIF,
//   config web) de se liberer avant de risquer un CMD_GAME resync
//   dessus. Les reconnexions WiFi ULTERIEURES (loin du boot, heap deja
//   stable) restent immediates, aucun changement pour elles. PAS ENCORE
//   VALIDE SUR MATERIEL au moment de ce commit -- prochain test : power
//   cycle reel, verifier l'absence de crash au boot.
//
// v181 - 2026-09-09 - safe-modify - REVERT URGENT de v180 (voir le
//   commentaire complet la ou la creation de la tache est desormais
//   commentee) : 3 crashes abort()/PANIC consecutifs observes en direct
//   (~90s, boucle de reboot) sur fs::FS::open()/VFSImpl::open(), meme
//   famille que le crash heap-exhaustion deja documente 23/08 et 25/08 --
//   cause plausible : les 8192 octets de pile de udpListenerTask(),
//   reserves en permanence sur le heap dès le boot, ont fait basculer une
//   situation heap deja tendue. Tache desactivee (creation commentee),
//   fonction conservee pour reference. Les 4 sites v177/v179 (correctifs
//   ponctuels + garde heap ESP.getFreeHeap()>=7000) restent seuls actifs --
//   testes plusieurs heures ce soir, aucun crash observe avec eux seuls.
//
// v180 - 2026-09-09 - safe-modify - [REVERTE PAR v181, VOIR CI-DESSUS] TACHE DEDIEE udpListenerTask()
//   (retour utilisateur, apres discussion sur les limites de l'approche
//   ponctuelle v177/v179 : "il faudrait un regulateur qui distribue les
//   paquets... pour simuler MQTT ?") -- voir son commentaire complet pres
//   de sa declaration pour le detail. Recree le role de mqttTask() (lecture
//   reseau en tache de fond, independante de loop()) mais pour l'UDP,
//   structurellement plus sur (parsePacket() non bloquant, contrairement
//   aux connect()/subscribe() MQTT). Couvre desormais TOUT site bloquant,
//   present ou futur, sans avoir a le chasser au cas par cas. GARDE HEAP
//   ajoutee ICI ET RETROACTIVEMENT sur les 4 sites v177/v179 (nouvelle
//   constante UDP_POLL_IN_WAIT_MIN_HEAP=7000, verifie ESP.getFreeHeap() --
//   PAS ESP.getMaxAllocHeap()/PREFETCH_NEXT_GIF_MIN_HEAP existant, qui
//   reste bloque a ~4596 en permanence d'apres les logs de cette nuit et
//   n'aurait donc jamais discrimine notre cas) : retour utilisateur
//   explicite "vaut mieux un lag qu'un blocage" -- si le heap est sous ce
//   seuil (zone empiriquement corrélée au gel UDP encore non elucide,
//   ~5000-6100 observe cette nuit vs ~9000-19000 en sain), le sondage est
//   simplement saute, sur les 4 sites ET dans cette nouvelle tache. Les 4
//   sites v177/v179 sont CONSERVES (redondance sans risque, meme mutex)
//   plutot que retires, pour ne pas re-tester une suppression de code
//   deja compile ce soir. PAS ENCORE TESTE SUR MATERIEL.
//
// v179 - 2026-09-09 - safe-modify - AUDIT SYSTEMATIQUE de TOUS les
//   appelants de hasPendingMqttCommand() (demande utilisateur explicite :
//   "parcourir le firmware une fois pour toute... au lieu de les decouvrir
//   au petit bonheur la chance -- projet en vue d'une production, pas d'un
//   lobby"), suite au bug reel trouve sur showClock() (retour utilisateur :
//   ecran horloge qui ne quitte qu'apres plus de 10s malgre une navigation
//   reprise -- "le mode horloge cede la place a MQTT comme le mode
//   playlist"). Recherche de TOUS les `while` bloquants du fichier (pas
//   seulement ceux dejà connus) : 4 sites au total identifies, TOUS
//   corriges avec le meme motif attenue (handleUdpCommand() au plus 1x/
//   75ms, voir v177 pour le detail du risque/de la mitigation) :
//   1) MODE_PLAYLIST (prefetch) -- deja corrige v177
//   2) MODE_GIF (frame) -- deja corrige v177
//   3) showClock() (3 sous-boucles : banniere de nom x2 + boucle
//      principale) -- NOUVEAU, cause du symptome horloge rapporte
//   4) MODE_PNG (attente 100ms) -- NOUVEAU, trouve par cet audit, impact
//      dejà limite (100ms max) mais corrige par completude
//   Verifie aussi initNTP() (boucle bloquante distincte, ligne ~9365) :
//   ecartee -- tourne UNE FOIS au boot, avant toute navigation possible,
//   hors du champ de ce bug. MODE_SCORE/MODE_BLACK verifies aussi : pas de
//   boucle interne bloquante (juste delay(1) par iteration de loop(),
//   handleUdpCommand() deja appele normalement au tour suivant). PAS
//   ENCORE TESTE SUR MATERIEL (le fix showClock() en particulier).
//
// v178 - 2026-09-09 - safe-modify - INSTRUMENTATION CORRIGEE pour mesurer
//   le VRAI delai commande->affichage (retour utilisateur : re-analyse en
//   direct de v177 a montre que ma mesure precedente, basee sur
//   "[DIAG] currentMode X -> Y", etait FAUSSE -- ce print ne sort qu'au
//   DEBUT de l'iteration loop() SUIVANTE, laquelle dessine sa propre 1ere
//   frame PUIS entre dans SA PROPRE attente de frame (fd) avant de
//   revenir en haut de loop() ou le print sort enfin -- mesurait donc la
//   fin de l'attente de la frame SUIVANTE, pas le delai d'affichage reel
//   (qui, lui, est synchrone avec le dispatch CMD_GAME -- currentMode/
//   gifOpened poses dans le MEME appel que "[GIF] open OK"). Nouveau print
//   "[LATENCY] game recv->dispatch=Xms" : timestamp de reception capture
//   DANS handleUdpCommand() (g_pendingGameRecvMs), lu juste apres le
//   dispatch synchrone dans processPendingMqttCommand() -- reflete le vrai
//   temps recv->pret-a-dessiner, le rendu lui-meme suivant dans les
//   quelques instructions suivantes de la MEME iteration. PAS ENCORE
//   TESTE SUR MATERIEL.
//
// v177 - 2026-09-09 - safe-modify - VERSION ATTENUEE du fix de lag v172
//   (reverte en v173) -- confirme en direct sur materiel ce soir (rafale
//   observee : ecart commande->affichage variable de 17ms a 1.25s selon le
//   moment d'arrivee du paquet par rapport a l'attente de frame en cours,
//   exactement le mecanisme documente pour v172). Au lieu d'appeler
//   handleUdpCommand() a CHAQUE tick de 1ms des 2 boucles d'attente par
//   frame (MODE_PLAYLIST/MODE_GIF, jusqu'a ~1000x/s -- risque identifie de
//   v172 : multiplie les malloc(1460) internes a la librairie UDP sous heap
//   deja bas), limite ici a 1 appel toutes les 75ms (~13x/s, ~75x moins
//   frequent que v172). Borne le pire cas de latence a ~75-100ms au lieu de
//   ~1.25s, pour une fraction du risque d'allocation de v172. PAS ENCORE
//   TESTE SUR MATERIEL.
//
// v176 - 2026-09-09 - safe-modify - Les 4 alertes de connexion (RecalBox
//   connectee/CMD_WAITING_MQTT, RecalBox non connectee, pas de wifi,
//   filet de reprise playlist v175) retablies en UDP -- retour utilisateur
//   direct : "es-tu sur qu'elles sont fonctionnelles ? aucune ne s'est
//   jamais affichee". Verifie : les 4 vivaient exclusivement dans
//   mqttTask() (mort depuis MQTT_ENABLED=false, v161) ou dans des chemins
//   gates sur mqttClient.connected() (jamais vrai en full UDP) -- v175 seul
//   ne couvrait que le repli SILENCIEUX (retour playlist), pas les 3
//   ecrans/textes eux-memes. Fix : "RecalBox connectee" (CMD_WAITING_MQTT)
//   poste au meme site que le hello de (re)connexion WiFi existant (couvre
//   aussi le 1er boot, s_wifiWasConnected demarre a false) ; "pas de wifi"
//   et "RecalBox non connectee" reimplementes en loop() avec la meme
//   cadence "3 affichages max" que l'original mqttTask(), sur WiFi.status()
//   et g_lastUdpSeenMs au lieu de mqttClient/g_lastMqttUsefulMs (morts).
//   L'affichage/effacement lui-meme (showXAlert(), clignotement, effacement
//   sur tout CMD_* recu) etait deja transport-agnostique, inchange -- ne
//   manquait que le DECLENCHEMENT. PAS ENCORE TESTE SUR MATERIEL (aucun des
//   4 cas -- coupure wifi, RB1 injoignable, (re)connexion, blocage UDP --
//   n'a encore ete observe avec ce firmware).
//
// v175 - 2026-09-09 - safe-modify - VRAIE CAUSE DE LA PERMANENCE DU GEL
//   trouvee (retour utilisateur decisif : "je ne pense pas a une saturation
//   de pool vu que sur un reboot sain, le 1er marquee suffit a figer le DMD
//   qui ne repasse meme plus en mode playlist automatique apres 60s
//   d'inactivite"). Verification : le filet "60s sans activite utile ->
//   reprise playlist" EXISTE deja dans le firmware (MQTT_OFFLINE_FALLBACK_MS/
//   g_lastMqttUsefulMs) mais vit ENTIEREMENT dans mqttTask() -- mort depuis
//   MQTT_ENABLED=false (v161), 3e canal casse par la bascule full UDP apres
//   les alertes "RecalBox (dé)connectee" et broadcastFeatureStatus()/
//   dmd_achievement.sh deja corriges plus tot. Sous MQTT, N'IMPORTE QUEL
//   blocage reseau finissait TOUJOURS par etre rattrape ici en 60-90s ; en
//   full UDP, plus rien ne surveillait l'inactivite reseau -- transformant
//   n'importe quel hoquet (dont la cause exacte reste non elucidee, voir
//   v174) en gel PERMANENT necessitant une extinction physique. Fix :
//   filet reimplemente en loop() sur g_lastUdpSeenMs (deja suivi par
//   handleUdpCommand()) au lieu de g_lastMqttUsefulMs (mort), meme seuil
//   MQTT_OFFLINE_FALLBACK_MS (60s), meme mecanisme de reprise
//   (g_pendingDefault). Ne resout PAS la cause du blocage reseau lui-meme
//   (toujours non expliquee) mais restaure le comportement d'origine :
//   auto-recuperation en playlist locale au lieu d'un gel definitif. PAS
//   ENCORE TESTE SUR MATERIEL.
//
// v174 - 2026-09-09 - safe-modify - OUTIL DE MESURE (PAS un fix -- retour
//   utilisateur explicite apres le revert v172/v173 : "tu proposes encore de
//   corriger un symptome au lieu de chercher la cause"). Le gel de reception
//   UDP (udpSeen figé en permanence, meme a un trafic minime de 1 paquet/20s
//   pendant 17min mesure ce soir, WiFi.status()/RSSI toujours sains) reste
//   totalement non explique -- recherche web faite (voir DECISIONS.md/memoire
//   pour les references), aucun match exact trouve pour ce symptome precis
//   (blocage PERMANENT, pas juste une perte transitoire de mailbox pleine).
//   Question jamais testee jusqu'ici : pendant que la RECEPTION est figee,
//   l'EMISSION du DMD fonctionne-t-elle encore sur ce MEME socket ? Ajoute
//   sendUdpHello() dans le bloc UDPREARM existant (deja a frequence 30s,
//   cout negligeable, AUCUN risque du type v172 -- ne touche pas la boucle
//   de rendu par frame), envoye AVANT le stop()/begin() pour tester le socket
//   potentiellement figé lui-meme, pas un socket neuf. Verification : au
//   prochain gel reel, comparer dmd_udp_resync.log (RB1, deja a l'ecoute) --
//   le HELLO de mesure arrive-t-il pendant que udpSeen etait figé cote DMD ?
//   Reponse attendue : localise le blocage a la reception seule (si HELLO
//   recu) ou a toute la pile reseau (si HELLO absent, a rapprocher du "trou
//   noir TCP" MQTT deja documente dans DECISIONS.md). PAS ENCORE OBSERVE EN
//   CONDITIONS REELLES (attend le prochain gel naturel).
//
// v173 - 2026-09-09 - safe-modify - REVERT de v172 (retour utilisateur
//   direct apres flash+test reel : "fige marquee comme toujours" -- gel
//   udpSeen sur actfancr/heap ~5000-6100, MEME signature que le gel non
//   resolu documente plus tot cette nuit AVANT meme v172). Impossible de
//   determiner avec certitude si v172 a cree ce gel ou a simplement laisse
//   resurgir le bug preexistant (meme jeu, meme fourchette de heap
//   suspecte) -- mais handleUdpCommand() appele potentiellement des
//   centaines de fois/seconde depuis l'interieur des boucles d'attente
//   (chaque appel peut tenter un malloc() interne a la librairie UDP)
//   est un vecteur d'aggravation plausible sous heap deja critique,
//   risque juge superieur au benefice (lag de confort, pas un blocage).
//   Retour a v171 tel quel (handleUdpCommand() retire des 2 boucles
//   d'attente, uniquement present au niveau superieur de loop() comme
//   avant) -- le lag de 0.2-1.25s en navigation lente revient, mais plus
//   de risque nouveau de gel. Root cause du lag reste documentee (voir
//   changelog v172 ci-dessous, conserve pour memoire) pour une reprise
//   future avec une approche plus sure (ex: n'appeler handleUdpCommand()
//   dans la boucle d'attente que si heap au-dessus d'un seuil de securite).
//
// v172 - 2026-09-09 - safe-modify - [REVERTE PAR v173, VOIR CI-DESSUS --
//   conserve pour memoire/reprise future] BUG REEL trouve par lecture du CODE
//   (retour utilisateur direct, compare a MQTT : "en navigation lente
//   l'affichage marquee est bien moins reactif, 0.5s environ de lag" --
//   confirme NOUVEAU par l'utilisateur, absent sous MQTT, PAS un mecanisme
//   anti-scintillement volontaire comme suppose a tort dans un 1er temps).
//   Cause exacte, mesuree dans le serial (ecart "[UDP] CMD=game" ->
//   "[DIAG] currentMode" variable de 0.2s a 1.25s selon le jeu) : les 2
//   boucles d'attente par frame (case MODE_PLAYLIST l.10299, MODE_GIF
//   l.10334 desormais, "while(millis()-t<fd){if(hasPendingMqttCommand())
//   break; processPendingMqttCommand(); delay(1);}", PREEXISTANTES,
//   inchangees ce soir) appellent processPendingMqttCommand() (qui ne fait
//   que CONSOMMER les slots deja remplis) mais jamais handleUdpCommand()
//   (qui LIT le socket et REMPLIT ces slots) -- sous MQTT, mqttTask()
//   tournait sur un coeur separe et continuait de remplir ces memes slots
//   PENDANT cette attente, masquant totalement le probleme. En full UDP
//   (v161, pas de tache separee), un paquet arrivant PENDANT l'attente
//   d'une frame reste dans le buffer socket, invisible de
//   hasPendingMqttCommand(), jusqu'a la fin du "fd" ms de cette frame --
//   d'ou un lag proportionnel a la duree d'affichage encodee de la frame
//   COURANTE (quasi nul sur un marquee anime a frames courtes, jusqu'a
//   ~1.2s mesure sur un marquee statique "1 frame" a delay long). Fix :
//   handleUdpCommand() ajoute dans les 2 boucles, memes emplacements que
//   processPendingMqttCommand() -- les nouveaux paquets sont desormais lus
//   et rendent hasPendingMqttCommand() vrai des qu'ils arrivent, meme en
//   pleine attente de frame. PAS ENCORE TESTE SUR MATERIEL.
//
// v171 - 2026-09-09 - safe-modify - BUG REEL trouve par lecture du CODE
//   (retour utilisateur repete 3+ fois : "le shuffle ne se declenche pas"
//   -- ni le reglage EARLY_STABLE_SECONDS (v?) ni le va-et-vient sur
//   BURST_THRESHOLD (v48/v49) n'avaient d'effet, pour cause : le probleme
//   n'est PAS cote detecteur RB1 (confirme sain -- marquee_mqtt.log montre
//   208x "BURST start"/188x "SEND !SHUFFLE" bien envoyes, dont 2 cette nuit
//   meme) mais cote vidange UDP du DMD (handleUdpCommand(), v163/v165).
//   Cause exacte : juste avant qu'une rafale cote RB1 ne franchisse son
//   seuil, plusieurs "game=<rom>" individuels (survols pre-seuil) arrivent
//   deja en file d'attente sur le socket du DMD ; des que "!SHUFFLE" est
//   ensuite envoye, si le retard cumule au moment du prochain drain est
//   <=SKIP_AHEAD_THRESHOLD(3), la regle "garde le PREMIER paquet du lot"
//   (v165, ajoutee pour corriger l'affichage des 2-3 premiers marquees)
//   retient un vieux "game=<rom>" au lieu de "!SHUFFLE" -- le signal est
//   jete SILENCIEUSEMENT, sans lien avec les seuils de rafale, d'ou son
//   caractere apparemment aleatoire. Fix : "!SHUFFLE" est desormais
//   toujours prioritaire quel que soit son rang dans le lot drainé (scan
//   de chaque paquet lu, retenu des qu'il contient "ARG=!SHUFFLE",
//   remplace n'importe quel "game=<rom>" deja garde par la regle
//   generique) -- comportement des autres commandes (dont la regle
//   premier/dernier "game" normale) totalement inchange. PAS ENCORE
//   TESTE SUR MATERIEL.
//
// v170 - 2026-09-08 - safe-modify - Oubli reel trouve EN REVUE (pas en
//   usage -- retour utilisateur explicite : "qu'est-ce qu'on aurait pu
//   oublier de mettre a jour ?") : broadcastFeatureStatus() (les 8
//   reglages hi-score/info/description/RA de la page web du DMD, lus par
//   dmd_score.sh ET dmd_achievement.sh via mosquitto_sub sur
//   marquee/status/features) ne publiait plus QUE via MQTT -- mort depuis
//   la bascule full UDP (v161, MQTT_ENABLED=false), aux 2 points d'appel
//   existants (mqttTask() et handleWebConfigSave()) : tout changement de
//   reglage sur la page web n'atteignait plus jamais RB1, silencieusement.
//   Fix : le early-return "pas connecte" est retire, le message est
//   construit INCONDITIONNELLEMENT, publie en MQTT seulement si connecte
//   (compat), et desormais TOUJOURS envoye en UDP (nouvelle fonction
//   sendUdpFeatureStatus(), meme port que sendUdpHello(), prefixe
//   "FEATURES:") -- corrige les 2 points d'appel a la fois. Appelee aussi
//   au (re)connect WiFi (meme motif que le hello) pour rattraper un DMD
//   qui redemarre. Cote RB1, dmd_helpers/dmd_udp_resync.py v2 distingue ce
//   nouveau message du "hello" et ecrit directement dans
//   FEATURES_CACHE_PATH (meme fichier que l'ancien mecanisme MQTT, aucun
//   changement necessaire dans dmd_score.sh/dmd_achievement.sh).
//   dmd_achievement.sh v6 recoit aussi son propre send_udp() (oublie lors
//   de la bascule initiale, jamais touche jusqu'ici). PAS ENCORE TESTE SUR
//   MATERIEL.
//
// v169 - 2026-09-08 - safe-modify - VRAIE CAUSE trouvee (pas juste une
//   mitigation) des 5 blocages UDP de ce soir, par lecture du CODE SOURCE
//   de la librairie NetworkUDP (core ESP32-Arduino, NetworkUdp.cpp) :
//   parsePacket() renvoie 0 DEFINITIVEMENT tant qu'un rx_buffer interne
//   precedent n'a pas ete ENTIEREMENT lu -- et read(buffer,len) ne le
//   libere que si tout a ete consomme. L'ancien buffer de 256 octets
//   (v1, dimensionne sur le score MQTT "multi-rangs" ~90 octets) laissait
//   un reste non lu pour tout payload UDP de plus de 255 octets -- les
//   panneaux description/info de dmd_score.sh peuvent faire jusqu'a ~700
//   octets (meme raison que mqttClient.setBufferSize(1024), v79). Un seul
//   payload trop long bloquait le socket UDP EN PERMANENCE, pas une
//   histoire de charge/rafale comme suppose a tort dans les changelogs
//   precedents (v163-v168). Fix : buffer porte a 1024 (buf et scratch
//   dans handleUdpCommand()) + boucle defensive apres chaque read() qui
//   vide tout reste malgre tout (garde-fou supplementaire, cout nul dans
//   le cas normal). La mitigation v168 (re-arm socket toutes les 30s)
//   reste en place en filet de securite complementaire. PAS ENCORE TESTE
//   SUR MATERIEL.
//
// v168 - 2026-09-08 - safe-modify - MITIGATION (pas un vrai fix, cause
//   exacte non confirmee) pour le blocage UDP intermittent constate en
//   usage reel ce soir (5 episodes) : l'instrumentation v166/v167
//   ([LOOPDIAG2], udpSeen=/udpAgoMs=) prouve que udpSeen s'arrete NETTEMENT
//   d'avancer au moment du blocage (udpAgoMs grimpe lineairement, aucun
//   nouveau paquet vu au niveau socket) alors que loop()/WiFi.status()/
//   rssi restent parfaitement normaux -- confirme un probleme reseau/
//   socket bas niveau (probablement lwIP), pas applicatif. Re-cree
//   desormais le socket UDP (dmdUdp.stop()+begin()) toutes les 30s -- si
//   le socket se bloque, ceci le debloque automatiquement sans
//   intervention manuelle. PAS ENCORE TESTE SUR MATERIEL.
//
// v167 - 2026-09-08 - safe-modify - BUG REEL confirme en usage reel (retour
//   utilisateur : la ligne [LOOPDIAG] s'affichait tronquee/corrompue en
//   BOUCLE, systematiquement, sur des centaines de cycles consecutifs --
//   seuls les tout derniers champs (wifiStatus=/rssi=, ajoutes en v166)
//   survivaient, tout le reste de la ligne (mode=/free=/udpSeen=/etc.)
//   disparaissait). Le DMD lui-meme fonctionnait normalement (confirme
//   par le retour reseau/usage) -- purement un probleme d'AFFICHAGE de ce
//   log diagnostic, cause exacte non confirmee (String trop longue/trop
//   de concatenations chainees dans un seul Serial.println(), ou limite
//   du buffer Serial -- la ligne avait grossi a chaque ajout d'instrumentation
//   ce soir, v163->v166). Fix : la ligne [LOOPDIAG] retrouve son contenu
//   d'origine (v143) ; les champs ajoutes ce soir (udpSeen/udpKept/
//   udpAgoMs/wifiStatus/rssi, v166) passent dans un 2e appel separe,
//   [LOOPDIAG2], juste apres -- 2 lignes plus courtes au lieu d'une
//   longue.
//
// v166 - 2026-09-08 - safe-modify - Instrumentation diagnostic (demande
//   utilisateur) pour le blocage UDP intermittent constate en usage reel
//   ce soir (3 episodes, cause encore non identifiee -- DMD arretant de
//   traiter les commandes UDP, avec/sans reponse ping, loop()/[LOOPDIAG]
//   pourtant toujours actifs, parfois auto-resolu). [LOOPDIAG] affiche
//   desormais udpSeen=/udpKept=/udpAgoMs= (compteurs cumulatifs +
//   anciennete du dernier paquet vu au niveau socket, AVANT tout
//   filtrage) et wifiStatus=/rssi= -- objectif : la PROCHAINE fois que ca
//   se reproduit, distinguer directement "rien n'arrive au socket"
//   (udpSeen stagne -- probleme reseau/lwIP) de "ca arrive mais n'est
//   plus applique" (udpSeen avance, udpKept stagne -- probleme
//   applicatif), et ecarter/confirmer une degradation radio silencieuse.
//   Purement diagnostic, aucun changement de comportement.
//
// v165 - 2026-09-08 - safe-modify - BUG REEL confirme en usage reel (retour
//   utilisateur, APRES le fix v163) : au demarrage d'une navigation rapide
//   (pas extreme), les 2-3 premiers marquees ne s'affichent plus du tout --
//   le vieux marquee (d'avant la navigation) reste affiche plusieurs
//   secondes avant de sauter directement a la position courante. Cause :
//   v163 ecrasait TOUJOURS par le dernier paquet lu, meme quand seulement
//   2-3 etaient en attente (pas encore un vrai retard accumule) --
//   confirme par lecture du log RB1 (marquee.sh publie chaque survol
//   individuellement AVANT que son propre detecteur de rafale ne se
//   declenche). Fix : handleUdpCommand() ne "saute en avant" que si le
//   retard depasse SKIP_AHEAD_THRESHOLD=3 paquets en attente -- sous ce
//   seuil, garde le PREMIER (plus ancien) paquet lu, comme avant v163.
//   MAX_UDP_DRAIN_PER_CALL (v164, 20/appel) inchange. PAS ENCORE TESTE SUR
//   MATERIEL.
//
// v164 - 2026-09-08 - safe-modify - BUG REEL confirme en usage reel (retour
//   utilisateur, apres relevement de BURST_THRESHOLD cote RB1/marquee.sh
//   v48 : navigation soutenue) : DMD "figé sur un marquee", plus aucune
//   commande UDP traitee ET plus de reponse ping -- alors que [LOOPDIAG]
//   continuait de s'imprimer normalement (loop() PAS bloque, donc pas un
//   hang classique). La boucle de vidange UDP (v163) n'avait AUCUNE limite
//   -- un flux entrant soutenu pouvait la faire tourner sans jamais rendre
//   la main, avec un risque de degradation du buffer socket/pool lwIP
//   (partage avec ICMP, coherent avec le ping egalement mort). Fix :
//   handleUdpCommand() borne desormais la vidange a 20 paquets max par
//   appel -- rend TOUJOURS la main a loop() rapidement, quel que soit le
//   debit entrant. PAS ENCORE TESTE SUR MATERIEL (le DMD etait bloque au
//   moment de ce commit, recuperation via le hard-reset du flash lui-meme).
//
// v163 - 2026-09-08 - safe-modify - BUG REEL confirme en usage reel (retour
//   utilisateur, navigation rapide RB1 : "le DMD continue a defiler jusqu'aux
//   bons marquees" apres l'arret de la navigation -- ecart de perf
//   inacceptable). handleUdpCommand() traitait UN SEUL paquet UDP par appel
//   -- contrairement a MQTT (pendingCmd = 1 seul slot, ecrase par chaque
//   nouveau message), chaque datagramme UDP s'accumule dans le buffer
//   socket, rien ne l'ecrase. Une rafale de survols (meme sous le seuil de
//   rafale marquee.sh, 5/s) suffit a accumuler plusieurs CMD=game en
//   attente plus vite que le DMD ne peut les rendre un par un (100-300ms/
//   GIF mesures), creant un retard qui continue de rattraper apres coup.
//   Fix : handleUdpCommand() vide desormais TOUT le buffer socket en une
//   seule iteration de loop(), ne garde que le DERNIER paquet -- meme
//   principe que la vidange non-bloquante deja en place cote RB1
//   (marquee.sh v30). PAS ENCORE TESTE SUR MATERIEL.
//
// v162 - 2026-09-08 - safe-modify - Resync UDP (comble le trou laisse par
//   v161/full UDP : sans retain MQTT, un DMD qui reboote/perd le WiFi en
//   session reste fige sur son dernier etat jusqu'au prochain evenement
//   REEL). Nouveau port UDP_HELLO_PORT=5006 + sendUdpHello() : envoie un
//   simple datagramme a RB1 (recalboxIP:5006) a la 1ere connexion WiFi
//   (setupWiFiFromConfig()) ET a chaque reconnexion ulterieure detectee
//   dans loop() (transition WiFi.status() deconnecte->connecte, static
//   bool, cout nul hors transition). Cote RB1, dmd_helpers/
//   dmd_udp_resync.py (marquee.sh v46) ecoute ce port et relit
//   es_state.inf A NEUF a chaque hello pour renvoyer l'etat reel courant.
//   PAS ENCORE TESTE SUR MATERIEL.
//
// v161 - 2026-09-08 - safe-modify - BASCULE FULL UDP (demande utilisateur
//   explicite : "on teste la version mqtt depuis plusieurs mois et on
//   connait sa fragilite cote reseau, c'est bien pour ca qu'on essaye de
//   passer sur udp"). Nouveau #define MQTT_ENABLED=false (voir sa
//   declaration complete) : empeche uniquement la creation de mqttTask()
//   dans setup() -- plus aucun connect()/subscribe() n'a jamais lieu, donc
//   plus aucune exposition au mur de plateforme (le bug reseau documente
//   depuis des semaines, cause de toute cette piste). Reste du code MQTT
//   intact (juste inerte) -- un seul flag a remettre a true pour revenir
//   en arriere si besoin. Les etats "RecalBox non connectee"/"waiting"
//   pilotes par mqttTask() ne se declenchent plus jamais -- pas un manque
//   fonctionnel : c'est le meme repli robuste et deja teste depuis des
//   mois pour "RB1 injoignable" (retour direct playlist locale),
//   desormais permanent. UDP (v158-v160) devient l'unique canal de
//   commandes temps reel. PAS ENCORE TESTE EN CONDITIONS REELLES
//   PROLONGEES au moment de ce commit.
//
// v160 - 2026-09-08 - safe-modify - RETRO_VERSION (splash boot, ecran
//   physique) renomme "Raw565 Ed. dev13" -> "Raw565 Ed. v13UDP" (demande
//   utilisateur) -- identifie visuellement ce build comme la piste UDP en
//   cours de validation, distinct du dev13 "de base" (branche dev/dmd-udp-
//   transport). Aucun changement fonctionnel.
//
// v159 - 2026-09-08 - safe-modify - Piste UDP : extension de
//   handleUdpCommand() (v158) a TOUT le jeu de commandes marquee/cmd
//   (stop/default/system/game/show_config/wifi_recovery/reboot/
//   brightness/brightness_up/brightness_down/score/ingame), meme dispatch
//   qu'onMqttMessage() (v148), duplique plutot que factorise -- ne pas
//   restructurer un chemin MQTT eprouve depuis des mois pour un prototype
//   pas encore valide en charge. CMD_SCORE seul avait ete valide sur
//   materiel reel juste avant cette extension (v158, voir DECISIONS.md) --
//   le reste des commandes PAS ENCORE teste. Prochaine etape : test reel
//   des autres commandes (stop/default/system/game au minimum) avant
//   d'envisager de reduire/couper MQTT.
//
// v158 - 2026-09-06 - safe-modify - Piste UDP (voir TRANSPORT_PLAN_UDP.md,
//   branche dev/dmd-udp-transport) : PROTOTYPE MINIMAL, CMD_SCORE
//   uniquement, PAS ENCORE TESTE SUR MATERIEL. Objectif : contourner le mur
//   de plateforme MQTT non resolu (connect()/subscribe() bloquants, voir
//   memoire projet/DECISIONS.md) en s'affranchissant de tout etat TCP a
//   faire "caler" -- UDP est fire-and-forget, sans connexion/handshake.
//   Ajouts : WiFiUDP dmdUdp (port UDP_CMD_PORT=5005), dmdUdp.begin() une
//   seule fois apres la 1ere connexion WiFi reussie (setupWiFiFromConfig(),
//   PAS rearme apres une reconnexion WiFi ulterieure -- a valider),
//   handleUdpCommand() (parsePacket() non bloquant, appelee a chaque
//   loop() juste apres processPendingMqttCommand()) : meme format de
//   payload que MQTT (v148, "CMD=<nom> ARG=<reste>"), meme extractField(),
//   mais dispatch limite a "score" (ecrit pendingCmd sous mqttCmdMutex,
//   comme onMqttMessage()) -- tout autre CMD est logue (Serial + mqttLog[])
//   mais sciemment ignore pour l'instant. MQTT INCHANGE, tourne toujours en
//   parallele (comparaison prevue, voir plan). Prochaine etape : test reel
//   (envoi UDP depuis RB1) avant d'etendre aux autres commandes.
//
// v157 - 2026-09-05 - safe-modify - drawScoreScreen() : score du rang 1
//   (ecran hi-score) desormais ALIGNE A DROITE, comme le rang 2 juste en
//   dessous -- retour utilisateur sur materiel reel (test du placeholder
//   niveau 3 de dmd_score.sh v45, sur `badlands`) : "le score est pas
//   aligne a droite". Bug reel confirme par lecture du code (present
//   depuis v113, jamais remarque avant faute d'un test dedie a ce rang
//   precis) : le rang 1 placait son score juste apres le nom (sx = fin du
//   nom + marge fixe), le rang 2 alignait deja le sien sur le bord droit
//   de l'ecran (v120) -- incoherence visuelle entre les 2 rangs d'un
//   meme ecran. Meme formule que le rang 2, adaptee a la police taille 2
//   du rang 1 (12px/caractere). Affecte TOUS les ecrans hi-score (rang 1
//   reel compris, pas seulement le placeholder qui a revele le bug).
//   Question de casse egalement soulevee par l'utilisateur sur ce meme
//   test (nom "shan" affiche pas clairement en minuscules) : AUCUNE
//   transformation de casse trouvee dans le code (police par defaut
//   Adafruit GFX, display->setFont(NULL) explicite, pas de
//   toUpperCase() sur ce chemin) -- probable effet de lisibilite de la
//   police pixel a petite taille plutot qu'un bug de casse reel, non
//   corrige faute de cause identifiee dans le code.
//
// v156 - 2026-09-04 - safe-modify - Cooldown maintainWiFi() rendu
//   progressif (5s base, +5s/cycle sans succes, plafond 30s, reset a la
//   base des qu'une connexion aboutit -- voir consecutiveWifiReconnectCycles
//   et le corps de maintainWiFi()) : corrige le vrai coupable identifie
//   pour l'episode v155 ci-dessous (le cooldown fixe de 5s interrompait
//   chaque tentative WiFi.begin() avant qu'elle ait pu vraiment aboutir en
//   conditions degradees -- raison=8, auto-initie cote DMD, PAS une
//   collision avec le mutex qui faisait deja correctement son travail).
//   Escalade WiFi (v144) REACTIVEE (WIFI_RESET_ESCALATION_ENABLED=true) --
//   synchronise desormais aussi lastWifiReconnectAttempt juste apres son
//   propre WiFi.begin(), pour que maintainWiFi() ne retente pas
//   immediatement par-dessus. PAS ENCORE VALIDE SUR MATERIEL REEL au
//   moment de ce commit (compile OK, flash en cours).
//
// v155 - 2026-09-04 - safe-modify - Deux retraits suite a l'episode
//   d'escalade WiFi reel de ce soir (13:33:16-13:36:55, ~3min39 de boucle
//   disconnect/reconnect malgre wifiResetMutex v144, voir DECISIONS.md) :
//   (1) escalade WiFi (v144, WIFI_RESET_ESCALATION_CYCLES) desactivee
//   temporairement via WIFI_RESET_ESCALATION_ENABLED=false -- code
//   conserve intact, cause exacte (suspicion : cooldown 5s de
//   maintainWiFi() trop court pour laisser WiFi.begin() vraiment aboutir
//   en conditions degradees, boucle de retry auto-entretenue une fois le
//   1er disconnect declenche) pas encore confirmee/corrigee. (2) endpoint
//   /log (v153/v154) retire completement : question utilisateur directe
//   ("le endpoint peut il degrader la connexion ?") -- reponse OUI,
//   confirme par le code : handleWebConfigMqttLog() utilisait
//   webServer->send() standard, PAS la voie protegee (sendGzipHtml()
//   fast-abandon, v48-v50) ; or le commentaire v62 pres de
//   webServer->handleClient() dans loop() documente deja qu'un handler
//   HTTP qui bloque y bloque TOUTE l'iteration loop(), donc
//   maintainWiFi() et processPendingMqttCommand() avec lui -- un client
//   qui stagne en pleine reponse (WiFi degrade, exactement le moment ou
//   on l'utiliserait) pouvait donc aggraver le probleme qu'il servait a
//   surveiller. mqttLog[]/mqttLogAdd()/MQTT_LOG_SIZE conserves (passifs,
//   aucun cout reseau, utiles independamment).
//
// v154 - 2026-09-04 - safe-modify - /log (v153) passe de text/plain a une
//   mini page HTML avec <meta http-equiv="refresh" content="3"> -- retour
//   utilisateur, la page ne se rafraichissait pas seule dans un navigateur
//   ouvert en continu. htmlEscapeSmall() ajoute par prudence sur les
//   parties dynamiques (topic/msg). DMD_Serial_Monitor.ps1 (tools/) mis a
//   jour en parallele pour extraire le contenu de <pre> proprement au lieu
//   d'afficher le HTML brut. Rappel : /log reste a retirer avant tout
//   passage en production/master, voir DECISIONS.md.
//
// v153 - 2026-09-03 - safe-modify - Endpoint HTTP GET /log (demande
//   utilisateur, DMD debranche de l'USB pendant une session de surveillance
//   nocturne -- besoin d'un mini suivi via WiFi, juste stabilite/pertes de
//   connexion, PAS un diagnostic complet, ca reste le role de l'USB).
//   Alternative volontairement plus legere qu'un serveur telnet complet
//   (retire en v18, cout RAM/CPU) -- reutilise le webServer deja actif, pas
//   de nouveau port/serveur. handleWebConfigMqttLog() (corps dans ce
//   fichier, declaration anticipee dans web_config.h -- inclus AVANT la
//   declaration de mqttLog[]/currentMode/etc., ordre oblige) : dump du
//   buffer mqttLog[] existant (10 derniers messages MQTT recus, deja
//   alimente par mqttLogAdd()) + une ligne d'etat courant (heap/RSSI/mode/
//   tentatives connect) equivalente a [LOOPDIAG]. Compilation verifiee OK
//   (66% flash/28% RAM). PAS ENCORE FLASHE (DMD debranche de l'USB au
//   moment de ce commit) -- a deployer au prochain branchement.
//
// v152 - 2026-09-03 - safe-modify - Patch EXTERNE (pas dans ce fichier) sur
//   PubSubClient.cpp, qui protege l'envoi du paquet CONNECT MQTT contre le
//   meme piege de blocage deja diagnostique et corrige pour les pages web
//   (web_config.h v48-v50 : write() de la bibliotheque reseau peut s'etirer
//   sur plusieurs secondes a cause d'une boucle de retry interne non
//   configurable, compteur qui se reset a chaque octet qui passe).
//   connect() envoyait le paquet CONNECT via ce chemin non protege,
//   expliquant une partie des ~19-20s observes avant un rc=-4
//   (MQTT_CONNECTION_TIMEOUT), en plus des ~10s deja expliques par l'attente
//   CONNACK elle-meme (deja bornee par socketTimeout). Fichier modifie :
//   D:\CROQUIS ARDUINO IDE\libraries\PubSubClient\src\PubSubClient.cpp
//   (HORS DEPOT GIT -- installation Arduino locale a cette machine, backup
//   manuel fait avant modification : PubSubClient.cpp.bak_2026-09-03_avant_fastwrite
//   dans ce meme dossier). Nouvelle fonction pubsubFastWrite() : meme
//   principe que mqttSubscribeFast() (RecalBox_DMD.ino) -- envoi par petits
//   blocs via le fd brut + select(), abandon rapide (budget 2s total) des
//   qu'un bloc ne progresse plus du tout. IMPORTANT : ce projet depend
//   desormais d'une bibliotheque PubSubClient patchee localement -- une
//   reinstallation/mise a jour de la bibliotheque sur une AUTRE machine (ou
//   apres reinstallation de celle-ci) perdrait ce patch silencieusement,
//   voir commentaire complet dans PubSubClient.cpp lui-meme pour le detail.
//   PAS ENCORE VALIDE SUR MATERIEL REEL au moment de ce commit.
//
// v151 - 2026-09-03 - safe-modify - Nouvelle escalade "recreation de
//   socket" pour connect() MQTT en echec soutenu (rc=-2/-4), discutee en
//   detail avec l'utilisateur avant implementation. Contexte : v133/v134
//   (2026-08-24) avaient deja tente un dernier recours pour ce cas precis
//   (WiFi.disconnect()/begin() force apres 90s) mais REVERTE -- collision
//   non synchronisee avec maintainWiFi() sur les 2 coeurs, WiFi reel
//   decrochant en boucle serree, situation pire qu'avant. Cette collision
//   precise est resolue depuis ce soir (wifiResetMutex, v144), mais
//   plutot que reintroduire un reset WiFi (cout reel : coupure totale du
//   canal web pendant la reassociation, utilise activement ce soir pour
//   diagnostiquer/rebasculer le DMD), piste alternative retenue : rester
//   ENTIEREMENT au niveau TCP/socket, jamais teste avant sur ce projet.
//   wifiClientMqtt (WiFiClient global, jamais recree depuis le tout
//   premier boot -- meme objet/etat interne reutilise sur potentiellement
//   des centaines de cycles connect/deconnect) est explicitement ferme
//   (stop()) et reconstruit a neuf apres SOCKET_RECREATE_ESCALATION_CYCLES
//   (5, ~170s vu le rythme reel observe cette nuit) echecs connect()
//   consecutifs -- mqttClient.setClient() rappele explicitement ensuite
//   pour garantir que PubSubClient resynchronise proprement son etat
//   interne (pas suppose implicite). AUCUN appel WiFi.* : ne touche pas a
//   l'association radio, pas de risque de collision avec maintainWiFi(),
//   pas besoin de wifiResetMutex (wifiClientMqtt n'est manipule que par
//   mqttTask()). Seuil delibere ni trop bas (perdrait la capacite a
//   distinguer un hoquet auto-resolu -- majorite des rc=-4 de cette nuit
//   se resolvent seuls a la tentative suivante) ni aussi haut que
//   l'escalade WiFi existante (code neuf jamais valide sur materiel,
//   prudence sur la frequence d'exposition tant que non confirme sain).
//   PAS ENCORE VALIDE SUR MATERIEL REEL au moment de ce commit.
//
// v150 - 2026-09-03 - safe-modify - Fix collision de retain MQTT
//   game/system/default/ingame (trouve par revue de code avant passage sur
//   master, jamais reproduit en direct). Ces 4 etats partageaient depuis
//   v148 le meme topic retenu marquee/cmd -- le retain MQTT etant PAR
//   TOPIC, 2 send_mqtt_retain() consecutifs (ex. rungame : "game" puis
//   "ingame") ecrasaient silencieusement le retain l'un de l'autre AU
//   NIVEAU DU BROKER, defaisant le fix de resynchronisation v123/
//   marquee.sh v17 (2026-08-23) des qu'une reconnexion survenait apres une
//   telle sequence. Fix : ces 4 etats recuperent chacun leur propre topic
//   retenu dedie (marquee/cmd/game|system|default|ingame), tout le reste
//   reste sur marquee/cmd (jamais retenu pour ces commandes, aucune
//   collision possible). Voir commentaires complets pres de
//   subscribeTopics[] et du dispatch dans onMqttMessage(). Cote script,
//   send_mqtt_retain() (marquee.sh) publie desormais vers
//   marquee/cmd/<nom> au lieu de marquee/cmd -- DEPLOIEMENT NON
//   RETROCOMPATIBLE, ce firmware ET marquee.sh doivent etre a jour EN MEME
//   TEMPS (meme contrainte que v148).
//   Nettoyage pre-merge master (meme revue de code) : le fix v149
//   (g_mqttConnectedScreenUntilMs=0 sur "vrai message recu") generalise a
//   CMD_SHOW_CONFIG/CMD_BRIGHTNESS/CMD_BRIGHTNESS_UP/CMD_BRIGHTNESS_DOWN
//   (ne le faisaient pas encore -- CMD_WIFI_RECOVERY/CMD_REBOOT non
//   concernes, ils redemarrent immediatement). g_mqttWaitingUntilMs/
//   MQTT_WAITING_GRACE_MS retires (code mort confirme -- inWaitingGrace,
//   leur seul lecteur, avait deja ete retire en v102). heartbeatTask()/
//   [DIAG] currentMode signales "obsoletes" par une revue automatisee mais
//   VERIFIES actifs (donnees hb= dans [SUBDIAG], transitions de mode dans
//   les logs de cette meme nuit) -- conserves, pas de suppression a
//   l'aveugle d'un outil de diagnostic pendant que le bug de fond MQTT
//   reste non resolu.
//
// v149 - 2026-09-03 - safe-modify - CMD_SCORE ne levait jamais l'ecran
//   d'attente "RecalBox connectee" (CMD_WAITING_MQTT/
//   g_mqttConnectedScreenUntilMs, v45 -- reste affiche indefiniment
//   jusqu'au "prochain vrai message MQTT"). CMD_GAME/CMD_SYSTEM/
//   CMD_DEFAULT levent tous les 3 ce drapeau (g_mqttConnectedScreenUntilMs
//   = 0), mais CMD_SCORE ne le touchait pas. Bug reel trouve en direct sur
//   materiel (retour utilisateur precis : "le message RecalBox connectee
//   avait remplace le marquee du jeu en cours dans la boucle d'affichage",
//   PENDANT une vraie partie) : si une reconnexion MQTT survient PENDANT
//   qu'un round-robin hiscore continue d'envoyer des CMD_SCORE (scenario
//   du soir), g_modeBeforeScore sauvegarde l'ecran "connectee" (mode actif
//   a ce moment) comme mode a restaurer -- le DMD boucle alors
//   indefiniment score/ecran-connectee sans jamais revenir au marquee
//   reel, jusqu'au prochain CMD_GAME/CMD_SYSTEM/CMD_DEFAULT (qui n'arrive
//   qu'au prochain changement de navigation/jeu, pas pendant une partie en
//   cours). Fix : g_mqttConnectedScreenUntilMs=0 ajoute dans CMD_SCORE,
//   cohabitant avec les 3 autres commandes qui le font deja -- un score
//   recu compte desormais comme un "vrai message" au meme titre,
//   coherent avec le commentaire de CMD_WAITING_MQTT lui-meme. Voir
//   DECISIONS.md pour le detail complet de l'episode (3 hypotheses
//   successives ecartees avant celle-ci, qui est verifiee par lecture de
//   code directe, pas une deduction).
//
// v148 - 2026-09-02 - safe-modify - FUSION des 12 topics marquee/cmd/*
//   (stop/default/system/game/show_config/wifi_recovery/reboot/
//   brightness/brightness_up/brightness_down/score/ingame) en UN SEUL
//   topic (marquee/cmd). Retour utilisateur explicite : plutot que de
//   continuer a chercher a corriger la cause racine du blocage TX post-
//   CONNACK (mur de plateforme atteint le meme soir, voir memoire projet
//   -- TCP_SND_BUF/SO_SNDBUF tous deux figes a la compilation), reduire
//   directement l'EXPOSITION -- 12 topics = jusqu'a 24 envois SUBSCRIBE
//   en rafale a chaque reconnexion, largement au-dessus du plafond
//   d'environ 16 segments TCP simultanement non-accuses trouve dans le
//   sdkconfig du core ce meme soir (v147). 1 seul topic = 1 seul
//   SUBSCRIBE par reconnexion (+ mqttEventTopic, le topic ES brut,
//   inchange car pas sous notre controle de publication).
//   Format du payload (pas de dependance JSON ajoutee, meme esprit que
//   extractField()/le topic evenement ES existant) : "CMD=<nom>
//   ARG=<reste du message>" -- CMD toujours en 1er (mot simple), ARG
//   toujours en dernier, prend tout le reste du message JUSQU'A LA FIN
//   (pas jusqu'au prochain espace) pour rester compatible avec des
//   arguments contenant espaces/pipes (score notamment). <nom> reprend
//   exactement les anciens suffixes de topic -- meme logique de
//   dispatch qu'avant, seule la SOURCE du nom de commande change (cmd
//   extrait du payload au lieu du topic MQTT lui-meme).
//   Cote scripts RB (marquee.sh/dmd_score.sh), tous les points de
//   publication doivent etre mis a jour en parallele pour publier vers
//   marquee/cmd avec ce nouveau format au lieu de marquee/cmd/<nom> --
//   voir leurs changelogs respectifs. PAS ENCORE TESTE SUR MATERIEL au
//   moment de cet ecrit (firmware ET scripts doivent etre deployes
//   ENSEMBLE, changement non retrocompatible dans un sens comme dans
//   l'autre).
//
// v147 - 2026-09-02 - safe-modify - TCP_SNDBUF releve a 16Ko sur le socket
//   MQTT (extension non-standard ESP-IDF), juste apres TCP_NODELAY (v146).
//   Chiffre trouve DIRECTEMENT dans le sdkconfig precompile du core
//   (esp32-libs/3.3.11/sdkconfig, pas une supposition) :
//   CONFIG_LWIP_TCP_SND_BUF_DEFAULT=5744, CONFIG_LWIP_TCP_MSS=1436 -- le
//   nombre de segments simultanement non-accuses autorises decoule de ce
//   ratio (formule lwIP standard ~4*SND_BUF/MSS, ~16 segments avec ces
//   valeurs), pas des octets bruts (nos ~12 topics a 23-30 octets ne
//   remplissent jamais 5744 octets en volume total, mais peuvent saturer
//   ce compteur de SEGMENTS si les accuses trainent -- deja confirme au
//   moins 2 fois cette soiree, CONNACK dont l'ACK client arrive assez
//   tard pour declencher une retransmission broker). TCP_SNDBUF releve
//   ce plafond PAR SOCKET sans reallocation immediate (lwIP alloue au
//   fil de l'eau) -- 16Ko choisi (pas les 28+Ko parfois cites en ligne)
//   vu le budget heap deja serre cette session (maxalloc ~4.6Ko en
//   continu). PAS ENCORE TESTE SUR MATERIEL au moment de cet ecrit.
//
// v146 - 2026-09-02 - safe-modify - RECHERCHE DE CAUSE RACINE (retour
//   utilisateur explicite : "on regle des consequences, pas la cause") --
//   TCP_NODELAY (desactive Nagle) applique sur le socket MQTT juste apres
//   connect() reussi, jamais fait nulle part dans ce fichier jusqu'ici.
//   Petits paquets SUBSCRIBE (23-30 octets, << MSS) + Nagle actif par
//   defaut = un nouveau segment reste retenu dans le buffer d'envoi local
//   tant que le precedent n'est pas accuse -- si un accuse est retarde
//   (deja confirme au moins 2 fois cette soiree : CONNACK dont l'ACK
//   client arrive assez tard pour declencher une retransmission broker),
//   les retries de mqttSubscribeFast() (2 par topic) s'empilent dans ce
//   MEME buffer jamais vide jusqu'a ce qu'il soit VRAIMENT plein --
//   correspond exactement au errno=EAGAIN observe partout (buffer plein,
//   pas juste "en attente"). Ne resout probablement pas pourquoi un
//   accuse peut etre retarde en premier lieu (cause encore inconnue,
//   lwIP/driver WiFi) mais retire un facteur d'amplification reel et
//   concret, sans aucun risque (reglage standard recommande pour les
//   protocoles MQTT). Complementaire aux delais v145 (pas un remplacement).
//   PAS ENCORE TESTE SUR MATERIEL au moment de cet ecrit.
//
// v145 - 2026-09-02 - safe-modify - Delai de stabilisation COURT (150ms,
//   vTaskDelay) insere juste apres mqttClient.connect() reussi, AVANT le
//   tout 1er subscribeChecked()/mqttSubscribeFast(). Motif : capture
//   tcpdump reelle (premiere fois disponible sur ce projet, RB1 -- voir
//   memoire projet pour le detail complet) a prouve au niveau paquet que
//   le SUBSCRIBE qui suit immediatement le CONNACK peut ne JAMAIS quitter
//   le DMD (0 octet sur le cable pendant 14s dans un cas observe), alors
//   que le CONNECT/CONNACK venait de s'echanger sans probleme sur la MEME
//   connexion quelques centaines de ms plus tot -- correle (2/2 cas
//   observes) avec un ACK client du CONNACK arrivant assez tard pour
//   declencher une retransmission broker. Hypothese : etat transitoire
//   cote lwIP/driver WiFi juste apres le CONNACK, pas un probleme reseau
//   externe (broker et Freebox tous deux ecartes avec preuve directe la
//   meme soiree). Volontairement PAS un reset socket/WiFi (casserait soit
//   la session MQTT en cours, soit deja teste et reverte, voir v134) --
//   juste laisser passer une courte fenetre avant de solliciter le TX.
//   PAS ENCORE VALIDE sur materiel au moment de cet ecrit.
//   SUITE (meme soir, tcpdump toujours actif) : 1er episode reel capture
//   apres flash -- le delai de 150ms fonctionne EXACTEMENT comme prevu
//   (CONNACK a .177904, 1er SUBSCRIBE parti a .352912, ~175ms plus tard,
//   confirme au paquet) et les 5 premiers topics (stop/default/system/
//   game/show_config) partent tous sans probleme. MAIS le 6e topic
//   (wifi_recovery) rebloque exactement comme avant -- le phenomene n'est
//   donc pas limite au tout premier envoi post-CONNACK, il peut survenir
//   apres plusieurs subscribe() reussis d'affilee aussi. Ajout : meme
//   delai court (30ms, plus petit que les 150ms initiaux car ici on
//   n'est plus juste apres le CONNACK/sa charge RX, juste entre 2 sends
//   qui s'enchainaient jusqu'ici sans aucune pause) apres CHAQUE
//   subscribe() reussi (les 2 branches OK 1er essai et OK retry), pas
//   seulement avant le tout premier. PAS ENCORE TESTE SUR MATERIEL au
//   moment de cet ajout.
//
// v144 - 2026-09-02 - safe-modify - ESCALADE WiFi reintroduite dans
//   mqttTask() (retiree en v134 faute de synchronisation, voir son
//   commentaire complet pres de SUBSCRIBE_BACKOFF_MAX_MS), cette fois
//   protegee par un vrai mutex (wifiResetMutex, voir sa declaration pres
//   de mqttCmdMutex) partage avec maintainWiFi() (loop(), coeur 1) --
//   plus aucun des 2 call sites WiFi.disconnect()/begin() ne peut
//   s'executer en meme temps que l'autre. Motif : investigation broker
//   (log mosquitto debug, session du 02/09 apres-midi) a confirme un
//   cycle connect(14s)/disconnect volontaire/recul(60s, plafond
//   SUBSCRIBE_BACKOFF_MAX_MS) qui se repete a l'identique pendant 10+
//   minutes sans jamais se resoudre tout seul -- le recul MQTT seul
//   (v104) n'a aucun mecanisme pour sortir de cette boucle quand la
//   cause depasse le niveau MQTT. Seuil d'escalade choisi expres
//   au-dela du plafond (15 cycles consecutifs, soit ~3 cycles pleinement
//   au plafond apres l'avoir atteint) pour laisser large priorite au
//   recul MQTT seul dans le cas courant. PAS ENCORE TESTE SUR MATERIEL
//   au moment de cet ecrit -- prochaine etape.
//
// v143 - 2026-09-02 - safe-modify - DIAGNOSTIC (pas de changement de
//   comportement fonctionnel) pour l'investigation rc=-4/blocage
//   subscribe() qui reste non resolue malgre l'elimination de RB1/de la
//   puce ESP32 individuelle comme causes (voir DECISIONS.md) -- delai
//   variable observe avant rechute (16min a 72min selon les sessions),
//   compatible avec une fuite de ressource qui s'accumule PAR CYCLE
//   connect()/subscribe() plutot qu'avec un facteur externe base sur le
//   temps. 3 ajouts : (1) `fd=` sur la ligne d'echec `mqttSubscribeFast`
//   -- si cette valeur ne fait QUE croitre au fil d'une session sans
//   jamais redescendre, preuve directe d'une fuite de socket (les fd
//   POSIX/lwIP sont normalement recycles au plus bas numero libre) ;
//   (2) `g_totalConnectAttempts` (nouveau compteur global PERSISTANT,
//   jamais remis a zero contrairement aux compteurs locaux existants de
//   mqttTask()) loggue sur chaque tentative connect() (reussie ou non) --
//   objectif : voir si la rechute correle avec un NOMBRE de cycles plutot
//   qu'avec le temps ecoule ; (3) `ESP.getMinFreeHeap()` (plancher
//   historique de heap libre, jamais suivi jusqu'ici) ajoute aux lignes
//   `connecting to`/`failed rc=`/`[LOOPDIAG]` -- complete `free`/
//   `maxalloc` deja suivis, qui ne disent rien du pire cas atteint au fil
//   de la session. PAS ENCORE TESTE SUR MATERIEL au moment de cet ecrit.
//
// v142 - 2026-09-01 - safe-modify - BUG REEL corrige par lecture de code
//   (DECISIONS.md, "angle mort du filet de securite retour playlist", trouve
//   31/08 soir, PAS ENCORE CORRIGE jusqu'ici) : le filet
//   MQTT_OFFLINE_FALLBACK_MS (60s, repli en playlist) mesurait le temps
//   depuis le dernier mqttClient.connect() REUSSI (lastMqttConnectedMs),
//   remis a zero a CHAQUE connect() reussi -- meme si tous les subscribe()
//   qui suivent echouent. Dans le pattern deja documente (connect() reussit
//   toutes les ~89s mais les subscribe() echouent en boucle, v98/v104), ce
//   chrono n'atteignait donc jamais son seuil : le DMD pouvait rester
//   bloque a boucler sur un vieux marquee indefiniment, sans jamais
//   retomber en playlist, alors qu'aucune commande utile n'etait recue
//   depuis potentiellement des heures. Fix : nouveau g_lastMqttUsefulMs
//   (voir sa declaration complete pres de mqttTaskHandle) mis a jour
//   uniquement sur une activite MQTT reellement UTILE -- un cycle de
//   subscribe() effectivement abouti (tous les topics souscrits, pas
//   seulement TCP connect()) OU un message MQTT reellement RECU
//   (onMqttMessage()) -- le filet verifie desormais CE timestamp, pas
//   lastMqttConnectedMs (laisse en place, inchange, juste plus consulte ici
//   -- risque nul a le garder). PAS ENCORE TESTE SUR MATERIEL en conditions
//   reelles de coupure reseau prolongee au moment de cet ecrit (le pattern
//   connect-OK/subscribe-KO en boucle n'est pas trivial a reproduire a la
//   demande) -- verifie seulement par relecture de code et compilation.
//
// v141 - 2026-09-01 - safe-modify - Suite immediate de v140 : 1er episode
//   reel capture au redemarrage (10:38:33, transitoire post-boot deja
//   documente) -- SO_ERROR=0 (connexion saine du point de vue noyau/lwIP,
//   aucune erreur pendante) MAIS l'echec est survenu bien plus vite que le
//   budget imparti (900ms max), suggerant que select() lui-meme peut
//   echouer/retourner tres vite (rc<0) plutot que d'attendre un vrai
//   timeout (rc=0 apres la duree complete) -- distinction invisible
//   jusqu'ici (les 2 cas remontaient identiquement "false" cote appelant).
//   socketWritableQuick() remonte desormais son rc/errno BRUT de select()
//   (parametres optionnels), logue en lastSelectRc/lastSelectErrno dans le
//   diagnostic ECHEC. PAS ENCORE TESTE SUR MATERIEL au moment de cet ecrit.
//
// v140 - 2026-09-01 - safe-modify - Suite de v139 (voir son commentaire
//   complet) : retour utilisateur, poursuite de l'investigation racine ("
//   pourquoi le socket ne devient jamais ecrit-pret"). mqttSubscribeFast()
//   interroge desormais SO_ERROR via getsockopt() quand l'envoi echoue
//   (jamais ecrit-pret dans le budget imparti) -- erreur socket PENDANTE
//   que ni select() ni un simple EAGAIN ne remontent autrement (getsockopt
//   la lit ET la remet a zero, seul moyen standard de la voir). Objectif :
//   distinguer si lwIP/lecoyau SAIT DEJA que la connexion est morte
//   (ECONNRESET/ETIMEDOUT/autre, SO_ERROR!=0) au moment du blocage, ou si
//   le socket se pretend sain (SO_ERROR=0) sans jamais progresser -- ces 2
//   cas orientent vers des causes tres differentes (etat socket deja connu
//   du noyau vs vrai blocage sans signal visible cote applicatif, plus
//   evocateur d'un probleme interne au driver WiFi/pilote radio). PAS
//   ENCORE TESTE SUR MATERIEL (attend le prochain episode reel).
//
// v139 - 2026-09-01 - safe-modify - RESULTAT DECISIF ronde 2 (voir v138 +
//   DECISIONS.md) : heartbeat CPU0 confirme hb reel~=hb attendu pendant un
//   subscribe() bloque -- CPU0 PAS affame, vrai blocage bas niveau. Sniffer
//   paquet maison (mini_sniffer2.py, tcpdump indisponible sur RB) localise
//   PRECISEMENT le blocage : CONNECT/CONNACK(rc=0) s'echangent parfaitement,
//   puis le DMD n'emet plus RIEN (pas meme un envoi partiel) pendant ~9-10s
//   -- le 1er SUBSCRIBE ne part jamais. Cause trouvee en lisant le code
//   source du coeur Arduino-ESP32 (NetworkClient.cpp, PubSubClient::write()
//   -> _client->write() -> NetworkClient::write()) : boucle de RETRY interne
//   au coeur, WIFI_CLIENT_MAX_WRITE_RETRY=10 x WIFI_CLIENT_SELECT_TIMEOUT_US
//   =1000000 (1s) = jusqu'a 10s d'attente via select() AVANT le moindre appel
//   send() si le socket ne devient jamais "ecrit-pret" -- correspond
//   EXACTEMENT aux essai1=8.7-10s/essai2=9.9-10s mesures. Ces constantes sont
//   des #define en dur dans un .cpp du coeur (pas overridable depuis ce
//   fichier). Fix : mqttSubscribeFast() -- construit et envoie le paquet
//   MQTT SUBSCRIBE (meme format que PubSubClient::subscribe(), QoS1) via un
//   send()/select() MAISON sur le fd brut de wifiClientMqtt, budget
//   BEAUCOUP plus court (3 essais x 300ms = 900ms max au lieu de 10s) --
//   remplace les 2 appels mqttClient.subscribe() dans subscribeChecked().
//   N'ecrit dans AUCUN etat interne de PubSubClient (compteur de paquet ID
//   independant) -- le broker traite un SUBSCRIBE bien forme identiquement
//   quel que soit qui l'a construit, aucune raison que la reception cote
//   broker s'en trouve affectee. Objectif : si le socket est reellement
//   bloque, echouer en <1s au lieu de 10s -- le cycle actuel de ~89s/echec
//   contient jusqu'a ~20-30s de blocage pur dans ces 2 appels, ce fix ne
//   resout pas la cause racine (toujours inconnue, probablement un etat
//   lwIP/socket interne au driver ESP-IDF, potentiellement declenche par le
//   CONNACK retransmis observe juste avant chaque episode) mais devrait
//   accelerer tres nettement la detection d'echec et donc la reconnexion.
//   PAS ENCORE TESTE SUR MATERIEL au moment de cet ecrit.
//
// v138 - 2026-08-26 - safe-modify - Heartbeat CPU0 (diagnostic bissection
//   MQTT round 2, voir DECISIONS.md) : v137 teste sur materiel (RB1 frais,
//   scripts head v25/v33) -- resultat NEGATIF, echec subscribe() reproduit
//   des t=~100s, heap HAUT (7016-9104 libres) pendant les echecs -- infirme
//   l'hypothese heap comme cause de ce mecanisme precis. Nouvelle tache
//   FreeRTOS independante (heartbeatTask(), coeur 0 = meme coeur que
//   loop(), tick toutes les 20ms) pour trancher : le CPU0 est-il vraiment
//   bloque en syscall reseau pendant les ~9-10s de subscribe(), ou juste
//   affame/preempte par autre chose (rendu GIF, lecture SD/SPI deja connue
//   bloquante) pendant ce temps ? Le SUBDIAG existant (v129-136) mesure le
//   temps ecoule AUTOUR de l'appel, pas le temps reellement passe dans le
//   blocage lui-meme -- ne peut pas distinguer les 2 hypotheses. Compteur
//   echantillonne avant/apres chaque tentative dans subscribeChecked(),
//   logue en "hb=<ticks reels>/<ticks attendus>" sur les 3 branches (OK 1er
//   essai, OK retry, ECHEC final). Note : une contention mqttTask-vs-loop()
//   sur le meme coeur avait deja ete testee une fois (v107, 18/08, deplace
//   mqttTask() entier vers le coeur 1) -- resultat REFUTE a l'epoque (meme
//   signature de tempete), mais ce test grossier ne mesurait pas
//   directement si CPU0 stallait au moment precis d'un subscribe() -- ce
//   heartbeat le mesure enfin, directement. NON ENCORE TESTE SUR MATERIEL
//   au moment de cet ecrit.
//
// v137 - 2026-08-26 - safe-modify - Reduction heap sysCachePerLetterVals
//   (piste trouvee en bissection MQTT round 2, voir DECISIONS.md) : cette
//   allocation (ajoutee en v124 "bucket", d7e5c34) coutait 8100 octets
//   permanents (BUCKET_COUNT=27 x SYS_CACHE_MAX=300), dimensionnee sur le
//   MEME plafond que sysCacheKeys/Vals/SlowVals alors que ces 3 tableaux
//   servent a TOUT systeme connu (jusqu'a 300, marge large et deja
//   necessaire) tandis que sysCachePerLetterVals ne sert QUE le detail
//   optionnel par bucket -- un systeme au-dela du nouveau plafond degrade
//   simplement vers le flag agrege par systeme (repli deja existant et
//   deja teste, aucune regression fonctionnelle). Nouveau plafond dedie
//   BUCKET_CACHE_MAX=96 (tres large pour le nombre reel de systemes
//   RecalBox, tout en coupant l'allocation a 2592 octets, -5508 vs avant).
//   TESTE SUR MATERIEL (RB1 frais, 26/08) : resultat NEGATIF -- echec
//   subscribe() reproduit des t=~100s de navigation reelle, cascade en
//   deconnexion forcee, HEAP HAUT (7016-9104 libres) pendant tous les
//   echecs -- infirme directement l'hypothese heap pour ce mecanisme
//   precis (voir DECISIONS.md pour le detail complet). Le patch reste une
//   amelioration heap legitime en soi (aucune regression fonctionnelle
//   constatee) mais n'est plus un candidat-fix pour le bug principal.
//
// v136 - 2026-08-24 - safe-modify - DIAGNOSTIC suite (retour utilisateur :
//   motif reproduit en boucle fiable ~30-90s sous v135 -- 10 cycles
//   consecutifs identiques observes 18:04-18:13, RSSI toujours sain (-22 a
//   -34 dBm) et AUCUNE ligne "[WIFI] STA disconnected" sur toute la
//   periode -- ecarte le WiFi radio/association comme cause directe.
//   Donnees [SUBDIAG] existantes (v129/v130) montrent en plus que le
//   blocage a lieu DANS l'appel bloquant mqttClient.subscribe() lui-meme
//   (write() qui n'obtient jamais d'accuse, ~9-10s plafond par tentative),
//   PAS une consequence d'un mqttTask() qui ne tournerait pas -- distinct
//   du mecanisme deja documente v83 (gifRawPackMode=1/CMD_GAME) : le GIF
//   affiche pendant cette reproduction passait par le chemin standard (voir
//   "[GIF] open OK standard", gifRawPackMode=false), pas par le rendu par
//   jeu. Ajoute une sonde independante du cache d'etat de PubSubClient :
//   wifiClientMqtt.connected() (le WiFiClient sous-jacent expose
//   directement, ligne 3380) interroge le socket brut via recv(MSG_PEEK)
//   cote driver, PAS le simple flag _state mis en cache par PubSubClient --
//   si les deux divergent au moment du blocage, ca situe precisement quelle
//   couche detecte la mort de la connexion en premier. WiFi.status()/RSSI()
//   et heap libre ajoutes aux memes points de controle (avant essai1, apres
//   echec essai1, a l'echec final) pour verifier l'etat radio EXACT pendant
//   le blocage (pas seulement au dernier connect(), plusieurs dizaines de
//   secondes plus tot). Diagnostic pur, aucun changement de comportement.
//
// v135 - 2026-08-24 - safe-modify - Diagnostic ajoute (proposition
//   utilisateur etudiee et validee point par point : "separer strictement
//   la recuperation MQTT de la recuperation WiFi... ajouter un diagnostic
//   minimal mais decisif : raison de deconnexion WiFi, RSSI, canal") --
//   jamais capture jusqu'ici cette session, tout ce qu'on avait etait
//   indirect. WiFi.onEvent() sur ARDUINO_EVENT_WIFI_STA_DISCONNECTED
//   (capture le code wifi_err_reason_t -- dira enfin SI et POURQUOI une
//   vraie deconnexion WiFi survient, distinct du cas "emission bloquee
//   mais status()=connecte" deja confirme cote broker). RSSI+canal ajoutes
//   aux 3 points de log MQTT existants (connecting/connected/failed) pour
//   correler l'etat radio exact avec chaque tentative. Diagnostic pur,
//   aucun changement de comportement.
//
// v134 - 2026-08-24 - safe-modify - URGENT : v132/v133 (force WiFi.
//   disconnect()/begin() depuis mqttTask()) REVERTES ENTIEREMENT (retour
//   utilisateur : "on a plein de wifi reconnect mais ca ne fonctionne pas"
//   -- observe en direct : APRES le declenchement du fix, le WiFi lui-meme
//   s'est mis a decrocher reellement en boucle serree, ~5s d'intervalle,
//   alertes "No wifi" recurrentes -- situation NETTEMENT PIRE qu'avant ce
//   fix). Cause tres probable : collision entre WiFi.disconnect()/begin()
//   appeles depuis mqttTask() (coeur 0) et le meme appel deja fait par
//   maintainWiFi() (tache loop(), coeur 1) sans aucune synchronisation
//   entre les 2 -- pas documente thread-safe. Retire completement (les 2
//   sites, plus les variables/constantes devenues inutilisees) -- seul le
//   mqttClient.disconnect() (niveau MQTT/socket, deja existant avant v132,
//   aucun risque de concurrence WiFi) subsiste. v131 (WiFi.setSleep(false)
//   reapplique dans maintainWiFi() ELLE-MEME, un seul point d'appel,
//   aucune concurrence) reste en place, non concerne par ce revert. Voir
//   DECISIONS.md pour le detail complet.
//
// v133 - 2026-08-24 - safe-modify - v132 ETENDU (retour utilisateur : "le
//   dmd est en rc -2" -- persiste plusieurs minutes AVANT MEME d'atteindre
//   l'etape subscribe, donc le filet v132 axe sur
//   consecutiveSubscribeFailCycles ne peut structurellement rien pour ce
//   cas precis, jamais atteint). Meme dernier recours (WiFi.disconnect()/
//   begin()/setSleep(false)) ajoute pour le cas ou mqttClient.connect()
//   lui-meme echoue de facon soutenue (rc=-2/-4) -- declenche par une DUREE
//   (WIFI_FORCE_RESET_CONNECT_FAIL_MS=90s, ~6 tentatives a MQTT_RETRY_MS=
//   15s) plutot qu'un nombre de cycles, puisque ce cas n'incremente aucun
//   compteur de cycles dedie existant.
//
// v132 - 2026-08-24 - safe-modify - BUG REEL confirme en direct (retour
//   utilisateur : "il se connecte bien au boot mais jamais a la RB" --
//   coince en boucle "3 subscribe() en echec" sans jamais atteindre une
//   connexion saine, meme apres un power-cycle physique complet, meme
//   signature exacte des blocages ~10s que celle chassee toute la soiree,
//   voir DECISIONS.md). Le cycle de recul existant (mqttClient.disconnect()
//   + backoff progressif, v98/v104) reste au niveau MQTT/socket seul -- ne
//   force jamais de reinitialisation WiFi complete. Ajoute : au-dela de
//   WIFI_FORCE_RESET_AFTER_SUBSCRIBE_FAIL_CYCLES cycles consecutifs, force
//   un vrai cycle WiFi.disconnect()/begin()/setSleep(false) (meme motif
//   que maintainWiFi()) en plus du disconnect MQTT existant -- dernier
//   recours quand le niveau MQTT seul ne suffit jamais a se debloquer.
//
// v131 - 2026-08-24 - safe-modify - Piste WiFi power-save reprise (retour
//   utilisateur : reprendre les recherches sur ce sujet) : WiFi.setSleep
//   (false) (fix documente Espressif pour exactement ce symptome -- TX
//   bloque pendant plusieurs secondes, radio endormie jusqu'au prochain
//   DTIM) etait deja pose une fois au tout premier boot, mais JAMAIS
//   reapplique apres un WiFi.disconnect()+WiFi.begin() -- ni dans
//   maintainWiFi() (reconnexion WiFi en cours d'uptime), ni dans les
//   retries de la boucle de connexion initiale. WiFi.disconnect() peut
//   reinitialiser cet etat cote driver (meme famille de bug deja identifie
//   et corrige pour l'IP fixe, qui elle etait deja reappliquee). Reapplique
//   aux 2 endroits. PAS CONFIRME comme LA cause exacte du probleme
//   keepalive/emission chasse toute la soiree (aucun WiFi.status()!=
//   WL_CONNECTED observe pendant les episodes, mais l'etat power-save reel
//   n'est pas observable depuis l'API Arduino) -- fix a cout nul, applique
//   par coherence/prudence. Voir DECISIONS.md pour le detail complet de
//   l'enquete.
//
// v130 - 2026-08-24 - safe-modify - DIAGNOSTIC suite : v129 mesure sur
//   materiel confirme que les 2 premiers subscribe() apres connect()
//   bloquent chacun ~9-10s SUR CHAQUE tentative (pas une lenteur broker qui
//   repond tard -- une ecriture qui attend un accuse jamais recu), le 3e
//   echouant instantanement (4/0ms). Ajoute ici : etat connected() juste
//   AVANT chaque tentative de subscribe, pour voir si la connexion est deja
//   tombee cote client avant meme d'ecrire.
//
// v129 - 2026-08-24 - safe-modify - DIAGNOSTIC (pas un fix) : le fix v128
//   (delay(1)) n'a EU AUCUN EFFET mesurable sur le cycle de deconnexion
//   "3 subscribe() en echec" -- verifie en direct, intervalle connect->echec
//   quasi identique (~38.8s) avant ET apres, sur des contenus differents --
//   invalide l'hypothese "contention SD/rendu rawpack" du v128. Timing fin
//   ajoute par tentative de subscribe() (voir subscribeChecked()) pour voir
//   EXACTEMENT ou passe le temps au lieu de continuer a deviner.
//
// v128 - 2026-08-24 - safe-modify - Deconnexions MQTT courtes pendant la
//   veille gameclip (retour utilisateur : "on a ce probleme depuis les
//   ajouts", confirme en direct -- subscribe() en echec observe 12min apres
//   un boot RB1, en pleine sequence gameclip 30s). Cause trouvee : les 2
//   boucles d'attente inter-frames (case MODE_PLAYLIST et case MODE_GIF)
//   utilisaient delay(0) (~taskYIELD(), quasi aucun temps rendu a
//   l'ordonnanceur) -- gifRawPackMode=1 (rendu marquee par jeu, sollicite en
//   continu par gameclip/demo depuis le cablage veille de cette session,
//   auparavant reserve a une vraie partie jouee) fait un SD.read() a CHAQUE
//   frame via drawGifRaw565Frame(), dont le propre commentaire (deja present
//   avant cette session) documente ce point precis comme "le point de
//   contention le plus frequent... deadlock mqttTask/LWIP". delay(0)->
//   delay(1) aux 2 sites (vrai yield d'au moins 1 tick) -- n'affecte pas la
//   duree totale d'attente ni la fluidite visible, laisse une fenetre reelle
//   au traitement WiFi/LWIP pendant les lectures SD repetees. Voir
//   DECISIONS.md pour le detail complet de l'enquete.
//
// v127 - 2026-08-24 - safe-modify - broadcastFeatureStatus() : methode
//   ENTIEREMENT REVUE (retour utilisateur explicite, meme demande que v126 :
//   "la methode est a revoir", pas juste un patch). Validation live du
//   garde v126 la nuit meme : 3 troncatures reelles observees sur le
//   broker (ex. "2;dwell_seconds=3"), toujours meme signature (prefixe de
//   longueur variable perdu, suffixe intact) -- compatible avec un echec
//   de reallocation en cours d'une longue chaine de ~20 concatenations
//   String. Remplace par un buffer FIXE sur la pile (snprintf) -- ZERO
//   allocation heap pour construire ce message, supprime le mecanisme
//   suspecte a la racine plutot que de continuer a le contourner apres
//   coup. Garde de sanite v126 conservee en filet de securite
//   complementaire (cout negligeable). Voir le commentaire complet pres de
//   la fonction pour le detail.
//
// v126 - 2026-08-23 - safe-modify - BUG REEL RECURRENT corrige (retour
//   utilisateur explicite : "souci rencontre de multiples fois... la
//   methode est a revoir pour le transfert des reglages") :
//   broadcastFeatureStatus() (marquee/status/features, topic retenu lu par
//   dmd_score.sh cote RB pour savoir quels panneaux hiscore/info/
//   description/RA afficher) pouvait publier une valeur TRONQUEE -- confirme
//   en direct sur materiel : la valeur RETENUE sur le broker elle-meme
//   etait deja tronquee ("2;dwell_seconds=3" au lieu des 11 champs
//   complets), pas seulement une corruption du cache local du script RB.
//   Consequence reelle observee : TOUS les panneaux info/description
//   disparaissaient d'un coup, sur TOUS les jeux, jusqu'a republication
//   manuelle de la valeur correcte. Cause racine exacte non confirmee avec
//   certitude (suspect : concatenation String sous pression heap, ce point
//   du code tourne juste apres un connect() MQTT reussi). Garde de sanite
//   ajoute AVANT le publish (startsWith/longueur minimale) : n'envoie
//   jamais une valeur visiblement cassee. Complement cote RB : dmd_score.sh
//   v30 rejette aussi tout message incomplet a la reception (cache existant
//   conserve plutot qu'ecrase par du contenu douteux) -- defense sur les 2
//   bouts de la chaine, la cause exacte de la troncature restant a
//   confirmer avec certitude si elle se reproduit malgre ces gardes.
//
// v125 - 2026-08-23 - safe-modify - RETRO_VERSION (splash boot, ecran
//   physique du DMD) passee de "Raw565 Ed. devCORE0" a "Raw565 Ed. dev13"
//   (retour utilisateur, etiquette de build informative uniquement, aucun
//   changement de comportement).
//
// v124 - 2026-08-23 - safe-modify - Chantier "bucket" : flag "lent" (L,
//   declenche l'ecran masque d'attente pendant le chargement d'un jeu)
//   calcule et stocke PAR SOUS-DOSSIER ALPHABETIQUE (bucket, A..Z/#) au
//   lieu de PAR SYSTEME ENTIER -- penalisait inutilement un sous-dossier
//   peu peuple des qu'un AUTRE sous-dossier du meme systeme faisait
//   depasser le seuil au total agrege. Porte depuis le worktree
//   dev-slow-flag-per-bucket (firmware v37, jamais merge ni teste sur
//   materiel reel -- compile seulement) vers dev-core-reassignment,
//   adapte a l'etat actuel du fichier (divergence significative depuis
//   le point de depart de cette branche dev, tout le travail hi-score/
//   resync/alertes de cette session n'existait pas encore cote bucket) :
//   - Nouvelles structures : BUCKET_COUNT=27, BUCKET_LETTERS[]=
//     "#ABCDEFGHIJKLMNOPQRSTUVWXYZ" (doit rester synchro avec LETTERS
//     cote RecalBoxDMD_tool.py), sysCachePerLetterVals[SYS_CACHE_MAX][27]
//     (heap, malloc dans setup() a cote des autres tableaux sysCache*).
//   - systems_cache.dat gagne un 4e champ optionnel (27 caracteres
//     'L'/'N', ordre BUCKET_LETTERS) : "<val> <sysName> <slowFlag>
//     <bucketFlags27>". Retrocompatibilite dans les 2 sens (comme le
//     plan d'origine) : un firmware NON MODIFIE qui lit un fichier a 4
//     champs continue de fonctionner (charAt(0) sur le 3e champ, ignore
//     silencieusement le 4e) ; un firmware MODIFIE qui lit un ANCIEN
//     fichier a 2/3 champs bascule automatiquement en repli sur le flag
//     systeme agrege pour tous les buckets. Validation par caractere (un
//     octet isole invalide/corrompu ne casse que ce bucket-la).
//   - Nouvelles fonctions : bucketLetterForFilename(fname), sysBucketSlowFlag
//     (sysName, bucketLetter) (lookup par bucket avec repli sur
//     sysCacheSlowVals[i]) -- celle-ci appelle desormais aussi
//     ensureSysDefaultCacheLoaded() (mecanisme de chargement paresseux
//     v43, posterieur au plan d'origine cote bucket -- absent de la
//     branche dev source, ajoute ici pour rester coherent avec
//     sysDefaultType()/sysDefaultSlowFlag()).
//   - 2 call sites mis a jour (les seuls existants, verifie identiques a
//     ceux de la branche source) : CMD_GAME et drawPng(). Logs Serial
//     enrichis d'un champ "bucket=".
//   - BUG REEL EVITE (trouve en portant, absent de la branche source) :
//     buildSysDefaultCache() (repli firmware, emprunte UNIQUEMENT si
//     systems_cache.dat est absent au boot) ne calcule aucune donnee par
//     bucket (decision actee, comme dans le plan d'origine) -- MAIS sans
//     initialiser sysCachePerLetterVals pour ces entrees, celui-ci
//     restait de la memoire heap NON INITIALISEE (malloc, pas calloc)
//     jusqu'au prochain reboot (loadSysDefaultCache() memset scorrectement
//     a '?' sur un fichier a 3 champs, mais ce chemin de repli n'appelle
//     jamais loadSysDefaultCache()) -- sysBucketSlowFlag() aurait pu lire
//     un octet parasite egal par hasard a 'L'/'N'. Fix : memset('?', ...)
//     explicite ajoute dans buildSysDefaultCache(), meme sentinel que le
//     parseur.
//   - Cote outil PC : voir changelog RecalBoxDMD_tool.py (meme plan,
//     seuil par defaut ramene de 5000 a 800 -- voir RecalBoxDMD_prefs.py
//     v8/RecalBoxDMD_GUI.py v50, retour utilisateur explicite : le 5000
//     n'avait de sens que pour l'ancien calcul par systeme entier).
//
// v123 - 2026-08-23 - safe-modify - Resynchro RB au demarrage/reconnexion
//   (retour utilisateur : verifier que le DMD ne repasse pas en playlist
//   locale alors qu'un jeu tourne reellement -- diagnostic complet dans
//   DECISIONS.md). marquee/cmd/ingame REABONNE (retire en v104 avec le
//   sous-systeme hi-score overlay, mais marquee.sh continuait de le publier
//   fidelement en retenu -- canal mort cote firmware jusqu'ici) : nouveau
//   booleen g_recalboxInGame, simple etat courant (pas un g_pendingX, pas de
//   redessin associe). Utilise en 2e ligne de defense dans CMD_DEFAULT : un
//   "default" recu alors que g_recalboxInGame est vrai est ignore au lieu de
//   faire basculer le marquee en playlist. Le vrai fix est cote script RB
//   (marquee.sh v17, handler start) : voir son changelog -- il forcait
//   "default" sans condition a chaque (re)demarrage du script (reboot RB OU
//   simple crash/relance ES en jeu), sans jamais verifier si une partie
//   etait reellement en cours (Action=rungame dans es_state.inf, jamais lu
//   jusqu'ici par ce script).
//
// v122 - 2026-08-23 - safe-modify - Alertes connectivite (retour
//   utilisateur) : (1) duree d'affichage des 3 alertes (verte "RecalBox
//   connectee", orange "hors ligne", rouge "pas de wifi") ramenee de 7s a
//   5s (NO_WIFI_ALERT_DISPLAY_MS et MQTT_WAITING_MIN_DISPLAY_MS, 7000->5000) ;
//   (2) texte "RecalBox connectee :)" passe de blanc a vert
//   (drawRecalboxConnectedOverlay(), 255,255,255 -> 0,255,0). Purement
//   cosmetique/timing, aucun changement de logique de declenchement.
//
// v121 - 2026-08-22 - safe-modify - (1) SHUFFLE_ENABLED remis a true : le
//   coupe-circuit anti-rafale de marquee.sh (v13, seuil=10/s) est reactive
//   cote RB et republie donc "!SHUFFLE" en rafale de navigation, or ce flag
//   etait reste a false (desactivation temporaire du 2026-08-19) -- l'echec
//   gracieux predit par le commentaire de v109 (repli sur default.png) ne
//   se produisait pas comme attendu : ecran NOIR signale par l'utilisateur
//   au lieu du GIF shuffle pendant la navigation rapide. (2) Lignes de
//   l'ecran DESCRIPTION CENTREES horizontalement au lieu d'alignees a
//   gauche (retour utilisateur explicite), largeur calculee via la somme
//   des avances TomThumb reelles de chaque ligne.
// v120 - 2026-08-22 - safe-modify - Score ALIGNE A DROITE dans le rendu
//   generique nom/score (retour utilisateur explicite : "aligner les
//   scores a droite de l'ecran car la ils se decalent en fonction de la
//   longueur des noms" -- visible surtout sur le classement RB CHALLENGE,
//   plusieurs rangs empiles avec des noms de longueurs tres variables).
//   Position du score desormais calculee depuis le BORD DROIT de l'ecran
//   (RAW565_W - longueur_score*6 - 1) au lieu de juste apres le nom --
//   applique aux 2 rendus qui partagent cette convention (rang generique
//   dans drawScoreScreen(), et rang 2 de l'ecran hi-score special). Repli
//   sur la fin du nom si le score deborderait a gauche (defense en
//   profondeur, ne devrait pas arriver avec les noms deja tronques cote
//   RB).
//
// v119 - 2026-08-20 - safe-modify - 2 ajustements suite au 1er retour
//   utilisateur sur v118 : (1) espacement inter-caractere DESCRIPTION
//   reduit ("reduie l'espace entre les lettre un petit peu") -- le +1px
//   manuel ajoute en v118 au-dela de l'avance native TomThumb est retire ;
//   (2) couleur DESCRIPTION FIXEE en gold ("on garde la couleur gold pour
//   le texte") -- remplace le test A/B blanc/or temporaire de v118. Voir
//   drawScoreScreen()/isDescriptionScreen.
//
// v118 - 2026-08-20 - safe-modify - Org_01 (v117) RETIRE suite au retour
//   utilisateur ("cette police semble avoir un espacement entre les mots
//   important et ca rompt avec le style general") -- retour a TomThumb
//   (v114) avec 2 ameliorations de lisibilite tentees ("essaye
//   d'ameliorer la police thumb") : espacement inter-caractere elargi
//   manuellement (dessin caractere par caractere, nouvelle fonction
//   tomThumbCharAdvance()) + rendu tout en MAJUSCULES. Test A/B temporaire
//   ajoute a la demande de l'utilisateur (alternance blanc/or par ligne
//   de contenu, "pour voir la difference de facilite de lecture") --
//   tranche en v119 (voir ci-dessus).
//
// v117 - 2026-08-20 - safe-modify - 2 ajustements suite au 1er retour
//   utilisateur sur v114-v116 : police DESCRIPTION Org_01 essayee a la
//   place de TomThumb ("un peu dure a lire") ; couleur titleColor rendue
//   plus vive ("elle se rapproche trop du blanc") -- bleu-violet sature
//   (90,90,255) au lieu du cyan pale (120,220,220).
//
// v116 - 2026-08-20 - safe-modify - BUG REEL corrige (retour utilisateur :
//   "la page 2 hi-score n'a pas son titre") -- le titre doit PERSISTER sur
//   toutes les pages d'un meme contenu (regle deja actee pour INFOS/
//   DESCRIPTION). Le titre "HI-SCORE" est desormais envoye sur les 2 pages
//   (dmd_score.sh v12) ; la distinction page1/page2 se fait maintenant sur
//   le CONTENU (rest commence par "1 " = rang 1 present = page 1) plutot
//   que sur le titre (etait auparavant vide sur la page 2 specifiquement
//   pour eviter de declencher le rendu special "rang 1 en gros").
//
// v115 - 2026-08-20 - safe-modify - Palette de couleurs UNIFIEE entre tous
//   les ecrans MODE_SCORE (retour utilisateur explicite : "unifie les
//   couleurs des differents elements entre les tableaux" + "le titre ne
//   doit pas avoir la meme couleur que les sous-titres/le texte --
//   actuellement les scores sont de la meme couleur que le titre") :
//   nouvelle couleur dediee titleColor pour TOUS les titres (etait 'gold',
//   partagee a tort avec les scores) ; INFOS bascule sur le meme motif
//   white(libelle)/gold(valeur) que hi-score(nom/score) au lieu de sa
//   propre palette dediee -- 3 roles coherents partout desormais
//   (titre/libelle/valeur), sauf le rang 1 (couleur d'emphase deliberee,
//   inchangee).
//
// v114 - 2026-08-20 - safe-modify - Police compacte TomThumb (3x5px,
//   Adafruit_GFX_Library) pour l'ecran DESCRIPTION -- demande utilisateur
//   explicite : "reduire la taille des caracteres du contenu de
//   descriptions pour afficher plus de texte par ligne" -- ~4px/caractere
//   au lieu de 6px, ~30 caracteres/ligne au lieu de ~21 (WRAP_WIDTH ajuste
//   en consequence cote dmd_score.sh v11). Positionnement adapte (ligne de
//   base, pas coin superieur-gauche). N'affecte QUE l'ecran DESCRIPTION --
//   hi-score/infos/titre restent sur la police classique.
//
// v113 - 2026-08-20 - safe-modify - Page hi-score corrigee suite au 1er
//   test reel de v112 : "le rang 1 doit etre affiche en taille 2 [ligne],
//   pas sur 2 lignes, le titre a disparu". Titre "HI-SCORE" restaure
//   (retire par erreur en v111 lors de la simplification "1 page avec
//   rang 1 plus gros") ; rang 1 desormais sur UNE SEULE ligne en taille 2
//   (nom+score ensemble) au lieu de nom taille 1 + score taille 2 sur 2
//   lignes distinctes.
//
// v112 - 2026-08-20 - safe-modify - 2 corrections de rendu suite au 1er
//   test reel du fix currentMode (v111) :
//   (1) BUG REEL corrige : currentMode = MODE_SCORE manquant (perdu
//   pendant la restructuration v111 pour le prefixe "@ms|") -- le texte se
//   dessinait bien un instant mais currentMode ne changeait jamais,
//   laissant loop() continuer a redessiner la frame suivante du marquee
//   par-dessus des l'iteration suivante ("flash" d'une seule frame
//   rapporte par l'utilisateur, confirme via un detecteur generique de
//   transition qui ne loguait JAMAIS de changement malgre un texte
//   visible). Root cause identifiee par l'utilisateur lui-meme ("le
//   rawpack continue a etre lu normalement, pas de redemarrage de
//   l'animation") avant meme la confirmation par instrumentation.
//   (2) Palette INFOS corrigee : "chaque ligne a une couleur c'est pas
//   bon, garde les sous-titre d'une couleur et le texte d'une autre" --
//   remplace la rotation 3 couleurs/ligne par un split libelle/valeur
//   coherent (2 couleurs fixes, coupe au premier ":").
//   (3) Ecran DESCRIPTION corrige : "ya des mots qui sont de la meme
//   couleur que le titre, enleve ca (dernier mot de chaque ligne)" --
//   tombait a tort dans le rendu generique hi-score (split au dernier
//   espace, dernier mot en or comme un score) -- rendu dedie ajoute,
//   1 seule couleur, aucun split.
//
// v111 - 2026-08-20 - safe-modify - 3 ajouts a drawScoreScreen()/CMD_SCORE,
//   demande utilisateur explicite en reponse au constat "hi-score tronque a
//   3/5 rangs, description/infos inutilisables (pas de retour a la ligne)" --
//   AUCUN etat/timing anime introduit (chaque appel reste un rendu statique
//   independant, coherent avec la philosophie "DMD bete" v110) :
//   (1) Duree d'affichage PAR MESSAGE optionnelle -- prefixe "@<ms>|" en
//   tete du payload CMD_SCORE (SCORE_DURATION_OVERRIDE_MIN/MAX_MS, bornes
//   500-15000ms), lit par dmd_score.sh v6 pour un "scroll bete" pagine
//   cote script (contenu trop long pour 4 lignes = plusieurs pages
//   statiques envoyees en remplacement l'une de l'autre, PAS de defilement
//   firmware). Sans prefixe, comportement inchange (SCORE_DISPLAY_DURATION_MS).
//   (2) Hi-score : rang 1 mis en valeur -- nom taille normale + SCORE en
//   gros (taille 2) et couleur dediee (orange, distincte de l'or standard),
//   rang 2 en dessous en taille normale (8+16+8=32px, tient exactement).
//   Plus de titre "HI-SCORE" affiche a part (consomme comme marqueur
//   uniquement -- gagne la place pour le rang 2). Declenche uniquement si
//   le titre du payload vaut exactement "HI-SCORE" ET qu'il y a du contenu
//   apres -- une page de continuation (titre VIDE, rangs 3/4/5) tombe
//   naturellement dans le rendu generique inchange.
//   (3) Palette dediee pour les ecrans INFOS (titre == "INFOS") : 3
//   couleurs en rotation par ligne (bleu clair/vert/ambre) au lieu du
//   split nom/score generique (n'avait pas de sens pour un format "Label:
//   valeur") -- nouvelle palette dessinee ici, l'ancien systeme
//   (startGameInfoOverlay(), retire en v104) etant introuvable dans
//   l'historique git malgre recherche approfondie.
//
// v110 - 2026-08-19 - safe-modify - CMD_SCORE reintroduit, version "DMD
//   bete" (demande utilisateur explicite, apres diagnostic du bug
//   CMD_STARTCLIP fantome sur l'autre worktree dev-mame-score-mqtt-bridge --
//   voir memoire projet project_core_reassignment_rb_script_mismatch) :
//   CMD_GAME/l'affichage du jeu restent 100% INCHANGES, geres par le DMD
//   exactement comme avant (aucune nouvelle dependance ajoutee a ce chemin).
//   Le score est ajoute en PUR PASSIF par-dessus : nouveau topic
//   marquee/cmd/score, nouveau MODE_SCORE d'affichage plein ecran (4 lignes,
//   parsees sur "|"), utilise le slot pendingCmd generique deja existant
//   (comme avant le retrait v104 -- perte occasionnelle sous rafale
//   deja acceptee, le score n'est jamais "ce qui doit etre affiche" a la
//   difference de default/system/game qui ont leurs slots dedies). AUCUNE
//   dependance au canal marquee/event/CMD_STARTCLIP/CMD_RESUMESYS (deja
//   presents avant ce commit, non touches ici) -- pas de garde
//   g_inGameMarquee/Event-topic re-introduit, cause structurelle exclue.
//   Garantie anti-blocage demandee explicitement par l'utilisateur : retour
//   AUTOMATIQUE au jeu apres SCORE_DISPLAY_DURATION_MS (timer 100% LOCAL au
//   DMD, ne depend d'AUCUN message RB ulterieur) -- si le script RB qui
//   publie le score meurt/retarde/echoue, le DMD ne reste JAMAIS bloque sur
//   un ecran de score perime, il revient de lui-meme au jeu.
//
// v104 - 2026-08-17 - safe-modify - BUG REEL confirme sur materiel EN DIRECT
//   (observation utilisateur : "reconnection validee ds le serial mais
//   fausse sur le dmd, pas de reaction au changement de jeu") : la
//   deconnexion forcee (v94/v98) n'avait AUCUN recul -- log confirme : TCP
//   se reconnecte vite (broker local, ~14ms, connexion reellement saine a
//   CE niveau), mais les subscribe() echouent A NOUVEAU sur cette connexion
//   fraiche ~19s plus tard (meme cause sous-jacente que le rc=-4/-2 deja
//   documente, non resolue), re-declenchant la meme deconnexion forcee --
//   boucle infinie toutes les ~39s observee, jamais d'etat stable ou les
//   souscriptions tiennent, DMD jamais reellement abonne a rien malgre
//   "connected" affiche en boucle. Fix : compteur de cycles d'echec
//   consecutifs (consecutiveSubscribeFailCycles), recul progressif
//   (5s x compteur, plafonne a 60s) avant de retenter apres une
//   deconnexion forcee -- reinitialise a 0 des qu'un cycle complet
//   reussit (souscriptions OK). PAS ENCORE VALIDE sur materiel au moment
//   d'ecrire cette entree.
//
// v103 - 2026-08-17 - safe-modify - RESOLUTION du mystere documente en v99/
//   v102 ("CMD_GAME/CMD_SYSTEM silencieux specifiquement post-reconnexion") :
//   inWaitingGrace (fenetre de grace 1.5s, g_mqttWaitingUntilMs, re-armee a
//   CHAQUE reconnexion via CMD_WAITING_MQTT, pas juste au 1er boot) filtrait
//   ENCORE system/game -- alors que "default" avait deja ete explicitement
//   retire de ce meme filtre en v45 pour EXACTEMENT la meme raison ("un
//   message RETENU reflete toujours le dernier etat REEL connu de RB,
//   jamais faux en soi"), argument qui s'applique identiquement a
//   system/game (juste oublies lors de ce fix v45, ou lors du refactor v96/
//   v97 qui a introduit les slots dedies). Preuve : reproduit plusieurs
//   fois (karatour, PUIS le MEME jeu "ctribe" observe echouant silencieux
//   la 1ere fois dans la rafale post-reconnexion, PUIS reussissant
//   parfaitement (log [DIAG] complet) quelques dizaines de secondes plus
//   tard hors rafale, sur le MEME boot). Fix : system/game retires du
//   filtre inWaitingGrace, meme traitement que default depuis v45.
//   PAS ENCORE VALIDE sur materiel au moment d'ecrire cette entree.
//
// v102 - 2026-08-17 - safe-modify - Test empirique approfondi (demande
//   utilisateur : "desactive plus profondement overlay", "pas que
//   l'affichage") : score/game_info/achievement ne sont plus stockes DU
//   TOUT a la reception (CMD_SCORE/CMD_GAME_INFO/CMD_ACHIEVEMENT) -- avant,
//   seul l'affichage etait bloque (scoreEnabled/gameInfoEnabled/
//   achievementEnabled=false) ou, pour game_info, seul le champ DESCRIPTION
//   etait filtre (v96-v99) -- desormais rejet complet, aucune allocation/
//   copie String, juste un log de reception (longueur seule). Objectif :
//   isoler si la RECEPTION seule (sans stockage ni affichage) contribue a
//   l'instabilite MQTT observee. A RETIRER (revenir au stockage normal +
//   conditions scoreEnabled/gameInfoEnabled/achievementEnabled) une fois le
//   test conclu. PAS ENCORE VALIDE sur materiel au moment d'ecrire cette
//   entree.
//
// v101 - 2026-08-17 - safe-modify - BUG REEL confirme sur materiel EN DIRECT
//   (observation live utilisateur + confirmation log) : connexion "zombie"
//   -- silence total >2min30, aucune tentative de reconnexion, ecran DMD
//   fige sur "RB connectee" -- mqttClient.connected() restait true (TCP a
//   moitie mort, pair disparu sans FIN/RST propre). Aucun garde-fou
//   existant (v94, verifie seulement au moment du connect()) ne peut
//   detecter un silence qui s'installe plus tard en cours de session.
//   Cause racine trouvee : mqttClient.setKeepAlive(60) (60s, sans
//   justification documentee dans le code, tres au-dessus des 15s par
//   defaut de la librairie) rendait le SEUL mecanisme capable de detecter
//   ce cas (keepalive PINGREQ/PINGRESP interne de PubSubClient) beaucoup
//   trop lent -- ~1.5-2x ce delai (90-120s+) avant meme de COMMENCER une
//   vraie reconnexion, coherent avec les silences de plusieurs minutes
//   observes plusieurs fois ce soir. Fix : setKeepAlive(15) (retour au
//   defaut librairie) -- cout reseau negligeable, detection ~4x plus
//   rapide.
//   EN PLUS (meme version, demande utilisateur) : test empirique -- overlay
//   COMPLETEMENT desactive a l'affichage (score+game_info force false a la
//   lecture de config.ini quelle que soit sa valeur reelle -- A RETIRER une
//   fois le test conclu -- achievement via son nouveau toggle, voir
//   ci-dessous). Objectif : verifier si la stabilite MQTT s'ameliore sans
//   AUCUNE activite overlay (heap/CPU).
//   Nouveau toggle web "achievementEnabled" (ACHIEVEMENT_ENABLED dans
//   config.ini, meme pattern que scoreEnabled/gameInfoEnabled v86) --
//   RetroAchievements n'avait jusqu'ici aucune option de desactivation.
//   Defaut false (comme les 2 autres a leur introduction) -- couvre aussi
//   de facto le test empirique ci-dessus pour ce 3e volet de l'overlay.
//   PAS ENCORE VALIDE sur materiel au moment d'ecrire cette entree.
//
// v100 - 2026-08-17 - safe-modify - 8e CRASH REEL confirme sur materiel (hash
//   ELF verifie + addr2line, reproduit 2x d'affilee) en testant v99 : crash
//   COMPLETEMENT DIFFERENT de tous les precedents cette session -- pas dans
//   notre code, mais DANS le driver WiFi d'ESP-IDF lui-meme (timer_task()
//   interne -> ieee80211_timer_process()/pp_timer_process() -> wifi_log()
//   tente d'ecrire un log diagnostique interne -> esp_log_write() -> ecriture
//   console/UART -> lock_init_generic() (1ere init du verrou recursif stdio)
//   -> echec -> abort()). Meme plateau heap bas que le reste de la session
//   (free=5196-5228 juste avant). Aucun try/catch possible (code C d'ESP-IDF,
//   pas d'exceptions). Fix : esp_log_level_set("wifi", ESP_LOG_NONE) tout au
//   debut de setup(), avant toute init WiFi -- si wifi_log() ne tente jamais
//   d'ecrire, ce chemin de code entier n'est plus emprunte. Pratique standard
//   en production ESP32, aucun risque fonctionnel (n'affecte que les logs
//   internes du driver, pas nos Serial.println()). PAS ENCORE VALIDE sur
//   materiel au moment d'ecrire cette entree.
//
// v99 - 2026-08-17 - safe-modify - Symptome recurrent observe sur materiel
//   MEME apres le fix v97 (slots dedies default/system/game/ingame) :
//   "RB connectee" + logo generique repete en boucle (confirme sur le log --
//   PNG-RAW redessine /systems/_defaults/default.raw565 toutes les ~17s) au
//   lieu du marquee du jeu reel, ET un overlay game_info vide/"0 car." pour
//   un payload dont l'utilisateur a confirme (log brut) qu'un champ INFOS
//   substantiel etait bien publie -- rentre dans l'ordre plus tard, "avec la
//   reconnexion suivante". Diagnostic de parsing ajoute (verification :
//   relecture manuelle du filtre DESCRIPTION ne revele aucun bug logique
//   evident) + hypothese plus probable retenue : game_info n'etait PAS
//   protege par le fix v97 (seuls default/system/game/ingame l'etaient),
//   donc toujours susceptible d'etre perdu par ecrasement de pendingCmd dans
//   la meme rafale post-reconnexion -- coherent avec "arrive avec la
//   reconnexion suivante" (une rafale ulterieure, moins chargee, a fini par
//   laisser passer un message game_info non ecrase). Fix : game_info recoit
//   desormais aussi son slot dedie (g_pendingGameInfo+Arg), meme mecanisme
//   que les 4 precedents. CMD_GAME_DEBUG_LOGS reactive en parallele pour
//   confirmer directement (au prochain cycle) si CMD_GAME lui-meme est bien
//   recu/traite pour un jeu qui reste bloque sur le fallback. PAS ENCORE
//   VALIDE sur materiel au moment d'ecrire cette entree.
//
// v98 - 2026-08-17 - safe-modify - 6e CRASH REEL confirme sur materiel (hash
//   ELF verifie + addr2line) en testant v97 : abort() MEME cause que les
//   crashes deja corriges en v91/v95 (double-echec d'allocation dans
//   getNextGif()->getNextGifRandom()->SD.open(), non rattrapable), mais un
//   3e site d'appel DIFFERENT, jamais repere avant -- dans la boucle de frame
//   MODE_GIF de loop() elle-meme (prefetch du GIF suivant PENDANT la lecture
//   du GIF courant, ligne ~7804), distinct des 2 deja proteges dans
//   openNextGif(). Fix : meme seuil dedie PREFETCH_NEXT_GIF_MIN_HEAP=8000
//   (v95), remonte en portee fichier pour etre partage entre les 2 sites.
//   Verification faite : plus aucun appel non protege a getNextGif() dans
//   tout le fichier (3 sites au total, tous couverts).
//   VALIDATION PARTIELLE en cours de test sur materiel : ce crash n'est plus
//   reproduit, mais a permis d'observer un autre defaut confirme du fix v94
//   (deconnexion forcee sur trop d'echecs subscribe()) : le check du seuil
//   ne s'executait qu'APRES les 15 tentatives sequentielles -- observe 8
//   echecs/15 avant declenchement, soit ~2min40 avant que la deconnexion
//   forcee agisse, perdant une bonne partie du gain de reactivite vise.
//   Fix additionnel (meme version) : boucle avec sortie anticipee des que le
//   seuil (3) est atteint, au lieu d'attendre la fin des 15.
//   7e CRASH REEL confirme sur materiel pendant ce meme test (hash ELF
//   verifie + addr2line) : 4e site distinct de la MEME famille (double-echec
//   d'allocation SD.open()->make_shared<VFSFileImpl>), cette fois DANS
//   openGif() lui-meme (aucun garde-fou avant), appele par CMD_GAME pour
//   charger le VRAI marquee du jeu (observe juste apres un reveil RB). Un
//   seuil heap (comme PREFETCH_NEXT_GIF_MIN_HEAP) a ete envisage PUIS
//   ECARTE : verification sur le log reel, maxalloc=4596 (plateau NORMAL)
//   juste avant CE crash, IDENTIQUE a des dizaines d'ouvertures REUSSIES la
//   meme session -- un seuil a 8000 aurait bloque le chargement du marquee
//   la plupart du temps (regression majeure), maxalloc n'etant pas un
//   predicteur fiable pour cette allocation precise. Fix retenu : openGif()
//   renomme en openGifImpl() (logique inchangee), nouveau wrapper openGif()
//   (meme signature/defauts) l'appelle dans un try/catch (meme technique
//   deja etablie pour getNextGifRandom(), v78) -- n'empeche pas le cas du
//   double-echec total (rare, non rattrapable par le C++ runtime), mais
//   capture le cas plus frequent d'un echec isole, sans aucun risque de
//   regression fonctionnelle. PAS ENCORE VALIDE sur materiel au moment
//   d'ecrire cette entree.
//
// v97 - 2026-08-17 - safe-modify - BUG REEL confirme sur materiel (diagnostic
//   via CMD_GAME_DEBUG_LOGS, cf. v96) : pendingCmd (slot unique partage par
//   TOUTES les commandes MQTT) perdait silencieusement "game" quand un AUTRE
//   type de commande (ex. "game_info", ~0.2s plus tard) l'ecrasait avant que
//   loop() ait eu l'occasion de le consommer -- confirme : aucun log [DIAG]
//   (pourtant inconditionnel avec CMD_GAME_DEBUG_LOGS actif) pour le message
//   "game" perdu, alors que game_info/ingame arrives juste apres etaient
//   bien traites. Explique le symptome observe (question utilisateur) : le
//   marquee du jeu reste bloque sur l'ecran "RB connectee" meme apres une
//   reconnexion MQTT reussie, alors que l'overlay (game_info) affiche du
//   contenu a jour par-dessus -- typiquement juste apres une reconnexion,
//   quand plusieurs messages retenus (default+system+game+game_info+ingame)
//   arrivent en rafale en moins d'une seconde.
//   Une queue/tableau generique a ete deliberement ECARTEE (demande explicite
//   utilisateur suite a une mise en garde retrouvee dans la memoire du
//   chantier source, project_marquee_heartbeat_rederivation_bug) : un
//   tableau de flags "commande en attente" indexe par type y avait ete
//   fortement suspecte de corruption memoire (ecriture hors-limites),
//   causant des commandes PERIMEES a se declencher en pleine partie active --
//   sur le MEME plateau heap bas que celui de ce chantier, jamais elucide.
//   Fix retenu a la place : les 4 commandes qui definissent "ce qui doit
//   etre affiche" (default/system/game/ingame) recoivent chacune sa PROPRE
//   variable dediee (g_pendingDefault/g_pendingSystem+Arg/g_pendingGame+Arg/
//   g_pendingIngame+Arg -- 4 paires nommees individuellement, PAS un tableau
//   indexe par type, meme pattern deja utilise sans probleme connu ailleurs
//   dans ce fichier pour g_noWifiRecalboxPending/g_achievementPendingShow) --
//   elles ne peuvent donc plus jamais etre ecrasees par un type de commande
//   different. processPendingMqttCommand() les consomme en priorite (1 par
//   appel, ordre default->system->game->ingame), le reste (score/game_info/
//   achievement/brightness/etc.) continue sur pendingCmd inchange (perte
//   occasionnelle deja acceptee, aucun bug confirme les concernant). Tous
//   les sites d'ecriture identifies et migres (dispatch principal MQTT,
//   fallback "injoignable", fallback evenement ES sans systeme connu).
//   CMD_GAME_DEBUG_LOGS repasse a false (diagnostic termine). PAS ENCORE
//   VALIDE sur materiel au moment d'ecrire cette entree.
//
// v96 - 2026-08-17 - safe-modify - Test empirique demande utilisateur :
//   champ "DESCRIPTION" du game_info (texte le plus long, cout heap/scroll
//   le plus eleve) desactive par filtrage de label dans
//   startGameInfoOverlay(), "INFOS" reste actif ainsi que le hi-score
//   (startScoreOverlay(), non affecte). Objectif : verifier si retirer le
//   champ le plus couteux en heap reduit la frequence des crashes/
//   instabilites observes en jeu. Aucun changement cote script RB. A
//   retirer (ou rendre configurable) une fois le test conclu. Titre splash
//   screen (RETRO_VERSION) egalement change de "v12" a "devCORE0" (demande
//   utilisateur, purement cosmetique).
//
// v95 - 2026-08-17 - safe-modify - 5e CRASH REEL confirme sur materiel (hash
//   ELF verifie + addr2line) en testant v94 : abort() a EXACTEMENT le meme
//   site que le crash deja "corrige" en v91 (prefetch nextGifPath=getNextGif()
//   dans openNextGif()) -- le garde-fou v91 (ESP.getMaxAllocHeap() >=
//   OPEN_NEXT_GIF_MIN_HEAP=4000) etait INSUFFISANT : au moment du crash,
//   maxalloc=4596, deja au-dessus du seuil, donc le garde a laisse passer.
//   4596 s'avere etre le plateau heap NORMAL de ce materiel (deja documente
//   ailleurs dans ce projet), pas une valeur anormale -- le seuil de 4000
//   (calibre pour un AUTRE point d'appel, le garde d'entree de openNextGif())
//   ne protegeait quasiment jamais en pratique pour cette allocation precise.
//   Fix : nouveau seuil DEDIE PREFETCH_NEXT_GIF_MIN_HEAP=8000, uniquement pour
//   ce prefetch (risque limite d'un seuil haut ici, contrairement au garde
//   d'entree : le pire cas est un prefetch simplement saute, le GIF en cours
//   reste affiche normalement). PAS ENCORE VALIDE sur materiel au moment
//   d'ecrire cette entree.
//
// v94 - 2026-08-17 - safe-modify - BUG REEL confirme sur materiel en testant
//   v93 : les 15 subscribe() de mqttTask() ont TOUS echoue (meme apres
//   retry v89), ~20s d'ecart chacun (2x le socket timeout 10s) -- TCP
//   accepte + CONNACK recu mais plus AUCUNE reponse ensuite (connexion
//   "zombie", mqttClient.connected() reste true mais sourde). Le fix v89
//   (log+retry par topic) suffit pour un echec isole mais n'avait aucun
//   recours ici : le code postait quand meme CMD_WAITING_MQTT, ecran
//   "RecalBox connectee" fige (observe en direct : "affichage fallback + rb
//   connectee en fixe"), sans plus rien recevoir. Observe SANS ce fix (v93
//   pur) : le keepalive interne de PubSubClient finit par detecter tout seul
//   la connexion morte et redeclenche une reconnexion -- mais seulement
//   apres ~5min30 de service coupe. Fix : compte les echecs de subscribe()
//   apres retry ; si >= 3 (seuil arbitraire, large marge au-dessus d'un
//   echec isole tolerable), la connexion est consideree morte --
//   deconnexion FORCEE (mqttClient.disconnect()) immediate, pas de publish
//   ip ni de CMD_WAITING_MQTT sur ce socket mort -- le prochain tour de
//   mqttTask() retente une vraie reconnexion (nouveau socket), au lieu
//   d'attendre le keepalive. PAS ENCORE VALIDE sur materiel au moment
//   d'ecrire cette entree.
//
// v93 - 2026-08-17 - safe-modify - 1 instrumentation + 1 BUG REEL confirme
//   sur materiel (tous deux en testant v92 en conditions reelles, partie sur
//   Alien Syndrome + reconnexions MQTT) :
//   INSTRUMENTATION : ajout du heap (free + maxalloc) sur chaque log
//   "[MQTT] connecting"/"failed rc=". Objectif : verifier avec des mesures
//   reelles l'hypothese utilisateur (observee empiriquement PLUSIEURS fois
//   aujourd'hui, independamment) selon laquelle la reconnexion MQTT
//   n'aboutit qu'apres un retour hors-jeu/playlist -- possible contention
//   sur le heap PARTAGE entre loop() (overlay/raw565pack en jeu, heap
//   maintenu bas ~4596 en continu observe ce jour) et mqttTask() (connect()
//   a peut-etre besoin d'un certain heap libre pour ses buffers TCP/MQTT).
//   A retirer une fois l'hypothese confirmee/infirmee.
//   BUG : observe en jeu (Alien Syndrome, PAS un overlay perime -- correction
//   d'un diagnostic errone de ma part en cours de session, l'utilisateur a
//   confirme etre reellement en partie) : ecran "RecalBox connectee" bloque
//   en boucle avec l'overlay game_info (courant, pas perime) par-dessus,
//   log "[PNG-RAW] MISSING raw565 path=/systems/_defaults/default.raw565
//   raw565=/systems/_defaults/default.raw565.raw565" -- pngToRaw565Path()
//   rajoutait ".raw565" a un chemin qui en avait DEJA un (le placeholder pose
//   par CMD_WAITING_MQTT), chemin double-extension forcement introuvable,
//   ~800ms perdus en chaine de repli avant rattrapage. Cause probable
//   (mecanisme precis non confirme a 100% -- connexion MQTT restee stable en
//   continu 7mn avant l'incident, donc PAS un reconnect en cours a ce
//   moment-la) : le repli "fast path totalement echoue" ajoute en v92 pour
//   CMD_GAME ne nettoyait pas currentPngPath, laissant ce placeholder perime
//   trainer pour un redessin ulterieur (endOverlay()) errone. Fix (2
//   parties) : (a) pngToRaw565Path() rendue idempotente (ne rajoute jamais
//   ".raw565" si deja present) -- ferme le symptome quelle que soit la cause
//   exacte ; (b) le repli v92 nettoie desormais aussi currentPngPath="".
//   ATTENTION : une premiere tentative de fix (g_inGameMarquee=false dans
//   CMD_WAITING_MQTT) a ete ECRITE PUIS REVERTEE dans cette meme session --
//   diagnostic initial errone (avait suppose l'overlay perime a tort),
//   l'utilisateur a corrige avant flash. Ne pas la reintroduire sans nouvelle
//   preuve.
//
// v92 - 2026-08-17 - safe-modify - 2 BUGS REELS lies, confirmes sur materiel
//   en testant v91 en conditions reelles (partie + reconnexion MQTT sous
//   stress) :
//   (1) CMD_GAME (systeme "rapide", isSlow=false, ex. fbneo) n'avait AUCUN
//   filet de secours si le jeu, son .gif ET default.png/_defaults echouaient
//   TOUS a s'ouvrir (observe juste apres une reconnexion MQTT stressee,
//   probable pression heap transitoire) -- le code continuait silencieusement
//   dans le bloc if(isSlow) juste en dessous, qui ne s'execute JAMAIS pour un
//   systeme rapide, laissant currentMode bloque a sa valeur PRECEDENTE
//   (observe : reste en MODE_PLAYLIST issu d'un resumePlaylist() anterieur,
//   le mecanisme "injoignable" qui resout les rc=-4 repetes) -- etat
//   incoherent qui bloquait aussi silencieusement le declencheur d'overlay
//   (exige MODE_PNG/MODE_GIF, jamais MODE_PLAYLIST, meme raisonnement que le
//   bug v85). Fix : etat MODE_BLACK explicite si le fast path echoue
//   entierement, log toujours visible (pas gate CMD_GAME_DEBUG_LOGS).
//   (2) case MODE_BLACK de loop() (observe separement : ecran noir fige
//   ~2min30 apres un simple echec d'ouverture GIF, nom de fichier tronque)
//   ne retentait JAMAIS rien -- contrairement au blocage heap
//   (requestNextGif=true, deja existant), un echec d'ouverture y laissait
//   l'ecran noir INDEFINIMENT jusqu'a un evenement MQTT externe fortuit. Fix :
//   retente periodique (meme requestNextGif, rate-limite 3s) -- couvre aussi
//   le nouveau MODE_BLACK du point (1) ci-dessus. PAS ENCORE VALIDE sur
//   materiel au moment d'ecrire cette entree.
//
// v91 - 2026-08-17 - safe-modify - 4e CRASH REEL confirme sur materiel (hash
//   ELF verifie + addr2line), decouvert en testant v90 : abort() ~2s apres
//   "[MQTT] connected" au boot, PAS lie au fix v90 (ingame/default differe --
//   ce scenario n'avait meme pas encore eu l'occasion de se produire).
//   Backtrace : loop() -> openNextGif() -> getNextGif() -> getNextGifRandom()
//   -> fs::FS::open() -> VFSImpl::open() -> operator new (shared_ptr
//   VFSFileImpl) -> __cxa_allocate_exception -> std::terminate() -> abort().
//   Cause : le prefetch "GIF suivant" (nextGifPath=getNextGif(), ligne ~3840,
//   execute a CHAQUE ouverture de GIF reussie) n'etait garde par AUCUN
//   controle heap propre -- seul le controle d'ENTREE de openNextGif()
//   (OPEN_NEXT_GIF_MIN_HEAP, v78) le precedait, mais openGif() qui s'execute
//   juste avant ce prefetch consomme lui-meme du heap, invalidant le controle
//   d'entree. Sous heap suffisamment bas, operator new echoue POUR la
//   construction de l'objet bad_alloc lui-meme (pas seulement pour
//   l'allocation demandee) -- double-echec qui force std::terminate() de
//   facon INCONDITIONNELLE, non rattrapable par le try/catch deja present
//   dans getNextGifRandom() (v78, qui ne protege que le cas d'un simple
//   echec d'allocation, pas ce double-echec). Fix : re-verification du seuil
//   heap juste avant ce 2e appel a getNextGif() ; si trop bas, prefetch
//   simplement saute (retente au prochain appel via le fallback existant).
//   PAS ENCORE VALIDE sur materiel au moment d'ecrire cette entree.
//
// v90 - 2026-08-17 - safe-modify - BUG REEL confirme sur materiel (observe
//   live juste apres validation de v89) : apres une reconnexion MQTT reussie
//   pendant une VRAIE partie (ingame=1, ex. relance de 1941), le DMD repart
//   en playlist ~6s plus tard ("[MQTT] default differe applique -> reprise
//   playlist") alors que le joueur est toujours en jeu. Cause : le mecanisme
//   "default differe" (v49, ecran de boot uniquement a l'origine) se re-arme
//   en realite a CHAQUE reconnexion MQTT (CMD_WAITING_MQTT emis a chaque
//   connect() reussi, pas seulement au 1er boot), et un "default" RETENU
//   (rejoue par le broker a la resouscription, cf. v89) peut arriver dans
//   cette fenetre de 5s en meme temps qu'une vraie partie demarre. CMD_GAME/
//   CMD_SYSTEM annulaient deja ce differe depuis v49 ("un vrai jeu prend le
//   pas sur un default differe"), mais CMD_INGAME (introduit en v79, apres ce
//   mecanisme) avait ete oublie -- oubli de synchronisation entre les 2
//   refactors. Fix : CMD_INGAME("1") annule desormais aussi le differe, meme
//   raisonnement, seulement sur la transition vers une vraie partie. PAS
//   ENCORE VALIDE sur materiel au moment d'ecrire cette entree.
//
// v89 - 2026-08-17 - safe-modify - BUG REEL confirme sur materiel : le DMD
//   restait affiche "[MQTT] connected" (connexion TCP saine, confirme cote
//   broker via netstat -- une seule connexion ESTABLISHED, pas de zombie)
//   mais ne recevait plus AUCUN message publie par la RB (confirme cote RB
//   : marquee.sh publiait bien, marquee_mqtt.log actif) -- observe apres
//   une reconnexion elle-meme precedee de plusieurs echecs (rc=-2/rc=-4).
//   Cause probable : 15 mqttClient.subscribe() consecutifs, SANS AUCUNE
//   verification du resultat ni delai entre eux, juste apres connect() --
//   si le reseau etait encore instable a cet instant precis, un ou
//   plusieurs subscribe() ont pu echouer silencieusement (retour bool
//   jamais teste). Fix : chaque subscribe() est desormais verifie,
//   reessaie une fois apres un court delai en cas d'echec, logue tout
//   echec definitif. VALIDE sur materiel apres flash+reboot : sequence
//   observee au serial juste apres "[MQTT] connected" -- marquee/cmd/system,
//   marquee/cmd/game, marquee/cmd/ingame recus normalement, aucune ligne
//   "subscribe ECHEC", playlist/GIFs enchaines normalement ensuite (heap
//   stable ~8.5k libre, maxalloc constant 4596). Reste a confirmer sur une
//   duree plus longue et lors d'une future reconnexion apres coupure reseau
//   reelle (le cas qui avait initialement revele le bug).
//
// v88 - 2026-08-17 - safe-modify - 3e CRASH REEL confirme sur materiel
//   (hash ELF verifie, decode via addr2line), MEME site que le tout 1er
//   crash de cette session (v80) : mqttTask() bloque dans
//   PubSubClient::connect() (PubSubClient.cpp:257), malgre le yield() deja
//   ajoute a cet endroit -- confirme cette fois pendant une PARTIE en
//   cours ([LOOPDIAG] montre loop() parfaitement sain, mode=MODE_OVERLAY,
//   jusqu'a 300ms avant le crash -- donc PAS loop() en cause, uniquement
//   mqttTask()). Cause du echec du 1er correctif : yield()/taskYIELD() sur
//   ESP32/FreeRTOS ne cede la main qu'aux taches de priorite EGALE OU
//   SUPERIEURE -- PAS a IDLE0 (priorite la plus basse, celle surveillee
//   par le watchdog materiel), donc pas une garantie fiable (explique
//   pourquoi ca a tenu plusieurs minutes de test avant de retomber). Fix :
//   yield() remplace par delay(1) (patch local PubSubClient.cpp, boucle de
//   connect() ET readByte() par prudence meme si non encore observee sur
//   ce 2e site) -- delay(1) force un vrai blocage d'au moins 1 tick,
//   laissant le planificateur choisir N'IMPORTE QUELLE tache prete, IDLE
//   inclue. PAS ENCORE VALIDE sur materiel au moment d'ecrire cette
//   entree.
//
// v87 - 2026-08-17 - safe-modify - INSTRUMENTATION DIAGNOSTIC TEMPORAIRE :
//   episode reel observe sur materiel -- rafale de std::bad_alloc
//   rattrapees (chunk 1, pre-chargement du GIF suivant en rotation
//   playlist normale, heap coince a maxalloc=4596) suivie de 65s de
//   silence total avant qu'une commande MQTT deja en attente ne soit
//   enfin traitee, alors que processPendingMqttCommand() est censee
//   tourner sans condition a chaque iteration de loop(). Hypothese a
//   confirmer : le cout du throw/catch C++ (chunk 1) sous heap critique
//   pourrait etre bien plus eleve que prevu sur ESP32. Heartbeat
//   [LOOPDIAG] inconditionnel (2s) ajoute en tout debut de loop() pour
//   localiser precisement ou loop() se trouve si le silence se
//   reproduit. PAS ENCORE VALIDE au moment d'ecrire cette entree.
//
// v86 - 2026-08-17 - safe-modify - PORT de l'UI web pour scoreEnabled/
//   gameInfoEnabled depuis dev/mame-score-mqtt-bridge (page /config/basic,
//   confirmee fonctionnelle par l'utilisateur sur cette branche source) :
//   2 cases a cocher ("Hi-score en jeu" / "Infos jeu en jeu") dans la
//   section Affichage, juste sous "Demarrage silencieux". Chaine complete
//   portee : HTML (web_config.h), i18n FR/EN/ES (PAGE_I18N), JS
//   (serialize()/DRAFT_FIELDS/chargement depuis /load), backend
//   (handleWebConfigSave() lit les args, JSON de statut les expose,
//   reecriture complete de config.ini les persiste avec
//   SCORE_INTERVAL_SEC/SCORE_DURATION/GAME_INFO_EVERY_N -- meme piege que
//   "language=" deja documente : une reecriture complete doit re-emettre
//   TOUTE cle existante). scoreEnabled/gameInfoEnabled repasses a false
//   par defaut (le forcage temporaire a true de v79 n'est plus necessaire,
//   l'activation se fait desormais depuis cette page).
//
// v85 - 2026-08-17 - safe-modify - CAUSE TROUVEE et corrigee pour le bug
//   "overlay hi-score/game_info ne se declenche jamais" (v84) -- PAS une
//   corruption memoire, un vrai bug de logique confirme par
//   l'instrumentation [TRIGDIAG] : currentMode reste bloque a
//   MODE_PLAYLIST alors que g_inGameMarquee reste vrai (etat incoherent,
//   confirme aussi par observation ecran directe -- "le DMD est repasse en
//   playlist en mode jeu"). Cause : resumePlaylist() est appelee depuis
//   plusieurs sites qui NE PASSENT PAS par le case CMD_DEFAULT de
//   processPendingMqttCommand() (ou j'avais ajoute le reset de
//   g_inGameMarquee en v79) -- notamment le mecanisme "default differe"
//   (v49, applique un CMD_DEFAULT recu tot pendant l'ecran de connexion,
//   mais potentiellement bien APRES qu'une vraie partie ait demarre entre-
//   temps) ainsi que l'auto-resolution des alertes WiFi/RecalBox et
//   "Reprendre DMD" (web). Le declencheur d'alternance exige
//   MODE_PNG/MODE_GIF (jamais MODE_PLAYLIST) -- une fois dans cet etat
//   incoherent, plus aucun overlay ne pouvait se declencher, silencieusement
//   et indefiniment, jusqu'au prochain vrai CMD_STOP/CMD_SYSTEM/CMD_INGAME.
//   Fix : g_inGameMarquee=false ajoute a chaque site individuel connu, ET
//   centralise DIRECTEMENT dans resumePlaylist() (qui signifie TOUJOURS
//   "on quitte pour la playlist hors-jeu") en dernier recours -- protege
//   aussi tout site futur non repere. PAS ENCORE VALIDE sur materiel au
//   moment d'ecrire cette entree.
//
// v84 - 2026-08-17 - safe-modify - INSTRUMENTATION DIAGNOSTIC TEMPORAIRE :
//   episode reel observe sur materiel (v83) ou l'overlay hi-score/game_info
//   ne s'est JAMAIS declenche pendant une partie de plusieurs minutes,
//   alors que g_inGameMarquee etait bien vrai (ingame=1 confirme). PISTE
//   INITIALE ECARTEE par retour utilisateur direct (2 preuves) : (1)
//   l'animation du logo/marquee jeu restait fonctionnelle tout du long
//   (loop() n'est donc PAS bloque -- un vrai gel figerait aussi le rendu) ;
//   (2) la carte SD elle-meme est confirmee saine (le carrousel playlist,
//   qui ouvre un nouveau GIF a chaque fois, fonctionne normalement des la
//   sortie de partie). Donc PAS un blocage bas niveau (SD/LWIP) -- un bug
//   de LOGIQUE dans la condition de declenchement de l'overlay elle-meme
//   (ou son "point de coupure propre" dans case MODE_GIF/MODE_PNG), qui a
//   simplement empeche g_overlayPendingStart de se poser ou de se
//   consommer, sans rien logger (le rendu GIF normal ne log rien par
//   frame, d'ou l'illusion d'un silence total). Logs [TRIGDIAG] ajoutes
//   (etat complet du bloc declencheur toutes les 5s pendant une partie
//   sans overlay actif, + suivi si pendingStart reste bloque en attente) --
//   a retirer une fois la cause confirmee.
//
// v83 - 2026-08-17 - safe-modify - CORRECTIF PLUS PROFOND de l'instabilite
//   MQTT residuelle (voir v82 -- l'hypothese "contention CPU overlay" de
//   v82 est INVALIDEE par retour utilisateur : le meme probleme existait
//   deja sur dev/mame-score-mqtt-bridge, SANS le changement de cœur, et
//   apparait meme en simple navigation de liste, sans overlay actif).
//   Investigation reseau reelle (netstat cote RB pendant un episode) :
//   socket zombie en etat CLOSING cote broker en plus de la connexion
//   active -- signature d'un ID client MQTT FIXE (MQTT_CLIENT=
//   "esp32-marquee") : quand le DMD retente connect() (a tort ou a raison),
//   le broker force la fermeture de l'ancienne connexion (norme MQTT,
//   meme ID client = kick de l'ancienne session), meme si elle etait encore
//   valide. Cause racine du "a tort" : PubSubClient.cpp:257 (boucle
//   d'attente du CONNACK) n'avait aucun yield() -- fixe DIRECTEMENT dans
//   PubSubClient.cpp (patch local, voir son commentaire) plutot que de
//   continuer a compenser cote firmware avec un timeout court. Ce timeout
//   court (v80, 3s) etait lui-meme devenu trop impatient : setSocketTimeout()
//   couvre TOUTES les lectures socket, pas seulement connect() -- une
//   lenteur passagere du broker (RB occupee a emuler un jeu, ex. observe
//   reellement pendant cette session) pendant mqttClient.loop() normal
//   pouvait aussi declencher une reconnexion prematuree, elle-meme
//   provoquant le kick d'ID client ci-dessus -- cascade auto-entretenue.
//   Remonte a 10s maintenant que le vrai risque watchdog est corrige a la
//   racine (voir setSocketTimeout(), section MQTT setup, pour le detail
//   complet). PAS ENCORE VALIDE sur materiel au moment d'ecrire cette
//   entree.
//
// v82 - 2026-08-17 - safe-modify - EXPERIENCE EN COURS (pas encore
//   confirmee) suite a v80/v81 : apres les 2 crashs corriges, une
//   instabilite MQTT residuelle (reconnexions rc=-4/rc=-2 en rafale,
//   retour playlist force par MQTT_OFFLINE_FALLBACK_MS) reste observee sur
//   materiel reel, correlee dans le temps avec un overlay hi-score/
//   game_info actif. Hypothese (pas encore prouvee) : sur ce worktree,
//   loop() et mqttTask() partagent desormais le MEME coeur (0, voir le
//   chantier de reassignation), contrairement a la branche source ou
//   OVERLAY_FRAME_INTERVAL_MS=45ms avait ete calibre pour l'AUTRE coeur
//   (EventsCore/WiFi) -- ce calibrage n'a plus le meme sens ici. Test A/B :
//   OVERLAY_FRAME_INTERVAL_MS 45ms->200ms (voir advanceOverlay()) pour
//   ceder nettement plus de temps CPU a mqttTask pendant un scroll actif.
//   PAS ENCORE VALIDE sur materiel au moment d'ecrire cette entree --
//   si confirme insuffisant, ne pas re-tenter la meme piste en boucle,
//   envisager plutot l'idee alternative deja discutee (utilisateur,
//   2026-08-17) : deporter le rythme de l'animation cote script Recalbox
//   (tick MQTT a frequence reduite) plutot que la garder cote firmware --
//   ecartee pour ce premier essai (ajoute du trafic MQTT, complexite de
//   coordination start/stop, alors que MQTT est justement la ressource
//   fragile) mais reste une option si le simple ralentissement local ne
//   suffit pas.
//
// v81 - 2026-08-17 - safe-modify - 2e CRASH REEL confirme sur materiel
//   (decode via addr2line, hash ELF verifie identique au binaire plante),
//   DIFFERENT du v80 (celui-la un abort() PANIC, pas un watchdog) --
//   preloadBigram()->loadBigramTable()->SD.open()->make_shared<VFSFileImpl>
//   ->operator new echoue a maxalloc=4596 (meme plateau heap deja documente
//   partout ailleurs dans ce fichier). Ce site (9 appelants, notamment
//   depuis le chemin CMD_GAME) n'avait AUCUN garde-fou, contrairement a
//   getNextGifRandom()/drawRaw565() -- trou preexistant dans master, pas
//   introduit par le chunk 3, mais le hi-score/game_info consomme plus de
//   heap pendant CMD_GAME, rendant ce plateau plus facile a atteindre. Fix :
//   meme double protection (seuil CMD_GAME_MIN_HEAP_FOR_FILE_OPEN avant
//   tentative + try/catch en filet de securite) que les guards existants,
//   centralisee dans loadBigramTable() (protege ses 9 appelants d'un coup).
//   CMD_GAME_MIN_HEAP_FOR_FILE_OPEN deplacee plus haut dans le fichier
//   (avant loadBigramTable(), qui en a besoin plus tot que drawRaw565()) --
//   simple relocalisation de declaration, aucun changement de valeur/
//   comportement pour drawRaw565() et ses autres appelants existants.
//
// v80 - 2026-08-17 - safe-modify - CRASH REEL confirme sur materiel
//   pendant le test du chunk 3 (v79, hi-score/game_info/achievement) --
//   reset TASK_WDT, decode via addr2line (hash ELF verifie identique au
//   binaire plante) : mqttTask() bloque dans PubSubClient::connect()
//   (boucle sans yield en attendant le CONNACK), setSocketTimeout(30)
//   laissait cette boucle affamer IDLE0 (cœur 0) assez longtemps pour
//   declencher le watchdog materiel. PAS un bug introduit par ce chantier
//   (mqttTask() etait deja seul sur le cœur 0 avant ET apres le changement
//   LoopCore -- comportement deja documente comme tel dans PubSubClient),
//   juste jamais declenche en test avant une vraie reconnexion qui traine.
//   Fix : timeout abaisse a 3s (voir setSocketTimeout(), section MQTT
//   setup) -- large marge pour un handshake local sain, borne desormais le
//   pire cas nettement sous le watchdog.
//
// v79 - 2026-08-17 - safe-modify - PORT depuis dev/mame-score-mqtt-bridge
//   (chunk 3/N -- hi-score FBNeo + game info + RetroAchievements + le
//   sous-systeme d'overlay de rendu non-bloquant qui les porte tous les
//   trois -- regroupes car NON SEPARABLES proprement dans la branche
//   source : g_overlayCycleIndex/g_overlayType/advanceOverlay() sont
//   partages entre les 3 fonctionnalites). Deja teste et fonctionnel sur
//   materiel reel dans la branche source -- portage fidele, pas de
//   re-conception. Nouvelles commandes MqttCommand::CMD_SCORE (marquee/cmd/
//   score), CMD_GAME_INFO (marquee/cmd/game_info), CMD_ACHIEVEMENT
//   (marquee/cmd/achievement) -- memorisent juste le payload recu,
//   l'affichage se fait en alternance avec le marquee du jeu EN COURS
//   (jamais avec la playlist hors-jeu), voir startScoreOverlay()/
//   startGameInfoOverlay()/startAchievementOverlay()/advanceOverlay() et
//   leur section dediee juste avant setup(). Nouvelles cles config.ini :
//   SCORE_ENABLED/SCORE_INTERVAL_SEC/SCORE_DURATION/GAME_INFO_ENABLED/
//   GAME_INFO_EVERY_N (opt-in, pas d'onglet web dedie a ce stade, meme
//   choix que la branche source).
//
//   DIVERGENCE DELIBEREE vs la branche source (retour utilisateur explicite
//   pendant cette session) : g_inGameMarquee N'EST PLUS pose par CMD_GAME
//   directement -- verifie dans marquee.sh (branche source ET master) que
//   marquee/cmd/game est publie A LA FOIS par un vrai lancement de partie
//   (rungame) ET par un simple survol de la liste des jeux
//   (gamelistbrowsing, meme topic, meme format "system/rom") -- le firmware
//   ne peut pas distinguer les 2 a partir de ce seul topic. Poser
//   g_inGameMarquee=true sur CHAQUE CMD_GAME (comme le fait la branche
//   source) aurait donc pu activer l'alternance hi-score/game_info (et son
//   cout heap/CPU associe -- allocations String dans start*Overlay(),
//   scroll 22fps) pendant un simple defilement RAPIDE de liste (plusieurs
//   CMD_GAME/seconde observes en test reel), exactement la zone deja la
//   plus marginale en heap de ce projet. Fix : nouveau topic dedie
//   marquee/cmd/ingame ("1"=rungame reel, "0"=sortie de jeu), publie par
//   marquee.sh UNIQUEMENT sur rungame/endgame (jamais sur
//   gamelistbrowsing) -- voir MqttCommand::CMD_INGAME. CMD_GAME continue de
//   reinitialiser le rythme d'alternance (dwell/cycle) a chaque nouvelle
//   entree (inoffensif hors-jeu, gate par g_inGameMarquee ailleurs), mais
//   ne touche plus g_inGameMarquee lui-meme.
//
//   Rappel utilisateur (contexte du chantier de reassignation de coeur en
//   cours) : la branche source fonctionnait globalement bien mais a connu
//   des corruptions memoire non elucidees (voir memoire
//   project_core_reassignment_rb_script_mismatch et
//   project_marquee_heartbeat_rederivation_bug, namespace
//   dev-mame-score-mqtt-bridge) EN PLUS du probleme de collision WiFi/coeur
//   que ce chantier de reassignation vise a corriger -- 2 problemes
//   distincts, ne pas les confondre si un symptome de corruption
//   reapparait apres ce portage (ne pas repartir sur des correctifs
//   MQTT/tristate, deja explores a fond cote branche source).
//
//   NON PORTE a ce stade (chunks suivants) : garde-fou heartbeat MQTT
//   anti-perte-de-message (marquee.sh v3.2, dmd_score.sh v9), dedup
//   CMD_GAME/CMD_SYSTEM (v109 source), blocage web-config pendant une
//   partie (v101/v108 source). v110 source (garde CMD_STARTCLIP/
//   CMD_RESUMESYS) explicitement EXCLU -- cause probable = corruption
//   memoire non elucidee, pas un vrai fix.
//
// v78 - 2026-08-17 - safe-modify - PORT depuis dev/mame-score-mqtt-bridge
//   (chantier "reassignation de coeur ESP32" -- port fonction par fonction
//   apres validation materielle du changement LoopCore=1->0, PAS une copie
//   de fichier en bloc). Chunk 1/N : garde-fous heap uniquement, deja bien
//   testes sur materiel reel dans la branche source (equivalent la-bas de
//   v99+v104+v105+v106 cumules) -- getNextGifRandom() protege par try/catch
//   (filet de securite EXCEPTION sur crash confirme addr2line, meme
//   technique que handleWebConfig()) + openNextGif() protege par un seuil
//   heuristique ESP.getMaxAllocHeap()<OPEN_NEXT_GIF_MIN_HEAP (4000, calibrage
//   deja arbitre sur materiel reel dans la branche source -- ne pas remonter
//   a 8000, bloquait le plateau heap stable normal en permanence). AUCUNE
//   des fonctionnalites hi-score/game_info/RA/heartbeat MQTT de la branche
//   source n'est incluse a ce stade (chunks suivants, testes separement sur
//   materiel avant d'enchainer -- voir memoire
//   project_core_reassignment_rb_script_mismatch). v110 de la branche source
//   (garde CMD_STARTCLIP/CMD_RESUMESYS) explicitement EXCLU du portage --
//   cause probable = corruption memoire non elucidee, pas un vrai fix.
//
// v77 - 2026-08-13 - safe-modify - Commandes MQTT relatives de luminosite
//   +10%/-10% (marquee/cmd/brightness_up, marquee/cmd/brightness_down,
//   payload vide), demande explicite utilisateur pour piloter la
//   luminosite depuis un script Recalbox (menu START > Parametres avances
//   > Scripts utilisateur) sans devoir connaitre/publier un pourcentage
//   absolu comme le fait CMD_BRIGHTNESS (v70/v71). Nouvelles commandes
//   MqttCommand::CMD_BRIGHTNESS_UP/CMD_BRIGHTNESS_DOWN, traitees dans le
//   meme case que CMD_BRIGHTNESS (processPendingMqttCommand()) : le
//   pourcentage courant est reconstruit depuis screenBrightness (0-255,
//   round(x*100/255)), le delta est applique et clampe [0,100], puis
//   applique en live via display->setBrightness8() comme les autres
//   commandes de luminosite. Difference volontaire avec CMD_BRIGHTNESS
//   (qui reste RAM-only) : ces 2 nouvelles commandes appellent aussi
//   writeConfigFlag("brightness", ...) pour persister la nouvelle valeur
//   dans /config.ini (choix utilisateur explicite -- un +10%/-10% declenche
//   depuis un script doit survivre a un reboot, sans repasser par le
//   bouton "Sauvegarder" de la page web). L'ecriture SD est conditionnelle
//   (seulement si le pourcentage clampe differe reellement du courant,
//   ex. deja a 100% et +10% demande) pour eviter des ecritures inutiles.
//   Pas encore teste sur materiel reel.
//
// v76 - 2026-08-11 - safe-modify - Log diagnostique esp_reset_reason() au
//   boot (demande utilisateur), suite a un crash a distance non explique :
//   log serie se terminant en texte UART corrompu ("[MQTT] faile rcLj�j"
//   etc.) juste avant un "rst:0x1 (POWERON_RESET)" generique du bootloader
//   ROM -- signature typique d'un brownout (chute de tension), mais le BOD
//   materiel de l'ESP32 est deliberement desactive au tout debut de setup()
//   ("evite reboot intempestifs", raison d'origine non documentee), donc
//   aucun message clair ne pouvait le confirmer jusqu'ici -- chaque
//   brownout reel se presentait comme un simple redemarrage generique.
//   Purement diagnostique, ne change AUCUN comportement : un seul
//   Serial.printf() supplementaire au tout debut de setup(), traduit
//   esp_reset_reason() (registre RTC distinct du BOD bas niveau desactive
//   plus haut) en texte lisible (POWERON/BROWNOUT/PANIC/TASK_WDT/...). Si
//   un futur crash reaffiche encore POWERON malgre ce log, ce sera la
//   confirmation que le probleme est hors de portee de tout diagnostic
//   logiciel (brownout trop severe/rapide pour etre vu par l'ESP32
//   lui-meme) -- pointerait vers l'alimentation (adaptateur/cable USB,
//   consommation cumulee ESP32+matrice HUB75+pics WiFi). Pas encore
//   reteste sur materiel apres ce fix (attend un futur crash pour
//   verifier son utilite).
//
// v75 - 2026-08-11 - safe-modify - Fix "Reprendre DMD" ignore pendant un
//   apercu horloge actif (3e bug trouve en test materiel sur l'apercu
//   horloge, apres v73/v74). Repro : ouvrir la page Horloge (apercu auto
//   v58), cliquer "Reprendre DMD" PENDANT que l'apercu tourne encore --
//   log serie confirme resumePlaylist() ouvre bien le GIF suivant
//   ("[GIF] open OK ...") mais le DMD reste visuellement bloque sur
//   l'animation du theme horloge. Cause : showClock() en mode preview ne
//   sait s'arreter que via hasPendingMqttCommand() (nouvelle selection de
//   theme ou "stop" poste par /clock-preview) -- /dmd-resume ne passe PAS
//   par ce mecanisme, webDmdResume()/resumePlaylist() modifient bien
//   currentMode mais showClock() n'en a aucune connaissance et continue de
//   dessiner par-dessus a chaque iteration de sa boucle bloquante.
//   Fix : nouveau drapeau dedie g_clockPreviewAbort (pas de reutilisation
//   du pendingCmd "stop" existant -- celui-ci repasserait currentMode en
//   MODE_CONFIG au tour suivant de loop(), ecrasant a tort le
//   MODE_PLAYLIST/GIF que resumePlaylist() vient de poser). Pose par
//   webDmdResume(), consomme par showClock() a ses 2 points de controle
//   (banniere de nom + boucle principale) : sortie immediate sans toucher
//   currentMode, deja a jour cote resumePlaylist(). Pas encore reteste sur
//   materiel apres ce fix.
//
// v74 - 2026-08-11 - safe-modify - Fix ecran noir/vide du preview horloge
//   (2e test materiel apres v73) : showClock() contient 4 gardes
//   `if (g_sdOpInProgress) return true;` (1 avant le choix du theme, 2 dans
//   les 2 bannieres de nom de 800ms, 1 dans la boucle principale) herites du
//   comportement normal (hors preview), ou ils evitent d'afficher l'horloge
//   par-dessus l'ecran de pause web -- mais en previewMode, g_sdOpInProgress
//   est PERMANENMMENT vrai (c'est justement la page Horloge, web ouverte,
//   qui demande le preview), donc le tout premier de ces 4 gardes coupait
//   systematiquement avant meme de choisir un theme : ecran noir garanti.
//   Log serie de reproduction : "[CLOCK] preview theme=X" (affiche cote
//   appelant, processPendingMqttCommand()) jamais suivi de
//   "[CLOCK] Start retro theme=" (plus bas dans showClock()) -- preuve du
//   retour immediat au tout premier garde. Les 4 occurrences corrigees en
//   `if (!previewMode && g_sdOpInProgress)` : en previewMode, seul
//   hasPendingMqttCommand() (nouvelle selection ou "stop") doit interrompre
//   l'affichage, comme deja documente en tete de cette fonction depuis v72
//   mais jamais reellement applique a ces 4 endroits. Pas encore reteste
//   sur materiel apres ce fix.
//
// v73 - 2026-08-11 - safe-modify - Fix test materiel reel du preview horloge
//   (v72) : 2 bugs bloquants trouves sur le premier test.
//   (1) La protection web (g_sdOpInProgress, ecran "WEB DMD CONFIG" pose par
//   triggerWebConfigModeSoft() a CHAQUE chargement de page config) etait
//   annulee des qu'on quittait l'onglet Horloge : le cas "stop" de
//   CMD_CLOCK_PREVIEW (déclenché par le sendBeacon pagehide/beforeunload de
//   la page Horloge, y compris en changeant simplement d'onglet vers
//   Basic/Network/Media) appelait resumePlaylist() sans condition, qui
//   repasse currentMode a MODE_PLAYLIST et relance les GIFs -- alors que
//   g_sdOpInProgress restait a true (jamais touche par resumePlaylist()).
//   Resultat observe en test reel : la protection "flotte", parait ne
//   s'activer qu'apres changement d'onglet. resumePlaylist() est reserve au
//   bouton explicite "Reprendre DMD" (/dmd-resume) ; le cas "stop" se
//   contente desormais de reafficher l'ecran de pause config existant
//   (MODE_CONFIG + webDmdForceRedraw(), g_sdOpMsg/g_sdOpSubMsg deja a jour
//   depuis le dernier triggerWebConfigModeSoft()).
//   (2) Le preview lui-meme ne pouvait jamais s'activer : le garde
//   `if (g_sdOpInProgress) { ... ignoree ... }` copie par erreur depuis les
//   handlers MQTT (ou g_sdOpInProgress=true protege le web contre une
//   interruption EXTERNE) est toujours vrai des que la page Horloge
//   elle-meme est ouverte (posee par son propre chargement de page juste
//   avant) -- bloquait donc 100% des tentatives reelles (confirme par le
//   log serie : "[CLOCK] preview ignoree (web open)" sur la seule
//   selection tentee). Garde supprimee : aucun conflit SD reel a proteger
//   ici (webServer->handleClient() est mono-thread, un upload bloquerait de
//   toute facon le traitement de toute autre requete concurrente).
//   Pas encore reteste sur materiel apres ce fix.
//
// v72 - 2026-08-11 - safe-modify - Apercu en direct des themes horloge
//   depuis la page web (onglet Horloge, worktree dev/clock-theme-preview) :
//   selectionner un theme dans la liste deroulante l'affiche IMMEDIATEMENT
//   sur le DMD physique, sans limite de duree -- il reste affiche jusqu'a
//   ce qu'un autre theme soit selectionne (bascule immediate) ou que la
//   page Horloge soit quittee (navigator.sendBeacon sur pagehide/
//   beforeunload, cote web_config.h). Pas de filet de securite additionnel
//   (decision utilisateur) : si le signal d'arret n'arrive jamais
//   (fermeture brutale du navigateur), l'apercu reste affiche jusqu'au
//   prochain evenement MQTT ou reboot -- comportement assume.
//   showClock() (inchangee pour son appel normal existant) gagne un
//   parametre optionnel forceTheme=-2 (sentinelle, ne collisionne pas avec
//   -1=aleatoire) : quand fourni (>=-1), ignore clockEnabled, impose
//   currentTheme, et sa boucle interne tourne SANS condition de duree
//   (fini par hasPendingMqttCommand() deja verifie a chaque iteration,
//   comme n'importe quelle interruption MQTT normale). Nouvelle commande
//   interne MqttCommand::CMD_CLOCK_PREVIEW (topic web uniquement, pas
//   expose en MQTT) : argument = theme ("-1".."9") ou "stop". Reutilise
//   l'infrastructure pendingCmd/processPendingMqttCommand() deja eprouvee
//   pour interrompre proprement ce qui est affiche (meme nettoyage que
//   CMD_STOP), sans risque de reentrance (showClock() elle-meme appelle
//   deja handleWebConfig() dans sa boucle, donc jamais d'appel direct
//   depuis un handler web). Pas encore teste sur materiel reel.
//
// v71 - 2026-08-11 - safe-modify - Luminosite DMD appliquee en direct (sans
//   reboot), demande explicite utilisateur (worktree dev/live-brightness).
//   Avant ce fix, display->setBrightness8() n'etait appele qu'une seule
//   fois au setup() -- tout changement de screenBrightness (page web ou,
//   desormais, MQTT) restait sans effet sur le hardware jusqu'au prochain
//   redemarrage. Fix : nouvelle commande MQTT dediee MqttCommand::
//   CMD_BRIGHTNESS (topic marquee/cmd/brightness, argument = pourcentage
//   0-100 en texte), traitee dans processPendingMqttCommand() -- map vers
//   0-255, ecrit screenBrightness (RAM uniquement, pas de commande MQTT
//   n'ecrit sur SD, coherent avec CMD_STOP/CMD_DEFAULT/etc.), puis appelle
//   display->setBrightness8() immediatement. Complement cote web_config.h
//   (v56) : handleWebConfigSave() applique aussi setBrightness8() des la
//   sauvegarde, + nouvel endpoint /set-brightness pour l'apercu live
//   pendant le drag du curseur. setBrightness8() ne fait que reecrire les
//   bits OE/PWM dans le buffer DMA deja actif (pas de begin()/
//   clearScreen()), donc sans risque a appeler en plein GIF/PNG affiche.
//   Pas encore teste sur materiel reel.
//
// v70 - 2026-08-11 - safe-modify - Fix incoherence de seuil flag "L" entre
//   le chemin normal (outil PC, build_systems_cache(), seuil reglable
//   depuis RecalBoxDMD_tool.py v33, defaut 5000) et le repli firmware
//   buildSysDefaultCache() (emprunte seulement si /systems_cache.dat est
//   absent de la SD au boot, voir loadSysDefaultCache()) : ce dernier
//   utilisait encore l'ANCIEN seuil 800 (jamais mis a jour lors des
//   revisions 800->15000->5000 cote PC). countPngGifOverRec("/systems/"+
//   sysName, 800, ...) -> seuil releve a 5000 pour aligner ce repli rare
//   sur la valeur par defaut actuelle de l'outil PC. Changement isole (une
//   constante), pas de reglage utilisateur cote firmware (reglage reserve
//   a l'outil PC, onglet Parametres -- voir RecalBoxDMD_GUI.py v45/
//   RecalBoxDMD_tool.py v33), pas encore teste sur materiel reel.
//
// v69 - 2026-08-10 - safe-modify - Chemin FAST (isSlow=false) de CMD_GAME :
//   ajout d'un pre-check du cache bigramme (findInGamesCache(), meme
//   mecanisme deja utilise par le chemin SLOW) AVANT toute tentative
//   d'ouverture SD reelle. Cause : mesure reelle sur mame (temporairement
//   teste en FAST sous un seuil de flag L trop haut, voir outil PC v31/v32)
//   -- un jeu absent de la SD force drawRaw565() a scanner l'INTEGRALITE du
//   dossier physique alphabetique avant de conclure "absent" (pire cas pour
//   un scan de repertoire sequentiel, pas de sortie anticipee), mesure
//   jusqu'a 3.3s sur mame/S (4641 entrees). Cette verification n'a jamais eu
//   de raison d'etre limitee au flag L : games_cache.bin est construit pour
//   TOUS les systemes sans distinction (RecalBoxDMD_tool.py::build_cache()),
//   le flag L ne determinait que QUEL chemin de code y avait acces. Fix :
//   si cached=='?' (jeu absent du cache), saut direct au repli
//   default.png/default.raw existant, sans tenter drawPng()/openGif() sur
//   le vrai chemin du jeu. Comportement du cas "jeu present" strictement
//   inchange (les 3 tentatives reelles restent identiques, juste sautees
//   dans le cas absent).
//
// v68 - 2026-08-10 - safe-modify - Suite de v67 : test reel confirme une
//   AMELIORATION MAJEURE (2 tests intensifs consecutifs sans incident sur
//   3do et amiga600) mais PAS une elimination totale -- un incident isole
//   de gel silencieux ~5min13s (avec auto-recuperation, sans reboot) sur
//   amiga600. Demande explicite utilisateur : continuer a eliminer le
//   DECLENCHEMENT du gel (le mecanisme bas niveau lui-meme restant hors de
//   portee), meme au detriment d'autres fonctionnalites. Piste identifiee
//   des le debut de la session (jamais pleinement testee) : WiFi.
//   setAutoReconnect(true) demarre une tache interne au driver WiFi,
//   opaque et hors controle applicatif, 2e candidat de collision LWIP avec
//   mqttTask en plus de playlistGenTask() (deja elimine en v67). Fix :
//   setAutoReconnect() passe a false (setupWiFiFromConfig()) --
//   maintainWiFi() (deja en place, appelee a chaque loop(), cooldown 5s,
//   reapplique l'IP fixe) devient la SEULE source de reconnexion WiFi,
//   entierement sous controle applicatif. Commentaire de
//   MQTT_WIFI_SETTLE_MS (mqttTask()) mis a jour pour refleter que la
//   mitigation vise desormais la fenetre de reconnexion de maintainWiFi(),
//   plus le driver. Compromis assume : reconnexion potentiellement un peu
//   moins reactive dans certains cas limites que le driver interne
//   n'aurait pu gerer. Pas encore teste sur materiel reel.
//
// v67 - 2026-08-10 - safe-modify - Correctif final de la session de
//   diagnostic mqttTask/LWIP : v65/v66 (ci-dessous) ciblaient sdAccessMutex/
//   plGenStatusMutex dans CE fichier (.ino) mais se sont averes
//   INSUFFISANTS en test reel -- bissection par FICHIER a ensuite montre
//   que la regression vit dans web_config.h, pas ici (voir memoire projet
//   pour le detail complet de la bissection). Root cause : playlistGenTask()
//   (tache FreeRTOS dediee pour la generation de playlist, introduite
//   2026-07-30) et sdAccessMutex (partage avec gifPlayFrameCompat()/
//   openNextGif() dans ce fichier). Fix retenu (approuve par l'utilisateur,
//   priorite explicite : fiabilite MQTT/affichage avant confort de
//   generation de playlist) : RETOUR de la generation de playlist a une
//   machine a etats dans loop() (playlistGenStep(), voir web_config.h v54)
//   au lieu d'une tache dediee. Consequence directe sur ce fichier :
//   - gifPlayFrameCompat()/openNextGif() : sdAccessMutex retire ENTIEREMENT
//     (plus juste "conditionnel" comme en v65) -- retour a leur forme
//     d'origine, plus aucune operation FreeRTOS bas niveau sur ce chemin
//     hors generation.
//   - loop() : appel a playlistGenStep() reintroduit (retire en meme temps
//     que playlistGenTask() avait ete ajoutee), meme position qu'a
//     l'origine (avant handleWebConfig()).
//   - sdAccessMutex ET plGenStatusMutex retires entierement (declaration,
//     creation dans setup(), tous les xSemaphoreTake/Give) : plus aucun
//     acces concurrent a proteger, playlistGenStep() tourne exclusivement
//     dans loop(), meme contexte d'execution que gifPlayFrameCompat()/
//     openNextGif()/les handlers HTTP.
//   - playlistGenTaskHandle retire (plus de tache a pointer).
//   Pas encore teste sur materiel reel -- verification prioritaire : la
//   meme rafale MQTT intensive (3do + amiga600/Zyconix 525f + Zool2 55f)
//   qui faisait planter v52/v64/v65/v66 de facon fiable.
//
// v66 - 2026-08-10 - safe-modify - v65 CONFIRME INSUFFISANT en test reel
//   (freeze 3do reproduit a l'identique malgre le fix gifPlayFrameCompat()/
//   openNextGif()). Candidat suivant du meme commit "v95/4c663fb" : dans
//   mqttTask(), un xSemaphoreTake(plGenStatusMutex,0)/Give tournait SANS
//   AUCUNE CONDITION a CHAQUE iteration de la boucle (~50 fois/seconde en
//   regime normal, meme sans playlistGenTask() actif) -- juste avant les
//   operations socket/LWIP de mqttTask lui-meme, candidat plus direct que
//   le precedent (c'est la MEME tache qui se bloque dans LWIP). Fix
//   identique : lecture non protegee de g_plGenStatus.active, mutex retire
//   entierement de ce point (plus jamais pris ici, meme si active=true --
//   le check g_sdOpInProgress||plGenActiveNow n'a de toute facon besoin
//   que d'un indice approximatif, pas d'une lecture strictement a jour).
//   Pas encore teste sur materiel reel.
//
// v65 - 2026-08-10 - safe-modify - Correctif cible suite a la regression
//   bissectee au commit git "v95/4c663fb" (30 juillet, introduction de
//   sdAccessMutex) : gifPlayFrameCompat() (tourne a CHAQUE frame affichee)
//   et openNextGif() (chaque transition entre 2 GIFs) prenaient
//   systematiquement sdAccessMutex (xSemaphoreTake/Give), meme quand
//   playlistGenTask() n'a jamais tourne (99% du temps reel) -- des
//   milliers d'operations FreeRTOS bas niveau par minute sur le chemin le
//   plus chaud du firmware, sur le meme coeur que mqttTask(), augmentant
//   la probabilite de collision avec son propre verrou LWIP interne
//   (voir memoire projet, deadlock mqttTask/LWIP deja documente et
//   reproduit systematiquement via rafale MQTT ciblee). Fix : lecture NON
//   PROTEGEE de g_plGenStatus.active en pre-check rapide (meme convention
//   que g_sdOpInProgress ailleurs dans ce fichier) -- sdAccessMutex n'est
//   desormais pris QUE si une generation semble reellement en cours.
//   Risque residuel accepte : une frame rare non protegee pendant la
//   fenetre de demarrage d'un scan, tres inferieur au cout systematique
//   actuel. Pas encore teste sur materiel reel.
//
// v64 - 2026-08-09 - safe-modify - Suite du diagnostic 3do : le crash
//   mqttTask/LWIP reproduit en rafale MQTT ciblee (BattleSport ->
//   CaptainQuazar -> Cyberia, tous 1 frame, flag N/FAST) a ete confirme
//   sur v63 (ELF SHA different du build precedent, lignes [DIAG]
//   presentes -- donc vrai test v63, pas un ancien binaire). Utilisateur a
//   refute l'hypothese "jamais teste aussi vite avant" (defilements
//   longs deja pratiques historiquement lors des sessions de resolution
//   de lenteur d'affichage) -- mes changements du jour (v60-v63) restent
//   donc suspects. Les 2 lignes [DIAG] (v63, Serial.println() inconditionnel
//   + concatenation String, dans le chemin chaud CMD_GAME) regatees
//   derriere CMD_GAME_DEBUG_LOGS (desactivees par defaut) pour ecarter cet
//   overhead comme confondeur -- garde-fou heap (v60-v62) et
//   reordonnancement loop() (v62) CONSERVES pour ce test (a re-tester sans
//   eux si le crash persiste malgre le retrait des logs). Pas encore
//   teste sur materiel reel.
//
// v63 - 2026-08-09 - safe-modify - DIAGNOSTIC TEMPORAIRE (demande
//   utilisateur : determiner si seuls les systemes flag L sont impactes
//   par les crashs/gels raw565pack, ou tout raw565pack quel que soit le
//   flag systeme). Ajout de 4 Serial.println("[DIAG] ...") TOUJOURS
//   VISIBLES (pas gates par CMD_GAME_DEBUG_LOGS) dans processPendingMqttCommand()
//   CMD_GAME : slowFlag/isSlow a l'entree, sysT sur le chemin FAST, cached
//   et sysT sur le chemin SLOW. Objectif : confirmer directement dans le
//   log serie, pour chaque jeu teste, son flag reel (L/N) et son type
//   (g/p/B) sans avoir a activer tout CMD_GAME_DEBUG_LOGS (trop verbeux).
//   A RETIRER (ou regater derriere CMD_GAME_DEBUG_LOGS) une fois
//   l'investigation terminee -- pas un correctif fonctionnel.
//
// v62 - 2026-08-09 - safe-modify - Suite de v61, deux corrections
//   distinctes issues de tests reels utilisateur le meme jour :
//   1) Blocage confirme et reproduit plusieurs fois (Zool2 55 frames, puis
//      ZakMcKracken 87 frames) : ecran DMD fige sur un raw565pack, PLUS
//      AUCUN changement de jeu traite/logue, alors que mqttTask() continue
//      des cycles connecting/connected toutes les ~89s+10s (log tres
//      regulier). Analyse : loop() (ligne 5410) appelait handleWebConfig()
//      (webServer->handleClient(), passe par la couche socket LWIP) AVANT
//      processPendingMqttCommand() -- si handleWebConfig() se bloque sur
//      un verrou LWIP bas niveau retenu ailleurs (meme famille que le
//      deadlock mqttTask/LWIP deja documente, backtrace decode
//      anterieurement : sys_mutex_lock/xQueueSemaphoreTake), TOUTE
//      l'iteration de loop() reste bloquee avec lui, y compris
//      processPendingMqttCommand() -- pendingCmd (un seul slot) se fait
//      alors ecraser silencieusement par chaque nouveau message MQTT recu
//      entre-temps, sans jamais etre traite ni logue. Fix : appel de
//      processPendingMqttCommand() deplace en TOUT PREMIER dans loop(),
//      avant handleWebConfig(). Ne resout pas la cause racine (verrou hors
//      de portee du code applicatif) mais garantit que la commande en
//      attente AU DEBUT de chaque iteration est bien consommee avant tout
//      risque de blocage sur la partie web.
//   2) Nouveau crash confirme (abort() std::terminate/make_shared<VFSFileImpl>,
//      backtrace decode) sur 3 changements de jeu tres rapproches (moins
//      de 700ms) -- PAS dans le chemin protege par le garde-fou v60/v61
//      (dispatch 'B'/'g'/'p') mais dans le dessin du MASK SYSTEME
//      (drawRaw565(maskBase+".raw565"), appele plus tot dans CMD_GAME,
//      avant meme la logique de type de jeu). Le garde-fou v60/v61 ne
//      couvrait qu'UN site d'appel parmi plusieurs. Fix : garde-fou
//      CENTRALISE directement dans drawRaw565() (verifie une seule fois,
//      protege TOUS les appelants -- mask systeme, repli 'B', repli 'g')
//      au lieu de dupliquer la verification a chaque site d'appel.
//   Pas encore teste sur materiel reel.
//
// v61 - 2026-08-09 - safe-modify - Bug confirme par test reel utilisateur
//   sur v60 : "il n'y a plus jamais de rawpack de lu" -- log serie montre
//   des dizaines de CMD_GAME sur amiga600 sans UNE SEULE ligne "[GIF] open
//   OK raw565pack", et rien d'autre non plus (ni raw565 ni defaut) --
//   silence total. Cause : le seuil v60 (8500) etait mal calibre. Le
//   plancher NORMAL de ESP.getMaxAllocHeap() en fonctionnement sain
//   tourne en continu autour de 4596-5876 (deja documente ailleurs dans
//   ce projet, du au setvbuf(4096) de SD.open() -- PAS une anomalie),
//   donc maxalloc<8500 etait vrai quasi en permanence : le garde-fou
//   interceptait SYSTEMATIQUEMENT avant meme d'essayer le raw565pack.
//   Fix : seuil CMD_GAME_MIN_HEAP_FOR_FILE_OPEN abaisse a 3000 (sous ce
//   plancher normal, pour ne plus intercepter le fonctionnement sain).
//   Egalement : les 2 lignes de log du declenchement du garde-fou (avant
//   caches derriere CMD_GAME_DEBUG_LOGS=false, donc silencieuses --
//   explique pourquoi le bug ci-dessus etait invisible dans les logs)
//   rendues TOUJOURS visibles (evenement rare/exceptionnel, pas du spam
//   par jeu) pour rester diagnosticable a l'avenir sans activer tous les
//   logs verbeux. Pas encore teste sur materiel reel.
//
// v60 - 2026-08-09 - safe-modify - Demande utilisateur suite a plusieurs
//   crashs reels confirmes (abort() dans lock_init_generic lors d'un
//   SD.open() en heap tres bas, sur amiga600/Zork* entre autres) :
//   garde-fou heap bas dans le chemin lent CMD_GAME, MAIS le repli ne se
//   declenche QUE si ESP.getMaxAllocHeap() < CMD_GAME_MIN_HEAP_FOR_FILE_OPEN
//   (8500 octets) -- jamais systematiquement sur un flag systeme 'B'.
//   Comportement normal (heap suffisant) inchange : 'B' suit toujours le
//   chemin 'g' (raw565pack via openGif() en premier). Si heap bas :
//   - flag 'B' -> tente drawRaw565(gameBase+".raw565") directement (une
//     seule lecture SD de 8192 octets, sans .meta ni cache de delais,
//     donc moins couteux que raw565pack) avant d'abandonner ;
//   - flag 'g'/'p' purs, ou 'B' sans .raw565 propre a ce jeu -> repli
//     direct sur drawDefaultRaw565Cached() (zero allocation, deja en RAM)
//     au lieu de tenter l'ouverture et risquer l'abort().
//   Pas encore teste sur materiel reel.
//
// v59 - 2026-08-09 - safe-modify - Demande utilisateur : rendre desactivables
//   les logs verbeux de CMD_GAME (19 Serial.println, la plupart avec
//   plusieurs concatenations de String Arduino, tournant a CHAQUE
//   changement de jeu sur les systemes lents) -- piste de test pour la
//   fragmentation heap observee (concatenation String = plusieurs
//   malloc/free de tailles variees par appel, cause classique documentee
//   de fragmentation sur ESP32/Arduino). Nouveau const bool
//   CMD_GAME_DEBUG_LOGS (desactive par defaut) enveloppe les 19 lignes.
//   Pas une correction confirmee -- un test pour isoler si la
//   fragmentation vient de la ou d'ailleurs. Repasser a true pour
//   retrouver le detail complet si besoin de redeboguer le flux
//   CMD_GAME.
//
// v58 - 2026-08-09 - safe-modify - Mitigation (pas un vrai fix -- cause
//   racine hors de portee du code applicatif) du deadlock mqttTask deja
//   documente (backtrace decode via addr2line a 2 reprises : blocage
//   dans PubSubClient::connect() -> appels LWIP internes ->
//   xQueueGenericSend/vPortExitCritical, jamais debloque avant le
//   watchdog -> abort()+reboot). Confirme une 3e fois par l'utilisateur,
//   cette fois sans watchdog : gel de ~101s de TOUT l'appareil (pas
//   seulement MQTT -- l'allocateur heap ESP32 utilise un verrou global
//   partage entre les 2 coeurs, un deadlock LWIP cote mqttTask peut donc
//   geler toute allocation memoire cote loop(), meme sur l'autre coeur),
//   suivi d'une recuperation automatique (alerte orange "RecalBox non
//   connectee" affichee une fois mqttClient.connect() enfin debloque en
//   echec, puis reprise normale).
//   mqttTask() n'attend desormais plus AU MOINS MQTT_WIFI_SETTLE_MS
//   (1.5s) apres une transition WiFi deconnecte->connecte avant de
//   tenter mqttClient.connect() -- reduit la fenetre de collision avec
//   la tache interne du driver WiFi (WiFi.setAutoReconnect(true)), qui
//   peut encore manipuler la pile socket juste apres une reconnexion.
//   Piste, pas une certitude : l'incident du log fourni par l'utilisateur
//   n'a PAS de reconnexion WiFi visible juste avant (WiFi deja stable
//   depuis longtemps) -- ce fix ne couvre donc pas forcement CE cas
//   precis, mais reduit un risque reel identifiable sans pretendre
//   corriger la cause profonde (verrou LWIP bas niveau).
//   PAS ENCORE teste sur materiel reel.
//
// v57 - 2026-08-09 - safe-modify - 2 bugs/retours sur le v56 (ecran "mode
//   secours AP") apres test reel :
//   1. Le SSID/IP ne ressortait PAS en blanc malgre le mecanisme deja en
//      place (g_sdOpSubMsgWhiteFrom) -- bug reel : le global n'etait
//      JAMAIS positionne aux 2 sites qui construisent g_sdOpSubMsg dans
//      maintainApRecovery()/setupWiFiFromConfig(), restait donc a sa
//      valeur par defaut -1 (comportement 1-couleur inchange). Fix :
//      calcule desormais la longueur du prefixe (trJoinWifi(ssid).length()
//      - ssid.length(), meme principe pour trOpenInBrowser()) et
//      positionne g_sdOpSubMsgWhiteFrom aux 2 sites.
//   2. Demande utilisateur : pause sur le SSID/IP une fois entierement
//      revele par le defilement (au lieu de reduire la vitesse partout,
//      qui aurait retarde tout le message y compris le prefixe). Nouveau
//      g_sdOpSubMsgPauseUntil : des que le defilement de la ligne 2
//      atteint la position ou la fin de la chaine (donc le SSID/IP en
//      blanc) est entierement visible a l'ecran, pause ~1.8s avant de
//      reprendre le defilement -- laisse le temps de lire sans repasser
//      par une vitesse plus lente sur tout le message.
//   3. Demande utilisateur : le SSID doit toujours s'afficher en premier
//      (avant l'IP). Bug reel trouve : le minuteur d'alternance
//      comparait millis() ABSOLU (temps ecoule depuis le tout premier
//      boot) a "lastToggle", initialise a 0 -- si le boot avant d'entrer
//      en mode secours prend deja plus de 6s (frequent), le tout 1er
//      basculement se declenchait quasi immediatement, montrant l'IP en
//      premier au lieu du SSID. Fix : minuteur desormais base sur
//      "elapsed" (temps ecoule DEPUIS l'entree en mode secours), garantit
//      une vraie fenetre de 6s de SSID avant le 1er basculement.
//
// v56 - 2026-08-09 - safe-modify - Suite immediate du v55 (ecran "mode
//   secours AP"), retour utilisateur apres relecture -- meme en corrigeant
//   le reset intempestif du defilement, la ligne 2 restait trop lente pour
//   parcourir tout le prefixe + SSID/IP dans la fenetre de 6s entre 2
//   bascules ("ca coupe la fin des messages avant qu'ils soient complets").
//   2 changements demandes :
//   1. Vitesse de defilement x4 (1px -> 4px par tick de 100ms, lignes 1 ET
//      2 de MODE_CONFIG) -- calcule pour que le message le plus long
//      ("Ouvrez dans un navigateur http://192.168.4.1") ait le temps de
//      reveler completement le SSID/IP en ~3.4s au lieu de ~13.6s, avec
//      marge dans la fenetre de 6s.
//   2. Le SSID/IP ressort desormais en BLANC (0xFFFF) plutot que la meme
//      couleur que le prefixe d'instruction -- nouveau global
//      g_sdOpSubMsgWhiteFrom (index a partir duquel basculer en blanc,
//      -1 = desactive/comportement inchange pour tous les autres ecrans
//      MODE_CONFIG) + nouvelle fonction partagee drawSdOpSubMsgAt(x),
//      utilisee par webDmdForceRedraw() ET le bloc de defilement de
//      loop() pour ne pas dupliquer la logique 2-couleurs. Seul
//      maintainApRecovery() positionne ce nouveau global -- jamais de
//      fuite vers les autres ecrans (la sortie du mode secours AP passe
//      toujours par un ESP.restart(), qui reinitialise ce global a -1).
//   PAS ENCORE teste sur materiel reel.
//
// v55 - 2026-08-08 - safe-modify - Fix bug signale par l'utilisateur sur
//   l'ecran "mode secours AP" (maintainApRecovery(), declenche par le
//   script Recalbox "WiFi Recovery DMD") : "sursaut" du defilement de la
//   ligne 2, SSID/IP jamais visibles, mots qui semblent se melanger.
//   Cause reelle (tracee par lecture du code, pas testee sur materiel) :
//   la mise a jour du compte a rebours (ligne 1, CHAQUE SECONDE) passait
//   par g_configDmdDirty=true -> webDmdForceRedraw(), qui remet aussi a
//   zero le defilement de la ligne 2 (g_sdOpScrollOffset) -- alors que
//   seule la ligne 1 avait change. Le SSID/l'IP, situes en fin de chaine
//   apres un long prefixe ("Rejoignez le wifi "/"Ouvrez dans un
//   navigateur "), n'avaient donc jamais le temps de defiler jusqu'a
//   l'ecran avant d'etre remis a zero la seconde suivante. Fix : la mise
//   a jour du countdown redessine desormais directement la ligne 1 seule
//   (meme rendu que webDmdForceRedraw() pour cette ligne), sans toucher
//   a g_configDmdDirty ni a l'etat de defilement de la ligne 2.
//   PAS ENCORE teste sur materiel reel.
//
// v54 - 2026-08-07 - safe-modify - Refonte demandee des 3 indicateurs DMD
//   (vert "RecalBox connectee", orange "RecalBox hors ligne", rouge
//   desormais traduit) suite au constat que meme le texte raccourci v53
//   restait contraignant sur 1 seule ligne :
//   - Passage sur 2 lignes centrees (nouvelle fonction partagee
//     drawTwoLineCenteredOverlay(), remplace la logique dupliquee dans
//     les 3 fonctions de dessin) avec police ADAPTATIVE : taille 2
//     (12px/caractere, plus lisible) si les 2 lignes tiennent dans
//     RAW565_W=128px, repli automatique sur taille 1 (6px/caractere)
//     sinon -- calcule independamment par alerte/langue.
//   - Symbole ASCII d'humeur ajoute en fin de 2e ligne (demande
//     utilisateur) : ":)" vert, ":/" orange (interrogatif/pas
//     convaincu), ":(" rouge -- pas de gras (double-dessin ombre noire
//     existant conserve tel quel, pas de passes supplementaires).
//   - Alerte rouge "No wifi, No Recalbox" : etait volontairement fixe/
//     non traduite depuis le 2026-08-05 (v52) -- demande utilisateur de
//     la traduire desormais que la place sur 2 lignes le permet.
//     Nouvelle trNoWifiNoRecalbox(). FR "Pas de wifi"/"Pas de Recalbox",
//     EN "No wifi"/"No Recalbox", ES "Sin wifi"/"Sin Recalbox".
//   - trRecalboxConnected()/trRecalboxDisconnected() changent de
//     signature (String&,String& en sortie au lieu d'un retour String
//     unique) pour porter les 2 lignes.
//   PAS ENCORE teste sur materiel reel (notamment le cas taille 2 sur
//   2 lignes qui remplit exactement les 32px de hauteur de l'ecran sans
//   marge pour l'ombre du bas -- devrait etre clippe silencieusement par
//   la lib d'affichage, a verifier visuellement).
//
// v53 - 2026-08-07 - safe-modify - Texte de l'alerte orange "RecalBox non
//   connectee"/"not connected"/"no conectada" (v52) depassait la largeur
//   de l'ecran DMD (RAW565_W=128px, budget 21 caracteres a taille de
//   police 1/6px-car) sur les 3 langues : FR 23 car., EN 23 car., ES 22
//   car. -- toutes en debordement, pas seulement le francais (bug
//   signale par l'utilisateur sur le FR, verifie ensuite sur les 3).
//   trRecalboxDisconnected() raccourci : "RecalBox deconnectee" (FR, 20
//   car.), "RecalBox offline" (EN, 17 car.), "RecalBox offline" (ES,
//   17 car. -- terme technique repris tel quel, "disconnected"/
//   "desconectada" restent trop longs meme seuls).
//
// v52 - 2026-08-05 - safe-modify - Fusion dev/tous-txt-filter -> master
//   (demande explicite utilisateur), tests materiel confirmes OK par
//   l'utilisateur pour ce lot. RETRO_VERSION (splash boot, ecran physique)
//   passee de "Raw565 Ed. dev12" a "Raw565 Ed. v12" -- retire le prefixe
//   "dev" devenu inexact une fois sur master (meme demande explicite).
//   Suite immediate (meme jour, meme v52) : demande explicite utilisateur
//   "limiter l'affichage des images d'alerte de connexion recalbox a 3
//   fois (initial, 60s, 120s)". Les indicateurs rouge "No wifi, No
//   Recalbox" et orange "RecalBox non connectee" (v51) se repetaient
//   indefiniment toutes les 60s tant que le probleme persistait --
//   plafonnes desormais a 3 occurrences par episode de coupure via 2
//   nouveaux compteurs locaux (wifiAlertCount/recalboxDisconnectedAlertCount,
//   mqttTask()), remis a 0 des que la connexion revient (une nouvelle
//   coupure ulterieure redeclenche donc bien 3 affichages a son tour).
//   Compilation via compile.ps1 : OK. PAS ENCORE teste sur materiel reel.
//
// v51 - 2026-08-05 - safe-modify - Refonte complete premier demarrage/AP/
//   mode config (plan valide en mode Plan, voir memoire projet) + 2
//   indicateurs visuels DMD. Resume :
//   1. setupWiFiFromConfig() : repli AP sur echec WiFi ne se declenche plus
//      que si g_firstBoot est vrai (WiFi injoignable + config deja complete
//      => demarrage normal, plus de reboot force en AP).
//   2. setup() : needWebConfigMode = (playlist vide) || (IP Recalbox vide)
//      || g_firstBoot, remplace les usages isoles de g_firstBoot (recalboxIP
//      n'etait auparavant jamais teste comme declencheur du mode config).
//   3. Bug ecran "DMD WEB CONFIG"+"0.0.0.0" en mode AP pur corrige (repli
//      0.0.0.0->softAPIP()->192.168.4.1 ajoute a triggerWebConfigModeSoft()
//      et son duplicata inline upload).
//   4. Indicateur rouge clignotant "No wifi, No Recalbox" (WiFi injoignable,
//      1ere tentative puis toutes les 60s) et indicateur orange clignotant
//      "RecalBox non connectee" (WiFi OK mais mqttClient.state()==-2) --
//      tous deux : image de secours default.raw565, affichage temporise 5s
//      puis reprise automatique de la playlist, place entre 2 GIFs (jamais
//      en coupant une animation en cours).
//   Voir web_config.h v51 pour le volet interface web (first_boot n'est plus
//   efface par un simple affichage de page, modale d'aide, alerte champs
//   essentiels vides, brouillon localStorage multi-pages, fix language=).
//   Compilation via compile.ps1 : OK (64% flash, 28% RAM). Test materiel
//   reel EN COURS (2026-08-05) : messages d'alerte web + DMD + modale
//   d'aide confirmes OK par l'utilisateur ; reste du parcours (AP/premier
//   demarrage complet, coupure WiFi/MQTT reelle prolongee) PAS ENCORE
//   teste.
//
// v50 - 2026-08-03 - safe-modify - Bug reel confirme (retour utilisateur,
//   suite au fix v47) : "Reprendre DMD" alors que RB est en mode clip/demo
//   ne reprenait jamais la playlist -- RB annonce son passage en demo UNE
//   SEULE FOIS (CMD_DEFAULT/CMD_STARTCLIP), pas a chaque nouveau clip, donc
//   v47 (qui affiche l'ecran d'attente et attend un nouveau message MQTT)
//   restait bloque indefiniment dans ce cas precis. Fix : nouveau
//   g_lastMqttWasDefault, memorise le dernier contenu REELLEMENT affiche via
//   MQTT avant l'ouverture du mode config (true=playlist/demo via
//   CMD_DEFAULT/CMD_STARTCLIP, false=system/jeu precis via
//   CMD_SYSTEM/CMD_GAME/CMD_RESUMESYS). webDmdResume() reprend directement
//   la playlist si le dernier etat connu etait deja la playlist (encore
//   valide, RB ne va rien renvoyer de plus), affiche l'ecran d'attente
//   uniquement si c'etait un system/jeu precis (potentiellement perime).
//   Compilation via compile.ps1 : OK. PAS ENCORE teste sur materiel reel.
//
// v49 - 2026-08-03 - safe-modify - Regression du fix v46 confirmee en test
//   reel (retour utilisateur : ca fonctionne mais le delai d'affichage de
//   5-10s de l'ecran "RecalBox connectee" n'est plus respecte, bascule
//   immediate sur playlist) -- v46 avait retire "default" du filtrage de la
//   fenetre de grace pour corriger le blocage indefini quand RB est deja en
//   demo a la connexion, mais du coup un "default" arrivant tres tot (RB
//   deja en demo) s'applique desormais instantanement, sans laisser voir
//   l'ecran de confirmation. Fix : nouveau delai minimum d'affichage
//   MQTT_WAITING_MIN_DISPLAY_MS (7000ms) distinct de la fenetre de grace
//   (1.5s, toujours utilisee pour system/game) -- si un CMD_DEFAULT arrive
//   pendant ce delai, l'action n'est PLUS ignoree (regression v46) ni
//   appliquee tout de suite (bug remonte) : elle est MEMORISEE
//   (g_mqttDefaultPendingAfterMinDisplay) et appliquee automatiquement des
//   que le delai est ecoule (nouveau bloc dans loop()), jamais perdue. Un
//   vrai system/game recu entre-temps annule cette action differee (plus
//   specifique qu'un simple retour a la playlist). Compilation via
//   compile.ps1 : OK. PAS ENCORE teste sur materiel reel.
//
// v48 - 2026-08-03 - safe-modify - Incoherence corrigee par cohorte avec v46
//   (retour utilisateur : RB deja en mode demo/clip a la connexion, jamais
//   bascule sur playlist meme apres plusieurs clips lances) : CMD_STARTCLIP
//   et CMD_RESUMESYS ne remettaient pas g_mqttConnectedScreenUntilMs a 0
//   contrairement aux autres commandes qui peuvent quitter l'ecran d'attente
//   (CMD_STOP/CMD_DEFAULT/CMD_SYSTEM/CMD_GAME, v45/v46) -- ajoute par
//   coherence. Analyse du code n'a PAS trouve d'autre chemin expliquant le
//   symptome exact rapporte (CMD_STARTCLIP appelle deja resumePlaylist()
//   sans condition hors g_sdOpInProgress ; le repli "fallback default.raw565"
//   du mode CMD_GAME lent ne definit ni MODE_PNG ni currentPngPath=
//   DEFAULT_RAW565_PATH, donc ne peut pas a lui seul reactiver le
//   clignotement) -- log serie reel necessaire pour la suite. Compilation
//   via compile.ps1 : OK. PAS ENCORE teste sur materiel reel.
//
// v47 - 2026-08-03 - safe-modify - Demande explicite utilisateur : "Reprendre
//   DMD" (webDmdResume(), bouton web) forcait systematiquement resumePlaylist()
//   meme si la Recalbox etait deja connectee via MQTT -- coupant un contenu
//   RB legitime (partie en cours) au profit de la playlist locale, corrige
//   seulement au prochain evenement MQTT reel. Fix : si mqttClient.connected(),
//   laisse RB reprendre la main (meme traitement que CMD_WAITING_MQTT --
//   image de secours + texte en attendant le prochain vrai message) au lieu
//   de forcer la playlist. Playlist forcee uniquement si MQTT n'est PAS
//   connecte (aucune autre source de contenu). Compilation via compile.ps1 :
//   OK. PAS ENCORE teste sur materiel reel.
//
// v46 - 2026-08-03 - safe-modify - Bug reel confirme (retour utilisateur) :
//   la detection clip/demo ne fonctionnait pas si la Recalbox etait DEJA en
//   mode demo au moment ou le firmware se connecte a MQTT et affiche l'ecran
//   d'attente -- son message "marquee/cmd/default" arrive alors quasi
//   instantanement (comme un retenu), dans la fenetre de grace de 1.5s
//   (MQTT_WAITING_GRACE_MS, voir v15/v16), et etait ignore a tort. Sans la
//   reprise auto par delai (retiree en v45), l'ecran d'attente restait donc
//   bloque indefiniment dans ce cas precis. Fix : "default" retire du filtre
//   de la fenetre de grace (system/game restent filtres, seuls a risquer
//   d'afficher un jeu perime) -- voir commentaire complet dans
//   onMqttMessage(). Compilation via compile.ps1 : OK. PAS ENCORE teste sur
//   materiel reel.
//
// v45 - 2026-08-03 - safe-modify - 3 bugs confirmes en test reel sur l'ecran
//   "RecalBox connectee" (drawRecalboxConnectedOverlay(), CMD_WAITING_MQTT) :
//   (1) le clignotement noircissait un bandeau plein (fillRect(...,0)) au
//   lieu de laisser voir l'image de fond pendant la phase "invisible" --
//   corrige en redessinant la bande depuis le cache RAM defaultRaw565Buf
//   (deja charge a cet instant par CMD_WAITING_MQTT) au lieu de noircir.
//   (2) texte positionne pres du bas (y=24 fixe, hauteur panneau=32) au lieu
//   d'etre centre verticalement -- corrige (textY=(RAW565_H-8)/2).
//   (3) bascule vers la playlist auto au bout de MQTT_CONNECTED_SCREEN_MS
//   (10s) meme si la Recalbox reste connectee -- confirme par l'utilisateur
//   comme un vrai bug de conception, pas juste un delai trop court : la
//   logique voulue est d'attendre INDEFINIMENT un vrai message MQTT tant que
//   la Recalbox est allumee, c'est ELLE qui decide quand revenir a la
//   playlist (CMD_DEFAULT, pont marquee sur veille/lecture d'un clip),
//   jamais un delai arbitraire cote DMD. MQTT_CONNECTED_SCREEN_MS et le bloc
//   de reprise auto par delai retires entierement de loop() ;
//   g_mqttConnectedScreenUntilMs devient un simple drapeau "ecran d'attente
//   actif" (pose a CMD_WAITING_MQTT, remis a 0 par CMD_STOP/CMD_DEFAULT/
//   CMD_SYSTEM/CMD_GAME) utilise uniquement pour piloter le clignotement.
//   Compilation via compile.ps1 : OK. PAS ENCORE teste sur materiel reel.
//
// v44 - 2026-08-03 - safe-modify - Demande explicite utilisateur : version
//   affichee au splash boot (RETRO_VERSION, ecran physique) passee de
//   "Raw565 Ed. dev_pl" a "Raw565 Ed. dev12" -- distinct du numero de
//   version safe-modify interne de ce fichier.
//
// v43 - 2026-08-03 - safe-modify - Suite de v42 (question utilisateur :
//   "Reprendre DMD" apres une copie relance la playlist ET MQTT, mais sans
//   les 3 caches sautes -- est-ce un probleme ?). Reponse : pas pour la
//   playlist (aucune dependance), mais sysDefaultType()/sysDefaultSlowFlag()/
//   findInGamesCache() renvoyaient silencieusement '?'/'N' en permanence
//   pour tout systeme/jeu si le cache n'avait jamais ete charge -- pas un
//   crash (replis existants sur PNG/GIF), mais des icones systeme/jeu plus
//   lentes/potentiellement mal choisies jusqu'au prochain reboot complet.
//   Choix retenu (vs forcer un reboot complet a "Reprendre DMD", qui aurait
//   annule tout l'interet du reboot cible rapide) : chargement PARESSEUX,
//   meme principe deja utilise par ensureDefaultRaw565Cached() -- nouveaux
//   sysCacheLoadAttempted/gamesCacheLoadAttempted, nouvelles
//   ensureSysDefaultCacheLoaded()/ensureGamesIndexLoaded() appelees en tete
//   de sysDefaultType()/sysDefaultSlowFlag()/findInGamesCache(), rechargent
//   le .dat/.bin existant (jamais buildSysDefaultCache(), scan recursif
//   trop long pour un chemin pouvant etre atteint en plein evenement MQTT)
//   une seule fois au premier vrai besoin si jamais charge au boot. Sur un
//   boot normal, les deux flags sont mis a true juste apres le chargement
//   eager habituel dans setup() -- aucun changement de comportement/cout
//   sur le chemin de boot normal. Compilation via compile.ps1 : OK. PAS
//   ENCORE teste sur materiel reel.
//
// v42 - 2026-08-02 - safe-modify - Demande explicite utilisateur : sur un
//   boot "reboot cible mode config" (g_skipPlaylistForConfig), sauter le
//   chargement des 3 caches lies a l'affichage GIF/MQTT (cache systemes
//   systems_cache.dat, image de secours default.raw565, cache jeux
//   games_cache.bin) -- aucun des trois n'est utilise pendant le mode
//   config (MQTT bloque par g_sdOpInProgress, aucun GIF ouvert), et ce boot
//   n'a qu'un seul but : liberer le heap au plus vite pour demarrer une
//   copie. force_config_boot desormais lu des le premier passage de lecture
//   de config.ini (avant ces 3 chargements), pas seulement dans
//   loadConfig() (appelee apres) qui le relit de toute facon sans effet de
//   bord (aucune ecriture entre les deux lectures). L'index playlist (.idx)
//   reste charge sur ce chemin (cout negligeable, ~7ms) pour que "Reprendre
//   DMD" continue de fonctionner pour la lecture playlist simple -- les 3
//   caches sautes ne servent qu'aux evenements MQTT systeme/jeu, qui ne
//   peuvent de toute facon pas survenir avant un reboot complet normal.
//   Compilation via compile.ps1 : OK. PAS ENCORE teste sur materiel reel.
//
// v41 - 2026-08-02 - safe-modify - Reintroduction du reboot cible mode
//   config (g_skipPlaylistForConfig/force_config_boot/g_playlistStartedThisBoot),
//   retire en v37 (commit "v93") sur la foi d'une comparaison qui ne portait
//   pas sur ce symptome precis. Cause reelle (memoire projet, deja
//   documentee) : chaque SD.open() d'un GIF alloue en interne un buffer
//   setvbuf(4096) jamais recycle proprement -- apres quelques dizaines de
//   GIFs, ESP.getMaxAllocHeap() plafonne durablement vers 4500-5300 octets,
//   quel que soit le temps ecoule ensuite. Confirme en test reel 2026-08-02 :
//   avec le garde heap<6000 de l'upload (web_config.h v42) seul, ce plafond
//   bloquait ~99% des uploads des que la playlist avait tourne un moment.
//   `requestReboot` (variable + check dans loop()) etait deja reste en place,
//   orphelin, depuis le retrait v37 -- reutilise tel quel. Bloc de boot
//   dedie replace a l'identique de l'ancienne implementation (juste avant le
//   check playlistName.length()==0), `g_playlistStartedThisBoot=true` pose
//   au premier openNextGif() de boot. Le chantier de fond (remplacer
//   SD.open() par fopen()/setvbuf() statique pour la lecture GIF) est traite
//   separement sur une branche dev dediee -- ce reboot reste le contournement
//   en attendant. Compilation via compile.ps1 : OK. PAS ENCORE teste sur
//   materiel reel.
//
// v40 - 2026-08-01 - safe-modify - Partie C du plan "cache_master_gifs" :
//   renommage automatique de l'etiquette de volume SD au boot vers
//   "RecalBoxDMD" (11 caracteres, limite FAT classique) si elle ne
//   correspond pas deja -- f_getlabel()/f_setlabel() (API FatFs bas
//   niveau, deja compilees dans ce core), juste apres SD.begin() reussi.
//   Non bloquant en cas d'echec (carte protegee en ecriture, etc.), log
//   uniquement. #include "ff.h" ajoute. Compilation via compile.ps1 : OK
//   (0 erreur, 63% flash, 29% RAM). PAS ENCORE teste sur materiel reel.
//
// v39 - 2026-08-01 - safe-modify - Partie B du plan "cache_master_gifs" :
//   struct PlaylistGenStatus, retrait des champs isResync/foldersChanged/
//   linesAdded/linesRemoved (ajoutes pour tousSyncTask(), lui-meme retire
//   entierement cote web_config.h -- voir son changelog v32 pour le detail
//   complet du chantier). Compilation via compile.ps1 : OK (0 erreur, 63%
//   flash, 29% RAM). PAS ENCORE teste sur materiel reel.
//
// v38 - 2026-07-30 - safe-modify - Demande utilisateur : version affichee au
//   splash boot (RETRO_VERSION) passee de "Raw565 Ed. dev11" a "Raw565 Ed.
//   dev_pl" (branche dev/tous-txt-filter). "Raw565 Ed. dev_playlist" ne
//   rentrait pas (23 caracteres = 138px, ecran raw565 = 128px de large) --
//   abrege en gardant "Ed." (demande explicite) plutot que de le retirer.
//
// v37 - 2026-07-28 - safe-modify - Resynchronisation de cet historique,
//   reste fige sur v36 pendant plusieurs sessions alors que le code a
//   beaucoup change entre-temps (suivi fait via les commits git, pas ce
//   changelog -- v36 ci-dessous decrit un etat depuis longtemps obsolete,
//   source de confusion si lu sans le git log). Recap des changements reels
//   depuis v36, dans l'ordre :
//   - Mecanisme de reboot cible mode config (reintroduit en v36) RETIRE A
//     NOUVEAU et definitivement (commit git "v93") : comparaison avec
//     l'ancienne version fonctionnelle RecalBox_DMDv10_scriptsRB (flashee,
//     testee, fonctionne SANS ce reboot ni garde heap) a montre que le vrai
//     probleme etait ailleurs (voir points suivants) -- g_skipPlaylistForConfig/
//     g_playlistStartedThisBoot/sendRebootingPage/requestReboot supprimes.
//   - Cause racine reelle des blocages "generation de playlist" trouvee :
//     f.readString() chargeant tout le fichier en memoire (jusqu'a 40-44s de
//     blocage ET un resultat FAUX sur une grosse playlist, heap fragmente) --
//     remplace par une lecture en blocs fixes de 512 octets partout.
//   - Generation de playlist transformee en machine a etats non bloquante
//     avec vraie progression web (polling), page verrouillee pendant la
//     generation, bouton Arreter, edition d'une playlist existante par
//     pre-cochage des dossiers.
//   - Ecran "RecalBox connectee" (texte fr/en/es superpose a l'image de
//     secours default.raw565) + reprise automatique de la playlist apres 5s
//     au lieu d'attendre indefiniment le 1er message MQTT reel (commit git
//     "v94", fusionne sur master, valide sur materiel reel).
//   - BRANCHE DEV (ce fichier) : la machine a etats de generation de playlist
//     est deplacee sur sa propre tache FreeRTOS (playlistGenTask(), mirroir
//     de mqttTask()) -- une lenteur SD localisee (confirmee sur plusieurs
//     dossiers reels, simple listing sans lecture de contenu) ne bloque plus
//     loop() (donc le serveur web/le bouton Arreter/reboot) pendant le scan.
//     sdAccessMutex protege les acces SD partages avec la lecture GIF
//     (gifPlayFrameCompat()/openNextGif(), tentative NON bloquante + repli
//     gracieux cote loop() -- seule la tache de fond peut attendre bloquant).
//     Voir le commentaire complet pres de PlaylistGenStatus, juste avant
//     #include "web_config.h". PAS ENCORE teste sur materiel reel.
//
// v36 - 2026-07-27 - safe-modify - BRANCHE DEV : reintroduction du reboot
//   cible mode config (retire en v35), SYSTEMATIQUE cette fois (toutes les
//   pages de config, pas seulement MEDIA comme avant v77). Cause reelle
//   trouvee via logs Serial materiels reels (deux boots complets fournis par
//   l'utilisateur) : mettre en pause un GIF en cours (webDmdPause(), appele
//   par triggerWebConfigMode() dans web_config.h) provoque a lui seul un
//   effondrement de ESP.getMaxAllocHeap() (~4596 octets) par fragmentation
//   (le heap libre TOTAL augmente au meme instant -- ce n'est pas un manque
//   de memoire, c'est de la fragmentation), meme apres un seul GIF ouvert --
//   passe sous le seuil de garde "< 6000" deja utilise par
//   scanGifDirsRaw(), rendant /lsgifdirs definitivement vide pour le reste
//   du boot (BASIC comme MEDIA, puisque BASIC scanne aussi la SD depuis
//   v79 pour la generation de playlist). Restaure a l'identique de la
//   version pre-v35 : g_skipPlaylistForConfig/force_config_boot (config.ini),
//   g_playlistStartedThisBoot, requestReboot, le bloc dedie dans setup() qui
//   saute entierement la playlist/l'ouverture de GIF quand le flag est pose,
//   et le check requestReboot dans loop(). Cote web_config.h :
//   triggerWebConfigMode() redevient bool (voir son changelog v88) et decide
//   du reboot selon g_playlistStartedThisBoot. Le reste du retrait v35 (pas
//   de cache par dossier, pas de navigation/suppression fichier par fichier
//   dans MEDIA) reste inchange. PAS ENCORE teste sur materiel reel.
//
// v35 - 2026-07-27 - safe-modify - BRANCHE DEV, pivot majeur : decision
//   utilisateur de retirer completement la navigation/suppression de
//   fichiers INDIVIDUELS dans un dossier depuis MEDIA (le fait que
//   certains dossiers soient accessibles et d'autres non selon leur statut
//   de cache posait un probleme d'experience utilisateur) -- remplace a
//   terme par un ajout a l'outil PC pour composer des playlists
//   personnalisees (choix de GIF individuels, potentiellement avec
//   miniatures) -- a etudier separement, pas encore commence. Consequence
//   directe : plus besoin du reboot cible mode config (g_skipPlaylistFor
//   Config, force_config_boot, le bloc dedie dans setup()) ni de la machine
//   a etats de cache -- retires. g_playlistStartedThisBoot devenu mort
//   (uniquement lu par la decision de reboot, elle-meme supprimee cote
//   web_config.h) -- retire. loop() n'appelle plus cacheBuilderStep().
//   Verifie explicitement (question utilisateur) que ni le reboot MQTT
//   CMD_REBOOT (Recalbox, "marquee/cmd/reboot") ni le reboot de la page AP
//   (handleWebConfigSaveAP()) ne dependent de ce mecanisme -- deux chemins
//   ESP.restart() entierement separes, non touches. PAS ENCORE teste sur
//   materiel reel.
//
// v34 - 2026-07-27 - safe-modify - BRANCHE DEV : cablage de la nouvelle
//   machine a etats de cache (web_config.h v75). cacheBuilderStep() ajoutee
//   dans loop(), juste apres handleWebConfig() -- avance par petits pas a
//   chaque iteration, aucun cout quand rien a construire (CB_IDLE/CB_DONE).
//   cacheBuilderStart() appelee une seule fois au boot, a l'endroit exact
//   ou warmUpGifCaches() etait appelee avant (v30-v33) : seulement sur le
//   reboot cible mode config (g_skipPlaylistForConfig), jamais pendant une
//   lecture normale de playlist. Contrairement a warmUpGifCaches(),
//   cacheBuilderStart() ne bloque pas -- elle initialise juste l'etat, le
//   scan reel se fait au fil des iterations de loop() suivantes, pendant
//   que la page web reste deja utilisable. PAS ENCORE teste sur materiel
//   reel.
//
// v33 - 2026-07-27 - safe-modify - BRANCHE DEV (dev/cache-externalisation) :
//   suppression du prechauffage bloquant de tous les caches SD au boot
//   (warmUpGifCaches(), v30/v32) -- la fonction elle-meme et tout le
//   systeme de cache SD persistant qu'elle alimentait ont ete retires cote
//   web_config.h (v74, voir son changelog : le navigateur retient
//   desormais le resultat en sessionStorage, chaque dossier n'est plus
//   scanne qu'a la demande). Retire aussi l'affichage DMD associe
//   (trCachingMsg() sur la ligne 1) puisqu'il n'y a plus rien a
//   prechauffer. Consequence attendue : le boot en mode config n'est plus
//   jamais bloque plusieurs minutes par un scan de 18 dossiers avant meme
//   d'afficher la page web -- chaque dossier ne sera scanne (toujours
//   lentement sur les gros dossiers, cout FAT32 intact) qu'au moment ou
//   l'utilisateur clique dessus. PAS ENCORE reteste sur materiel reel.
//
// v32 - 2026-07-27 - safe-modify - Demande utilisateur : afficher un
//   message sur l'ecran DMD pendant le prechauffage des caches SD (v30) --
//   jusqu'ici totalement silencieux visuellement (ecran vierge pendant
//   plusieurs secondes sur une grosse collection, loop() n'ayant pas
//   encore demarre pour rafraichir l'affichage normal). Nouvelle
//   trCachingMsg() (fr/en/es, meme pattern que trConfigPageMsg() etc.) --
//   ligne 1 dessinee une seule fois juste avant l'appel a
//   warmUpGifCaches(). Nouvelle webDmdForceRedraw() (factorisee depuis le
//   bloc d'affichage MODE_CONFIG de loop(), reutilisee telle quelle) --
//   pas appelee directement ici, mais webDmdPause() dessinait deja sa
//   ligne 2 immediatement (mecanisme preexistant pour les progressions
//   d'upload), reutilise par warmUpGifCaches() (web_config.h, meme date)
//   pour afficher "nom_dossier (i/total)" en direct pendant le scan de
//   chaque dossier. Compilation verifiee OK. PAS ENCORE reteste.
//
// v31 - 2026-07-27 - safe-modify - Demande utilisateur : les messages de
//   statut transitoires mirrores sur l'ecran physique du DMD via
//   webDmdPause() (ex: "Mise en cache du contenu, patientez...", "OK",
//   erreurs -- appeles par web_config.h a chaque showMsg() cote page web)
//   restaient affiches indefiniment sur le DMD une fois le process
//   termine, contrairement au popup web qui s'auto-masque deja depuis la
//   v48 (2026-07-26). Nouveaux g_sdOpPersistentSubMsg/Color (message "de
//   fond", pose par triggerWebConfigMode() = IP du DMD) et
//   g_sdOpSubMsgSetAt (horodatage, mis a jour dans webDmdPause()) : en
//   MODE_CONFIG, si g_sdOpSubMsg n'a pas ete mis a jour depuis
//   SD_OP_SUBMSG_EXPIRE_MS (5000ms, meme duree que le cote web) ET differe
//   du message persistant, retour automatique a ce dernier (l'IP). Les
//   ecrans de boot/secours WiFi qui assignent g_sdOpSubMsg directement
//   (hors webDmdPause()) ne sont pas concernes -- g_sdOpSubMsgSetAt reste
//   a 0 dans leur cas, condition d'expiration jamais vraie. Compilation
//   verifiee OK. PAS ENCORE reteste sur materiel reel.
//
// v30 - 2026-07-27 - safe-modify - Demande utilisateur : appel de
//   warmUpGifCaches() (nouvelle, web_config.h meme date) juste apres le
//   reboot cible mode config, avant setupWebConfig() -- construit tous les
//   caches SD (dossiers /gifs + contenu de chaque sous-dossier) en une
//   seule fois pendant que le heap est proche de son maximum, au lieu de
//   payer ce cout plus tard sur des requetes web individuelles avec un
//   heap deja entame. Compilation verifiee OK. PAS ENCORE reteste.
//
// v29 - 2026-07-27 - safe-modify - Test reel du prechauffage (v28) :
//   ECHEC -- maxalloc identique avant/apres (18420->18420) et surtout
//   aucun "[WEB] DMD setMainMsg"/"DMD pause" logue pendant les 3s
//   d'attente, preuve que la requete WiFiClient vers nous-memes
//   (WiFi.localIP():80) n'a jamais ete traitee par le WebServer -- l'auto-
//   connexion via l'IP STA propre ne fonctionne visiblement pas de facon
//   fiable sur ce materiel/reseau (isolation client possible sur la box,
//   ou limite du bouclage lwIP/WiFi). Retire integralement (perdait 3s
//   pour rien). Le meme log a revele un fait plus important en comparant
//   les checkpoints : le vrai gros poste mal attribue precedemment
//   ("1ere page ~16 Ko") est en fait setupWebConfig() elle-meme
//   (creation WebServer + ~25 webServer->on() + begin()) : ~13 Ko a elle
//   seule (31732->18420, AVANT toute requete). La vraie 1ere page reelle
//   ne coute plus que ~3 Ko une fois ce poste isole. Nouveau checkpoint
//   ajoute juste apres setupWebConfig() pour confirmer ce chiffre
//   precisement au prochain test. Chaque webServer->on() alloue 2 objets
//   heap (FunctionRequestHandler + Uri clone(), verifie dans le code
//   source de la lib WebServer ESP32 3.3.11) mais ca ne semble pas
//   suffire a expliquer 13 Ko pour ~25 routes (quelques Ko tout au plus,
//   estimation) -- le reste vient probablement de _server.begin() (socket
//   TCP d'ecoute lwIP), cout d'infrastructure difficilement reductible
//   sans toucher a la configuration ESP-IDF sous-jacente (hors de portee
//   d'un sketch Arduino). Compilation verifiee OK. PAS ENCORE reteste.
//
// v28 - 2026-07-27 - safe-modify - Test reel confirme : meme apres
//   l'optimisation du tri (web_config.h v58), le scan lsgifdirs echoue
//   encore (maxalloc trop bas au moment du scan, ~10-14 Ko, et ne recupere
//   pas entre 2 tentatives dans le meme boot). Logs avec checkpoints (v27)
//   avaient confirme un cout FIXE et ponctuel de ~16 Ko sur le tout premier
//   envoi HTTP du WebServer (chaque page suivante ne coute presque plus
//   rien) -- implementation de la piste de "prechauffage" evoquee : sur le
//   chemin g_skipPlaylistForConfig, juste apres setupWebConfig(), le
//   firmware s'envoie une requete HTTP a lui-meme (WiFiClient vers
//   WiFi.localIP():80, GET /) pour declencher ce cout ponctuel PENDANT le
//   boot (quand il reste ~31 Ko disponibles, juste apres WiFi/NTP) plutot
//   qu'au moment ou l'utilisateur ouvre reellement une page et a besoin de
//   heap pour le scan. Bloquant (jusqu'a 3s max), mais deja attendu par
//   l'utilisateur pendant l'ecran "Redemarrage en cours". Compilation
//   verifiee OK. PAS ENCORE reteste sur materiel reel -- a confirmer :
//   maxalloc juste avant lsgifdirs devrait etre nettement plus haut
//   qu'avant (comparer avec "apres initNTP", ~31 Ko, cible).
//
// v27 - 2026-07-27 - safe-modify - Test reel du reboot cible (v25/v26) :
//   "Reprendre DMD" fonctionne desormais (confirme), mais la liste des
//   sous-dossiers a quand meme echoue cette fois (maxalloc=13812 juste
//   avant le scan, contre 18420 lors d'un essai precedent reussi). Fait
//   marquant : meme playlist sautee, maxalloc chute de 49140 (juste apres
//   boot) a 13812 (juste avant lsgifdirs) -- environ 35 Ko perdus SANS
//   jamais ouvrir de GIF, donc une bonne partie de la perte n'est pas liee
//   a la playlist du tout. Ajout de 2 points de mesure supplementaires
//   pour isoler la source : juste apres setupWiFiFromConfig() et juste
//   apres initNTP() -- permettra de savoir si le cout vient de la
//   connexion WiFi elle-meme ou des allers-retours de pages web (3
//   DMD pause/setMainMsg observes dans le log avant le scan, voir aussi
//   web_config.h meme date pour le point de mesure cote page web).
//   Compilation verifiee OK. PAS ENCORE reteste.
//
// v26 - 2026-07-27 - safe-modify - Bug remonte suite au reboot cible mode
//   config (v25) : "Reprendre DMD" affichait un ecran vide. Cause :
//   resumePlaylist() ne relance l'affichage que si gifCount>0, or gifCount
//   n'est jamais initialise sur le chemin g_skipPlaylistForConfig (aucun
//   chargement de playlist). Fix : ce chemin charge maintenant l'index
//   playlist existant (gifCount, via le fichier .idx deja construit -- pas
//   de rebuildPlaylistCache(), pas de showPlaylistInfoScreen(), pas
//   d'openNextGif()) si la signature du cache est encore valide -- cout
//   heap negligeable (~7ms mesures en conditions reelles pour cette seule
//   etape). "Reprendre DMD" doit desormais fonctionner normalement. Limite
//   acceptee : si le cache playlist est perime a ce moment precis (rare),
//   gifCount reste a 0 pour ce boot -- necessiterait un vrai reboot pour
//   se reconstruire, comme avant l'existence de ce chemin. Compilation
//   verifiee OK. PAS ENCORE reteste sur materiel reel.
//
// v25 - 2026-07-27 - safe-modify - Demande utilisateur : plutot que de
//   continuer a chercher la fuite heap par-GIF (v23/v24, pas encore
//   localisee dans la lib AnimatedGIF/SD), reboot cible en mode config des
//   que la playlist a deja tourne ce boot -- voir web_config.h v55 pour le
//   declenchement cote serveur web. Nouveaux globals : g_skipPlaylistForConfig
//   (lu depuis config.ini "force_config_boot", consomme/remis a "0" des sa
//   lecture dans setup() pour ne jamais boucler), g_playlistStartedThisBoot
//   (mis a true au tout premier openNextGif() du boot, expose a
//   web_config.h). Nouveau garde dans setup() (meme pattern que
//   g_forceApRecovery) : si g_skipPlaylistForConfig, saute directement en
//   MODE_CONFIG (message "page de configuration" + IP) sans jamais lancer
//   playlist/GIF -- le heap reste alors pres de son maximum post-boot
//   (~49 Ko au lieu de ~13 Ko mesures en conditions reelles apres
//   playlist+plusieurs GIFs). Compilation verifiee OK. PAS ENCORE reteste
//   sur materiel reel -- a valider : ouverture config web depuis une
//   session playlist normale doit maintenant rebooter puis afficher la
//   page demandee automatiquement une fois revenu ; un reboot manuel
//   ("Redemarrer") depuis la page config doit lui repartir en boot
//   playlist normal (pas de boucle sur ce nouveau chemin).
//
// v24 - 2026-07-27 - safe-modify - Suite de l'investigation v23 : log reel
//   fourni confirme que le total libre chute AUSSI (pas seulement maxalloc)
//   a chaque GIF ouvert (~4200 octets/ouverture, jamais recupere) --
//   signature d'une vraie fuite, pas juste de la fragmentation. Verifie
//   dans le code source de la lib AnimatedGIF (D:\...\libraries\
//   AnimatedGIF\src\) : pFrameBuffer (alloue par allocFrameBuf(), libere
//   par freeFrameBuf() -- mais close() n'appelle PAS freeFrameBuf()) n'est
//   utilise qu'en mode dessin GIF_DRAW_COOKED ; notre code reste en
//   GIF_DRAW_RAW (jamais setDrawType()/allocFrameBuf() appeles), donc ce
//   pointeur reste toujours NULL -- PAS notre fuite. gif.inl ne contient
//   aucun malloc/calloc (LZW decode sur buffers internes fixes). Nos
//   callbacks SD (GIFOpenFile/GIFReadFile/GIFSeekFile/GIFCloseFile) sont
//   legers, rien d'evident. Piste restante : classe File (SD/FS ESP32) ou
//   pipeline de dessin (GIFDraw()/HUB75), pas encore isole. Ajout d'un
//   nouveau point de mesure dans openGif() juste apres gif.open() reussi
//   (AVANT toute frame dessinee) pour savoir si la perte a deja eu lieu a
//   l'ouverture ou seulement pendant la lecture des frames qui suit.
//   Compilation verifiee OK. PAS ENCORE reteste (log a fournir au prochain
//   boot).
//
// v23 - 2026-07-26 - safe-modify - Investigation heap critique (voir
//   web_config.h v54) : log reel fourni par l'utilisateur montre
//   maxalloc=8692 des l'ouverture de la page web config, PUIS 4596 des le
//   debut du scan lsgifdirs -- MAIS ce log est un boot A FROID
//   (POWERON_RESET), pas une session longue comme suppose precedemment
//   (aucune activite prolongee avant, juste boot -> WiFi -> playlist ->
//   quelques rotations GIF -> ouverture web config). Le heap est donc deja
//   critique tres tot, pas seulement apres usage prolonge. Ajout de 3
//   points de mesure ESP.getMaxAllocHeap()/getFreeHeap() dans setup() pour
//   isoler QUELLE etape fait chuter maxalloc : juste apres le chargement
//   des caches (systemes/games), juste apres showPlaylistInfoScreen(), et
//   juste apres le tout premier openNextGif(). Objectif : comparer ces 3
//   valeurs avec le maxalloc=8692 deja observe a l'ouverture web config
//   pour localiser la source (chargement caches boot / lecture playlist /
//   decodage GIF) avant de tenter un correctif. Aucun changement de
//   comportement, uniquement des logs. Compilation verifiee OK. PAS ENCORE
//   reteste (log a fournir au prochain boot).
//
// v22 - 2026-07-26 - safe-modify - Investigation "MQTT connecting/failed
//   rc=-2 pendant une session web config" (log reel fourni par
//   l'utilisateur). Ajout mineur : msg.reserve(length+1) dans
//   onMqttMessage() avant la concatenation octet-par-octet (optimisation
//   generale, ce handler tournant pour chaque message MQTT recu) --
//   l'utilisateur a ensuite precise que dans le test en cause la Recalbox
//   etait eteinte, donc aucun message MQTT recu (seules des tentatives de
//   connexion echouees) : ce fix ne concerne pas cet evenement precis.
//   Vraie explication trouvee en relisant le log ligne a ligne : la tentative
//   "[MQTT] connecting" survient ~0.6s APRES un "[WEB] DMD resume" (donc
//   g_sdOpInProgress=false, comportement attendu du garde de mqttTask() --
//   pas un bug), puis ~1.4s plus tard un "[WEB] DMD pause: DMD repris"
//   remet g_sdOpInProgress a true : c'est le message de confirmation
//   "Reprendre DMD" qui se re-mirroitait lui-meme vers le DMD via
//   showMsg()/webDmdPause(), deja identifie et corrige cote web_config.h
//   (v47, fonction showMsgLocal() sans mirroir DMD) -- mais ce test reel
//   avait manifestement ete flashe AVANT ce correctif. mqttTask() n'a donc
//   pas de bug distinct : son garde g_sdOpInProgress fonctionne comme prevu,
//   c'est la fenetre reelle (mais tres breve, ~1.4s) entre un vrai resume et
//   son propre re-pause errone qui laissait passer une tentative de
//   connexion. Aucun changement de code necessaire ici au-dela du
//   reserve() ci-dessus -- reflasher avec le firmware incluant web_config.h
//   v47+ et reesayer le meme scenario pour confirmer. Compilation verifiee
//   OK. PAS ENCORE reteste sur materiel reel avec le firmware a jour.
//
// v21 - 2026-07-26 - safe-modify - Demande utilisateur : version affichee au
//   splash boot (RETRO_VERSION, ecran physique du DMD, info=1 uniquement)
//   passee de "Raw565 Ed. v10" a "Raw565 Ed. v11". N'a aucun rapport avec
//   le numero de version safe-modify de ce fichier (historique interne des
//   commits/patches, actuellement v21) -- deux compteurs distincts,
//   confirme volontairement inchange lors d'une precedente session.
//
// v20 - 2026-07-26 - safe-modify - Retire #include <esp_task_wdt.h> (v19) :
//   les esp_task_wdt_reset() ajoutes dans web_config.h echouaient en boucle
//   en test reel ("task not found" -- la tache HTTP n'est pas enregistree
//   aupres du Task Watchdog Timer), sans aucun benefice et avec un vrai
//   cout (log d'erreur repete). Tous retires cote web_config.h (v44),
//   include devenu inutile ici. Compilation verifiee OK.
//
// v19 - 2026-07-26 - safe-modify - Ajout #include <esp_task_wdt.h> : reboot
//   du DMD confirme en test reel a la premiere tentative de copie de
//   fichier (upload web vers un nouveau dossier /gifs). Piste la plus
//   probable : Task Watchdog de loopTask (~5s par defaut) declenche par un
//   premier mkdir()/ecriture SD anormalement lent. Voir web_config.h v40
//   pour les esp_task_wdt_reset() ajoutes dans handleWebConfigCreateFolder()
//   et le mkdir de secours d'UPLOAD_FILE_START. Compilation verifiee OK.
//   PAS ENCORE reteste sur materiel reel.
//
// v18 - 2026-07-26 - safe-modify - Demande utilisateur : serveur telnet de
//   debug (port 23) retire completement -- plus utilise, gagne RAM et CPU.
//   Supprime : bloc de fonctions telnetWrite/telnetWriteln/telnetPrompt/
//   stopTelnetClient/startTelnetServer/stopTelnetServer/printTelnetWifiInfo/
//   handleTelnetCommand/handleTelnetLineSubmit/handleTelnet (~250 lignes,
//   console de commandes debug : help/ip/wifi/wifiinfo/next/count/playlist/
//   random/reboot/heap/mode/mqttlog/syscache/rebuildcache/show/showsys/
//   showgame/exists/ls/default/black/resumesys) ; globals telnetServer/
//   telnetClient/telnetServerStarted/telnetClientActive/telnetLine/
//   telnetLastWasCR ; #define TELNET_PORT ; tous les appels handleTelnet()/
//   startTelnetServer()/stopTelnetServer() (loop(), maintainWiFi(),
//   setupWiFiFromConfig(), et les boucles d'attente MODE_GIF/MODE_PNG/
//   MODE_BLACK). Compilation verifiee OK (62% flash, -17 Ko de flash vs
//   v17). PAS ENCORE reteste sur materiel reel.
//
// v17 - 2026-07-23 - safe-modify - Bug confirme sur test reel du v16 :
//   ecran DMD noir/vide apres connexion MQTT ("page vide sur le DMD").
//   Cause racine trouvee : case MODE_PNG de loop() efface l'ecran et
//   repasse en MODE_BLACK des que currentPngPath est vide (comportement
//   preexistant, ~ligne 3970) -- mon CMD_WAITING_MQTT (v14) mettait
//   currentPngPath="" (copie du pattern openBestMedia(), qui a
//   probablement le meme defaut latent, non touche ici -- hors demande)
//   avant de definir currentMode=MODE_PNG, provoquant un auto-clear QUASI
//   INSTANTANE a la frame suivante : l'image de secours n'etait visible
//   qu'une fraction de frame, invisible en pratique. Fix : currentPngPath
//   mis a DEFAULT_RAW565_PATH (non-vide, jamais relu puisque pngDrawn=true
//   saute la logique de redessin) pour eviter ce garde. Ajout de logs de
//   diagnostic (ensureDefaultRaw565Cached() etait entierement silencieuse
//   sur ses 3 chemins d'echec ; nouveau print de resultat dans
//   CMD_WAITING_MQTT) pour eviter de futurs diagnostics a l'aveugle sur
//   ce chemin. Compilation verifiee OK (62% flash). PAS ENCORE reteste
//   sur materiel reel.
//
// v16 - 2026-07-23 - safe-modify - Bug confirme sur test reel du v15 (log
//   serie) : la fenetre de grace ne s'appliquait toujours pas -- cause
//   racine reelle trouvee : le garde currentMode!=MODE_PLAYLIST (copie de
//   la logique CMD_DEFAULT) empechait CMD_WAITING_MQTT/g_mqttWaitingUntilMs
//   d'etre poses des que la playlist avait deja demarre pendant les 12s de
//   MQTT_START_DELAY_MS -- ce qui est le cas NORMAL (le log montrait des
//   GIFs deja en lecture avant meme "[MQTT] connecting"). Fix : garde
//   retire pour CMD_WAITING_MQTT specifiquement (reste present pour
//   CMD_DEFAULT, comportement inchange). Compilation verifiee OK (62%
//   flash). PAS ENCORE reteste sur materiel reel.
//
// v15 - 2026-07-23 - safe-modify - Bug confirme sur test reel du v14 (log
//   serie) : CMD_WAITING_MQTT n'etait jamais visible -- "[MQTT] connected"
//   est immediatement suivi de "marquee/cmd/default -> 1" puis
//   "marquee/cmd/system -> lastplayed" dans le MEME cycle, car ce sont des
//   messages RETENUS (mosquitto -r) rejoues par le broker des la
//   souscription (pas de nouveaux evenements RB) -- ils ecrasaient
//   pendingCmd avant meme que l'image de secours soit rendue. Fix :
//   nouvelle fenetre de grace g_mqttWaitingUntilMs (MQTT_WAITING_GRACE_MS
//   = 1500ms, posee au moment ou CMD_WAITING_MQTT est emis) -- pendant
//   cette fenetre, onMqttMessage() ignore default/system/game (stop/
//   show_config/wifi_recovery/reboot restent des actions explicites,
//   jamais supprimees). Un vrai message d'evenement RB (le pont marquee
//   republie "system" ~5s apres son propre demarrage, largement apres
//   cette fenetre de 1.5s) n'est jamais bloque. Compilation verifiee OK
//   (62% flash). PAS ENCORE reteste sur materiel reel.
//
// v14 - 2026-07-23 - safe-modify - Demande utilisateur : au moment ou la
//   connexion MQTT a la Recalbox vient d'aboutir, afficher l'image de
//   secours statique (RAM default.raw565, drawDefaultRaw565Cached()) au
//   lieu de relancer directement la playlist en rotation -- le temps que
//   la Recalbox envoie un premier vrai message system/game. Nouveau
//   MqttCommand::CMD_WAITING_MQTT (distinct de CMD_DEFAULT, qui reste
//   utilise tel quel par le pont marquee sur stop/sleep -- relance bien la
//   playlist dans ce cas, comportement inchange). mqttTask() : au succes
//   de mqttClient.connect(), emet CMD_WAITING_MQTT au lieu de CMD_DEFAULT
//   (condition gifCount>0 retiree : l'image de secours ne depend pas du
//   contenu de la playlist). Compilation verifiee OK (62% flash). PAS
//   ENCORE teste sur materiel reel.
//
// v13 - 2026-07-21 - DMD multilingue (demande utilisateur) : nouveau global
//   uiLanguage (fr/en/es) + cle config.ini "language=" lue dans loadConfig().
//   7 helpers de traduction (trOpenBrowserAt/trWifiRecoveryCountdown/
//   trConnectWifiMsg/trOpenUrl/trConfigPageMsg/trJoinWifi/trOpenInBrowser)
//   couvrant les bannieres informatives ecran (CMD_SHOW_CONFIG, decompte +
//   ligne 2 SSID/IP du mode secours WiFi, ecrans "connectez-vous au WiFi"/
//   "page de configuration") -- les libelles techniques courts (WIFI OK,
//   NTP, BT ON/OFF, brightness%, splash boot) restent volontairement non
//   traduits (deja compacts/universels). Alternance SSID/IP du mode secours
//   passee de 2s a 6s (chaines plus longues avec le prefixe demande,
//   laisser le defilement horizontal avancer). Compile OK (arduino-cli via
//   compile.ps1, 1976449 octets/62% flash) -- PAS ENCORE flashe/teste sur
//   le DMD reel au moment de ce commentaire.
//
// v12 - 2026-07-21 - [Session parallele, suite du v11 -- les 3 scripts
//   utilisateur (Config Web DMD, WiFi Recovery DMD, Reboot DMD) sont
//   confirmes fonctionnels sur materiel reel par l'utilisateur apres flash]
//   1) Auto-detection mDNS de l'IP Recalbox : nouvelle fonction
//   autoDetectRecalboxIP() (#include <ESPmDNS.h>, requete MDNS.queryHost
//   ("recalbox")), appelee juste apres une connexion WiFi STA reussie dans
//   setupWiFiFromConfig() -- couvre a la fois le boot normal ET le retour
//   STA apres un mode secours WiFi, sans code specifique dans la page AP
//   (qui n'a pas acces au reseau domestique pendant qu'elle tourne). Ecrit
//   via writeConfigFlag() si recalbox_ip est vide ; n'ecrase jamais une
//   valeur deja renseignee manuellement. Objectif : MQTT disponible sans
//   ressaisie manuelle apres un passage par le mode secours/AP.
//   2) Refonte affichage ecran secours WiFi : ligne 1 = decompte
//   ("Secours WiFi XXXs", mise a jour chaque seconde) au lieu de la ligne 2
//   comme avant ; ligne 2 = alterne SSID ("RecalBox-DMD-Config") et IP
//   ("http://<ip AP>") toutes les 2s -- les deux tiennent seuls sous 128px
//   (pas de defilement horizontal lent a attendre pour lire l'info
//   complete). apRecoveryIP capture via WiFi.softAPIP() a l'entree en mode
//   secours (avec repli "192.168.4.1" si 0.0.0.0).
//   3) Fix cosmetique : "[WEB] Interface config sur http://0.0.0.0" dans
//   web_config.h (startWebServer) -- utilisait WiFi.localIP() (STA uniquement,
//   retourne 0.0.0.0 hors STA) au lieu du meme repli localIP->softAPIP->
//   "192.168.4.1" deja utilise ailleurs dans setup() pour ce cas.
//   Compile OK (arduino-cli, 1971569 octets/62% flash, 102440 octets/31%
//   RAM) -- PAS ENCORE teste sur le DMD reel au moment de ce commentaire.
//
// v11 - 2026-07-21 - [Session parallele -- au-dessus des correctifs "Reprendre
//   DMD sans reboot"/gzip notes dans le bloc v10 ci-dessous, ecrits par une
//   autre session Claude Code le meme jour] Portage cible (pas de copie de
//   fichier complet) depuis _wip_clock_themes/RecalBox_DMD_dev/, pour les 2
//   scripts utilisateur Recalbox installes via l'outil Windows (Mode 9,
//   RecalBoxDMD_tool.py) : ils publiaient/s'abonnaient sur des topics MQTT
//   (marquee/cmd/show_config, marquee/cmd/wifi_recovery, marquee/status/ip)
//   qui n'existaient QUE dans la copie dev, jamais fusionnes -- confirme sur
//   materiel reel (script "Config Web DMD" : mosquitto_pub reussit mais le
//   DMD ignore la commande, aucun effet). Ajouts : enum MqttCommand::
//   CMD_SHOW_CONFIG/CMD_WIFI_RECOVERY, abonnements aux 2 nouveaux topics,
//   publish retenu (retain=true) de marquee/status/ip a chaque connexion MQTT
//   (le script Recalbox le lit via mosquitto_sub -C 1 pour recuperer l'IP
//   sans etre connecte au moment exact du publish), writeConfigFlag()
//   (nouveau helper generique cle=valeur dans config.ini, meme pattern que
//   clearFirstBoot()), flag config.ini force_ap_recovery + g_forceApRecovery,
//   et le sous-systeme complet de secours WiFi (maintainApRecovery(), appele
//   depuis loop()) : CMD_WIFI_RECOVERY redemarre en WIFI_AP PUR (jamais
//   WIFI_AP_STA -- rejete precedemment sur ce materiel, crash heap + debit
//   radio casse, voir memoire projet) avec un compte a rebours de 3 min
//   affiche sur l'ecran DMD avant retour automatique en STA normal.
//   CMD_SHOW_CONFIG reutilise webDmdSetMainMsg()/webDmdPause() (deja
//   existants, section web config) pour afficher l'IP du DMD sur l'ecran LED
//   sans toucher au WiFi ; message ligne 2 elargi a "Ouvrez un navigateur sur
//   http://<IP>" (defile automatiquement, mecanisme deja existant) suite a
//   un retour utilisateur en test reel (l'IP seule manquait de contexte).
//   TESTE SUR MATERIEL REEL (2026-07-21) : CMD_SHOW_CONFIG fonctionnel des
//   le 1er flash. CMD_WIFI_RECOVERY avait un bug reel (absent de la copie
//   dev aussi, jamais teste avant) : le reboot en AP secours fonctionnait
//   (SSID RecalBox-DMD-Config visible, page config accessible/fonctionnelle,
//   confirme par log serie "[WIFI] force_ap_recovery actif -> AP secours
//   pur"), MAIS setup() continuait tout droit dans le chargement/affichage
//   de playlist (showPlaylistInfoScreen()/openNextGif(), qui remettait
//   currentMode=MODE_PLAYLIST) au lieu de sauter cette etape -- l'ecran DMD
//   restait donc en mode playlist normal au lieu d'afficher "Mode secours
//   WiFi"/le compte a rebours. Fix : nouveau garde-fou
//   "if(g_forceApRecovery){goto start_mqtt_task;}" dans setup(), au meme
//   endroit que les gardes existants pour g_firstBoot/playlist vide. Meme
//   fix applique dans _wip_clock_themes/RecalBox_DMD_dev/ (bug identique,
//   jamais teste non plus la-bas). Compile OK (arduino-cli, 1937697
//   octets/61% flash, 99968 octets/30% RAM) -- ce fix precis PAS ENCORE
//   reteste sur le DMD reel au moment de ce commentaire.
//   Ajout demande par l'utilisateur : 3e script "Reboot DMD"
//   (scripts/manual/Reboot DMD.sh, route userscripts/manual) -> nouvelle
//   commande MQTT marquee/cmd/reboot / MqttCommand::CMD_REBOOT, redemarrage
//   simple SANS aucune condition de garde (contrairement aux autres
//   commandes qui s'auto-ignorent si g_sdOpInProgress) -- bouton de secours
//   manuel en cas d'affichage fige. Limite connue et volontairement non
//   contournee : ne fonctionne que si la tache MQTT/loop() du DMD repond
//   encore (un blocage complet -- boucle infinie, tache plantee -- empeche
//   par definition de recevoir/traiter cette commande ; seul un
//   debranchement physique ou le watchdog materiel peuvent recuperer ce
//   cas-la). Compile OK (arduino-cli, 1937893 octets/61% flash, 99968
//   octets/30% RAM) -- PAS ENCORE teste sur le DMD reel.
//
// === Compilation / Flash ===
// Compilation (arduino-cli) :
//   arduino-cli compile --clean --fqbn esp32:esp32:esp32:UploadSpeed=921600,CPUFreq=240,FlashFreq=40,FlashMode=qio,FlashSize=4M,PartitionScheme=huge_app,DebugLevel=none,PSRAM=disabled,LoopCore=1,EventsCore=1,EraseFlash=none --output-dir "compiled" "RecalBox_DMD.ino"
//
// Fusion merged.bin (esptool 5.3.0) :
//   esptool.exe --chip esp32 merge_bin --output "compiled/RecalBox_DMD.ino.merged.bin" --flash-mode keep --flash-freq keep --flash-size 4MB 0x1000 "compiled/RecalBox_DMD.ino.bootloader.bin" 0x8000 "compiled/RecalBox_DMD.ino.partitions.bin" 0xe000 "<ESP32_PATH>/tools/partitions/boot_app0.bin" 0x10000 "compiled/RecalBox_DMD.ino.bin"
//
// Flash merged.bin (carte vierge / premier flash) :
//   esptool.exe --chip esp32 --port COM4 --baud 921600 --before default-reset --after hard-reset write_flash -z --flash-mode keep --flash-freq keep --flash-size keep 0x0 "compiled/RecalBox_DMD.ino.merged.bin"
//
// Flash app seul (dev iteratif, preserve NVS/WiFi) :
//   esptool.exe --chip esp32 --port COM4 --baud 921600 --before default-reset --after hard-reset write_flash -z --flash-mode keep --flash-freq keep --flash-size keep 0x10000 "compiled/RecalBox_DMD.ino.bin"
//
//
// v10 - 2026-07-14 - Integration horloge 10 themes (etait 9): nouveau theme "Level 1-1" (scrolling
//   complet du niveau 1-1 sans personnage ni parallaxe, jusqu'au drapeau du chateau, boucle
//   seamless). Super Mario repris de zero (personnage de profil, decor parallaxe 3 vitesses,
//   vrais tuyaux, Goomba au sol). Pac-Man: dots geres par etat individuel par pastille
//   (dotEaten[60]) au lieu d'un span a 2 index - elimine le bloc de dots qui apparaissait
//   d'un coup au retour du mode panic; ordre des fantomes clampe (jamais devant en poursuite,
//   jamais derriere en panic). Space Invaders repris (reference Deluxe Space Invaders 1979).
//   Tetris: horloge recentree dans son cadre. Theme Neon: couleur personnalisable unique
//   (CLOCK_COLOR, remplace les 2 couleurs fixes CLOCK_NEON_COLOR1/CLOCK_NEON_COLOR2) ->
//   clockNeonColor1/2 (uint32_t) remplaces par clockNeonCustomColor (bool) + clockNeonR/G/B
//   (uint8_t). drawRetroClockTheme() recoit desormais millis()-themeStartMs (temps depuis le
//   debut d'affichage DU theme, pas l'uptime global) pour permettre une sequence d'ouverture
//   jouee une seule fois par affichage. Travail prepare et verifie dans _wip_clock_themes/
//   avant fusion (voir clock_themes.h et web_config.h, memes dates).
//   Note: cette fusion (basee sur un snapshot du fichier anterieur a la session v9-boot-
//   silencieux) a ecrase 2 fixes: RETRO_VERSION reste a "v9" (corrige -> v10 ici), et le
//   showSplashScreen()/bloc setup() remettaient un clearScreen() qui effacait le titre avant
//   le sablier (re-corrige: titre persistant, sablier par-dessus, cf bootHourglassTick()).
//   Note (2026-07-21) : webDmdResume() ne fait plus ESP.restart() -- "Reprendre DMD" quitte
//   desormais le mode config sans reboot (g_sdOpInProgress=false + resumePlaylist(), meme
//   mecanisme que la commande MQTT CMD_DEFAULT). Cote page web (web_config.h, meme date) :
//   confirmation ajoutee sur "Reprendre DMD" et "Redemarrer" quand des reglages ont ete
//   modifies sans etre sauvegardes. Fusionne depuis _wip_clock_themes/RecalBox_DMD_dev/ et
//   valide en conditions reelles (sauvegarde + reprise d'activite MQTT confirmees par
//   l'utilisateur). Applique en patch cible (pas de copie de fichier complet) pour ne pas
//   ecraser le travail en cours non fusionne sur ce fichier (WiFi 3-tentatives/IP statique/
//   theme horloge) -- cf diff non commite au moment de cette fusion.
// v9 - 2026-07-13 - Boot silencieux (info=0) revu: masque brightness/wifi/ntp (initNTP() gate
//   showInfo), ne montre que le splash (titre) + sablier anime coin haut-droit
//   (bootHourglassTick(), tick pendant l'attente WiFi et NTP). Web config: dropdown
//   fuseau horaire (pays + UTC-5..+5) remplace le champ texte POSIX, nouvelle case
//   "Demarrage silencieux" (inverse de info=) dans la section Affichage.
// v8 - 2026-07-11 - Fix crash/reboot loop apres flash du merged.bin: ajout nvs_flash_init()
//   (+ erase de secours) en tout debut de setup(). Cause: le merge esptool comble le trou
//   NVS (0x9000-0xE000, entre partitions.bin et boot_app0.bin) avec du 0xFF brut ecrase a
//   chaque flash. Sans init explicite, esp_wifi echoue a se connecter puis abort() dans
//   lock_init_generic (heap bas) lors du fallback WiFi.mode(WIFI_AP). FlashFreq 80->40
//   (fixait un 1er crash au boot, invalid segment length). --clean ajoute a arduino-cli.
//   Suite: 2e crash decouvert apres le fix NVS (ESP_ERR_NO_MEM dans esp_timer_create,
//   pendant wifi_sta_connect_internal/ppTask) -> setupBluetoothFromConfig() (qui libere
//   ~60 Ko via esp_bt_mem_release si BT desactive) appelee AVANT setupWiFiFromConfig()
//   au lieu d'apres, pour liberer ce heap avant que le WiFi en ait besoin.
// v7 - 2026-07-01 - Integration retro_clock: 9 themes pixel-art (Mario, Tetris, Pac-Man, Invaders, Pong, Neon, Matrix, Fire, Rainbow). CLOCK_STYLE -> CLOCK_THEME. Suppression anciens drawDigit*.
// v6 - 2026-06-29 - Ajout horloge multi-style + brightness configurable
// v5 - 2026-06-29 - Correction freeze playlist: skipRawPack dans openGif()
// v4 — 2026-06-26 — Correction flag B: verifie currentPngPath AVANT d'appeler openDG(), sinon a chaque loop() le firmware tente d'ouvrir le pack manquant et clignote. Flag 'g' aussi corrige (meme probleme).
// v3 — 2026-06-24 — Ajout sous-dossiers alphabetiques A..Z/# pour resoudre ralentissement FAT32 sur 800+ fichiers (flag L). alphaSubdirPath() insere un sous-dossier dans le chemin. drawRaw565() et openGif() tentent le sous-dossier en priorite avec fallback plat.
// v2 — 2026-06-11 — safe-modify — Optimisations affichage raw565/raw565pack
// v1 — 2026-06-10 — Creation initiale
// ============================================



#ifndef BitOrder
typedef uint8_t BitOrder; // Workaround: Adafruit_BusIO attend BitOrder (AVR) mais ESP32 le n'a pas
#endif

#include <ESP32-HUB75-MatrixPanel-I2S-DMA.h>
// v114 -- police compacte TomThumb (3x5px, fournie par Adafruit_GFX_Library,
// deja presente dans ce projet) -- demande utilisateur explicite : "reduire
// la taille des caracteres du contenu de descriptions pour afficher plus de
// texte par ligne". Utilisee UNIQUEMENT pour l'ecran DESCRIPTION (voir
// drawScoreScreen()) -- ~4px/caractere au lieu de 6px avec la police
// classique, soit ~30 caracteres/ligne au lieu de ~21.
// v117 -- Org_01 essayee a la place (retour utilisateur "TomThumb un peu
// dure a lire") -- v118 -- Org_01 RETIRE (retour utilisateur : son
// caractere espace est trop large, rompt avec le style general des autres
// ecrans) -- retour DEFINITIF a TomThumb, avec espacement inter-caractere
// manuel + rendu MAJUSCULES pour ameliorer sa lisibilite (voir
// gfxCharAdvance()/drawScoreScreen() plus bas).
#include <Fonts/TomThumb.h>
#include <AnimatedGIF.h>
#include <SD.h>
#include <SPI.h>
#include <WiFi.h>
#include <WiFiUdp.h> // v1 (piste UDP, voir TRANSPORT_PLAN_UDP.md) -- prototype minimal, cmd=score uniquement
// v192 -- chasse au bug du gel de reception UDP (voir DECISIONS.md) :
// mesure sur 2h reelle (2026-09-11 soir, simulation d'activite continue) ->
// 110 episodes, moyenne 37s, 56.7% du temps total en coupure -- bien plus
// frequent/severe que suppose jusqu'ici. Etape 0 du plan de chasse :
// verifier DEFINITIVEMENT si le power-save WiFi (WIFI_PS_MIN_MODEM, deja
// suspecte depuis v131, jamais confirmable via l'API Arduino seule) est
// reellement actif au moment des coupures. esp_wifi_get_ps()/set_ps() sont
// des API ESP-IDF de bas niveau, deja liees dans le core arduino-esp32
// (WiFi.h les utilise en interne) -- accessibles directement depuis un
// sketch sans changement de core.
#include "esp_wifi.h"
#include <ESPmDNS.h>
#include <PubSubClient.h>
// v244 : BluetoothSerial / esp_bt retires (OTA : le firmware doit tenir dans un emplacement de 1,875 Mo ; le Bluetooth classique pesait 662 Ko et ne servait qu'a annoncer un nom)
#include "esp_heap_caps.h"
#include "pngle.h"
#include <time.h>
#include "hal/brownout_ll.h"
#include "esp_system.h" // v76 -- esp_reset_reason(), diagnostic crash/brownout au boot
#include "esp_log.h" // v99 -- esp_log_level_set(), voir setup() pour le detail complet
#include "nvs_flash.h"
#include "ff.h" // Partie C (plan cache_master_gifs) -- f_getlabel()/f_setlabel(), renommage etiquette volume SD au boot
#include "mini_inflate.h"         // v217 -- inflateur zlib minimal (mode Pinball sans reboot)
#include "clock_themes.h"
#include "widget_bg_data.h"   // v326 -- fonds d'image des widgets embarques (ecrits sur la SD si absents)
#define CLOCK_THEME_TOTAL (RETRO_THEME_COUNT + 5)   // v292 -- 10 themes generes + 4 themes d'horloge ambiants (voir decoClockAmbient())
#include <lwip/sockets.h> // v139 -- select()/send() bas niveau pour mqttSubscribeFast()
#include <errno.h> // v139 -- EAGAIN/EWOULDBLOCK

// Declarations anticipees: web_config.h (inclus juste apres) utilise ces
// symboles avant leur definition/textuelle plus bas dans ce .ino -- l'auto-
// prototypage Arduino ne couvre pas les macros, et pas de facon fiable les
// fonctions referencees depuis un header inclus avant leur definition.
#define MQTT_PORT 1883
bool parseIP(const String &s, IPAddress &ip);
bool applyStaticIP();
void writeConfigFlag(const String &key, const String &value);
void writeConfigFlags(const String keys[], const String values[], int count);

// Generation de playlist -- machine a etats a pas bornes (playlistGenStep(),
// definie dans web_config.h), appelee depuis loop() a chaque iteration
// (2026-08-10, RETOUR a cette architecture -- voir changelog v67 complet en
// tete de fichier). ANCIENNEMENT une tache FreeRTOS dediee (playlistGenTask(),
// introduite le 2026-07-30, "v95" de l'historique projet) protegee par 2
// mutex (sdAccessMutex partage avec gifPlayFrameCompat()/openNextGif(),
// plGenStatusMutex pour ce statut) -- cette tache (et sdAccessMutex, pris a
// CHAQUE frame affichee meme hors generation) a ete identifiee par
// bissection sur materiel reel comme le point de bascule d'un deadlock
// mqttTask/LWIP touchant le fonctionnement NORMAL (MQTT + affichage GIF
// continu, mecanisme exact non elucide malgre investigation poussee -- voir
// memoire projet). playlistGenStep() tourne desormais exclusivement dans
// loop(), meme contexte d'execution que gifPlayFrameCompat()/openNextGif()/
// les handlers HTTP -- plus aucun acces SD concurrent entre 2 threads,
// aucun mutex necessaire. Priorite utilisateur explicite : fiabilite
// MQTT/affichage (coeur du projet) avant confort de generation de playlist
// (bonus, potentiellement un peu moins fluide pendant une generation active
// -- compromis assume).
struct PlaylistGenStatus
{
  bool   active = false;
  bool   done = false;
  String curDirName;
  int    dirIdx = 0;
  int    totalDirs = 0;
  int    totalGifs = 0;
  int    curDirGifs = 0;
  String resultMsg;
  bool   stopRequested = false;
};
PlaylistGenStatus g_plGenStatus;

// Phase 1 integration vpinball/libdmdutil (voir DECISIONS.md "Nouveau
// chantier -- integration vpinball", worktree dev/vpinball-integration).
// Definis ICI (avant #include "web_config.h", pas pres de PANEL_RES_X/
// PANEL_CHAIN plus bas dans ce fichier) car le handler /handshake vit dans
// web_config.h, inclus AVANT ce point -- meme contrainte deja documentee
// pour featVpinballDmd/wifiSSID (voir bloc extern en tete de web_config.h).
// 128x32 = valeur reelle de PANEL_RES_X(64)*PANEL_CHAIN(2) / PANEL_RES_Y(32)
// sur notre materiel (a garder synchronise si la config panneau change un
// jour). 3333 = port de repli par defaut de libzedmd lui-meme
// (ZeDMDWiFi.cpp) -- coherent avec l'ecosysteme existant, mais la valeur
// exacte importe peu : le port REELLEMENT utilise par le client est celui
// annonce dans la reponse /handshake (champ 5), pas une convention fixe.
#define VPINBALL_DMD_TOTAL_WIDTH  128
#define VPINBALL_DMD_TOTAL_HEIGHT 32
#define VPINBALL_DMD_UDP_PORT     3333

#include "web_config.h"

// --------------------------------------------------
// Cache des _defaults par systeme
// --------------------------------------------------
// v216 -- 300 -> 160 : mesure reelle (sonde CMD_MEM_PROBE, DMD2) -- 68
// systemes seulement, ce tableau + ses 2 voisins + gamesIdx reservaient ~24 Ko
// de heap en permanence. 160 reste > 2x la collection la plus fournie
// observee ; les lecteurs bornent deja sur SYS_CACHE_MAX (troncature).
// ================= PLAFOND DU NOMBRE DE SYSTEMES (UN SEUL REGLAGE) =================
// Historique : 300 (v <= 215) -> 160 (v216) -> 100 (v330, demande utilisateur : gagner du heap ; la collection de reference compte 68-69 systemes).
// POUR REMONTER LA VALEUR : changer uniquement RB_MAX_SYSTEMS ci-dessous (SYS_CACHE_MAX et GAMES_IDX_MAX en derivent). Cout memoire : ~70 octets par systeme en heap
// (cles 32 + 2 drapeaux + index jeux 36), soit ~4,2 Ko de gagnes entre 160 et 100. Symptomes d'un plafond TROP BAS (une collection de plus de RB_MAX_SYSTEMS systemes) :
//   - journal « [GCACHE] index jeux rejete : N systemes (max RB_MAX_SYSTEMS) » au demarrage : plus d'index des jeux (repli sur le chemin sans index, plus lent) ;
//   - journal « [SYSMAX] ATTENTION : cache _defaults tronque » : les systemes au-dela du plafond n'ont plus leur image par defaut / leurs drapeaux « lent ».
// Le plafond actif et le nombre de systemes reellement charges sont ecrits au demarrage : « [SYSMAX] plafond=... systemes en cache=... ».
// DOC : DECISIONS.md (entree « plafond systemes »).
#define RB_MAX_SYSTEMS 100
#define SYS_CACHE_MAX RB_MAX_SYSTEMS
static char (*sysCacheKeys)[32] = nullptr; // SYS_CACHE_MAX x 32 (heap)
static char *sysCacheVals = nullptr;       // SYS_CACHE_MAX (heap)
static char *sysCacheSlowVals = nullptr;   // SYS_CACHE_MAX (heap)
static int  sysCacheCount = 0;
// v43 -- chargement paresseux (demande explicite utilisateur, 2026-08-03) :
// sur un boot "reboot cible mode config" (g_skipPlaylistForConfig), ce
// cache est deliberement saute au demarrage (voir setup()) car inutile
// pendant la copie -- mais si l'utilisateur clique "Reprendre DMD" ensuite
// et que MQTT se reconnecte reellement, sysDefaultType()/sysDefaultSlowFlag()
// ont quand meme besoin d'un cache valide pour les icones systeme/jeu.
// sysCacheLoadAttempted distingue "jamais tente" (charger a la demande, une
// seule fois) de "deja tente, cache vide car fichier absent" (ne pas
// retenter a chaque appel -- couteux, appele tres frequemment). Sur un boot
// normal, mis a true juste apres le chargement eager habituel dans setup().
static bool sysCacheLoadAttempted = false;

static void ensureSysDefaultCacheLoaded()
{
  if (sysCacheLoadAttempted) return;
  sysCacheLoadAttempted = true;
  // Uniquement loadSysDefaultCache() (lecture rapide du .dat existant) --
  // JAMAIS buildSysDefaultCache() ici (scan recursif complet, potentiellement
  // long) : ce chemin peut etre atteint en plein traitement d'un evenement
  // MQTT temps reel, un scan long y serait inapproprie. Le .dat existe deja
  // forcement si ce boot fait suite a un boot normal anterieur (seul cas
  // realiste pour atteindre ce chemin).
  if (loadSysDefaultCache())
    Serial.println("[CACHE] charge a la demande (post-copie): " + String(sysCacheCount) + " systemes");
  else
    Serial.println("[CACHE] charge a la demande: /systems_cache.dat absent");
}

char sysDefaultType(const String &sysName)
{
  ensureSysDefaultCacheLoaded();
  for (int i = 0; i < sysCacheCount; i++)
    if (sysName == sysCacheKeys[i]) return sysCacheVals[i];
  return '?';
}

char sysDefaultSlowFlag(const String &sysName)
{
  ensureSysDefaultCacheLoaded();
  for (int i = 0; i < sysCacheCount; i++)
    if (sysName == sysCacheKeys[i]) return sysCacheSlowVals[i];
  return 'N';
}

// Flag "lent" (L) par sous-dossier alphabetique (bucket), voir plan
// "flag L par bucket alphabetique" (chantier "bucket", portage depuis le
// worktree dev-slow-flag-per-bucket, v37/v29) -- complement de
// sysCacheSlowVals (flag agrege par systeme, inchange, conserve comme
// repli). Chaque caractere vaut 'L'/'N' (donnee reelle) ou '?' (pas de
// donnee pour ce bucket -- ancien systems_cache.dat a 3 champs, ou 4e
// champ absent/invalide pour cette ligne -- repli automatique sur
// sysCacheSlowVals[i] dans sysBucketSlowFlag()). Ordre des colonnes =
// BUCKET_LETTERS.
#define BUCKET_COUNT 27
// v137 -- plafond DEDIE, plus petit que SYS_CACHE_MAX (voir changelog
// v137 ci-dessus) : sysCachePerLetterVals ne sert que le detail optionnel
// par bucket, avec repli deja existant sur le flag agrege par systeme
// pour tout indice i >= BUCKET_CACHE_MAX. 96 reste tres large pour le
// nombre reel de systemes RecalBox.
#define BUCKET_CACHE_MAX 96
static_assert(BUCKET_CACHE_MAX <= RB_MAX_SYSTEMS, "BUCKET_CACHE_MAX doit rester <= RB_MAX_SYSTEMS");
static const char BUCKET_LETTERS[] = "#ABCDEFGHIJKLMNOPQRSTUVWXYZ"; // doit rester synchro avec LETTERS (RecalBoxDMD_tool.py)
static char (*sysCachePerLetterVals)[BUCKET_COUNT] = nullptr; // BUCKET_CACHE_MAX x 27 (heap)

// 1ere lettre du nom de fichier (avec ou sans extension, seul le 1er
// caractere compte), majuscule, '#' si non-alpha/vide -- factorise la
// regle deja presente dans alphaSubdirPath() (voir plus bas), reutilisee
// ici pour deriver le bucket d'un jeu/fichier au moment de decider
// isSlow. Meme regle que _bucket_letter_for_stem() cote outil PC.
static char bucketLetterForFilename(const String &fname)
{
  if (fname.length() == 0) return '#';
  char first = (char)toupper((unsigned char)fname.charAt(0));
  return isAlpha(first) ? first : '#';
}

// Flag "lent" par bucket, avec repli sur le flag systeme agrege
// (sysCacheSlowVals) si la donnee par bucket est absente (ancien cache,
// 4e champ manquant/invalide) ou si le systeme est inconnu au niveau
// bucket. sysDefaultSlowFlag() reste utilisee telle quelle ailleurs
// (choix du visuel du masque, qui reste par systeme).
char sysBucketSlowFlag(const String &sysName, char bucketLetter)
{
  ensureSysDefaultCacheLoaded();
  bucketLetter = (char)toupper((unsigned char)bucketLetter);
  for (int i = 0; i < sysCacheCount; i++)
  {
    if (sysName == sysCacheKeys[i])
    {
      // v137 -- borne sur BUCKET_CACHE_MAX (< SYS_CACHE_MAX desormais) :
      // un systeme dont l'indice depasse ce plafond dedie n'a jamais eu de
      // donnee par bucket ecrite pour lui (voir loadSysDefaultCache()) --
      // repli normal et attendu sur le flag agrege, pas une erreur.
      if (sysCachePerLetterVals && i < BUCKET_CACHE_MAX)
      {
        const char *p = strchr(BUCKET_LETTERS, bucketLetter);
        if (p)
        {
          int idx = (int)(p - BUCKET_LETTERS);
          char c = sysCachePerLetterVals[i][idx];
          if (c == 'L' || c == 'N') return c; // donnee par bucket disponible
        }
      }
      return sysCacheSlowVals[i]; // repli: flag systeme agrege
    }
  }
  return 'N'; // systeme totalement inconnu
}

#define SYS_CACHE_FILE "/systems_cache.dat"

bool loadSysDefaultCache()
{
  File f = SD.open(SYS_CACHE_FILE, FILE_READ);
  if (!f) return false;
  sysCacheCount = 0;
  while (f.available() && sysCacheCount < SYS_CACHE_MAX)
  {
    String line = f.readStringUntil('\n'); line.trim();
    if (line.length() < 3) continue;
    char val = line.charAt(0);
    if (val != 'g' && val != 'p' && val != 'B') continue;

    // Format attendu:
    //   <val> <sysName> <slowFlag> <bucketFlags27>
    // Avec compatibilitÃ© (chantier "bucket", 4e champ optionnel) :
    //   <val> <sysName> <slowFlag>   (pas de donnee par bucket -- ancien
    //                                 fichier ou firmware/outil PC non a jour)
    //   <val> <sysName>              (slowFlag implicitement 'N')
    String rest = line.substring(2);
    rest.trim();

    int sp2 = rest.indexOf(' ');
    String sysName = (sp2 >= 0) ? rest.substring(0, sp2) : rest;

    char slow = 'N';
    String bucketStr = ""; // vide => pas de donnee par bucket (ancien format 3 champs)
    if (sp2 >= 0)
    {
      String flag = rest.substring(sp2 + 1);
      flag.trim();
      if (flag.length() > 0)
      {
        slow = flag.charAt(0);
        int sp3 = flag.indexOf(' ');
        if (sp3 >= 0)
        {
          bucketStr = flag.substring(sp3 + 1);
          bucketStr.trim();
        }
      }
    }

    strncpy(sysCacheKeys[sysCacheCount], sysName.c_str(), 31);
    sysCacheKeys[sysCacheCount][31] = '\0';
    sysCacheVals[sysCacheCount] = val;
    sysCacheSlowVals[sysCacheCount] = slow;

    // Sentinel '?' par defaut : "pas de donnee pour ce bucket" -> repli
    // sur sysCacheSlowVals[i] dans sysBucketSlowFlag(). Validation
    // STRICTE de la longueur (27) avant utilisation, ET par caractere
    // (un octet isole invalide/corrompu ne casse que ce bucket-la, pas
    // toute la ligne) -- robuste a un 4e champ absent (ancien firmware/
    // ancien fichier), tronque ou corrompu.
    // v137 -- meme borne BUCKET_CACHE_MAX qu'a la lecture (sysBucketSlowFlag).
    if (sysCachePerLetterVals && sysCacheCount < BUCKET_CACHE_MAX)
    {
      memset(sysCachePerLetterVals[sysCacheCount], '?', BUCKET_COUNT);
      if (bucketStr.length() == BUCKET_COUNT)
      {
        for (int k = 0; k < BUCKET_COUNT; k++)
        {
          char c = bucketStr.charAt(k);
          if (c == 'l') c = 'L';
          if (c == 'n') c = 'N';
          if (c == 'L' || c == 'N') sysCachePerLetterVals[sysCacheCount][k] = c;
        }
      }
    }

    sysCacheCount++;
  }
  if (sysCacheCount >= SYS_CACHE_MAX && f.available()) Serial.println("[SYSMAX] ATTENTION : cache _defaults tronque a " + String(SYS_CACHE_MAX) + " systemes (RB_MAX_SYSTEMS) -- remonter cette valeur dans RecalBox_DMD.ino");
  f.close();
  Serial.println("[CACHE] charge: " + String(sysCacheCount) + " systemes");
  return sysCacheCount > 0;
}

void saveSysDefaultCache()
{
  SD.remove(SYS_CACHE_FILE);
  File f = SD.open(SYS_CACHE_FILE, FILE_WRITE);
  if (!f) return;
  for (int i = 0; i < sysCacheCount; i++)
  {
    f.print(sysCacheVals[i]); f.print(' ');
    f.print(sysCacheKeys[i]); f.print(' ');
    f.println(sysCacheSlowVals[i]);
  }
  f.close();
  Serial.println("[CACHE] sauvegarde: " + String(sysCacheCount) + " systemes");
}

static void countPngGifOverRec(const String &dirPath, int limit,
                                int &pngCount, int &gifCount,
                                bool &pngOver, bool &gifOver)
{
  if (pngOver && gifOver) return;

  File dir = SD.open(dirPath.c_str());
  if (!dir) return;
  if (!dir.isDirectory()) { dir.close(); return; }

  File entry = dir.openNextFile();
  while (entry)
  {
    if (pngOver && gifOver) { entry.close(); break; }

    String entryName = String(entry.name());
    if (entry.isDirectory())
    {
      String subPath = dirPath + "/" + entryName;
      entry.close();
      countPngGifOverRec(subPath, limit, pngCount, gifCount, pngOver, gifOver);
    }
    else
    {
      if (entryName.endsWith(".raw565"))
      {
        pngCount++;
        if (pngCount > limit) pngOver = true;
      }
      else if (entryName.endsWith(".raw565pack"))
      {
        gifCount++;
        if (gifCount > limit) gifOver = true;
      }
      entry.close();
    }

    entry = dir.openNextFile();
  }
  dir.close();
}

void buildSysDefaultCache()
{
  sysCacheCount = 0;
  File root = SD.open("/systems");
  if (!root) return;
  File entry = root.openNextFile();
  while (entry && sysCacheCount < SYS_CACHE_MAX)
  {
    if (entry.isDirectory())
    {
      String fullName = String(entry.name());
      int slash = fullName.lastIndexOf('/');
      String sysName = (slash >= 0) ? fullName.substring(slash + 1) : fullName;
      if (sysName == "_defaults") { entry.close(); entry = root.openNextFile(); continue; }
      String base = "/systems/_defaults/" + sysName;
      char val = '?';

      bool hasPack = SD.exists((base + ".raw565pack").c_str()) && SD.exists((base + ".meta").c_str());
      bool hasRaw  = SD.exists((base + ".raw565").c_str());

      // RÃ¨gle:
      // - uniquement .raw565 => 'p'
      // - uniquement .raw565pack + .meta => 'g'
      // - les deux => 'B'
      if (hasPack && hasRaw) val = 'B';
      else if (hasPack)      val = 'g';
      else if (hasRaw)       val = 'p';
      strncpy(sysCacheKeys[sysCacheCount], sysName.c_str(), 31);
      sysCacheKeys[sysCacheCount][31] = '\0';
      sysCacheVals[sysCacheCount] = val;

      int pngCount = 0;
      int gifCount = 0;
      bool pngOver = false;
      bool gifOver = false;

      // Seuil 5000 (v70) -- aligne sur build_systems_cache() cote outil PC
      // (RecalBoxDMD_tool.py v33), qui fait foi en usage normal. Ce repli
      // n'est emprunte que si /systems_cache.dat est absent de la SD.
      countPngGifOverRec("/systems/" + sysName, 5000, pngCount, gifCount, pngOver, gifOver);
      sysCacheSlowVals[sysCacheCount] = (pngOver || gifOver) ? 'L' : 'N';
      // Chantier "bucket" : ce repli (scan recursif, pas de decoupage par
      // bucket -- decision actee, voir sysBucketSlowFlag()) ne calcule
      // aucune donnee par bucket. BUG EVITE (trouve en portant le chantier
      // bucket) : sans ce memset, sysCachePerLetterVals[sysCacheCount]
      // resterait de la memoire heap NON INITIALISEE (malloc, pas calloc)
      // pour cette entree -- sysBucketSlowFlag() pourrait alors lire un
      // octet parasite egal par hasard a 'L'/'N' et retourner une valeur
      // bucket bidon au lieu de retomber correctement sur le flag systeme
      // agrege ci-dessus. Sentinel '?' explicite = meme comportement que
      // loadSysDefaultCache() sur une ligne a 3 champs (repli garanti).
      // v137 -- meme borne BUCKET_CACHE_MAX que loadSysDefaultCache()/sysBucketSlowFlag().
      if (sysCachePerLetterVals && sysCacheCount < BUCKET_CACHE_MAX) memset(sysCachePerLetterVals[sysCacheCount], '?', BUCKET_COUNT);
      sysCacheCount++;
    }
    entry.close();
    entry = root.openNextFile();
  }
  root.close();
  Serial.println("[CACHE] " + String(sysCacheCount) + " systemes indexes");
  saveSysDefaultCache();
}

// --------------------------------------------------
// Cache des jeux â€” index bigramme 703 entrees
//
// Index 0       = '#'  (chiffres, tirets, etc.)
// Index 1       = 'A'  (jeux "a" + car. non-lettre)
// Index 2..27   = 'AA'..'AZ'
// Index 28      = 'B'
// ...
// Index 676     = 'Z'
// Index 677..702= 'ZA'..'ZZ'
// Total = 703 entrees (0..702)
//
// bigramTable est alloue dynamiquement en heap
// et libere avant drawPng pour liberer la RAM a pngle
// --------------------------------------------------
// v216 -- 300 -> 160, meme raison que SYS_CACHE_MAX (36 o/entree : ~5 Ko
// liberes en fonctionnement normal). Un games_cache.bin au-dela est rejete
// en bloc par loadGamesIndex() (repli sur le chemin sans index, deja gere).
#define GAMES_IDX_MAX RB_MAX_SYSTEMS   // v330 : voir RB_MAX_SYSTEMS (plafond unique)
#define NB_IDX        703   // 1 + 26*27

struct GamesSysIdx { char sysName[32]; uint32_t offset; };
static GamesSysIdx *gamesIdx = nullptr; // GAMES_IDX_MAX en heap
static int         gamesIdxCount  = 0;
static String      gamesCacheFile = "/games_cache.bin";

// Table bigramme â€” allouee dynamiquement, liberee avant affichage
static uint32_t *bigramTable      = nullptr; // NB_IDX x 4 bytes en heap
static String    bigramTableSys   = "";
static bool      bigramTableLoaded = false;

// Buffer tranche bigramme courante
static uint8_t  *bigramBuf          = nullptr;
static size_t    bigramBufSize      = 0;
static String    bigramBufKey       = "";
static uint32_t  bigramBufAbsOffset = 0;

void freeBigramBuffer()
{
  if (bigramBuf) { free(bigramBuf); bigramBuf = nullptr; }
  bigramBufSize = 0; bigramBufKey = ""; bigramBufAbsOffset = 0;
}

void freeBigramAll()
{
  freeBigramBuffer();
  if (bigramTable) { free(bigramTable); bigramTable = nullptr; }
  bigramTableSys    = "";
  bigramTableLoaded = false;
}

// Calcule l'index bigramme (0..702)
static int bigramIndex(const String &name)
{
  if (name.length() == 0) return 0;
  char c1 = (char)toupper((unsigned char)name.charAt(0));
  if (!isAlpha(c1)) return 0;
  int i1   = c1 - 'A';
  int base = 1 + i1 * 27;
  if (name.length() < 2) return base;
  char c2 = (char)toupper((unsigned char)name.charAt(1));
  if (!isAlpha(c2)) return base;
  return base + (c2 - 'A') + 1;
}

// Label lisible (ex: 343 -> "MR", 1 -> "A", 0 -> "#")
static String bigramLabel(int bi)
{
  if (bi == 0) return "#";
  int idx = bi - 1;
  int i1  = idx / 27;
  int i2  = idx % 27;
  char c1 = 'A' + i1;
  if (i2 == 0) return String(c1);
  return String(c1) + String((char)('A' + i2 - 1));
}

bool loadGamesIndex()
{
  File f = SD.open(gamesCacheFile.c_str(), FILE_READ);
  if (!f) return false;
  uint32_t nb = 0;
  f.read((uint8_t*)&nb, 4);
  if (nb == 0 || nb > (uint32_t)GAMES_IDX_MAX)
  {
    Serial.println("[GCACHE] index jeux rejete : " + String(nb) + " systemes (max " + String(GAMES_IDX_MAX) + ")");
    f.close();
    return false;
  }
  gamesIdxCount = 0;
  for (uint32_t i = 0; i < nb && gamesIdxCount < GAMES_IDX_MAX; i++)
  {
    f.read((uint8_t*)gamesIdx[gamesIdxCount].sysName, 32);
    f.read((uint8_t*)&gamesIdx[gamesIdxCount].offset, 4);
    gamesIdxCount++;
  }
  f.close();
  Serial.println("[GCACHE] " + String(gamesIdxCount) + " systemes ("
                 + gamesCacheFile + ")");
  return gamesIdxCount > 0;
}

// v43 -- chargement paresseux (meme principe et meme justification que
// ensureSysDefaultCacheLoaded() ci-dessus) : sur un boot "reboot cible mode
// config", ce cache est saute au demarrage -- rechargement automatique, une
// seule fois, au premier vrai besoin (findInGamesCache(), typiquement un
// evenement MQTT CMD_GAME apres "Reprendre DMD"). Sur un boot normal, mis a
// true juste apres le chargement eager habituel dans setup().
static bool gamesCacheLoadAttempted = false;

static void ensureGamesIndexLoaded()
{
  if (gamesCacheLoadAttempted) return;
  gamesCacheLoadAttempted = true;
  if (!loadGamesIndex())
    Serial.println("[GCACHE] charge a la demande: " + gamesCacheFile + " absent");
  else
    Serial.println("[GCACHE] charge a la demande (post-copie): " + String(gamesIdxCount) + " systemes");
}

// Garde-fou heap bas avant ouverture fichier dans le chemin lent CMD_GAME
// (raw565pack/.gif/.png/.raw565 sur /systems/..., + loadBigramTable() ci-
// dessous depuis v81) -- 2026-08-09, voir v60/v61/v62. v60 utilisait 8500
// (marge vs buffer de frame raw565(pack), 8192 octets) -- MAUVAIS calibrage
// confirme en test reel (log utilisateur) : le plancher NORMAL de
// ESP.getMaxAllocHeap() en fonctionnement sain tourne en continu autour de
// 4596-5876 (du au setvbuf(4096) de SD.open()), donc maxalloc<8500 etait
// vrai quasi en permanence -- le garde-fou interceptait SYSTEMATIQUEMENT,
// empechant tout raw565pack de se charger. Seuil abaisse a 3000 (sous ce
// plancher normal) en v61. Centralisee ici (avant drawRaw565() en v62, puis
// avant loadBigramTable() en v81 -- deplacee plus haut dans le fichier pour
// rester utilisable par les deux) pour que chaque site puisse l'utiliser
// directement sans dupliquer la verification.
const unsigned long CMD_GAME_MIN_HEAP_FOR_FILE_OPEN = 3000;

// Charge la table bigramme du systeme en heap (une seule lecture SD)
// v81 (2026-08-17) -- CRASH REEL confirme sur materiel (abort() decode via
// addr2line, hash ELF verifie identique au binaire plante, pendant le test
// du chunk 3) : SD.open()->fs::FS::open()->make_shared<VFSFileImpl>->
// operator new echoue quand le heap contigu est trop bas (observe a
// maxalloc=4596, le meme plateau deja documente ailleurs dans ce fichier
// pour getNextGifRandom()/drawRaw565()) -- ce site precis (appele 9 fois,
// notamment depuis preloadBigram() dans le chemin CMD_GAME) n'avait AUCUN
// garde-fou, contrairement a ces 2 autres. Fix : meme double protection
// deja eprouvee ailleurs -- seuil heuristique CMD_GAME_MIN_HEAP_FOR_FILE_OPEN
// (deja utilise pour un SD.open() comparable dans le meme chemin CMD_GAME,
// reutilise ici plutot que d'inventer une nouvelle constante) AVANT la
// tentative, + try/catch en filet de securite (un seuil fixe seul ne
// suffit pas toujours, voir le meme constat deja fait pour
// getNextGifRandom()). Centralise ICI (choix deliberе, meme raisonnement
// que pour drawRaw565() en v62) : protege ses 9 appelants d'un coup au lieu
// de dupliquer la verification a chaque site.
bool loadBigramTable(const String &sysName)
{
  if (bigramTableLoaded && bigramTableSys == sysName && bigramTable != nullptr)
    return true;

  if (ESP.getMaxAllocHeap() < CMD_GAME_MIN_HEAP_FOR_FILE_OPEN) {
    Serial.println("[GCACHE] loadBigramTable heap trop bas (maxalloc=" + String(ESP.getMaxAllocHeap())
                   + ") -> abandon avant open");
    return false;
  }

  uint32_t sysOffset = 0; bool found = false;
  for (int i = 0; i < gamesIdxCount; i++)
    if (sysName == gamesIdx[i].sysName) { sysOffset = gamesIdx[i].offset; found = true; break; }
  if (!found) return false;

  // Allouer si besoin
  if (!bigramTable)
  {
    bigramTable = (uint32_t*)malloc(NB_IDX * 4);
    if (!bigramTable) return false;
  }

  try
  {
    File f = SD.open(gamesCacheFile.c_str(), FILE_READ);
    if (!f) { free(bigramTable); bigramTable = nullptr; return false; }

    f.seek(sysOffset);
    size_t read = f.read((uint8_t*)bigramTable, NB_IDX * 4);
    f.close();

    if (read < (size_t)(NB_IDX * 4))
    {
      free(bigramTable); bigramTable = nullptr; return false;
    }
  }
  catch (std::exception &e)
  {
    Serial.println(String("[GCACHE] EXCEPTION rattrapee dans loadBigramTable() (heap critique, maxalloc=")
                   + String(ESP.getMaxAllocHeap()) + ") : " + e.what());
    free(bigramTable); bigramTable = nullptr;
    return false;
  }
  catch (...)
  {
    Serial.println("[GCACHE] EXCEPTION inconnue rattrapee dans loadBigramTable() (maxalloc=" + String(ESP.getMaxAllocHeap()) + ")");
    free(bigramTable); bigramTable = nullptr;
    return false;
  }

  bigramTableSys    = sysName;
  bigramTableLoaded = true;
  Serial.println("[GCACHE] table " + sysName + " (" + String(NB_IDX*4) + " bytes)");
  return true;
}

// Charge la tranche du bigramme en heap
// La table doit etre chargee (loadBigramTable)
// v195 -- chasse au bug "gel de reception UDP" : mesure directe (pas une
// supposition) du temps passe dans les fonctions SD lourdes (openGif(),
// preloadBigram()) depuis le dernier paquet UDP vu -- hypothese testee :
// une rafale d'acces SD (plusieurs SD.open() consecutifs pendant un
// changement de jeu) bloque loop() assez longtemps pour que la mailbox
// de reception UDP d'ESP-IDF (6 emplacements par defaut) se remplisse et
// jette silencieusement les paquets suivants AVANT meme que notre propre
// code les voie -- indiscernable de l'exterieur d'un gel de reception.
// Remis a zero a CHAQUE paquet reellement vu (meme mecanisme que
// g_lastUdpSeenMs), loggue dans la ligne [UDPGAP] fin coupure pour
// correler directement duree du gel <-> temps reellement bloque sur SD
// juste avant. Declaree ICI (pas pres de g_udpGapStartMs, bien plus loin
// dans le fichier) car preloadBigram() (juste en dessous) en a besoin
// avant -- contrairement aux fonctions, les variables globales C++ ne
// beneficient pas du prototypage automatique de l'IDE Arduino.
unsigned long g_sdBlockedAccumMs = 0;
// v196 -- meme chasse au bug, piste affinee : g_sdBlockedAccumMs (v195) a
// REFUTE l'hypothese "ouverture de fichier" (max 339ms mesure face a des
// coupures de 15-20s, sans commune mesure). Nouvelle cible, trouvee en
// lisant un commentaire DEJA PRESENT dans ce fichier (v128, epoque MQTT) :
// gifPlayFrameCompat() fait un SD.read() a CHAQUE frame, en CONTINU
// pendant toute la duree de N'IMPORTE QUELLE animation (playlist ou jeu)
// -- deja documente a l'epoque comme "le point de contention le plus
// frequent". Contrairement a l'ouverture (evenement ponctuel), le rendu
// de frame se produit en PERMANENCE des qu'un GIF est affiche (quasiment
// tout le temps sur ce DMD) -- explique a la fois la frequence elevee des
// coupures ET pourquoi le module isole (simple balayage de pixel, pas de
// vrai decodage GIF) reste sain. Meme mecanisme de mesure/correlation que
// g_sdBlockedAccumMs, compteur separe pour ne pas melanger les 2
// hypotheses dans la meme donnee.
unsigned long g_frameRenderAccumMs = 0;
// v197 -- piste encore affinee suite a discussion : v195/v196 mesurent une
// SOMME sur toute la fenetre "depuis le dernier paquet vu", qui pour la
// ligne "fin coupure" englobe en realite TOUTE la duree du gel (15-50s),
// y compris le rendu qui continue APRES que la reception se soit deja
// arretee -- non causal, juste concomitant. Le mecanisme physique le plus
// plausible n'est pas "la somme du temps bloque pendant tout le gel" mais
// "un SEUL appel bloquant assez long pour rater un paquet au moment ou il
// arrive" (mailbox lwIP ~6 emplacements, un blocage de quelques dizaines
// de ms suffit a la remplir si une rafale arrive pile a ce moment). Ajoute
// donc le MAX d'un seul appel (pas la somme) a cote de chaque accumulateur
// existant, remis a zero au meme moment (chaque paquet reellement vu).
unsigned long g_sdBlockedMaxMs = 0;
unsigned long g_frameRenderMaxMs = 0;

// v195 -- renommee Impl + wrapper de mesure (voir g_sdBlockedAccumMs) --
// meme motif que openGif()/openGifImpl() : mesurer au point d'appel
// unique plutot que d'instrumenter chaque return interne (nombreux ici).
bool preloadBigramImpl(const String &sysName, const String &gameName)
{
  if (!loadBigramTable(sysName)) return false;

  int    bi  = bigramIndex(gameName);
  String key = sysName + "/" + bigramLabel(bi);
  if (bigramBufKey == key && bigramBuf != nullptr) return true;

  uint32_t bigramOffset = bigramTable[bi];
  if (bigramOffset == 0) return false;

  // v191 -- BUG REEL confirme sur materiel (crash "juste apres une deco et
  // navigation pendant la reprise immediate de connexion") : backtrace
  // decode -> fs::FS::open()/VFSImpl::open()/make_shared<VFSFileImpl>/
  // operator new -> std::bad_alloc non rattrapee -> abort(), exactement
  // depuis CETTE fonction (ligne des 2 SD.open() plus bas), appelee ICI
  // SANS AUCUNE protection alors que sa fonction soeur loadBigramTable()
  // (juste au-dessus) a deja le meme garde-fou + le meme try/catch depuis
  // longtemps. Le garde relatif existant plus bas (sliceSize > maxAlloc/2)
  // ne protege PAS contre un heap deja critique dans l'absolu (la petite
  // allocation fixe de make_shared<VFSFileImpl> peut echouer meme quand
  // sliceSize est petit). Meme seuil que partout ailleurs dans le fichier
  // (CMD_GAME_MIN_HEAP_FOR_FILE_OPEN) + meme filet try/catch que
  // loadBigramTable() -- defense en profondeur, le garde n'empeche pas a
  // 100% le chemin non catchable (abort() direct via lock_init_generic(),
  // deja documente ailleurs) mais rattrape au moins la variante bad_alloc
  // vue dans ce crash reel.
  if (ESP.getMaxAllocHeap() < CMD_GAME_MIN_HEAP_FOR_FILE_OPEN) {
    Serial.println("[GCACHE] preloadBigram heap trop bas (maxalloc=" + String(ESP.getMaxAllocHeap())
                   + ") -> skip, repli sur SD directe");
    return false;
  }

  try
  {
    // Trouver l'offset suivant non nul dans la table (RAM)
    uint32_t nextOffset = 0;
    for (int nbi = bi + 1; nbi < NB_IDX; nbi++)
      if (bigramTable[nbi] != 0) { nextOffset = bigramTable[nbi]; break; }

    if (nextOffset == 0 || nextOffset <= bigramOffset)
    {
      for (int i = 0; i < gamesIdxCount - 1; i++)
        if (sysName == gamesIdx[i].sysName) { nextOffset = gamesIdx[i+1].offset; break; }
      if (nextOffset == 0 || nextOffset <= bigramOffset)
      {
        File f = SD.open(gamesCacheFile.c_str(), FILE_READ);
        if (f) { nextOffset = f.size(); f.close(); }
      }
    }

    size_t sliceSize = (nextOffset > bigramOffset) ? nextOffset - bigramOffset : 0;
    if (sliceSize == 0) return false;

    size_t maxAlloc = ESP.getMaxAllocHeap();
    if (sliceSize > maxAlloc / 2)
    {
      Serial.println("[GCACHE] tranche " + key + " trop grande ("
                     + String(sliceSize) + ") -> SD directe");
      return false;
    }

    freeBigramBuffer();
    bigramBuf = (uint8_t*)malloc(sliceSize);
    if (!bigramBuf) return false;

    File f = SD.open(gamesCacheFile.c_str(), FILE_READ);
    if (!f) { freeBigramBuffer(); return false; }
    f.seek(bigramOffset);
    f.read(bigramBuf, sliceSize);
    f.close();

    bigramBufSize      = sliceSize;
    bigramBufKey       = key;
    bigramBufAbsOffset = bigramOffset;

    Serial.println("[GCACHE] preload " + key + " (" + String(sliceSize)
                   + " bytes) free=" + String(ESP.getFreeHeap()));
    return true;
  }
  catch (std::exception &e)
  {
    Serial.println(String("[GCACHE] EXCEPTION rattrapee dans preloadBigram() (heap critique, maxalloc=")
                   + String(ESP.getMaxAllocHeap()) + ") : " + e.what());
    freeBigramBuffer();
    return false;
  }
  catch (...)
  {
    Serial.println("[GCACHE] EXCEPTION inconnue rattrapee dans preloadBigram() (maxalloc=" + String(ESP.getMaxAllocHeap()) + ")");
    freeBigramBuffer();
    return false;
  }
}

// v195 -- wrapper de mesure, voir commentaire pres de preloadBigramImpl().
bool preloadBigram(const String &sysName, const String &gameName)
{
  unsigned long t0Sd = millis();
  bool result = preloadBigramImpl(sysName, gameName);
  unsigned long dSd = millis() - t0Sd;
  g_sdBlockedAccumMs += dSd;
  if (dSd > g_sdBlockedMaxMs) g_sdBlockedMaxMs = dSd;  // v197
  return result;
}

// Si le systÃ¨me est flag 'L' (lent), le cache bigram est inutile :
// les fichiers individuels existent mais on les cherche directement
// via SD.open() dans drawRaw565() / openGif().
// Retourner 'B' force la tentative des deux types.
static inline bool sysIsSlow(const String &sysName)
{
  char f = sysDefaultSlowFlag(sysName);
  return (f == 'L' || f == 'l');
}

char findInGamesCache(const String &sysName, const String &gameName)
{
  ensureGamesIndexLoaded();
  if (gamesIdxCount == 0) return '?';

  int    bi          = bigramIndex(gameName);
  String key         = sysName + "/" + bigramLabel(bi);
  String gameNameLow = gameName; gameNameLow.toLowerCase();

  // Recherche RAM
  if (bigramBufKey == key && bigramBuf != nullptr && bigramBufSize > 0)
  {
    uint8_t *ptr = bigramBuf;
    uint8_t *end = bigramBuf + bigramBufSize;
    char bestType = '?'; int bestLen = 0;

    while (ptr < end)
    {
      if (ptr + 1 >= end) break;
      char type = (char)*ptr; ptr++;
      uint8_t *nameStart = ptr;
      while (ptr < end && *ptr != 0) ptr++;
      if (ptr >= end) break;
      int nameLen = ptr - nameStart; ptr++;

      if (nameLen == (int)gameNameLow.length())
      {
        bool match = true;
        for (int i = 0; i < nameLen && match; i++)
          if (tolower((unsigned char)nameStart[i]) != (unsigned char)gameNameLow[i])
            match = false;
        if (match) return type;
      }
      if (nameLen < (int)gameNameLow.length() && nameLen > bestLen)
      {
        bool pfx = true;
        for (int i = 0; i < nameLen && pfx; i++)
          if (tolower((unsigned char)nameStart[i]) != (unsigned char)gameNameLow[i])
            pfx = false;
        if (pfx) { bestLen = nameLen; bestType = type; }
      }
    }
    return bestType;
  }

  // Fallback SD â€” lit une tranche en bloc puis parse en RAM
  if (!bigramTableLoaded || bigramTableSys != sysName)
    if (!loadBigramTable(sysName)) return '?';

  if (!bigramTable) return '?';
  uint32_t bigramOffset = bigramTable[bi];
  if (bigramOffset == 0) return '?';

  // Trouver la taille de la tranche (jusqu'au prochain bigramme non nul)
  uint32_t nextOffset = 0;
  for (int nbi = bi + 1; nbi < NB_IDX; nbi++)
    if (bigramTable[nbi] != 0) { nextOffset = bigramTable[nbi]; break; }
  if (nextOffset == 0 || nextOffset <= bigramOffset)
  {
    if (gamesIdxCount > 0) { nextOffset = gamesIdx[gamesIdxCount-1].offset; }
    else { nextOffset = bigramOffset + 2048; } // fallback 2KB
  }

  uint32_t sliceSize = (nextOffset > bigramOffset) ? nextOffset - bigramOffset : 2048;
  if (sliceSize > 8192) sliceSize = 8192; // sÃ©curitÃ© heap

  File f = SD.open(gamesCacheFile.c_str(), FILE_READ);
  if (!f) return '?';
  f.seek(bigramOffset);

  // Lecture en bloc (Ã©vite des centaines de petits reads SPI)
  uint8_t *buf = (uint8_t*)malloc(sliceSize);
  if (!buf) { f.close(); return '?'; }
  size_t got = f.read(buf, sliceSize);
  f.close();

  if (got == 0) { free(buf); return '?'; }

  // Parse en RAM
  uint8_t *ptr = buf;
  uint8_t *end = buf + got;
  char bestType = '?'; int bestLen = 0;

  while (ptr < end)
  {
    if (ptr + 1 >= end) break;
    char type = (char)*ptr; ptr++;
    uint8_t *nameStart = ptr;
    while (ptr < end && *ptr != 0) ptr++;
    if (ptr >= end) break;
    int nameLen = ptr - nameStart; ptr++;

    if (nameLen == (int)gameNameLow.length())
    {
      bool match = true;
      for (int i = 0; i < nameLen && match; i++)
        if (tolower((unsigned char)nameStart[i]) != (unsigned char)gameNameLow[i])
          match = false;
      if (match) { free(buf); return type; }
    }
    if (nameLen < (int)gameNameLow.length() && nameLen > bestLen)
    {
      bool pfx = true;
      for (int i = 0; i < nameLen && pfx; i++)
        if (tolower((unsigned char)nameStart[i]) != (unsigned char)gameNameLow[i])
          pfx = false;
      if (pfx) { bestLen = nameLen; bestType = type; }
    }
  }

  free(buf);
  return bestType;
}

// --------------------------------------------------
// Pins & dimensions
// --------------------------------------------------
#define PANEL_RES_X 64
#define PANEL_RES_Y 32
#define PANEL_CHAIN 2

#define CLK_PIN 16
#define OE_PIN  15
#define LAT_PIN  4
#define A_PIN   33
#define B_PIN   32
#define C_PIN   22
#define D_PIN   17
#define E_PIN   -1

#define R1_PIN 25
#define G1_PIN 26
#define B1_PIN 27
#define R2_PIN 14
#define G2_PIN 12
#define B2_PIN 13

#define SD_CS_PIN  5
#define VSPI_MISO 19
#define VSPI_MOSI 23
#define VSPI_SCLK 18

#define MQTT_PORT         1883
#define MQTT_CLIENT  "esp32-marquee"
#define MQTT_RETRY_MS    15000
#define MQTT_START_DELAY_MS 12000
// v1 -- piste UDP (voir TRANSPORT_PLAN_UDP.md) : port dedie, fire-and-forget,
// prototype limite a CMD=score pour valider la fiabilite avant d'etendre.
#define UDP_CMD_PORT      5005
// v4 -- resync UDP (voir TRANSPORT_PLAN_UDP.md, point 1 "Aucune garantie de
// livraison ni d'ordre") : port DEDIE (distinct de UDP_CMD_PORT) sur lequel
// RB1 ecoute un "hello" du DMD a chaque connexion/reconnexion WiFi, pour
// renvoyer l'etat REEL courant (relu depuis /tmp/es_state.inf a cet
// instant, pas un etat mis en cache) -- comble le trou laisse par l'absence
// de retain MQTT en mode full UDP (v161) : un DMD qui reboote/perd le WiFi
// pendant une session recoit l'etat a jour des sa reconnexion, sans
// attendre le prochain evenement de navigation reel.
#define UDP_HELLO_PORT    5006
// VPINBALL_DMD_UDP_PORT/VPINBALL_DMD_TOTAL_WIDTH/_HEIGHT : voir leur
// definition plus haut, juste avant #include "web_config.h" (obligatoire
// pour que le handler /handshake de web_config.h les voie -- l'include a
// lieu bien avant ce point du fichier).
// v3 -- bascule FULL UDP (demande utilisateur explicite, 2026-09-08) :
// MQTT teste depuis des mois, fragilite reseau cote DMD deja bien
// documentee (mur de plateforme -- connect()/subscribe() bloquants, voir
// memoire projet/DECISIONS.md) -- raison d'etre de toute la piste UDP.
// MQTT_ENABLED=false empeche uniquement la CREATION de mqttTask() (voir
// setup()) : aucune tentative connect()/subscribe() n'a plus jamais lieu,
// donc plus aucune exposition au mur de plateforme. Tout le reste du code
// MQTT (mqttClient, onMqttMessage(), processPendingMqttCommand()) reste
// intact et inchange -- processPendingMqttCommand() continue de traiter
// pendingCmd quelle que soit sa source (uniquement UDP desormais). Les
// etats "RecalBox non connectee"/"waiting" pilotes par mqttTask()
// (g_recalboxDisconnectedPending etc.) ne se declenchent plus jamais --
// pas un manque : c'est exactement le meme repli deja robuste et teste
// depuis des mois pour le cas "RB1 injoignable" (retour direct a la
// playlist locale), desormais permanent puisque MQTT ne se connecte plus
// -- UDP prend le relais pour toutes les commandes en temps reel.
// Flag unique pour revenir en arriere instantanement si besoin (mettre a
// true relance MQTT en parallele de l'UDP, comme avant ce commit).
#define MQTT_ENABLED      false

// --------------------------------------------------
// Globaux
// --------------------------------------------------
MatrixPanel_I2S_DMA *display = nullptr;
AnimatedGIF gif;
SPIClass spiSD(VSPI);
File gifFile;
File nextGifFile;

// v110 -- MODE_SCORE ajoute : ecran plein temporaire (score hi-score), ne
// touche JAMAIS gifOpened/currentPngPath/pngDrawn -- le jeu reste ouvert et
// intact "en dessous" pendant l'affichage du score, voir case MODE_SCORE de
// loop() pour le retour automatique.
// v300 -- structures de la lava lamp : definies ICI (avant tout prototype genere par l'IDE Arduino)
struct LavaBlob { float x, y, vx, vy, r, T, ax; bool att, alive; };   // v309 : r = taille (masse ~ r^2), fusions et reapparitions
struct LavaSt { LavaBlob b[7]; uint8_t oil[3], wax[3]; float pool, budT; };
struct LavaBall { float x, y, R, R2; };
int g_skyPass = 0;   // v310 -- numero de bande du ciel en cours de dessin (0 = premiere : seule a faire avancer un etat)
typedef void (*SkyFg)(Adafruit_GFX &g, int f, void *ctx);   // v302 -- avant-plan des widgets sur le ciel (declare ICI : prototypes generes par l'IDE)
enum DisplayMode { MODE_PLAYLIST, MODE_GIF, MODE_PNG, MODE_CONFIG, MODE_BLACK, MODE_SCORE };
volatile DisplayMode currentMode = MODE_PLAYLIST;

bool g_sdOpInProgress = false;

// v104 -- variables "precoces" du hi-score/game_info/achievement (scoreEnabled,
// g_inGameMarquee, g_overlayPendingStart, lastAchievementText,
// gameInfoEnabled, achievementEnabled, etc.) RETIREES entierement -- meme
// raison que le sous-systeme overlay plus bas dans ce fichier, voir son
// commentaire.

// v75 -- drapeau dedie pour interrompre un apercu horloge (showClock() en
// mode preview, boucle bloquante -- voir CMD_CLOCK_PREVIEW) depuis
// webDmdResume() ("Reprendre DMD"). NECESSAIRE en plus de pendingCmd/
// hasPendingMqttCommand() (deja utilise par le "stop" normal et le
// changement de theme) : reutiliser pendingCmd="stop" depuis webDmdResume()
// ferait retraiter ce "stop" par processPendingMqttCommand() a l'iteration
// SUIVANTE de loop(), qui repasse currentMode=MODE_CONFIG (ecran de pause)
// -- ecrasant le MODE_PLAYLIST/GIF que resumePlaylist() vient tout juste de
// poser dans ce meme appel. Un drapeau simple, distinct, evite ce
// chevauchement : showClock() le consomme lui-meme (return immediat, sans
// toucher currentMode -- deja fixe par resumePlaylist() entre-temps).
volatile bool g_clockPreviewAbort = false;
// v241 : vrai tant qu'un apercu de theme horloge (CMD_CLOCK_PREVIEW) est a l'ecran. Permet au « stop » de savoir s'il doit rendre l'ecran quand le mode config est DEJA quitte
// (apercu lance apres « Reprendre DMD » : sans cela l'horloge restait figee a l'ecran).
bool g_clockPreviewShown = false;
// v242 : version des scripts Recalbox annoncee par dmd_udp_resync (« CMD=scriptver ») ; premiere reception UDP (age de la Recalbox pour la page web).
String g_scriptBundle = "";
unsigned long g_firstUdpSeenMs = 0;

String   g_sdOpMsg       = "";
String   g_sdOpSubMsg    = "";
uint16_t g_sdOpSubMsgColor = 0xFFFF;
// Index (nombre de caracteres) a partir duquel g_sdOpSubMsg doit etre
// dessine en blanc plutot que g_sdOpSubMsgColor -- -1 = desactive (toute
// la ligne dans g_sdOpSubMsgColor, comportement historique). Utilise
// uniquement par maintainApRecovery() (2026-08-09, demande utilisateur :
// faire ressortir le SSID/l'IP du prefixe d'instruction) -- jamais
// touche par les autres sites qui assignent g_sdOpSubMsg (webDmdPause(),
// CMD_SHOW_CONFIG, etc.), sans risque de fuite d'etat entre l'ecran AP
// secours et les autres : la sortie de ce mode passe toujours par un
// ESP.restart() (jamais de retour normal a MODE_CONFIG "classique" sans
// reboot complet, qui reinitialise ce global a -1).
int      g_sdOpSubMsgWhiteFrom = -1;
// Horodatage (millis()) jusqu'auquel le defilement de la ligne 2 doit
// rester en pause -- 0 = pas de pause en cours. Positionne des que le
// defilement revele entierement la fin de la chaine (le SSID/IP, voir
// g_sdOpSubMsgWhiteFrom) pour laisser le temps de la lire (2026-08-09,
// demande utilisateur). Reinitialise a 0 par webDmdForceRedraw() a
// chaque nouveau message.
unsigned long g_sdOpSubMsgPauseUntil = 0;
// Message "de fond" (ex: IP du DMD, pose par triggerWebConfigMode()) a
// reafficher automatiquement quand un message de statut transitoire
// (ex: "Mise en cache...", "OK", erreurs -- via webDmdPause()) reste
// affiche sans mise a jour depuis SD_OP_SUBMSG_EXPIRE_MS : evite qu'un
// message ponctuel ne reste affiche indefiniment sur l'ecran physique une
// fois le process termine (demande utilisateur). g_sdOpSubMsgSetAt reste a
// 0 tant que webDmdPause() n'a jamais ete appelee (ecrans de boot/secours
// WiFi qui assignent g_sdOpSubMsg directement, hors webDmdPause() -- non
// concernes par cette expiration).
String        g_sdOpPersistentSubMsg = "";
uint16_t      g_sdOpPersistentSubMsgColor = 0xFFE0;
unsigned long g_sdOpSubMsgSetAt = 0;
static const unsigned long SD_OP_SUBMSG_EXPIRE_MS = 5000;
// Scroll tracking pour le sous-message
int      g_sdOpScrollOffset = 0;
unsigned long g_sdOpLastScroll = 0;
int      g_sdOpScrollOffset1 = 0;
unsigned long g_sdOpLastScroll1 = 0;
bool     g_configDmdDirty = false;
bool     g_firstBoot = true;
bool     g_forceApRecovery = false; // force_ap_recovery: demande via marquee/cmd/wifi_recovery
// v41 -- REINTRODUITS (retires en v37/commit "v93") : le plancher heap
// ~4596 octets du au buffer setvbuf(4096) alloue par SD.open() (voir memoire
// projet, "fuite ~4200 octets/GIF") est reapparu en test reel (upload MEDIA
// bloque presque a 100%, 2026-08-02) -- retire a l'epoque par comparaison
// avec RecalBox_DMDv10_scriptsRB qui n'en a jamais eu besoin, mais cette
// comparaison ne concernait pas ce symptome precis (elle portait sur le
// nombre de requetes HTTP par upload). La cause racine (setvbuf non statique
// dans la lib FS) n'a jamais ete corrigee -- ce reboot cible reste le seul
// contournement valide sur ce firmware en attendant le futur chantier
// fopen()/setvbuf statique (branche dev separee).
bool     g_skipPlaylistForConfig = false; // force_config_boot (config.ini) : ce boot doit sauter
  // directement en mode config sans jamais lancer la playlist/ouvrir de GIF --
  // consomme (remis a "0" dans config.ini) des lecture dans loadConfig().
// v7 - 2026-09-17 - safe-modify - force_vpinball_boot (config.ini) : meme
// mecanisme de "reboot cible" que g_skipPlaylistForConfig juste au-dessus
// (les 2 flags sont poses ENSEMBLE au parsing, voir setup()) -- mais ce
// boot entre en mode vpinball (enterVpinballModeFromBoot(), vpinball_dmd.h)
// au lieu du mode config. Voir vpinball_dmd.h pour le detail complet
// (triggerVpinballBootReboot() declenche ce boot depuis le mode normal).
bool     g_bootForVpinball = false;
extern bool g_bootForOta;   // v244, defini dans ota_update.h (inclus plus loin)
bool     g_playlistStartedThisBoot = false; // true des que la playlist/le 1er GIF a reellement
  // demarre ce boot -- sert a triggerWebConfigMode() (web_config.h) pour savoir si un reboot
  // "propre" (sans playlist) apporterait un vrai gain de heap avant d'entrer en mode config.
String   uiLanguage = "fr"; // language: fr/en/es -- transmis par l'outil Windows via config.ini,
                             // pilote les bannieres informatives DMD + pages web (voir trOpenBrowserAt() etc.)

bool   gifOpened      = false;
bool   pngDrawn       = false;
String currentPngPath = "";

// ------------------------------
// PNG async (pour systemes "L")
// ------------------------------
static uint16_t *pngAsyncFb = nullptr; // 16-bit RGB565 plein Ã©cran (largeur = PANEL_RES_X*PANEL_CHAIN, hauteur = PANEL_RES_Y)
static size_t    pngAsyncFbPixels = 0;

static TaskHandle_t asyncPngTaskHandle = nullptr;
static volatile bool asyncPngInProgress = false;
static volatile bool asyncPngReady = false;
static volatile bool asyncPngCancel = false;
static uint32_t asyncPngRequestId = 0;
static uint32_t asyncPngActiveRequestId = 0;
static String asyncPngPath = "";
static volatile bool currentPngAsyncWanted = false;
unsigned long asyncPngStartMs = 0;
String playlistName       = "";
String playlistSourcePath = "";
String playlistCachePath  = "";
String playlistSigPath    = "";
String playlistIdxPath    = "";
bool   playlistRandom     = true;
String imageFolder        = "";  // Vide : images directement dans systems/<sys>/

int gifCount        = 0;
int playIndex       = 0;
int lastRandomIndex = -1;

File seqPlaylistFile;
File idxFileHandle;

bool   requestNextGif = false;
bool   requestReboot  = false;
String nextGifPath    = "";

bool   wifiEnabled               = true;
String wifiSSID                  = "";
String wifiPassword              = "";
bool   wifiStaticEnabled         = false;
String wifiStaticIP              = "";
String wifiGateway               = "";
String wifiSubnet                = "";
String wifiDNS1                  = "";
String wifiDNS2                  = "";
unsigned long lastWifiReconnectAttempt = 0;
int consecutiveWifiReconnectCycles = 0; // v155 -- recul progressif du cooldown maintainWiFi(), voir sa declaration

bool   bluetoothEnabled = false;
String bluetoothName    = "ESP32-GIF";
bool   showInfo         = true;
int    screenBrightness = 120;  // 0..255 (map depuis 0-100% dans config.ini: brightness=)

// v110 -- reglages hi-score/info/description/RA (4 fonctionnalites x 2
// contextes = 8 booleens), demande utilisateur explicite (2026-08-19) :
// reintroduits sur la page web (retiree en v104 avec tout le sous-systeme
// overlay), mais restent PUREMENT INFORMATIFS cote firmware -- personne ici
// ne decide QUAND afficher quoi (voir philosophie "DMD bete", memoire
// projet). C'est la RB (marquee.sh/dmd_score.sh) qui lit ces valeurs (via
// broadcastFeatureStatus(), topic retenu marquee/status/features) pour
// decider elle-meme d'envoyer -- ou non -- marquee/cmd/score. Valeurs par
// defaut (2026-08-20, demande utilisateur explicite) : en jeu -> hi-score +
// RA ; en liste de jeux -> infos + description.
bool featHiscoreIngame     = true;
bool featHiscoreBrowse     = false;
bool featInfoIngame        = false;
bool featInfoBrowse        = true;
bool featDescriptionIngame = false;
bool featDescriptionBrowse = true;
bool featRaIngame          = true;
bool featRaBrowse          = false;
// v211 - 2026-09-16 - safe-modify - Phase 1 integration vpinball/libdmdutil
// (voir DECISIONS.md "Nouveau chantier -- integration vpinball") : mode
// optionnel qui expose un endpoint HTTP /handshake compatible avec le
// protocole ZeDMD-WiFi (utilise par libdmdutil/dmdserver, donc par Visual
// Pinball Standalone) -- desactive par defaut, comme tous les feat_* de ce
// firmware, pour ne jamais changer le comportement normal Recalbox par
// defaut. N'affecte RIEN d'autre tant qu'il n'est pas active explicitement
// dans config.ini.
bool featVpinballDmd       = false;
// v233 -- MODE RECALBOX NATIF (config.ini recalbox_native_mode, menu web). Voir l'en-tete v233.
bool recalboxNativeMode      = false;
bool featRaWindow            = false;   // v244 -- fenetre RA (prototype), config.ini feat_ra_window

// v1 - 2026-09-17 - safe-modify - #include "vpinball_dmd.h" DEPLACE plus
// loin dans ce fichier (voir pres de gifRawFrameBuf/gifRawDelayCache/
// raw565FullBuf) : la Phase 3 (liberation memoire pour la decompression
// zlib reelle, voir DECISIONS.md) a besoin de referencer directement ces
// 3 buffers depuis vpinball_dmd.h, qui ne sont pas encore declares a CE
// point du fichier (variables `static`, meme fichier/unite de compilation
// donc visibles sans extern -- mais seulement APRES leur declaration).
// v111 -- espacement de repetition du slideshow hi-score/infos EN JEU,
// exprime en NOMBRE DE CYCLES (pas en secondes) -- demande utilisateur
// explicite (2026-08-20) : "exprime le slider en cycle d'affichage marquee
// plutot qu'en duree, pour eviter le probleme du chevauchement". 1 cycle =
// la duree naturelle d'un passage complet du slideshow (calculee par
// dmd_score.sh selon les cartes ingame actuellement actives -- hi-score
// seul, ou + infos/description). Repeter "toutes les N cycles" garantit
// PAR CONSTRUCTION que l'intervalle reel (N x duree du slideshow) ne peut
// jamais etre plus court qu'un slideshow complet, quel que soit le nombre
// de cartes activees -- plus besoin de choisir une duree "sure" a la
// main. 0 = desactive (comportement d'origine v110, une seule fois par
// partie). PUREMENT INFORMATIF ici aussi (voir featHiscoreIngame etc.) :
// c'est dmd_score.sh qui lit cette valeur et gere le minuteur lui-meme --
// le DMD ne voit AUCUNE difference entre un declenchement "une fois" et
// "repete". Ne s'applique qu'au contexte "ingame" -- le contexte
// navigation se re-declenche deja naturellement a chaque nouveau dwell.
int featRepeatCycles = 3;
// v111 -- meme principe que featRepeatCycles ci-dessus, mais pour le
// contexte NAVIGATION (round-robin apres dwell, dmd_score.sh v6) -- ratio
// separe, reglable independamment (demande utilisateur explicite : "fait 2
// valeurs separees pour chaque situation"). PUREMENT INFORMATIF ici aussi.
int featRepeatBrowseCycles = 3;
// v111 -- delai d'immobilite (secondes) avant de declencher le round-robin
// navigation -- etait fixe a 5s en dur cote script (DWELL_SECONDS,
// dmd_score.sh v3), rendu reglable ici (demande utilisateur explicite).
// Plancher de securite impose a la SAUVEGARDE (voir loadConfig()) : "un
// minimum securitaire doit etre impose pour ne pas qu'il se declenche
// pendant une navigation normale" -- meme plancher reapplique cote script
// (defense en profondeur, DWELL_MIN_SECONDS).
int featDwellSeconds = 5;
// v215 -- suivi des modes de veille "jeu" cote Recalbox (demande utilisateur) :
// true (defaut, comportement historique) = pendant la veille "demo de jeux"
// (rundemo) / "clips video de jeux" (startgameclip), le DMD affiche le
// logo/marquee du jeu concerne ; false = playlist simple, comme pendant les
// autres veilles (bouncing, etc.). Decision prise cote scripts Recalbox
// (marquee.sh/dmd_score.sh, cle demo_follow/clip_follow du message FEATURES),
// le firmware ne fait que stocker/diffuser le reglage.
bool featDemoFollow = true;
bool featClipFollow = true;
// v234 -- suivi du theme Recalbox pour les logos systeme (voir themeApplyWanted()) : true (defaut) = logos du theme de la SD ; false = logos par defaut.
bool featThemeFollow = true;
bool featLangPriority = false;      // v247 : true = image par defaut traduite AVANT les logos de base/region du theme quand il n'a pas de variante de langue (defaut false = DMD = Recalbox)

// --------------------------------------------------
// Horloge (Clock) - variables
// --------------------------------------------------
bool   clockEnabled       = false;   // CLOCK_ENABLED dans [CLOCK]
int32_t clockAnimCol[5]  = {-1, -1, -1, -1, -1};   // v294 -- couleur d'animation (0xRRGGBB, -1 = auto) des themes d'horloge ambiants 10..13
int32_t clockDigitCol[5] = {-1, -1, -1, -1, -1};   // v294 -- couleur des chiffres
uint16_t g_clkColorVer = 0;                    // v294 -- incremente a chaque changement en direct (/clock-color)
int    clockTheme         = -1;      // -1=random, 0..RETRO_THEME_COUNT-1=theme retro
// v265 -- bouton physique (voir pollPhysicalButton()) : config.ini BTN_*. Desactive par defaut (aucun materiel suppose).
// BTN_ACT_MAX (= 10, identifiants d'action 0..10, voir btnRunAction()) est defini dans web_config.h
// v267 -- decor (DECO_MAX / DECO_ITEM_COUNT definis dans web_config.h) : etat et duree de chaque widget (index 0 = horloge, non utilise)
uint8_t decoMode[DECO_MAX] = {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0};   // 0 = desactive, 1 = a la place de l'horloge, 2 = en plus de l'horloge
uint8_t decoDur[DECO_MAX]  = {10, 6, 8, 6, 60, 8, 8, 1, 15, 30, 15};   // v327 : widgets Recalbox : challenge 15 s, recompenses 30 s, sante 15 s   // secondes ; v298 : defauts adaptes au contenu (horloge, date, ephemeride, compte a rebours, ambiance, meteo, stats) ; citations (id 7) : NOMBRE de citations d'affilee
// v315 -- donnees des widgets Recalbox (id 8 challenge, 9 recompenses, 10 sante), recues par UDP « CMD=rbw ARG=<C|R|H>|... » (voir dmd_helpers/dmd_rbwidgets.py) et gardees en RAM
struct RbwData {
  bool ch, hl; uint8_t nTop, nRw;
  char chName[32]; int days, rank, ggs;
  char tn[3][12]; uint32_t ts[3]; int8_t tm[3];
  char rk[4][8], rn[4][24], rc[4][48];
  char hs[8]; int temp, mem, disk;
};
RbwData g_rbw;
static String rbwField(const String &s, char sep, int idx)
{
  int start = 0;
  for (int i = 0; i < idx; i++) { const int p = s.indexOf(sep, start); if (p < 0) return String(""); start = p + 1; }
  const int e = s.indexOf(sep, start);
  return (e < 0) ? s.substring(start) : s.substring(start, e);
}
static void rbwCopy(char *d, size_t n, const String &s) { strncpy(d, s.c_str(), n - 1); d[n - 1] = 0; }
static void rbwParse(const String &arg)
{
  if (arg.length() < 1) return;
  const char t = arg[0];
  if (t == 'C') {
    const String nm = rbwField(arg, '|', 1);
    if (nm.length() == 0) { g_rbw.ch = false; Serial.println("[RBW] aucun challenge en cours"); return; }
    rbwCopy(g_rbw.chName, sizeof(g_rbw.chName), nm);
    g_rbw.days = rbwField(arg, '|', 2).toInt(); g_rbw.rank = rbwField(arg, '|', 3).toInt(); g_rbw.ggs = rbwField(arg, '|', 4).toInt();
    const String tops = rbwField(arg, '|', 5); g_rbw.nTop = 0;
    for (int i = 0; i < 3; i++) {
      const String e = rbwField(tops, ';', i); if (e.length() == 0) break;
      rbwCopy(g_rbw.tn[i], sizeof(g_rbw.tn[i]), rbwField(e, ':', 0));
      g_rbw.ts[i] = (uint32_t)strtoul(rbwField(e, ':', 1).c_str(), nullptr, 10); g_rbw.tm[i] = (int8_t)rbwField(e, ':', 2).toInt(); g_rbw.nTop++;
    }
    g_rbw.ch = true;
    Serial.println("[RBW] challenge : " + String(g_rbw.chName) + " j=" + String(g_rbw.days) + " rang=" + String(g_rbw.rank) + " gg=" + String(g_rbw.ggs) + " top=" + String(g_rbw.nTop));
  } else if (t == 'R') {
    g_rbw.nRw = 0;
    for (int i = 0; i < 4; i++) {
      const String e = rbwField(arg, '|', i + 1); if (e.length() == 0) break;
      rbwCopy(g_rbw.rk[i], sizeof(g_rbw.rk[i]), rbwField(e, ':', 0)); rbwCopy(g_rbw.rn[i], sizeof(g_rbw.rn[i]), rbwField(e, ':', 1)); rbwCopy(g_rbw.rc[i], sizeof(g_rbw.rc[i]), rbwField(e, ':', 2)); g_rbw.nRw++;
    }
    Serial.println("[RBW] recompenses : " + String(g_rbw.nRw));
  } else if (t == 'H') {
    rbwCopy(g_rbw.hs, sizeof(g_rbw.hs), rbwField(arg, '|', 1));
    g_rbw.temp = rbwField(arg, '|', 2).toInt(); g_rbw.mem = rbwField(arg, '|', 3).toInt(); g_rbw.disk = rbwField(arg, '|', 4).toInt();
    g_rbw.hl = (strlen(g_rbw.hs) >= 6);
    Serial.println("[RBW] sante : " + String(g_rbw.hs) + " temp=" + String(g_rbw.temp) + " mem=" + String(g_rbw.mem) + " disk=" + String(g_rbw.disk));
  }
}
int32_t decoAmbCol[9][2] = {{-1, -1}, {-1, -1}, {-1, -1}, {-1, -1}, {-1, -1}, {-1, -1}, {-1, -1}, {-1, -1}, {-1, -1}};   // v311 -- couleurs d'ambiance par style (0xRRGGBB, -1 = automatique) : 1 plasma, 2 pluie, 3 etoiles, 4 vie, 5 liquide, 7 sable 2 (2 couleurs), 8 lava lamp (huile, cire)
bool    decoWidgetsOnly = false;   // v299 -- fond : false = playlist de GIFs, true = WIDGETS SEULS (aucun GIF lu ; les widgets s'enchainent en continu quand rien d'autre n'occupe l'ecran)
uint8_t decoTrigMode   = 0;   // v269 -- declencheur du cycle : 0 = nombre de GIFs (clockIntervalGifs), 1 = temps ecoule (clockIntervalMin minutes)
unsigned long g_decoLastMs = 0;      // v269 -- dernier declenchement (mode temps)
bool   g_decoSeen0 = false, g_decoSeenTrig = false;   // v269 -- migration : DECO_MODE_0/DUR_0 et DECO_TRIGGER vus dans config.ini
bool   g_clockForce = false;         // v269 -- horloge forcee (action 11 du bouton) : showClock() ignore l'etat « desactive »
static bool decoAnyActive() { for (int i = 0; i < DECO_ITEM_COUNT; i++) if (i != 6 && decoMode[i]) return true; return false; }
uint8_t decoMainOrder  = 0;   // v268 -- creneau principal : 0 = aleatoire, 1 = dans l'ordre (tourniquet)
uint8_t decoAddMode    = 0;   // v268 -- widgets « en plus » : 0 = tous dans l'ordre, 1 = decoAddCount tires au hasard
uint8_t decoAddCount   = 1;
float  decoLat = 0.0f, decoLon = 0.0f;   // v273 -- position de l'ephemeride (0,0 = non definie)
String decoQuoteTheme = "";   // v283 -- theme de citations ("" = tous), nom de fichier sans .txt, voir decoQuotePick()
String decoPlace = "";                    // v273 -- nom affiche (ASCII, 24 car. max)
String   decoEvName[DECO_EV_COUNT];       // v274 -- evenements du compte a rebours (nom ASCII 14 car. max)
uint32_t decoEvDate[DECO_EV_COUNT] = {0, 0, 0, 0, 0};   // AAAAMMJJ, 0 = vide
uint8_t  decoEvYearly[DECO_EV_COUNT] = {0, 0, 0, 0, 0};  // 1 = chaque annee
uint8_t  decoAmbStyle = 0;                // v274 -- 0 = aleatoire, 1 plasma, 2 pluie, 3 etoiles, 4 vie
bool   btnEnabled   = false;
int    btnPin       = 21;       // brochage RetroPixelLED-Lite : bouton entre GPIO 21 et GND
int    btnActShort  = 1;        // 1 = GIF suivant
int    btnActDouble = 3;        // 3 = horloge
int    btnActLong   = 2;        // 2 = pause / reprise
int    btnActVLong  = 6;        // 6 = ecran info
int    btnLongMs    = 1500;
int    btnVLongMs   = 10000;
uint8_t g_btnClockNow = 0;      // v269 -- 1 = sequence widgets maintenant, 2 = horloge seule forcee ; consommee dans loop() avant le switch(currentMode)
int    clockThemeMask     = 0x7FFF;   // v262 -- CLOCK_THEMES_MASK : themes admis au tirage « aleatoire » (1 bit par theme, 0x3FF = tous ; 0 / hors plage = tous)
int    clockIntervalGifs  = 10;      // CLOCK_INTERVAL - nb GIFs entre chaque horloge
int    clockIntervalMin   = 0;       // CLOCK_INTERVAL_MIN (0=desactive, utilise GIFs)
int    clockDuration      = 8;       // CLOCK_DURATION - secondes d'affichage
unsigned long lastClockMs   = 0;      // millis() de la derniere apparition
int    clockGifCounter     = 0;      // compteur de GIFs depuis derniere horloge
bool   clockVisible        = false;  // true pendant l'affichage de l'horloge
unsigned long clockStartMs = 0;      // millis() du debut de l'horloge actuelle
int    currentTheme        = 0;      // theme retro actif
int    lastThemePick       = -1;     // anti-repetition random
unsigned long themeStartMs  = 0;     // millis() du dernier changement de theme
bool   clockNtpSynced      = false;  // true si NTP a deja synchronise
unsigned long clockNtpLastTry = 0;   // millis() du dernier essai NTP
String clockTimeZone       = "CET-1CEST,M3.5.0,M10.5.0/3"; // timezone
bool   clockNeonCustomColor = false; // CLOCK_COLOR set? (Neon theme only)
uint8_t clockNeonR = 255, clockNeonG = 40, clockNeonB = 120; // defaults match Neon's built-in pink
String g_bootReason = "";
// v332 -- TOUT redemarrage logiciel passe par rbRestart(tag) : le tag survit au redemarrage (memoire RTC) et s'ajoute a boot_reason (GET /load) -> on sait QUI a redemarre le DMD, sans liaison serie
RTC_NOINIT_ATTR char g_rtcRestartTag[28]; RTC_NOINIT_ATTR uint32_t g_rtcRestartMagic;
void rbRestart(const char *tag) { strlcpy(g_rtcRestartTag, tag, sizeof(g_rtcRestartTag)); g_rtcRestartMagic = 0xB007CAFEUL; delay(30); ESP.restart(); }   // v331 -- cause du dernier reset (esp_reset_reason), exposee par GET /load (boot_reason) : diagnostic SANS liaison serie
String recalboxIP     = "";   // IP ACTIVE de la Recalbox (v316 : choisie dans recalboxIPs[])
String  recalboxIPs[4];          // v316 -- liste des Recalbox connues (config.ini recalbox_ips=a,b,c)
uint8_t recalboxIPCount = 0;
uint8_t recalboxTarget  = 0;     // 0 = automatique (bascule vers la premiere joignable), 1..4 = Recalbox imposee
bool    g_rbProbing     = false; // v316 -- l'active n'a pas repondu : les autres IP de la liste sont sondees
String mqttEventTopic = "marquee/event";
const unsigned long MQTT_OFFLINE_FALLBACK_MS = 60000;
// v150 -- nettoyage pre-merge master (revue de code) : MQTT_WAITING_GRACE_MS/
// g_mqttWaitingUntilMs retires. Servaient a inWaitingGrace (fenetre de grace
// filtrant system/game trop tot apres connexion) -- ce filtre lui-meme a ete
// retire en v102 (system/game traites comme default depuis v45, plus jamais
// filtres), laissant ces 2 declarations en ecriture seule (2 sites
// d'ecriture, zero lecture) depuis. Voir DECISIONS.md pour le detail.

// Drapeau "ecran d'attente RecalBox connectee actif" (CMD_WAITING_MQTT) --
// pose (non-zero) a l'affichage de l'image de secours + texte, remis a 0 des
// qu'un vrai contenu MQTT prend la main (CMD_DEFAULT/CMD_SYSTEM/CMD_GAME/
// CMD_STOP). Sert uniquement a piloter le clignotement du texte (voir
// loop()). PLUS d'expiration par delai fixe (retiree v45, 2026-08-03,
// demande explicite utilisateur) : la logique voulue est d'attendre
// INDEFINIMENT tant que la Recalbox reste connectee -- c'est elle seule qui
// decide quand revenir a la playlist (CMD_DEFAULT, pont marquee sur
// veille/lecture d'un clip), jamais un delai arbitraire cote DMD.
unsigned long g_mqttConnectedScreenUntilMs = 0;

// Indicateur "No wifi, No Recalbox" (2026-08-05, demande utilisateur) --
// affiche brievement l'image de secours + texte rouge clignotant quand le
// WiFi lui-meme reste injoignable alors qu'un SSID est configure (voir
// mqttTask()/setupWiFiFromConfig() : sur un appareil deja entierement
// configure, first_boot=0, le repli AP a ete retire pour ce cas -- cet
// indicateur compense l'absence totale de feedback visuel qui en
// resultait). Contrairement a g_mqttConnectedScreenUntilMs (attente
// INDEFINIE d'un vrai message MQTT), ceci est un ecran TEMPORISE et
// auto-resolutif : aucun message externe ne viendra jamais tant que le
// WiFi est down, donc pas de sens a attendre indefiniment.
// g_noWifiRecalboxPending : demande posee par mqttTask() (tache de fond),
// consommee par loop() au prochain point sur qui ne coupe pas une
// animation en cours (entre deux GIFs, voir case MODE_PLAYLIST).
bool g_noWifiRecalboxPending = false;
// g_noWifiRecalboxScreenActive : ecran actuellement affiche, pilote le
// clignotement (voir loop()) -- remis a false soit par l'expiration du
// delai (voir g_noWifiRecalboxUntilMs), soit si un vrai contenu MQTT
// reprend la main entre-temps (memes points de reset que
// g_mqttConnectedScreenUntilMs=0).
bool g_noWifiRecalboxScreenActive = false;
unsigned long g_noWifiRecalboxUntilMs = 0;
// Duree d'affichage fixe avant retour automatique a la playlist -- valeur
// reprise de MQTT_WAITING_MIN_DISPLAY_MS (5000ms, voir plus bas) mais
// mecanisme different (auto-resolutif, pas juste un delai minimum avant
// interruption) : declaree separement plutot que de reutiliser cette
// constante existante, qui garde sa propre semantique.
const unsigned long NO_WIFI_ALERT_DISPLAY_MS = 5000;

// Indicateur "RecalBox non connectee" (2026-08-05, demande utilisateur --
// meme principe que l'indicateur "No wifi, No Recalbox" ci-dessus, en
// parallele) : WiFi OK mais la connexion MQTT elle-meme echoue avec
// mqttClient.state()==-2 (MQTT_CONNECT_FAILED, PubSubClient -- echec de
// connexion TCP au broker, ex. Recalbox eteinte/injoignable alors que le
// WiFi fonctionne). Texte orange clignotant, TRADUIT (contrairement a
// "No wifi, No Recalbox" -- celui-ci reprend le meme registre que
// trRecalboxConnected(), deja traduit). Meme duree d'affichage
// (NO_WIFI_ALERT_DISPLAY_MS, 5s) et memes points de reset que
// l'indicateur WiFi. Frequence de reaffichage suivie par horodatage
// (lastRecalboxDisconnectedAlertMs, dans mqttTask()) plutot que par
// comptage d'iterations : la boucle d'echec MQTT tourne a un rythme
// different (MQTT_RETRY_MS=15s, pas 1s) de la boucle WiFi-down, un simple
// modulo sur le nombre de tentatives ne donnerait pas 60s reels ici.
bool g_recalboxDisconnectedPending = false;
bool g_recalboxDisconnectedScreenActive = false;
unsigned long g_recalboxDisconnectedUntilMs = 0;
// v189 -- BUG REEL confirme sur materiel (retour utilisateur : "c'est pire
// que tes 5s car rien ne vient arreter la playlist pour remettre le bon
// etat sur le dmd") : une fois le delai d'alerte ecoule, resumePlaylist()
// bascule currentMode en MODE_PLAYLIST mais RIEN ne resynchronise ensuite
// l'etat reel de RB1 -- seule une VRAIE nouvelle navigation (hors ligne
// indefiniment sinon) en sort. Ce drapeau memorise qu'on a ete force en
// playlist par une coupure applicative (PAS par un vrai choix utilisateur
// ni par une coupure WiFi reelle, deja geree par le hello de reconnexion
// WiFi existant) -- consomme au premier PONG recu ensuite pour demander un
// resync complet (sendUdpHello()) et rattraper l'etat reel immediatement,
// au lieu d'attendre une navigation qui pourrait ne jamais arriver.
bool g_recalboxDisconnectedForcedPlaylist = false;

// Dernier etat MQTT reellement affiche (v50, 2026-08-03, bug reel confirme :
// apres "Reprendre DMD" alors que RB est en mode clip, la playlist ne
// reprenait jamais) -- RB annonce son passage en demo/clip UNE FOIS
// (CMD_DEFAULT/CMD_STARTCLIP), pas a chaque nouveau clip -- le fix v47
// (webDmdResume() attend un nouveau message MQTT au lieu de forcer la
// playlist) restait donc bloque indefiniment sur l'ecran d'attente dans ce
// cas precis, RB n'ayant plus rien de neuf a annoncer. true = le dernier
// contenu REEL affiche via MQTT etait la playlist/l'ecran d'attente
// (CMD_DEFAULT/CMD_STARTCLIP) ; false = un system/jeu precis
// (CMD_SYSTEM/CMD_GAME/CMD_RESUMESYS). webDmdResume() s'en sert : si true,
// reprend directement la playlist (etat encore valide, pas besoin d'attendre
// RB) ; si false, affiche l'ecran d'attente comme avant (un jeu/systeme
// precis pourrait etre perime, mieux vaut attendre une confirmation fraiche).
bool g_lastMqttWasDefault = true;

// Delai minimum d'affichage de l'ecran "RecalBox connectee" (v49,
// 2026-08-03, demande explicite utilisateur) : un "default" arrivant tres
// tot (RB deja en mode demo/clip a la connexion, cf. v46 -- desormais honore
// au lieu d'etre ignore) faisait basculer sur la playlist QUASI INSTANTANEMENT,
// sans laisser le temps de voir l'ecran de confirmation. Contrairement a
// MQTT_WAITING_GRACE_MS (1.5s, anti-retenu-perime pour system/game -- un
// "default" trop tot n'est PLUS ignore mais DIFFERE) : si un CMD_DEFAULT
// arrive avant ce delai, l'action (resumePlaylist()) est memorisee et
// appliquee automatiquement des que le delai est ecoule (voir loop()),
// jamais perdue -- contrairement a l'ancien filtrage qui pouvait bloquer
// indefiniment si aucun autre message ne suivait.
const unsigned long MQTT_WAITING_MIN_DISPLAY_MS = 5000;
unsigned long g_mqttWaitingMinDisplayUntilMs = 0;
bool          g_mqttDefaultPendingAfterMinDisplay = false;

WiFiClient   wifiClientMqtt;
PubSubClient mqttClient(wifiClientMqtt);
String       lastSysName = "";
String       displayedMaskSysName = "";

// v1 -- piste UDP (voir TRANSPORT_PLAN_UDP.md). dmdUdp.begin(UDP_CMD_PORT)
// est appele une seule fois, juste apres la 1ere connexion WiFi reussie
// (setupWiFiFromConfig()) -- PAS REARME apres une reconnexion WiFi
// ulterieure (maintainWiFi()) pour l'instant : a valider en conditions
// reelles si necessaire (le socket UDP local, bind() sur INADDR_ANY,
// devrait en principe survivre a un cycle disconnect/reconnect qui ne
// recree pas l'interface elle-meme -- pas encore confirme sur materiel).
WiFiUDP      dmdUdp;

// v8 -- instrumentation diagnostic (investigation des blocages UDP
// intermittents constates en usage reel, 2026-09-08 soir -- DMD arretant
// de traiter toute commande UDP, avec ou sans reponse ping, loop()/
// [LOOPDIAG] pourtant toujours actifs, parfois auto-resolu apres coup).
// Objectif : distinguer "rien n'arrive au socket" (probleme reseau/lwIP)
// de "ca arrive mais n'est plus traite" (probleme applicatif) la
// PROCHAINE fois que ca se reproduit, sans avoir a deviner. Compteurs
// cumulatifs jamais remis a zero (paralleles a minFreeHeap), lus depuis
// [LOOPDIAG].
unsigned long g_udpPacketsSeen = 0;   // parsePacket()>0, avant tout filtrage
unsigned long g_udpPacketsKept = 0;   // ont mene a un dispatch reel (pendingCmd/g_pending* poses)
unsigned long g_lastUdpSeenMs = 0;    // millis() du dernier parsePacket()>0, quel qu'il soit
// v190 -- BUG REEL de LISIBILITE trouve par l'utilisateur sur le log v186/
// v188 ("je n'arrive pas a me rendre compte de la frequence et de la duree
// des pertes de connexion") : "[UDPCHK] ping rate -- deconnexion... en
// cours depuis ~Xms" ne mesurait qu'UN SEUL ping dedie manque (cycle 15s)
// -- indiscernable d'un simple paquet isole perdu (banal en UDP) sans
// recouper manuellement udpSeen/udpAgoMs, ce que l'utilisateur ne peut pas
// faire en lisant le serial en direct. Remplace par un suivi d'EPISODE
// explicite base sur g_lastUdpSeenMs (MAJ sur N'IMPORTE QUEL paquet recu,
// pong inclus -- pas seulement le ping dedie) : g_udpGapStartMs=0 signifie
// "aucune coupure en cours" ; sinon il retient le dernier instant de trafic
// reel CONNU avant la coupure. Une seule ligne "[UDPGAP] debut" au moment
// ou l'absence de tout trafic depasse UDP_PING_INTERVAL_MS, une seule
// ligne "[UDPGAP] fin ... duree=Xms" DES le premier paquet qui revient
// (detection temps reel dans le drain loop, pas au prochain cycle 15s) --
// frequence et duree lisibles directement par un grep, sans recoupement
// manuel.
unsigned long g_udpGapStartMs = 0;
// v198 -- constat en analysant les episodes v197 : entre le "debut coupure"
// et sa resolution, aucune sonde active n'est tentee avant le PROCHAIN cycle
// programme (15s alerte ou 30s UDPREARM) -- pour une partie des episodes on
// ne sait donc pas si la reception etait VRAIMENT bloquee pendant tout ce
// temps, ou si aucun trafic (applicatif ou diagnostic) n'a simplement eu
// l'occasion d'etre teste avant que le prochain vrai paquet arrive par
// hasard. g_lastGapProbeMs/g_udpGapProbeCount pilotent une sonde DEDIEE,
// independante de g_lastPingSentMs (surtout ne pas la reutiliser : ca
// romprait le cycle 15s de l'alerte "RecalBox non connectee", qui doit
// garder son propre rythme de detection intact), envoyee toutes les ~1s
// UNIQUEMENT pendant qu'un [UDPGAP] est en cours -- le compteur, loggue a
// la fin de coupure, dit exactement combien de sondes actives sont restees
// sans reponse avant la resolution (0 = resolu par une sonde standard/du
// trafic reel, jamais vraiment teste par CETTE sonde ; N>=1 = N secondes de
// silence confirme par une sonde dediee, pas juste une absence de trafic).
unsigned long g_lastGapProbeMs = 0;
int g_udpGapProbeCount = 0;
// v183 -- ping/pong DEDIE a l'alerte "RecalBox non connectee",
// INDEPENDANT du hello de mesure v174 (outil de diagnostic du gel de
// reception, voir sendUdpHello()/UDPREARM plus bas -- ne pas melanger les
// 2 mecanismes). Cadence alignee sur l'ancien keepalive MQTT
// (mqttClient.setKeepAlive(15)) -- voir DECISIONS.md pour le detail
// complet du principe.
const unsigned long UDP_PING_INTERVAL_MS = 15000UL;
unsigned long g_lastPingSentMs = 0;    // millis() du dernier PING envoye
unsigned long g_lastPongSeenMs = 0;    // millis() du dernier PONG recu
// v10 (2026-09-14) -- BUG REEL corrige (retour utilisateur en direct :
// "RecalBox connecte" affiche alors que RB1 est eteinte). L'ecran
// "RecalBox connectee" se posait jusqu'ici des que le WIFI se reconnectait
// (voir le site d'envoi de sendUdpHello() dans loop()), sans aucune
// confirmation que RB1 ait reellement recu/repondu quoi que ce soit --
// sendUdpHello() est un fire-and-forget UDP, "reussit" meme si personne
// n'ecoute a l'autre bout. Ce drapeau retarde l'affichage : pose a true au
// moment du hello, consomme (affiche CMD_WAITING_MQTT puis remis a false)
// uniquement quand un vrai PONG arrive ensuite (preuve que RB1 est bien
// vivante et a repondu) -- voir les 2 points d'usage plus bas.
bool g_pendingConnectedScreenOnPong = false;

// v226 -- reglages hi-score/infos/description/RA (broadcastFeatureStatus()) a
// (re)envoyer a la Recalbox au prochain PONG. Retour utilisateur : DMD allume
// AVANT la Recalbox -> plus aucun hi-score/description en jeu, corrige par un
// reboot du DMD. Cause : ces reglages ne partaient qu'au boot/reconnexion
// WiFi/sauvegarde web ; si la Recalbox n'ecoutait pas encore, le message etait
// perdu, et /tmp/dmd_features_cache (tmpfs, vide a chaque demarrage de la
// Recalbox) restait absent -> feat_enabled() de dmd_score.sh renvoie "faux"
// pour tout. Vrai des le boot (la 1re Recalbox joignable les recoit), puis
// remis a vrai a chaque cycle de ping rate (Recalbox eteinte/redemarree).
bool g_resendFeaturesOnNextPong = true;

// v4 (2026-09-14) -- SUPPRIME (mqttSubscribeFast()/socketWritableQuick()/
// g_fastSubMsgId, ~110 lignes). Code MORT verifie : exclusivement appele
// depuis mqttTask() (voir plus bas), lui-meme jamais cree en pratique
// (MQTT_ENABLED=false, voir sa declaration -- xTaskCreatePinnedToCore()
// n'a jamais lieu). Demande explicite utilisateur suite a une confusion
// reelle (moi-meme, 2 fois dans la meme soiree) sur l'etat "MQTT est-il
// encore actif ?" en plein diagnostic d'un gel de DMD2 -- ce genre de code
// invoquable-en-apparence-mais-mort-en-pratique s'est avere une source de
// fausses pistes concrete, pas juste theorique. Historique complet
// recuperable via git (grep "mqttSubscribeFast" dans les commits
// anterieurs a cette suppression) si MQTT devait un jour redevenir actif.


struct MqttCommand
{
  enum Type { CMD_NONE, CMD_STOP, CMD_DEFAULT, CMD_SYSTEM, CMD_GAME,
              CMD_STARTCLIP, CMD_RESUMESYS, CMD_SHOW_CONFIG, CMD_WIFI_RECOVERY, CMD_MEM_PROBE,
              CMD_REBOOT, CMD_WAITING_MQTT, CMD_BRIGHTNESS, CMD_CLOCK_PREVIEW,
              CMD_BRIGHTNESS_UP, CMD_BRIGHTNESS_DOWN,
              CMD_SCORE /* v110 -- reintroduit, voir entete changelog */ };
  Type   type;
  String arg;
  MqttCommand() : type(CMD_NONE), arg("") {}
  MqttCommand(Type t, const String &a) : type(t), arg(a) {}
};

SemaphoreHandle_t mqttCmdMutex   = nullptr;
MqttCommand       pendingCmd;
TaskHandle_t      mqttTaskHandle = nullptr;

// v144 -- wifiResetMutex : protege TOUTE sequence WiFi.disconnect()/
// WiFi.begin() contre un acces concurrent entre maintainWiFi() (tache
// loop(), coeur 1, appelee a chaque tour) et l'escalade WiFi ajoutee dans
// mqttTask() (coeur 0, voir WIFI_RESET_ESCALATION_THRESHOLD). Motif deja
// identifie et documente (v132/v133 revertes en v134, voir son
// commentaire complet pres de SUBSCRIBE_BACKOFF_MAX_MS) : ces 2 appels
// n'etaient pas thread-safe l'un envers l'autre, une collision pouvait
// corrompre l'etat interne du driver WiFi (observe : WiFi lui-meme
// decrochant en boucle serree, pire que le probleme d'origine). Cette
// fois, les 2 call sites prennent ce mutex (timeout court, non bloquant
// pour l'appelant qui abandonne simplement ce tour si l'autre l'a deja)
// avant de toucher WiFi.disconnect()/begin()/setSleep(), au lieu de
// retirer l'escalade comme l'avait fait v134.
SemaphoreHandle_t wifiResetMutex = nullptr;

// v143 -- compteur PERSISTANT (jamais remis a zero, contrairement a
// consecutiveSubscribeFailCycles/wifiDownStreak qui sont locaux a
// mqttTask() et se remettent a zero des qu'un cycle reussit) du nombre
// total de tentatives connect() depuis le boot -- objectif : distinguer
// si la rechute du blocage subscribe()/connect() (delai variable observe,
// 2026-09-02 : 16min a 72min selon les sessions) correle avec un NOMBRE de
// cycles ecoules (evocateur d'une fuite de ressource qui s'accumule a
// chaque cycle, ex. socket/fd jamais ferme) plutot qu'avec le temps reel
// ecoule (evocateur d'un facteur externe base sur une horloge -- bail
// DHCP, timeout AP, etc.). Loggue sur chaque connect() (reussi ou non) et
// sur chaque echec definitif de cycle subscribe(), voir mqttTask().
uint32_t g_totalConnectAttempts = 0;

// v142 -- BUG REEL confirme par lecture de code (DECISIONS.md, "angle mort
// du filet de securite retour playlist", 31/08 soir) : le filet
// MQTT_OFFLINE_FALLBACK_MS mesurait le temps depuis le dernier connect()
// REUSSI (lastMqttConnectedMs, local a mqttTask()), remis a zero a CHAQUE
// connect() reussi meme si les subscribe() qui suivent echouent tous en
// boucle -- dans le pattern documente (connect() reussit toutes les ~89s
// mais aucun subscribe() n'aboutit), ce chrono n'atteignait donc jamais son
// seuil, le DMD pouvant rester bloque a boucler sur un vieux marquee
// indefiniment sans jamais retomber en playlist. Fix : nouveau timestamp
// dedie a l'activite MQTT reellement UTILE (pas juste "connect() a reussi")
// -- mis a jour (a) a chaque cycle de subscribe() effectivement reussi (voir
// mqttTask(), consecutiveSubscribeFailCycles=0) et (b) a chaque message MQTT
// RECU (onMqttMessage(), preuve la plus directe que le lien fonctionne dans
// les 2 sens). Le filet (voir mqttTask()) verifie desormais ce timestamp-ci
// plutot que lastMqttConnectedMs. Global (pas local a mqttTask()) car
// onMqttMessage() doit pouvoir l'ecrire -- ecrit uniquement depuis le
// contexte de mqttTask() (mqttClient.loop() appelle onMqttMessage() de
// facon synchrone dans la meme tache, voir son appel dans mqttTask()), donc
// aucune concurrence inter-tache reelle malgre les 2 sites d'ecriture.
unsigned long g_lastMqttUsefulMs = 0;

// v96 -- BUG REEL confirme sur materiel (CMD_GAME_DEBUG_LOGS active, hash ELF
// verifie) : pendingCmd (slot unique partage par TOUTES les commandes)
// perdait silencieusement un message si un AUTRE type de commande arrivait
// avant que loop() ait consomme le precedent -- confirme en conditions
// reelles : juste apres une reconnexion MQTT, une rafale de messages retenus
// (default+system+game+game_info+ingame en <1s) faisait ecraser "game"
// (jamais consomme, aucun [DIAG] log meme avec CMD_GAME_DEBUG_LOGS actif) par
// "game_info" arrive ~0.2s plus tard -- le marquee du jeu restait donc
// bloque sur l'ecran "RB connectee" meme apres une reconnexion reussie,
// alors que les messages suivants (game_info/ingame) etaient traites
// normalement (d'ou l'overlay a jour sur un fond perime).
// Remplacer pendingCmd par une queue/tableau generique a ete deliberement
// ECARTE (voir memoire projet dev-mame-score-mqtt-bridge,
// project_marquee_heartbeat_rederivation_bug) : un tableau de flags
// "commande en attente" indexe par type (g_cmdPending[CMD_STARTCLIP]) y a
// ete fortement suspecte de corruption memoire (ecriture hors-limites
// ailleurs dans le firmware atterrissant sur cette zone adjacente), causant
// des commandes PERIMEES a se declencher en pleine partie active -- sur le
// MEME plateau heap bas (maxalloc 4596-12000) que celui observe ici, jamais
// elucide, chantier explicitement abandonne sur cette piste (v110 source
// exclu pour cette raison). Fix retenu a la place, pattern deja eprouve
// ailleurs dans ce fichier (g_noWifiRecalboxPending, g_achievementPendingShow,
// etc., de simples booleens nommes, jamais un tableau) : uniquement les 4
// commandes qui definissent "ce qui doit etre affiche" recoivent chacune sa
// PROPRE variable dediee (pas un tableau indexe par type -- 4 paires
// bool+String nommees individuellement) -- elles ne peuvent donc plus jamais
// etre ecrasees par un type de commande DIFFERENT. score/game_info/
// achievement/brightness/etc. restent sur pendingCmd (perte occasionnelle
// deja acceptee, aucun bug confirme les concernant a ce jour).
bool   g_pendingDefault   = false;
bool   g_pendingSystem    = false;  String g_pendingSystemArg = "";
bool   g_pendingGame      = false;  String g_pendingGameArg   = "";
// v178 -- INSTRUMENTATION DIAGNOSTIC (retour utilisateur : la mesure
// precedente via [DIAG] currentMode etait FAUSSE -- ce print ne sort qu'au
// DEBUT de l'iteration loop() SUIVANTE, donc apres que cette iteration-la
// ait aussi dessine sa PROPRE 1ere frame puis attende SON PROPRE fd --
// mesurait la fin de l'attente de la frame suivante, pas le delai d'affichage
// reel (qui, lui, est synchrone avec le dispatch CMD_GAME). Capture le vrai
// instant de reception ICI (handleUdpCommand(), avant tout traitement) pour
// mesurer honnetement recv->dispatch (voir le print correspondant dans
// processPendingMqttCommand()).
unsigned long g_pendingGameRecvMs = 0;
// v104 -- g_pendingIngame/g_pendingGameInfo retires (CMD_INGAME/CMD_GAME_INFO
// n'existent plus, voir suppression du sous-systeme hi-score/overlay).
//
// v122 -- marquee/cmd/ingame REABONNE (retour utilisateur : verifier la
// resynchro DMD au demarrage/reconnexion, cf. DECISIONS.md) -- MAIS sans
// raccrocher l'ancien sous-systeme overlay hi-score retire en v104 : ce
// simple booleen ne sert qu'a savoir si RB affirme etre reellement EN JEU
// au moment present (retenu, publie par marquee.sh a chaque rungame/
// endgame), pour gater CMD_DEFAULT (voir son case) et eviter de retomber en
// playlist locale sur un "default" perime/errone recu pendant qu'une vraie
// partie est en cours (bug reel identifie : marquee.sh v16 et anterieurs
// forcaient "default" sans condition dans son handler start), qui tourne a
// chaque redemarrage d'ES, y compris pendant une partie en cours -- corrige
// cote script en v17, ce flag cote DMD est une 2e ligne de defense). Pas de
// slot dedie type g_pendingGame : simple etat courant (pas une "commande a
// executer"), ecrit directement depuis onMqttMessage().
bool   g_recalboxInGame   = false;

// Pont pour web_config.h (v72) : #include "web_config.h" a lieu AVANT la
// definition du type MqttCommand/pendingCmd ci-dessus (ligne 1241) -- cette
// fonction permet au handler web /clock-preview de poser une commande
// CMD_CLOCK_PREVIEW sans exposer le type MqttCommand a web_config.h (juste
// son prototype, voir extern en tete de web_config.h).
void requestClockPreview(const String &arg)
{
  pendingCmd = MqttCommand(MqttCommand::CMD_CLOCK_PREVIEW, arg);
}

// Declaration anticipee (v72) : showClock() est definie plus bas (pres de
// loop(), son seul appelant jusqu'ici) mais processPendingMqttCommand()
// (CMD_CLOCK_PREVIEW, avant la definition dans l'ordre du fichier) doit
// desormais l'appeler aussi -- la generation automatique de prototype
// d'Arduino ne gere pas correctement l'argument par defaut ajoute a cette
// signature, d'ou cette declaration manuelle.
static bool showClock(int forceTheme = -2);
static bool decoRunWidget(int id, bool preview);   // v267 -- definie avec runDecoSequence()
static void decoScratchRelease();   // v339

#define MQTT_LOG_SIZE 10
struct MqttLogEntry { String topic; String msg; unsigned long ts; };
MqttLogEntry mqttLog[MQTT_LOG_SIZE];
int mqttLogHead  = 0;
int mqttLogCount = 0;

void mqttLogAdd(const String &topic, const String &msg)
{
  mqttLog[mqttLogHead] = { topic, msg, millis() };
  mqttLogHead = (mqttLogHead + 1) % MQTT_LOG_SIZE;
  if (mqttLogCount < MQTT_LOG_SIZE) mqttLogCount++;
}

// v155 -- endpoint HTTP /log (v153/v154, surveillance WiFi temporaire)
// RETIRE : webServer->send() ici emprunte le meme chemin d'ecriture reseau
// (NetworkClient::write(), retry interne non configurable) deja identifie
// comme source de blocage pour les pages web_config (v48-v50) ET pour le
// paquet CONNECT MQTT (PubSubClient, v152) -- voir commentaire v62 pres de
// webServer->handleClient() dans loop() : un handler HTTP qui bloque y
// bloque TOUTE l'iteration loop(), donc maintainWiFi() et
// processPendingMqttCommand() avec lui. Un client qui stagne en cours de
// reponse (WiFi degrade -- exactement le moment ou on surveillerait via cet
// endpoint) pouvait donc aggraver activement le probleme qu'il servait a
// observer. Retire le 2026-09-04 sur decision utilisateur apres cette
// analyse (deja marque a retirer avant production dans DECISIONS.md,
// avance ici). mqttLog[]/mqttLogAdd()/MQTT_LOG_SIZE conserves (utiles
// independamment, purement passifs -- aucun cout reseau).

// --------------------------------------------------
// Helpers
// --------------------------------------------------
String getPlaylistLabel()
{
  String label = playlistName;
  int slash = label.lastIndexOf('/'); if (slash >= 0) label = label.substring(slash + 1);
  int dot   = label.lastIndexOf('.'); if (dot > 0)   label = label.substring(0, dot);
  label.trim();
  if (label.length() == 0) label = "UNKNOWN";
  return label;
}

String fitLabel(String s, int maxChars)
{
  s.trim();
  if ((int)s.length() <= maxChars) return s;
  if (maxChars <= 3) return s.substring(0, maxChars);
  return s.substring(0, maxChars - 3) + "...";
}

String extractField(const String &msg, const String &key)
{
  int idx = msg.indexOf(key + "="); if (idx < 0) return "";
  int start = idx + key.length() + 1;
  int end   = msg.indexOf(' ', start); if (end < 0) end = msg.length();
  return msg.substring(start, end);
}

// --------------------------------------------------
// Affichage
// --------------------------------------------------
// v244 -- mode mise a jour OTA : libere les tampons DMA du panneau (~35-40 Ko de DRAM) AVANT la poignee de main TLS (comme RetroPixelLED-Lite, dont l'OTA
// s'execute avant la creation de `display`). Le DMD n'affiche plus rien jusqu'au redemarrage, qui ne tarde jamais.
void otaReleaseDisplay()
{
  if (!display) return;
  display->stopDMAoutput();
  delete display;
  display = nullptr;
}

void showMessage(const String &line1, const String &line2, uint16_t color = 0xFFE0)
{
  if (!display) return;   // v244 -- panneau libere par otaReleaseDisplay()
  display->clearScreen(); display->setTextWrap(false); display->setTextSize(1);
  display->setTextColor(color);
  display->setCursor(1, 6);  display->print(line1);
  display->setCursor(1, 18); display->print(line2);
}

void showPlaylistInfoScreen()
{
  display->clearScreen(); display->setTextWrap(false); display->setTextSize(1);
  display->setTextColor(display->color565(235, 235, 235));
  display->setCursor(1, 5);  display->print(fitLabel(getPlaylistLabel(), 18));
  display->setTextColor(display->color565(255, 210, 70));
  display->setCursor(1, 18); display->print(String(gifCount) + " GIFS");
}

void drawWifiIconSmall(int x, int y, uint16_t color)
{
  display->drawPixel(x+4,y+8,color); display->drawLine(x+2,y+6,x+6,y+6,color);
  display->drawPixel(x+1,y+4,color); display->drawPixel(x+7,y+4,color);
  display->drawLine(x+2,y+3,x+6,y+3,color);
  display->drawPixel(x+0,y+1,color); display->drawPixel(x+8,y+1,color);
  display->drawLine(x+1,y+0,x+7,y+0,color);
}

void drawBluetoothIconSmall(int x, int y, uint16_t color)
{
  display->drawLine(x+4,y+0,x+4,y+8,color);
  display->drawLine(x+4,y+4,x+7,y+1,color); display->drawLine(x+4,y+0,x+7,y+3,color);
  display->drawLine(x+4,y+4,x+7,y+7,color); display->drawLine(x+4,y+8,x+7,y+5,color);
  display->drawLine(x+1,y+2,x+4,y+4,color); display->drawLine(x+1,y+6,x+4,y+4,color);
}

void showWifiStatusScreen(const String &line1, const String &line2, uint16_t color)
{
  display->clearScreen(); display->setTextWrap(false); display->setTextSize(1);
  drawWifiIconSmall(3, 10, color); display->setTextColor(color);
  display->setCursor(18, 6);  display->print(line1);
  display->setCursor(18, 18); display->print(line2);
}

void showBluetoothStatusScreen(bool enabled)
{
  uint16_t color = enabled ? display->color565(80,170,255) : display->color565(255,0,0);
  display->clearScreen(); display->setTextWrap(false); display->setTextSize(1);
  drawBluetoothIconSmall(3,10,color); display->setTextColor(color);
  display->setCursor(18, 6);  display->print("BT");
  display->setCursor(18, 18); display->print(enabled ? "ON" : "OFF");
}

void drawHourglassTallFancy(int x, int y, int w, int h, uint8_t phase)
{
  uint16_t borderOuter=display->color565(60,90,130);
  uint16_t borderInner=display->color565(170,220,255);
  uint16_t capColor   =display->color565(110,150,200);
  uint16_t sandColor  =display->color565(255,210,70);
  uint16_t sandGlow   =display->color565(255,235,140);
  uint16_t shadowColor=display->color565(25,30,40);

  int cx=x+w/2, topY=y, botY=y+h-1, neckY=y+h/2;
  display->drawRect(x,y,w,h,borderOuter);
  display->drawRect(x+1,y+1,w-2,h-2,shadowColor);
  display->drawLine(x+3,topY+3,x+w-4,topY+3,capColor);
  display->drawLine(x+3,botY-3,x+w-4,botY-3,capColor);
  display->drawLine(x+4,topY+4,cx,neckY-1,borderInner);
  display->drawLine(x+w-5,topY+4,cx,neckY-1,borderInner);
  display->drawLine(cx,neckY+1,x+4,botY-4,borderInner);
  display->drawLine(cx,neckY+1,x+w-5,botY-4,borderInner);

  int topFill,bottomFill;
  switch(phase&7){
    case 0:topFill=10;bottomFill=2;break; case 1:topFill=9;bottomFill=3;break;
    case 2:topFill=8;bottomFill=4;break;  case 3:topFill=7;bottomFill=5;break;
    case 4:topFill=6;bottomFill=6;break;  case 5:topFill=5;bottomFill=7;break;
    case 6:topFill=4;bottomFill=8;break;  default:topFill=3;bottomFill=9;break;
  }
  int topBaseY=max(neckY-topFill,topY+5);
  display->fillTriangle(x+6,topBaseY,x+w-7,topBaseY,cx,neckY-2,sandColor);
  display->drawLine(x+7,topBaseY+1,x+w-8,topBaseY+1,sandGlow);
  int bottomApexY=min(neckY+bottomFill,botY-5);
  display->fillTriangle(x+6,botY-5,x+w-7,botY-5,cx,bottomApexY,sandColor);
  display->drawLine(x+7,botY-6,x+w-8,botY-6,sandGlow);

  uint8_t sm=phase&7;
  if(sm==0||sm==4){display->drawPixel(cx,neckY-1,sandGlow);display->drawPixel(cx,neckY,sandColor);display->drawPixel(cx,neckY+1,sandColor);display->drawPixel(cx,neckY+2,sandGlow);}
  else if(sm==1||sm==5){display->drawPixel(cx,neckY-1,sandGlow);display->drawPixel(cx,neckY,sandColor);display->drawPixel(cx,neckY+1,sandGlow);}
  else if(sm==2||sm==6){display->drawPixel(cx,neckY,sandColor);display->drawPixel(cx,neckY+1,sandGlow);}
  else{display->drawPixel(cx,neckY-1,sandColor);display->drawPixel(cx,neckY,sandGlow);display->drawPixel(cx,neckY+1,sandColor);}

  if((phase&1)==0) display->drawPixel(cx-1,bottomApexY+1,sandGlow);
  else             display->drawPixel(cx+1,bottomApexY+1,sandGlow);
}

// Petit sablier anime, coin superieur droit -- utilise pendant le boot quand
// info=0 (masque les ecrans de statut habituels: brightness, wifi, ntp...).
static void bootHourglassTick()
{
  static uint8_t frame = 0;
  drawHourglassTallFancy(108, 1, 16, 16, frame++);
}

void showLoadingHourglass(int count)
{
  static uint8_t frame=0; frame++;
  display->clearScreen(); display->setTextWrap(false); display->setTextSize(1);
  display->setTextColor(display->color565(235,235,235));
  display->setCursor(2,3);  display->print("GIFS");
  display->setTextColor(display->color565(255,210,70));
  display->setCursor(2,13); display->print(count);
  display->setTextColor(display->color565(150,200,255));
  display->setCursor(2,24); display->print(fitLabel(getPlaylistLabel(),7));
  drawHourglassTallFancy(44,1,18,30,frame);
}

// --------------------------------------------------
// Bluetooth
// --------------------------------------------------
// v244 -- Bluetooth classique RETIRE (OTA). Les cles bluetooth_enabled / bluetooth_name restent lues et reecrites (config.ini) mais n'ont plus aucun effet.
// La memoire du controleur BT (~60 Ko de DRAM) est rendue par le core Arduino quand aucun code Bluetooth n'est lie (verifie par la mesure du tas au boot).

// --------------------------------------------------
// PNG â€” libere le cache bigramme avant de decoder
// pour donner la RAM a pngle
// --------------------------------------------------
void pngleDrawCallback(pngle_t *pngle, uint32_t x, uint32_t y,
                       uint32_t w, uint32_t h, const uint8_t rgba[4])
{
  (void)pngle; (void)w; (void)h;
  if ((int)x >= (PANEL_RES_X * PANEL_CHAIN) || (int)y >= PANEL_RES_Y) return;
  display->drawPixel((int)x, (int)y, display->color565(rgba[0], rgba[1], rgba[2]));
}

static void logHeapCaps(const char *where)
{
  // largest free block in bytes (avoids confusion with total freeHeap)
  size_t largest8bit   = heap_caps_get_largest_free_block(MALLOC_CAP_8BIT);
  size_t largestInt    = heap_caps_get_largest_free_block(MALLOC_CAP_INTERNAL);
  size_t largestSpiRam = heap_caps_get_largest_free_block(MALLOC_CAP_SPIRAM);

  Serial.println(String("[HEAP] ") + where +
                 " freeHeap=" + String(ESP.getFreeHeap()) +
                 " maxAlloc=" + String(ESP.getMaxAllocHeap()) +
                 " largest8bit=" + String((uint32_t)largest8bit) +
                 " largestInternal=" + String((uint32_t)largestInt) +
                 " psramFound=" + String(psramFound() ? "1" : "0") +
                 " freePsram=" + String(ESP.getFreePsram()) +
                 " largestSpiram=" + String((uint32_t)largestSpiRam));
}

static const int RAW565_W = PANEL_RES_X * PANEL_CHAIN; // 128
static const int RAW565_H = PANEL_RES_Y;               // 32

// ============================================
// safe-modify â€” Historique des modifications
// ============================================
// Version actuelle : v4
//
// v4 - 2026-07-28 - BRANCHE DEV : gifPlayFrameCompat()/openNextGif() (lecture
//   de frame/transition entre GIFs) protegees par une tentative NON bloquante
//   de sdAccessMutex -- une generation de playlist tourne desormais sur sa
//   propre tache FreeRTOS et peut tenir ce mutex plusieurs secondes sur un
//   dossier a lenteur SD localisee ; loop() ne doit jamais l'attendre de
//   facon bloquante (degrade gracieusement : frame maintenue a l'identique /
//   nouvelle tentative au tour suivant). Voir web_config.h (playlistGenTask()).
//
// v3 - 2026-06-29 - Correction freeze playlist: skipRawPack dans openGif()
// v2 â€” 2026-06-24 â€” Ajout sous-dossiers alphabÃ©tiques pour rÃ©soudre le ralentissement FAT32 sur 800+ fichiers (flag L). alphaSubdirPath() insÃ¨re un sous-dossier A..Z/# dans le chemin. drawRaw565() et openGif() tentent le sous-dossier en prioritÃ©.
// v1 â€” 2026-06-10 â€” CrÃ©ation initiale
// ============================================

static String pngToRaw565Path(const String &pngPath)
{
  if (pngPath.length() >= 4 && pngPath.endsWith(".png"))
    return pngPath.substring(0, pngPath.length() - 4) + ".raw565";
  // v93 -- BUG REEL confirme sur materiel : cette fonction est censee
  // recevoir un chemin .png, mais currentPngPath peut parfois deja contenir
  // un chemin .raw565 (ex. DEFAULT_RAW565_PATH, pose par CMD_WAITING_MQTT
  // comme placeholder "informatif" puis relu a tort par un redessin force,
  // cf. endOverlay()) -- l'ancien comportement (retourner pngPath+".raw565"
  // sans condition) produisait alors un chemin double-extension du genre
  // "default.raw565.raw565", forcement introuvable (log [PNG-RAW] MISSING),
  // qui declenchait toute une chaine de repli (~800ms perdus, tentative de
  // decodage PNG sur un fichier qui n'en est pas un) avant de se rattraper.
  // Fix : idempotent, ne rajoute jamais ".raw565" si deja present.
  if (pngPath.endsWith(".raw565")) return pngPath;
  return pngPath + ".raw565";
}

// --------------------------------------------------
// Sous-dossiers alphabÃ©tiques A..Z et #
// InsÃ¨re un sous-dossier dans le chemin pour diviser
// les gros rÃ©pertoires (800+ fichiers) en 27 petits.
//
// Exemples:
//   "/systems/nes/zeld.raw565"  -> "/systems/nes/Z/zeld.raw565"
//   "/systems/nes/alex.raw565"  -> "/systems/nes/A/alex.raw565"
//   "/systems/nes/123.raw565"   -> "/systems/nes/#/123.raw565"
//   "/systems/_defaults/nes.raw565" -> inchangÃ© (pas de sous-dossier pour _defaults)
//
// La fonction garde le chemin plat si le sous-dossier
// n'existe pas (compatibilitÃ© ascendante).
// --------------------------------------------------
static String alphaSubdirPath(const String &path)
{
  // Ne pas toucher Ã  _defaults/
  if (path.indexOf("/_defaults/") >= 0) return path;

  int lastSlash = path.lastIndexOf('/');
  if (lastSlash < 0) return path;

  String dir   = path.substring(0, lastSlash);
  String fname = path.substring(lastSlash + 1);
  if (fname.length() == 0) return path;

  char first = (char)toupper((unsigned char)fname.charAt(0));
  String subdir;
  if (isAlpha(first)) {
    subdir = String(first);
  } else {
    subdir = "#";
  }

  return dir + "/" + subdir + "/" + fname;
}

// v202 - 2026-09-12 - safe-modify - Reduction du nombre d'appels SD.open()
// (retour utilisateur : "un moyen de prevenir ou de rattraper ce type de
// crash ?", option 3 -- moins d'allocations make_shared<VFSFileImpl> au
// total sur la duree = moins d'occasions de collision avec une allocation
// WiFi/lwIP concurrente, meme si ca n'aurait PAS empeche le crash reel
// observe sur mame/zeropnt2 cette session, celui-ci ayant frappe sur
// l'ouverture NECESSAIRE, pas une tentative de repli redondante -- voir
// DECISIONS.md). openGifImpl() tentait TOUJOURS sous-dossier alphabetique
// PUIS repli plat, dans cet ordre fixe, pour CHACUN des 3 fichiers
// (probe .gif, .raw565pack, .meta) -- soit jusqu'a 6 SD.open() par
// changement de jeu dans le pire cas. Or la convention sous-dossier/plat
// est une caracteristique de LA CARTE SD ENTIERE (alphaSubdirPath() ne
// depend que du 1er caractere du nom de fichier, pas du systeme) --
// une fois determinee par un premier succes, elle reste valable pour tous
// les fichiers suivants. g_sdSubdirPreference (globale, init a true =
// comportement historique inchange par defaut) memorise le dernier
// choix gagnant et est tentee EN PREMIER a chaque appel -- la tentative
// perdante n'est retentee que si la preference se revele fausse (bascule
// de carte SD a chaud, cas limite). Reduit le nombre moyen d'appels
// SD.open() par changement de jeu de ~6 a ~3 dans le cas normal (la carte
// utilise une seule convention, coherente sur tous ses fichiers).
static bool g_sdSubdirPreference = true;

static File openWithSubdirPreference(const String &subPath, const String &flatPath)
{
  File f;
  if (g_sdSubdirPreference)
  {
    f = SD.open(subPath.c_str(), FILE_READ);
    if (!f)
    {
      f = SD.open(flatPath.c_str(), FILE_READ);
      if (f) g_sdSubdirPreference = false;
    }
  }
  else
  {
    f = SD.open(flatPath.c_str(), FILE_READ);
    if (!f)
    {
      f = SD.open(subPath.c_str(), FILE_READ);
      if (f) g_sdSubdirPreference = true;
    }
  }
  return f;
}

static uint16_t *raw565FullBuf = nullptr;

// CMD_GAME_MIN_HEAP_FOR_FILE_OPEN deplacee plus haut dans le fichier en v81
// (2026-08-17) -- voir sa declaration pres de loadBigramTable(), qui en a
// desormais besoin AVANT ce point du fichier (variable globale, pas de
// forward-declaration possible contrairement aux fonctions).

// Cache RAM du fallback /systems/_defaults/default.raw565 (8KB)
static uint16_t *defaultRaw565Buf = nullptr;
static bool defaultRaw565Cached = false;
static const char *DEFAULT_RAW565_PATH = "/systems/_defaults/default.raw565";
// v107 -- animation "coupe-circuit anti-rafale" (voir memoire projet) :
// raw565pack dedie, fixe, pre-fabrique (statique/interference CRT), affiche
// en boucle pendant une rafale de navigation cote RB (marquee.sh) au lieu de
// laisser le dernier marquee reel fige. Chemin fixe sous _defaults (pas de
// sous-dossier alphabetique, meme convention que default.raw565) -- fichier
// a copier manuellement sur la carte SD (voir memoire projet pour le detail
// de generation de l'asset).
// v108 -- BUG REEL corrige AVANT tout test materiel (relecture ouGifImpl()
// suite a une question utilisateur) : ce chemin doit se terminer en ".gif",
// meme si aucun .gif reel n'existe. openGif()/openGifImpl() derive TOUJOURS
// les noms reels via gifToRaw565PackPath()/gifToRaw565MetaPath(), qui font
// une simple substitution de suffixe ".gif"->".raw565pack"/".meta" ; sans
// suffixe ".gif" en entree elles concatenent au lieu de substituer, ce qui
// cherchait a tort "_shuffle.raw565pack.raw565pack" / ".raw565pack.meta"
// (fichiers inexistants) au lieu de "_shuffle.raw565pack" / "_shuffle.meta"
// (fichiers reels). L'ouverture raw565pack echouait alors systematiquement,
// et comme _defaults est "raw-only strict" (refus sans fallback .gif, voir
// openGifImpl()), le tout aurait echoue silencieusement. Meme convention
// que partout ailleurs dans ce fichier (ex: openGif(gameGif, ...)) : le
// nom en .gif est une simple cle, jamais lu directement hors mode playlist.
static const char *SHUFFLE_GIF_PATH = "/systems/_defaults/_shuffle.gif";
// v109 -- desactivation demandee (2026-08-19) : test en cours pour isoler
// si le rc=-4 (chasse depuis plusieurs sessions) revient a vitesse de
// defilement max SANS aucune protection anti-rafale (ni cote RB -- voir
// marquee.sh v11, BURST_THRESHOLD releve a 50 -- ni cote firmware), main-
// tenant que l'overclock RPi5 suspecte comme cause principale a ete retire
// (voir memoire projet). Code garde intact (meme motif que
// CMD_GAME_DEBUG_LOGS) -- juste desactive, pas retire, reactivable en un
// mot (repasser a true) si le test tourne mal.
// v121 -- REACTIVATION (2026-08-22) : marquee.sh v13 remet le coupe-circuit
// anti-rafale en service cote RB (BURST_THRESHOLD=10, rc=-4 confirme sans
// lien avec ce mecanisme, voir memoire projet) et publie donc de nouveau
// "!SHUFFLE" en rafale. Laisser ce flag a false pendant que le script
// publiait "!SHUFFLE" reproduisait exactement l'echec predit par le
// commentaire ci-dessous (sysName=romName="!SHUFFLE" -> systeme introuvable
// -> echec silencieux) : ecran noir signale par l'utilisateur au lieu du
// GIF shuffle attendu.
const bool SHUFFLE_ENABLED = true;

static bool ensureDefaultRaw565Cached()
{
  if (defaultRaw565Cached) return true;

  // Diagnostic ajoute (bug remonte : ecran DMD noir/vide apres
  // CMD_WAITING_MQTT) -- cette fonction etait entierement silencieuse sur
  // ses 3 chemins d'echec, impossible de savoir depuis le log lequel se
  // produisait.
  const size_t totalBytes = (size_t)RAW565_W * (size_t)RAW565_H * sizeof(uint16_t);
  if (!defaultRaw565Buf)
  {
    defaultRaw565Buf = (uint16_t*)malloc(totalBytes);
    if (!defaultRaw565Buf) { Serial.println("[CACHE] default.raw565 malloc FAIL"); return false; }
  }

  File f = SD.open(DEFAULT_RAW565_PATH, FILE_READ);
  if (!f) { Serial.println("[CACHE] default.raw565 open FAIL " + String(DEFAULT_RAW565_PATH)); return false; }

  size_t gotAll = f.read((uint8_t*)defaultRaw565Buf, totalBytes);
  f.close();

  if (gotAll != totalBytes) { Serial.println("[CACHE] default.raw565 read incomplete " + String(gotAll) + "/" + String(totalBytes)); return false; }

  defaultRaw565Cached = true;
  return true;
}

static bool drawDefaultRaw565Cached()
{
  if (!ensureDefaultRaw565Cached()) return false;

  for (int y = 0; y < RAW565_H; y++)
    display->drawRGBBitmap(0, y, defaultRaw565Buf + (size_t)y * RAW565_W, RAW565_W, 1);

  return true;
}

// v233/v238 -- index de logos (_index.bin : hash FNV-1a 32 bits tries, 4 o par logo) : hash, recherche, chargement.
static uint32_t themeHash(const String &s)
{
  uint32_t h = 2166136261u;
  for (unsigned i = 0; i < s.length(); i++) { h ^= (uint8_t)tolower((unsigned char)s[i]); h *= 16777619u; }
  return h;
}

// true = le logo peut exister (pas d'index => on ne sait pas => on essaie)
static bool idxHas(const uint32_t *idx, uint16_t n, const String &sys)
{
  if (!idx) return true;
  const uint32_t h = themeHash(sys);
  int lo = 0, hi = (int)n - 1;
  while (lo <= hi) { const int mid = (lo + hi) / 2; if (idx[mid] == h) return true; if (idx[mid] < h) lo = mid + 1; else hi = mid - 1; }
  return false;
}

// Charge un _index.bin (allocation ponctuelle, froide) ; nullptr si absent / illisible / tas insuffisant (v235 : seuil taille + 2048).
static uint32_t *loadIdxFile(const String &path, uint16_t &count)
{
  count = 0;
  File f = SD.open(path.c_str(), FILE_READ);
  if (!f) return nullptr;
  const size_t sz = f.size();
  uint32_t *buf = nullptr;
  if (sz >= 4 && sz <= 8192 && (sz % 4) == 0 && ESP.getMaxAllocHeap() >= sz + 2048)
  {
    buf = (uint32_t*)malloc(sz);
    if (buf && f.read((uint8_t*)buf, sz) == sz) count = (uint16_t)(sz / 4);
    else if (buf) { free(buf); buf = nullptr; }
  }
  f.close();
  return buf;
}

// v238 -- LANGUE des images par defaut : /systems/_defaults/<langue>/<nom>.raw565 (fr, es...) cherche AVANT /systems/_defaults/<nom>.raw565.
static String g_defLang = "";                 // "" = base (anglais)
static bool g_defLangDirOk = false;
static uint32_t *g_defLangIdx = nullptr;
static uint16_t g_defLangIdxCount = 0;
static String g_defLangRequested = "";

static void defaultsLangSelect(const String &lang)
{
  if (lang == g_defLangRequested) return;
  g_defLangRequested = lang;
  if (g_defLangIdx) { free(g_defLangIdx); g_defLangIdx = nullptr; g_defLangIdxCount = 0; }
  g_defLang = ""; g_defLangDirOk = false;
  if (lang.length() != 2 || lang == "en") { Serial.println("[LANG] images par defaut : base (anglais)"); return; }
  const String dir = "/systems/_defaults/" + lang;
  File d = SD.open(dir.c_str());
  const bool ok = d && d.isDirectory();
  if (d) d.close();
  if (!ok) { Serial.println("[LANG] " + dir + " absent de la SD -> images par defaut en anglais"); return; }
  g_defLang = lang; g_defLangDirOk = true;
  g_defLangIdx = loadIdxFile(dir + "/_index.bin", g_defLangIdxCount);
  Serial.println("[LANG] images par defaut : " + lang + (g_defLangIdx ? String(" (index ") + String(g_defLangIdxCount) + ")" : String(" (sans index)")));
}

// Chemin langue d'un /systems/_defaults/<nom>.raw565 ("" = non applicable / absent de l'index). default.raw565 et les fichiers "_*" ne sont jamais traduits.
static String defaultsLangPath(const String &rawPath)
{
  if (!g_defLangDirOk) return "";
  static const char *P = "/systems/_defaults/";
  if (!rawPath.startsWith(P) || !rawPath.endsWith(".raw565")) return "";
  const String name = rawPath.substring(strlen(P));
  if (name.length() == 0 || name.indexOf('/') >= 0 || name.charAt(0) == '_' || name == "default.raw565") return "";
  if (!idxHas(g_defLangIdx, g_defLangIdxCount, name.substring(0, name.length() - 7))) return "";
  return String(P) + g_defLang + "/" + name;
}

static bool drawRaw565(const String &rawPath)
{
  // Garde-fou heap bas (2026-08-09, v62) -- CENTRALISE ici plutot qu'au
  // niveau de chaque appelant : un crash reel confirme (abort() dans
  // make_shared<VFSFileImpl>, RecalBox_DMD.ino:2197 avant ce fix) est
  // survenu via l'appel PAR LE MASK SYSTEME (CMD_GAME, "maskRaw565" avant
  // meme la logique 'B'/'g'/'p' plus bas dans la meme fonction) -- un site
  // d'appel non couvert par le garde-fou v60/v61 (qui ne protegeait que le
  // dispatch 'B'/'g'/'p'). drawRaw565() a plusieurs appelants (mask
  // systeme, repli 'B', repli 'g' apres echec raw565pack) -- verifier ici,
  // une seule fois, protege TOUS les appelants au lieu de dupliquer la
  // verification a chaque site (et d'en oublier). Tous les appelants
  // existants geraient deja un retour false gracieusement (voir leurs
  // branches "else" respectives), donc aucun changement de comportement
  // cote appelant necessaire.
  if (ESP.getMaxAllocHeap() < CMD_GAME_MIN_HEAP_FOR_FILE_OPEN) {
    Serial.println("[PNG-RAW] drawRaw565 heap trop bas (maxalloc=" + String(ESP.getMaxAllocHeap())
                   + ") -> abandon avant open t=" + String(millis()));
    return false;
  }
  // Essayer d'abord le chemin avec sous-dossier alphabÃ©tique
  String subPath = alphaSubdirPath(rawPath);
  File f;
  const String langPath = defaultsLangPath(rawPath);          // v238 : traduction de l'image par defaut (langue de la Recalbox)
  if (langPath.length()) f = SD.open(langPath.c_str(), FILE_READ);
  if (!f) f = SD.open(subPath.c_str(), FILE_READ);

  // v233 -- ne retente pas le MEME chemin (alphaSubdirPath() renvoie le chemin inchange pour _defaults : un echec coutait 2 lectures complete du dossier).
  // Si le sous-dossier n'existe pas, essayer le chemin plat (compatibilitÃ© ascendante)
  if (!f && subPath != rawPath) {
    f = SD.open(rawPath.c_str(), FILE_READ);
  }
  if (!f) return false;

  const size_t rowBytes   = (size_t)RAW565_W * sizeof(uint16_t);
  const size_t totalBytes = rowBytes * (size_t)RAW565_H;

  // 1 seul gros read au lieu de 32 reads: Ã©vite le jitter SD.
  if (!raw565FullBuf)
  {
    raw565FullBuf = (uint16_t*)malloc(totalBytes);
    if (!raw565FullBuf)
    {
      // fallback: ancien comportement (lecture ligne par ligne)
      uint16_t row[RAW565_W];
      for (int y = 0; y < RAW565_H; y++)
      {
        size_t got = f.read((uint8_t*)row, rowBytes);
        if (got != rowBytes)
        {
          f.close();
          return false;
        }
        display->drawRGBBitmap(0, y, row, RAW565_W, 1);
      }
      f.close();
      return true;
    }
  }

  size_t gotAll = f.read((uint8_t*)raw565FullBuf, totalBytes);
  if (gotAll != totalBytes)
  {
    f.close();
    return false;
  }

  for (int y = 0; y < RAW565_H; y++)
    display->drawRGBBitmap(0, y, raw565FullBuf + (size_t)y * RAW565_W, RAW565_W, 1);

  f.close();
  return true;
}

bool drawPng(const String &path)
{
  if (nextGifFile)   { nextGifFile.close();   nextGifFile   = File(); }
  if (idxFileHandle) { idxFileHandle.close();  idxFileHandle = File(); }

  // 1) Tentative rapide: afficher *.raw565 si prÃ©sent
  String raw565Path = pngToRaw565Path(path);
  Serial.println("[PNG-RAW] drawRaw565 try raw565=" + raw565Path + " t=" + String(millis()));
  bool rawDrawn = drawRaw565(raw565Path);
  Serial.println(String("[PNG-RAW] drawRaw565 done raw565=") + raw565Path + " ok=" + (rawDrawn ? "1" : "0") + " t=" + String(millis()));

  if (rawDrawn)
  {
    Serial.println("[PNG-RAW] OK path=" + path + " raw565=" + raw565Path + " t=" + String(millis()));
    return true;
  }

  Serial.println("[PNG-RAW] MISSING raw565 path=" + path + " raw565=" + raw565Path);

  // 2) DÃ©terminer si le systÃ¨me est "L" (lenteur) ou "N" (rapide)
  auto extractSysNameFromSystemsPath=[&](const String &p)->String{
    if(!p.startsWith("/systems/")) return "";
    if(p.startsWith("/systems/_defaults/")) return "";
    int s0 = String("/systems/").length();
    int slash = p.indexOf('/', s0);
    if(slash < 0) return "";
    return p.substring(s0, slash);
  };

  String sysName = extractSysNameFromSystemsPath(path);

  // Bucket derive du nom de fichier (dernier segment de path, avec ou
  // sans extension -- seule la 1ere lettre compte) : flag lent par
  // sous-dossier alphabetique au lieu de par systeme entier (chantier
  // "bucket").
  int lastSlashForBucket = path.lastIndexOf('/');
  String fnameForBucket = (lastSlashForBucket >= 0) ? path.substring(lastSlashForBucket + 1) : path;
  char bucketLetter = bucketLetterForFilename(fnameForBucket);
  char slowFlag = sysBucketSlowFlag(sysName, bucketLetter);
  bool isSlow = (slowFlag == 'L' || slowFlag == 'l');

  Serial.println("[PNG-RAW] missing raw -> sysName=" + sysName + " bucket=" + String(bucketLetter) + " slowFlag=" + String(slowFlag) + " isSlow=" + String(isSlow));

  // 3) fallback "toujours rÃ©actif" si systÃ¨me lent: on n'essaie pas de dÃ©coder PNG
  String defPng = "/systems/_defaults/default.png";
  String defRaw565Path = pngToRaw565Path(defPng);

  if (isSlow)
  {
    Serial.println("[PNG-RAW] slow system -> fallback default raw drawRaw565 start defRaw565=" + defRaw565Path + " t=" + String(millis()));
    if(drawDefaultRaw565Cached())
    {
      Serial.println("[PNG-RAW] FALLBACK " + defRaw565Path + " (slow skip png decode) for missing raw565 path=" + path + " t=" + String(millis()));
      return true;
    }
    Serial.println("[PNG-RAW] fallback default raw drawRaw565 failed defRaw565=" + defRaw565Path + " t=" + String(millis()));
    return false;
  }

  // 4) SystÃ¨me rapide: on tente de dÃ©coder le PNG (si SD.open Ã©choue -> fallback default raw)
  freeBigramAll();

  if (nextGifFile)   { nextGifFile.close();   nextGifFile   = File(); }
  if (idxFileHandle) { idxFileHandle.close();  idxFileHandle = File(); }

  Serial.println("[PNG-RAW] fast system -> try png decode start path=" + path + " t=" + String(millis()));
  File f = SD.open(path.c_str(), FILE_READ);
  if (!f)
  {
    Serial.println("[PNG-RAW] fast system -> SD.open png failed, fallback default raw start defRaw565=" + defRaw565Path + " t=" + String(millis()));
    if(drawDefaultRaw565Cached())
    {
      Serial.println("[PNG-RAW] FALLBACK " + defRaw565Path + " (SD.open png failed) for path=" + path + " t=" + String(millis()));
      return true;
    }
    Serial.println("[PNG-RAW] fallback default raw drawRaw565 failed defRaw565=" + defRaw565Path + " t=" + String(millis()));
    return false;
  }

  pngle_t *pngle = pngle_new();
  if (!pngle)
  {
    f.close();
    Serial.println("[PNG-RAW] fast system -> pngle_new failed, fallback default raw start defRaw565=" + defRaw565Path + " t=" + String(millis()));
    if(drawDefaultRaw565Cached())
    {
      Serial.println("[PNG-RAW] FALLBACK " + defRaw565Path + " (pngle_new failed) for path=" + path + " t=" + String(millis()));
      return true;
    }
    Serial.println("[PNG-RAW] fallback default raw drawRaw565 failed defRaw565=" + defRaw565Path + " t=" + String(millis()));
    return false;
  }

  pngle_set_draw_callback(pngle, pngleDrawCallback);

  uint8_t buf[256];
  bool ok = true;
  while (f.available())
  {
    int len = f.read(buf, sizeof(buf));
    if (len <= 0) break;
    if (pngle_feed(pngle, buf, len) < 0) { ok = false; break; }
  }

  pngle_destroy(pngle);
  f.close();

  if (!ok)
  {
    Serial.println("[PNG-RAW] fast system -> png decode failed, fallback default raw start defRaw565=" + defRaw565Path + " t=" + String(millis()));
    if(drawDefaultRaw565Cached())
    {
      Serial.println("[PNG-RAW] FALLBACK " + defRaw565Path + " (png decode failed) for path=" + path + " t=" + String(millis()));
      return true;
    }
    Serial.println("[PNG-RAW] fallback default raw drawRaw565 failed defRaw565=" + defRaw565Path + " t=" + String(millis()));
    return false;
  }

  Serial.println("[PNG-RAW] fast system -> png decode OK path=" + path + " t=" + String(millis()));
  return true;
}

// --------------------------------------------------
// PNG async (systemes "L") -> decode en tÃ¢che vers buffer RGB565
// puis blit depuis loop()
// --------------------------------------------------
static const int PNG_ASYNC_FB_W = 64 * 2; // PANEL_RES_X * PANEL_CHAIN = 128
static const int PNG_ASYNC_FB_H = 32;     // PANEL_RES_Y = 32
static const int PNG_ASYNC_FB_PIXELS = PNG_ASYNC_FB_W * PNG_ASYNC_FB_H;

static inline void pngleAsyncDrawCallback(pngle_t *p, uint32_t x, uint32_t y,
                                           uint32_t w, uint32_t h, const uint8_t rgba[4])
{
  (void)p; (void)w; (void)h;
  if (!pngAsyncFb) return;
  if (x >= (uint32_t)PNG_ASYNC_FB_W || y >= (uint32_t)PNG_ASYNC_FB_H) return;
  // RGB565
  uint8_t r = rgba[0], g = rgba[1], b = rgba[2];
  uint16_t rgb565 = (uint16_t)(((r & 0xF8) << 8) | ((g & 0xFC) << 3) | (b >> 3));
  pngAsyncFb[y * PNG_ASYNC_FB_W + x] = rgb565;
}

static void blitPngAsyncFbToDisplay()
{
  if (!pngAsyncFb) return;
  // blit ligne par ligne (Ã©vite grosse allocation temporaire)
  for (int y = 0; y < PNG_ASYNC_FB_H; y++)
  {
    display->drawRGBBitmap(0, y, pngAsyncFb + (size_t)y * PNG_ASYNC_FB_W, PNG_ASYNC_FB_W, 1);
  }
}

static void pngAsyncDecodeTask(void *param)
{
  (void)param;

  uint32_t reqId = asyncPngActiveRequestId;
  String pathLocal = asyncPngPath;

  // reset
  asyncPngReady = false;
  asyncPngInProgress = true;

  Serial.println("[PNG-ASYNC] start reqId=" + String(reqId) + " path=" + pathLocal);
  Serial.println("[PNG-ASYNC] stackHighWater=" + String(uxTaskGetStackHighWaterMark(nullptr))
                 + " freeHeap=" + String(ESP.getFreeHeap()));

  // init buffer
  if (!pngAsyncFb)
  {
    pngAsyncFbPixels = PNG_ASYNC_FB_PIXELS;
    pngAsyncFb = (uint16_t*)malloc(pngAsyncFbPixels * sizeof(uint16_t));
  }

  if (!pngAsyncFb)
  {
    Serial.println("[PNG-ASYNC] malloc pngAsyncFb failed reqId=" + String(reqId)
                   + " freeHeap=" + String(ESP.getFreeHeap()));
    asyncPngInProgress = false;
    asyncPngReady = false;
    vTaskDelete(nullptr);
    return;
  }

  // DÃ©codage
  File f = SD.open(pathLocal);
  if (!f)
  {
    Serial.println("[PNG-ASYNC] SD.open failed reqId=" + String(reqId) + " path=" + pathLocal);
    asyncPngInProgress = false;
    asyncPngReady = false;
    vTaskDelete(nullptr);
    return;
  }

  // IMPORTANT: libÃ©rer la RAM AVANT de crÃ©er pngle (comme drawPng)
  // drawPng ferme aussi les fichiers pour maximiser le heap.
  freeBigramAll();

  if (nextGifFile)   { nextGifFile.close();   nextGifFile = File(); }
  if (idxFileHandle) { idxFileHandle.close();  idxFileHandle = File(); }

  Serial.println("[PNG-ASYNC] before pngle_new freeHeap=" + String(ESP.getFreeHeap()));
  Serial.println("[PNG-ASYYNC] largest8bit=" + String((uint32_t)heap_caps_get_largest_free_block(MALLOC_CAP_8BIT)));
  pngle_t *pngle = pngle_new();
  if (!pngle)
  {
    Serial.println("[PNG-ASYNC] pngle_new failed reqId=" + String(reqId)
                   + " freeHeap=" + String(ESP.getFreeHeap())
                   + " largest8bit=" + String((uint32_t)heap_caps_get_largest_free_block(MALLOC_CAP_8BIT)));
    f.close();
    asyncPngInProgress = false;
    asyncPngReady = false;
    vTaskDelete(nullptr);
    return;
  }
  pngle_set_draw_callback(pngle, pngleAsyncDrawCallback);

  uint8_t buf[256];
  while (f.available())
  {
    if (asyncPngCancel || asyncPngActiveRequestId != reqId) break;
    int len = f.read(buf, sizeof(buf));
    if (len <= 0) break;
    if (pngle_feed(pngle, buf, len) < 0) break;
  }

  pngle_destroy(pngle);
  f.close();

  if (!asyncPngCancel && asyncPngActiveRequestId == reqId)
  {
    asyncPngReady = true;
    Serial.println("[PNG-ASYNC] ready reqId=" + String(reqId));
  }
  else
  {
    Serial.println("[PNG-ASYNC] not ready (cancel=" + String(asyncPngCancel ? "1" : "0")
                   + ", activeId=" + String(asyncPngActiveRequestId) + " reqId=" + String(reqId) + ")");
  }

  asyncPngInProgress = false;
  vTaskDelete(nullptr);
}

static void startAsyncPngDecodeIfNeeded(const String &path)
{
  // si on veut un PNG asynchrone mais dÃ©jÃ  lancÃ© pour le mÃªme path, on ne relance pas
  // (on utilise requestId pour simple tracking)
  if (asyncPngInProgress && asyncPngPath == path && asyncPngReady == false) return;

  // Annule lâ€™Ã©ventuelle tÃ¢che prÃ©cÃ©dente
  asyncPngCancel = true;
  delay(1);
  asyncPngCancel = false;

  asyncPngRequestId++;
  asyncPngActiveRequestId = asyncPngRequestId;
  asyncPngPath = path;
  asyncPngStartMs = millis();

  // IMPORTANT: Ã©viter la fenÃªtre oÃ¹ loop() relance des tÃ¢ches avant que la FreeRTOS task
  // ne passe Ã  son premier instruction. On marque "in progress" dÃ¨s maintenant.
  asyncPngReady = false;
  asyncPngInProgress = true;

  Serial.println("[PNG-ASYNC] scheduled reqId=" + String(asyncPngActiveRequestId)
                 + " inProgress=1 path=" + path);

  if (asyncPngTaskHandle) { asyncPngTaskHandle = nullptr; } // tÃ¢che gÃ©rÃ©e par vTaskDelete

  xTaskCreatePinnedToCore(pngAsyncDecodeTask, "pngAsyncDecode", 16384, nullptr, 1, &asyncPngTaskHandle, 1);
}

// --------------------------------------------------
// GIF callbacks
// --------------------------------------------------
void GIFDraw(GIFDRAW *pDraw)
{
  if (!display) return;
  uint8_t *s = pDraw->pPixels;
  int iWidth = pDraw->iWidth;
  if (iWidth > (PANEL_RES_X * PANEL_CHAIN)) iWidth = PANEL_RES_X * PANEL_CHAIN;
  int yOffset = (PANEL_RES_Y - pDraw->iHeight) / 2;
  int y = pDraw->iY + pDraw->y + yOffset;
  if (y < 0 || y >= PANEL_RES_Y) return;
  int xOffset = ((PANEL_RES_X * PANEL_CHAIN) - pDraw->iWidth) / 2;
  if (xOffset < 0) xOffset = 0;
  uint16_t usTemp[PANEL_RES_X * PANEL_CHAIN];
  for (int x = 0; x < iWidth; x++)
  {
    uint8_t idx = s[x];
    usTemp[x] = (idx == pDraw->ucTransparent && pDraw->ucHasTransparency)
                ? 0 : pDraw->pPalette[idx];
  }
  display->drawRGBBitmap(xOffset, y, usTemp, iWidth, 1);
}

void *GIFOpenFile(const char *fname, int32_t *pSize)
{
  if (nextGifFile && String(fname) == nextGifPath)
  { nextGifFile.seek(0); gifFile = nextGifFile; nextGifFile = File(); }
  else gifFile = SD.open(fname);
  if (!gifFile) return nullptr;
  *pSize = gifFile.size();
  return (void *)&gifFile;
}

void GIFCloseFile(void *pHandle) { File *f=(File*)pHandle; if(f) f->close(); }

int32_t GIFReadFile(GIFFILE *pFile, uint8_t *pBuf, int32_t len)
{
  File *f=(File*)pFile->fHandle; if(!f) return 0;
  int32_t toRead=len;
  if((pFile->iSize-pFile->iPos)<len) toRead=pFile->iSize-pFile->iPos;
  if(toRead<=0) return 0;
  int32_t n=f->read(pBuf,toRead); pFile->iPos=f->position(); return n;
}

int32_t GIFSeekFile(GIFFILE *pFile, int32_t position)
{
  File *f=(File*)pFile->fHandle; if(!f) return 0;
  f->seek(position); pFile->iPos=f->position(); return pFile->iPos;
}

static bool gifRawPackMode = false;
static uint32_t gifRawFrameIndex = 0;
static uint32_t gifRawFrameCount = 0;
static String gifRawPackPathCur = "";
static String gifRawMetaPathCur = "";

// Speed control for raw565pack playback:
// - 100 = normal speed
// - 50 = twice as fast
// - 25 = four times as fast
static const uint16_t GIF_RAW_PACK_SPEED_PERCENT = 50;
static const uint16_t GIF_RAW_PACK_MIN_DELAY_MS = 5;

static File gifRawPackFile;
static File gifRawMetaFile;
static const uint32_t RAW565_GIF_W = PANEL_RES_X * PANEL_CHAIN; // 128
static const uint32_t RAW565_GIF_H = PANEL_RES_Y;              // 32
static const uint32_t RAW565_GIF_FRAME_BYTES = RAW565_GIF_W * RAW565_GIF_H * 2;

static String gifToRaw565PackPath(const String &gifPath)
{
  if (gifPath.length() >= 4 && gifPath.endsWith(".gif"))
    return gifPath.substring(0, gifPath.length() - 4) + ".raw565pack";
  return gifPath + ".raw565pack";
}

static String gifToRaw565MetaPath(const String &gifPath)
{
  if (gifPath.length() >= 4 && gifPath.endsWith(".gif"))
    return gifPath.substring(0, gifPath.length() - 4) + ".meta";
  return gifPath + ".meta";
}

// Buffer cache pour tous les delays du meta file (lus en une fois a l'ouverture)
static uint16_t *gifRawDelayCache = nullptr;
static uint32_t  gifRawDelayCount = 0;

static void closeGifRawPackIfAny()
{
  if (gifRawPackFile) { gifRawPackFile.close(); }
  if (gifRawMetaFile) { gifRawMetaFile.close(); }
  if (gifRawDelayCache) { free(gifRawDelayCache); gifRawDelayCache = nullptr; }
  gifRawDelayCount = 0;
  gifRawPackFile = File();
  gifRawMetaFile = File();

  gifRawPackPathCur = "";
  gifRawMetaPathCur = "";
  gifRawFrameIndex = 0;
  gifRawFrameCount = 0;
  gifRawPackMode = false;
}

// Charge tous les delays du fichier meta en RAM a l'ouverture d'un raw565pack
static bool gifRawLoadMetaCache()
{
  if (gifRawDelayCache) free(gifRawDelayCache);
  gifRawDelayCache = nullptr;
  gifRawDelayCount = 0;
  if (!gifRawMetaFile) return false;
  size_t metaSize = gifRawMetaFile.size();
  if (metaSize < 2) return false;
  uint16_t count = metaSize / 2;
  gifRawDelayCache = (uint16_t*)malloc(metaSize);
  if (!gifRawDelayCache) return false;
  gifRawMetaFile.seek(0);
  size_t got = gifRawMetaFile.read((uint8_t*)gifRawDelayCache, metaSize);
  if (got < 2) { free(gifRawDelayCache); gifRawDelayCache = nullptr; return false; }
  gifRawDelayCount = count;
  return true;
}

static uint16_t gifRawReadDelayMs(uint32_t frameIndex)
{
  // Utiliser le cache RAM si disponible (plus de seek+read sur SD)
  if (gifRawDelayCache && frameIndex < gifRawDelayCount)
  {
    uint16_t ms = gifRawDelayCache[frameIndex];
    if (ms == 0) ms = GIF_RAW_PACK_MIN_DELAY_MS;
    ms = (uint16_t)((uint32_t)ms * GIF_RAW_PACK_SPEED_PERCENT / 100U);
    if (ms < GIF_RAW_PACK_MIN_DELAY_MS) ms = GIF_RAW_PACK_MIN_DELAY_MS;
    return ms;
  }
  // Fallback: lecture directe depuis le fichier meta
  if (!gifRawMetaFile) return 33;
  uint32_t metaPos = frameIndex * 2UL;
  gifRawMetaFile.seek(metaPos);
  uint16_t ms = 33;
  size_t got = gifRawMetaFile.read((uint8_t*)&ms, 2);
  if (got != 2) ms = 33;
  if (ms == 0) ms = GIF_RAW_PACK_MIN_DELAY_MS;
  ms = (uint16_t)((uint32_t)ms * GIF_RAW_PACK_SPEED_PERCENT / 100U);
  if (ms < GIF_RAW_PACK_MIN_DELAY_MS) ms = GIF_RAW_PACK_MIN_DELAY_MS;
  return ms;
}
// Buffer reusable pour la lecture bulk d'une frame raw565pack (8192 bytes)
// PartagÃ© avec drawRaw565() via raw565FullBuf
static uint16_t *gifRawFrameBuf = nullptr;

// Phase 2/3 (canal de donnees UDP + decodeur binaire + rendu des zones,
// mode vpinball avec liberation memoire) -- inclus ICI (apres display/
// featVpinballDmd/VPINBALL_DMD_TOTAL_WIDTH ET gifRawFrameBuf/
// gifRawDelayCache/raw565FullBuf, tous requis par vpinball_dmd.h -- voir
// commentaire pres de featVpinballDmd expliquant ce deplacement). Voir
// DECISIONS.md.
#include "vpinball_dmd.h"

static void drawGifRaw565Frame(uint32_t frameIndex)
{
  if (!gifRawPackFile) return;

  const size_t frameBytes = RAW565_GIF_FRAME_BYTES; // 128*32*2 = 8192

  uint32_t baseOff = frameIndex * frameBytes;
  gifRawPackFile.seek(baseOff);

  // Utiliser raw565FullBuf s'il est dÃ©jÃ  allouÃ© (drawRaw565 l'alloue si besoin)
  if (!gifRawFrameBuf)
  {
    // Essayer raw565FullBuf d'abord (partagÃ© avec drawRaw565)
    if (raw565FullBuf)
    {
      gifRawFrameBuf = raw565FullBuf;
    }
    else
    {
      gifRawFrameBuf = (uint16_t*)malloc(frameBytes);
      if (!gifRawFrameBuf)
      {
        // Fallback: ancien comportement (lecture ligne par ligne)
        uint16_t row[RAW565_GIF_W];
        for (uint32_t y = 0; y < RAW565_GIF_H; y++)
        {
          size_t need = RAW565_GIF_W * 2UL;
          size_t got = gifRawPackFile.read((uint8_t*)row, need);
          if (got != need) break;
          display->drawRGBBitmap(0, (int)y, row, RAW565_GIF_W, 1);
        }
        return;
      }
    }
  }

  // 1 seul read bulk de toute la frame
  size_t gotAll = gifRawPackFile.read((uint8_t*)gifRawFrameBuf, frameBytes);
  if (gotAll != frameBytes) return;

  // Blit depuis RAM
  for (uint32_t y = 0; y < RAW565_GIF_H; y++)
    display->drawRGBBitmap(0, (int)y, gifRawFrameBuf + (size_t)y * RAW565_GIF_W, RAW565_GIF_W, 1);
}
// Lit/dessine une frame -- tourne sur loop() a CHAQUE frame affichee, donc
// c'est le point de contention le plus frequent avec playlistGenTask() (qui
// peut tenir sdAccessMutex plusieurs secondes sur un dossier a lenteur SD
// localisee). Tentative NON BLOQUANTE uniquement (voir le commentaire complet
// dans RecalBox_DMD.ino juste avant #include "web_config.h") : si le mutex
// est pris, on ne bloque jamais loop() pour l'attendre -- la frame courante
// reste affichee telle quelle quelques ms, puis loop() retente. Ne JAMAIS
// retourner false dans ce cas (serait interprete comme "GIF termine" par
// l'appelant et sauterait au suivant).
// sdAccessMutex retire entierement (2026-08-10, voir changelog v67 en tete
// de fichier) : playlistGenStep() tourne desormais dans loop(), meme
// contexte d'execution que cette fonction -- plus aucun acces SD concurrent
// entre 2 threads a proteger. Retour a la forme d'origine (avant le
// 2026-07-30, ancienne architecture "tache dediee" identifiee par
// bissection materielle comme cause d'un deadlock mqttTask/LWIP).
static bool gifPlayFrameCompat(bool first, int *pDelayMs)
{
  bool ok;
  if (gifRawPackMode)
  {
    if (first) gifRawFrameIndex = 0;
    if (gifRawFrameIndex >= gifRawFrameCount)
    {
      ok = false;
    }
    else
    {
      uint16_t ms = gifRawReadDelayMs(gifRawFrameIndex);
      *pDelayMs = (int)ms;
      drawGifRaw565Frame(gifRawFrameIndex);
      gifRawFrameIndex++;
      ok = true;
    }
  }
  else
  {
    ok = gif.playFrame(first, pDelayMs);
  }
  return ok;
}

static void gifResetCompat()
{
  if (gifRawPackMode)
  {
    gifRawFrameIndex = 0;
  }
  else
  {
    gif.reset();
  }
}

// v98 -- BUG REEL confirme sur materiel (4e site distinct de la MEME famille
// de crash deja corrigee 3x en v91/v95/v98 -- double-echec d'allocation dans
// SD.open()->make_shared<VFSFileImpl>, non rattrapable par try/catch) : cette
// fois via CMD_GAME (processPendingMqttCommand()) appelant directement
// openGif() pour charger le VRAI marquee du jeu (pas un prefetch), observe
// juste apres un reveil RB (heap sous pression transitoire). openGif()
// n'avait ICI AUCUN garde-fou. Un seuil heap type PREFETCH_NEXT_GIF_MIN_HEAP
// a ete ENVISAGE PUIS ECARTE : verification sur le log reel, maxalloc=4596
// (le plateau NORMAL de ce materiel) juste avant CE crash -- IDENTIQUE a
// des dizaines d'ouvertures REUSSIES la meme session. Un seuil a 8000
// bloquerait donc le chargement du marquee la plupart du temps (regression
// fonctionnelle majeure), pas seulement le cas rare de crash -- maxalloc
// n'est pas un predicteur fiable pour cette allocation precise. Fix retenu
// a la place : try/catch autour de la fonction (meme pattern deja etabli
// pour getNextGifRandom(), v78) -- n'empeche PAS le cas du double-echec
// total (rare, deja documente comme non rattrapable par le C++ runtime),
// mais capture le cas plus frequent d'un simple echec d'allocation isole
// (heap juste suffisant pour lever l'exception), sans aucun risque de faux
// positif/regression fonctionnelle contrairement a un seuil heuristique.
bool openGifImpl(const String &path, bool clearBefore, bool skipProbe, bool skipRawPack)
{
  // v194 -- MITIGATION EXPERIMENTALE (a valider sur duree, pas un fix
  // confirme) pour le meme crash famille que v98/v184/v187/v191 --
  // recherche web (voir DECISIONS.md) : sur ESP32, le pilote WiFi alloue/
  // libere en permanence des buffers de taille variable a CHAQUE paquet
  // recu/envoye, sur le MEME tas fragmente que nos propres allocations --
  // "il est probablement impossible d'allouer un seul bloc de memoire
  // meme quand l'espace libre total semble suffisant" (issues ESP-IDF
  // documentees). Le crash du 12/09 matin est survenu ~18ms apres un
  // hello+resync UDP (paquet recu, paquet envoye) -- compatible avec une
  // collision transitoire entre une allocation WiFi interne et notre
  // propre SD.open()/make_shared<VFSFileImpl>, sur un pool memoire
  // fragmente -- PAS un manque de heap global (deja ecarte par le
  // commentaire v98 : maxalloc=4596 identique avant des dizaines
  // d'ouvertures reussies). Un seuil statique ne peut rien contre une
  // collision de quelques ms ; un petit delai avant TOUTE la cascade de
  // SD.open() de cette fonction (appelee par tous les chemins a risque :
  // CMD_GAME FAST/SLOW, playlist) laisse le temps a une allocation WiFi
  // transitoire de se liberer avant que nous tentions la notre. Cout
  // quasi nul (2ms, imperceptible face aux centaines de ms deja normales
  // pour un chargement de GIF) compare aux minutes perdues a chaque
  // crash+reboot. Hypothese, PAS une certitude -- a observer sur la duree
  // si la frequence de ce crash baisse reellement.
  delay(2);
  if (!skipProbe)
  {
    // v202 -- voir openWithSubdirPreference()/g_sdSubdirPreference.
    String subPath = alphaSubdirPath(path);
    File p = openWithSubdirPreference(subPath, path);
    if (!p) return false;
    p.close();
  }

  // On ferme l'Ã©tat raw si on en avait un.
  closeGifRawPackIfAny();
  gifRawPackMode = false;
  gifOpened = false;

  // RULE:
  // - Si raw565pack + meta existent => on ouvre en raw565pack
  // - Sinon => fallback sur GIF standard (.gif)
  // - Cas spÃ©cifique masks _defaults: raw-only strict (pas de fallback GIF standard)
  bool isDefaults = (path.indexOf("/systems/_defaults/") >= 0);

  // -------- Raw565pack (si disponible) --------
  if (!skipRawPack)
  // skipRawPack=true : utilisÃ© par openNextGif() pour les GIFs de playlist (/gifs/...)
  // qui n'ont jamais de raw565pack. Ã‰vite 4 SD.open() Ã©chouant Ã  1-2s chacun -> 4-8s de freeze.
  if (!skipRawPack)
  // skipRawPack=true : utilisé par openNextGif() pour les GIFs de playlist (/gifs/...)
  // qui n'ont jamais de raw565pack. Évite 4 SD.open() échouant à 1-2s chacun -> 4-8s de freeze.
  if (!skipRawPack)
  // skipRawPack=true : utilisÃ© par openNextGif() pour les GIFs de playlist (/gifs/...)
  // qui n'ont jamais de raw565pack. Ã‰vite 4 SD.open() Ã©chouant Ã  1-2s chacun â†’ 4-8s de freeze.
  if (!skipRawPack)
  {
  String rawPack = gifToRaw565PackPath(path);
  String metaPath = gifToRaw565MetaPath(path);

  // Essayer d'abord le chemin avec sous-dossier alphabÃ©tique pour raw565pack+meta
  String subRawPack = alphaSubdirPath(rawPack);
  String subMetaPath = alphaSubdirPath(metaPath);

  {
    // Evite un pattern "probe" SD.exists()+SD.open() : on ouvre directement.
    if (clearBefore) display->clearScreen();

    // v202 -- voir openWithSubdirPreference()/g_sdSubdirPreference.
    gifRawPackFile = openWithSubdirPreference(subRawPack, rawPack);
    gifRawMetaFile = openWithSubdirPreference(subMetaPath, metaPath);

      if (gifRawPackFile && gifRawMetaFile)
      {
        size_t packSize = gifRawPackFile.size();

        gif.close();
        gifOpened = true;
        gifRawPackMode = true;
        gifRawFrameIndex = 0;

        Serial.println("[GIF] open OK raw565pack req=" + path
                     + " rawPack=" + rawPack
                     + " meta=" + metaPath);

        gifRawPackPathCur = rawPack;
        gifRawMetaPathCur = metaPath;

        // Charger tous les delays en RAM pour eviter seek+read par frame
        gifRawLoadMetaCache();
        if (gifRawDelayCache) Serial.println("[GIF] meta delays en RAM: " + String(gifRawDelayCount) + " frames");

        gifRawFrameCount = (RAW565_GIF_FRAME_BYTES > 0) ? (packSize / RAW565_GIF_FRAME_BYTES) : 0;
        if (gifRawFrameCount == 0)
        {
          closeGifRawPackIfAny();
          gifOpened = false;
        }
        return gifOpened;
      }

      closeGifRawPackIfAny();
  }
  } // fin skipRawPack

  // raw-only strict: si ce sont des masks _defaults, on refuse sans fallback
  if (isDefaults)
  {
    gifRawPackMode = false;
    gif.close();
    gifOpened = false;
    // v220 -- log ajoute (echec jusqu'ici SILENCIEUX : un _shuffle.raw565pack
    // absent de la SD donnait un ecran vide sans aucune trace serie).
    Serial.println("[GIF] open FAIL (mask _defaults raw-only) req=" + path + " -- raw565pack/meta introuvable sur la SD");
    return false;
  }

  // -------- Playlist => GIF standard --------
  if (clearBefore) display->clearScreen();
  gif.close();

  // AnimatedGIF::open signature:
  //   int open(const char *szFilename,
  //            GIF_OPEN_CALLBACK*,
  //            GIF_CLOSE_CALLBACK*,
  //            GIF_READ_CALLBACK*,
  //            GIF_SEEK_CALLBACK*,
  //            GIF_DRAW_CALLBACK*)
  // Ici on utilise nos callbacks SDFile via GIFOpenFile/GIFCloseFile/etc.
  gif.begin(LITTLE_ENDIAN_PIXELS);
  int rc = gif.open(path.c_str(), GIFOpenFile, GIFCloseFile, GIFReadFile, GIFSeekFile, GIFDraw);
  // AnimatedGIF::open / GIFInit() renvoie:
  //   1 = succÃ¨s (GIFInit OK)
  //   0 = Ã©chec
  if (rc == 1)
  {
    gifRawPackMode = false;
    gifOpened = true;
    Serial.println("[GIF] open OK standard path=" + path + " rc=" + String(rc));
    Serial.println("[GIF] apres open (avant 1ere frame), heap libre=" + String(ESP.getFreeHeap()) + " maxalloc=" + String(ESP.getMaxAllocHeap()));
    return true;
  }

  gifRawPackMode = false;
  gifOpened = false;
  Serial.println("[GIF] open FAIL standard path=" + path + " rc=" + String(rc));
  return false;
}

// v98 -- filet de securite EXCEPTION (voir commentaire complet pres de
// openGifImpl() ci-dessus) -- meme technique que getNextGifRandom() (v78).
bool openGif(const String &path, bool clearBefore=true, bool skipProbe=false, bool skipRawPack=false)
{
  // v195 -- mesure du temps reellement passe ici (voir declaration de
  // g_sdBlockedAccumMs) -- englobe TOUS les chemins de sortie
  // (openGifImpl() a plusieurs return, mesurer au point d'appel unique
  // est plus simple/sur que d'instrumenter chaque retour interne).
  unsigned long t0Sd = millis();
  bool result;
  // v201 - 2026-09-12 - safe-modify - Piste de prevention (demande
  // explicite utilisateur, "un moyen de prevenir ou de rattraper ce type
  // de crash ?") pour la variante CATCHABLE (std::bad_alloc via
  // operator new sur make_shared<VFSFileImpl>) confirmee en direct sur
  // mame/zeropnt2 -- maxalloc semblait sain (9204, largement > le seuil
  // 3000) juste avant, ce qui suggere une COLLISION TRANSITOIRE avec une
  // allocation concurrente (WiFi/lwIP, sur le meme tas) plutot qu'un etat
  // durable de heap bas -- un pre-check calcule quelques ms avant ne
  // peut pas predire une collision qui n'a pas encore eu lieu. Une
  // RETENTATIVE apres un court delai a de bonnes chances d'esquiver cette
  // meme collision, l'allocation concurrente ayant eu le temps de se
  // liberer. AUCUN effet sur la variante NON catchable (lock_init_generic()
  // -> abort() direct C, jamais un retour normal a ce code) -- seule la
  // variante std::bad_alloc/std::exception profite de cette retentative.
  const int OPEN_GIF_MAX_ATTEMPTS = 2;
  for (int attempt = 1; attempt <= OPEN_GIF_MAX_ATTEMPTS; attempt++)
  {
    try
    {
      result = openGifImpl(path, clearBefore, skipProbe, skipRawPack);
      break;
    }
    catch (std::exception &e)
    {
      Serial.println(String("[GIF] EXCEPTION rattrapee dans openGif() (heap critique, maxalloc=")
                     + String(ESP.getMaxAllocHeap()) + ", tentative=" + String(attempt)
                     + "/" + String(OPEN_GIF_MAX_ATTEMPTS) + ") : " + e.what());
      gifRawPackMode = false; gifOpened = false;
      result = false;
      if (attempt < OPEN_GIF_MAX_ATTEMPTS) { delay(3); continue; }
    }
    catch (...)
    {
      Serial.println("[GIF] EXCEPTION inconnue rattrapee dans openGif() (maxalloc="
                     + String(ESP.getMaxAllocHeap()) + ", tentative=" + String(attempt)
                     + "/" + String(OPEN_GIF_MAX_ATTEMPTS) + ")");
      gifRawPackMode = false; gifOpened = false;
      result = false;
      if (attempt < OPEN_GIF_MAX_ATTEMPTS) { delay(3); continue; }
    }
  }
  unsigned long dSd = millis() - t0Sd;
  g_sdBlockedAccumMs += dSd;
  if (dSd > g_sdBlockedMaxMs) g_sdBlockedMaxMs = dSd;  // v197
  return result;
}

// --------------------------------------------------
// openBestMedia
// --------------------------------------------------
// v233 -- theme Recalbox actif pour les logos systeme (commande UDP "CMD=theme"). Vide = logos par defaut.
String g_logoTheme = "";
// v233 -- index optionnel des logos du theme (_themes/<theme>/_index.bin) charge UNE FOIS au changement de theme (themeHash / idxHas / loadIdxFile : plus haut).
static uint32_t *g_themeIdx = nullptr;
static uint16_t g_themeIdxCount = 0;
static String g_themeRequested = "";   // derniere selection (theme|langue|region) : evite de recharger les index a chaque HELLO
// v238 -- variantes : <theme>/l_<langue>/ et <theme>/r_<region>/ (logos qui different de la base, chacun avec son index)
// (pas de struct : le prototype automatique de l'IDE Arduino precede sa definition)
static String g_themeLangDir = "", g_themeRegionDir = "";
static uint32_t *g_themeLangIdx = nullptr, *g_themeRegionIdx = nullptr;
static uint16_t g_themeLangN = 0, g_themeRegionN = 0;
String g_themeLangWanted = "", g_themeRegionWanted = "";   // CMD=themeopt (langue, region de la Recalbox) -- non static : memorises dans config.ini (web_config.h)

static bool themeMayHaveLogo(const String &sys) { return idxHas(g_themeIdx, g_themeIdxCount, sys); }
// v243 -- nom du logo dans le theme pour un systeme virtuel : ES envoie « genre-<x> » mais le theme dit « auto-<x> » (voir l'en-tete v243). "" = pas d'alias possible.
static String themeAutoAlias(const String &sys) { if (sys.startsWith("genre-")) return "auto-" + sys.substring(6); if (!sys.startsWith("auto-")) return "auto-" + sys; return String(""); }
static bool themeHasAnyLogo(const String &n)
{
  return (g_themeLangDir.length() > 0 && idxHas(g_themeLangIdx, g_themeLangN, n)) || (g_themeRegionDir.length() > 0 && idxHas(g_themeRegionIdx, g_themeRegionN, n)) || themeMayHaveLogo(n);
}

static void themeFreeVariant(String &vdir, uint32_t *&vidx, uint16_t &vn)
{
  if (vidx) free(vidx);
  vidx = nullptr; vn = 0; vdir = "";
}

static void themeLoadVariant(const String &themeDir, const String &code, String &vdir, uint32_t *&vidx, uint16_t &vn)
{
  const String dir = themeDir + "/" + code;
  File d = SD.open(dir.c_str());
  const bool ok = d && d.isDirectory();
  if (d) d.close();
  if (!ok) return;
  vdir = dir;
  vidx = loadIdxFile(dir + "/_index.bin", vn);
}

static void themeSelect(const String &clean, const String &lang = "", const String &region = "")
{
  const String key = clean + "|" + lang + "|" + region;
  if (key == g_themeRequested) return;         // HELLO/PING repetes : rien a refaire
  g_themeRequested = key;
  if (g_themeIdx) { free(g_themeIdx); g_themeIdx = nullptr; g_themeIdxCount = 0; }
  themeFreeVariant(g_themeLangDir, g_themeLangIdx, g_themeLangN); themeFreeVariant(g_themeRegionDir, g_themeRegionIdx, g_themeRegionN);
  g_logoTheme = clean;
  if (clean.length() == 0) { Serial.println("[THEME] logos systeme : (defaut)"); return; }
  const String dir = "/systems/_defaults/_themes/" + clean;
  File d = SD.open(dir.c_str());
  const bool dirOk = d && d.isDirectory();
  if (d) d.close();
  if (!dirOk) { Serial.println("[THEME] dossier " + dir + " absent de la SD -> logos par defaut"); g_logoTheme = ""; return; }
  const uint32_t heapBefore = ESP.getFreeHeap(), maxBefore = ESP.getMaxAllocHeap();   // v235 : diagnostic de l'effet sur le tas
  g_themeIdx = loadIdxFile(dir + "/_index.bin", g_themeIdxCount);
  if (lang.length() == 2 && lang != "en") themeLoadVariant(dir, "l_" + lang, g_themeLangDir, g_themeLangIdx, g_themeLangN);          // v238
  if (region.length() == 2 && region != "us") themeLoadVariant(dir, "r_" + region, g_themeRegionDir, g_themeRegionIdx, g_themeRegionN);   // v238
  Serial.println("[THEME] logos systeme : " + clean + (g_themeIdx ? String(" (index ") + String(g_themeIdxCount) + " logos)" : String(" (sans index -> recherche directe)"))
                 + " variantes : langue=" + (g_themeLangDir.length() ? "l_" + lang : String("-")) + " region=" + (g_themeRegionDir.length() ? "r_" + region : String("-"))
                 + " tas libre=" + String(ESP.getFreeHeap()) + " (avant " + String(heapBefore) + ") maxalloc=" + String(ESP.getMaxAllocHeap()) + " (avant " + String(maxBefore) + ")");
}
// v234 -- theme demande par la Recalbox (CMD=theme), memorise meme quand l'option feat_theme_follow est desactivee.
String g_themeWanted = "";   // non static : memorise dans config.ini (web_config.h)
// v239 -- derniere valeur ECRITE dans config.ini (theme_last / lang_last / region_last) : on n'ecrit que si quelque chose change.
static String g_themePersisted = "", g_langPersisted = "", g_regionPersisted = "";

// Nom de dossier de theme assaini : [A-Za-z0-9._-], 31 max, ni "." ni ".." (meme regle pour CMD=theme et config.ini).
static String themeCleanName(const String &raw)
{
  String t = raw; t.trim();
  String clean = "";
  for (unsigned i = 0; i < t.length() && clean.length() < 31; i++)
  {
    const char c = t[i];
    if ((c >= 'a' && c <= 'z') || (c >= 'A' && c <= 'Z') || (c >= '0' && c <= '9') || c == '.' || c == '_' || c == '-') clean += c;
  }
  if (clean == ".." || clean == ".") clean = "";
  return clean;
}

// Deux lettres minuscules (langue ou region) ou chaine vide.
static String themeTwoLetters(const String &raw)
{
  String s = raw; s.trim(); s.toLowerCase();
  return (s.length() == 2 && s[0] >= 'a' && s[0] <= 'z' && s[1] >= 'a' && s[1] <= 'z') ? s : String("");
}

// Memorise dans config.ini le dernier theme / langue / region recus, SEULEMENT s'ils different de ce qui y est deja (une lecture + une ecriture).
static void themePersistIfChanged()
{
  if (g_themeWanted == g_themePersisted && g_themeLangWanted == g_langPersisted && g_themeRegionWanted == g_regionPersisted) return;
  String keys[3] = { "theme_last", "lang_last", "region_last" };
  String values[3] = { g_themeWanted, g_themeLangWanted, g_themeRegionWanted };
  writeConfigFlags(keys, values, 3);
  g_themePersisted = g_themeWanted; g_langPersisted = g_themeLangWanted; g_regionPersisted = g_themeRegionWanted;
  Serial.println("[THEME] derniere selection memorisee (config.ini) : theme=" + g_themeWanted + " langue=" + g_themeLangWanted + " region=" + g_themeRegionWanted);
}
// Applique le theme voulu selon l'option : suivi actif -> theme de la Recalbox (+ langue / region annoncees) ; sinon -> logos par defaut (themeSelect("")).
// Appelee a chaque CMD=theme / CMD=themeopt et quand l'option change (page web). Non static : declaree extern dans web_config.h.
void themeApplyWanted()
{
  const String before = g_themeRequested;
  themeSelect(featThemeFollow ? g_themeWanted : String(""), g_themeLangWanted, g_themeRegionWanted);
  // v239 : la selection a change et un logo de systeme est a l'ecran -> le redessiner avec le nouveau theme / langue / region (sinon visible seulement au systeme suivant).
  if (g_themeRequested != before && lastSysName.length() > 0 && currentMode == MODE_PNG && currentPngPath.startsWith("/systems/_defaults/"))
  {
    g_pendingSystemArg = lastSysName; g_pendingSystem = true;
    Serial.println("[THEME] logo systeme a l'ecran redessine : " + lastSysName);
  }
}
// v239 : commandes UDP de theme (CMD=themeopt / CMD=theme), traitees DIRECTEMENT a la reception dans la boucle de vidage UDP -- jamais soumises a la regle « un seul paquet
// retenu par passage » (v7) : deux datagrammes arrivant ensemble (themeopt puis theme, envoyes coup sur coup par la Recalbox) perdaient le second. Retourne true si traitee.
static bool applyThemeUdp(const String &cmd, const String &arg)
{
  if (cmd == "rbw") { rbwParse(arg); return true; }   // v315 : donnees des widgets Recalbox
  if (cmd == "ra_window")
  {
    // v244 : « CMD=ra_window ARG=<ms> » -- ouvre la fenetre pendant laquelle les trames d'ES (UDP 3333) sont affichees (succes RetroAchievements)
    if (!featRaWindow) { Serial.println("[RAWIN] ra_window ignore (option desactivee)"); return true; }
    if (g_pinballContext) { Serial.println("[RAWIN] ra_window ignore (partie vpinball en cours : pas de RetroAchievements)"); return true; }
    long ms = arg.toInt();
    if (ms < 500) ms = (ms <= 0) ? 8000 : 500;
    if (ms > 15000) ms = 15000;
    raWindowUntilMs = millis() + (unsigned long)ms;
    Serial.println("[RAWIN] fenetre RA ouverte pour " + String(ms) + " ms");
    return true;
  }
  if (cmd == "scriptver")
  {
    // v242 : « CMD=scriptver ARG=<numero> » -- chiffres seulement, 6 max
    String v = "";
    for (unsigned i = 0; i < arg.length() && v.length() < 6; i++) if (arg[i] >= '0' && arg[i] <= '9') v += arg[i];
    g_scriptBundle = v;
    Serial.println("[SCRIPTS] version des scripts Recalbox : " + (v.length() ? v : String("?")));
    return true;
  }
  if (cmd == "themeopt")
  {
    // « CMD=themeopt ARG=<langue>,<region> » (ex. « fr,eu » ; 2 lettres minuscules chacune, sinon ignore). Choisit les variantes l_<langue>/ r_<region>/ des logos de theme
    // ET _defaults/<langue>/ des images par defaut ; effet immediat, sans redemarrage ni reinstallation.
    String a = arg; a.trim(); a.toLowerCase();
    const int comma = a.indexOf(',');
    const String l = (comma >= 0) ? a.substring(0, comma) : a;
    const String r = (comma >= 0) ? a.substring(comma + 1) : String("");
    g_themeLangWanted = themeTwoLetters(l);
    g_themeRegionWanted = themeTwoLetters(r);
    defaultsLangSelect(g_themeLangWanted);
    themeApplyWanted();
    themePersistIfChanged();
    return true;
  }
  if (cmd == "theme")
  {
    // « CMD=theme ARG=<dossier> » (vide = desactive). Nom assaini : [A-Za-z0-9._-], 31 max. Applique seulement si feat_theme_follow.
    g_themeWanted = themeCleanName(arg);
    themeApplyWanted();
    themePersistIfChanged();
    return true;
  }
  return false;
}
DisplayMode openBestMedia(const String &basePath, const String &systemPath="")
{
  auto getSysName=[](const String &path)->String{
    if(!path.endsWith("/_default")) return "";
    int s2=path.lastIndexOf('/'); int s1=path.lastIndexOf('/',s2-1);
    if(s1<0) return ""; return path.substring(s1+1,s2);
  };
  auto getDP=[](const String &sysName)->String{return "/systems/_defaults/"+sysName;};
  auto openDP=[&](const String &sysName)->bool{
    String path=getDP(sysName)+".png";
    if(path==currentPngPath&&pngDrawn) return true;
    display->clearScreen();
    if(drawPng(path)){currentPngPath=path;pngDrawn=true;return true;}
    return false;
  };
  auto openDG=[&](const String &sysName)->bool{return openGif(getDP(sysName)+".gif", true, true);};

  bool isDefault=basePath.endsWith("/_default");
  if(!isDefault)
  {
    String path=basePath+".png";
    if(path==currentPngPath&&pngDrawn) return MODE_PNG;
    display->clearScreen();
    if(drawPng(path)){currentPngPath=path;pngDrawn=true;return MODE_PNG;}
    if(openGif(basePath+".gif", true, true)){pngDrawn=false;currentPngPath="";return MODE_GIF;}
  }
  else
  {
    String sysName=getSysName(basePath); char t=sysDefaultType(sysName);

    // Systemes _defaults : raw565 obligatoire, pas de raw565pack
    // drawPng() tente drawRaw565() puis fallback. Pas de openGif ici.
    // v233 -- logo du THEME Recalbox d'abord (fichier .raw565 seul : drawRaw565() renvoie false s'il est absent, SANS repli sur default.raw565, contrairement a drawPng()).
    // v238 -- ordre : variante de LANGUE, variante de REGION, base (meme priorite que le paquet) ; un index absent = on essaie.
    if(g_logoTheme.length()>0)
    {
      String cand[3]; int nc=0;
      String tn=sysName;   // v243 -- nom cherche dans le theme (alias auto-<x> si le theme n'a pas le nom recu)
      if(!themeHasAnyLogo(tn)) { const String alt=themeAutoAlias(sysName); if(alt.length()>0 && themeHasAnyLogo(alt)) tn=alt; }
      const bool themeLangHas = g_themeLangDir.length()>0 && idxHas(g_themeLangIdx,g_themeLangN,tn);
      // v246 -- le DMD affiche ce que la Recalbox affiche : logo du theme (langue, region, base) AVANT toute image par defaut.
      // v247 -- sauf si l'option feat_lang_priority est activee : image par defaut TRADUITE disponible (index charge) et pas de variante de langue dans le theme = elle passe avant les logos de region / base du theme (v245).
      const bool langDefaultWins = featLangPriority && !themeLangHas && g_defLangDirOk && g_defLangIdx && idxHas(g_defLangIdx,g_defLangIdxCount,sysName);
      if(themeLangHas) cand[nc++]=g_themeLangDir+"/"+tn+".raw565";
      if(!langDefaultWins && g_themeRegionDir.length()>0 && idxHas(g_themeRegionIdx,g_themeRegionN,tn)) cand[nc++]=g_themeRegionDir+"/"+tn+".raw565";
      if(!langDefaultWins && themeMayHaveLogo(tn)) cand[nc++]="/systems/_defaults/_themes/"+g_logoTheme+"/"+tn+".raw565";
      for(int ci=0;ci<nc;ci++)
      {
        display->clearScreen();
        const bool themeOk = drawRaw565(cand[ci]);
        Serial.println("[THEME] " + cand[ci] + (themeOk ? " OK" : " absent"));
        if(themeOk){String png=cand[ci];png.replace(".raw565",".png");currentPngPath=png;pngDrawn=true;return MODE_PNG;}
      }
    }
    if(drawPng(getDP(sysName)+".png")){currentPngPath=getDP(sysName)+".png";pngDrawn=true;return MODE_PNG;}
  }

  if(systemPath.length()>0)
  {
    String sysName=getSysName(systemPath); char t=sysDefaultType(sysName);

    // Ordre explicite selon le type cache:
    // p => PNG (raw565) d'abord
    // g => GIF (raw565pack) d'abord
    // B => GIF (raw565pack) d'abord, PNG (raw565) en repli si echec -- CORRIGE
    // (2026-07-28) : ce commentaire disait auparavant l'inverse ("PNG d'abord
    // puis GIF si echec"), ce qui ne correspondait pas au code juste en
    // dessous (repli sur B: on force raw565pack d'abord (openDG), meme si
    // raw565 existe) ni au meme choix applique pour B ailleurs dans ce
    // fichier (masque d'attente CMD_GAME lent, jeu lent) -- verifie par
    // lecture de code, aucun changement de comportement, uniquement le
    // commentaire qui etait faux.
    if(t=='g')
    {
      // D'abord vÃ©rifier si le PNG est dÃ©jÃ  affichÃ© et Ã  jour (Ã©vite openDG Ã  chaque loop)
      String path=getDP(sysName)+".png";
      if(path==currentPngPath&&pngDrawn) return MODE_PNG;

      if(openDG(sysName)){pngDrawn=false;currentPngPath="";return MODE_GIF;}
      display->clearScreen();
      if(drawPng(path)){currentPngPath=path;pngDrawn=true;return MODE_PNG;}
    }
    else if(t=='p')
    {
      String path=getDP(sysName)+".png";
      if(path==currentPngPath&&pngDrawn) return MODE_PNG;
      display->clearScreen();
      if(drawPng(path)){currentPngPath=path;pngDrawn=true;return MODE_PNG;}
      if(openDG(sysName)){pngDrawn=false;currentPngPath="";return MODE_GIF;}
    }
    else // B ou autre
    {
      // B : on force raw565pack d'abord (openDG), mÃªme si raw565 existe
      String path=getDP(sysName)+".png";
      if(path==currentPngPath&&pngDrawn) return MODE_PNG;  // Ã‰vite openDG() si le PNG est dÃ©jÃ  affichÃ©

      if(openDG(sysName)){pngDrawn=false;currentPngPath="";return MODE_GIF;}

      display->clearScreen();
      if(drawPng(path)){currentPngPath=path;pngDrawn=true;return MODE_PNG;}
    }
  }

  // Fallback final: forcer RAM default.raw565 (Ã©vite tout redÃ©codage PNG en loop())
  gif.close(); gifOpened = false;
  pngDrawn = true;
  currentPngPath = "";
  display->clearScreen();
  if(drawDefaultRaw565Cached()) return MODE_PNG;

  // Si (exceptionnel) la RAM default.raw565 n'est pas disponible, rebasculer sur l'ancien fallback
  char defType=sysDefaultType("default");
  if(defType!='p'&&openDG("default")){pngDrawn=false;currentPngPath="";return MODE_GIF;}
  if(defType!='g'){
    String path=getDP("default")+".png";
    if(path==currentPngPath&&pngDrawn) return MODE_PNG;
    display->clearScreen();
    if(drawPng(path)){currentPngPath=path;pngDrawn=true;return MODE_PNG;}
  }

  if(!pngDrawn&&!gifOpened){display->clearScreen();currentPngPath="";}
  return MODE_BLACK;
}

// --------------------------------------------------
// Playlist
// --------------------------------------------------
String getNextGifSequential()
{
  if(!seqPlaylistFile){seqPlaylistFile=SD.open(playlistCachePath,FILE_READ);if(!seqPlaylistFile)return "";}
  if(!seqPlaylistFile.available()){seqPlaylistFile.seek(0);playIndex=0;}
  while(seqPlaylistFile.available())
  {
    String line=seqPlaylistFile.readStringUntil('\n');line.trim();
    if(line.length()>0){playIndex++;return line;}
  }
  return "";
}

// v78 (2026-08-17) -- Port depuis dev/mame-score-mqtt-bridge (v99+v104+v105+
// v106, deja confirmes/ajustes plusieurs fois sur materiel reel dans cette
// branche source) : garde-fou heap pour le crash REEL confirme et decode via
// addr2line a plusieurs reprises (ELF verifie identique au binaire plante)
// -- getNextGifRandom() -> SD.open(playlistCachePath) -> fs::FS::open() ->
// operator new echoue si le heap contigu disponible est trop bas, exception
// non rattrapee -> abort()+reboot. Se produit typiquement juste apres boot
// (WiFi+MQTT+web fraichement inities, maxAllocHeap observe aussi bas que
// ~4.6 Ko a ce moment precis). Seuil OPEN_NEXT_GIF_MIN_HEAP=4000 : historique
// de calibrage complet (8000 essaye puis abandonne -- bloquait le plateau
// heap stable normal ~4596 en permanence, ecran noir indefini) deja dans la
// memoire projet source, pas rejoue ici. Le try/catch sur getNextGifRandom()
// est un filet de securite EXCEPTION en complement de ce seuil heuristique
// (pas garanti pour tous les fichiers -- crash reel observe a maxalloc=4596,
// DONC AU-DESSUS du seuil 4000) ; meme technique deja utilisee ailleurs dans
// ce fichier pour handleWebConfig(). Sur exception, retourne "" (meme
// comportement que les autres cas d'echec deja geres par les appelants).
const size_t OPEN_NEXT_GIF_MIN_HEAP = 4000;

// v95 -- seuil DEDIE, plus eleve, pour tout site de PREFETCH du GIF suivant
// (getNextGif() appele en dehors du chemin d'ouverture normal deja garde par
// OPEN_NEXT_GIF_MIN_HEAP ci-dessus) -- remonte en portee fichier en v97 car
// UN 2e site d'appel non protege a ete trouve (boucle de frame MODE_GIF dans
// loop(), distinct de celui dans openNextGif()) ; voir le commentaire complet
// pres du 1er site corrige (openNextGif(), v91/v95) pour le detail du crash.
const size_t PREFETCH_NEXT_GIF_MIN_HEAP = 8000;

// v180 -- seuil de securite DEDIE pour le sondage handleUdpCommand() dans les
// boucles d'attente bloquantes (v177/v179) -- retour utilisateur explicite :
// "vaut mieux un lag qu'un blocage". Contrairement a PREFETCH_NEXT_GIF_MIN_HEAP
// ci-dessus (verifie ESP.getMaxAllocHeap(), le plus gros bloc CONTIGU -- reste
// bloque a ~4596 en permanence en usage normal d'apres les logs de cette nuit,
// donc jamais discriminant pour NOTRE cas), ce seuil verifie ESP.getFreeHeap()
// (heap TOTAL libre, fragmente ou pas) -- c'est CETTE valeur qui variait entre
// les episodes sains observes cette nuit (~9000-19000) et les episodes de gel
// UDP permanent, cause encore non elucidee (~5000-6100, voir DECISIONS.md).
// handleUdpCommand() ne fait qu'un malloc(1460) (bien moins que
// PREFETCH_NEXT_GIF_MIN_HEAP, qui protege une operation differente et plus
// couteuse -- SD.open() d'un nouveau fichier), donc un seuil bien plus bas
// suffit tout en restant confortablement au-dessus de la zone a risque
// observee. Si le heap est sous ce seuil, le sondage est simplement saute
// (le lag redevient ce qu'il etait avant v177/v179, uniquement dans ce cas
// precis) plutot que de risquer d'ajouter de la pression d'allocation
// pendant la fenetre la plus suspecte du gel non resolu.
const size_t UDP_POLL_IN_WAIT_MIN_HEAP = 7000;

String getNextGifRandom()
{
  if(gifCount<=0) return "";
  try
  {
    int idx=lastRandomIndex;
    if(gifCount>1){int t=0;while(idx==lastRandomIndex&&t<10){idx=random(0,gifCount);t++;}}
    else idx=0;
    lastRandomIndex=idx;
    if(!idxFileHandle){idxFileHandle=SD.open(playlistIdxPath,FILE_READ);if(!idxFileHandle)return getNextGifSequential();}
    idxFileHandle.seek((uint32_t)idx*4);
    uint32_t offset=0; idxFileHandle.read((uint8_t*)&offset,4);
    File cf=SD.open(playlistCachePath,FILE_READ); if(!cf) return "";
    cf.seek(offset); String line=cf.readStringUntil('\n'); cf.close(); line.trim();
    return line;
  }
  catch (std::exception &e)
  {
    Serial.println(String("[GIF] EXCEPTION rattrapee dans getNextGifRandom() (heap critique, maxalloc=")
                   + String(ESP.getMaxAllocHeap()) + ") : " + e.what());
    return "";
  }
  catch (...)
  {
    Serial.println("[GIF] EXCEPTION inconnue rattrapee dans getNextGifRandom() (maxalloc=" + String(ESP.getMaxAllocHeap()) + ")");
    return "";
  }
}

String getNextGif(){if(gifCount<=0)return "";return playlistRandom?getNextGifRandom():getNextGifSequential();}

// sdAccessMutex retire entierement (2026-08-10) : meme raison que
// gifPlayFrameCompat(), voir son commentaire complet.
void openNextGif()
{
  if (decoWidgetsOnly) { if (currentMode == MODE_PLAYLIST || currentMode == MODE_GIF) { gifOpened = false; currentMode = MODE_BLACK; } return; }   // v299 : widgets seuls, aucune lecture de GIF
  if (ESP.getMaxAllocHeap() < OPEN_NEXT_GIF_MIN_HEAP)
  {
    // v78 -- ce chemin etait totalement SILENCIEUX avant (port depuis
    // dev/mame-score-mqtt-bridge v103 diag) : suspect n°1 de l'ecran noir
    // persistant apres veille. Rate-limite (retente a CHAQUE loop() via
    // requestNextGif -- sans limite, spam total tant que le heap reste bas)
    // a 1 log/3s max.
    static unsigned long s_lastBlockedLogMs = 0;
    if (millis() - s_lastBlockedLogMs >= 3000)
    {
      s_lastBlockedLogMs = millis();
      Serial.println("[HEAP] openNextGif BLOQUE (maxalloc=" + String(ESP.getMaxAllocHeap())
                     + " < " + String(OPEN_NEXT_GIF_MIN_HEAP) + ") -- retente via requestNextGif t=" + String(millis()));
    }
    requestNextGif = true;
    return;
  }
  String next=(nextGifPath.length()>0)?nextGifPath:getNextGif(); nextGifPath="";
  bool ok = (next.length()>0) && openGif(next,false,true,true);
  // v91 -- BUG REEL confirme sur materiel (abort() decode via addr2line, ELF
  // verifie) : ce prefetch (nextGifPath=getNextGif(), execute a CHAQUE
  // ouverture de GIF reussie) n'etait garde par AUCUN controle heap propre --
  // seul le controle d'ENTREE de openNextGif() (ligne ~3821, OPEN_NEXT_GIF_MIN_HEAP)
  // le precedait, mais openGif() qui vient de s'executer juste au-dessus
  // consomme lui-meme du heap, donc le seuil verifie a l'entree n'est plus
  // garanti valide ici. Crash observe : SD.open() -> operator new echoue
  // (shared_ptr<VFSFileImpl>) ET l'allocation de l'exception bad_alloc
  // ELLE-MEME echoue aussi (heap trop bas meme pour ca) -> std::terminate()
  // direct, non rattrapable par le try/catch deja present dans
  // getNextGifRandom() (v78) -- ce filet ne protege QUE le cas ou il reste
  // juste assez de heap pour lever l'exception, pas le cas de double-echec.
  //
  // v94 -- CE MEME CRASH REPRODUIT sur materiel MALGRE le fix v91 ci-dessus
  // (hash ELF verifie, meme ligne exacte) : au moment du crash,
  // ESP.getMaxAllocHeap()==4596, DONC AU-DESSUS du seuil OPEN_NEXT_GIF_MIN_HEAP
  // (4000) -- le garde-fou v91 a laisse passer et le double-echec d'allocation
  // s'est quand meme produit. Cause : 4596 est le plateau heap NORMAL/HABITUEL
  // de ce materiel en fonctionnement courant (deja documente ailleurs dans ce
  // projet), pas une valeur anormalement basse -- OPEN_NEXT_GIF_MIN_HEAP=4000
  // (calibre a l'origine pour un AUTRE point d'appel, le garde d'ENTREE de
  // openNextGif()) ne protege quasiment JAMAIS en pratique pour CETTE
  // allocation precise (make_shared<VFSFileImpl>), qui a besoin de plus de
  // marge que 4596 pour reussir de facon fiable. Fix : seuil DEDIE, plus
  // eleve, uniquement pour ce prefetch -- contrairement au garde d'ENTREE
  // (dont un seuil trop haut avait cause un ecran noir indefini, historique
  // documente), un seuil haut ICI est peu risque : le pire cas est un
  // prefetch simplement saute (retente au prochain appel, le GIF EN COURS
  // reste affiche normalement pendant ce temps, pas d'ecran noir). Constante
  // remontee en portee fichier en v97 (voir sa declaration, un 2e site
  // d'appel non protege trouve ailleurs en a eu besoin aussi).
  if (ok && ESP.getMaxAllocHeap() >= PREFETCH_NEXT_GIF_MIN_HEAP) nextGifPath=getNextGif();
  if (!ok)
  {gifOpened=false;currentMode=MODE_BLACK;display->clearScreen();return;}
  currentMode=MODE_PLAYLIST;
}

void resumePlaylist()
{
  // v85 (2026-08-17) -- BUG REEL confirme sur materiel : plusieurs sites
  // d'appel de resumePlaylist() (deferred "default", auto-resolution des
  // alertes WiFi/RecalBox, "Reprendre DMD" web) ne passaient pas par le
  // case CMD_DEFAULT de processPendingMqttCommand() et donc ne
  // reinitialisaient jamais g_inGameMarquee -- si l'un d'eux s'appliquait
  // pendant qu'une vraie partie etait en cours (ex. "default" differe
  // depuis l'ecran de connexion, applique bien apres qu'un jeu ait
  // demarre), currentMode repassait a MODE_PLAYLIST mais g_inGameMarquee
  // restait bloque a true -- etat incoherent qui empechait silencieusement
  // et indefiniment toute alternance hi-score/game_info de se declencher
  // (elle exige MODE_PNG/MODE_GIF, jamais MODE_PLAYLIST). Corrige
  // individuellement a chaque site connu (voir leurs commentaires), ET ICI
  // en dernier recours centralise : resumePlaylist() signifie TOUJOURS
  // "on quitte ce qui tournait pour la playlist hors-jeu", donc c'est
  // TOUJOURS correct d'y desactiver l'alternance, quel que soit l'appelant
  // (present ou futur).
  // v104 -- g_inGameMarquee retire (hi-score port supprime).
  gif.close(); gifOpened=false; currentPngPath=""; pngDrawn=false;
  if(nextGifFile){nextGifFile.close();nextGifFile=File();}
  nextGifPath=""; freeBigramAll();
  displayedMaskSysName="";
  if(gifCount>0 && !decoWidgetsOnly){currentMode=MODE_PLAYLIST;openNextGif();}   // v299 : widgets seuls = pas de GIF, MODE_BLACK + boucle des widgets (voir loop())
  else{currentMode=MODE_BLACK;display->clearScreen();}
}

// --------------------------------------------------
// Pause/Resume DMD depuis le serveur web (evite les conflits SD)
// --------------------------------------------------
void webDmdPause(const String &msg, uint16_t color)
{
  // v251 -- mode Recalbox natif : l'ecran appartient a EmulationStation (flux ZeDMD) ; ouvrir une page de reglages ne doit ni dessiner « http://ip » ni passer en
  // MODE_CONFIG (ES ne redessine qu'a son prochain evenement : le message resterait, et « Reprendre DMD » ne pouvait rien y changer).
  // v252 -- retour utilisateur : les messages de la page web (« WEB DMD CONFIG » + IP, « Enregistrement »...) doivent rester visibles en mode natif. On efface la dalle et on affiche le message ; les trames d'ES
  // continuent d'etre decodees dans la copie nativeShadow (vpinball_dmd.h v16) sans etre dessinees, puis la copie est redessinee a la reprise (webDmdResume) ou apres 120 s. Ni MODE_CONFIG ni playlist.
  if (recalboxNativeMode)
  {
    if (nativeShadow) { nativeOverlayActive = true; nativeOverlayMs = millis(); }
    showMessage(g_sdOpMsg.length() ? g_sdOpMsg : String("WEB DMD CONFIG"), msg, color);
    Serial.println("[WEB] DMD pause (mode natif, message affiche) : " + msg);
    return;
  }
  g_sdOpSubMsg = msg;
  g_sdOpSubMsgColor = color;
  g_sdOpSubMsgSetAt = millis();
  g_sdOpScrollOffset = 0;
  g_sdOpLastScroll = 0;

  // Fermer
  gif.close(); gifOpened = false; currentPngPath = ""; pngDrawn = false;
  if (nextGifFile) { nextGifFile.close(); nextGifFile = File(); }
  nextGifPath = ""; freeBigramAll(); displayedMaskSysName = "";
  g_configDmdDirty = true;
  decoScratchRelease();   // v339 : mode config = tampons de widgets liberes (RAM pour le reseau)

  g_sdOpInProgress = true;
  currentMode = MODE_CONFIG;

  // Dessiner directement la ligne 2 (permet les progressions depuis les handlers HTTP bloquants)
  webDmdOverlayLine2(msg, color);
}

// Dessine uniquement la ligne 2 (progression) -- SANS fermer gif/changer de
// mode, contrairement a webDmdPause() complet. Utilisee par loop() pour
// afficher la progression de playlistGenTask() (2026-07-28) : la tache ne
// touche jamais gif/display elle-meme (voir commentaire pres de
// PlaylistGenStatus, juste avant #include "web_config.h"), donc c'est loop()
// qui lit son instantane et appelle ceci -- UNIQUEMENT si currentMode vaut
// deja MODE_CONFIG, jamais pour l'y forcer. Corrige au passage un petit bug
// existant : l'ancien webDmdPause() periodique re-coupait une reprise DMD
// faite par l'utilisateur pendant un scan (il fermait gif/repassait en
// MODE_CONFIG a chaque rafraichissement) -- cette version ne touche plus rien
// d'autre que la ligne de texte.
void webDmdOverlayLine2(const String &msg, uint16_t color)
{
  display->fillRect(0, 24, 128, 8, 0);
  display->setTextColor(color);
  display->setCursor(1, 24);
  display->print(msg);
  Serial.println("[WEB] DMD pause: " + msg);
}

// Dessine g_sdOpSubMsg (ligne 2, MODE_CONFIG) avec le cursor X donne --
// factorise le rendu simple/2-couleurs pour eviter de le dupliquer entre
// webDmdForceRedraw() (redessin complet) et le bloc de defilement de
// loop() (2026-08-09, demande utilisateur : faire ressortir le SSID/IP
// du prefixe d'instruction sur l'ecran WiFi de secours -- voir
// g_sdOpSubMsgWhiteFrom).
void drawSdOpSubMsgAt(int x)
{
  if (g_sdOpSubMsgWhiteFrom >= 0 && g_sdOpSubMsgWhiteFrom < (int)g_sdOpSubMsg.length()) {
    String prefix = g_sdOpSubMsg.substring(0, g_sdOpSubMsgWhiteFrom);
    String value = g_sdOpSubMsg.substring(g_sdOpSubMsgWhiteFrom);
    display->setTextColor(g_sdOpSubMsgColor);
    display->setCursor(x, 24);
    display->print(prefix);
    display->setTextColor(0xFFFF); // blanc, fait ressortir le SSID/l'IP
    display->setCursor(x + (int)prefix.length() * 6, 24);
    display->print(value);
  } else {
    display->setTextColor(g_sdOpSubMsgColor);
    display->setCursor(x, 24);
    display->print(g_sdOpSubMsg);
  }
}

// Redessine immediatement l'ecran MODE_CONFIG (les 2 lignes) a partir de
// g_sdOpMsg/g_sdOpSubMsg -- factorise depuis loop() pour pouvoir aussi etre
// appelee depuis un contexte bloquant hors boucle normale si besoin.
void webDmdForceRedraw()
{
  g_configDmdDirty = false;
  g_sdOpScrollOffset = 0;
  g_sdOpScrollOffset1 = 0;
  g_sdOpSubMsgPauseUntil = 0;
  display->clearScreen();
  display->setTextWrap(false);
  display->setTextSize(1);
  display->setTextColor(0xFFE0);
  display->setCursor(1, 4);
  display->print(g_sdOpMsg);
  display->fillRect(0, 24, 128, 8, 0);
  drawSdOpSubMsgAt(1);
}

void webDmdSetMainMsg(const String &msg)
{
  g_sdOpMsg = msg;
  g_sdOpScrollOffset1 = 0;
  g_sdOpLastScroll1 = 0;
  g_configDmdDirty = true;
  Serial.println("[WEB] DMD setMainMsg: " + msg);
}

void webDmdResume()
{
  // Ne redemarre plus l'ESP32 : on quitte simplement le mode config (les
  // ecrans/handlers HTTP restent actifs) et on reprend l'affichage normal.
  // g_sdOpInProgress doit etre remis a false explicitement ici -- avant, un
  // ESP.restart() le remettait a zero gratuitement au boot ; les handlers
  // MQTT (CMD_STOP/CMD_DEFAULT/CMD_SYSTEM/CMD_GAME) l'utilisent pour ignorer
  // toute commande tant que le mode config est actif, donc l'oublier ici
  // bloquerait ces commandes indefiniment apres un "Reprendre DMD".
  Serial.println("[WEB] DMD resume -> retour a l'affichage normal (sans reboot)");
  // v251 -- mode Recalbox natif : rien a reprendre (ni playlist, ni attente de resync, ni horloge) ; l'ecran reste au flux d'EmulationStation. On s'assure juste que le
  // mode « flux ZeDMD » est actif et qu'aucune operation SD n'est marquee en cours.
  if (recalboxNativeMode)
  {
    g_clockPreviewAbort = true;
    g_clockPreviewShown = false;
    g_sdOpInProgress = false;
    if (!vpinballModeActive && vpinballRecvBuf && vpinballDecompBuf) enterVpinballModeInPlace();
    if (nativeOverlayActive) nativeRepaintFromShadow();   // v252 -- redessine la derniere image d'ES a la place du message de la page web
    return;
  }
  // v75 -- si un apercu de theme horloge (CMD_CLOCK_PREVIEW) tourne
  // actuellement dans sa boucle bloquante (showClock(), previewMode), le
  // signaler pour qu'elle s'arrete AU PROCHAIN TOUR (juste apres son appel
  // a handleWebConfig(), qui execute ce handler -- donc quasi immediat).
  // Sans ca, resumePlaylist() ci-dessous ouvre bien le GIF suivant mais
  // showClock() continue a dessiner le theme horloge par-dessus
  // indefiniment (elle ne connait que pendingCmd/hasPendingMqttCommand(),
  // jamais notifie par cet endpoint) -- bug reel constate en test materiel :
  // "Reprendre DMD" clique pendant un apercu actif, le DMD reste bloque sur
  // l'horloge alors que le GIF est bien ouvert en memoire.
  g_clockPreviewAbort = true;
  g_clockPreviewShown = false;   // v241 : la reprise ci-dessous rend l'ecran
  g_sdOpInProgress = false;
  // Demande explicite utilisateur (2026-08-03) : si la Recalbox est deja
  // connectee (MQTT actif), lui laisser reprendre la main plutot que de
  // forcer la playlist -- pendant tout le temps ou le mode config etait
  // actif, les vrais evenements MQTT (system/game) arrivaient bien mais
  // etaient ignores (voir "X ignored (web open)" dans les handlers).
  // v50 -- bug reel confirme (Reprendre DMD alors que RB est en mode
  // clip/demo : plus jamais de reprise playlist) : RB annonce son passage en
  // demo UNE SEULE FOIS (CMD_DEFAULT/CMD_STARTCLIP), pas a chaque nouveau
  // clip -- attendre un nouveau message ici bloquait donc indefiniment sur
  // l'ecran d'attente, RB n'ayant plus rien de neuf a annoncer. Fix : utilise
  // g_lastMqttWasDefault (dernier contenu REELLEMENT affiche avant l'ouverture
  // du mode config) pour decider. Si le dernier etat connu etait deja la
  // playlist/l'ecran d'attente (RB en demo), reprend directement la playlist
  // -- cet etat reste valide, pas besoin d'attendre RB. Si c'etait un
  // system/jeu precis, affiche l'ecran d'attente comme avant (pourrait etre
  // perime, mieux vaut attendre une confirmation fraiche -- partie en cours
  // par ex.). Si MQTT n'est PAS connecte (Recalbox injoignable), aucune
  // autre source de contenu -- comportement inchange, reprend la playlist.
  // v203 - 2026-09-12 - safe-modify - BUG REEL corrige (retour utilisateur
  // en direct : "reprendre DMD -> playlist au lieu de l'etat actuel de
  // RB1"). Cette garde datait de l'ere MQTT (v50, 2026-08-03) et n'a
  // JAMAIS ete adaptee au passage UDP : mqttClient.connected() est
  // TOUJOURS false en UDP (MQTT_ENABLED=false, le client MQTT n'est meme
  // plus connecte) -- la condition etait donc IMPOSSIBLE a satisfaire,
  // cette branche (attendre une confirmation fraiche avant de choisir)
  // n'a jamais pu s'executer depuis la bascule transport, resumePlaylist()
  // etait systematiquement appelee en aveugle. Fix : meme mecanisme que la
  // (re)connexion WiFi (sendUdpHello(), voir son site d'appel dans loop())
  // -- si le WiFi est up, demande un resync complet a RB1 (etat REEL
  // courant : jeu/demo/gameclip/navigation, dmd_udp_resync.py deja a jour
  // pour reconnaitre tous ces cas, voir DECISIONS.md) au lieu de forcer la
  // playlist a l'aveugle. Ecran d'attente (CMD_WAITING_MQTT, deja
  // transport-agnostique, voir son propre commentaire) affiche pendant ce
  // temps, avec son repli existant sur playlist en cas de non-reponse
  // (meme filet que le boot). resumePlaylist() direct seulement si le
  // WiFi lui-meme est down (rien a demander a personne).
  if (WiFi.status() == WL_CONNECTED)
  {
    sendUdpHello(); broadcastFeatureStatus();
    // v224 -- BUG REEL (retour utilisateur : "RecalBox connectee" affiche alors
    // que RB2 est eteinte, puis remplace par "RB hors ligne") : le fix v210
    // (ecran "connectee" seulement sur un vrai PONG) n'avait couvert QUE le
    // chemin de reconnexion WiFi de loop(). CE chemin -- toute reprise du DMD
    // (bouton "Reprendre DMD", Enregistrer de la page d'accueil web, sortie du
    // mode Pinball) -- postait toujours CMD_WAITING_MQTT sans aucune preuve que
    // la Recalbox soit joignable (sendUdpHello() est fire-and-forget). Desormais :
    // ecran d'attente seulement si un paquet de la Recalbox a ete recu
    // recemment (2 intervalles de ping) ; sinon playlist tout de suite et
    // g_pendingConnectedScreenOnPong -- l'ecran "connectee" n'apparait alors
    // qu'au premier vrai PONG, comme apres une reconnexion WiFi.
    bool rbHeardRecently = (g_lastUdpSeenMs != 0) && ((millis() - g_lastUdpSeenMs) < (2UL * UDP_PING_INTERVAL_MS));
    if (rbHeardRecently)
    {
      if (mqttCmdMutex != nullptr && xSemaphoreTake(mqttCmdMutex, pdMS_TO_TICKS(100)) == pdTRUE)
      {
        pendingCmd = MqttCommand(MqttCommand::CMD_WAITING_MQTT, "");
        xSemaphoreGive(mqttCmdMutex);
      }
    }
    else
    {
      g_pendingConnectedScreenOnPong = true;
      resumePlaylist();
    }
  }
  else
  {
    // v104 -- g_inGameMarquee retire (hi-score port supprime).
    resumePlaylist();
  }
}

// Marque first_boot=0 dans config.ini. PLUS APPELEE AUTOMATIQUEMENT depuis
// le 2026-08-05 (bug corrige, demande utilisateur -- etape 3 de la logique
// cible) : le simple affichage d'une page ne doit plus effacer first_boot,
// seule une sauvegarde reellement complete (playlist + IP Recalbox,
// handleWebConfigSave() dans web_config.h) le fait desormais. Conservee
// definie (plus aucun appelant actuel) au cas ou un declenchement manuel
// explicite serait utile plus tard -- cout nul.
void clearFirstBoot()
{
  if (!g_firstBoot) return;
  g_firstBoot = false;
  String all;
  File cfg = SD.open("/config.ini", FILE_READ);
  if (cfg) {
    while (cfg.available()) all += (char)cfg.read();
    cfg.close();
  }
  // Chercher et remplacer first_boot=1 par first_boot=0, ou ajouter si absent
  int pos = all.indexOf("first_boot=");
  if (pos >= 0) {
    int eol = all.indexOf('\n', pos);
    if (eol < 0) eol = all.length();
    String before = all.substring(0, pos);
    String after = all.substring(eol + 1);
    all = before + "first_boot=0\n" + after;
  } else {
    if (all.length() > 0 && all[all.length()-1] != '\n') all += "\n";
    all += "first_boot=0\n";
  }
  cfg = SD.open("/config.ini", FILE_WRITE);
  if (cfg) { cfg.print(all); cfg.close(); Serial.println("[BOOT] first_boot=0 written to config.ini"); }
}

// v318 -- remplace config.ini par /config.tmp (complet) ; cfgRecoverAtBoot() termine l'operation si l'alimentation a saute entre le remove et le rename
bool cfgCommitTmp()
{
  if (!SD.exists("/config.tmp")) return false;
  if (SD.exists("/config.ini")) SD.remove("/config.ini");
  const bool ok = SD.rename("/config.tmp", "/config.ini");
  Serial.println(String("[CFGWRITE] remplacement config.ini ") + (ok ? "OK" : "ECHEC"));
  return ok;
}
void cfgRecoverAtBoot()
{
  if (!SD.exists("/config.tmp")) return;
  if (!SD.exists("/config.ini")) { const bool ok = SD.rename("/config.tmp", "/config.ini"); Serial.println(String("[CFGWRITE] config.ini absent : config.tmp restaure ") + (ok ? "OK" : "ECHEC")); }
  else { SD.remove("/config.tmp"); Serial.println("[CFGWRITE] config.tmp incomplet supprime"); }
}

// Ecrit une cle=valeur dans config.ini: remplace la ligne existante si presente,
// sinon l'ajoute a la fin. Meme pattern que clearFirstBoot() ci-dessus, generalise
// pour les flags ajoutes pour le mode secours WiFi (force_ap_recovery).
void writeConfigFlag(const String &key, const String &value)
{
  String keys[1] = { key };
  String values[1] = { value };
  writeConfigFlags(keys, values, 1);
}

// Meme resultat que d'appeler writeConfigFlag() plusieurs fois de suite,
// mais en UNE SEULE lecture + UNE SEULE ecriture de config.ini au lieu
// d'une par cle (2 SD.open() total, pas 2*count) -- ajoutee suite a un bug
// rapporte (retour utilisateur, 2026-09-13) : la sauvegarde WiFi depuis la
// page AP de premier demarrage (handleWebConfigSaveAP(), web_config.h)
// enchainait 5 appels a writeConfigFlag() (10 SD.open() d'affilee) pour
// persister wifi_enabled/wifi_ssid/wifi_password/wifi_static_enabled/
// wifi_static_ip -- exposition elevee au meme crash SD.open()/allocation
// heap deja documente et partiellement mitige ailleurs dans ce firmware
// (v201/v202, openGifImpl()) ; un crash pendant cette rafale d'ecritures
// redemarre l'ESP32 avant que le fichier soit complete, ce qui de
// l'exterieur ressemble a "ca a sauvegarde puis redemarre" alors que
// config.ini n'a jamais ete touche -- symptome rapporte : apres avoir
// configure le WiFi depuis l'AP de premier demarrage et redemarre, le DMD
// rebouclait sur l'AP au lieu de rejoindre le reseau (wifi_ssid absent de
// config.ini a la relecture). Cause non confirmee formellement (pas
// d'acces serie sur l'unite en cause, deja installee sur la borne), mais
// coherente avec le pattern de crash deja connu -- fix a cout nul dans
// tous les cas (moins d'ouvertures SD = moins d'exposition, quelle que
// soit la cause exacte).
void writeConfigFlags(const String keys[], const String values[], int count)
{
  // v2 (2026-09-13) -- instrumentation temporaire ajoutee pour localiser
  // precisement l'echec reel confirme par capture serie en direct (retour
  // utilisateur : sauvegarde WiFi depuis l'AP de 1er demarrage -> 2 essais
  // "verification echouee" espaces d'environ 5s chacun -> config.ini
  // toujours sans wifi_ssid apres reboot). Jusqu'ici aucune des 2
  // SD.open() de cette fonction n'etait loguee -- impossible de savoir
  // laquelle echoue (lecture ? ecriture ?) ni pourquoi chaque essai rate
  // prend ~5s (BEAUCOUP plus qu'une simple ouverture SD normale, suggere
  // un timeout/retry interne plutot qu'un echec immediat). Log minimal
  // (quelques Serial.println, pas de travail lourd) : succes/echec de
  // chaque open(), nombre d'octets lus/ecrits, duree de chaque etape.
  unsigned long t0 = millis();
  String all;
  File cfg = SD.open("/config.ini", FILE_READ);
  bool readOk = (bool)cfg;
  Serial.println("[CFGWRITE] read-open " + String(readOk ? "OK" : "ECHEC") + " (" + String(millis() - t0) + "ms)");
  if (cfg) { while (cfg.available()) all += (char)cfg.read(); cfg.close(); }
  Serial.println("[CFGWRITE] read-done len=" + String(all.length()) + " (" + String(millis() - t0) + "ms)");
  // v3 (2026-09-13) -- BUG REEL corrige, trouve en instrumentant cette
  // fonction pendant le diagnostic de la boucle AP : si la lecture ci-dessus
  // echoue (SD.open() en lecture rate -- observe reellement, carte SD
  // suspectee defaillante par ailleurs), 'all' reste vide et le code
  // continuait tout droit vers l'ECRITURE avec ce contenu vide : le fichier
  // ecrit ne contenait plus QUE les cles patchees ici (5 cles WiFi dans le
  // cas de handleWebConfigSaveAP()), toutes les autres cles deja presentes
  // (playlist, recalbox_ip, language, brightness, clock_*...) etaient
  // SILENCIEUSEMENT PERDUES -- exactement ce que l'utilisateur avait
  // explicitement demande d'eviter ("bien preserver ce qui existe deja sur
  // le .ini, ne pas l'effacer"). Mieux vaut ne PAS ecrire du tout dans ce
  // cas (le mecanisme de verification/retry deja en place dans
  // handleWebConfigSaveAP() rappellera cette fonction) que de detruire le
  // fichier avec un contenu partiel. Ne bloque QUE si le fichier existant
  // n'a pas pu etre lu ET n'etait pas simplement vide/absent (all.length()
  // reste a 0 dans les 2 cas -- readOk distingue "SD.open() a echoue" de
  // "fichier ouvert mais vide", seul le 1er cas est une vraie perte de
  // donnees a eviter).
  if (!readOk) {
    Serial.println("[CFGWRITE] ABANDON (lecture impossible, ecriture aurait efface le contenu existant)");
    return;
  }
  for (int i = 0; i < count; i++) {
    String needle = keys[i] + "=";
    int pos = all.indexOf(needle);
    if (pos >= 0) {
      int eol = all.indexOf('\n', pos);
      if (eol < 0) eol = all.length();
      all = all.substring(0, pos) + needle + values[i] + "\n" + all.substring(eol + 1);
    } else {
      if (all.length() > 0 && all[all.length()-1] != '\n') all += "\n";
      all += needle + values[i] + "\n";
    }
  }
  unsigned long t1 = millis();
  // v318 -- ECRITURE ATOMIQUE : le contenu complet est d'abord ecrit dans /config.tmp, puis seulement remplace config.ini (cfgCommitTmp). Une coupure d'alimentation pendant l'ecriture
  // laissait un config.ini tronque (WiFi perdu, DMD en mode AP, 13/10) ; maintenant l'ancien fichier reste intact tant que le nouveau n'est pas complet.
  cfg = SD.open("/config.tmp", FILE_WRITE);
  bool writeOk = (bool)cfg;
  Serial.println("[CFGWRITE] write-open " + String(writeOk ? "OK" : "ECHEC") + " (" + String(millis() - t1) + "ms)");
  if (cfg) {
    size_t written = cfg.print(all); cfg.close();
    Serial.println("[CFGWRITE] write-done bytes=" + String(written) + "/" + String(all.length()) + " (" + String(millis() - t1) + "ms)");
    if (written != all.length()) { SD.remove("/config.tmp"); Serial.println("[CFGWRITE] ABANDON (ecriture incomplete, config.ini conserve)"); }
    else cfgCommitTmp();
  }
  Serial.println("[CFGWRITE] total " + String(millis() - t0) + "ms");
}

// --------------------------------------------------
// Traductions des bannieres informatives DMD (fr/en/es, pilotees par
// uiLanguage/config.ini "language="). Les libelles techniques courts
// (WIFI OK, NTP, BT ON/OFF, brightness%, splash boot) restent volontairement
// non traduits -- deja compacts/quasi universels sur un ecran 128x32.
// Accents volontairement omis (police ecran/encodage source ASCII, meme
// convention que le reste des commentaires de ce fichier).
// --------------------------------------------------
String trOpenBrowserAt(const String &ip)
{
  if (uiLanguage == "en") return "Open a browser at http://" + ip;
  if (uiLanguage == "es") return "Abra un navegador en http://" + ip;
  return "Ouvrez un navigateur sur http://" + ip;
}

String trWifiRecoveryCountdown(unsigned long seconds)
{
  String base;
  if (uiLanguage == "en") base = "WiFi Recovery ";
  else if (uiLanguage == "es") base = "Recuperacion WiFi ";
  else base = "Secours WiFi ";
  return base + String(seconds) + "s";
}

String trConnectWifiMsg()
{
  if (uiLanguage == "en") return "Connect to WiFi RecalBox-DMD-Config";
  if (uiLanguage == "es") return "Conectese al WiFi RecalBox-DMD-Config";
  return "Connectez-vous au WiFi RecalBox-DMD-Config";
}

// Texte superpose a l'image de secours (default.raw565) affichee a la
// connexion MQTT (CMD_WAITING_MQTT) -- demande utilisateur (2026-07-28).
// Sur 2 lignes depuis v54 (l1/l2 en sortie) -- voir changelog.
void trRecalboxConnected(String &l1, String &l2)
{
  l1 = "RecalBox";
  if (uiLanguage == "en") { l2 = "connected :)"; return; }
  if (uiLanguage == "es") { l2 = "conectada :)"; return; }
  l2 = "connectee :)";
}

// Texte de l'indicateur "RecalBox non connectee" (2026-08-05, demande
// utilisateur) -- WiFi OK mais mqttClient.state()==-2, voir declaration
// de g_recalboxDisconnectedPending. Sur 2 lignes depuis v54 (l1/l2 en
// sortie, symbole ":/" -- voir changelog).
void trRecalboxDisconnected(String &l1, String &l2)
{
  l1 = "RecalBox";
  if (uiLanguage == "en") { l2 = "offline :/"; return; }
  if (uiLanguage == "es") { l2 = "offline :/"; return; }
  l2 = "hors ligne :/";
}

// Texte de l'alerte "No wifi, No Recalbox" -- desormais traduit depuis
// v54 (etait volontairement fixe non traduit depuis le 2026-08-05, voir
// changelog) : symbole ":(" en fin de 2e ligne.
void trNoWifiNoRecalbox(String &l1, String &l2)
{
  if (uiLanguage == "en") { l1 = "No wifi"; l2 = "No Recalbox :("; return; }
  if (uiLanguage == "es") { l1 = "Sin wifi"; l2 = "Sin Recalbox :("; return; }
  l1 = "Pas de wifi";
  l2 = "Pas de Recalbox :(";
}

// Dessine (visible=true) ou efface (visible=false) un texte sur 2 lignes
// centrees horizontalement/verticalement, avec police ADAPTATIVE (taille
// 2, plus lisible, si les 2 lignes tiennent dans RAW565_W ; repli taille
// 1 sinon) et la meme ombre noire que l'ancien rendu 1 ligne. Restaure le
// fond depuis le cache RAM de l'image de secours (PAS un bandeau noir --
// bug remonte en test reel 2026-08-03, voir ancien commentaire), sur la
// hauteur totale du bloc de 2 lignes desormais (au lieu d'une seule).
// Remplace la logique dupliquee des 3 fonctions de dessin (2026-08-07,
// demande utilisateur -- alertes de connexion sur 2 lignes + symboles).
void drawTwoLineCenteredOverlay(bool visible, const String &line1, const String &line2, uint16_t color)
{
  int size = 2;
  if ((int)line1.length() * 12 > RAW565_W || (int)line2.length() * 12 > RAW565_W) size = 1;
  const int charW = 6 * size;
  const int lineH = 8 * size;
  const int blockH = lineH * 2;
  const int textY0 = (RAW565_H - blockH) / 2;

  if (defaultRaw565Cached && defaultRaw565Buf) {
    for (int y = textY0; y < textY0 + blockH && y < RAW565_H; y++)
      display->drawRGBBitmap(0, y, defaultRaw565Buf + (size_t)y * RAW565_W, RAW565_W, 1);
  } else {
    display->fillRect(0, textY0, RAW565_W, blockH, 0);
  }
  if (!visible) return;

  display->setTextWrap(false);
  display->setTextSize(size);
  const String *lines[2] = {&line1, &line2};
  for (int i = 0; i < 2; i++) {
    const String &txt = *lines[i];
    int textW = (int)txt.length() * charW;
    int x = (RAW565_W - textW) / 2;
    if (x < 0) x = 0;
    int y = textY0 + i * lineH;
    display->setTextColor(display->color565(0, 0, 0));
    display->setCursor(x + 1, y + 1);
    display->print(txt);
    display->setTextColor(color);
    display->setCursor(x, y);
    display->print(txt);
  }
}

// Dessine (visible=true) ou efface (visible=false) le texte "RecalBox
// connectee", centre horizontalement ET verticalement, avec la meme ombre
// noir/blanc qu'avant -- clignotant pendant tout l'affichage (voir loop(),
// toggle periodique). Centre horizontal calcule dynamiquement (largeur
// variable selon la langue) plutot qu'une position fixe.
void drawRecalboxConnectedOverlay(bool visible)
{
  String l1, l2;
  trRecalboxConnected(l1, l2);
  drawTwoLineCenteredOverlay(visible, l1, l2, display->color565(0, 255, 0));
}

// Dessine (visible=true) ou efface (visible=false) le texte rouge
// clignotant "No wifi, No Recalbox" -- meme structure que
// drawRecalboxConnectedOverlay() ci-dessus (restauration du fond depuis
// le cache RAM de l'image de secours, centrage horizontal/vertical, ombre
// noire) mais texte fixe non traduit (2026-08-05, demande utilisateur --
// meme convention que les libellés techniques courts de ce fichier,
// jamais traduits : "WIFI OK", "NTP", etc.) et couleur rouge au lieu de
// blanc, pour signaler une situation anormale (WiFi injoignable) plutot
// qu'un etat normal d'attente.
void drawNoWifiNoRecalboxOverlay(bool visible)
{
  String l1, l2;
  trNoWifiNoRecalbox(l1, l2);
  drawTwoLineCenteredOverlay(visible, l1, l2, display->color565(255, 0, 0));
}

// Declenche l'affichage de l'alerte "No wifi, No Recalbox" (image de
// secours + texte rouge clignotant, 5s puis retour auto a la playlist --
// voir g_noWifiRecalboxScreenActive/g_noWifiRecalboxUntilMs et le bloc
// loop() qui pilote le clignotement + l'auto-resolution). Appelee depuis
// loop() a un point ou rien d'important n'est en train de jouer (entre
// deux GIFs en MODE_PLAYLIST, ou immediatement si aucune playlist n'est
// active) -- jamais depuis mqttTask() (tache de fond, pas de dessin direct
// hors thread principal, meme regle que le reste de ce fichier).
void showNoWifiRecalboxAlert()
{
  // v218 -- meme garde que showRecalboxDisconnectedAlert() (table Pinball en cours).
  if (vpinballModeActive) { g_noWifiRecalboxPending = false; return; }
  gif.close(); gifOpened=false; currentPngPath=String(DEFAULT_RAW565_PATH); pngDrawn=true;
  display->clearScreen();
  bool okDraw = drawDefaultRaw565Cached();
  currentMode = okDraw ? MODE_PNG : MODE_BLACK;
  if (okDraw) drawNoWifiNoRecalboxOverlay(true);
  g_noWifiRecalboxScreenActive = true;
  g_noWifiRecalboxUntilMs = millis() + NO_WIFI_ALERT_DISPLAY_MS;
  g_noWifiRecalboxPending = false;
  Serial.println("[WIFI] No wifi, No Recalbox -- alerte affichee");
}

// Dessine (visible=true) ou efface (visible=false) le texte orange
// clignotant "RecalBox non connectee" -- meme structure que
// drawRecalboxConnectedOverlay()/drawNoWifiNoRecalboxOverlay() (restauration
// du fond depuis le cache RAM de l'image de secours, centrage, ombre
// noire), texte TRADUIT (trRecalboxDisconnected()) et couleur orange.
void drawRecalboxDisconnectedOverlay(bool visible)
{
  String l1, l2;
  trRecalboxDisconnected(l1, l2);
  drawTwoLineCenteredOverlay(visible, l1, l2, display->color565(255, 140, 0));
}

// Declenche l'affichage de l'alerte "RecalBox non connectee" -- meme
// mecanisme que showNoWifiRecalboxAlert() (voir son commentaire), drapeau
// et duree d'affichage dedies.
void showRecalboxDisconnectedAlert()
{
  // v218 -- pas d'alerte par-dessus une table Pinball en cours (la Recalbox,
  // chargee par VPX, repond parfois tard aux PING).
  if (vpinballModeActive) { g_recalboxDisconnectedPending = false; return; }
  gif.close(); gifOpened=false; currentPngPath=String(DEFAULT_RAW565_PATH); pngDrawn=true;
  display->clearScreen();
  bool okDraw = drawDefaultRaw565Cached();
  currentMode = okDraw ? MODE_PNG : MODE_BLACK;
  if (okDraw) drawRecalboxDisconnectedOverlay(true);
  g_recalboxDisconnectedScreenActive = true;
  g_recalboxDisconnectedUntilMs = millis() + NO_WIFI_ALERT_DISPLAY_MS;
  g_recalboxDisconnectedPending = false;
  Serial.println("[CMD] RecalBox non connectee -- alerte affichee");
}

String trOpenUrl(const String &ip)
{
  if (uiLanguage == "en") return "Open http://" + ip;
  if (uiLanguage == "es") return "Abrir http://" + ip;
  return "Ouvrir http://" + ip;
}

String trConfigPageMsg()
{
  if (uiLanguage == "en") return "Configuration page";
  if (uiLanguage == "es") return "Pagina de configuracion";
  return "Page de configuration";
}

// Ligne 2 de l'ecran secours WiFi : prefixe l'instruction avant le SSID/l'IP
// (demande utilisateur) -- toggle toutes les 6s (au lieu de 2s) dans
// maintainApRecovery() pour laisser le defilement horizontal le temps
// d'avancer sur ces chaines plus longues (depassent 128px).
String trJoinWifi(const String &ssid)
{
  if (uiLanguage == "en") return "Join the wifi " + ssid;
  if (uiLanguage == "es") return "Unase al wifi " + ssid;
  return "Rejoignez le wifi " + ssid;
}

String trOpenInBrowser(const String &url)
{
  if (uiLanguage == "en") return "Open in a browser " + url;
  if (uiLanguage == "es") return "Abra en un navegador " + url;
  return "Ouvrez dans un navigateur " + url;
}

// --------------------------------------------------
// MQTT command processing
// --------------------------------------------------
// Debug verbeux de CMD_GAME (2026-08-09, demande utilisateur) : desactive
// par defaut pour tester si cela reduit la fragmentation heap observee
// (plusieurs abort() dans lock_init_generic lors d'ouvertures de fichier
// -- piste : les nombreuses concatenations de String Arduino dans ces
// logs, qui tournent a CHAQUE changement de jeu, pourraient contribuer a
// la fragmentation sur une session avec beaucoup de changements rapides
// -- pas confirme, juste teste). Repasser a true pour retrouver le detail
// complet si besoin de deboguer a nouveau le flux CMD_GAME.
const bool CMD_GAME_DEBUG_LOGS = true; // v98 -- reactive : meme symptome recurrent (currentPngPath bloque sur le placeholder "RB connectee" en boucle) observe MEME apres le fix v97 (slot dedie pour game) -- besoin de confirmer si CMD_GAME est bien recu/traite cette fois, ou si un autre mecanisme est en cause

// v110 -- CMD_SCORE/MODE_SCORE (voir entete changelog). Duree fixe d'affichage
// avant retour automatique au jeu -- c'est LA garantie anti-blocage demandee
// par l'utilisateur, ne depend d'aucun message RB ulterieur. g_modeBeforeScore
// memorise le mode a restaurer (MODE_GIF ou MODE_PNG selon ce qui tournait
// avant le score) ; g_scoreShowUntilMs est l'echeance absolue (millis()).
const unsigned long SCORE_DISPLAY_DURATION_MS = 6000;
// v111 -- duree PAR MESSAGE optionnelle (demande utilisateur explicite --
// pagination "scroll bete" cote script RB, dmd_score.sh v6, qui a besoin
// de durees plus courtes/differenciees par type de page pour tester la
// vitesse de lecture). Prefixe optionnel "@<ms>|" en tete du payload
// CMD_SCORE (voir case MqttCommand::CMD_SCORE) -- SANS ce prefixe,
// comportement 100% inchange (SCORE_DISPLAY_DURATION_MS, ex.
// marquee/cmd/score venant de dmd_achievement.sh, jamais mis a jour pour
// ce prefixe). Bornes de securite : en-deca de MIN, un enchainement de
// pages deviendrait illisible/aveuglant ; au-dela de MAX, aucun interet
// (le round-robin cote RB a de toute facon son propre rythme).
const long SCORE_DURATION_OVERRIDE_MIN_MS = 500;
const long SCORE_DURATION_OVERRIDE_MAX_MS = 15000;
DisplayMode   g_modeBeforeScore  = MODE_BLACK;
unsigned long g_scoreShowUntilMs = 0;

// CMD_GAME_MIN_HEAP_FOR_FILE_OPEN deplacee plus haut dans le fichier en
// v62 (avant drawRaw565(), qui en depend desormais -- garde-fou
// centralise) -- voir sa declaration/changelog complet juste avant
// drawDefaultRaw565Cached().

// v110 -- ombre portee (1px, noir) derriere le texte principal -- reprend
// le style visuel de l'ancien drawOverlayTextShadowed() (branche
// dev-mame-score-mqtt-bridge, retire ici en v104 avec tout le reste du
// sous-systeme overlay) : ameliore juste la lisibilite sur fond de LEDs,
// AUCUNE logique d'etat/timing associee (pure fonction de dessin,
// appelee une seule fois par ecran -- pas de risque ajoute).
void drawScoreTextShadowed(int x, int y, const String &s, uint16_t mainColor)
{
  display->setTextColor(display->color565(0, 0, 0));
  display->setCursor(x + 1, y + 1);
  display->print(s);
  display->setTextColor(mainColor);
  display->setCursor(x, y);
  display->print(s);
}

// v118 -- avance reelle (xAdvance) du caractere c dans la police TomThumb
// -- necessaire pour l'espacement inter-caractere manuel de l'ecran
// DESCRIPTION (voir drawScoreScreen()/isDescriptionScreen). Lit
// directement TomThumbGlyphs[] (defini par Fonts/TomThumb.h, plage
// 0x20-0x7E) plutot que via display->gfxFont : ce dernier est `protected`
// dans Adafruit_GFX (inaccessible depuis ici, erreur de compilation
// constatee au 1er essai) -- sans interet de toute facon, cette fonction
// n'est appelee que pour CETTE police precise. Repli a 4px si le
// caractere est hors de la plage couverte (securite, ne devrait jamais
// arriver avec le texte MAJUSCULES pur ASCII envoye ici). pgm_read_byte
// -- meme convention qu'Adafruit_GFX.cpp en interne (TomThumbGlyphs[] est
// PROGMEM) -- no-op sur ESP32 (flash mappee en memoire) mais garde le
// code portable.
uint8_t tomThumbCharAdvance(char c)
{
  uint8_t uc = (uint8_t)c;
  if (uc < 0x20 || uc > 0x7E) return 4;
  return pgm_read_byte(&TomThumbGlyphs[uc - 0x20].xAdvance);
}

// v110 -- rendu MODE_SCORE : ecran plein, jusqu'a 4 lignes (128x32, taille de
// texte 1 = 8px/ligne -> tient exactement), payload decoupe sur "|" (format
// deja utilise par l'ancien systeme hi-score avant retrait v104, ex.
// "HI-SCORE|1 MAA 283200|2 CAP 30000|..."). Presentation reprise de l'ancien
// systeme (ombre portee, titre centre en or, rangs coupes sur le DERNIER
// espace pour colorer nom/score separement -- voir memoire projet) --
// demande utilisateur explicite (2026-08-19) : "ameliorer la presentation
// comme sur l'autre branche de dev". Volontairement SANS le defilement
// vertical/emphase rang-1-en-gros-caracteres de l'ancien systeme -- ca
// ajoutait un etat/timing anime (g_overlayScrollTop, pause sur le rang 1,
// etc.) coherent avec la philosophie "DMD bete" a eviter ici : si plus de 4
// champs sont envoyes, seuls les 4 premiers s'affichent (statique, aucune
// troncature dangereuse, juste moins d'info visible). Ne touche JAMAIS
// gifOpened/currentPngPath/pngDrawn -- le jeu en dessous reste intact.
void drawScoreScreen(const String &payload)
{
  display->clearScreen();
  display->setTextWrap(false);
  // v114 -- reset defensif de la police (voir TomThumb, ecran DESCRIPTION
  // plus bas) -- garantit que la police classique est toujours le point de
  // depart de CET appel, quel que soit l'etat laisse par un appel precedent.
  display->setFont(NULL);
  uint16_t gold  = display->color565(255, 200, 0); // convention "highscore" deja utilisee ailleurs (ex. showClock())
  uint16_t white = display->color565(235, 235, 235);
  // v115 -- palette UNIFIEE entre tous les ecrans (demande utilisateur
  // explicite : "unifie les couleurs des differents elements entre les
  // tableaux" + "le titre ne doit pas avoir la meme couleur que les
  // sous-titres ou le texte -- actuellement les scores sont de la meme
  // couleur que le titre") -- 3 roles COHERENTS partout : titleColor pour
  // TOUS les titres (HI-SCORE/INFOS/DESCRIPTION, plus utilise gold), white
  // pour le "libelle/nom" (nom de rang, libelle INFOS, texte DESCRIPTION),
  // gold pour la "valeur/donnee" (score de rang, valeur INFOS) -- remplace
  // les infoLabelColor/infoValueColor dediees (v112) par ce meme motif
  // white/gold deja utilise pour hi-score.
  // v117 -- couleur du titre plus vive (retour utilisateur : "elle se
  // rapproche trop du blanc") -- bleu-violet sature, sans ambiguite avec
  // le blanc (235,235,235) ni l'or des scores.
  uint16_t titleColor = display->color565(90, 90, 255);
  // v111 -- rang 1 mis en valeur (demande utilisateur explicite, "fais 1
  // page avec rang 1 plus gros ... et/ou avec couleur differente") :
  // couleur dediee, distincte de l'or utilise partout ailleurs -- exception
  // deliberee a la palette unifiee ci-dessus (emphase specifique du rang 1).
  uint16_t rank1Color = display->color565(255, 90, 40);

  // v111 -- titre (1ere ligne) extrait A PART, avant la boucle -- necessaire
  // pour decider du mode de rendu (hiscore rang-1-en-gros / infos couleurs /
  // generique) AVANT de traiter le reste du payload.
  int firstSep = payload.indexOf('|');
  String title = (firstSep == -1) ? payload : payload.substring(0, firstSep);
  String rest  = (firstSep == -1) ? String("") : payload.substring(firstSep + 1);

  // v113 -- page 1 hi-score (dmd_score.sh v6, pagination "scroll bete") --
  // CORRIGE suite au 1er test reel (retour utilisateur : "le rang 1 doit
  // etre affiche en taille 2 [ligne], pas sur 2 lignes, le titre a
  // disparu") : titre "HI-SCORE" RESTAURE (centre, or, taille 1, 8px) ;
  // rang 1 desormais sur UNE SEULE ligne en taille 2 (nom+score ensemble,
  // pas nom en taille 1 puis score en taille 2 sur une 2e ligne comme
  // avant) ; rang 2 en taille normale en dessous. 8+16+8=32px, tient
  // exactement. Le numero de rang ("1 ") est retire du nom affiche en gros
  // (implicite -- 1er rang juste sous le titre -- le garder ferait
  // deborder l'ecran pour un score a 6+ chiffres : 128px / 12px par
  // caractere en taille 2 = ~10-11 caracteres de budget).
  // v116 -- BUG REEL corrige (retour utilisateur : "la page 2 hi-score n'a
  // pas son titre") -- le titre doit PERSISTER sur toutes les pages (regle
  // deja actee, voir INFOS/DESCRIPTION qui le font deja correctement).
  // Auparavant, page 2 (rangs 3/4/5) envoyait un titre VIDE specifiquement
  // pour eviter de declencher le rendu special "rang 1 en gros" -- au prix
  // de perdre le titre. Fix : le titre "HI-SCORE" est desormais envoye sur
  // les 2 pages (voir dmd_score.sh v12) ; la distinction page1/page2 se
  // fait maintenant sur le CONTENU (rest commence par "1 " = le rang 1 est
  // present = page 1) plutot que sur le titre.
  if (title == "HI-SCORE" && rest.startsWith("1 ")) {
    int y = 0;
    display->setTextSize(1);
    { int tx = (RAW565_W - (int)title.length() * 6) / 2; if (tx < 0) tx = 0;
      drawScoreTextShadowed(tx, y, title, titleColor); }
    y += 8;
    int start = 0;
    int rankIdx = 0;
    while (start <= (int)rest.length() && rankIdx < 2) {
      int sep = rest.indexOf('|', start);
      String line = (sep == -1) ? rest.substring(start) : rest.substring(start, sep);
      int sp = line.lastIndexOf(' ');
      String name = (sp > 0) ? line.substring(0, sp) : line;
      String scoreVal = (sp > 0) ? line.substring(sp + 1) : "";
      if (rankIdx == 0) {
        String bigName = name;
        int firstSpace = name.indexOf(' ');
        if (firstSpace > 0) bigName = name.substring(firstSpace + 1); // retire le numero de rang
        display->setTextSize(2);
        drawScoreTextShadowed(1, y, bigName, white);
        // v157 -- score du rang 1 ALIGNE A DROITE (retour utilisateur sur
        // materiel reel : "le score est pas aligne a droite") -- corrige
        // une incoherence reelle avec le rang 2 juste en dessous, qui
        // aligne deja son score a droite (voir son commentaire v120,
        // "meme alignement a droite que le rendu generique"). Avant ce
        // fix, le score du rang 1 etait simplement colle juste apres le
        // nom (sx = fin du nom + marge), jamais aligne sur le bord droit
        // de l'ecran. Meme formule que le rang 2 (RAW565_W - largeur du
        // texte - marge), adaptee a la police taille 2 (12px/caractere
        // au lieu de 6px) -- garde-fou identique si le nom est trop long
        // pour laisser la place au score (nameEnd, meme principe que
        // rang 2).
        int sx = RAW565_W - (int)scoreVal.length() * 12 - 1;
        int nameEnd = 1 + (int)bigName.length() * 12 + 6;
        if (sx < nameEnd) sx = nameEnd;
        drawScoreTextShadowed(sx, y, scoreVal, rank1Color);
        y += 16;
      } else {
        display->setTextSize(1);
        drawScoreTextShadowed(1, y, name, white);
        // v120 -- meme alignement a droite que le rendu generique (voir
        // commentaire complet plus bas) -- coherence visuelle entre les 2
        // ecrans qui partagent la meme convention nom/score.
        if (scoreVal.length() > 0) {
          int sx = RAW565_W - (int)scoreVal.length() * 6 - 1;
          int nameEnd = 1 + (int)name.length() * 6 + 4;
          if (sx < nameEnd) sx = nameEnd;
          drawScoreTextShadowed(sx, y, scoreVal, gold);
        }
        y += 8;
      }
      rankIdx++;
      if (sep == -1) break;
      start = sep + 1;
    }
    return;
  }

  display->setTextSize(1);
  int y = 0;
  int start = 0;
  int lineIdx = 0;
  const int maxLines = 4;
  bool isInfoScreen = (title == "INFOS");
  // v112 -- ecran DESCRIPTION : texte libre, AUCUN split nom/score --
  // corrige (retour utilisateur : "ya des mots qui sont de la meme couleur
  // que le titre, enleve ca (dernier mot de chaque ligne)") -- ce champ
  // tombait avant dans le rendu GENERIQUE ci-dessous (concu pour les rangs
  // hi-score, nom/score separes par le DERNIER espace), colorant a tort le
  // dernier mot de chaque ligne en or comme s'il s'agissait d'un score.
  bool isDescriptionScreen = (title == "DESCRIPTION");
  while (start <= (int)payload.length() && lineIdx < maxLines) {
    int sep = payload.indexOf('|', start);
    String line = (sep == -1) ? payload.substring(start) : payload.substring(start, sep);
    if (lineIdx == 0) {
      // Titre (1ere ligne) : centre, couleur dediee (titleColor, v115).
      // Chaine vide (page de continuation hi-score/pagination generique) ->
      // ne dessine rien, consomme juste ce slot de ligne.
      if (line.length() > 0) {
        int tx = (RAW565_W - (int)line.length() * 6) / 2; if (tx < 0) tx = 0;
        drawScoreTextShadowed(tx, y, line, titleColor);
      }
    } else if (isInfoScreen) {
      // v115 -- ecran INFOS : split au PREMIER ":" -- libelle (avant, avec
      // le ":") en white, valeur (apres) en gold -- palette UNIFIEE avec
      // hi-score (nom=white, score=gold), voir commentaire plus haut.
      int cp = line.indexOf(':');
      if (cp > 0) {
        String label = line.substring(0, cp + 1); // inclut le ":"
        String value = line.substring(cp + 1);
        drawScoreTextShadowed(1, y, label, white);
        drawScoreTextShadowed(1 + (int)label.length() * 6 + 4, y, value, gold);
      } else {
        drawScoreTextShadowed(1, y, line, white);
      }
    } else if (isDescriptionScreen) {
      // v118 -- Org_01 (v117) RETIRE : retour utilisateur explicite
      // ("cette police semble avoir un espacement entre les mots important
      // et ca rompt avec le style general" -- le caractere espace d'Org_01
      // est large, cassait la coherence visuelle avec le reste de
      // l'ecran). Retour a TomThumb (1ere police compacte testee, rejetee
      // a l'epoque pour "un peu dure a lire") avec 2 ameliorations de
      // lisibilite tentees sur demande explicite ("essaye d'ameliorer la
      // police thumb") :
      //  (1) espacement inter-caractere manuel (dessin caractere par
      //      caractere via tomThumbCharAdvance()) -- v119 -- REDUIT (retour
      //      utilisateur : "reduie l'espace entre les lettre un petit peu")
      //      -- +1px supplementaire au-dela de l'avance native RETIRE,
      //      avance native de la police seule desormais (deja ~1px pour la
      //      plupart des glyphes).
      //  (2) rendu tout en MAJUSCULES -- meilleure lisibilite a hauteur
      //      <=5px (TomThumb n'a de toute facon pas de vraies formes
      //      minuscules distinctes des majuscules a cette taille).
      // Positionnement : GFXfont custom = ligne de BASE (pas coin
      // superieur-gauche) -- yOffset=-5 pour la quasi-totalite des glyphes
      // TomThumb -> cursor.y = haut voulu + 5.
      // v119 -- couleur FIXEE en gold (retour utilisateur explicite : "on
      // garde la couleur gold pour le texte") -- remplace le test A/B
      // blanc/or TEMPORAIRE de v118 (alternance par ligne), desormais
      // tranche.
      // v121 -- lignes CENTREES horizontalement (retour utilisateur : "modifie
      // description en centrant les lignes au lieu de aligner a gauche") --
      // largeur totale de la ligne calculee au prealable (somme des avances
      // TomThumb reelles, pas une largeur fixe par caractere) pour un
      // centrage exact independant du contenu de chaque page.
      display->setFont(&TomThumb);
      String upper = line;
      upper.toUpperCase();
      int lineWidth = 0;
      for (size_t ci = 0; ci < upper.length(); ci++) {
        lineWidth += tomThumbCharAdvance(upper.charAt(ci));
      }
      int cx = (RAW565_W - lineWidth) / 2;
      if (cx < 0) cx = 0;
      for (size_t ci = 0; ci < upper.length(); ci++) {
        char ch = upper.charAt(ci);
        drawScoreTextShadowed(cx, y + 5, String(ch), gold);
        cx += tomThumbCharAdvance(ch);
      }
      display->setFont(NULL);
    } else {
      // Rang : coupe sur le DERNIER espace -- nom (blanc) a gauche, score
      // (or). v120 -- score desormais ALIGNE A DROITE (retour utilisateur
      // explicite : "les scores... se decalent en fonction de la longueur
      // des noms" -- visible surtout sur le classement CHALLENGE, plusieurs
      // rangs empiles avec des noms de longueurs tres variables, ex. "SNK"
      // vs "RUFOTHEONE") -- position calculee depuis le BORD DROIT de
      // l'ecran (independante de la longueur du nom), au lieu de juste
      // apres le nom (glissait a droite avec les noms longs, jamais aligne
      // entre les rangs). Repli sur le nom seul si le score deborderait a
      // gauche du nom (nom trop long pour le budget restant -- ne devrait
      // pas arriver avec les noms deja tronques a 10 caracteres cote RB,
      // mais defense en profondeur).
      int sp = line.lastIndexOf(' ');
      if (sp > 0) {
        String name = line.substring(0, sp);
        String scoreVal = line.substring(sp + 1);
        drawScoreTextShadowed(1, y, name, white);
        int sx = RAW565_W - (int)scoreVal.length() * 6 - 1;
        int nameEnd = 1 + (int)name.length() * 6 + 4;
        if (sx < nameEnd) sx = nameEnd;
        drawScoreTextShadowed(sx, y, scoreVal, gold);
      } else {
        drawScoreTextShadowed(1, y, line, white);
      }
    }
    y += 8;
    lineIdx++;
    if (sep == -1) break;
    start = sep + 1;
  }
}

bool hasPendingMqttCommand()
{
  if(mqttCmdMutex==nullptr) return false;
  if(xSemaphoreTake(mqttCmdMutex,0)!=pdTRUE) return false;
  // v96/v104 -- inclut les 3 slots dedies (voir leur declaration).
  bool has = g_pendingDefault || g_pendingSystem || g_pendingGame
             || (pendingCmd.type!=MqttCommand::CMD_NONE);
  xSemaphoreGive(mqttCmdMutex); return has;
}

void processPendingMqttCommand()
{
  if(mqttCmdMutex==nullptr) return;
  if(xSemaphoreTake(mqttCmdMutex,0)!=pdTRUE) return;
  // v96 -- priorite aux 4 slots dedies (jamais ecrases par un type different,
  // voir leur declaration) avant le pendingCmd generique -- ordre naturel
  // d'arrivee cote RB (default/system/game deja dans cet ordre logique,
  // ingame en dernier car publie apres coup par marquee.sh). Un seul
  // consomme par appel, comme avant -- les autres suivront au(x) prochain(s)
  // appel(s) de loop() (quelques ms plus tard), jamais perdus entre-temps.
  MqttCommand cmd(MqttCommand::CMD_NONE,"");
  // v178 -- snapshot local AVANT de relacher le mutex (voir declaration de
  // g_pendingGameRecvMs) : evite qu'un NOUVEAU paquet, lu par
  // handleUdpCommand() entre ce point et le print plus bas, n'ecrase la
  // valeur avant qu'on ait fini de mesurer CETTE commande-ci.
  unsigned long gameRecvMsSnapshot = 0;
  if      (g_pendingDefault) { g_pendingDefault=false; cmd=MqttCommand(MqttCommand::CMD_DEFAULT,""); }
  else if (g_pendingSystem)  { g_pendingSystem=false;  cmd=MqttCommand(MqttCommand::CMD_SYSTEM,g_pendingSystemArg); }
  else if (g_pendingGame)    { g_pendingGame=false;    cmd=MqttCommand(MqttCommand::CMD_GAME,g_pendingGameArg); gameRecvMsSnapshot=g_pendingGameRecvMs; }
  else                       { cmd=pendingCmd; pendingCmd=MqttCommand(MqttCommand::CMD_NONE,""); }
  xSemaphoreGive(mqttCmdMutex);
  if(cmd.type==MqttCommand::CMD_NONE) return;

  // v218 -- mode Pinball actif : l'ecran appartient au flux ZeDMD. Une commande
  // deja en attente (ex. CMD_WAITING_MQTT "RecalBox connectee", posee par la
  // reponse a un PING pendant la partie -- constate en test reel : le logo
  // s'affichait en alternance avec la table) est abandonnee. Seules les
  // commandes d'administration passent.
  if (vpinballModeActive &&
      cmd.type != MqttCommand::CMD_REBOOT && cmd.type != MqttCommand::CMD_WIFI_RECOVERY &&
      cmd.type != MqttCommand::CMD_SHOW_CONFIG && cmd.type != MqttCommand::CMD_MEM_PROBE)
    return;

  // v111 -- INSTRUMENTATION DIAGNOSTIC TEMPORAIRE (a retirer une fois la
  // cause confirmee) : utilisateur rapporte un affichage MODE_SCORE
  // "fugace" (1/10eme de seconde au lieu des 4-6s attendues) alors que le
  // log [MQTT] "score -> affiche X.Xs" ne prouve que l'INTENTION posee a
  // la reception, pas la duree REELLEMENT tenue -- ce log ne capture donc
  // PAS une interruption ulterieure. Log EXPLICITE ici, au point exact ou
  // n'importe quelle AUTRE commande (game/default/system/stop/etc.) est
  // sur le point d'ecraser un MODE_SCORE encore actif, avec le temps qu'il
  // restait -- confirme ou infirme en un seul test si une commande
  // concurrente coupe le score prematurement.
  if (currentMode == MODE_SCORE && cmd.type != MqttCommand::CMD_SCORE) {
    long remainingMs = (long)(g_scoreShowUntilMs - millis());
    Serial.println("[DIAG] MODE_SCORE interrompu par cmd=" + String((int)cmd.type)
                   + " apres seulement " + String(remainingMs) + "ms restants (sur la duree demandee)");
  }

  switch(cmd.type)
  {
  case MqttCommand::CMD_STOP:
    if(currentMode==MODE_PLAYLIST||g_sdOpInProgress){Serial.println("[CMD] stop ignored");break;}
    // v104 -- g_inGameMarquee retire (hi-score port supprime).
    g_mqttConnectedScreenUntilMs = 0;
    // Idem pour l'alerte "No wifi, No Recalbox" (2026-08-05) : un vrai
    // contenu MQTT reprend la main, plus besoin d'attendre son
    // expiration ni de laisser une demande en attente perimee.
    g_noWifiRecalboxScreenActive = false;
    g_noWifiRecalboxPending = false;
    g_recalboxDisconnectedScreenActive = false;
    g_recalboxDisconnectedPending = false;
    g_mqttDefaultPendingAfterMinDisplay = false;
    gif.close();gifOpened=false;currentPngPath="";pngDrawn=false;
    currentMode=MODE_BLACK;display->clearScreen();
    break;

  case MqttCommand::CMD_DEFAULT:
    if (g_sdOpInProgress) { Serial.println("[CMD] default ignored (web open)"); break; }
    // v122 -- 2e ligne de defense (voir declaration de g_recalboxInGame) :
    // un "default" recu alors que RB affirme encore etre EN JEU (dernier
    // marquee/cmd/ingame retenu = "1") est traite comme perime/errone --
    // ignore plutot que de faire basculer le marquee en playlist locale
    // pendant qu'une vraie partie tourne. Le vrai fix est cote script
    // (marquee.sh v17, handler start), ceci couvre les cas non prevus par
    // ce fix (autre source de "default" non identifiee, etc.) sans risque :
    // le pire cas est de rester sur le dernier affichage connu un peu plus
    // longtemps, jamais un ecran errone.
    if (g_recalboxInGame) { Serial.println("[CMD] default ignore (RB toujours en jeu selon ingame=1)"); break; }
    // v104 -- g_inGameMarquee retire (hi-score port supprime).
    g_lastMqttWasDefault = true; // v50 -- pose ici, avant meme le differe eventuel : RB a bien annonce "default"
    // Delai minimum d'affichage de l'ecran "RecalBox connectee" (v49) : si
    // ce default arrive PENDANT que cet ecran est encore affiche ET avant le
    // delai minimum, on ne bascule pas tout de suite -- on memorise l'action
    // pour l'appliquer automatiquement une fois le delai ecoule (voir
    // loop()), au lieu de l'ignorer (ancien bug) ou de basculer trop tot
    // (regression du fix v46).
    if (g_mqttConnectedScreenUntilMs != 0 && millis() < g_mqttWaitingMinDisplayUntilMs)
    {
      Serial.println("[CMD] default recu pendant l'ecran de connexion -- differe jusqu'au delai minimum");
      g_mqttDefaultPendingAfterMinDisplay = true;
      break;
    }
    g_mqttConnectedScreenUntilMs = 0;
    // Idem pour l'alerte "No wifi, No Recalbox" (2026-08-05) : un vrai
    // contenu MQTT reprend la main, plus besoin d'attendre son
    // expiration ni de laisser une demande en attente perimee.
    g_noWifiRecalboxScreenActive = false;
    g_noWifiRecalboxPending = false;
    g_recalboxDisconnectedScreenActive = false;
    g_recalboxDisconnectedPending = false;
    g_mqttDefaultPendingAfterMinDisplay = false;
    resumePlaylist();
    break;

  // Emis uniquement au moment ou la connexion MQTT vient d'aboutir (voir
  // mqttTask()) -- affiche l'image de secours statique (RAM default.raw565)
  // au lieu de relancer directement la playlist en rotation, le temps que
  // la Recalbox envoie un premier vrai message (system/game). Distinct de
  // CMD_DEFAULT (qui reste utilise par le pont marquee sur stop/sleep et
  // doit continuer a relancer la playlist normalement).
  case MqttCommand::CMD_WAITING_MQTT:
    if (g_sdOpInProgress) { Serial.println("[CMD] waiting ignored (web open)"); break; }
    // Bug trouve sur test reel (ecran DMD noir/vide) : le case MODE_PNG de
    // loop() efface l'ecran et repasse en MODE_BLACK des que
    // currentPngPath est vide (voir loop(), ~ligne 3970) -- currentPngPath="",
    // copie du pattern openBestMedia(), provoquait donc un auto-clear
    // QUASI INSTANTANE a la frame suivante. Fix : currentPngPath non-vide
    // (chemin informatif seulement, jamais relu puisque pngDrawn=true
    // saute la logique de redessin) pour eviter ce garde.
    gif.close(); gifOpened=false; currentPngPath=String(DEFAULT_RAW565_PATH); pngDrawn=true;
    display->clearScreen();
    {
      bool okDraw = drawDefaultRaw565Cached();
      currentMode = okDraw ? MODE_PNG : MODE_BLACK;
      Serial.println(String("[CMD] waiting -> default.raw565 ") + (okDraw ? "OK" : "FAIL (ecran vide)"));
      if (okDraw)
      {
        // Texte superpose (demande utilisateur) -- pngDrawn=true fait sauter
        // le redessin dans loop(), donc ce texte reste affiche par-dessus
        // l'image tant que rien d'autre ne prend la main sur l'affichage.
        // Le clignotement (loop()) prend le relais juste apres.
        drawRecalboxConnectedOverlay(true);
      }
      // Drapeau "ecran d'attente actif" (pilote uniquement le clignotement,
      // voir loop()) -- plus d'expiration par delai, on attend indefiniment
      // le prochain vrai message MQTT (v45, voir commentaire pres de la
      // declaration de g_mqttConnectedScreenUntilMs).
      g_mqttConnectedScreenUntilMs = 1;
      // Delai minimum d'affichage (v49) : reinitialise a chaque nouvel
      // affichage de cet ecran -- voir declaration de
      // MQTT_WAITING_MIN_DISPLAY_MS pour le detail complet.
      g_mqttWaitingMinDisplayUntilMs = millis() + MQTT_WAITING_MIN_DISPLAY_MS;
      g_mqttDefaultPendingAfterMinDisplay = false;
    }
    break;

  case MqttCommand::CMD_SYSTEM:
    if (g_sdOpInProgress) { Serial.println("[CMD] system ignored (web open)"); break; }
    // v104 -- g_inGameMarquee retire (hi-score port supprime).
    g_mqttConnectedScreenUntilMs = 0;
    // Idem pour l'alerte "No wifi, No Recalbox" (2026-08-05) : un vrai
    // contenu MQTT reprend la main, plus besoin d'attendre son
    // expiration ni de laisser une demande en attente perimee.
    g_noWifiRecalboxScreenActive = false;
    g_noWifiRecalboxPending = false;
    g_recalboxDisconnectedScreenActive = false;
    g_recalboxDisconnectedPending = false;
    g_mqttDefaultPendingAfterMinDisplay = false; // un vrai system prend le pas sur un default differe (v49)
    g_lastMqttWasDefault = false; // v50
    gif.close();gifOpened=false;pngDrawn=false;currentPngPath="";
    currentMode=MODE_BLACK;
    if(nextGifFile){nextGifFile.close();nextGifFile=File();nextGifPath="";}
    freeBigramAll();
    currentMode=openBestMedia("/systems/"+cmd.arg+"/_default");
    displayedMaskSysName=cmd.arg;
    break;

  case MqttCommand::CMD_GAME:
    if (g_sdOpInProgress) { Serial.println("[CMD] game ignored (web open)"); break; }
    g_mqttConnectedScreenUntilMs = 0;
    // Idem pour l'alerte "No wifi, No Recalbox" (2026-08-05) : un vrai
    // contenu MQTT reprend la main, plus besoin d'attendre son
    // expiration ni de laisser une demande en attente perimee.
    g_noWifiRecalboxScreenActive = false;
    g_noWifiRecalboxPending = false;
    g_recalboxDisconnectedScreenActive = false;
    g_recalboxDisconnectedPending = false;
    g_mqttDefaultPendingAfterMinDisplay = false; // un vrai jeu prend le pas sur un default differe (v49)
    g_lastMqttWasDefault = false; // v50
    // v104 -- bloc de reinitialisation de l'alternance overlay score/game_info
    // retire (hi-score port supprime).
    // v107 -- coupe-circuit anti-rafale (voir memoire projet) : marquee.sh
    // envoie ce signal special sur ce MEME topic marquee/cmd/game (deja
    // souscrit, deja dispatche) au moment ou une rafale de navigation est
    // detectee cote RB, AU LIEU de publier chaque jeu survole. Le raw565pack
    // dedie (SHUFFLE_GIF_PATH) boucle automatiquement via le
    // mecanisme MODE_GIF/gifResetCompat() deja existant -- aucune nouvelle
    // logique d'affichage necessaire, on reutilise openGif() tel quel. La
    // vraie position (le jeu reellement choisi) suit dans un 2e message
    // normal (marquee/cmd/game = "sys/rom") des que la rafale se termine,
    // qui remplacera cet affichage comme n'importe quel autre CMD_GAME.
    // v108 -- SHUFFLE_RAW565PACK_PATH renomme SHUFFLE_GIF_PATH (voir son
    // commentaire de declaration) : openGif() a besoin d'une cle en ".gif"
    // pour deriver correctement les vrais noms .raw565pack/.meta.
    // v109 -- SHUFFLE_ENABLED (voir sa declaration) : desactive pour test,
    // code garde intact. Si desactive et que "!SHUFFLE" arrivait quand meme
    // (ne devrait plus jamais arriver, marquee.sh v11 ne l'envoie plus),
    // ca tomberait dans le parsing normal juste en dessous : pas de '/'
    // trouve -> sysName=romName="!SHUFFLE" -> systeme inconnu -> echec
    // gracieux (repli sur default.png existant), aucun crash, juste un
    // affichage de repli generique inoffensif.
    if (SHUFFLE_ENABLED && cmd.arg == "!SHUFFLE")
    {
      if (openGif(String(SHUFFLE_GIF_PATH), true, true))
      {
        pngDrawn = false;
        currentPngPath = "";
        currentMode = MODE_GIF;
        Serial.println("[CMD] game -> shuffle (anti-rafale)");
      }
      break;
    }
  {
    int slash=cmd.arg.indexOf('/');
    String sysName=(slash>=0)?cmd.arg.substring(0,slash):cmd.arg;
    String romName=(slash>=0)?cmd.arg.substring(slash+1):cmd.arg;
    String sysBase="/systems/"+sysName+"/_default";
    String gameBase="/systems/"+cmd.arg;
    if(imageFolder.length()>0)
      gameBase="/systems/"+sysName+"/"+imageFolder+"/"+romName;

    // Bucket derive de romName (deja extrait ci-dessus, sans cout SD
    // supplementaire) : flag lent par sous-dossier alphabetique au lieu
    // de par systeme entier (chantier "bucket").
    char bucketLetter = bucketLetterForFilename(romName);
    char slowFlag=sysBucketSlowFlag(sysName, bucketLetter);
    bool isSlow=(slowFlag=='L'||slowFlag=='l');
    bool needDrawMask = false;
    bool maskDrawn = false;

    // [DIAG-TEMP 2026-08-09] Regate derriere CMD_GAME_DEBUG_LOGS (2026-08-09,
    // suite) -- suspect comme confondeur possible du test 3do (overhead de
    // concatenation String + UART ajoute dans le chemin chaud, hypothese a
    // ecarter). Protocole : retester IDENTIQUE avec ce garde actif (donc ces
    // lignes desactivees) pour isoler si mes changements du jour influencent
    // le declenchement du crash mqttTask/LWIP.
    if (CMD_GAME_DEBUG_LOGS) Serial.println("[DIAG] enter sys=" + sysName
                   + " rom=" + romName
                   + " bucket=" + String(bucketLetter)
                   + " slowFlag=" + String(slowFlag)
                   + " isSlow=" + String(isSlow)
                   + " gameBase=" + gameBase);

    // FAST path (isSlow=0) : tenter directement le jeu en raw (drawPng gÃ¨re *.raw via fallback)
    // Si le jeu n'existe pas (sur ta SD ps2 sans /systems/ps2), tomber sur default.png/default.raw des _defaults.
    if(!isSlow)
    {
      String gamePng = gameBase + ".png";
      String gameGif = gameBase + ".gif";
      char sysT = sysDefaultType(sysName);
      // [DIAG-TEMP]
      if (CMD_GAME_DEBUG_LOGS) Serial.println("[DIAG] FAST path sysT=" + String(sysT));

      // Pre-check cache bigramme (2026-08-10, v69) -- meme mecanisme que le
      // chemin SLOW (findInGamesCache()), etendu ici : evite un scan SD
      // couteux (jusqu'a 3.3s mesure sur mame/S, 4641 entrees) quand le jeu
      // est absent, en sautant directement au repli default.png/default.raw
      // ci-dessous. games_cache.bin couvre tous les systemes sans
      // distinction de flag, cette verification n'a jamais eu de raison
      // d'etre limitee au chemin SLOW.
      bool fastSkipToDefault = false;
      {
        preloadBigram(sysName, romName);
        char cachedFast = findInGamesCache(sysName, romName);
        if (CMD_GAME_DEBUG_LOGS) Serial.println("[CMD_GAME] fast cache pre-check sys=" + sysName
                       + " rom=" + romName + " cached=" + String(cachedFast));
        if (cachedFast == '?') fastSkipToDefault = true;
      }

      display->clearScreen();

      if (!fastSkipToDefault)
      {
        // v187 -- BUG REEL confirme sur materiel ("crash en sortie de veille
        // mode demo de jeu", sys=fbneo rom=actfancr, maxalloc bas) : le
        // garde-fou heap (v81/v91, CMD_GAME_MIN_HEAP_FOR_FILE_OPEN) protege
        // deja openGif() dans le chemin SLOW (voir plus bas) mais PAS ici
        // dans le chemin FAST -- openGifImpl() peut faire jusqu'a 6
        // SD.open() non gardes, dont l'echec est parfois un abort() direct
        // (lock_init_generic(), non rattrapable meme par le try/catch de
        // openGif()). Meme principe applique ici : ne PAS tenter openGif()
        // si le heap est deja trop bas, tomber directement sur le fallback
        // suivant (drawPng -- deja protege via drawRaw565() -- puis
        // default.png plus bas, protege de la meme facon).
        bool fastHeapOkForGif = (ESP.getMaxAllocHeap() >= CMD_GAME_MIN_HEAP_FOR_FILE_OPEN);
        if (!fastHeapOkForGif)
        {
          Serial.println("[CMD_GAME] heap trop bas (maxalloc=" + String(ESP.getMaxAllocHeap())
                         + ") -> skip openGif() fast path, repli sur drawPng/default t=" + String(millis()));
        }

        // Pour B : raw565pack d'abord (openGif sur .gif => .raw565pack+.meta)
        if(sysT == 'B' && fastHeapOkForGif)
        {
          if(openGif(gameGif, false, true))
          {
            pngDrawn = false;
            currentPngPath = "";
            currentMode = MODE_GIF;
            break;
          }
        }

        // Ordre standard : PNG d'abord
        if(drawPng(gamePng))
        {
          pngDrawn = true;
          currentPngPath = gamePng;
          currentMode = MODE_PNG;
          break;
        }

        // Puis GIF
        if(fastHeapOkForGif && openGif(gameGif, false, true))
        {
          pngDrawn = false;
          currentPngPath = "";
          currentMode = MODE_GIF;
          break;
        }
      }

      // fallback : default.png/default.raw
      String defPng = "/systems/_defaults/default.png";
      if (CMD_GAME_DEBUG_LOGS) Serial.println("[CMD_GAME] fast fallback -> " + defPng);
      display->clearScreen();
      if(drawPng(defPng))
      {
        pngDrawn = true;
        currentPngPath = defPng;
        currentMode = MODE_PNG;
        break;
      }

      // v92 -- BUG REEL confirme sur materiel : si TOUT echoue ici (jeu, gif,
      // ET default.png -- observe apres une reconnexion MQTT sous stress,
      // heap probablement sous pression transitoire a ce moment precis), le
      // code continuait silencieusement dans le bloc if(isSlow) juste en
      // dessous, qui ne s'execute JAMAIS pour un systeme rapide (isSlow=false,
      // ex. fbneo) -- currentMode restait donc bloque a sa valeur PRECEDENTE
      // (ex. MODE_PLAYLIST issu d'un resumePlaylist() anterieur, cf. v90/
      // "injoignable"), etat incoherent qui bloque aussi silencieusement le
      // declencheur d'overlay (exige MODE_PNG/MODE_GIF, jamais MODE_PLAYLIST,
      // meme raisonnement que le bug v85). Log volontairement TOUJOURS visible
      // (pas gate CMD_GAME_DEBUG_LOGS) : evenement rare/exceptionnel, besoin
      // de rester diagnosticable sans activer tous les logs verbeux.
      if (!isSlow)
      {
        Serial.println("[CMD_GAME] fast path totalement echoue (jeu+gif+default.png), maxalloc="
                       + String(ESP.getMaxAllocHeap()));
        currentMode = MODE_BLACK;
        // v93 -- laisser un currentPngPath perime (ex. le placeholder .raw565
        // de CMD_WAITING_MQTT) ici a cause un redessin errone plus tard (voir
        // pngToRaw565Path() et son commentaire v93) si un overlay se
        // declenche puis se termine avant le prochain CMD_GAME reussi.
        currentPngPath = "";
        pngDrawn = false;
        display->clearScreen();
        break;
      }

      // si meme default ne passe pas, on retombe sur le mask
    }

    // Fermer l'animation precedente pour liberer l'etat, mais sans forcement clear l'ecran.
    gif.close();gifOpened=false;pngDrawn=false;currentPngPath="";

    if(isSlow)
    {
      needDrawMask = (displayedMaskSysName != sysName);
      // 1) afficher le mask d'attente si necessaire (sinon on le garde deja a l'ecran)
      if(needDrawMask)
      {
        String maskBase="/systems/_defaults/"+sysName;
        char maskType=sysDefaultType(sysName);

        if(maskType=='p')
        {
          String maskPng=maskBase+".png";
          display->clearScreen();
          if(drawPng(maskPng))
          {
            currentPngPath=maskPng;
            pngDrawn=true;
            currentMode=MODE_PNG;
            maskDrawn=true;
          }
          else
          {
            // PNG indisponible -> fallback GIF (au moins 1Ã¨re frame)
            String maskGif=maskBase+".gif";
            int fd=0;
            if(openGif(maskGif,true,true))
            {
              gif.playFrame(true,&fd);
              currentMode=MODE_GIF;
              pngDrawn=false;
              currentPngPath="";
              maskDrawn=true;
            }
            else
            {
              currentMode=MODE_BLACK;
            }
          }
        }
        else
        {
          // Mask obligatoire en raw565 (jamais raw565pack)
          String maskRaw565 = maskBase + ".raw565";
          if(drawRaw565(maskRaw565))
          {
            currentMode=MODE_BLACK; // on garde juste le contenu affichÃ© du mask
            pngDrawn=false;
            currentPngPath="";
            maskDrawn=true;
          }
          else
          {
            currentMode=MODE_BLACK;
          }
        }

        if (maskDrawn)
        {
          displayedMaskSysName=sysName;
        }
        else if (needDrawMask)
        {
          displayedMaskSysName="";
        }
      }

      // 2) precharger le bigramme (table chargee une fois par systeme)
      preloadBigram(sysName, romName);
      char cached=findInGamesCache(sysName, romName);

      // DEBUG pour comprendre pourquoi le jeu n'est pas affichÃ© (vs mask) -- voir CMD_GAME_DEBUG_LOGS
      if (CMD_GAME_DEBUG_LOGS) Serial.println("[CMD_GAME] debug sys=" + sysName
                   + " rom=" + romName
                   + " bucket=" + String(bucketLetter)
                   + " cached=" + String(cached)
                   + " isSlow=" + String(isSlow)
                   + " gameBase=" + gameBase
                   + " slowFlag=" + String(slowFlag));
      // [DIAG-TEMP]
      if (CMD_GAME_DEBUG_LOGS) Serial.println("[DIAG] SLOW path cached=" + String(cached));

      // NE PAS clearScreen ici: le mask doit rester visible pendant le chargement.
      // En mode lent, on force le type d'affichage selon le flag systÃ¨me:
      // - sysType 'g'/'B' => raw565pack via openGif(...) (pas drawPng/raw565)
      // - sysType 'p'     => drawPng/raw565
      {
        char sysT = sysDefaultType(sysName);
        // [DIAG-TEMP]
        if (CMD_GAME_DEBUG_LOGS) Serial.println("[DIAG] SLOW path sysT=" + String(sysT));
        // Si le jeu n'est PAS dans le cache bigram (cached='?'), fallback RAM direct.
        // Ne PAS forcer 'g' (qui ferait openGif() lent sur dossier de 800+ fichiers).
        if(cached == '?')
        {
          if (CMD_GAME_DEBUG_LOGS) Serial.println("[CMD_GAME] slow cached=? -> fallback default.raw565 RAM t=" + String(millis()));
          if(drawDefaultRaw565Cached())
          {
            // Garder displayedMaskSysName=sysName pour que loop() ne clearScreen pas
            // (voir MODE_PNG: if(displayedMaskSysName.length()==0) display->clearScreen())
            displayedMaskSysName = sysName;
            pngDrawn=true; currentPngPath=""; currentMode=MODE_BLACK;
            if (CMD_GAME_DEBUG_LOGS) Serial.println("[CMD_GAME] slow cached=? fallback OK t=" + String(millis()));
            break;
          }
        }
        // cached present: force le type d'affichage selon le flag systeme
        char cachedBefore = cached;
        if(sysT=='g' || sysT=='B') cached = 'g';
        else if(sysT=='p') cached = 'p';
        if (CMD_GAME_DEBUG_LOGS) Serial.println("[CMD_GAME] slow cached force sysType=" + String(sysT)
                       + " cachedBefore=" + String(cachedBefore)
                       + " cachedAfter=" + String(cached));

        // Garde-fou heap bas (2026-08-09, demande utilisateur : le repli
        // ne doit se declencher QUE si le heap est reellement trop bas,
        // jamais systematiquement sur un flag B). Comportement normal
        // (heap suffisant) inchange : 'B' suit exactement le chemin 'g'
        // ci-dessous (raw565pack via openGif() en premier). Plusieurs
        // crashes reels confirmes (abort() dans lock_init_generic puis
        // dans make_shared<VFSFileImpl>, les deux lors d'un SD.open())
        // quand le heap est trop fragmente pour la moindre allocation,
        // meme petite -- seuil choisi avec de la marge par rapport au
        // plus gros besoin ponctuel de ce chemin (buffer de frame
        // raw565(pack), 8192 octets).
        if (ESP.getMaxAllocHeap() < CMD_GAME_MIN_HEAP_FOR_FILE_OPEN) {
          if (sysT == 'B') {
            // B a une alternative moins couteuse que raw565pack : raw565
            // statique (un seul SD.open()+read() de 8192 octets, pas de
            // .meta ni de cache des delais). Tente ce repli AVANT
            // d'abandonner sur l'image de secours generique -- perd
            // l'animation mais garde le vrai visuel du jeu.
            String rawPathDirect = gameBase + ".raw565";
            // Log TOUJOURS visible (pas gate derriere CMD_GAME_DEBUG_LOGS) :
            // evenement rare/exceptionnel (heap critique), pas du spam par
            // jeu -- besoin de rester diagnosticable sans activer tous les
            // logs verbeux (voir bug v60 "plus jamais de rawpack lu",
            // silencieux car cache derriere le flag desactive par defaut).
            Serial.println("[CMD_GAME] heap trop bas (maxalloc=" + String(ESP.getMaxAllocHeap())
                           + ") sysType=B -> tentative raw565 direct t=" + String(millis()));
            if (drawRaw565(rawPathDirect)) {
              pngDrawn = true;
              currentPngPath = rawPathDirect;
              // Garder displayedMaskSysName inchange pour que loop() ne
              // clearScreen pas (meme raison que le repli raw565 de la
              // branche 'g' plus bas).
              currentMode = MODE_PNG;
              break;
            }
          }
          // g/p purs (pas d'alternative moins couteuse), ou B sans .raw565
          // propre a ce jeu: repli direct sur l'image de secours deja en
          // RAM (drawDefaultRaw565Cached(), zero allocation necessaire)
          // plutot que tenter l'ouverture et risquer un abort().
          Serial.println("[CMD_GAME] heap trop bas (maxalloc=" + String(ESP.getMaxAllocHeap())
                         + ") -> repli direct default.raw565 RAM t=" + String(millis()));
          if (drawDefaultRaw565Cached()) {
            displayedMaskSysName = sysName;
            pngDrawn = true; currentPngPath = ""; currentMode = MODE_BLACK;
            break;
          }
          // Meme le repli RAM echoue (defaultRaw565Cached jamais charge) :
          // continue vers le chemin normal, mieux qu'un ecran fige.
        }
      }
      if(cached=='p')
      {
        String path=gameBase+".png";
        // Async pngle_new() Ã©choue systÃ©matiquement en tÃ¢che => fallback synchrone
        if (CMD_GAME_DEBUG_LOGS) Serial.println("[CMD_GAME] slow PNG fallback sync sys=" + sysName + " path=" + path);

        currentPngPath = path;
        currentPngAsyncWanted = false;
        asyncPngCancel = true;

        // Remplacer le mask par l'image PNG (garder le mask si affiche)
        // En LENT, on ne clear que si pas de mask actif.
        if (displayedMaskSysName.length() == 0)
        {
          if (CMD_GAME_DEBUG_LOGS) Serial.println("[CMD_GAME] slow clearScreen (no mask) BEFORE t=" + String(millis()));
          display->clearScreen();
          if (CMD_GAME_DEBUG_LOGS) Serial.println("[CMD_GAME] slow clearScreen AFTER t=" + String(millis()));
        }
        else
        {
          if (CMD_GAME_DEBUG_LOGS) Serial.println("[CMD_GAME] slow keep mask on screen during load t=" + String(millis()));
        }

        if (CMD_GAME_DEBUG_LOGS) Serial.println("[CMD_GAME] slow before drawPng t=" + String(millis())
                       + " maskLen=" + String(displayedMaskSysName.length()));
        bool okDraw = drawPng(path);
        if (CMD_GAME_DEBUG_LOGS) Serial.println("[CMD_GAME] slow after drawPng ok=" + String(okDraw ? "1" : "0")
                       + " t=" + String(millis()));

        if(okDraw)
        {
          pngDrawn = true;
          displayedMaskSysName = "";
          currentMode = MODE_PNG;
        }
        else
        {
          // PNG indisponible -> fallback GIF
          pngDrawn = false;
          String gameGif = gameBase + ".gif";

          int fd = 0;
          if(openGif(gameGif, false, true))
          {
            gif.playFrame(true, &fd);
            displayedMaskSysName = "";
            currentMode = MODE_GIF;
          }
          else
          {
            currentMode = MODE_BLACK;
            display->clearScreen();
            displayedMaskSysName = "";
          }

          currentPngPath = "";
        }

        break;
      }
      else if(cached=='g')
      {
        // Tentative raw565pack via openGif (ne pas clearScreen, le mask reste visible)
        String gifPath=gameBase+".gif";
        if(openGif(gifPath,false,true))
        {
          currentMode=MODE_GIF;
          displayedMaskSysName="";
          loadBigramTable(sysName);
          break;
        }
        loadBigramTable(sysName);

        // raw565pack Ã©chouÃ© â†’ tenter le raw565 spÃ©cifique du jeu (drawRaw565 direct)
        if (CMD_GAME_DEBUG_LOGS) Serial.println("[CMD_GAME] slow cached=g raw565pack fail -> try game raw565 t=" + String(millis()));
        {
          String rawPath=gameBase+".raw565";
          if(drawRaw565(rawPath))
          {
            pngDrawn=true;
            currentPngPath=rawPath;
            // Garder displayedMaskSysName inchangÃ© pour que loop() ne clearScreen pas.
            // MODE_PNG avec pngDrawn=true â†’ loop() ne touche pas Ã  l'affichage.
            currentMode=MODE_PNG;
            if (CMD_GAME_DEBUG_LOGS) Serial.println("[CMD_GAME] slow cached=g game raw565 OK t=" + String(millis()));
            break;
          }
        }
        if (CMD_GAME_DEBUG_LOGS) Serial.println("[CMD_GAME] slow cached=g game raw565 fail -> fallback default.raw565 t=" + String(millis()));
        if(drawDefaultRaw565Cached())
        {
          pngDrawn=true;
          currentPngPath="";
          displayedMaskSysName="";
          currentMode=MODE_PNG;
          if (CMD_GAME_DEBUG_LOGS) Serial.println("[CMD_GAME] slow cached=g fallback default.raw565 OK t=" + String(millis()));
          break;
        }
        // fallback mem epuise -> probe3 classique
      }

      // 3) fallback: tester existence PNG/GIF sans effacer l'ecran
      {
        String pngPath=gameBase+".png";

        unsigned long tProbeStart = millis();
        if (CMD_GAME_DEBUG_LOGS) Serial.println("[CMD_GAME] probe3 start t=" + String(tProbeStart) + " png=" + pngPath);

        if (CMD_GAME_DEBUG_LOGS) Serial.println("[CMD_GAME] probe3 calling drawPng (skip SD.exists) t=" + String(millis()));

        if(drawPng(pngPath))
        {
          currentPngPath=pngPath; pngDrawn=true; currentMode=MODE_PNG;
          displayedMaskSysName="";
          loadBigramTable(sysName);
          break;
        }
        else
        {
          if (CMD_GAME_DEBUG_LOGS) Serial.println("[CMD_GAME] probe3 drawPng failed t=" + String(millis()));
        }
      }

      // Dernier recours (N classique) si tout echoue
      currentMode=openBestMedia(gameBase,sysBase);
      loadBigramTable(sysName);
      break;
    }

    // NORMAL: comportement actuel maintenu
    currentMode=MODE_BLACK;
    preloadBigram(sysName, romName);
    char cached=findInGamesCache(sysName, romName);

    if(cached=='p'){
      String path=gameBase+".png"; display->clearScreen();
      if(drawPng(path)){currentPngPath=path;pngDrawn=true;currentMode=MODE_PNG;break;}
      loadBigramTable(sysName);
    } else if(cached=='g'){
      if(openGif(gameBase+".gif")){pngDrawn=false;currentPngPath="";currentMode=MODE_GIF;break;}
    }
    currentMode=openBestMedia(gameBase,sysBase);
    loadBigramTable(sysName);
    break;
  }

  case MqttCommand::CMD_STARTCLIP:
    if (g_sdOpInProgress) { Serial.println("[CMD] startclip ignored"); break; }
    // v104 -- g_inGameMarquee retire (hi-score port supprime).
    g_mqttConnectedScreenUntilMs = 0;
    // Idem pour l'alerte "No wifi, No Recalbox" (2026-08-05) : un vrai
    // contenu MQTT reprend la main, plus besoin d'attendre son
    // expiration ni de laisser une demande en attente perimee.
    g_noWifiRecalboxScreenActive = false;
    g_noWifiRecalboxPending = false;
    g_recalboxDisconnectedScreenActive = false;
    g_recalboxDisconnectedPending = false;
    g_mqttDefaultPendingAfterMinDisplay = false;
    g_lastMqttWasDefault = true; // v50
    Serial.println("[CMD] startgameclip -> playlist");
    resumePlaylist();
    break;

  case MqttCommand::CMD_RESUMESYS:
    if (g_sdOpInProgress) { Serial.println("[CMD] resumesys ignored"); break; }
    // v104 -- g_inGameMarquee retire (hi-score port supprime).
    g_mqttConnectedScreenUntilMs = 0;
    // Idem pour l'alerte "No wifi, No Recalbox" (2026-08-05) : un vrai
    // contenu MQTT reprend la main, plus besoin d'attendre son
    // expiration ni de laisser une demande en attente perimee.
    g_noWifiRecalboxScreenActive = false;
    g_noWifiRecalboxPending = false;
    g_recalboxDisconnectedScreenActive = false;
    g_recalboxDisconnectedPending = false;
    g_mqttDefaultPendingAfterMinDisplay = false;
    g_lastMqttWasDefault = false; // v50
    Serial.println("[CMD] resumesys -> "+cmd.arg);
    gif.close();gifOpened=false;pngDrawn=false;currentPngPath="";
    currentMode=MODE_BLACK;
    if(nextGifFile){nextGifFile.close();nextGifFile=File();nextGifPath="";}
    freeBigramAll();
    currentMode=openBestMedia("/systems/"+cmd.arg+"/_default");
    displayedMaskSysName=cmd.arg;
    break;

  case MqttCommand::CMD_MEM_PROBE:
    // v215 -- DIAGNOSTIC (recherche RAM pour un mode Pinball SANS reboot,
    // conserver l'affichage marquee en navigation) : decharge par etapes
    // GIF -> bigram -> image de secours -> serveur web -> caches systemes/
    // jeux, logue heap libre + plus gros bloc contigu (maxalloc) a chaque
    // etape, teste un malloc de 11 Ko (taille du decompresseur tinfl) puis
    // REDEMARRE (le firmware n'est plus utilisable apres cette commande).
    // Declenchement : UDP "CMD=mem_probe ARG=1" sur le port 5005.
    {
      auto logMem = [](const char *tag) {
        Serial.printf("[MEMPROBE] %-30s free=%u maxalloc=%u\n", tag, (unsigned)ESP.getFreeHeap(), (unsigned)ESP.getMaxAllocHeap());
      };
      logMem("baseline");
      gif.close(); gifOpened = false; pngDrawn = false; currentPngPath = "";
      currentMode = MODE_BLACK;
      if (nextGifFile) { nextGifFile.close(); nextGifFile = File(); nextGifPath = ""; }
      closeGifRawPackIfAny();
      logMem("apres GIF ferme");
      freeBigramAll();
      logMem("apres freeBigramAll");
      if (defaultRaw565Buf) { free(defaultRaw565Buf); defaultRaw565Buf = nullptr; }
      logMem("apres image de secours");
      if (webServer) { webServer->stop(); delete webServer; webServer = nullptr; }
      logMem("apres serveur web arrete");
      if (sysCacheKeys) { free(sysCacheKeys); sysCacheKeys = nullptr; }
      if (sysCacheVals) { free(sysCacheVals); sysCacheVals = nullptr; }
      if (sysCacheSlowVals) { free(sysCacheSlowVals); sysCacheSlowVals = nullptr; }
      if (sysCachePerLetterVals) { free(sysCachePerLetterVals); sysCachePerLetterVals = nullptr; }
      logMem("apres caches systemes");
      if (gamesIdx) { free(gamesIdx); gamesIdx = nullptr; }
      logMem("apres index jeux");
      void *t1 = malloc(11264);
      Serial.printf("[MEMPROBE] malloc 11264 (tinfl): %s\n", t1 ? "OK" : "ECHEC");
      void *t2 = malloc(1500 + 2048);
      Serial.printf("[MEMPROBE] malloc 3548 (buffers): %s\n", t2 ? "OK" : "ECHEC");
      if (t1) free(t1);
      if (t2) free(t2);
      Serial.println("[MEMPROBE] fin -- redemarrage");
      delay(500);
      rbRestart("ino:9233");
    }
    break;

  case MqttCommand::CMD_SHOW_CONFIG:
    // Declenche depuis Recalbox (script "Config Web DMD") pour retrouver/
    // afficher l'IP du DMD sans toucher au WiFi -- reutilise exactement
    // l'affichage deja declenche par handleDmdOpen() quand la page web est
    // ouverte normalement.
    if (g_sdOpInProgress) { Serial.println("[CMD] show_config ignored (web deja ouvert)"); break; }
    // v150 -- un CMD_SHOW_CONFIG est un vrai message MQTT au meme titre que
    // CMD_GAME/CMD_SYSTEM/CMD_DEFAULT/CMD_SCORE (qui levent deja ce drapeau,
    // voir nettoyage pre-merge master) -- change de mode d'affichage de
    // toute facon juste apres, mais evite que le clignotement "en attente"
    // reprenne si jamais MODE_CONFIG est quitte sans autre message entre
    // temps.
    g_mqttConnectedScreenUntilMs = 0;
    clearFirstBoot();
    webDmdSetMainMsg("WEB DMD CONFIG");
    // Ligne 2 : message complet (defile automatiquement si >128px, cf boucle
    // de rendu MODE_CONFIG) plutot que la seule IP -- plus clair pour
    // l'utilisateur qui regarde l'ecran du DMD sans autre contexte.
    // Repli 0.0.0.0 (bug corrige 2026-08-05, seul site du fichier qui ne
    // l'avait pas) : WiFi.localIP() est vide en mode AP pur.
    {
      String ip = WiFi.localIP().toString();
      if (ip == "0.0.0.0") ip = WiFi.softAPIP().toString();
      if (ip == "0.0.0.0") ip = "192.168.4.1";
      webDmdPause(trOpenBrowserAt(ip), 0xFFE0);
    }
    break;

  case MqttCommand::CMD_WIFI_RECOVERY:
    // Declenche depuis Recalbox (script "WiFi Recovery DMD") quand le web
    // config est injoignable via l'IP STA normale (ex. pare-feu inter-VLAN).
    // Redemarre en WIFI_AP pur (seul mode fiable mesure sur ce materiel, cf
    // AP_STA rejete precedemment) avec compte a rebours de 3 min avant retour
    // automatique.
    Serial.println("[CMD] wifi_recovery -> reboot en AP secours");
    writeConfigFlag("force_ap_recovery", "1");
    delay(100);
    rbRestart("ino:9274");
    break;

  case MqttCommand::CMD_REBOOT:
    // Declenche depuis Recalbox (script "Reboot DMD") : redemarrage simple,
    // sans condition (pas de garde g_sdOpInProgress) -- c'est le bouton de
    // secours en cas de DMD bloque/affichage fige, il ne doit jamais pouvoir
    // etre lui-meme ignore.
    Serial.println("[CMD] reboot demande par l'utilisateur");
    delay(100);
    rbRestart("ino:9284");
    break;

  // Luminosite en direct via MQTT (v70) : cmd.arg = pourcentage 0-100 en
  // texte (ex. publie par "mosquitto_pub -t marquee/cmd -m 'CMD=brightness
  // ARG=50'" depuis v148 -- topic unique, plus marquee/cmd/brightness).
  // RAM uniquement (comme les autres commandes MQTT) -- pas de reecriture
  // de /config.ini ici, ca reste le role explicite de "Sauvegarder" sur la
  // page web. setBrightness8() est sans risque a appeler a tout moment
  // (reecrit juste les bits OE/PWM du buffer DMA deja actif).
  case MqttCommand::CMD_BRIGHTNESS:
  {
    // v150 -- meme raisonnement que CMD_SCORE/CMD_SHOW_CONFIG (nettoyage
    // pre-merge master) : un vrai message MQTT recu, meme s'il ne change ni
    // currentMode ni currentPngPath (la luminosite seule n'affecte que le
    // PWM du buffer DMA deja affiche) -- sans ca, l'ecran "RecalBox
    // connectee" pouvait continuer a clignoter indefiniment alors que du
    // trafic MQTT reel passait bel et bien.
    g_mqttConnectedScreenUntilMs = 0;
    int pct = cmd.arg.toInt();
    if (pct >= 0 && pct <= 100) {
      screenBrightness = map(pct, 0, 100, 0, 255);
      if (display) display->setBrightness8(screenBrightness);
      Serial.println("[CMD] brightness -> " + String(pct) + "%");
    } else {
      Serial.println("[CMD] brightness ignoree (valeur hors 0-100: " + cmd.arg + ")");
    }
    break;
  }

  // Pas de luminosite relatif +10%/-10% via MQTT (v77) : declenche par un
  // script Recalbox ("mosquitto_pub -t marquee/cmd -m 'CMD=brightness_up'"
  // ou "CMD=brightness_down" depuis v148 -- topic unique), payload ignore.
  // Contrairement a CMD_BRIGHTNESS ci-dessus (RAM only), ces 2 commandes
  // PERSISTENT la nouvelle valeur dans /config.ini via writeConfigFlag() --
  // choix utilisateur explicite, un +10%/-10% declenche depuis un script
  // doit survivre a un reboot sans passer par le bouton "Sauvegarder" web.
  // Ecriture SD conditionnelle (seulement si la valeur clampee change
  // reellement, ex. deja a 100% et +10% redemande) pour ne pas ecrire sur
  // la SD inutilement.
  case MqttCommand::CMD_BRIGHTNESS_UP:
  case MqttCommand::CMD_BRIGHTNESS_DOWN:
  {
    // v150 -- meme motif que CMD_BRIGHTNESS juste au-dessus.
    g_mqttConnectedScreenUntilMs = 0;
    int curPct = (int)round(screenBrightness * 100.0 / 255.0);
    int delta  = (cmd.type == MqttCommand::CMD_BRIGHTNESS_UP) ? 10 : -10;
    int newPct = constrain(curPct + delta, 0, 100);
    if (newPct != curPct) {
      screenBrightness = map(newPct, 0, 100, 0, 255);
      if (display) display->setBrightness8(screenBrightness);
      writeConfigFlag("brightness", String(newPct));
      Serial.println("[CMD] brightness " + String(delta > 0 ? "+" : "") + String(delta) +
                      "% -> " + String(newPct) + "% (sauvegarde config.ini)");
    } else {
      Serial.println("[CMD] brightness deja au " + String(newPct == 0 ? "minimum" : "maximum") + " (" + String(newPct) + "%)");
    }
    break;
  }

  // v104 -- cases CMD_INGAME/CMD_GAME_INFO/CMD_ACHIEVEMENT restent retirees
  // (game_info/achievement port supprime, pas redemande). CMD_SCORE
  // reintroduit ci-dessous en v110, voir entete changelog complet.
  case MqttCommand::CMD_SCORE:
  {
    if (g_sdOpInProgress) { Serial.println("[CMD] score ignore (web open)"); break; }
    // v149 -- un CMD_SCORE est un "vrai message MQTT" au meme titre que
    // CMD_GAME/CMD_SYSTEM/CMD_DEFAULT (qui levent deja ce drapeau) : sans
    // cette ligne, un score recu pendant l'ecran "RecalBox connectee"
    // (CMD_WAITING_MQTT) memorisait CET ECRAN comme mode a restaurer
    // (juste en dessous) -- le DMD restait alors coince en boucle
    // score/ecran-connectee indefiniment. Voir changelog v149 + DECISIONS.md.
    g_mqttConnectedScreenUntilMs = 0;
    // v110 -- ne memorise le mode a restaurer QUE si on n'est pas deja en
    // train d'afficher un score (sinon un 2e score arrivant pendant
    // l'affichage du 1er ecraserait g_modeBeforeScore avec MODE_SCORE
    // lui-meme -- le jeu redemarrerait alors en MODE_SCORE au lieu de
    // reprendre le jeu, cassant la garantie anti-blocage).
    if (currentMode != MODE_SCORE) g_modeBeforeScore = currentMode;
    // v111 -- prefixe optionnel "@<ms>|" (voir SCORE_DURATION_OVERRIDE_MIN/
    // MAX_MS) : duree d'affichage PAR MESSAGE au lieu du fixe
    // SCORE_DISPLAY_DURATION_MS -- retire du payload AVANT drawScoreScreen()
    // (jamais visible a l'affichage, purement un en-tete de controle).
    // Format invalide/hors bornes -> ignore silencieusement, comportement
    // par defaut inchange (aucun risque de plantage sur un payload malforme).
    {
      String payload = cmd.arg;
      unsigned long durMs = SCORE_DISPLAY_DURATION_MS;
      if (payload.length() > 1 && payload.charAt(0) == '@') {
        int sep = payload.indexOf('|');
        if (sep > 1) {
          long parsed = payload.substring(1, sep).toInt();
          if (parsed >= SCORE_DURATION_OVERRIDE_MIN_MS && parsed <= SCORE_DURATION_OVERRIDE_MAX_MS) {
            durMs = (unsigned long)parsed;
            payload = payload.substring(sep + 1);
          }
        }
      }
      drawScoreScreen(payload);
      // v111 -- BUG REEL introduit par erreur PENDANT cette meme session
      // (perdu lors de la restructuration pour le prefixe "@ms|" ci-dessus) :
      // cette ligne avait disparu, donc currentMode ne passait JAMAIS a
      // MODE_SCORE -- drawScoreScreen() dessinait bien le texte, mais des
      // l'iteration loop() suivante, le switch(currentMode) restait sur
      // l'ancien mode (MODE_GIF) et redessinait la frame suivante du
      // marquee PAR-DESSUS, expliquant le "flash" d'une seule frame
      // rapporte par l'utilisateur (rawpack jamais interrompu, exactement
      // son hypothese). Confirme sur materiel via un detecteur generique
      // de transition de currentMode : AUCUNE transition n'etait jamais
      // loguee malgre un texte visible un instant -- preuve que
      // currentMode ne changeait tout simplement pas.
      currentMode = MODE_SCORE;
      g_scoreShowUntilMs = millis() + durMs;
      Serial.println("[CMD] score -> affiche " + String(durMs / 1000.0, 1) + "s puis retour auto au jeu");
    }
    break;
  }

  // Apercu de theme horloge depuis la page web (v72, onglet Horloge ;
  // fixes v73 ci-dessous) -- cmd.arg = "stop" (quitte la page ou aucun
  // thème selectionne) ou un theme ("-1".."9", cf. select #clock_theme).
  // RAM only / affichage uniquement, ne touche jamais /config.ini
  // (independant du bouton "Sauvegarder"). Jamais emise par la Recalbox
  // (topic web uniquement).
  case MqttCommand::CMD_CLOCK_PREVIEW:
  {
    if (cmd.arg == "stop") {
      // v73 : NE PLUS appeler resumePlaylist() ici -- ce "stop" arrive a
      // chaque fois qu'on quitte la page Horloge (pagehide/beforeunload),
      // y compris pour changer d'onglet vers Basic/Network/Media, PAS
      // seulement en quittant tout le web config. Or g_sdOpInProgress reste
      // vrai dans ce cas (repose de toute facon par le triggerWebConfigModeSoft()
      // de la page suivante) -- relancer la playlist ici cassait la
      // protection web (ecran "WEB DMD CONFIG" annule, GIFs qui repartent).
      // resumePlaylist() reste le rôle exclusif du bouton "Reprendre DMD"
      // (/dmd-resume, voir webDmdResume()). On se contente de reafficher
      // l'ecran de pause config deja pose (g_sdOpMsg/g_sdOpSubMsg encore a
      // jour depuis le dernier triggerWebConfigModeSoft()).
      if (!g_sdOpInProgress) {
        // v241 : mode config deja quitte (« Reprendre DMD »), l'ecran appartient a la Recalbox / la playlist -- NE PAS forcer l'ecran de config (DMD vide).
        if (g_clockPreviewShown) {
          // ...mais un apercu horloge etait a l'ecran (lance apres la reprise) : il faut rendre l'ecran, sinon l'horloge reste figee -> meme reprise que « Reprendre DMD »
          // (resync de l'etat reel de la Recalbox). webDmdResume() leve g_clockPreviewAbort pour un apercu qui tournerait encore : on le rebaisse, il n'y en a plus.
          Serial.println("[CLOCK] preview stop apres reprise -> retour a l'etat de la Recalbox");
          webDmdResume();
          g_clockPreviewAbort = false;
        } else {
          Serial.println("[CLOCK] preview stop ignore (mode config deja quitte, aucun apercu)");
        }
        g_clockPreviewShown = false;
        break;
      }
      g_clockPreviewShown = false;
      Serial.println("[CLOCK] preview stop");
      currentMode = MODE_CONFIG;
      display->clearScreen();
      webDmdForceRedraw();
      break;
    }
    // v73 : garde g_sdOpInProgress supprimee -- elle bloquait 100% des
    // tentatives (voir en-tete de fichier v73) : cette commande vient
    // justement de la page Horloge, qui vient elle-meme de poser
    // g_sdOpInProgress=true en se chargeant. Aucun conflit SD reel a
    // proteger ici (webServer mono-thread).
    // v267 -- apercu d'un widget du decor (arg « w<id> ») : une duree, puis retour a l'ecran de config
    if (cmd.arg.length() > 1 && cmd.arg[0] == 'w') {
      String wa = cmd.arg.substring(1); int c1 = wa.indexOf(':');
      int wid = wa.substring(0, c1 < 0 ? wa.length() : c1).toInt();
      int pStyle = -1, pDur = 0; String pTheme, pLo, pLw; bool pHasTheme = false;   // v275/v283 -- style / duree / theme affiches dans la page (apercu sans enregistrer)
      if (c1 >= 0) { int c2 = wa.indexOf(':', c1 + 1); pStyle = wa.substring(c1 + 1, c2 < 0 ? wa.length() : c2).toInt();
        if (c2 >= 0) { int c3 = wa.indexOf(':', c2 + 1); pDur = wa.substring(c2 + 1, c3 < 0 ? wa.length() : c3).toInt(); if (c3 >= 0) { String rest = wa.substring(c3 + 1); const int c4 = rest.indexOf(':'); if (c4 >= 0) { const int c5 = rest.indexOf(':', c4 + 1); pLo = rest.substring(c4 + 1, c5 < 0 ? rest.length() : c5); if (c5 >= 0) pLw = rest.substring(c5 + 1); rest = rest.substring(0, c4); } pTheme = quoteSlugList(rest); pHasTheme = true; } } }      if (wid >= 1 && wid < DECO_ITEM_COUNT) {
        gif.close(); gifOpened=false; currentPngPath=""; pngDrawn=false;
        currentMode=MODE_BLACK; display->clearScreen();
        Serial.println("[DECO] apercu widget " + String(wid));
        { const uint8_t oldDur = decoDur[wid], oldAmb = decoAmbStyle; const String oldQ = decoQuoteTheme;   // valeurs temporaires : jamais gardees (le config.ini est reecrit depuis la RAM)
          if (pDur >= 1 && pDur <= 120) decoDur[wid] = (uint8_t)pDur;
          if (wid == 4 && pStyle >= 0 && pStyle <= 8) decoAmbStyle = (uint8_t)pStyle;
          if (wid == 7 && pHasTheme) decoQuoteTheme = pTheme;
          const int pSt = (pStyle >= 1 && pStyle <= 8) ? pStyle : 0; const int32_t oldCa = decoAmbCol[pSt][0], oldCb = decoAmbCol[pSt][1]; if (wid == 4 && pSt > 0 && (pLo.length() || pLw.length())) { decoAmbCol[pSt][0] = hexColor(pLo); decoAmbCol[pSt][1] = hexColor(pLw); }   // v311 : couleurs du style apercu, non enregistrees (vide / « - » = auto)
          g_clockPreviewAbort = false;   // v306g : on repart d'un drapeau propre (la requete suivante le levera pour interrompre CET apercu)
          decoRunWidget(wid, true);
          decoDur[wid] = oldDur; decoAmbStyle = oldAmb; decoQuoteTheme = oldQ; decoAmbCol[pSt][0] = oldCa; decoAmbCol[pSt][1] = oldCb; }        currentMode = MODE_CONFIG; display->clearScreen(); webDmdForceRedraw();
        g_clockPreviewShown = false;
      }
      break;
    }
    int previewTheme = cmd.arg.toInt();
    if (previewTheme < -1 || previewTheme >= CLOCK_THEME_TOTAL) {
      Serial.println("[CLOCK] preview ignoree (theme invalide: " + cmd.arg + ")");
      break;
    }
    // Meme nettoyage que CMD_STOP : interrompt proprement un GIF/PNG en
    // cours avant de basculer sur l'apercu.
    gif.close(); gifOpened=false; currentPngPath=""; pngDrawn=false;
    currentMode=MODE_BLACK; display->clearScreen();
    g_clockPreviewShown = true;   // v241
    Serial.println("[CLOCK] preview theme=" + cmd.arg);
    showClock(previewTheme); // bloquant, sans limite de duree -- voir showClock()
    break;
  }

  default: break;
  }
  // v178 -- INSTRUMENTATION DIAGNOSTIC (voir declaration de
  // g_pendingGameRecvMs) : mesure honnete recv->dispatch. A CE point,
  // currentMode/gifOpened/etc. sont DEJA a jour (le case CMD_GAME ci-dessus
  // vient de les poser, de facon synchrone) -- le rendu reel (switch
  // (currentMode) dans loop()) suit dans quelques instructions, MEME
  // iteration. Contrairement au [DIAG] currentMode (autre detecteur,
  // generique, imprime au DEBUT de l'iteration SUIVANTE -- mesurait donc en
  // realite la fin de l'attente de LA FRAME SUIVANTE, pas ce delai-ci), ce
  // print-ci reflete le vrai temps ecoule entre la reception UDP et le
  // moment ou le contenu est pret a etre dessine.
  if (cmd.type == MqttCommand::CMD_GAME && gameRecvMsSnapshot != 0)
  {
    Serial.println("[LATENCY] game recv->dispatch=" + String(millis() - gameRecvMsSnapshot)
                   + "ms arg=" + cmd.arg);
  }
}

// --------------------------------------------------
// v5 (2026-09-14) -- onMqttMessage() SUPPRIME (~140 lignes). Code MORT
// verifie : enregistre comme callback (mqttClient.setCallback(), setup())
// mais jamais REELLEMENT invoque -- seul mqttClient.loop() peut declencher
// un callback PubSubClient, et mqttClient.loop() ne s'execute que dans
// mqttTask() (voir plus bas), jamais cree en pratique (MQTT_ENABLED=false).
// Toute la logique de dispatch qu'il contenait (stop/default/system/game/
// show_config/wifi_recovery/reboot/brightness*/score/ingame) est de toute
// facon deja dupliquee et active cote UDP dans handleUdpCommand() (voir
// plus bas) -- aucune fonctionnalite perdue. Historique complet recuperable
// via git si besoin.
// --------------------------------------------------
#if 0
void onMqttMessage(char *topic, byte *payload, unsigned int length)
{
  // v142 -- voir commentaire complet pres de sa declaration : un message
  // RECU (quel qu'il soit) est la preuve la plus directe que le lien MQTT
  // est reellement UTILE, pas seulement "connecte" au sens transport.
  g_lastMqttUsefulMs=millis();
  String t=String(topic); String msg="";
  // reserve() : sans lui, la concatenation octet-par-octet reallouait le
  // buffer de la String a chaque caractere dans le pire cas -- ce handler
  // s'execute pour CHAQUE message MQTT recu (seule l'action qui en decoule
  // est ignoree via g_sdOpInProgress plus bas, pas ce traitement). Reste une
  // optimisation valable en general, meme si non liee au cas heap-critique
  // reporte le 2026-07-26 (RB eteinte au moment du test -> aucun message
  // MQTT recu, seules des tentatives de connexion en echec -- ce handler
  // n'avait donc pas pu s'executer ce jour-la).
  msg.reserve(length + 1);
  for(unsigned int i=0;i<length;i++) msg+=(char)payload[i];
  msg.trim();
  Serial.println("[MQTT] "+t+" -> "+msg);
  mqttLogAdd(t,msg);

  if(mqttCmdMutex==nullptr) return;
  if(xSemaphoreTake(mqttCmdMutex,pdMS_TO_TICKS(10))!=pdTRUE) return;

  // Fenetre de grace CMD_WAITING_MQTT (voir mqttTask()) : un message RETENU
  // (mosquitto -r, rejoue par le broker des la souscription -- ex:
  // "system=lastplayed" publie par le pont marquee lors d'une session
  // precedente) arrive quasi instantanement a la connexion et ecraserait
  // sinon l'image de secours avant meme qu'elle soit visible. On ignore
  // uniquement system/game pendant cette fenetre tres courte (1.5s) --
  // stop/show_config/wifi_recovery/reboot restent des actions explicites,
  // jamais supprimees.
  // "default" RETIRE de ce filtre (v45, 2026-08-03, bug reel confirme :
  // detection clip/demo ne fonctionnait pas si RB etait DEJA en mode demo au
  // moment de la connexion MQTT -- son message "default" arrive alors lui
  // aussi quasi instantanement, dans cette meme fenetre, et etait ignore a
  // tort comme s'il s'agissait d'un retenu perime). Contrairement a
  // system/game (qui peuvent afficher un JEU perime/faux), "default" ne
  // presente aucun risque a etre honore immediatement, retenu ou frais : il
  // reflete toujours le DERNIER etat connu reel de RB (veille/demo), jamais
  // "faux" en soi -- et depuis le retrait de la reprise auto par delai (v45
  // egalement), c'est desormais le SEUL moyen de sortir de l'ecran d'attente
  // si RB est deja en demo a la connexion.
  // v102 -- inWaitingGrace (le filtre lui-meme) retire : voir le commentaire
  // complet pres du dispatch system/game plus bas, qui etait le DERNIER
  // usage de cette variable (system/game desormais traites comme default,
  // v45). g_mqttWaitingUntilMs/MQTT_WAITING_GRACE_MS retires a leur tour en
  // v150 (nettoyage pre-merge master) -- restaient ecrits sans plus jamais
  // etre lus depuis ce retrait, code mort confirme par revue.

  // v96 -- default/system/game passent desormais par leur slot dedie (voir
  // declaration de g_pendingGame et al.) au lieu du pendingCmd generique,
  // pour ne plus jamais etre ecrases par un type de commande different
  // (score/game_info/ingame...) arrivant juste apres dans la meme rafale.
  // v148 -- FUSION des 12 topics marquee/cmd/* en UN SEUL topic
  // (marquee/cmd), retour utilisateur explicite (session du 02/09 tard) :
  // reduire l'EXPOSITION au blocage TX post-CONNACK plutot que d'attendre
  // sa cause racine (mur de plateforme atteint, voir memoire projet) --
  // 12 topics = jusqu'a 24 envois SUBSCRIBE en rafale a chaque
  // reconnexion, largement au-dessus du plafond de ~16 segments TCP
  // simultanement non-accuses trouve dans le sdkconfig du core (v147).
  // 1 seul topic = 1 seul SUBSCRIBE par reconnexion (+ mqttEventTopic,
  // topic ES brut inchange car pas sous notre controle de publication).
  // Format du payload, meme esprit que extractField()/le topic evenement
  // ES existant (paires cle=valeur separees par des espaces, pas de
  // dependance JSON ajoutee) : "CMD=<nom> ARG=<reste du message>" --
  // CMD toujours en 1er (mot simple, sans espace, extractField() suffit),
  // ARG toujours en dernier et prend tout le reste du message JUSQU'A LA
  // FIN (pas jusqu'au prochain espace) pour rester compatible avec des
  // arguments contenant des espaces/pipes (ex. score = "@6800|DESCRIPTION|
  // texte avec espaces"). <nom> reprend exactement les anciens suffixes
  // de topic (stop/default/system/game/show_config/wifi_recovery/reboot/
  // brightness/brightness_up/brightness_down/score/ingame) -- meme
  // logique de dispatch qu'avant, seule la SOURCE du nom de commande
  // change (cmd extrait du payload au lieu de t).
  // v150 -- game/system/default/ingame arrivent desormais sur leur propre
  // topic retenu dedie (voir commentaire complet pres de subscribeTopics[]),
  // meme format de payload "CMD=<nom> ARG=<valeur>" qu'avant -- extraction
  // et dispatch identiques, seule la condition d'entree est elargie.
  if (t=="marquee/cmd" || t=="marquee/cmd/game" || t=="marquee/cmd/system"
      || t=="marquee/cmd/default" || t=="marquee/cmd/ingame")
  {
    String cmd = extractField(msg, "CMD");
    int argIdx = msg.indexOf("ARG=");
    String arg = (argIdx >= 0) ? msg.substring(argIdx + 4) : "";
    if     (cmd=="stop")    pendingCmd=MqttCommand(MqttCommand::CMD_STOP,"");
    else if(cmd=="default") g_pendingDefault = true;
    // v102 -- BUG REEL confirme sur materiel, reproduit plusieurs fois
    // (karatour, ctribe x2 -- la MEME commande "game" pour le MEME jeu
    // echoue silencieusement la 1ere fois dans la rafale post-reconnexion,
    // puis reussit normalement quelques dizaines de secondes plus tard
    // hors rafale) : inWaitingGrace (fenetre 1.5s, re-armee a CHAQUE
    // reconnexion via CMD_WAITING_MQTT, pas juste au 1er boot) filtrait
    // ENCORE system/game -- alors que "default" avait deja ete
    // explicitement retire de ce meme filtre en v45 pour EXACTEMENT la
    // meme raison ("un message RETENU reflete toujours le dernier etat
    // REEL connu de RB, jamais faux en soi"), argument qui s'applique
    // identiquement a system/game. system/game etaient donc
    // systematiquement ignores (sans aucun log, contrairement aux autres
    // skips explicites de ce fichier) des qu'ils faisaient partie de la
    // rafale de messages retenus livree juste apres resouscription --
    // expliquant precisement le symptome observe ("CMD_GAME/SYSTEM
    // silencieux post-reconnexion", documente comme mystere non resolu
    // avant cette decouverte). Fix : retire du filtre, meme traitement
    // que default depuis v45.
    else if(cmd=="system")  { lastSysName=arg; g_pendingSystemArg=arg; g_pendingSystem=true; }
    else if(cmd=="game")    { g_pendingGameArg=arg; g_pendingGame=true; }
    else if(cmd=="show_config") pendingCmd=MqttCommand(MqttCommand::CMD_SHOW_CONFIG,"");
    else if(cmd=="wifi_recovery") pendingCmd=MqttCommand(MqttCommand::CMD_WIFI_RECOVERY,"");
    else if(cmd=="reboot")        pendingCmd=MqttCommand(MqttCommand::CMD_REBOOT,"");
    else if(cmd=="brightness")    pendingCmd=MqttCommand(MqttCommand::CMD_BRIGHTNESS,arg);
    else if(cmd=="brightness_up")   pendingCmd=MqttCommand(MqttCommand::CMD_BRIGHTNESS_UP,"");
    else if(cmd=="brightness_down") pendingCmd=MqttCommand(MqttCommand::CMD_BRIGHTNESS_DOWN,"");
    // v110 -- score : payload vide ignore (rien a afficher). game_info/
    // achievement restent retires (v104), pas redemandes par l'utilisateur.
    else if(cmd=="score") { if(arg.length()>0) pendingCmd=MqttCommand(MqttCommand::CMD_SCORE,arg); }
    // v122 -- ingame (voir g_recalboxInGame) : simple etat courant, pas
    // une commande d'affichage -- ecrit directement ici, pas de passage
    // par pendingCmd/le switch de processPendingMqttCommand().
    else if(cmd=="ingame") g_recalboxInGame = (arg=="1");
  }
  else if(t==mqttEventTopic)
  {
    String ev=extractField(msg,"EVENT");
    String inGame=extractField(msg,"IN_GAME");
    String lastSys=extractField(msg,"LAST_SYS");
    Serial.println("[EVENT] ev="+ev+" in_game="+inGame+" sys="+lastSys);
    if(ev=="startgameclip"&&inGame=="0")
      pendingCmd=MqttCommand(MqttCommand::CMD_STARTCLIP,"");
    else if((ev=="stopgameclip"||ev=="wakeup"||ev=="systembrowsing")&&inGame=="0")
    {
      String sys=(lastSys.length()>0)?lastSys:lastSysName;
      if(sys.length()>0){lastSysName=sys;pendingCmd=MqttCommand(MqttCommand::CMD_RESUMESYS,sys);}
      else g_pendingDefault = true; // v96 -- slot dedie, voir commentaire pres de sa declaration
    }
  }
  xSemaphoreGive(mqttCmdMutex);
}
#endif // onMqttMessage() -- voir #if 0 ci-dessus

// ==================================================================
// v281 -- STATISTIQUES RECALBOX (widget id 6) : lancements de parties comptes par le DMD lui-meme.
// Une partie = transition « ingame » 0 -> 1 (rungame cote Recalbox), le jeu = dernier « game <systeme>/<rom> » recu.
// Compteurs en RAM (structure statique ~0,9 Ko, aucune allocation dynamique), ecrits sur la SD seulement hors partie,
// 30 s apres le dernier lancement (jamais dans le chemin chaud de la reception UDP).
// ==================================================================
#define STAT_GAMES 24
#define STAT_SYS   12
struct StatGame { char name[28]; uint16_t n; };
struct StatSys  { char name[12]; uint16_t n; };
struct StatsData { uint32_t magic; uint32_t total; int32_t day; uint16_t today; uint16_t pad; StatGame g[STAT_GAMES]; StatSys s[STAT_SYS]; };
static const uint32_t STAT_MAGIC = 0x53544131UL;   // 'STA1'
static StatsData s_st;
static bool s_stDirty = false; static unsigned long s_stDirtyMs = 0;
static char g_lastGameArg[48] = {0};

static int decoStatsDayKey()
{
  time_t now; time(&now); struct tm t; localtime_r(&now, &t);
  return (t.tm_year < 100) ? -1 : (int)((t.tm_year + 1900) * 1000 + t.tm_yday);
}

static void decoStatsLoad()
{
  memset(&s_st, 0, sizeof(s_st)); s_st.magic = STAT_MAGIC;
  if (ESP.getMaxAllocHeap() < 12000) { Serial.println("[STATS] chargement saute (tas)"); return; }
  File f = SD.open("/stats.dat");
  if (f) {
    if ((size_t)f.size() == sizeof(s_st)) { StatsData tmp; if (f.read((uint8_t *)&tmp, sizeof(tmp)) == sizeof(tmp) && tmp.magic == STAT_MAGIC) s_st = tmp; }
    f.close();
  }
  Serial.println("[STATS] charge : total=" + String(s_st.total) + " aujourd'hui=" + String(s_st.today));
}

static void decoStatsFlush()
{
  if (ESP.getMaxAllocHeap() < 12000) return;
  SD.remove("/stats.dat");
  File f = SD.open("/stats.dat", FILE_WRITE);
  if (!f) return;
  f.write((const uint8_t *)&s_st, sizeof(s_st));
  f.close();
  s_stDirty = false;
  Serial.println("[STATS] ecrit sur la SD (total=" + String(s_st.total) + ")");
}

void decoStatsReset()   // appelee par POST /stats-reset (web_config.h)
{
  memset(&s_st, 0, sizeof(s_st)); s_st.magic = STAT_MAGIC;
  SD.remove("/stats.dat");
  s_stDirty = false;
  Serial.println("[STATS] remises a zero");
}

// Appel regulier depuis loop() : ecriture differee, jamais pendant une partie ni une page de config.
static void decoStatsService()
{
  if (s_stDirty && !g_recalboxInGame && !g_sdOpInProgress && (millis() - s_stDirtyMs) >= 30000UL) decoStatsFlush();
}

static void decoStatsBump(char *name, size_t nameLen, uint16_t *cnt, size_t recSize, int nrec, const char *key)
{
  // tableau de nrec enregistrements {char name[nameLen]; uint16_t n;} contigus : recSize = taille d'un enregistrement
  int freeIdx = -1, minIdx = 0; uint16_t minN = 65535;
  for (int i = 0; i < nrec; i++) {
    char *nm = name + (size_t)i * recSize; uint16_t *c = (uint16_t *)((char *)cnt + (size_t)i * recSize);
    if (nm[0] == 0) { if (freeIdx < 0) freeIdx = i; continue; }
    if (strncmp(nm, key, nameLen - 1) == 0) { if (*c < 65535) (*c)++; return; }
    if (*c < minN) { minN = *c; minIdx = i; }
  }
  const int at = (freeIdx >= 0) ? freeIdx : minIdx;   // table pleine : on remplace le moins joue
  char *nm = name + (size_t)at * recSize; uint16_t *c = (uint16_t *)((char *)cnt + (size_t)at * recSize);
  strncpy(nm, key, nameLen - 1); nm[nameLen - 1] = 0; *c = 1;
}

// « sys/rom » -> noms propres : extension et etiquettes « (USA) » retirees, '_' -> ' ', majuscules.
static void decoStatsClean(const char *src, char *dst, size_t dstLen)
{
  size_t n = 0;
  for (const char *p = src; *p && n < dstLen - 1; p++) {
    if (*p == '(' || *p == '[') break;
    dst[n++] = (*p == '_') ? ' ' : (char)toupper((unsigned char)*p);
  }
  while (n > 0 && dst[n - 1] == ' ') n--;
  dst[n] = 0;
  // extension (.sfc, .zip...) : dernier '.' suivi de 1 a 4 caracteres alphanumeriques en fin de nom
  const char *dot = strrchr(dst, '.');
  if (dot && dot != dst && strlen(dot + 1) >= 1 && strlen(dot + 1) <= 4) { bool ok = true; for (const char *q = dot + 1; *q; q++) if (!isalnum((unsigned char)*q)) ok = false; if (ok) dst[dot - dst] = 0; }
}

static void decoStatsRecordLaunch()
{
  if (!g_lastGameArg[0]) return;
  const int dk = decoStatsDayKey();
  if (dk >= 0 && s_st.day != dk) { s_st.day = dk; s_st.today = 0; }
  if (s_st.total < 4000000000UL) s_st.total++;
  if (s_st.today < 65535) s_st.today++;
  char sysRaw[16] = {0}, romRaw[40] = {0};
  const char *sl = strchr(g_lastGameArg, '/');
  if (sl) { size_t a = (size_t)(sl - g_lastGameArg); if (a > sizeof(sysRaw) - 1) a = sizeof(sysRaw) - 1; memcpy(sysRaw, g_lastGameArg, a); strncpy(romRaw, sl + 1, sizeof(romRaw) - 1); }
  else strncpy(romRaw, g_lastGameArg, sizeof(romRaw) - 1);
  char sys[12], rom[28];
  decoStatsClean(sysRaw, sys, sizeof(sys)); decoStatsClean(romRaw, rom, sizeof(rom));
  if (rom[0]) decoStatsBump(s_st.g[0].name, sizeof(s_st.g[0].name), &s_st.g[0].n, sizeof(StatGame), STAT_GAMES, rom);
  if (sys[0]) decoStatsBump(s_st.s[0].name, sizeof(s_st.s[0].name), &s_st.s[0].n, sizeof(StatSys), STAT_SYS, sys);
  s_stDirty = true; s_stDirtyMs = millis();
  Serial.println(String("[STATS] partie : ") + sys + " / " + rom + " (aujourd'hui " + String(s_st.today) + ", total " + String(s_st.total) + ")");
}

// --------------------------------------------------
// v1/v2 -- piste UDP (voir TRANSPORT_PLAN_UDP.md)
// --------------------------------------------------
// Fire-and-forget, sans connexion/handshake -- objectif : eliminer la classe
// de bug MQTT documentee (mur de plateforme, connect()/subscribe() bloquants,
// voir memoire projet) en s'affranchissant de tout etat TCP a faire "caler".
// v1 -- prototype limite a CMD_SCORE seul, VALIDE sur materiel reel le
// 2026-09-08 (paquet UDP -> [UDP] logue -> CMD_SCORE affiche -> retour
// normal, voir DECISIONS.md). v2 -- etendu a TOUT le jeu de commandes du
// bloc marquee/cmd de onMqttMessage() (stop/default/system/game/
// show_config/wifi_recovery/reboot/brightness*/score/ingame), meme
// dispatch, duplique plutot que factorise (voir commentaire pres du
// dispatch plus bas). PAS ENCORE teste sur materiel au-dela de score.
// Meme format de payload que MQTT (v148) : "CMD=<nom> ARG=<reste>", memes
// extractField()/dispatch que onMqttMessage() -- seule la SOURCE change.
// Non bloquant : parsePacket() renvoie 0 immediatement s'il n'y a rien a
// lire (pas d'attente), donc un appel a chaque loop() est sans cout notable
// quand aucun datagramme n'arrive.
// MQTT reste actif en parallele (comparaison prevue par le plan) --
// AUCUNE des 2 voies n'est encore coupee.

// v316 -- MULTI-RECALBOX. recalboxIP = IP active ; recalboxIPs[] = liste (4 max) ; recalboxTarget 0 = auto.
void rbParseList(const String &csv)
{
  recalboxIPCount = 0; String cur;
  for (unsigned i = 0; i <= csv.length(); i++) {
    const char c = (i < csv.length()) ? csv[i] : ',';
    if (c == ',' || c == ';' || c == ' ') { cur.trim(); if (cur.length() && recalboxIPCount < 4) recalboxIPs[recalboxIPCount++] = cur; cur = ""; }
    else cur += c;
  }
}
String rbListCsv()
{
  String s; for (uint8_t i = 0; i < recalboxIPCount; i++) { if (i) s += ","; s += recalboxIPs[i]; }
  return s;
}
void rbNormalizeList()
{
  String tmp[4]; uint8_t n = 0;
  for (uint8_t i = 0; i < recalboxIPCount && i < 4; i++) {
    String s = recalboxIPs[i]; s.trim(); if (!s.length()) continue;
    bool dup = false; for (uint8_t j = 0; j < n; j++) if (tmp[j] == s) dup = true;
    if (!dup) tmp[n++] = s;
  }
  if (recalboxIP.length() > 0) {   // IP active deja connue mais absente de la liste (ancien config.ini, ancien toolkit) : elle passe en tete
    bool in = false; for (uint8_t j = 0; j < n; j++) if (tmp[j] == recalboxIP) in = true;
    if (!in) { if (n >= 4) n = 3; for (int j = n; j > 0; j--) tmp[j] = tmp[j - 1]; tmp[0] = recalboxIP; n++; }
  }
  for (uint8_t i = 0; i < 4; i++) recalboxIPs[i] = (i < n) ? tmp[i] : String("");
  recalboxIPCount = n;
  if (recalboxTarget > n) recalboxTarget = 0;
  if (n > 0) {
    if (recalboxTarget > 0) recalboxIP = recalboxIPs[recalboxTarget - 1];
    else if (recalboxIP.length() == 0) recalboxIP = recalboxIPs[0];
  }
}
// appelee par la page web (/save) : nouvelle liste + cible ; l'IP active est conservee si elle reste dans la liste
void rbApplyFromWeb(const String &csv, int target)
{
  const String old = recalboxIP;
  rbParseList(csv);
  bool keep = false; for (uint8_t i = 0; i < recalboxIPCount; i++) if (recalboxIPs[i] == old) keep = true;
  recalboxIP = keep ? old : String("");
  recalboxTarget = (uint8_t)((target >= 0 && target <= 4) ? target : 0);
  rbNormalizeList();
}
static bool rbListed(const String &ip) { for (uint8_t i = 0; i < recalboxIPCount; i++) if (recalboxIPs[i] == ip) return true; return false; }
static void rbSwitchTo(const String &ip)
{
  Serial.println("[RBSW] bascule de la Recalbox " + recalboxIP + " vers " + ip);
  recalboxIP = ip; g_rbProbing = false;   // v318 : PAS d'ecriture de config.ini ici (coupure d'alimentation pendant l'ecriture = fichier tronque) ; au demarrage suivant le DMD repart de la tete de liste et rebascule seul
  g_lastPongSeenMs = millis();
  g_resendFeaturesOnNextPong = true; g_pendingConnectedScreenOnPong = true;
  sendUdpHello();
}
static void rbProbeOthers()
{
  g_rbProbing = true;
  for (uint8_t i = 0; i < recalboxIPCount; i++) {
    if (recalboxIPs[i] == recalboxIP) continue;
    IPAddress ip; if (!parseIP(recalboxIPs[i], ip)) continue;
    dmdUdp.beginPacket(ip, UDP_HELLO_PORT); dmdUdp.write((const uint8_t*)"PING", 4); dmdUdp.endPacket();
    Serial.println("[RBSW] sonde " + recalboxIPs[i]);
  }
}

// v4 -- resync UDP (voir declaration de UDP_HELLO_PORT). Envoie un simple
// datagramme "HELLO" a RB1 -- le contenu exact n'a pas d'importance (RB1
// traite TOUT paquet recu sur ce port comme un signal "renvoie l'etat
// courant", voir dmd_helpers/dmd_udp_resync.py cote RB1), seul le fait de
// l'envoyer compte. Non bloquant, best-effort (pas d'accuse de reception
// possible en UDP -- si ce paquet se perd, le DMD reste sur son dernier
// etat jusqu'au prochain vrai evenement de navigation, comme avant cette
// fonction -- pas une regression, juste pas d'amelioration ce coup-la).
void sendUdpHello()
{
  if (recalboxIP.length() == 0) return;
  IPAddress ip;
  if (!parseIP(recalboxIP, ip)) return;
  dmdUdp.beginPacket(ip, UDP_HELLO_PORT);
  dmdUdp.write((const uint8_t*)"HELLO", 5);
  dmdUdp.endPacket();
  Serial.println("[UDP] hello envoye a " + recalboxIP + ":" + String(UDP_HELLO_PORT));
}

// v183 -- ping/pong DEDIE a l'alerte "RecalBox non connectee", separe du
// hello ci-dessus -- voir sa declaration/DECISIONS.md pour le principe
// complet. Meme port que hello/features (UDP_HELLO_PORT), prefixe
// distinct "PING" pour que dmd_udp_resync.py (RB1, deja a jour v3)
// reponde "PONG" immediatement, sans relire es_state.inf.
void sendUdpPing()
{
  if (recalboxIP.length() == 0) return;
  IPAddress ip;
  if (!parseIP(recalboxIP, ip)) return;
  dmdUdp.beginPacket(ip, UDP_HELLO_PORT);
  dmdUdp.write((const uint8_t*)"PING", 4);
  dmdUdp.endPacket();
}

// v13 -- canal DMD->RB1 pour les 8 reglages hi-score/info/description/RA
// (voir broadcastFeatureStatus(), son seul appelant) -- MEME port que le
// hello (UDP_HELLO_PORT), prefixe "FEATURES:" pour que dmd_udp_resync.py
// (RB1) distingue ce message d'un simple "HELLO". best-effort, comme tout
// le reste de cette piste -- si perdu, la valeur en cache cote RB1 reste
// celle d'avant (pas pire qu'avant cette fonction, qui ne partait plus du
// tout depuis la bascule full UDP, MQTT_ENABLED=false).
void sendUdpFeatureStatus(const char *featuresPayload)
{
  if (recalboxIP.length() == 0) return;
  IPAddress ip;
  if (!parseIP(recalboxIP, ip)) return;
  String msg = String("FEATURES:") + featuresPayload;
  dmdUdp.beginPacket(ip, UDP_HELLO_PORT);
  dmdUdp.write((const uint8_t*)msg.c_str(), msg.length());
  dmdUdp.endPacket();
  Serial.println("[UDP] features envoye a " + recalboxIP + ":" + String(UDP_HELLO_PORT) + " -> " + String(featuresPayload));
}

void handleUdpCommand()
{
  // v5 -- BUG REEL confirme en usage reel (retour utilisateur : navigation
  // rapide sur RB1, "le DMD continue a defiler jusqu'aux bons marquees"
  // APRES l'arret de la navigation cote RB1 -- ecart de perf inacceptable).
  // Cause : contrairement a MQTT (pendingCmd = UN SEUL slot, ECRASE par
  // chaque nouveau message -- les positions perimees etaient donc
  // silencieusement abandonnees, seule la DERNIERE comptait), chaque
  // datagramme UDP est mis en FILE dans le buffer socket du systeme --
  // rien ne les ecrase. Chaque CMD=game traite ouvre un vrai GIF (SD +
  // decode, 100-300ms mesures en usage reel) -- une rafale de survols,
  // MEME SOUS le seuil de rafale de marquee.sh (BURST_THRESHOLD=5/s, qui
  // ne se declenche donc pas), suffit a accumuler plusieurs paquets en
  // attente plus vite que le DMD ne peut les rendre un par un, creant un
  // retard qui continue de se rattraper apres coup. Fix : VIDER tout le
  // buffer socket en une seule iteration de loop() (boucle tant que
  // parsePacket() renvoie >0), ne garder QUE LE DERNIER paquet lu -- meme
  // principe et meme raison que la "vidange non-bloquante" deja en place
  // cote RB1 (marquee.sh v30, "read -t 0" -- voir son commentaire complet)
  // pour exactement le meme probleme. Remplace le traitement "1 paquet par
  // appel" du prototype initial (v1).
  // v12 -- BUG REEL trouve par lecture du CODE SOURCE de la librairie
  // NetworkUDP (voir NetworkUdp.cpp du core ESP32-Arduino, cause exacte des
  // 5 blocages UDP de ce soir, PAS une histoire de charge/rafale) :
  // parsePacket() commence par `if (rx_buffer) return 0;` -- si un paquet
  // PRECEDENT n'a pas ete ENTIEREMENT lu (rx_buffer pas encore libere),
  // AUCUN nouveau paquet n'est plus jamais vu, DEFINITIVEMENT (jusqu'a un
  // stop()/begin()). Et read(buffer,len) ne libere rx_buffer QUE si
  // rx_buffer->available()==0 APRES la lecture. Avec l'ancien buffer de
  // 256 octets (v1, dimensionne sur le score MQTT "multi-rangs" ~90
  // octets), tout paquet UDP de plus de 255 octets (les panneaux
  // description/info de dmd_score.sh peuvent faire jusqu'a ~700 octets --
  // c'est exactement pourquoi mqttClient.setBufferSize(1024) avait ete
  // pose cote MQTT, v79) laissait un reste non lu -- rx_buffer jamais
  // libere, socket UDP bloque en PERMANENCE des le 1er payload trop long
  // recu. Fix : buffer porte a 1024 (meme taille que le buffer MQTT,
  // memes raisons) + boucle defensive apres read() qui vide tout ce qui
  // resterait malgre tout (voir plus bas) -- rx_buffer ne peut plus jamais
  // rester bloque non-vide.
  char buf[1024];
  int len = 0;
  bool gotPacket = false;
  int packetSize;
  // v171 -- "!SHUFFLE" est un signal RARE et IMPORTANT (coupe-circuit
  // anti-rafale), pas une position de navigation comme les autres "game" --
  // s'il tombe dans le lot drainé sans etre le paquet retenu par la regle
  // generique premier/dernier ci-dessous (typiquement : quelques "game=rom"
  // pre-seuil deja en file quand il arrive), il etait jete silencieusement.
  // Retenu a part, prioritaire sur le paquet "normal" choisi plus bas.
  char shuffleBuf[1024];
  int shuffleLen = 0;
  bool gotShuffle = false;
  // v7 -- BUG REEL confirme en usage reel (retour utilisateur, APRES le fix
  // v163 "vidange -> ne garder que le dernier paquet") : au DEMARRAGE d'une
  // navigation rapide (pas extreme), les 2-3 PREMIERS marquees ne
  // s'affichent plus du tout -- le vieux marquee (d'avant la navigation)
  // reste affiche plusieurs secondes avant de sauter directement a la
  // position courante. Cause : v163 ecrasait TOUJOURS par le DERNIER
  // paquet lu, meme quand seulement 2-3 etaient en attente (navigation qui
  // vient de commencer, pas encore un vrai retard accumule) -- alors que
  // marquee.sh envoie chaque survol individuellement AVANT que son propre
  // detecteur de rafale ne se declenche (voir BURST_SUSTAIN_SECONDS, les 2
  // premieres secondes d'une rafale publient normalement un evenement par
  // survol). Fix : ne "sauter en avant" que si le retard est VRAIMENT
  // important -- les premiers SKIP_AHEAD_THRESHOLD paquets sont traites
  // UN PAR UN au fil des appels successifs de loop() (comme avant v163,
  // chaque position vraiment affichee) ; seulement APRES ce seuil, les
  // paquets suivants ecrasent le paquet retenu (rattrape la position
  // reellement la plus recente si le flux entrant depasse largement ce
  // que le rendu peut suivre). MAX_UDP_DRAIN_PER_CALL (v164, borne dure a
  // 20/appel, voir son commentaire) reste inchange -- garde-fou contre un
  // flux entrant degradant le buffer socket/pool lwIP.
  const int MAX_UDP_DRAIN_PER_CALL = 20;
  const int SKIP_AHEAD_THRESHOLD = 3;
  int drained = 0;
  while ((packetSize = dmdUdp.parsePacket()) > 0 && drained < MAX_UDP_DRAIN_PER_CALL)
  {
    drained++;
    g_udpPacketsSeen++;          // v8 -- voir declaration, avant tout filtrage
    // v190 -- detection de FIN de coupure en temps reel, DES le premier
    // paquet qui revient (pas au prochain cycle 15s de l'alerte) -- voir
    // g_udpGapStartMs. Duree = ecart entre le dernier trafic reel connu
    // avant la coupure et ce paquet-ci, la mesure la plus precise possible
    // sans horodatage cote emetteur.
    if (g_udpGapStartMs != 0)
    {
      unsigned long dureeMs = millis() - g_udpGapStartMs;
      // v192 -- psmode releve ICI (fin de coupure) : si le power-save etait
      // la cause, on s'attend a le voir actif pendant TOUTE la coupure --
      // pas de garantie qu'il ait ete constant, mais un releve au debut ET
      // a la fin donne deja un signal fort si les 2 valeurs different.
      wifi_ps_type_t psModeEnd;
      int8_t psEndVal = (esp_wifi_get_ps(&psModeEnd) == ESP_OK) ? (int8_t)psModeEnd : -1;
      Serial.print("[UDPGAP] fin coupure, duree=");
      Serial.print(dureeMs);
      Serial.print("ms psmode=");
      Serial.print(psEndVal);
      // v195 -- temps cumule dans openGif()/preloadBigram() depuis le
      // dernier paquet vu (voir g_sdBlockedAccumMs) -- teste l'hypothese
      // "rafale d'acces SD -> mailbox reception UDP saturee". Si ce
      // chiffre est proche ou depasse la duree de la coupure elle-meme,
      // hypothese fortement confirmee ; s'il reste petit alors que la
      // coupure est longue, hypothese infirmee -- chercher ailleurs.
      Serial.print(" sdBlockedMs=");
      Serial.print(g_sdBlockedAccumMs);
      // v196 -- voir g_frameRenderAccumMs -- piste affinee (rendu de
      // frame en continu, pas seulement l'ouverture) apres que
      // sdBlockedMs (v195) ait refute l'hypothese "ouverture de fichier"
      // (max 339ms mesure face a des coupures de 15-20s).
      Serial.print(" frameRenderMs=");
      Serial.print(g_frameRenderAccumMs);
      // v197 -- max d'un seul appel (voir declaration de g_sdBlockedMaxMs) :
      // cette ligne "fin coupure" cumule TOUTE la fenetre de gel (15-50s),
      // y compris le rendu qui continue APRES l'arret de reception --
      // concomitant, pas causal. Le "debut coupure" jumeau (voir plus bas
      // dans loop()) donne la fenetre causale (juste AVANT le gel).
      Serial.print(" sdMax=");
      Serial.print(g_sdBlockedMaxMs);
      Serial.print(" frameMax=");
      Serial.print(g_frameRenderMaxMs);
      // v198 -- voir g_udpGapProbeCount : combien de sondes actives (~1s
      // d'intervalle) sont restees sans reponse pendant CE gel avant sa
      // resolution. 0 = jamais teste par une sonde dediee avant que la
      // reception reprenne d'elle-meme (resolu par le trafic normal ou un
      // cycle programme) -- N>=1 = N secondes de silence confirme.
      Serial.print(" probes=");
      Serial.println(g_udpGapProbeCount);
      g_udpGapStartMs = 0;
      g_udpGapProbeCount = 0;
    }
    // v195/v196/v197 -- remise a zero a CHAQUE paquet reellement vu (pas
    // seulement en fin de coupure) pour que les compteurs refletent
    // toujours la fenetre depuis le dernier paquet, meme hors coupure
    // averee.
    g_sdBlockedAccumMs = 0;
    g_frameRenderAccumMs = 0;
    g_sdBlockedMaxMs = 0;
    g_frameRenderMaxMs = 0;
    g_lastUdpSeenMs = millis();  // v8
    if (g_firstUdpSeenMs == 0) g_firstUdpSeenMs = g_lastUdpSeenMs;   // v242
    char scratch[1024]; // v12 -- 256 -> 1024, voir commentaire complet plus haut
    int l = dmdUdp.read(scratch, sizeof(scratch) - 1);
    // v12 -- garde-fou defensif : si malgre le buffer agrandi un paquet
    // encore plus long laissait un reste (rx_buffer non vide), read()
    // suivant re-livrerait CE MEME paquet residuel au lieu d'un nouveau --
    // dmdUdp.available() detecte ce cas et vide le reste explicitement
    // (jete, jamais retenu comme "le" paquet -- deja tronque de toute
    // facon). Cout nul dans le cas normal (available()==0 apres un read()
    // qui a tout consomme).
    while (dmdUdp.available() > 0) { char trash[256]; dmdUdp.read(trash, sizeof(trash)); }
    if (l <= 0) continue;
    // v171 -- verifie AVANT tout le reste si ce paquet est le signal
    // shuffle -- l >= 0 et < sizeof(scratch), l'ecriture du '\0' est donc
    // toujours dans les bornes du tableau.
    scratch[l] = '\0';
    // v316 -- plusieurs Recalbox connues : seule l'ACTIVE commande le DMD ; le PONG d'une autre (sonde) la rend active si l'active ne repond plus
    if (recalboxIPCount > 1) {
      const String rip = dmdUdp.remoteIP().toString();
      if (rip != recalboxIP && rbListed(rip)) {
        if (strcmp(scratch, "PONG") == 0 && g_rbProbing && recalboxTarget == 0) rbSwitchTo(rip);
        else continue;
      }
    }
    // v183 -- reponse au ping dedie (voir sendUdpPing()) -- jamais un
    // CMD=, consommee ICI, jamais retenue comme "le" paquet du drain.
    if (strcmp(scratch, "PONG") == 0)
    {
      g_lastPongSeenMs = g_lastUdpSeenMs; g_rbProbing = false;
      // v186 -- mesure serial uniquement (pas d'affichage), pour chiffrer
      // duree/frequence reelles des coupures applicatives avant de decider
      // d'un rattrapage d'etat a la reconnexion (voir DECISIONS.md).
      if (g_lastPingSentMs != 0)
      {
        long latenceMs = (long)(g_lastPongSeenMs - g_lastPingSentMs);
        Serial.print("[UDPCHK] pong recu, latence=");
        Serial.print(latenceMs);
        Serial.println("ms");
      }
      // v10 (2026-09-14) -- voir g_pendingConnectedScreenOnPong (sa
      // declaration) : ce PONG est la premiere preuve reelle que RB1 est
      // joignable depuis la (re)connexion WiFi -- affiche desormais l'ecran
      // "RecalBox connectee" ICI (jamais avant), plutot qu'au simple envoi
      // (fire-and-forget, sans garantie) du hello.
      if (g_resendFeaturesOnNextPong)
      {
        g_resendFeaturesOnNextPong = false;
        broadcastFeatureStatus();
        Serial.println("[UDPCHK] pong apres coupure/boot -> reglages (FEATURES) renvoyes a la Recalbox");
      }
      if (g_pendingConnectedScreenOnPong)
      {
        g_pendingConnectedScreenOnPong = false;
        if (mqttCmdMutex != nullptr && xSemaphoreTake(mqttCmdMutex, pdMS_TO_TICKS(100)) == pdTRUE)
        {
          pendingCmd = MqttCommand(MqttCommand::CMD_WAITING_MQTT, "");
          xSemaphoreGive(mqttCmdMutex);
        }
      }
      // v189 -- la coupure applicative est terminee (pong recu) : si le
      // dernier passage en playlist a ete FORCE par cette coupure (voir
      // g_recalboxDisconnectedForcedPlaylist), on ne laisse plus l'affichage
      // bloque en playlist jusqu'a une hypothetique navigation future --
      // resync complet immediat (sendUdpHello(), meme mecanisme qu'une
      // reconnexion WiFi) pour rattraper l'etat reel de RB1 (en jeu, en
      // survol...) des que la reconnexion est confirmee. Garde
      // currentMode==MODE_PLAYLIST : si une vraie navigation est deja
      // arrivee entre-temps (ex. via un paquet CMD= traite juste avant ce
      // PONG dans le meme drain), inutile de redemander un resync.
      //
      // v199 - 2026-09-12 - safe-modify - BUG REEL trouve en direct (retour
      // utilisateur : "ca n'a pas fonctionne sur la demo en cours, ca a
      // fonctionne sur la demo suivante") : la garde ne verifiait QUE
      // MODE_PLAYLIST, jamais MODE_PNG -- or plusieurs jeux demo consecutifs
      // en cache-miss (CMD_GAME chemin FAST, "cached=?") retombent sur
      // /systems/_defaults/default.png, donc MODE_PNG, PAS MODE_PLAYLIST.
      // Confirme sur materiel (serial) : currentMode reste bloque en
      // PNG (2) pendant toute la coupure, le pong de reconnexion arrive
      // pendant cet etat, la garde echoue, sendUdpHello() n'est JAMAIS
      // appele -- le DMD reste sur le contenu perime jusqu'a ce qu'un
      // TOUT NOUVEAU CMD=game arrive naturellement (la demo suivante) et
      // debloque tout par un autre chemin. MODE_PNG et MODE_BLACK ajoutes
      // a la garde -- memes "etats de repli sans contenu reel" que
      // MODE_PLAYLIST du point de vue de cette logique (a l'inverse de
      // MODE_GIF/MODE_SCORE, qui EUX signifient qu'un vrai contenu est deja
      // affiche -- resync y serait redondant/intrusif, pas ajoutes ici).
      if (g_recalboxDisconnectedForcedPlaylist)
      {
        g_recalboxDisconnectedForcedPlaylist = false;
        if (currentMode == MODE_PLAYLIST || currentMode == MODE_PNG || currentMode == MODE_BLACK)
        {
          Serial.println("[CMD] RecalBox reconnectee (pong recu) -- resync etat reel demande");
          sendUdpHello();
        }
      }
      continue;
    }
    // v239 -- theme / themeopt appliques ICI, des la reception (voir applyThemeUdp) : ne participent pas a la selection « un paquet par passage ».
    if (strncmp(scratch, "CMD=game", 8) == 0 || strncmp(scratch, "CMD=system", 10) == 0 || strncmp(scratch, "CMD=default", 11) == 0) raNoteGameCommand(scratch);   // v244 : contexte vpinball (ne retient PAS le paquet, il suit son chemin normal)
    if (strncmp(scratch, "CMD=theme", 9) == 0 || strncmp(scratch, "CMD=scriptver", 13) == 0 || strncmp(scratch, "CMD=ra_window", 13) == 0 || strncmp(scratch, "CMD=rbw", 7) == 0)
    {
      String tmsg = String(scratch); tmsg.trim();
      Serial.println("[UDP] " + dmdUdp.remoteIP().toString() + " -> " + tmsg);
      mqttLogAdd("udp/cmd", tmsg);
      const int tArgIdx = tmsg.indexOf("ARG=");
      if (applyThemeUdp(extractField(tmsg, "CMD"), (tArgIdx >= 0) ? tmsg.substring(tArgIdx + 4) : String(""))) continue;
    }
    if (strstr(scratch, "ARG=!SHUFFLE") != nullptr)
    {
      memcpy(shuffleBuf, scratch, l);
      shuffleLen = l;
      gotShuffle = true;
    }
    // v7 -- ne retient QUE le premier paquet lu tant que le retard reste
    // petit (<= SKIP_AHEAD_THRESHOLD) -- a partir du paquet suivant, bascule
    // sur le plus recent (retard confirme important, les positions
    // intermediaires sont perimees).
    if (!gotPacket || drained > SKIP_AHEAD_THRESHOLD)
    {
      memcpy(buf, scratch, l);
      len = l;
      gotPacket = true;
    }
  }
  // v171 -- "!SHUFFLE" prioritaire sur le paquet retenu par la regle
  // generique ci-dessus, voir son commentaire de declaration.
  if (gotShuffle)
  {
    memcpy(buf, shuffleBuf, shuffleLen);
    len = shuffleLen;
    gotPacket = true;
  }
  if (!gotPacket) return;
  buf[len] = '\0';
  String msg = String(buf);
  msg.trim();
  Serial.println("[UDP] " + dmdUdp.remoteIP().toString() + " -> " + msg);
  mqttLogAdd("udp/cmd", msg);

  String cmd = extractField(msg, "CMD");
  int argIdx = msg.indexOf("ARG=");
  String arg = (argIdx >= 0) ? msg.substring(argIdx + 4) : "";

  // v257 -- mode natif : etat « en jeu » (CMD=ingame 1 au lancement, 0 a la fin ; system / default = retour a la navigation) -> la derniere image d'ES n'est sauvegardee que pendant la navigation
  if (recalboxNativeMode)
  {
    if (cmd == "ingame") g_nativeInGame = (arg.toInt() != 0);
    else if (cmd == "system" || cmd == "default") g_nativeInGame = false;
  }

  // v219 -- fin de partie vpinball annoncee par la Recalbox (endgame, voir
  // marquee.sh v54) : sortie immediate du mode Pinball, sans attendre le
  // silence de 5 s. Traitee AVANT le filtre ci-dessous (qui ignore tout le
  // reste pendant une table).
  if (cmd == "vpinball_end") { vpinballExitFromRecalbox(); return; }

  // v238/v239 -- « CMD=themeopt » et « CMD=theme » : normalement deja traites a la reception (boucle de vidage ci-dessus) ; filet pour un paquet arrive par un autre chemin.
  if (applyThemeUdp(cmd, arg)) return;

  // v217 -- mode Pinball actif (sans reboot) : le pipeline GIF/playlist est
  // suspendu et l'ecran appartient au flux ZeDMD. Toute commande d'AFFICHAGE
  // de la Recalbox (game/system/default/score/...) est ignoree -- elle
  // dessinerait par-dessus la table. Seules les commandes d'administration
  // restent actives. La resynchronisation se fait a la sortie du mode.
  if (vpinballModeActive && cmd != "reboot" && cmd != "wifi_recovery" &&
      cmd != "show_config" && cmd != "mem_probe")
    return;

  if (mqttCmdMutex == nullptr) return;
  if (xSemaphoreTake(mqttCmdMutex, pdMS_TO_TICKS(10)) != pdTRUE) return;

  // v2 -- extension : meme jeu de commandes que le bloc marquee/cmd de
  // onMqttMessage() (voir son commentaire complet, v148/v150), DELIBEREMENT
  // duplique plutot que factorise -- onMqttMessage() est un chemin
  // eprouve en conditions reelles depuis des mois, ne pas le restructurer
  // pour ce prototype encore non valide en charge. game_info/achievement
  // restent hors scope (deja retires cote MQTT, v104). CMD_STARTCLIP/
  // CMD_RESUMESYS (topic evenement ES brut, pas marquee/cmd) restent hors
  // scope : rien cote RB1 ne publierait ca en UDP, ce topic n'est pas sous
  // notre controle de publication.
  if      (cmd=="stop")    pendingCmd=MqttCommand(MqttCommand::CMD_STOP,"");
  else if (cmd=="default") g_pendingDefault = true;
  else if (cmd=="system")  { lastSysName=arg; g_pendingSystemArg=arg; g_pendingSystem=true; }
  else if (cmd=="game")    { g_pendingGameArg=arg; g_pendingGame=true; g_pendingGameRecvMs=millis(); strncpy(g_lastGameArg, arg.c_str(), sizeof(g_lastGameArg) - 1); g_lastGameArg[sizeof(g_lastGameArg) - 1] = 0; }   // v281 : pour les statistiques
  else if (cmd=="show_config")     pendingCmd=MqttCommand(MqttCommand::CMD_SHOW_CONFIG,"");
  else if (cmd=="wifi_recovery")   pendingCmd=MqttCommand(MqttCommand::CMD_WIFI_RECOVERY,"");
  else if (cmd=="mem_probe")       pendingCmd=MqttCommand(MqttCommand::CMD_MEM_PROBE,"");
  else if (cmd=="reboot")          pendingCmd=MqttCommand(MqttCommand::CMD_REBOOT,"");
  else if (cmd=="brightness")      pendingCmd=MqttCommand(MqttCommand::CMD_BRIGHTNESS,arg);
  else if (cmd=="brightness_up")   pendingCmd=MqttCommand(MqttCommand::CMD_BRIGHTNESS_UP,"");
  else if (cmd=="brightness_down") pendingCmd=MqttCommand(MqttCommand::CMD_BRIGHTNESS_DOWN,"");
  else if (cmd=="score") { if(arg.length()>0) pendingCmd=MqttCommand(MqttCommand::CMD_SCORE,arg); }
  else if (cmd=="ingame") { const bool wasIn = g_recalboxInGame; g_recalboxInGame = (arg=="1"); if (!wasIn && g_recalboxInGame) decoStatsRecordLaunch(); }   // v281 : une partie vient de demarrer
  g_udpPacketsKept++; // v8 -- voir declaration : le paquet retenu par la vidange a bien ete dispatche

  xSemaphoreGive(mqttCmdMutex);
}

// --------------------------------------------------
// v180 -- tache dediee udpListenerTask() (retour utilisateur explicite,
// apres l'audit systematique v179 des 4 boucles bloquantes qui affamaient
// la lecture UDP : "il faudrait un regulateur qui distribue les paquets...
// pour simuler le meme fonctionnement que MQTT ?"). Recree EXACTEMENT le
// role que jouait mqttTask() (lisait le reseau en continu, en tache de
// fond, independamment de ce que faisait loop()) -- mais pour l'UDP,
// beaucoup plus simple/sur : parsePacket() est NON BLOQUANT par
// construction (MSG_DONTWAIT, voir NetworkUdp.cpp) contrairement aux
// connect()/subscribe() MQTT qui pouvaient rester bloques 8-10s (toute
// l'histoire de blocage documentee dans DECISIONS.md concerne CE
// mecanisme bloquant precis, absent ici). Ecrit dans les MEMES slots
// partages (g_pendingGame/g_pendingSystem/pendingCmd) proteges par le MEME
// mutex (mqttCmdMutex) que mqttTask() utilisait deja pendant des mois --
// aucune nouvelle primitive de synchronisation, motif deja eprouve.
// Avantage sur les 4 correctifs ponctuels (v177/v179, CONSERVES tels
// quels, redondance sans risque grace au mutex) : couvre AUSSI tout futur
// site bloquant qu'on n'aurait pas encore trouve, au lieu de continuer a
// les chasser un par un.
// Garde heap IDENTIQUE (UDP_POLL_IN_WAIT_MIN_HEAP, voir sa declaration) --
// retour utilisateur explicite : "vaut mieux un lag qu'un blocage".
// Contrairement a un appel niche dans une boucle de rendu (frein naturel
// par la vitesse de rendu elle-meme), cette tache tourne a SON PROPRE
// rythme fixe (vTaskDelay), independant de la charge de rendu -- sans
// cette garde, elle appellerait handleUdpCommand() (et son malloc(1460)
// interne) SANS le frein naturel qu'offrait le placement dans une boucle
// de rendu, y compris pendant les fenetres de heap bas les plus suspectes
// du gel encore non elucide. Avec la garde, le comportement bascule
// proprement sur le repli existant (les 4 sites v177/v179, eux-memes
// gardes) si le heap est temporairement insuffisant.
// Epinglee sur le MEME coeur que loop() (LoopCore=0, coeur 0) -- meme
// choix final que mqttTask() (voir son xTaskCreatePinnedToCore, dernier
// parametre) : un test de deplacement vers le coeur 1 avait ete fait et
// REFUTE pour mqttTask() (v107, meme signature de blocage observee) --
// mais ce test concernait le blocage TCP bloquant, absent ici ; le coeur 0
// reste neanmoins le choix le plus simple/coherent, la tache elle-meme
// etant tres legere (parsePacket() non bloquant, vTaskDelay cooperatif).
static void udpListenerTask(void *param)
{
  (void)param;
  for (;;)
  {
    if (ESP.getFreeHeap() >= UDP_POLL_IN_WAIT_MIN_HEAP) handleUdpCommand();
    vTaskDelay(pdMS_TO_TICKS(10));
  }
}

// --------------------------------------------------
// v7 (2026-09-14) -- heartbeatTask()/g_heartbeatCounter SUPPRIMES. Cette
// tache (v137) etait un instrument de diagnostic pour la piste MQTT
// subscribe() bloquant ~9-10s -- son SEUL lecteur (hb0..hb3 dans
// mqttTask()) vient d'etre supprime avec le reste de mqttTask() (code mort,
// voir plus bas), la rendant sans utilite : elle continuait de tourner
// (contexte switch toutes les 20ms, 1536 octets de pile) pour incrementer
// un compteur que plus rien ne lit. Historique recuperable via git.
// --------------------------------------------------
// v6 (2026-09-14) -- mqttTask() SUPPRIME (~630 lignes). Code MORT verifie :
// la SEULE creation de cette tache (xTaskCreatePinnedToCore(mqttTask,...),
// voir plus loin dans setup()) est gardee par
// `if(MQTT_ENABLED && wifiEnabled && recalboxIP.length()>0)` et
// MQTT_ENABLED est #define a false depuis v161 (bascule full UDP) --
// cette tache n'est donc JAMAIS instanciee en pratique, ni son
// mqttClient.connect()/subscribe()/loop() jamais executes. Ce constat a ete
// verifie deux fois cette meme soiree suite a une confusion reelle (moi-
// meme, la 1ere fois a tort conclu que ce code etait mort, la 2e fois a
// tort conclu l'inverse en trouvant cet appel sans verifier s'il etait
// atteignable) en plein diagnostic d'un gel inexplique de DMD2 -- code
// invoquable-en-apparence-mais-mort-en-pratique s'est avere une source de
// vraies fausses pistes, pas juste theorique. Toute la logique de dispatch
// de commandes qu'il contenait est de toute facon deja dupliquee et active
// cote UDP dans handleUdpCommand(). Historique complet recuperable via git.
// --------------------------------------------------
#if 0
// --------------------------------------------------
// MQTT task
// --------------------------------------------------
void mqttTask(void *param)
{
  (void)param;
  vTaskDelay(pdMS_TO_TICKS(MQTT_START_DELAY_MS));
  unsigned long lastMqttConnectedMs=millis();
  g_lastMqttUsefulMs=millis(); // v142 -- meme motif que lastMqttConnectedMs ci-dessus : evite un declenchement immediat du filet si le tout 1er connect()/subscribe() met du temps
  // Compteur de cycles consecutifs "WiFi non connecte" (2026-08-05, demande
  // utilisateur) -- pilote l'alerte "No wifi, No Recalbox" (voir
  // showNoWifiRecalboxAlert()). Uniquement le WiFi lui-meme : ne compte PAS
  // les echecs mqttClient.connect() quand le WiFi est OK (ce cas garde son
  // traitement existant, ecran "RecalBox connectee" une fois reellement
  // connecte -- pas d'alerte rouge si le WiFi fonctionne).
  unsigned long wifiDownStreak = 0;
  // Horodatage du dernier affichage de l'alerte "RecalBox non connectee"
  // (2026-08-05, demande utilisateur) -- WiFi OK mais mqttClient.state()==-2
  // (MQTT_CONNECT_FAILED). Base sur le temps ecoule (pas un compteur
  // d'iterations comme wifiDownStreak) car cette branche tourne au rythme
  // de MQTT_RETRY_MS (15s), different du 1s de la boucle WiFi-down.
  unsigned long lastRecalboxDisconnectedAlertMs = 0;
  // Plafond a 3 affichages par episode de coupure (2026-08-05, demande
  // utilisateur : "limiter l'affichage des images d'alerte de connexion
  // recalbox a 3 fois (initial, 60s, 120s)") -- auparavant repete
  // indefiniment toutes les 60s tant que le probleme persistait. Remis a 0
  // des que la connexion revient (memes points que les compteurs
  // ci-dessus), donc une NOUVELLE coupure ulterieure redeclenche bien 3
  // affichages a son tour -- seule la repetition SANS FIN au sein d'une
  // meme coupure prolongee est supprimee.
  int wifiAlertCount = 0;
  int recalboxDisconnectedAlertCount = 0;
  const int MAX_CONNECTION_ALERT_COUNT = 3;
  // Horodatage de la derniere transition WiFi deconnecte->connecte
  // (2026-08-09, mitigation deadlock mqttTask/LWIP -- voir changelog v58).
  // MISE A JOUR (2026-08-10, v68) : WiFi.setAutoReconnect() est desormais
  // FALSE (setupWiFiFromConfig()) -- la source de collision visee
  // initialement ici (sa tache interne au driver, opaque, independante de
  // mqttTask) n'existe plus. Ce delai reste utile pour la source de
  // reconnexion restante, maintainWiFi() (application-level, appelee
  // depuis loop()) : juste apres son WiFi.begin() qui reussit, la pile
  // socket peut encore etre en cours de stabilisation au moment ou
  // mqttTask tente mqttClient.connect(), meme risque de collision sur les
  // verrous LWIP internes. N'elimine pas la cause (verrou bas niveau, hors
  // de portee du code applicatif) mais reduit la fenetre de collision la
  // plus evidente.
  unsigned long wifiConnectedSinceMs = 0;
  bool wasWifiConnected = false;
  const unsigned long MQTT_WIFI_SETTLE_MS = 1500UL;
  // v104 -- BUG REEL confirme sur materiel EN DIRECT : la deconnexion forcee
  // (v94/v98, sur trop d'echecs subscribe()) n'avait AUCUN recul -- observe :
  // TCP se reconnecte vite (broker local, ~14ms, connexion reellement
  // saine a ce niveau), mais les subscribe() echouent A NOUVEAU sur cette
  // connexion fraiche ~19s plus tard, re-declenchant une nouvelle
  // deconnexion forcee -- boucle infinie toutes les ~39s, jamais d'etat
  // stable ou les souscriptions tiennent. Symptome utilisateur : "connected"
  // visible dans le serial en boucle, mais AUCUNE reaction reelle du DMD
  // (jamais reellement abonne a rien). Fix : compteur d'echecs consecutifs,
  // recul progressif avant de retenter apres plusieurs cycles d'affilee --
  // laisse au reseau/broker le temps de se stabiliser au lieu de marteler
  // en boucle serree.
  int consecutiveSubscribeFailCycles = 0;
  const unsigned long SUBSCRIBE_BACKOFF_STEP_MS = 5000UL;
  const unsigned long SUBSCRIBE_BACKOFF_MAX_MS = 60000UL;
  // v151 -- compteur jumeau pour le chemin connect() lui-meme en echec
  // (rc=-2/-4, AVANT meme d'atteindre subscribe -- consecutiveSubscribeFailCycles
  // ne peut structurellement rien pour ce cas, jamais atteint, meme
  // constat que celui qui avait motive v133/v134 en 2026-08-24). Discussion
  // explicite avec l'utilisateur (2026-09-03) sur le bon seuil : ni le 1er
  // echec (perdrait la capacite a distinguer un hoquet auto-resolu d'un
  // vrai episode soutenu -- la grande majorite des rc=-4 de cette nuit se
  // resolvent seuls des la tentative suivante), ni un seuil aussi haut que
  // WIFI_RESET_ESCALATION_CYCLES (chemin different, coute plus cher) --
  // seuil modere retenu, cf. SOCKET_RECREATE_ESCALATION_CYCLES plus bas.
  int consecutiveConnectFailCycles = 0;

  for(;;)
  {
    if(!wifiEnabled||recalboxIP.length()==0){vTaskDelay(pdMS_TO_TICKS(2000));continue;}
    if(WiFi.status()!=WL_CONNECTED){
      wasWifiConnected = false;
      wifiDownStreak++;
      // Cette branche boucle a ~1/s (vTaskDelay 1000ms ci-dessous) : la
      // 1ere fois (~1s apres la coupure) puis toutes les ~60 iterations
      // (~60s) tant que ca persiste. Pas de dessin direct depuis cette
      // tache de fond (voir showNoWifiRecalboxAlert(), appelee depuis
      // loop() uniquement) -- juste une demande best-effort.
      if (!g_sdOpInProgress && wifiAlertCount < MAX_CONNECTION_ALERT_COUNT
          && (wifiDownStreak==1 || wifiDownStreak % 60 == 0)) {
        g_noWifiRecalboxPending = true;
        wifiAlertCount++;
      }
      vTaskDelay(pdMS_TO_TICKS(1000));continue;
    }
    wifiDownStreak = 0;
    wifiAlertCount = 0;
    if (!wasWifiConnected) {
      wasWifiConnected = true;
      wifiConnectedSinceMs = millis();
    }

    // En mode config web : ne pas tenter de connexion MQTT (garde les sockets libres pour HTTP)
    // Idem pendant une generation de playlist (2026-07-29, test en cours) :
    // playlistGenTask() tourne sur le meme coeur que cette tache -- une
    // tentative de (re)connexion MQTT ici (allocations pour le TCP/DNS)
    // pourrait etre le facteur qui fait basculer le heap sous ce dont
    // openNextFile() a besoin au mauvais moment, cause suspectee du crash
    // reel observe sur ce meme materiel. Ne saute que la TENTATIVE de
    // connexion -- .loop() reste actif si deja connecte, donc une commande
    // (ex. reboot) recue avant le debut du scan continue d'etre traitee.
    // (2026-08-10, v65 suite) : v65 a deja retire ce cout de
    // gifPlayFrameCompat()/openNextGif() (chemin le plus chaud) sans
    // resoudre le probleme -- ce check-ci tournait pourtant SANS AUCUNE
    // CONDITION, a CHAQUE iteration de mqttTask (~50 fois/seconde en
    // regime normal), meme quand playlistGenTask() n'a jamais tourne.
    // Contrairement au cas precedent, c'est mqttTask() qui prend son
    // propre semaphore juste avant ses operations socket/LWIP -- candidat
    // plus direct. Meme fix : lecture non protegee de g_plGenStatus.active
    // en pre-check rapide, plGenStatusMutex seulement pris si necessaire.
    bool plGenActiveNow = g_plGenStatus.active;
    if(g_sdOpInProgress || plGenActiveNow) { if(mqttClient.connected()) mqttClient.loop(); vTaskDelay(pdMS_TO_TICKS(1000)); continue; }

    if(!mqttClient.connected())
    {
      // Delai de stabilisation post-reconnexion WiFi -- voir commentaire
      // pres de MQTT_WIFI_SETTLE_MS plus haut.
      if (millis() - wifiConnectedSinceMs < MQTT_WIFI_SETTLE_MS) {
        vTaskDelay(pdMS_TO_TICKS(200));
        continue;
      }
      // v92 -- instrumentation heap sur chaque tentative connect()/echec, pour
      // verifier l'hypothese utilisateur (observee empiriquement plusieurs
      // fois : la reconnexion n'aboutit qu'apres un retour hors-jeu/playlist)
      // d'une contention sur le heap PARTAGE entre loop() (overlay/raw565pack
      // en jeu, heap maintenu bas) et mqttTask() (connect() a peut-etre besoin
      // d'assez de heap libre pour ses buffers TCP/MQTT). A RETIRER une fois
      // l'hypothese confirmee ou infirmee par des mesures reelles.
      // v135 -- RSSI/canal ajoutes (voir commentaire complet pres de
      // WiFi.onEvent() dans connectWiFi()) -- correle l'etat radio EXACT au
      // moment de chaque tentative, jamais capture jusqu'ici.
      // v143 -- attempt= (g_totalConnectAttempts, voir sa declaration) +
      // minFreeHeap= (ESP.getMinFreeHeap(), plancher historique jamais
      // remis a zero -- complete free/maxalloc, deja suivis mais qui ne
      // disent rien du pire cas atteint au fil de la session).
      g_totalConnectAttempts++;
      Serial.println("[MQTT] connecting to "+recalboxIP+" (free="+String(ESP.getFreeHeap())
                     +" maxalloc="+String(ESP.getMaxAllocHeap())
                     +" minFreeHeap="+String(ESP.getMinFreeHeap())
                     +" rssi="+String(WiFi.RSSI())+" ch="+String(WiFi.channel())
                     +" attempt="+String(g_totalConnectAttempts)+")");
      if(mqttClient.connect(MQTT_CLIENT))
      {
        // v135 -- rssi ajoute ici aussi : reference "etat radio au moment
        // d'un succes" a comparer avec les echecs (voir les 2 autres sites).
        Serial.println("[MQTT] connected (rssi="+String(WiFi.RSSI())+")");
        lastMqttConnectedMs=millis();
        lastRecalboxDisconnectedAlertMs=0; // reautorise l'alerte immediate en cas de future deconnexion
        recalboxDisconnectedAlertCount=0;
        // v146 -- RECHERCHE DE CAUSE RACINE (pas juste une consequence de
        // plus a retarder, retour utilisateur explicite : "on regle des
        // consequences, pas la cause"). TCP_NODELAY n'etait active NULLE
        // PART dans tout ce fichier -- l'algorithme de Nagle est donc actif
        // par defaut sur ce socket. Nos paquets SUBSCRIBE (23-30 octets)
        // sont bien plus petits que le MSS -- avec Nagle actif, un nouveau
        // petit segment reste RETENU dans le buffer d'envoi local tant que
        // le segment precedent n'est pas accuse, au lieu d'etre transmis
        // immediatement. Le broker accuse quasiment toujours instantanement
        // (confirme au paquet), donc Nagle seul n'explique pas un blocage
        // multi-secondes DANS LA MAJORITE des cas -- MAIS on a aussi
        // confirme au moins 2 cycles ou l'ACK du CONNACK lui-meme arrivait
        // assez tard pour declencher une retransmission broker (v139/ce
        // soir) : si un accuse est retenu/retarde pour une autre raison
        // (etat lwIP/driver WiFi transitoire, cause encore inconnue), Nagle
        // empile alors les tentatives suivantes (mqttSubscribeFast() retente
        // 2 fois par topic) dans ce MEME buffer jamais vide -- jusqu'a ce
        // qu'il soit reellement plein, ce qui correspond exactement au
        // errno=EAGAIN observe (buffer plein, pas juste "en attente").
        // Desactiver Nagle ne resout probablement pas la cause profonde
        // (pourquoi un accuse peut etre retarde en premier lieu) mais
        // retire un facteur d'AMPLIFICATION reel et bien identifie -- sans
        // aucun risque (TCP_NODELAY est le reglage standard recommande pour
        // les protocoles a petits paquets frequents comme MQTT, la plupart
        // des clients MQTT serieux l'activent par defaut). Applique une
        // seule fois par connexion (fd change a chaque reconnexion).
        {
          int fd = wifiClientMqtt.fd();
          if (fd >= 0)
          {
            int one = 1;
            int rc = setsockopt(fd, IPPROTO_TCP, TCP_NODELAY, &one, sizeof(one));
            Serial.println("[MQTT] TCP_NODELAY set rc=" + String(rc) + " errno=" + String(errno) + " fd=" + String(fd));
            // v146 suite -- meme soir, chiffre trouve directement dans le
            // sdkconfig precompile du core (esp32-libs/3.3.11/sdkconfig,
            // pas une supposition) : CONFIG_LWIP_TCP_SND_BUF_DEFAULT=5744
            // (TCP_MSS=1436) -- le nombre de segments simultanement non-
            // accuses autorises decoule de ce ratio (formule lwIP standard
            // ~4*SND_BUF/MSS, ~16 ici) et non des octets bruts (nos ~12
            // topics a 23-30 octets ne remplissent jamais les 5744 octets
            // en volume, mais peuvent saturer ce compteur de SEGMENTS si
            // les accuses trainent). TCP_SNDBUF est une extension NON
            // standard d'ESP-IDF qui permet d'augmenter ce plafond PAR
            // SOCKET (pas de reallocation immediate de toute la taille --
            // lwIP alloue les pbuf au fil de l'eau, ce reglage releve
            // juste le plafond) -- valeur modeste choisie (16 Ko, pas les
            // 28+ Ko parfois cites en ligne) vu notre budget heap deja
            // serre cette session (maxalloc ~4.6 Ko en continu). Objectif
            // : voir si la meme boucle de blocage recidive malgre une
            // marge nettement plus large avant saturation.
            // v147 suite -- 1er essai (IPPROTO_TCP/TCP_SND_BUF) compile
            // mais ECHOUE A L'EXECUTION (rc=-1 errno=109 ENOPROTOOPT --
            // macro definie mais non geree par cette implementation
            // setsockopt() de lwIP/ESP-IDF, confirme en serial reel).
            // Bascule sur l'option POSIX standard (SOL_SOCKET/SO_SNDBUF),
            // plus generalement supportee par lwIP que l'extension
            // specifique tentee en 1er.
            int sndbufSize = 16384;
            int rcSndbuf = setsockopt(fd, SOL_SOCKET, SO_SNDBUF, &sndbufSize, sizeof(sndbufSize));
            Serial.println("[MQTT] SO_SNDBUF set rc=" + String(rcSndbuf) + " errno=" + String(errno) + " target=" + String(sndbufSize));
          }
        }
        // v145 -- delai de stabilisation COURT avant le tout 1er subscribe()
        // (capture tcpdump reelle, session du 02/09 soir) : preuve paquet
        // directe que le SUBSCRIBE qui suit immediatement le CONNACK ne
        // quitte parfois jamais le DMD (0 octet sur le cable pendant
        // plusieurs secondes, alors que le CONNECT/CONNACK venait de
        // s'echanger sans probleme sur la MEME connexion quelques centaines
        // de ms plus tot) -- correle avec un CONNACK dont l'ACK client
        // arrive assez tard pour declencher une retransmission broker (2/2
        // cycles observes avec retransmission ont aussi echoue au 1er
        // subscribe). Hypothese : un etat transitoire cote lwIP/driver WiFi
        // juste apres le CONNACK (traitement RX qui prive temporairement le
        // chemin TX de ressource) plutot qu'un vrai probleme reseau externe
        // (broker/Freebox tous deux ecartes avec preuve directe le meme
        // soir). PAS un WiFi.disconnect()/begin() (deja tente et reverte,
        // voir v134) -- juste laisser passer une courte fenetre avant de
        // solliciter le TX. Ne casse rien au niveau protocole (contrairement
        // a fermer/rouvrir le socket, qui casserait la session MQTT en
        // cours). Valeur choisie a l'estime (~211ms observes pour le RTO de
        // retransmission broker mesure la meme session) -- PAS ENCORE
        // VALIDE sur l'episode reel au moment de cet ecrit, a confirmer via
        // tcpdump si le symptome persiste malgre ce delai.
        vTaskDelay(pdMS_TO_TICKS(150));
        // v89 (2026-08-17) -- BUG REEL confirme sur materiel : le DMD
        // restait "[MQTT] connected" mais ne recevait plus AUCUN message
        // publie par la RB (confirme cote RB : marquee.sh publiait bien),
        // observe apres une reconnexion elle-meme precedee de plusieurs
        // echecs (rc=-2/rc=-4) -- le reseau etait donc probablement encore
        // instable au moment exact de cette rafale de 15 subscribe()
        // consecutifs, SANS AUCUNE verification du resultat ni delai entre
        // eux. subscribe() peut echouer silencieusement (retour bool
        // jamais teste jusqu'ici) si l'ecriture socket echoue -- aucun
        // moyen de le savoir depuis les logs. Fix : verifie chaque
        // subscribe(), reessaie une fois apres un court delai en cas
        // d'echec, logue tout echec definitif (visibilite minimale, pas
        // de garantie absolue si le reseau reste degrade en continu, mais
        // couvre le cas d'une instabilite passagere juste apres connect()).
        int subscribeFailCount = 0;
        // v128 -- DIAGNOSTIC temporaire (retour utilisateur : cycle de
        // deconnexion tres regulier ~38.8s observe plusieurs fois, avant ET
        // apres le fix delay(1) -- donc pas lie au rendu comme suppose. Le
        // commentaire v98 ci-dessous chiffre deja "chacun ~20s (2x le socket
        // timeout 10s)" pour un topic en echec complet (1er essai + retry) --
        // 38.8s ~ 2 topics au plafond -- mais jamais mesure directement.
        // Timestamp avant/apres CHAQUE tentative pour voir EXACTEMENT ou
        // passe le temps, plutot que de continuer a deviner par arithmetique.
        // v129 suite -- DIAGNOSTIC : mesure sur materiel montre les 2
        // premiers subscribe() apres connect() bloquant chacun ~9-10s SUR
        // CHAQUE tentative (essai1 ET essai2), le 3e echouant instantanement
        // (4ms/0ms) -- signature d'une ecriture qui attend un accuse jamais
        // recu sur un socket deja mort, PAS une lenteur broker qui repond
        // tard. Ajoute ici : etat mqttClient.connected() juste AVANT chaque
        // tentative, pour voir si la connexion est deja tombee cote client
        // avant meme d'essayer d'ecrire (confirmerait/infirmerait un socket
        // deja rompu au moment du 1er subscribe(), pas seulement au 3e).
        auto subscribeChecked = [&subscribeFailCount](const char *topic) {
          bool preConnected = mqttClient.connected();
          // v136 -- sonde independante du cache d'etat PubSubClient (voir
          // entete changelog) : socket brut + etat radio au tout premier
          // point de controle, avant la moindre tentative d'ecriture.
          bool preRawSocket = wifiClientMqtt.connected();
          wl_status_t preWifiStatus = WiFi.status();
          int32_t preRssi = WiFi.RSSI();
          // v137 -- heartbeat CPU0 (voir commentaire pres de sa declaration) :
          // echantillonne avant/apres chaque tentative, log en tick attendus
          // vs reels pour reperer une famine de tache sans faire le calcul a
          // la main a chaque fois (20ms/tick).
          uint32_t hb0 = g_heartbeatCounter;
          unsigned long t0 = millis();
          // v139 -- mqttSubscribeFast() remplace mqttClient.subscribe()
          // (voir son commentaire complet + changelog v139) : meme paquet
          // MQTT envoye, mais budget d'attente 900ms max (3x300ms) au lieu
          // de jusqu'a 10s via la boucle select() interne du coeur ESP32.
          bool ok1 = mqttSubscribeFast(wifiClientMqtt, topic, 0, 300, 3);
          unsigned long t1 = millis();
          uint32_t hb1 = g_heartbeatCounter;
          if (ok1)
          {
            Serial.println("[SUBDIAG] " + String(topic) + " OK 1er essai (" + String(t1 - t0) + "ms) preConnected=" + String(preConnected)
                           + " hb=" + String(hb1 - hb0) + "/" + String((t1 - t0) / 20));
            // v145 suite -- meme motif que le delai avant le 1er subscribe
            // (voir son commentaire complet plus haut) : capture tcpdump a
            // montre que le blocage TX peut aussi survenir APRES plusieurs
            // subscribe() reussis d'affilee (6e topic bloque alors que les
            // 5 precedents venaient de partir sans probleme) -- pas
            // strictement limite au tout premier envoi post-CONNACK. Meme
            // delai court entre chaque subscribe reussi, pour la meme
            // raison (laisser souffler le TX plutot que l'enchainer sans
            // pause).
            vTaskDelay(pdMS_TO_TICKS(30));
            return;
          }
          // v136 -- meme sonde juste apres l'echec du 1er essai (bloquant
          // ~9-10s d'apres v129/v130) : la connexion a-t-elle deja bascule
          // pendant CETTE tentative precise, avant meme le delay(50)/retry ?
          bool postRawSocket1 = wifiClientMqtt.connected();
          wl_status_t postWifiStatus1 = WiFi.status();
          delay(50);
          bool preConnected2 = mqttClient.connected();
          uint32_t hb2 = g_heartbeatCounter;
          unsigned long t2 = millis();
          bool ok2 = mqttSubscribeFast(wifiClientMqtt, topic, 0, 300, 3); // v139, voir 1er essai
          unsigned long t3 = millis();
          uint32_t hb3 = g_heartbeatCounter;
          if (ok2)
          {
            Serial.println("[SUBDIAG] " + String(topic) + " OK retry (essai1=" + String(t1 - t0) + "ms, essai2=" + String(t3 - t2) + "ms) preConnected=" + String(preConnected) + "/" + String(preConnected2)
                           + " hb=" + String(hb1 - hb0) + "/" + String((t1 - t0) / 20) + "," + String(hb3 - hb2) + "/" + String((t3 - t2) / 20));
            vTaskDelay(pdMS_TO_TICKS(30)); // v145 suite -- voir commentaire complet au 1er site (OK 1er essai)
            return;
          }
          // v137 -- hb=<reel1>/<attendu1>,<reel2>/<attendu2> : si <reel> est
          // proche de <attendu> pendant les 2 blocages -> CPU0 tournait
          // normalement, vrai blocage bas niveau (a). Si <reel> s'effondre
          // (proche de 0) alors que <attendu> est ~450-500 (9-10s/20ms) ->
          // CPU0 affame par autre chose au meme moment (b), piste a rediriger
          // vers le rendu/SD plutot que MQTT/lwIP.
          Serial.println("[MQTT] subscribe ECHEC (apres 1 retry) -> " + String(topic)
                         + " [SUBDIAG essai1=" + String(t1 - t0) + "ms essai2=" + String(t3 - t2)
                         + "ms preConnected=" + String(preConnected) + "/" + String(preConnected2)
                         + " postConnected=" + String(mqttClient.connected())
                         + " hb=" + String(hb1 - hb0) + "/" + String((t1 - t0) / 20) + "," + String(hb3 - hb2) + "/" + String((t3 - t2) / 20)
                         // v136 -- socket brut (avant essai1 / apres essai1 / final), etat
                         // radio (avant essai1 / final), RSSI (avant essai1 / final), heap
                         // libre au moment de l'echec definitif.
                         + " rawSocket=" + String(preRawSocket) + "/" + String(postRawSocket1) + "/" + String(wifiClientMqtt.connected())
                         + " wifiStatus=" + String((int)preWifiStatus) + "/" + String((int)postWifiStatus1) + "/" + String((int)WiFi.status())
                         + " rssi=" + String(preRssi) + "/" + String(WiFi.RSSI())
                         + " heap=" + String(ESP.getFreeHeap()) + "]");
          subscribeFailCount++;
        };
        // v98 -- BUG REEL confirme sur materiel : le check du seuil (voir
        // SUBSCRIBE_FAIL_THRESHOLD plus bas) ne s'executait qu'APRES cette
        // sequence de 15 appels sequentiels -- observe : 8 echecs sur 15,
        // chacun ~20s (2x le socket timeout 10s), soit ~2min40 avant meme que
        // la deconnexion forcee (v94) puisse se declencher -- perd une bonne
        // partie du gain de reactivite vise par ce fix. Passe en boucle avec
        // sortie anticipee des que le seuil est atteint, au lieu d'attendre
        // les 15 tentatives.
        const int SUBSCRIBE_FAIL_THRESHOLD = 3;
        // v148 -- 12 topics fusionnes en 1 seul (marquee/cmd), voir le
        // commentaire complet pres du dispatch dans onMqttMessage().
        // v150 -- BUG REEL trouve par revue de code avant passage sur master
        // (jamais reproduit en direct, trouve par lecture) : game/system/
        // default/ingame partageaient TOUS le meme topic retenu marquee/cmd
        // depuis v148 -- le retain MQTT est PAR TOPIC (le broker ne garde
        // qu'UN SEUL message retenu par topic), donc 2 send_mqtt_retain()
        // consecutifs (ex. rungame : "game" puis "ingame", marquee.sh lignes
        // ~1602-1603) ecrasaient silencieusement le retain l'un de l'autre
        // AU NIVEAU DU BROKER -- pas juste cote firmware. Un DMD qui se
        // reconnecte apres une telle sequence ne recevait plus que le DERNIER
        // etat retenu, jamais les autres, defaisant silencieusement le fix
        // de resynchronisation v123/marquee.sh v17 (2026-08-23). Fix : ces 4
        // etats "collants" (game/system/default/ingame) recuperent chacun
        // leur propre topic retenu dedie -- tout le reste (score/achievement/
        // stop/show_config/wifi_recovery/reboot/brightness*) reste sur le
        // topic unique marquee/cmd (jamais retenu pour ces commandes-la, donc
        // aucune collision possible entre elles). Meme format de payload
        // (CMD=<nom> ARG=<valeur>), seul le topic change -- voir dispatch
        // dans onMqttMessage() pour la meme extraction appliquee aux 5
        // topics. 1(cmd)+4(etats)+1(evenement ES brut) = 6 topics au total,
        // toujours 54% de moins que les 12+1 d'origine.
        const char *subscribeTopics[] = {
          "marquee/cmd",
          "marquee/cmd/game",
          "marquee/cmd/system",
          "marquee/cmd/default",
          "marquee/cmd/ingame"
        };
        const int nSubscribeTopics = sizeof(subscribeTopics) / sizeof(subscribeTopics[0]);
        for (int si = 0; si < nSubscribeTopics && subscribeFailCount < SUBSCRIBE_FAIL_THRESHOLD; si++)
          subscribeChecked(subscribeTopics[si]);
        if (subscribeFailCount < SUBSCRIBE_FAIL_THRESHOLD)
          subscribeChecked(mqttEventTopic.c_str());

        // v94 -- BUG REEL confirme sur materiel : le fix v89 (subscribeChecked,
        // log+retry par topic) suffisait pour un echec ISOLE/transitoire, mais
        // ne gerait pas le cas observe en direct ici -- les 15 subscribe()
        // ont TOUS echoue (meme apres retry), ~20s d'ecart chacun (2x le
        // socket timeout 10s), TCP accepte + CONNACK recu mais plus AUCUNE
        // reponse ensuite -- connexion "zombie" (mqttClient.connected() reste
        // true, mais sourde). Avant ce fix, le code continuait quand meme :
        // publish("marquee/status/ip") sur un socket mort, et surtout
        // CMD_WAITING_MQTT poste -> ecran "RecalBox connectee" affiche et
        // fige plusieurs minutes (observe : "affichage fallback + rb
        // connectee en fixe" pendant ~5min30 -- PAS indefiniment : le
        // keepalive interne de PubSubClient finit par detecter la connexion
        // morte tout seul et redeclenche une vraie reconnexion, observe sur
        // materiel SANS ce fix). Fix : plutot que d'attendre ce keepalive
        // (~5-6 minutes de sortie de service ici), si un nombre significatif
        // de subscribe() ont echoue (seuil arbitraire mais large marge --
        // 1-2 echecs isoles
        // restent tolerables sans reagir, cf. v89), la connexion est
        // consideree morte : deconnexion FORCEE (mqttClient.disconnect()),
        // pas de publish ip ni de CMD_WAITING_MQTT sur ce socket -- le
        // prochain tour de boucle de mqttTask() (if(!mqttClient.connected()))
        // retentera une VRAIE reconnexion (nouveau socket TCP). Seuil declare
        // plus haut (v98, avec la boucle a sortie anticipee).
        if (subscribeFailCount >= SUBSCRIBE_FAIL_THRESHOLD)
        {
          consecutiveSubscribeFailCycles++;
          // v104 -- recul progressif : sans ca, un connect() rapide (broker
          // local) enchaine immediatement sur une nouvelle rafale de
          // subscribe() qui peut echouer pour la MEME raison sous-jacente
          // (probablement le meme reseau instable que le rc=-4/-2 deja
          // documente), redeclenchant cette meme deconnexion forcee en
          // boucle serree (~39s observes) sans jamais laisser le temps au
          // reseau/broker de se stabiliser.
          unsigned long backoffMs = min((unsigned long)consecutiveSubscribeFailCycles * SUBSCRIBE_BACKOFF_STEP_MS, SUBSCRIBE_BACKOFF_MAX_MS);
          Serial.println("[MQTT] " + String(subscribeFailCount)
                         + " subscribe() en echec (sortie anticipee, v98) -- connexion consideree morte, deconnexion forcee"
                         + " (cycle consecutif #" + String(consecutiveSubscribeFailCycles)
                         + ", recul " + String(backoffMs) + "ms avant nouvelle tentative)");
          mqttClient.disconnect();
          // v134 -- v132 (force WiFi.disconnect()/begin() depuis mqttTask()
          // apres plusieurs cycles subscribe-fail) REVERTE (retour
          // utilisateur : "on a plein de wifi reconnect mais ca ne
          // fonctionne pas" -- observe en direct : APRES le declenchement de
          // ce fix, le WiFi lui-meme s'est mis a decrocher reellement en
          // boucle serree, "[WIFI] reconnect" toutes les ~5s, alertes "No
          // wifi" qui reviennent -- situation NETTEMENT PIRE qu'avant).
          // Cause tres probable : WiFi.disconnect()/begin() appeles ICI
          // (tache mqttTask(), coeur 0) en concurrence avec maintainWiFi()
          // (tache loop(), coeur 1, son propre cycle WiFi.disconnect()/
          // begin() independant) -- ces appels ne sont pas documentes
          // thread-safe pour un usage concurrent depuis 2 taches sans
          // synchronisation, une collision peut corrompre l'etat interne du
          // driver bien plus qu'un reset MQTT seul. Retire entierement --
          // seul mqttClient.disconnect() (deja existant, niveau MQTT/socket
          // uniquement, pas de risque de concurrence WiFi) subsiste ici.
          //
          // v144 -- ESCALADE REINTRODUITE, cette fois SYNCHRONISEE
          // (wifiResetMutex, voir sa declaration) au lieu d'etre retiree.
          // Motif : au plafond de recul (60s), rejouer indefiniment le
          // meme mqttClient.disconnect() ne resout rien si la cause est
          // plus profonde que le seul niveau MQTT (pile socket/WiFi) --
          // observe en direct (retour utilisateur, session du 02/09) :
          // cycle connect(14s)/disconnect/recul(60s) reproduit a
          // l'identique pendant 10+ min sans jamais se resoudre tout
          // seul. Seuil choisi expres AU-DELA du plafond (12 cycles pour
          // l'atteindre + 3 de plus dessus) : laisse largement le temps
          // au recul MQTT seul de suffire dans le cas courant
          // (probleme transitoire), ne declenche l'action plus lourde
          // que si ca persiste vraiment. Prend le mutex avec un timeout
          // court (500ms) -- si maintainWiFi() le tient deja, on
          // abandonne cette tentative SANS bloquer mqttTask(), le seuil
          // restant depasse, on retentera au prochain cycle (~60s plus
          // tard) plutot que d'attendre indefiniment un verrou tenu par
          // l'autre tache.
          // v155 -- REACTIVEE apres correctif du vrai coupable identifie
          // (2026-09-04) : premier declenchement reel en conditions
          // reelles ce soir-la (13:33:16) avait ete suivi d'une boucle
          // serree WiFi.disconnect()/reconnect (raison=8, auto-initiee
          // cote DMD) pendant 3min39 avant retablissement seul --
          // reproduisant le symptome ayant fait retirer v132/v133 en
          // v134, malgre le mutex (v144) cense fermer cette fenetre.
          // Analyse ("creuse un peu autour du mutex") : le mutex
          // empechait bien la collision entre les 2 call sites, mais la
          // boucle observee n'en etait pas une -- raison=8 confirme que
          // c'est maintainWiFi() SEULE qui se redeclenchait toutes les
          // 5s (son cooldown fixe d'alors), trop vite pour laisser une
          // tentative WiFi.begin() precedente vraiment aboutir en
          // conditions degradees, interrompant chaque tentative avant
          // qu'elle ait pu reussir. Corrige : cooldown de maintainWiFi()
          // rendu progressif (voir consecutiveWifiReconnectCycles, sa
          // declaration, et le corps de maintainWiFi()). Cette escalade
          // synchronise maintenant aussi lastWifiReconnectAttempt juste
          // apres son propre WiFi.begin() : evite que maintainWiFi()
          // retente immediatement par-dessus des le prochain loop().
          const bool WIFI_RESET_ESCALATION_ENABLED = true;
          const int WIFI_RESET_ESCALATION_CYCLES = 15;
          if (WIFI_RESET_ESCALATION_ENABLED && consecutiveSubscribeFailCycles >= WIFI_RESET_ESCALATION_CYCLES)
          {
            if (wifiResetMutex!=nullptr && xSemaphoreTake(wifiResetMutex,pdMS_TO_TICKS(500))==pdTRUE)
            {
              Serial.println("[MQTT] escalade : " + String(consecutiveSubscribeFailCycles)
                             + " cycles consecutifs au plafond de recul -- reset WiFi complet (WiFi.disconnect()/begin())");
              delay(1500); WiFi.disconnect(); delay(50);
              applyStaticIP();
              WiFi.begin(wifiSSID.c_str(),wifiPassword.c_str());
              WiFi.setSleep(false);
              lastWifiReconnectAttempt = millis(); // v155 -- laisse cette tentative respirer avant que maintainWiFi() n'en retente une autre par-dessus
              xSemaphoreGive(wifiResetMutex);
              consecutiveSubscribeFailCycles = 0; // repart de zero apres l'action forte
            }
            else
            {
              Serial.println("[MQTT] escalade WiFi voulue (" + String(consecutiveSubscribeFailCycles)
                             + " cycles) mais mutex indisponible (maintainWiFi() l'utilise) -- retente au prochain cycle");
            }
          }
          vTaskDelay(pdMS_TO_TICKS(backoffMs));
        }
        else
        {
        consecutiveSubscribeFailCycles = 0; // v104 -- connexion saine (souscriptions OK), recul reinitialise
        g_lastMqttUsefulMs=millis(); // v142 -- souscriptions reellement abouties, voir declaration de g_lastMqttUsefulMs
        // Retenu (retain=true) : un abonne (script Recalbox) qui se connecte
        // plus tard recoit immediatement la derniere IP publiee, sans avoir
        // besoin d'etre a l'ecoute au moment exact de cette connexion.
        mqttClient.publish("marquee/status/ip", WiFi.localIP().toString().c_str(), true);
        broadcastFeatureStatus(); // v110 -- voir sa declaration
        if(mqttCmdMutex!=nullptr&&xSemaphoreTake(mqttCmdMutex,pdMS_TO_TICKS(100))==pdTRUE)
        {
          // Connexion MQTT tout juste effective : affiche l'image de
          // secours statique (pas la playlist en rotation) en attendant le
          // premier vrai message system/game de la Recalbox -- demande
          // utilisateur. Volontairement SANS le garde currentMode!=MODE_PLAYLIST
          // (contrairement a CMD_DEFAULT) : MQTT_START_DELAY_MS (12s) laisse
          // largement le temps a la playlist de demarrer AVANT que MQTT ne
          // se connecte -- currentMode==MODE_PLAYLIST est donc le cas normal
          // ici, pas une exception. Bug confirme sur test reel (log serie) :
          // avec ce garde, CMD_WAITING_MQTT (et g_mqttWaitingUntilMs) n'etait
          // JAMAIS pose, donc la fenetre de grace ne s'appliquait jamais et
          // "lastplayed" (retenu) passait directement sans filtrage.
          if(!g_sdOpInProgress)
          {
            pendingCmd=MqttCommand(MqttCommand::CMD_WAITING_MQTT,"");
          }
          xSemaphoreGive(mqttCmdMutex);
        }
        }
      }
      else
      {
        // v135 -- RSSI/canal + statut WiFi ajoutes ici aussi (voir
        // commentaire complet pres de WiFi.onEvent() dans connectWiFi()).
        Serial.println("[MQTT] failed rc="+String(mqttClient.state())+" (free="+String(ESP.getFreeHeap())
                       +" maxalloc="+String(ESP.getMaxAllocHeap())
                       +" minFreeHeap="+String(ESP.getMinFreeHeap())
                       +" rssi="+String(WiFi.RSSI())+" ch="+String(WiFi.channel())
                       +" wifiStatus="+String(WiFi.status())
                       +" attempt="+String(g_totalConnectAttempts)+")");
        unsigned long now=millis();
        // v134 -- v133 (force WiFi.disconnect()/begin() ici apres 90s de
        // connect() en echec soutenu) REVERTE, MEME RAISON que le retrait
        // du bloc jumeau v132 plus haut (voir son commentaire complet) :
        // suspecte de collision avec maintainWiFi() (tache loop(), coeur 1)
        // sur WiFi.disconnect()/begin() non synchronise entre 2 taches --
        // observe en direct : situation reseau nettement PIRE juste apres
        // le declenchement de ce fix (WiFi decrochant reellement en boucle
        // serree, alors qu'avant ce n'etait qu'un probleme MQTT/emission
        // avec WiFi.status() toujours a WL_CONNECTED). connectFailStreakSinceMs
        // reste declare (inoffensif, plus utilise) -- a retirer completement
        // dans un futur nettoyage si cette piste n'est pas reprise.
        // Alerte "RecalBox non connectee" (2026-08-05, demande utilisateur)
        // -- uniquement rc==-2 (MQTT_CONNECT_FAILED, echec de connexion TCP
        // au broker) : WiFi deja confirme OK a ce point (garde plus haut
        // dans la boucle), donc ce n'est PAS un probleme WiFi (pas
        // d'alerte "No wifi, No Recalbox" ici, voir wifiDownStreak). 1ere
        // fois, puis toutes les 60s tant que ca persiste.
        if (mqttClient.state() == -2 && !g_sdOpInProgress
            && recalboxDisconnectedAlertCount < MAX_CONNECTION_ALERT_COUNT
            && (lastRecalboxDisconnectedAlertMs == 0 || (now - lastRecalboxDisconnectedAlertMs) >= 60000UL)) {
          g_recalboxDisconnectedPending = true;
          lastRecalboxDisconnectedAlertMs = now;
          recalboxDisconnectedAlertCount++;
        }
        // v142 -- verifie desormais g_lastMqttUsefulMs (derniere activite
        // MQTT reellement UTILE : subscribe() abouti ou message recu), plus
        // lastMqttConnectedMs (juste "connect() a reussi", remis a zero a
        // chaque connect() meme si les subscribe() qui suivent echouent en
        // boucle -- voir commentaire complet pres de sa declaration/le bug
        // documente dans DECISIONS.md). lastMqttConnectedMs laisse en place
        // inchange (informatif uniquement desormais, plus consulte ici).
        if((now-g_lastMqttUsefulMs)>=MQTT_OFFLINE_FALLBACK_MS)
        {
          if(currentMode!=MODE_PLAYLIST&&gifCount>0&&!g_sdOpInProgress)
          {
            Serial.println("[MQTT] injoignable -> reprise playlist");
            // v96 -- slot dedie (voir commentaire pres de g_pendingGame).
            if(mqttCmdMutex!=nullptr&&xSemaphoreTake(mqttCmdMutex,pdMS_TO_TICKS(100))==pdTRUE)
            {g_pendingDefault=true;xSemaphoreGive(mqttCmdMutex);}
            g_lastMqttUsefulMs=now; // evite de re-declencher a chaque tour tant que ca reste injoignable
          }
        }
        // v151 -- escalade "recreation de socket" pour connect() en echec
        // soutenu (rc=-2/-4). Contrairement a l'escalade WiFi (v144,
        // consecutiveSubscribeFailCycles), celle-ci reste ENTIEREMENT au
        // niveau TCP/socket : ferme le fd sous-jacent et reconstruit
        // wifiClientMqtt de zero, sans toucher au WiFi (pas de
        // WiFi.disconnect()/begin(), donc aucun risque de collision avec
        // maintainWiFi() -- pas besoin de wifiResetMutex ici,
        // wifiClientMqtt n'est touche que par cette tache). Objectif :
        // vider un eventuel etat lwIP/buffer coince sur CET objet reutilise
        // depuis le tout premier boot (jamais recree avant ce soir), sans
        // payer le cout d'une reassociation WiFi complete. Seuil choisi
        // avec l'utilisateur : ni trop tot (perdrait la capacite a
        // distinguer un hoquet auto-resolu -- la majorite des rc=-4
        // observes cette nuit se resolvent seuls des la tentative
        // suivante), ni aussi haut que l'escalade WiFi (chemin de code
        // neuf, jamais teste sur ce materiel -- prudence).
        consecutiveConnectFailCycles++;
        const int SOCKET_RECREATE_ESCALATION_CYCLES = 5;
        if (consecutiveConnectFailCycles >= SOCKET_RECREATE_ESCALATION_CYCLES)
        {
          Serial.println("[MQTT] escalade socket : " + String(consecutiveConnectFailCycles)
                          + " echecs connect() consecutifs -- recreation de wifiClientMqtt (TCP seul, WiFi non touche)");
          wifiClientMqtt.stop();
          wifiClientMqtt = WiFiClient();
          mqttClient.setClient(wifiClientMqtt);
          consecutiveConnectFailCycles = 0; // repart de zero apres l'action
        }
        vTaskDelay(pdMS_TO_TICKS(MQTT_RETRY_MS)); continue;
      }
    }
    else { lastMqttConnectedMs=millis(); consecutiveConnectFailCycles = 0; }

    mqttClient.loop();
    vTaskDelay(pdMS_TO_TICKS(20));
  }
}
#endif // mqttTask() -- voir #if 0 ci-dessus

// --------------------------------------------------
// WiFi
// --------------------------------------------------
bool parseIP(const String &s, IPAddress &ip)
{
  int a,b,c,d;
  if(sscanf(s.c_str(),"%d.%d.%d.%d",&a,&b,&c,&d)!=4) return false;
  if(a<0||a>255||b<0||b>255||c<0||c>255||d<0||d>255) return false;
  ip=IPAddress(a,b,c,d); return true;
}

bool applyStaticIP()
{
  if(!wifiStaticEnabled) return true;
  IPAddress localIP,gateway,subnet,dns1,dns2;
  if(!parseIP(wifiStaticIP,localIP)||!parseIP(wifiGateway,gateway)||!parseIP(wifiSubnet,subnet)) return false;
  bool h1=parseIP(wifiDNS1,dns1),h2=parseIP(wifiDNS2,dns2);
  if(h1&&h2) return WiFi.config(localIP,gateway,subnet,dns1,dns2);
  if(h1)     return WiFi.config(localIP,gateway,subnet,dns1);
  return WiFi.config(localIP,gateway,subnet);
}

// Resout automatiquement l'IP de la Recalbox via mDNS (nom d'hote "recalbox",
// annonce par Avahi cote Recalbox) -- evite d'avoir a la ressaisir a la main
// dans la page de config (necessaire notamment apres un mode secours WiFi,
// pour que MQTT redevienne disponible sans intervention). N'ecrase jamais un
// recalboxIP deja renseigne (choix manuel de l'utilisateur, ex: IP fixe ou
// nom d'hote personnalise) -- ne fait rien si le champ n'est pas vide.
void autoDetectRecalboxIP()
{
  if (recalboxIP.length() > 0) return;
  if (WiFi.status() != WL_CONNECTED) return;
  if (!MDNS.begin("dmd-marquee")) { Serial.println("[MDNS] begin echoue"); return; }
  IPAddress ip = MDNS.queryHost("recalbox", 3000);
  MDNS.end();
  if (ip == IPAddress(0,0,0,0)) { Serial.println("[MDNS] recalbox.local introuvable"); return; }
  recalboxIP = ip.toString();
  writeConfigFlag("recalbox_ip", recalboxIP);
  Serial.println("[MDNS] Recalbox detectee: " + recalboxIP);
}

// Mode secours declenche via marquee/cmd/wifi_recovery (config.ini: force_ap_recovery).
// WIFI_AP pur (pas WIFI_AP_STA -- rejete precedemment, cf memoire projet) avec un
// compte a rebours de 3 min avant retour automatique en STA normal.
unsigned long apRecoveryStartMs = 0;
bool          apRecoveryActive  = false;
String        apRecoveryIP      = "";
const unsigned long AP_RECOVERY_DURATION_MS = 180000UL;
const char*   AP_RECOVERY_SSID  = "RecalBox-DMD-Config";

void maintainApRecovery()
{
  if (!apRecoveryActive) return;
  unsigned long ms = millis();
  if (ms < apRecoveryStartMs) apRecoveryStartMs = ms; // protection wrap millis()
  unsigned long elapsed = ms - apRecoveryStartMs;
  if (elapsed >= AP_RECOVERY_DURATION_MS) {
    apRecoveryActive = false;
    Serial.println("[WIFI] fin mode secours -> reboot STA normal");
    writeConfigFlag("force_ap_recovery", "0");
    delay(100);
    rbRestart("ino:11009");
    return;
  }
  static unsigned long lastSecUpdate = 0;
  if (ms - lastSecUpdate >= 1000UL) {
    lastSecUpdate = ms;
    unsigned long remaining = (AP_RECOVERY_DURATION_MS - elapsed) / 1000UL;
    g_sdOpMsg = trWifiRecoveryCountdown(remaining);
    // v55 : redessine directement la ligne 1 SEULE (meme rendu que
    // webDmdForceRedraw() pour cette ligne), au lieu de passer par
    // g_configDmdDirty=true -- ce dernier declenche un reset complet des
    // 2 lignes (webDmdForceRedraw() remet aussi g_sdOpScrollOffset a 0),
    // alors que seule la ligne 1 (countdown) vient de changer ici. Sans
    // ce fix, le defilement de la ligne 2 (SSID/IP, alterne toutes les
    // 6s juste en dessous) etait remis a zero CHAQUE SECONDE -- jamais
    // assez de temps pour defiler jusqu'au SSID/IP, situes en fin de
    // chaine apres un long prefixe. Bug signale par l'utilisateur.
    display->setTextWrap(false);
    display->setTextSize(1);
    display->fillRect(0, 4, 128, 8, 0);
    display->setTextColor(0xFFE0);
    display->setCursor(1, 4);
    display->print(g_sdOpMsg);
    g_sdOpScrollOffset1 = 0;
    g_sdOpLastScroll1 = ms;
  }
  // Alterne SSID / IP (avec instruction prefixee) sur la ligne 2 toutes les
  // 6s -- ces chaines depassent 128px avec le prefixe, 6s (au lieu de 2s)
  // laisse le defilement horizontal existant le temps d'avancer avant de
  // reinitialiser le scroll sur la chaine suivante. Premier message =
  // SSID (demande utilisateur, ordre SSID puis IP) -- base sur "elapsed"
  // (temps ecoule DEPUIS l'entree en mode secours, pas millis() absolu)
  // pour garantir une vraie fenetre de 6s avant le 1er basculement : avec
  // l'ancien "lastToggle" compare a millis() absolu (temps ecoule depuis
  // le tout premier boot), le compte a rebours pouvait deja depasser 6s
  // au moment du tout premier appel (selon la duree du boot avant
  // d'atteindre ce point), faisant basculer sur IP quasi immediatement.
  static unsigned long lastToggleElapsed = 0;
  static bool showSSID = true;
  if (elapsed - lastToggleElapsed >= 6000UL) {
    lastToggleElapsed = elapsed;
    showSSID = !showSSID;
    if (showSSID) {
      String ssid = String(AP_RECOVERY_SSID);
      g_sdOpSubMsg = trJoinWifi(ssid);
      g_sdOpSubMsgWhiteFrom = (int)g_sdOpSubMsg.length() - (int)ssid.length();
    } else {
      String url = String("http://") + apRecoveryIP;
      g_sdOpSubMsg = trOpenInBrowser(url);
      g_sdOpSubMsgWhiteFrom = (int)g_sdOpSubMsg.length() - (int)url.length();
    }
    g_configDmdDirty = true;
  }
}

void setupWiFiFromConfig()
{
  if(!wifiEnabled){WiFi.disconnect(true);WiFi.mode(WIFI_OFF);return;}
  if(g_forceApRecovery){
    Serial.println("[WIFI] force_ap_recovery actif -> AP secours pur");
    WiFi.mode(WIFI_AP);
    WiFi.softAP(AP_RECOVERY_SSID);
    delay(500);
    apRecoveryStartMs = millis();
    apRecoveryActive = true;
    apRecoveryIP = WiFi.softAPIP().toString();
    if (apRecoveryIP == "0.0.0.0") apRecoveryIP = "192.168.4.1";
    g_sdOpMsg = trWifiRecoveryCountdown(AP_RECOVERY_DURATION_MS / 1000UL);
    {
      String ssid = String(AP_RECOVERY_SSID);
      g_sdOpSubMsg = trJoinWifi(ssid);
      g_sdOpSubMsgWhiteFrom = (int)g_sdOpSubMsg.length() - (int)ssid.length();
    }
    g_sdOpSubMsgColor = 0xFFE0;
    g_sdOpInProgress = true;
    currentMode = MODE_CONFIG;
    g_configDmdDirty = true;
    return;
  }
  if(wifiSSID.length()==0){
    Serial.println("[WIFI] No SSID -> AP mode");
    WiFi.persistent(false);
    WiFi.mode(WIFI_AP_STA);
    delay(100);
    WiFi.softAP("RecalBox-DMD-Config");
    delay(500);
    String apIP = WiFi.softAPIP().toString();
    if (apIP == "0.0.0.0") apIP = "192.168.4.1";
    Serial.println("[WIFI] AP started: " + apIP);
    if(showInfo) showWifiStatusScreen("AP: RecalBox-DMD", apIP, display->color565(0,180,255));
    delay(500);
    return;
  }
  // setAutoReconnect desormais FALSE (2026-08-10, voir changelog v68) :
  // sa tache interne au driver, opaque et hors controle applicatif, est
  // un 2e candidat de collision LWIP avec mqttTask -- maintainWiFi()
  // (deja en place, appelee a chaque loop(), cooldown 5s, reapplique
  // l'IP fixe) reste desormais la SEULE source de reconnexion.
  WiFi.mode(WIFI_STA);WiFi.setSleep(false);WiFi.setAutoReconnect(false);
  // v135 -- diagnostic ajoute (proposition utilisateur, etudiee et validee :
  // "separer strictement la recuperation MQTT de la recuperation WiFi...
  // ajouter un diagnostic minimal mais decisif : raison de deconnexion WiFi
  // ESP32, RSSI, canal") -- jamais capture jusqu'ici cette session, tout ce
  // qu'on avait etait indirect (WiFi.status() reste a WL_CONNECTED, sans
  // savoir pourquoi les emissions ne passent plus). Enregistre UNE SEULE
  // FOIS ici (couvre aussi bien les deconnexions initiees par maintainWiFi()
  // que toute perte inattendue cote AP) -- callback leger, un seul
  // Serial.println, pas de travail lourd dans le contexte evenementiel.
  WiFi.onEvent(
    [](arduino_event_id_t event, arduino_event_info_t info) {
      Serial.println("[WIFI] STA disconnected, reason=" + String(info.wifi_sta_disconnected.reason)
                     + " (voir wifi_err_reason_t pour la signification exacte du code)");
    },
    ARDUINO_EVENT_WIFI_STA_DISCONNECTED
  );
  if(!applyStaticIP()){if(showInfo)showWifiStatusScreen("WIFI","IP CFG ERR",display->color565(255,0,0));delay(1200);}
  if(showInfo)showWifiStatusScreen("WIFI","CONNECT",display->color565(0,180,255));
  // Plusieurs tentatives avant d'abandonner et de basculer en AP: sur un
  // reseau multi-VLAN, l'association + le bail DHCP peuvent occasionnellement
  // depasser une seule fenetre de 12s (relais DHCP inter-VLAN, convergence
  // STP du port switch, attribution dynamique de VLAN par SSID/RADIUS) sans
  // que le SSID/mot de passe soit en cause -- un seul echec transitoire ne
  // doit pas condamner tout le boot a un fallback AP definitif (jusqu'au
  // reboot). Les identifiants reellement faux echouent quand meme aux 3
  // tentatives (retenter ne repare pas un mauvais mot de passe), donc le
  // comportement de fallback lui-meme est inchange, juste retarde de
  // quelques secondes.
  const int WIFI_CONNECT_ATTEMPTS = 3;
  const unsigned long WIFI_ATTEMPT_TIMEOUT_MS = 9000;
  for (int attempt = 0; attempt < WIFI_CONNECT_ATTEMPTS; attempt++) {
    // v131 -- meme raisonnement que maintainWiFi() (voir son commentaire
    // complet) : WiFi.disconnect() peut reinitialiser l'etat power-save
    // pose une seule fois plus haut (avant la 1ere tentative) -- reapplique
    // ici aussi pour qu'un simple retry au boot ne perde jamais ce reglage.
    if (attempt > 0) { WiFi.disconnect(); delay(100); WiFi.setSleep(false); }
    WiFi.begin(wifiSSID.c_str(),wifiPassword.c_str());
    unsigned long start=millis();
    while(WiFi.status()!=WL_CONNECTED&&(millis()-start)<WIFI_ATTEMPT_TIMEOUT_MS){
      if(!showInfo) bootHourglassTick();
      delay(200);
    }
    if (WiFi.status()==WL_CONNECTED) break;
    Serial.println("[WIFI] attempt " + String(attempt+1) + "/" + String(WIFI_CONNECT_ATTEMPTS) + " failed");
  }
  if(WiFi.status()==WL_CONNECTED)
  {
    String ip=WiFi.localIP().toString();
    // v1 -- ecran de statut saute sur le boot cible mode vpinball, meme
    // raisonnement que setupBluetoothFromConfig() plus haut.
    if(showInfo && !g_bootForVpinball) showWifiStatusScreen("WIFI OK",fitLabel(ip,14),display->color565(0,255,0));
    Serial.println("[WIFI] connected: "+ip);
    // v1 -- piste UDP (voir TRANSPORT_PLAN_UDP.md) : ne depend PAS de
    // recalboxIP (contrairement au bloc mqttClient juste apres) -- le DMD se
    // contente d'ecouter, n'importe quelle source peut lui envoyer un
    // datagramme. begin() une seule fois ici ; PAS rearme apres une
    // reconnexion WiFi ulterieure pour l'instant (voir commentaire pres de
    // la declaration de dmdUdp).
    dmdUdp.begin(UDP_CMD_PORT);
    Serial.println("[UDP] listening on port " + String(UDP_CMD_PORT));
    setupVpinballDmd(); // Phase 2 vpinball/libdmdutil -- no-op si featVpinballDmd desactive
    if (!g_bootForVpinball) delay(1200);
    autoDetectRecalboxIP();
    // v182 -- hello + broadcastFeatureStatus() du tout premier boot RETIRES
    // d'ici (voir changelog v182) : CRASH REEL confirme sur materiel --
    // recalboxIP vient tout juste d'etre resolu, mais le reste de setup()
    // (playlist, 1er GIF, config web) n'a pas encore tourne -- la reponse
    // resync a ce hello (CMD_GAME) atterrissait au tout debut de loop(),
    // exactement le point le plus bas du heap de tout le boot. Ce hello
    // etait de toute facon deja documente comme redondant (voir commentaire
    // v176 pres de la detection de reconnexion en loop(), qui couvre AUSSI
    // le 1er boot) -- cette 2e couverture, elle, est desormais retardee
    // (BOOT_HELLO_MIN_DELAY_MS) pour laisser le heap se stabiliser d'abord.
    // v9 (2026-09-14) -- configuration mqttClient (setServer/setCallback/
    // setBufferSize/setKeepAlive/setSocketTimeout) SUPPRIMEE : ne servait
    // qu'a preparer un client qui ne se connecte jamais (MQTT_ENABLED=false,
    // mqttTask() -- seul appelant de .connect()/.loop() -- supprime comme
    // code mort, voir plus loin). setCallback(onMqttMessage) en particulier
    // referencait une fonction elle-meme supprimee. Historique recuperable
    // via git.
  }
  else{
    // Repli AP uniquement si le parcours "premier demarrage" n'est pas
    // encore termine (bug corrige 2026-08-05, demande utilisateur --
    // logique cible en 3 etapes) : un appareil DEJA entierement
    // configure (first_boot=0) dont le WiFi devient temporairement
    // injoignable (routeur eteint, coupure passagere) ne doit PAS etre
    // renvoye en mode AP/config -- il continue de demarrer normalement
    // (playlist locale), maintainWiFi() se chargeant de reessayer la
    // reconnexion en tache de fond sans reboot ni ecran force. Le repli
    // AP reste le comportement voulu tant que g_firstBoot est vrai
    // (identifiants WiFi eventuellement faux saisis lors de la phase 1,
    // il faut pouvoir les ressaisir).
    if (g_firstBoot) {
      Serial.println("[WIFI] failed -> AP fallback");
      WiFi.mode(WIFI_AP);
      WiFi.softAP("RecalBox-DMD-Config");
      delay(1000);
      String apIP = WiFi.softAPIP().toString();
      if (apIP == "0.0.0.0") apIP = "192.168.4.1";
      // Mode config avec message AP
      g_sdOpMsg = trConnectWifiMsg();
      g_sdOpSubMsg = trOpenUrl(apIP);
      g_sdOpSubMsgColor = 0xFFE0;
      g_sdOpInProgress = true;
      currentMode = MODE_CONFIG;
      g_configDmdDirty = true;
      Serial.println("[WIFI] AP fallback -> http://" + apIP);
    } else {
      Serial.println("[WIFI] failed, first_boot=0 -> pas de repli AP, demarrage normal (maintainWiFi() reessaiera)");
    }
  }
}

void maintainWiFi()
{
  if(!wifiEnabled||wifiSSID.length()==0) return;
  if(WiFi.status()==WL_CONNECTED) { consecutiveWifiReconnectCycles=0; return; } // v155 -- reconnexion reussie, recul reinitialise
  // Ne pas reconnecter en mode AP (fallback) ou si config web ouverte
  if (WiFi.getMode() == WIFI_AP || WiFi.getMode() == WIFI_AP_STA) return;
  if (g_sdOpInProgress) return;
  unsigned long now=millis();
  // v155 -- cooldown PROGRESSIF (etait fixe 5000ms). Suspecte d'etre trop
  // court pour laisser une tentative WiFi.begin() vraiment aboutir
  // (association + DHCP) en conditions degradees -- chaque nouvel appel
  // interrompait alors la tentative precedente avant qu'elle ait pu
  // reussir, via un nouveau WiFi.disconnect(), creant une boucle de retry
  // auto-entretenue (raison=8, deconnexion auto-initiee cote DMD).
  // Reproduit en direct le 2026-09-04 (13:33-13:36, 3min39, voir
  // DECISIONS.md) juste apres le tout premier declenchement reel de
  // l'escalade WiFi (v144) -- le mutex (wifiResetMutex) empechait bien
  // la collision entre les 2 call sites, mais ne protegeait pas
  // maintainWiFi() seule contre ses propres reprises trop rapprochees.
  // Meme principe que le recul deja en place cote MQTT
  // (SUBSCRIBE_BACKOFF_STEP_MS/MAX_MS) : cooldown croit par cycle
  // consecutif sans succes, plafonne, repart a la base des qu'une
  // connexion aboutit (reset ci-dessus).
  const unsigned long WIFI_RECONNECT_COOLDOWN_BASE_MS = 5000;
  const unsigned long WIFI_RECONNECT_COOLDOWN_STEP_MS = 5000;
  const unsigned long WIFI_RECONNECT_COOLDOWN_MAX_MS  = 30000;
  unsigned long cooldown = WIFI_RECONNECT_COOLDOWN_BASE_MS
                          + (unsigned long)consecutiveWifiReconnectCycles * WIFI_RECONNECT_COOLDOWN_STEP_MS;
  if (cooldown > WIFI_RECONNECT_COOLDOWN_MAX_MS) cooldown = WIFI_RECONNECT_COOLDOWN_MAX_MS;
  if(now-lastWifiReconnectAttempt<cooldown) return;
  // v144 -- mutex partage avec l'escalade WiFi de mqttTask() (voir
  // wifiResetMutex, sa declaration). Timeout court et non bloquant :
  // si l'autre cote tient deja le mutex (son propre reset WiFi en
  // cours), on abandonne simplement CE tour -- le cooldown ci-dessus
  // fait qu'on retentera naturellement au prochain loop().
  if(wifiResetMutex!=nullptr && xSemaphoreTake(wifiResetMutex,pdMS_TO_TICKS(200))!=pdTRUE) return;
  lastWifiReconnectAttempt=now;
  consecutiveWifiReconnectCycles++; // v155 -- ce cycle n'a pas encore prouve son succes, recul augmente pour le prochain
  Serial.println("[WIFI] reconnect (cycle " + String(consecutiveWifiReconnectCycles)
                 + ", cooldown etait " + String(cooldown) + "ms)");
  delay(1500);WiFi.disconnect();delay(50);
  // Reappliquer l'IP fixe: WiFi.disconnect() reinitialise la config IP de
  // l'interface, sans reappel ici toute reconnexion repassait silencieusement
  // en DHCP (bug identifie en session -- IP fixe perdue apres la moindre
  // coupure WiFi transitoire).
  applyStaticIP();
  WiFi.begin(wifiSSID.c_str(),wifiPassword.c_str());
  // v131 -- MEME PRINCIPE que le fix IP fixe juste au-dessus (retour
  // utilisateur : cycles courts de deconnexion MQTT non expliques,
  // enquete DECISIONS.md -- cause racine confirmee cote broker : le DMD
  // n'emet plus rien pendant 10-25s juste apres un connect() MQTT reussi,
  // symptome classique du mode power-save WiFi ESP32 par defaut
  // (WIFI_PS_MIN_MODEM, radio periodiquement endormie jusqu'au prochain
  // cycle DTIM) -- voir doc Espressif, wifi-performance-and-power-save).
  // WiFi.setSleep(false) EST deja pose une fois au tout premier boot
  // (setup(), avant WiFi.begin()) mais JAMAIS reapplique ici : exactement
  // comme l'IP fixe, WiFi.disconnect()+WiFi.begin() peut reinitialiser cet
  // etat cote driver -- toute reconnexion WiFi en cours d'uptime (RSSI,
  // hoquet AP, etc., independante des reconnexions MQTT elles-memes)
  // pouvait donc laisser le power-save se reactiver silencieusement pour
  // le reste de la session, sans jamais etre repose. Pas encore confirme
  // comme LA cause exacte (aucun WiFi.status()!=WL_CONNECTED observe
  // pendant les episodes chasses cette nuit -- mais l'etat power-save
  // reel du driver n'est pas observable depuis l'API Arduino, seule une
  // reconnexion anterieure non tracee peut l'avoir declenche) -- fix a
  // cout nul, applique par prudence/coherence avec le fix IP fixe deja
  // en place pour exactement la meme classe de probleme.
  WiFi.setSleep(false);
  if(wifiResetMutex!=nullptr) xSemaphoreGive(wifiResetMutex); // v144
}

// --------------------------------------------------
// Config
// --------------------------------------------------
void loadConfig()
{
  File cfg=SD.open("/config.ini"); if(!cfg) return;
  while(cfg.available())
  {
    String line=cfg.readStringUntil('\n');line.trim();
    if(!line.length()||line[0]=='#'||line[0]==';') continue;
    int eq=line.indexOf('=');if(eq<0) continue;
    String key=line.substring(0,eq),value=line.substring(eq+1);
    key.trim();value.trim();key.toLowerCase();
    // Pas de troncature "commentaire en ligne" (#/;) pour le SSID/mot de
    // passe WiFi : ce sont des donnees utilisateur opaques (2026-09-13,
    // bug trouve en investigant un rapport "boucle sur l'AP au premier
    // demarrage" -- un mot de passe contenant '#' ou ';' etait tronque a
    // la relecture, WiFi.begin() recevait alors un mot de passe errone).
    if (key != "wifi_ssid" && key != "wifi_password") {
      int cp=value.indexOf('#');if(cp>=0)value=value.substring(0,cp);
      cp=value.indexOf(';');   if(cp>=0)value=value.substring(0,cp);
      value.trim();
    }

    if     (key=="playlist"            &&value.length()) playlistName     =value;
    else if(key=="wifi_enabled")                         wifiEnabled      =(value=="1");
    else if(key=="wifi_ssid")                            wifiSSID         =value;
    else if(key=="wifi_password")                        wifiPassword     =value;
    else if(key=="wifi_static_enabled")                  wifiStaticEnabled=(value=="1");
    else if(key=="wifi_static_ip")                       wifiStaticIP     =value;
    else if(key=="wifi_gateway")                         wifiGateway      =value;
    else if(key=="wifi_subnet")                          wifiSubnet       =value;
    else if(key=="wifi_dns1")                            wifiDNS1         =value;
    else if(key=="wifi_dns2")                            wifiDNS2         =value;
    else if(key=="ota_last")                             g_otaLast        =(value=="en-cours" && !g_bootForOta) ? String("echec:interrompu") : value;   // v244 : « en-cours » jamais termine = coupure pendant la mise a jour
    else if(key=="bluetooth_enabled")                    bluetoothEnabled =(value=="1");
    else if(key=="bluetooth_name"     &&value.length())  bluetoothName    =value;
    else if(key=="recalbox_ip"        &&value.length())  recalboxIP       =value;
    else if(key=="recalbox_ips")                         rbParseList(value);   // v316
    else if(key=="recalbox_target")                      { int tg=value.toInt(); recalboxTarget=(uint8_t)((tg>=0&&tg<=4)?tg:0); }
    else if(key=="random")                               playlistRandom   =(value!="0");
    else if(key=="info")                                 showInfo         =(value!="0");
    // v110 -- reglages hi-score/info/description/RA (voir declaration).
    else if(key=="feat_hiscore_ingame")                  featHiscoreIngame    =(value!="0");
    else if(key=="feat_hiscore_browse")                  featHiscoreBrowse    =(value!="0");
    else if(key=="feat_info_ingame")                     featInfoIngame       =(value!="0");
    else if(key=="feat_info_browse")                      featInfoBrowse       =(value!="0");
    else if(key=="feat_description_ingame")              featDescriptionIngame=(value!="0");
    else if(key=="feat_description_browse")              featDescriptionBrowse=(value!="0");
    else if(key=="feat_ra_ingame")                       featRaIngame         =(value!="0");
    else if(key=="feat_ra_browse")                       featRaBrowse         =(value!="0");
    else if(key=="feat_vpinball_dmd")                    featVpinballDmd      =(value!="0");
    else if(key=="recalbox_native_mode")                recalboxNativeMode   =(value!="0"); // v233
    else if(key=="feat_ra_window")                      featRaWindow         =(value!="0"); // v244
    else if(key=="feat_repeat_cycles")                   featRepeatCycles     =constrain(value.toInt(),0,20);
    // v111 -- voir declaration (featRepeatBrowseCycles/featDwellSeconds).
    // Plancher de securite 3s IMPOSE ICI (pas seulement cote script) pour
    // featDwellSeconds -- demande utilisateur explicite.
    else if(key=="feat_repeat_browse_cycles")            featRepeatBrowseCycles=constrain(value.toInt(),0,20);
    else if(key=="feat_dwell_seconds")                   featDwellSeconds     =constrain(value.toInt(),3,30);
    else if(key=="feat_demo_follow")                     featDemoFollow       =(value!="0");
    else if(key=="feat_clip_follow")                     featClipFollow       =(value!="0");
    else if(key=="feat_theme_follow")                    featThemeFollow      =(value!="0");
    else if(key=="feat_lang_priority")                   featLangPriority     =(value=="1");        // v247
    else if(key=="theme_last")                           g_themeWanted        =themeCleanName(value);     // v239
    else if(key=="lang_last")                            g_themeLangWanted    =themeTwoLetters(value);    // v239
    else if(key=="region_last")                          g_themeRegionWanted  =themeTwoLetters(value);    // v239
    else if(key=="brightness")                            screenBrightness =map(constrain(value.toInt(),0,100),0,100,0,255);
    else if(key=="mqtt_event_topic"   &&value.length())  mqttEventTopic   =value;
    else if(key=="first_boot")                           g_firstBoot      =(value!="0");
    else if(key=="force_ap_recovery")                    g_forceApRecovery=(value!="0");
    else if(key=="force_config_boot")                    g_skipPlaylistForConfig=(value!="0")||recalboxNativeMode;   // v251 -- voir la lecture precoce de config.ini (setup)
    else if(key=="language" && (value=="fr"||value=="en"||value=="es")) uiLanguage=value;
  }
  cfg.close();

  // v239 -- dernier theme / langue / region connus : reappliques IMMEDIATEMENT (la Recalbox, plus lente a demarrer, les corrigera si besoin).
  g_themePersisted = g_themeWanted; g_langPersisted = g_themeLangWanted; g_regionPersisted = g_themeRegionWanted;
  if (g_themeWanted.length() || g_themeLangWanted.length() || g_themeRegionWanted.length())
  {
    Serial.println("[THEME] derniere selection restauree depuis config.ini : theme=" + g_themeWanted + " langue=" + g_themeLangWanted + " region=" + g_themeRegionWanted);
    defaultsLangSelect(g_themeLangWanted);
    themeApplyWanted();
  }

  // Images directement dans systems/<sys>/, pas de sous-dossier
  gamesCacheFile = "/games_cache.bin";
  Serial.println("[CACHE] fichier jeux: " + gamesCacheFile);

  if(!playlistName.length()) return;
  playlistSourcePath="/playlists/"+playlistName;
  String base=playlistName; int dot=base.lastIndexOf('.');if(dot>0)base=base.substring(0,dot);
  playlistCachePath="/playlists/"+base+".cache";
  playlistSigPath  ="/playlists/"+base+".sig";
  playlistIdxPath  ="/playlists/"+base+".idx";
}

// v110 -- diffuse les 8 reglages hi-score/info/description/RA en un seul
// message MQTT RETENU (marquee/status/features) : appelee a chaque
// (re)connexion MQTT reussie (voir mqttTask(), juste apres la publication
// de marquee/status/ip) ET a chaque sauvegarde web (voir
// handleWebConfigSave()). Retenu = un script RB qui redemarre recoit
// IMMEDIATEMENT le dernier etat connu sans avoir a interroger le DMD --
// coherent avec la philosophie "DMD bete" (le DMD ANNONCE passivement son
// reglage, il ne pilote jamais l'affichage lui-meme). Format cle=valeur
// separe par ";", volontairement simple/parsable en shell POSIX (meme
// esprit que le reste du protocole marquee/cmd/*).
void broadcastFeatureStatus()
{
  // v13 -- BUG REEL trouve en revue (pas en usage reel cette fois -- retour
  // utilisateur explicite : "qu'est-ce qu'on aurait pu oublier de mettre a
  // jour ?") : cette fonction est le SEUL point qui diffuse les 8 reglages
  // hi-score/info/description/RA (page web du DMD) vers RB1
  // (marquee/status/features, lu par dmd_score.sh ET dmd_achievement.sh
  // via mosquitto_sub). Le early-return original ("pas connecte, rien a
  // publier") supposait implicitement que MQTT est le SEUL canal --
  // devenu FAUX depuis la bascule full UDP (v161, MQTT_ENABLED=false) :
  // plus aucun connect() n'a jamais lieu, donc cette fonction ne faisait
  // plus RIEN depuis ce soir, silencieusement, aux 2 points d'appel
  // existants (ici et handleWebConfigSave()) -- tout changement de
  // reglage sur la page web du DMD n'atteignait plus jamais RB1. Fix :
  // construit le message INCONDITIONNELLEMENT, publie en MQTT seulement
  // si connecte (compat si MQTT_ENABLED repasse a true), ET envoie
  // TOUJOURS en UDP (voir sendUdpFeatureStatus() plus bas) -- corrige les
  // 2 points d'appel a la fois sans les toucher.
  // v127 -- METHODE ENTIEREMENT REVUE (retour utilisateur explicite : "la
  // methode est a revoir pour le transfert des reglages", pas juste un
  // patch par-dessus). Validation live du garde v126 CETTE MEME SOIREE :
  // 3 troncatures reelles observees sur le broker (ex. "2;dwell_seconds=3"),
  // A CHAQUE fois avec la MEME signature -- un PREFIXE de longueur variable
  // perdu, le SUFFIXE toujours intact -- compatible avec un echec de
  // reallocation survenant EN COURS d'une longue chaine de concatenations
  // String (l'ancienne construction enchainait ~20 operator+ successifs,
  // chacun creant un objet temporaire avec sa propre allocation/liberation
  // heap, juste apres un connect() MQTT reussi -- moment ou le heap est
  // deja scrute dans plusieurs autres bugs de ce fichier). Plutot que de
  // continuer a detecter puis rejeter la corruption apres coup (v126, garde
  // toujours en place ci-dessous en filet de securite complementaire),
  // supprime le mecanisme suspecte A LA RACINE : buffer FIXE sur la PILE
  // (snprintf) -- ZERO allocation heap pour construire ce message, donc
  // structurellement impossible qu'un echec de realloc EN COURS DE CHAINE
  // le corrompe. 256o : chaine complete ~178 caracteres au maximum
  // (repeat_cycles/repeat_browse_cycles a 2 chiffres, marge large).
  char buf[256];
  int n = snprintf(buf, sizeof(buf),
    "hiscore_ingame=%d;hiscore_browse=%d;info_ingame=%d;info_browse=%d;"
    "description_ingame=%d;description_browse=%d;ra_ingame=%d;ra_browse=%d;"
    "repeat_cycles=%d;repeat_browse_cycles=%d;dwell_seconds=%d;"
    "demo_follow=%d;clip_follow=%d;vpinball_dmd=%d;ra_window=%d",
    featHiscoreIngame ? 1 : 0, featHiscoreBrowse ? 1 : 0,
    featInfoIngame ? 1 : 0, featInfoBrowse ? 1 : 0,
    featDescriptionIngame ? 1 : 0, featDescriptionBrowse ? 1 : 0,
    featRaIngame ? 1 : 0, featRaBrowse ? 1 : 0,
    featRepeatCycles, featRepeatBrowseCycles, featDwellSeconds,
    featDemoFollow ? 1 : 0, featClipFollow ? 1 : 0, (featVpinballDmd && !recalboxNativeMode) ? 1 : 0, (featRaWindow && !recalboxNativeMode) ? 1 : 0);   // v249 -- mode natif : ces deux options n'ont aucun effet
  // v126 -- garde de sanite CONSERVEE en filet de securite complementaire
  // (defense en profondeur, cout negligeable) : n<0 = erreur snprintf,
  // n>=sizeof(buf) = aurait ete tronque par la taille du buffer (jamais
  // attendu ici vu la marge, mais verifie explicitement plutot que de
  // supposer). 2e ligne de defense independante cote RB (dmd_score.sh v30) :
  // rejette aussi tout message incomplet a la reception, cache existant
  // conserve.
  if (n <= 0 || n >= (int)sizeof(buf) || strncmp(buf, "hiscore_ingame=", 15) != 0)
  {
    Serial.println("[CMD] broadcastFeatureStatus ABANDON (snprintf n=" + String(n) + "): " + String(buf));
    return;
  }
  if (mqttClient.connected()) {
    mqttClient.publish("marquee/status/features", buf, true);
    Serial.println(String("[CMD] marquee/status/features -> ") + buf);
  }
  sendUdpFeatureStatus(buf); // v13 -- voir sa declaration, canal independant de MQTT
}

bool isValidPlaylistLine(String line){line.trim();return line.length()&&line[0]!='#'&&line[0]!=';'&&line[0]=='/';}

// v232 -- voir l'en-tete : cede la main a IDLE0 (watchdog du coeur 0, LoopCore=0)
// au moins toutes les 100 ms dans une longue boucle SD ; delay(0) sinon (comme avant).
static inline void feedIdleDuringBootLoop(uint32_t &lastYieldMs)
{
  if (millis() - lastYieldMs >= 100) { delay(1); lastYieldMs = millis(); }
  else delay(0);
}

uint32_t computeFileHash(const String &path)
{
  File f = SD.open(path, FILE_READ);
  if (!f) return 0;

  uint32_t h = 2166136261u;

  uint8_t buf[512];
  uint32_t lastYieldMs = millis();
  while (true)
  {
    size_t n = f.read(buf, sizeof(buf));
    if (n == 0) break;
    feedIdleDuringBootLoop(lastYieldMs);

    for (size_t i = 0; i < n; i++)
    {
      h ^= buf[i];
      h *= 16777619u;
    }
  }

  f.close();
  return h;
}

uint32_t readSavedSignature()
{
  File f=SD.open(playlistSigPath,FILE_READ);if(!f)return 0;
  String s=f.readStringUntil('\n');f.close();s.trim();
  return s.length()?(uint32_t)strtoul(s.c_str(),NULL,10):0;
}

bool writeSignature(uint32_t sig)
{
  if(SD.exists(playlistSigPath))SD.remove(playlistSigPath);
  File f=SD.open(playlistSigPath,FILE_WRITE);if(!f)return false;
  f.println(String(sig));f.close();return true;
}

int rebuildPlaylistCache()
{
  File src=SD.open(playlistSourcePath,FILE_READ);if(!src)return 0;
  if(SD.exists(playlistCachePath))SD.remove(playlistCachePath);
  File cache=SD.open(playlistCachePath,FILE_WRITE);if(!cache){src.close();return 0;}
  int n=0;showLoadingHourglass(0);
  uint32_t lastYieldMs=millis();
  while(src.available()){
    String line=src.readStringUntil('\n');line.trim();
    if(isValidPlaylistLine(line)){cache.println(line);n++;if((n%6)==0)showLoadingHourglass(n);}
    feedIdleDuringBootLoop(lastYieldMs);
  }
  src.close();cache.close();showLoadingHourglass(n);return n;
}

int buildOffsetIndex()
{
  File cache=SD.open(playlistCachePath,FILE_READ);if(!cache)return 0;
  if(SD.exists(playlistIdxPath))SD.remove(playlistIdxPath);
  File idx=SD.open(playlistIdxPath,FILE_WRITE);
  int n=0;
  uint32_t lastYieldMs=millis();
  while(cache.available()){
    uint32_t pos=cache.position();
    String line=cache.readStringUntil('\n');line.trim();
    if(line.length()){if(idx)idx.write((uint8_t*)&pos,4);n++;}
    feedIdleDuringBootLoop(lastYieldMs);
  }
  cache.close();if(idx)idx.close();
  if(idxFileHandle)idxFileHandle.close();
  idxFileHandle=SD.open(playlistIdxPath,FILE_READ);
  if(!playlistRandom){if(seqPlaylistFile)seqPlaylistFile.close();seqPlaylistFile=SD.open(playlistCachePath,FILE_READ);playIndex=0;}
  return n;
}


// --------------------------------------------------
// Splash screen â€” version au dÃ©marrage (info=1 uniquement)
// --------------------------------------------------
// v231 -- version AFFICHEE derivee du compteur de l'en-tete ("Version actuelle : vNNN") :
// 231 -> "v2.31" (centaines = majeur, deux derniers chiffres = mineur). A METTRE A JOUR
// A CHAQUE VERSION en meme temps que l'en-tete (le README, le manifeste du Web Installer
// et le splash du DMD affichent tous cette version).
#define FW_VERSION_NUM 350
// v341 -- pile de loopTask 8 Ko -> 16 Ko (macro du core ; 8 Ko de tas en moins). Plantage « Stack canary watchpoint triggered (loopTask) » au 1er widget (date) depuis la v339 : chaine decoRunWidgetImpl -> decoStop (cadre ~3 Ko) -> handleUdpCommand -> NetworkUDP::parsePacket (cadre ~3,5 Ko) = 8 Ko ; la marge reelle n'a jamais depasse ~4,7 Ko et tombait a 0,5-1,4 Ko avec les widgets
SET_LOOP_TASK_STACK_SIZE(12 * 1024);
#include "ota_update.h"   // v244 -- mise a jour OTA depuis GitHub (apres FW_VERSION_NUM, utilise par runOtaUpdate())

// v236 -- marqueur de version lisible dans le binaire (voir l'en-tete). Format fige : "RBDMD_FWVER=M.mm;"
// (M = centaines, mm = deux derniers chiffres de FW_VERSION_NUM). Ne pas changer le format sans adapter
// le workflow .github/workflows/sync-installer-version.yml qui le lit.
static_assert(FW_VERSION_NUM >= 100 && FW_VERSION_NUM < 1000, "FW_VERSION_NUM : un chiffre de majeur + deux de mineur");
extern const char FW_VERSION_MARKER[] __attribute__((used, retain));
const char FW_VERSION_MARKER[] __attribute__((used, retain)) = {
  'R','B','D','M','D','_','F','W','V','E','R','=',
  char('0' + FW_VERSION_NUM / 100), '.', char('0' + (FW_VERSION_NUM / 10) % 10), char('0' + FW_VERSION_NUM % 10), ';', 0
};

void showSplashScreen()
{
  display->clearScreen();
  display->setTextWrap(false);
  display->setTextSize(1);

  uint16_t red   = display->color565(255, 40,  40);
  uint16_t blue  = display->color565( 60, 130, 255);
  uint16_t green = display->color565( 50, 220,  80);
  uint16_t white = display->color565(235, 235, 235);

  // Panel = 2 x 64px = 128px de large, 32px de haut
  // Taille 1 = 6px par caractere
  // "RetroBoxLED" = 11 x 6 = 66px  â†’ x = (128-66)/2 = 31
  // "v1.0.7"      =  6 x 6 = 36px  â†’ x = (128-36)/2 = 46 (confirme)

  // Ligne 1 : RetroBoxLED centrÃ©, un seul setCursor puis print enchaÃ®nÃ©s
  display->setCursor(31, 8);
  display->setTextColor(red);   display->print("Recal");
  display->setTextColor(blue);  display->print("Box");
  display->setTextColor(green); display->print("DMD");

  // Ligne 2 : "RawEdition vM.NN", centree (6 px par caractere)
  char verLine[24];
  snprintf(verLine, sizeof(verLine), "RawEdition v%d.%02d", FW_VERSION_NUM / 100, FW_VERSION_NUM % 100);
  Serial.printf("[BOOT] firmware %s (build interne v%d, marqueur binaire %.4s)%s\n", verLine, FW_VERSION_NUM, FW_VERSION_MARKER + 12, recalboxNativeMode ? " -- MODE RECALBOX NATIF" : "");  // la reference garde aussi le marqueur dans le binaire (l'editeur de liens le supprimerait sinon)
  // v233 -- mode Recalbox natif : autre titre que "RawEdition" pour signaler le mode compatibilite Recalbox.
  if (recalboxNativeMode) snprintf(verLine, sizeof(verLine), "ZeDMD compatible"); // 16 car. x 6 px = 96 px < 128 (retour utilisateur : "compatible")
  display->setCursor((128 - (int)strlen(verLine) * 6) / 2, 21);
  display->setTextColor(white);
  display->print(verLine);

  delay(2500);
  // En boot silencieux (info=0) le titre reste affiche, le sablier se dessine
  // par-dessus (cf bootHourglassTick()) jusqu'a la fin du boot WiFi/NTP.
  if (showInfo) display->clearScreen();
}

// --------------------------------------------------
// Setup
// --------------------------------------------------
// --------------------------------------------------
// Horloge -- 3 styles de police proceduraux (fillRect segments epais)
// Dimensions: 128x32, chaque digit ~20x30px avec segments de 4px
// --------------------------------------------------
// Dimensions digit: 20 largeur x 30 hauteur, espacement 2px
// ":" = 8x30, espacement 2px
// Total: 4*20 + 8 + 3*2 = 94px -> baseX=(128-94)/2=17, baseY=(32-30)/2=1
// Chaque segment utilise fillRect pour effet epais

// Segments 7-segments pour un digit 20x30 (epaisseur 4px)
// Segment A: haut  (x+1..x+18, y..y+3)
// Segment B: droite-haut  (x+16..x+19, y+4..y+13)
// Segment C: droite-bas   (x+16..x+19, y+17..y+26)
// Segment D: bas   (x+1..x+18, y+27..y+30)
// Segment E: gauche-bas   (x+0..x+3, y+17..y+26)
// Segment F: gauche-haut  (x+0..x+3, y+4..y+13)
// Segment G: milieu (x+1..x+18, y+14..y+17)

// Segments sans gap: B/C/E/F etendus d'1px pour toucher G et D
// Ainsi les chiffres avec segment G (2,3,5,6,8,9,0) ont la meme
// hauteur visuelle que ceux sans (1,4,7)

// Convertit le fuseau POSIX (ex: "CET-1CEST,M3.5.0,M10.5.0/3") en libelle
// comprehensible pour l'utilisateur (ex: "UTC+1" ou "UTC+2 (DST)").
static String tzFriendlyLabel()
{
  time_t now;
  time(&now);
  struct tm local_tm, utc_tm;
  localtime_r(&now, &local_tm);
  gmtime_r(&now, &utc_tm);
  // tm_gmtoff n'est pas disponible sur ce toolchain ESP32/newlib: on calcule
  // l'offset UTC en reinterpretant l'heure UTC comme si elle etait locale.
  utc_tm.tm_isdst = local_tm.tm_isdst;
  time_t utc_as_local = mktime(&utc_tm);
  long off = (long)difftime(now, utc_as_local);
  char sign = (off < 0) ? '-' : '+';
  long absOff = labs(off);
  int oh = absOff / 3600;
  int om = (absOff % 3600) / 60;
  char buf[20];
  if (om == 0) snprintf(buf, sizeof(buf), "UTC%c%d", sign, oh);
  else         snprintf(buf, sizeof(buf), "UTC%c%d:%02d", sign, oh, om);
  if (local_tm.tm_isdst > 0) strncat(buf, " (DST)", sizeof(buf) - strlen(buf) - 1);
  return String(buf);
}

static void initNTP()
{
  // v233 -- mode Recalbox natif : l'horloge est desactivee, la synchro NTP (jusqu'a 10 s d'ecran "SYNC NTP... UTC+x") ne sert a rien.
  if (recalboxNativeMode)
  {
    Serial.println("[CLOCK] NTP skip: mode Recalbox natif");
    return;
  }
  if (WiFi.status() != WL_CONNECTED)
  {
    Serial.println("[CLOCK] NTP skip: WiFi not connected");
    return;
  }

  if (showInfo)
  {
    display->clearScreen();
    display->setTextWrap(false); display->setTextSize(1);
    display->setTextColor(display->color565(255, 200, 0));
    display->setCursor(1, 8);  display->print("SYNC NTP...");
  }

  configTzTime(clockTimeZone.c_str(), "pool.ntp.org", "time.google.com");
  if (showInfo) { display->setCursor(1, 20); display->print(tzFriendlyLabel()); }

  // Attente active synchrone jusqu'à 10 secondes
  unsigned long timeout = millis() + 10000UL;
  bool ok = false;
  while ((long)(millis() - timeout) < 0)
  {
    time_t now;
    struct tm ti;
    time(&now);
    localtime_r(&now, &ti);
    if (ti.tm_year > 100)
    {
      ok = true;
      break;
    }
    if (!showInfo) bootHourglassTick();
    delay(200);
    yield();
  }

  clockNtpSynced = ok;

  // v1 -- meme suppression que les ecrans de statut precedents sur le boot
  // cible mode vpinball (bluetooth/WIFI OK ci-dessus).
  if (showInfo && !g_bootForVpinball)
  {
    display->clearScreen();
    if (ok)
    {
      display->setTextColor(display->color565(0, 255, 0));
      display->setCursor(1, 8);  display->print("NTP OK ");
      // Afficher l'heure synchronisée
      time_t now;
      struct tm ti;
      time(&now);
      localtime_r(&now, &ti);
      char buf[6];
      sprintf(buf, "%02d:%02d", ti.tm_hour, ti.tm_min);
      display->setCursor(1, 20); display->print(buf);
    }
    else
    {
      display->setTextColor(display->color565(255, 0, 0));
      display->setCursor(1, 12); display->print("NTP FAIL");
    }
    delay(1200);
    display->clearScreen();
  }
  Serial.println(ok ? "[CLOCK] NTP sync OK" : "[CLOCK] NTP sync FAILED (timeout 10s)");
}

static bool getClockTime(int &h, int &m, int &s)
{
  time_t now;
  struct tm ti;
  time(&now);
  localtime_r(&now, &ti);
  if (ti.tm_year < 100)
  {
    if (!clockNtpSynced && millis() - clockNtpLastTry > 10000UL)
    {
      Serial.println("[CLOCK] Waiting for NTP sync...");
      clockNtpLastTry = millis();
    }
    return false;
  }
  clockNtpSynced = true;
  h = ti.tm_hour;
  m = ti.tm_min;
  s = ti.tm_sec;
  return true;
}

// -- Show clock during clockDuration seconds, checks MQTT each frame --
// Affiche meme si NTP pas encore synchro (heure 1970 temporaire).
// -- Show clock using retro themes --
// Affiche les themes retro pixel-art pendant clockDuration.
// forceTheme (v72) : -2 (sentinelle, defaut) = comportement normal inchange
// (lit clockEnabled/clockTheme/clockDuration, appel existant dans loop()).
// -1..RETRO_THEME_COUNT-1 = mode apercu web (CMD_CLOCK_PREVIEW) : ignore
// clockEnabled, impose currentTheme (-1 tire un theme au hasard UNE fois,
// pas de rotation periodique -- voir plus bas), et la boucle d'affichage
// tourne SANS limite de duree (uniquement hasPendingMqttCommand(), deja
// verifie a chaque iteration, y met fin -- nouvelle selection ou "stop").
// ==================================================================
// v292 -- TAMPON PARTAGE (ambiances du widget ET themes d'horloge ambiants : jamais simultanes) + plasma non repetitif
// + 4 themes d'horloge sur fond anime : Plasma, Life (jeu de la vie), Stars (etoiles), Rain (pluie).
// ==================================================================
struct AmbRain { int16_t head[128]; uint8_t len[128], spd[128]; };
struct AmbStar { float x, y, z; int16_t px, py; };
struct ClkScratch { uint8_t mask[512]; uint8_t outl[512]; uint8_t state[1024]; };   // masque des chiffres, halo (1 px) et etat du fond
union AmbScratch {   // 2 048 o au total
  uint16_t pal[256];                                   // plasma (ambiance)
  AmbRain  rain;                                       // pluie (ambiance)
  AmbStar  st[48];                                     // etoiles (ambiance)
  uint8_t  life[2][512];                               // jeu de la vie (ambiance, 1 bit par cellule)
  uint8_t  sand[2048];                                 // sable (4 bits par cellule, 6 couleurs)
  ClkScratch clk;                                      // themes d'horloge ambiants
};
static AmbScratch s_amb;
static uint8_t s_sin8[256]; static bool s_sinInit = false;
static void decoSinInit() { if (!s_sinInit) { for (int i = 0; i < 256; i++) s_sin8[i] = (uint8_t)(127.5 + 127.5 * sin(i * 2.0 * M_PI / 256.0)); s_sinInit = true; } }
static uint16_t decoRainbow(uint8_t h)
{
  const uint8_t region = h / 43, rem = (uint8_t)((h - region * 43) * 6);
  uint8_t r, g, b;
  switch (region) {
    case 0:  r = 255;       g = rem;       b = 0;         break;
    case 1:  r = 255 - rem; g = 255;       b = 0;         break;
    case 2:  r = 0;         g = 255;       b = rem;       break;
    case 3:  r = 0;         g = 255 - rem; b = 255;       break;
    case 4:  r = rem;       g = 0;         b = 255;       break;
    default: r = 255;       g = 0;         b = 255 - rem; break;
  }
  return display->color565(r / 2, g / 2, b / 2);
}

// Plasma NON REPETITIF : 4 termes (x, y, diagonale, distance a un centre mobile) dont les phases avancent a des vitesses
// aleatoires (tirees a chaque lancement) et incommensurables, palette qui tourne a vitesse propre : le motif ne revient jamais
// a l'identique (avant : 3 termes a vitesses entieres -> boucle exacte de 256 images, « on dirait un gif qui boucle »).
struct PlasmaSt { uint32_t p[4], inc[4], pc[2], incc[2], pal, incp; int kx, ky, kd, cx, cy; };
static PlasmaSt s_pl;
static void decoPlasmaInit(uint16_t *pal)
{
  decoSinInit();
  for (int i = 0; i < 256; i++) pal[i] = decoRainbow((uint8_t)i);
  for (int i = 0; i < 4; i++) { s_pl.p[i] = (uint32_t)random(0, 65536); s_pl.inc[i] = (uint32_t)random(120, 520); }
  for (int i = 0; i < 2; i++) { s_pl.pc[i] = (uint32_t)random(0, 65536); s_pl.incc[i] = (uint32_t)random(40, 190); }
  s_pl.pal = (uint32_t)random(0, 65536); s_pl.incp = (uint32_t)random(30, 110);
  s_pl.kx = (int)random(2, 5); s_pl.ky = (int)random(4, 8); s_pl.kd = (int)random(1, 4); s_pl.cx = 64; s_pl.cy = 16;
}
static void decoPlasmaStep()
{
  for (int i = 0; i < 4; i++) s_pl.p[i] += s_pl.inc[i];
  for (int i = 0; i < 2; i++) s_pl.pc[i] += s_pl.incc[i];
  s_pl.pal += s_pl.incp;
  s_pl.cx = 64 + ((int)s_sin8[(s_pl.pc[0] >> 8) & 255] - 128) * 56 / 128;
  s_pl.cy = 16 + ((int)s_sin8[(s_pl.pc[1] >> 8) & 255] - 128) * 14 / 128;
}
// v294 -- palette monochrome (degrade sombre -> teinte -> blanc) si une couleur d'animation est choisie, sinon l'arc-en-ciel
static void decoPlasmaPalette(uint16_t *pal, int32_t color)
{
  if (color < 0) { for (int i = 0; i < 256; i++) pal[i] = decoRainbow((uint8_t)i); return; }
  const int r = (color >> 16) & 255, g = (color >> 8) & 255, b = color & 255;
  for (int i = 0; i < 256; i++) {
    const int f = s_sin8[i];                           // 0..255
    const int w = (f > 215) ? (f - 215) * 3 : 0;       // crete : tire vers le blanc
    int rr = r * f / 255 + w, gg = g * f / 255 + w, bb = b * f / 255 + w; if (rr > 255) rr = 255; if (gg > 255) gg = 255; if (bb > 255) bb = 255;
    pal[i] = display->color565((uint8_t)(rr / 2), (uint8_t)(gg / 2), (uint8_t)(bb / 2));
  }
}
static inline uint16_t decoPlasmaAt(int x, int y, const uint16_t *pal)
{
  const int v1 = s_sin8[(x * s_pl.kx + (int)(s_pl.p[0] >> 8)) & 255];
  const int v2 = s_sin8[(y * s_pl.ky + (int)(s_pl.p[1] >> 8)) & 255];
  const int v3 = s_sin8[((x + y) * s_pl.kd + (int)(s_pl.p[2] >> 8)) & 255];
  const int ddx = x - s_pl.cx, ddy = (y - s_pl.cy) * 3;
  const int v4 = s_sin8[((int)sqrtf((float)(ddx * ddx + ddy * ddy)) * 3 + (int)(s_pl.p[3] >> 8)) & 255];
  return pal[(((v1 + v2 + v3 + v4) >> 2) + (int)(s_pl.pal >> 8)) & 255];
}

// ---- themes d'horloge ambiants (ids RETRO_THEME_COUNT .. +3) ----
static inline bool clkBit(const uint8_t *a, int x, int y) { return (a[y * 16 + (x >> 3)] & (0x80 >> (x & 7))) != 0; }
static void clkSetBit(uint8_t *a, int x, int y) { if (x >= 0 && x < 128 && y >= 0 && y < 32) a[y * 16 + (x >> 3)] |= (uint8_t)(0x80 >> (x & 7)); }
static void clkBuildMask(int h, int m)
{
  uint8_t *mk = s_amb.clk.mask, *ol = s_amb.clk.outl; memset(mk, 0, 512); memset(ol, 0, 512);
  const uint8_t lx[5] = {6, 30, 54, 78, 102};
  const char buf[5] = {(char)('0' + h / 10), (char)('0' + h % 10), ':', (char)('0' + m / 10), (char)('0' + m % 10)};
  for (int ci = 0; ci < 5; ci++) {
    int idx = -1; for (int i = 0; i < 11; i++) if (font_chars[i] == buf[ci]) { idx = i; break; }
    if (idx < 0) continue;
    uint8_t rows[7]; memcpy_P(rows, font5x7[idx], 7);
    for (int row = 0; row < 7; row++) for (int col = 0; col < 5; col++) if (rows[row] & (0x10 >> col))
      for (int dy = 0; dy < 4; dy++) for (int dx = 0; dx < 4; dx++) clkSetBit(mk, lx[ci] + col * 4 + dx, 2 + row * 4 + dy);
  }
  for (int y = 0; y < 32; y++) for (int x = 0; x < 128; x++) if (clkBit(mk, x, y))
    for (int dy = -1; dy <= 1; dy++) for (int dx = -1; dx <= 1; dx++) clkSetBit(ol, x + dx, y + dy);   // halo noir de 1 px autour des chiffres
}
static uint16_t s_clkDigit = 0xFFFF;   // couleur des chiffres du theme en cours
static inline void clkPx(int x, int y, uint16_t c)   // ecrit un pixel de fond en respectant les chiffres (blanc) et leur halo (noir)
{
  if (x < 0 || x >= 128 || y < 0 || y >= 32) return;
  display->drawPixel(x, y, clkBit(s_amb.clk.mask, x, y) ? s_clkDigit : (clkBit(s_amb.clk.outl, x, y) ? 0 : c));
}

// ==================================================================
// v300 -- LAVA LAMP (ambiance 8 et theme d'horloge 14) : un bassin de cire au fond d'un bac d'huile coloree ; des blobs de cire, chauffes en bas, montent en etirant une
// « queue » (chapelet de perles = excroissance elastique) puis se pincent, refroidissent en haut et retombent se fondre dans le bassin. TEMPERATURE GLOBALE tg (0 -> 1) :
// plus l'huile chauffe, plus la cire est molle et elastique (flottabilite plus forte, excroissances plus hautes avant rupture, pincements plus frequents). Rendu : champ de metaballs
// calcule ligne par ligne (aucun tampon d'image) ; huile = fond degrade, cire = degrade bord -> coeur -> blanc.
// ==================================================================
static LavaBall *s_lvBalls = nullptr; static int s_lvN = 0;   // v339 : alloue au 1er lavaBuild(), libere par decoScratchRelease() (2,7 Ko de statique en moins)
static void lavaInit(void *Lv, const uint8_t *oil, const uint8_t *wax)   // void * : l'IDE Arduino genere les prototypes avant les structures
{
  LavaSt *L = (LavaSt *)Lv;
  memcpy(L->oil, oil, 3); memcpy(L->wax, wax, 3); L->pool = 0; L->budT = 0;
  for (int i = 0; i < 7; i++) { LavaBlob &b = L->b[i]; b.r = random(22, 64) / 10.0f; b.ax = 10.0f + i * 18.0f + random(-30, 30) / 10.0f; b.x = b.ax; b.y = 29.0f; b.vx = 0; b.vy = 0; b.T = random(2, 15) / 100.0f; b.att = true; b.alive = true; }
}
// v309 -- MASSE : la taille r d'un blob (masse ~ r^2) change : deux blobs libres qui se touchent FUSIONNENT (masses additionnees, quantite de mouvement et temperature moyennees) ;
// un gros blob MONTE plus lentement (portance / traînee ~ r^-0,8) mais REDESCEND plus vite (poids ~ r^0,8) ; un blob qui retombe dans le bassin s'y FOND (le bassin grossit) ;
// de nouveaux petits blobs naissent ensuite du bassin chaud (le bassin maigrit d'autant).
static void lavaStep(void *Lv, float tg, float t)
{
  LavaSt *L = (LavaSt *)Lv;
  const float Lmax = 8.0f + 20.0f * tg;
  const float act = (tg - 0.15f) / 0.5f < 0.0f ? 0.0f : ((tg - 0.15f) / 0.5f > 1.0f ? 1.0f : (tg - 0.15f) / 0.5f);   // huile froide = cire figee, fonte progressive
  for (int i = 0; i < 7; i++) {
    LavaBlob &b = L->b[i]; if (!b.alive) continue;
    const float rr = b.r / 4.0f, inv = 1.0f / rr, up = powf(rr, -0.8f), down = powf(rr, 0.8f);
    if (b.y > 24.0f) b.T += 0.010f * (0.1f + tg) * (0.2f + tg) * inv; else if (b.y < 9.0f) b.T -= 0.014f * inv; else b.T -= 0.0012f * inv;   // chauffe en bas, refroidit en haut : un gros blob a plus d'inertie thermique
    if (b.T > 1) b.T = 1; if (b.T < 0) b.T = 0;
    const float bf = b.T - 0.45f, K = 0.0066f * (0.4f + 1.1f * tg) * act;
    float ay = (bf > 0) ? -bf * K * up : -bf * 0.35f * K * down;   // montee : plus lente si gros ; descente : plus rapide si gros
    float ax = 0.0025f * sinf(0.35f * t + i * 1.7f) * act;
    if (b.att) {   // excroissance : rappel elastique vers l'ancrage dans le bassin
      const float dx = b.ax - b.x, dy = 33.0f - b.y, d = sqrtf(dx * dx + dy * dy) + 1e-3f, st = d - 3.0f;
      if (st > 0) { ax += 0.00034f * st * dx / d; ay += 0.00034f * st * dy / d; }
      if (d > Lmax || (b.T > 0.9f && tg > 0.45f && d > 7.0f && random(0, 1000) < 2)) b.att = false;       // la queue se pince : le blob se detache
    } else {
      for (int j = 0; j < 7; j++) if (j != i && L->b[j].alive && !L->b[j].att) { const LavaBlob &o = L->b[j]; const float dx = o.x - b.x, dy = o.y - b.y, d = sqrtf(dx * dx + dy * dy) + 1e-3f; if (d < 11.0f) { ax += 0.0004f * dx / d; ay += 0.0004f * dy / d; } }
      if (b.y > 27.5f && b.vy >= 0) { L->pool += b.r * b.r * 0.06f; if (L->pool > 3.5f) L->pool = 3.5f; b.alive = false; continue; }   // retombe : se FOND dans le bassin (qui grossit)
    }
    const float dmp = 0.82f + 0.14f * tg;   // cire froide = tres visqueuse (amortissement fort), plus fluide en chauffant
    b.vx = (b.vx + ax) * dmp; b.vy = (b.vy + ay) * dmp; b.x += b.vx; b.y += b.vy;
    if (b.x < 4) { b.x = 4; b.vx = fabsf(b.vx) * 0.5f; } else if (b.x > 124) { b.x = 124; b.vx = -fabsf(b.vx) * 0.5f; }
    if (b.y < 3) { b.y = 3; b.vy = fabsf(b.vy) * 0.3f; } else if (b.y > 30) { b.y = 30; b.vy = -fabsf(b.vy) * 0.3f; }
  }
  for (int i = 0; i < 7; i++) for (int j = i + 1; j < 7; j++) {   // fusions : deux blobs libres qui se touchent
    LavaBlob &p = L->b[i], &q = L->b[j];
    if (!p.alive || !q.alive || p.att || q.att) continue;
    const float dx = q.x - p.x, dy = q.y - p.y;
    if (dx * dx + dy * dy < 0.5625f * (p.r + q.r) * (p.r + q.r)) {   // distance < 0,75 (r1 + r2)
      const float mp = p.r * p.r, mq = q.r * q.r, m = mp + mq;
      p.x = (p.x * mp + q.x * mq) / m; p.y = (p.y * mp + q.y * mq) / m; p.vx = (p.vx * mp + q.vx * mq) / m; p.vy = (p.vy * mp + q.vy * mq) / m; p.T = (p.T * mp + q.T * mq) / m;
      p.r = sqrtf(m); if (p.r > 9.0f) p.r = 9.0f; q.alive = false;
    }
  }
  if (tg > 0.25f && --L->budT <= 0) {   // naissance d'un petit blob depuis le bassin chaud (toutes les 6 a 15 s)
    L->budT = (float)random(200, 500);
    for (int i = 0; i < 7; i++) if (!L->b[i].alive) {
      LavaBlob &b = L->b[i]; b.r = random(22, 40) / 10.0f; b.ax = (float)random(10, 118); b.x = b.ax; b.y = 29.0f; b.vx = 0; b.vy = 0; b.T = random(10, 30) / 100.0f; b.att = true; b.alive = true;
      L->pool -= b.r * b.r * 0.06f; if (L->pool < 0) L->pool = 0; break;
    }
  }
}static void lavaAdd(float x, float y, float rv) { if (s_lvBalls && s_lvN < 170) { LavaBall &q = s_lvBalls[s_lvN++]; q.R = rv * 1.57f; q.R2 = q.R * q.R; q.x = x; q.y = y; } }
static void lavaBuild(const void *Lv, float tg, float t)
{
  const LavaSt *L = (const LavaSt *)Lv;
  if (!s_lvBalls) s_lvBalls = (LavaBall *)malloc(170 * sizeof(LavaBall));
  s_lvN = 0; if (!s_lvBalls) return;   // pas de tas : champ vide plutot qu'un plantage
  for (int xk = 0; xk <= 128; xk += 10) lavaAdd((float)xk, 34.2f - 1.2f * tg * sinf(0.7f * t + xk * 0.15f), 7.0f + L->pool * 0.5f);   // bassin de cire (ondule quand il chauffe)
  for (int i = 0; i < 7; i++) {
    const LavaBlob &b = L->b[i]; if (!b.alive) continue;
    { const float rr = b.r * (0.95f + 0.25f * tg), vs = sqrtf(b.vx * b.vx + b.vy * b.vy);   // v306c : blobs DEFORMABLES : tete + 2 lobes qui tournent lentement, etirement le long du mouvement, respiration
      const float br = 1.0f + 0.16f * sinf(t * 0.6f + i * 2.1f) * (0.3f + tg), ang = t * 0.28f + i * 1.9f, lob = rr * (0.45f + 0.35f * tg);
      lavaAdd(b.x, b.y, rr * br); lavaAdd(b.x, b.y, rr * br);
      lavaAdd(b.x + cosf(ang) * lob, b.y + sinf(ang) * lob * 0.8f, rr * 0.62f); lavaAdd(b.x - cosf(ang * 0.8f + 1.0f) * lob, b.y - sinf(ang * 0.8f + 1.0f) * lob * 0.8f, rr * 0.55f);
      if (!b.att && vs > 0.015f) { const float k = (vs * 55.0f > rr * 1.4f) ? rr * 1.4f : vs * 55.0f; lavaAdd(b.x - b.vx / vs * k, b.y - b.vy / vs * k, rr * 0.7f); lavaAdd(b.x + b.vx / vs * k * 0.5f, b.y + b.vy / vs * k * 0.5f, rr * 0.6f); } }
    if (!b.att) continue;
    const float dx = b.x - b.ax, dy = b.y - 33.0f, d = sqrtf(dx * dx + dy * dy);
    if (d <= 5.0f) continue;
    int n = (int)(d / 3.0f); if (n > 9) n = 9;
    const float pinch = 1.0f - 0.30f * (d / (8.0f + 20.0f * tg) > 1.0f ? 1.0f : d / (8.0f + 20.0f * tg));
    for (int k = 1; k <= n; k++) {   // perles de la queue : plus fines vers le milieu, ondulantes
      const float u = k / (n + 1.0f);
      lavaAdd(b.ax + dx * u + sinf(u * 3.14159f) * 1.2f * sinf(t * 0.9f + i), 33.0f + dy * u, b.r * (0.42f + 0.40f * (1.0f - u)) * pinch);
    }
  }
}
static void lavaRow(int y, uint8_t *lv)   // champ de la ligne y (x 0..127) -> lv[x] = champ x 100 (0..255)
{
  float f[128]; memset(f, 0, sizeof(f));
  const float yy = y + 0.5f;
  for (int k = 0; k < s_lvN; k++) {
    const LavaBall &q = s_lvBalls[k];
    const float dy = yy - q.y, dy2 = dy * dy;
    if (dy2 >= q.R2) continue;
    int x0 = (int)(q.x - q.R); if (x0 < 0) x0 = 0; int x1 = (int)(q.x + q.R) + 1; if (x1 > 127) x1 = 127;
    for (int x = x0; x <= x1; x++) { const float dx = x + 0.5f - q.x, d2 = dx * dx + dy2; if (d2 < q.R2) { const float w = 1.0f - d2 / q.R2; f[x] += w * w; } }
  }
  for (int x = 0; x < 128; x++) { const int v = (int)(f[x] * 100.0f); lv[x] = (uint8_t)(v > 255 ? 255 : v); }
}
static uint16_t lavaColor(const void *Lv, int y, int f)
{
  const LavaSt *L = (const LavaSt *)Lv;
  const int ok = 30 + (y * 55) / 31;   // huile : degrade, sombre en haut, plus lumineux en bas (%)
  int r = L->oil[0] * ok / 100, g = L->oil[1] * ok / 100, b = L->oil[2] * ok / 100;
  if (f >= 32) {
    const int a = (f < 44) ? (f - 32) * 100 / 12 : 100;                  // bord anticrenele
    int t = (f > 44) ? ((f - 44) > 100 ? 100 : (f - 44)) : 0;            // coeur 0..100
    const int wh = (t > 70) ? (t - 70) * 2 : 0;                          // coeur tire vers le blanc
    int wr = L->wax[0] * (55 + 45 * t / 100) / 100 + wh, wg = L->wax[1] * (55 + 45 * t / 100) / 100 + wh, wb = L->wax[2] * (55 + 45 * t / 100) / 100 + wh;
    if (wr > 255) wr = 255; if (wg > 255) wg = 255; if (wb > 255) wb = 255;
    r = (r * (100 - a) + wr * a) / 100; g = (g * (100 - a) + wg * a) / 100; b = (b * (100 - a) + wb * a) / 100;
  }
  return display->color565((uint8_t)r, (uint8_t)g, (uint8_t)b);
}
// couleur d'huile « complementaire sombre » d'une cire (theme d'horloge : une seule couleur d'animation)
static void lavaOilFromWax(const uint8_t *wax, uint8_t *oil) { for (int i = 0; i < 3; i++) oil[i] = (uint8_t)((255 - wax[i]) * 30 / 100 + 6); }
static void decoClockAmbient(int kind, int h, int m, unsigned long ms)
{
  static unsigned long lastMs = 0xFFFFFFFFUL, lastStep = 0; static int lastKind = -1, lastMin = -1, lastHour = -1;
  static unsigned gens = 0;
  uint8_t *st = s_amb.clk.state;
  uint16_t *pal = (uint16_t *)st;
  AmbRain *rn = (AmbRain *)st; AmbStar *stars = (AmbStar *)st; uint8_t (*life)[512] = (uint8_t (*)[512])st;
  static int lifeCur = 0; static unsigned long lavaT0 = 0;
  static uint16_t lifeCol = 0, rainHead = 0, rainMid = 0, rainTail = 0, lastVer = 0xFFFF; static uint8_t aR = 255, aG = 255, aB = 255;   // v294 : couleurs de l'animation en cours
  const bool fresh = (ms < lastMs) || (kind != lastKind);
  const bool timeChanged = (h != lastHour) || (m != lastMin);
  lastMs = ms;
  auto lget = [&](int b, int x, int y) -> int { x &= 127; y &= 31; const int i = y * 128 + x; return (life[b][i >> 3] >> (i & 7)) & 1; };
  auto lput = [&](int b, int x, int y, int v) { const int i = y * 128 + x; if (v) life[b][i >> 3] |= (uint8_t)(1 << (i & 7)); else life[b][i >> 3] &= (uint8_t)~(1 << (i & 7)); };
  auto style = [&]() {   // v294 : couleurs d'animation et de chiffres (personnalisees ou d'origine)
    static const uint8_t DDEF[5][3] = {{255, 255, 255}, {255, 255, 255}, {255, 230, 120}, {200, 255, 200}, {255, 255, 255}};
    static const uint8_t ADEF[5][3] = {{255, 64, 160}, {0, 190, 60}, {255, 255, 255}, {0, 200, 40}, {255, 110, 0}};
    const int32_t ac = clockAnimCol[kind], dc = clockDigitCol[kind];
    uint8_t dr = DDEF[kind][0], dg = DDEF[kind][1], db = DDEF[kind][2];
    if (dc >= 0) { dr = (dc >> 16) & 255; dg = (dc >> 8) & 255; db = dc & 255; }
    s_clkDigit = display->color565(dr, dg, db);
    aR = ADEF[kind][0]; aG = ADEF[kind][1]; aB = ADEF[kind][2];
    if (ac >= 0) { aR = (ac >> 16) & 255; aG = (ac >> 8) & 255; aB = ac & 255; }
    lifeCol  = display->color565(aR, aG, aB);
    rainHead = display->color565(aR + (255 - aR) * 3 / 4, aG + (255 - aG) * 3 / 4, aB + (255 - aB) * 3 / 4);
    rainMid  = display->color565(aR, aG, aB);
    rainTail = display->color565(aR * 55 / 100, aG * 55 / 100, aB * 55 / 100);
    if (kind == 0) decoPlasmaPalette(pal, ac);
    if (kind == 4) { LavaSt *LL = (LavaSt *)st; LL->wax[0] = aR; LL->wax[1] = aG; LL->wax[2] = aB; lavaOilFromWax(LL->wax, LL->oil); }   // v300 : couleur d'animation = cire, huile = complementaire sombre
  };
  auto repaint = [&]() {   // fond complet + chiffres (au demarrage et a chaque minute)
    for (int y = 0; y < 32; y++) for (int x = 0; x < 128; x++) {
      uint16_t c = 0; if (kind == 1 && lget(lifeCur, x, y)) c = lifeCol;
      clkPx(x, y, c);
    }
  };
  if (fresh) {
    lastKind = kind; lastHour = h; lastMin = m; lastStep = 0; gens = 0;
    clkBuildMask(h, m);
    lastVer = g_clkColorVer;
    display->clearScreen();
    if (kind == 0) decoPlasmaInit(pal);
    else if (kind == 1) { lifeCur = 0; memset(life[0], 0, 512); for (int y = 0; y < 32; y++) for (int x = 0; x < 128; x++) if (random(0, 100) < 28) lput(0, x, y, 1); }
    else if (kind == 2) { for (int i = 0; i < 48; i++) { stars[i].x = random(-640, 640) / 10.0f; stars[i].y = random(-160, 160) / 10.0f; stars[i].z = random(30, 100) / 10.0f; stars[i].px = -1; stars[i].py = -1; } }
    else if (kind == 4) { static const uint8_t o0[3] = {40, 10, 80}, w0[3] = {255, 110, 0}; lavaInit((LavaSt *)st, o0, w0); lavaT0 = ms; }
    else { for (int x = 0; x < 128; x++) { rn->head[x] = -(int)random(0, 40); rn->len[x] = (uint8_t)random(6, 14); rn->spd[x] = (uint8_t)random(1, 3); } }
    style();
    repaint();
    return;
  }
  if (g_clkColorVer != lastVer) { lastVer = g_clkColorVer; style(); display->clearScreen(); repaint(); }   // v294 : changement de couleur en direct
  if (timeChanged) { lastHour = h; lastMin = m; clkBuildMask(h, m); display->clearScreen(); repaint(); }
  if (kind == 0) {   // plasma : toute l'image est reecrite a chaque image (chiffres et halo compris : un seul ecriture par pixel)
    if (ms - lastStep < 33) return; lastStep = ms;
    decoPlasmaStep();
    for (int y = 0; y < 32; y++) for (int x = 0; x < 128; x++) clkPx(x, y, decoPlasmaAt(x, y, pal));
  } else if (kind == 1) {   // jeu de la vie : une generation toutes les 120 ms ; seuls les changements sont dessines
    if (ms - lastStep < 120) return; lastStep = ms; gens++;
    const int nx = 1 - lifeCur; int changes = 0;
    for (int y = 0; y < 32; y++) for (int x = 0; x < 128; x++) {
      const int n = lget(lifeCur, x - 1, y - 1) + lget(lifeCur, x, y - 1) + lget(lifeCur, x + 1, y - 1) + lget(lifeCur, x - 1, y) + lget(lifeCur, x + 1, y) + lget(lifeCur, x - 1, y + 1) + lget(lifeCur, x, y + 1) + lget(lifeCur, x + 1, y + 1);
      const int old = lget(lifeCur, x, y), v = old ? (n == 2 || n == 3) : (n == 3);
      lput(nx, x, y, v);
      if (v != old) { clkPx(x, y, v ? lifeCol : 0); changes++; }
    }
    lifeCur = nx;
    if (changes < 6 || gens >= 400) { gens = 0; memset(life[lifeCur], 0, 512); for (int y = 0; y < 32; y++) for (int x = 0; x < 128; x++) if (random(0, 100) < 28) lput(lifeCur, x, y, 1); display->clearScreen(); repaint(); }
  } else if (kind == 2) {   // etoiles : filent derriere les chiffres
    if (ms - lastStep < 35) return; lastStep = ms;
    for (int i = 0; i < 48; i++) {
      AmbStar &s = stars[i];
      if (s.px >= 0) clkPx(s.px, s.py, 0);
      s.z -= 0.12f;
      bool respawn = (s.z <= 0.4f);
      int px = 0, py = 0;
      if (!respawn) { px = 64 + (int)(s.x / s.z * 8.0f); py = 16 + (int)(s.y / s.z * 8.0f); respawn = (px < 0 || px >= 128 || py < 0 || py >= 32); }
      if (respawn) { s.x = random(-640, 640) / 10.0f; s.y = random(-160, 160) / 10.0f; s.z = random(30, 100) / 10.0f; s.px = -1; s.py = -1; continue; }
      int b = (int)(255.0f * (1.0f - s.z / 10.0f)); if (b < 40) b = 40;
      clkPx(px, py, display->color565(aR * b / 255, aG * b / 255, aB * b / 255)); s.px = (int16_t)px; s.py = (int16_t)py;
    }
  } else if (kind == 4) {   // lava lamp : toute l'image est reecrite a chaque image (un seul ecriture par pixel) ; temperature : 15 % -> 100 % en 40 s
    if (ms - lastStep < 33) return; lastStep = ms;
    LavaSt *LL = (LavaSt *)st; const float t = (ms - lavaT0) / 1000.0f, tg = (t < 6.0f) ? 0.0f : ((t - 6.0f) > 40.0f ? 1.0f : (t - 6.0f) / 40.0f);
    lavaStep(LL, tg, t); lavaBuild(LL, tg, t);
    uint8_t lv[128];
    for (int y = 0; y < 32; y++) { lavaRow(y, lv); for (int x = 0; x < 128; x++) clkPx(x, y, lavaColor(LL, y, lv[x])); }
  } else {   // pluie : traînees vertes derriere les chiffres
    if (ms - lastStep < 45) return; lastStep = ms; static unsigned tick = 0; tick++;
    for (int x = 0; x < 128; x++) {
      if (rn->spd[x] == 1 && (tick & 1)) continue;
      const int y = ++rn->head[x];
      if (y >= 0 && y < 32)         clkPx(x, y, rainHead);
      if (y - 1 >= 0 && y - 1 < 32) clkPx(x, y - 1, rainMid);
      if (y - 3 >= 0 && y - 3 < 32) clkPx(x, y - 3, rainTail);
      const int e = y - rn->len[x];
      if (e >= 0 && e < 32) clkPx(x, e, 0);
      if (e > 32) { rn->head[x] = -(int)random(0, 30); rn->len[x] = (uint8_t)random(6, 14); rn->spd[x] = (uint8_t)random(1, 3); }
    }
  }
}

static const char *clockThemeName(int i)
{
  static const char *extra[5] = {"Plasma", "Life", "Stars", "Rain", "Lava"};
  return (i < RETRO_THEME_COUNT) ? retroThemeNames[i] : extra[i - RETRO_THEME_COUNT];
}
static void clockDrawTheme(int theme, int h, int m, int s, unsigned long ms)
{
  if (theme >= RETRO_THEME_COUNT) decoClockAmbient(theme - RETRO_THEME_COUNT, h, m, ms);
  else drawRetroClockTheme(theme, h, m, s, ms);
}

// v262 -- tirage d'un theme d'horloge parmi ceux COCHES (clockThemeMask) ; aucun theme coche (masque nul) = tous ; evite de retirer `prev` s'il y a un autre choix.
static int pickClockTheme(int prev)
{
  int allowed[16]; int n = 0;
  for (int i = 0; i < CLOCK_THEME_TOTAL && i < 16; i++) if (clockThemeMask & (1 << i)) allowed[n++] = i;
  if (n == 0) { for (int i = 0; i < CLOCK_THEME_TOTAL && i < 16; i++) allowed[n++] = i; }
  // v264 -- memoire du dernier theme tire, valable d'une session d'horloge a l'autre : la rotation interne de
  // showClock() ne se declenche jamais (periode = duree de la session), donc le « pas deux fois le meme
  // d'affilee » ne jouait pas entre deux affichages successifs de l'horloge.
  static int s_lastDrawn = -1;
  if (prev < 0) prev = s_lastDrawn;
  int t;
  if (n == 1) t = allowed[0];
  else { do { t = allowed[random(0, n)]; } while (t == prev); }
  s_lastDrawn = t;
  return t;
}

static bool showClock(int forceTheme)
{
  // v179 -- BUG REEL trouve par lecture du code (retour utilisateur : gel
  // constate sur l'ecran horloge, ne quitte qu'apres plus de 10s malgre une
  // vraie navigation reprise -- "le mode horloge cede la place a MQTT comme
  // le mode playlist", confirmant le MEME defaut deja identifie/corrige
  // v177 pour MODE_PLAYLIST/MODE_GIF : les 3 boucles bloquantes de cette
  // fonction verifient hasPendingMqttCommand() mais n'appellent JAMAIS
  // handleUdpCommand() -- aucun nouveau paquet UDP n'est donc jamais lu
  // PENDANT toute la duree de l'horloge (clockDuration, 8s par defaut),
  // laissant hasPendingMqttCommand() aveugle a toute commande arrivee APRES
  // l'entree dans cette fonction. La sortie n'arrive alors qu'au terme
  // naturel (clockDuration), jamais plus tot -- exactement le symptome
  // rapporte. Meme fix attenue que v177 : handleUdpCommand() au plus 1x/75ms,
  // partage entre les 3 boucles (une seule horloge active a la fois, pas de
  // risque de concurrence entre elles).
  unsigned long s_lastUdpPollInClockMs = 0;
  const unsigned long UDP_POLL_IN_CLOCK_MS = 75;
  bool previewMode = (forceTheme != -2);
  if (!previewMode) {
    if (!clockEnabled && !g_clockForce) return true;   // v269 : g_clockForce = action « horloge seule » du bouton
  } else {
    // v75 -- reset defensif : evite qu'un g_clockPreviewAbort pose par un
    // "Reprendre DMD" precedent (deja consomme ou arrive apres coup, sans
    // preview actif a interrompre a ce moment-la) ne fasse avorter CETTE
    // NOUVELLE preview des sa 1ere iteration.
    g_clockPreviewAbort = false;
  }
  // v73 fix (2e bug trouve au 1er test materiel post-v73) : ce garde
  // g_sdOpInProgress (herite du comportement normal hors preview, ou il
  // sert a ne pas afficher l'horloge par-dessus l'ecran de pause web) sortait
  // ICI avant meme de choisir un theme des que previewMode est actif -- or
  // g_sdOpInProgress est TOUJOURS vrai en mode preview (c'est justement la
  // page Horloge, web ouverte, qui vient de le demander) : ecran noir/vide
  // garanti a 100%, confirme par le log serie ("[CLOCK] preview theme=X"
  // affiche cote appelant mais jamais "[CLOCK] Start retro theme=" plus bas,
  // preuve du retour immediat ici). Les 3 autres occurrences de ce meme
  // garde plus bas dans cette fonction (banniere de nom x2 + boucle
  // principale) ont le meme probleme et sont corrigees pareil : en
  // previewMode, seul hasPendingMqttCommand() (nouvelle selection ou "stop")
  // doit interrompre l'affichage, comme deja documente en tete de fonction.
  if (!previewMode && g_sdOpInProgress) return true;

  // Choisir le theme
  int themeSource = previewMode ? forceTheme : clockTheme;
  currentTheme = (themeSource >= 0 && themeSource < CLOCK_THEME_TOTAL)
                  ? themeSource
                  : pickClockTheme(-1);   // v262 -- tirage limite aux themes coches
  themeStartMs = millis();

  clockVisible = true;
  clockStartMs = millis();
  lastClockMs = clockStartMs;

  // Afficher brievement le nom du theme
  display->fillRect(0, 0, 128, 32, 0);
  display->setTextSize(1);
  display->setTextColor(display->color565(255,255,255));
  int tx = (128 - strlen(clockThemeName(currentTheme)) * 6) / 2;
  if (tx < 0) tx = 0;
  display->setCursor(tx, 12);
  display->print(clockThemeName(currentTheme));
  {
    unsigned long nameEnd = millis() + 800UL;
    while (millis() < nameEnd) {
      if (!previewMode && webServer && webServer->hasPendingClient()) { clockVisible = false; return true; }   // v349 : requete web en attente -> on cede la place (voir decoStop)
      handleWebConfig();
      yield();
      // v179 -- voir commentaire complet en tete de fonction.
      { unsigned long nowPollC=millis(); if(nowPollC-s_lastUdpPollInClockMs>=UDP_POLL_IN_CLOCK_MS && ESP.getFreeHeap()>=UDP_POLL_IN_WAIT_MIN_HEAP){s_lastUdpPollInClockMs=nowPollC;handleUdpCommand();} }
      if (!previewMode && g_sdOpInProgress) { // v73 fix, voir plus haut
        clockVisible = false;
        return true;
      }
      if (previewMode && g_clockPreviewAbort) { // v75, voir webDmdResume()
        g_clockPreviewAbort = false;
        Serial.println("[CLOCK] preview interrupted by DMD resume");
        clockVisible = false;
        return true;
      }
      if (hasPendingMqttCommand()) {
        clockVisible = false;
        return true;
      }
      delay(1);
    }
  }
  display->clearScreen();

  Serial.println("[CLOCK] Start retro theme=" + String(clockThemeName(currentTheme)) + " id=" + String(currentTheme));

  unsigned long endMs = clockStartMs + ((unsigned long)clockDuration * 1000UL);
  while (previewMode || millis() < endMs) {
    if (!previewMode && webServer && webServer->hasPendingClient()) { clockVisible = false; return true; }   // v349 : requete web en attente -> on cede la place (voir decoStop)
    handleWebConfig();
    yield();
    // v179 -- voir commentaire complet en tete de fonction.
    { unsigned long nowPollC=millis(); if(nowPollC-s_lastUdpPollInClockMs>=UDP_POLL_IN_CLOCK_MS && ESP.getFreeHeap()>=UDP_POLL_IN_WAIT_MIN_HEAP){s_lastUdpPollInClockMs=nowPollC;handleUdpCommand();} }

    // Interruption si page web ouverte (v73 : jamais en previewMode, ou
    // g_sdOpInProgress est en permanence vrai -- voir garde en tete de
    // fonction)
    if (!previewMode && g_sdOpInProgress) {
      Serial.println("[CLOCK] Interrupted by web page");
      clockVisible = false;
      return true;
    }

    // v75 -- "Reprendre DMD" clique pendant cet apercu (voir webDmdResume()
    // et le commentaire complet a la declaration de g_clockPreviewAbort).
    // resumePlaylist() a deja ouvert le GIF/mis a jour currentMode a ce
    // stade -- on se contente de sortir SANS y toucher.
    if (previewMode && g_clockPreviewAbort) {
      g_clockPreviewAbort = false;
      Serial.println("[CLOCK] preview interrupted by DMD resume");
      clockVisible = false;
      return true;
    }

    // MQTT interruption
    if (hasPendingMqttCommand()) {
      Serial.println("[CLOCK] Interrupted by MQTT");
      clockVisible = false;
      return true;
    }

    // Changement de theme si random. Le garde-fou sur endMs evite qu'une
    // rotation se declenche dans les derniers instants de la session: comme
    // themeStartMs et clockStartMs demarrent quasi en meme temps, sans lui
    // la bannière de nom (800ms) se declenchait juste avant la sortie du
    // clock, donnant l'impression a tort d'un nom affiche "a la sortie".
    if (!previewMode && clockTheme == -1 && (millis() - themeStartMs) >= ((unsigned long)clockDuration * 1000UL)
        && (long)(endMs - millis()) > 800) {
      int prevTheme = currentTheme;
      currentTheme = pickClockTheme(prevTheme);   // v262 -- tirage limite aux themes coches
      themeStartMs = millis();

      // Afficher le nouveau nom
      display->fillRect(0, 0, 128, 32, 0);
      display->setTextSize(1);
      display->setTextColor(display->color565(255,255,255));
      int tx2 = (128 - strlen(clockThemeName(currentTheme)) * 6) / 2;
      if (tx2 < 0) tx2 = 0;
      display->setCursor(tx2, 12);
      display->print(clockThemeName(currentTheme));
      {
        unsigned long nameEnd = millis() + 800UL;
        while (millis() < nameEnd) {
          yield();
          // v179 -- voir commentaire complet en tete de fonction (3e sous-boucle, oubliee au 1er passage).
          { unsigned long nowPollC=millis(); if(nowPollC-s_lastUdpPollInClockMs>=UDP_POLL_IN_CLOCK_MS && ESP.getFreeHeap()>=UDP_POLL_IN_WAIT_MIN_HEAP){s_lastUdpPollInClockMs=nowPollC;handleUdpCommand();} }
          if (!previewMode && g_sdOpInProgress) { // v73 fix, voir plus haut
            clockVisible = false;
            return true;
          }
          if (hasPendingMqttCommand()) {
            clockVisible = false;
            return true;
          }
          delay(1);
        }
      }
      display->clearScreen();
    }

    int h, m, s;
    getClockTime(h, m, s);

    // Elapsed time since THIS theme started being shown (not the device's
    // global uptime) — lets a theme play a one-time "opening" sequence
    // (e.g. Pac-Man: he appears alone, then the ghosts join the chase)
    // exactly once per display, then loop normally for the rest of it.
    clockDrawTheme(currentTheme, h, m, s, millis() - themeStartMs);

    delay(10);
    if (hasPendingMqttCommand()) break;
  }

  clockVisible = false;
  display->clearScreen();
  Serial.println("[CLOCK] End display");
  return true;
}

// v104 -- Sous-systeme overlay (score/game_info/achievement) RETIRE
// entierement (test empirique : isoler si le CODE du port hi-score, meme
// desactive/inutilise, contribue a l'instabilite MQTT observee cette
// session -- voir memoire projet). Portait ~500 lignes (enum OverlayType,
// endOverlay()/drawOverlayTextShadowed()/startScoreOverlay()/
// startAchievementOverlay()/startGameInfoOverlay()/advanceOverlay()).

void setup()
{
  brownout_ll_bod_enable(false);     // Desactive BOD (evite reboot intempestifs)
  brownout_ll_intr_enable(false);    // Desactive IRQ BOD
  brownout_ll_reset_config(false, 0, BROWNOUT_RESET_LEVEL_CHIP);
  Serial.begin(115200); delay(1000);

  // v137/v7 -- heartbeatTask() (heartbeat CPU0) supprime avec mqttTask(),
  // voir son commentaire complet plus loin dans ce fichier.

  // v99 -- BUG REEL confirme sur materiel (hash ELF verifie + addr2line,
  // reproduit 2x d'affilee) : crash COMPLETEMENT DIFFERENT de tous les autres
  // de cette session -- pas dans notre code du tout, mais DANS le driver
  // WiFi d'ESP-IDF lui-meme : timer_task() (tache interne esp_timer) ->
  // ieee80211_timer_process()/pp_timer_process() -> wifi_log() (le driver
  // WiFi tente d'ecrire un log DIAGNOSTIQUE INTERNE, ex. avertissement bas
  // niveau) -> esp_log_write() -> ecriture console/UART -> le verrou
  // recursif de stdio doit etre initialise a la premiere utilisation
  // (lock_init_generic()) -> echec (heap trop bas au meme plateau que le
  // reste de cette session, free=5196-5228 observe juste avant) -> abort().
  // Aucun try/catch possible ici (code C d'ESP-IDF, pas d'exceptions C++).
  // Fix : faire taire les logs internes du driver WiFi AVANT toute
  // initialisation WiFi -- si wifi_log() ne tente jamais d'ecrire (filtre
  // par niveau AVANT meme de formater le message), ce chemin de code entier
  // (donc ce crash) n'est plus jamais emprunte. Pratique standard/
  // recommandee en production ESP32 (verbosite driver reduite), aucun risque
  // fonctionnel -- desactive uniquement les logs internes du tag "wifi",
  // pas nos propres Serial.println().
  esp_log_level_set("wifi", ESP_LOG_NONE);

  // v76 -- log de la cause du dernier reset (demande utilisateur, suite a un
  // crash a distance non explique : log serie termine en texte UART
  // corrompu juste avant un "rst:0x1 (POWERON_RESET)" generique du
  // bootloader ROM -- signature typique d'un brownout, MAIS le BOD materiel
  // est desactive juste au-dessus (voir commentaire "evite reboot
  // intempestifs"), donc aucun message clair ne le confirmait). Purement
  // diagnostique -- ne change AUCUN comportement, juste un Serial.println()
  // suppelmentaire au boot. esp_reset_reason() lit un registre RTC distinct
  // du BOD materiel desactive ci-dessus : reste capable de rapporter
  // ESP_RST_PANIC/ESP_RST_TASK_WDT/ESP_RST_INT_WDT/ESP_RST_BROWNOUT dans les
  // cas ou le SDK les detecte par un autre chemin que le BOD bas niveau --
  // meme desactive, si un brownout est assez severe pour etre vu par un
  // autre capteur de tension interne, ce sera visible ici. Si le prochain
  // crash reaffiche encore ESP_RST_POWERON malgre ce log, ce sera la
  // confirmation que le brownout se produit "sous" tout ce que l'ESP32 peut
  // lui-meme observer (cas materiel pur, hors de portee logicielle).
  {
    esp_reset_reason_t rr = esp_reset_reason();
    const char *rrName = "UNKNOWN";
    switch (rr) {
      case ESP_RST_POWERON:   rrName = "POWERON (alimentation/reset externe)"; break;
      case ESP_RST_EXT:       rrName = "EXT (broche reset externe)"; break;
      case ESP_RST_SW:        rrName = "SW (ESP.restart())"; break;
      case ESP_RST_PANIC:     rrName = "PANIC (exception logicielle)"; break;
      case ESP_RST_INT_WDT:   rrName = "INT_WDT (watchdog interruption)"; break;
      case ESP_RST_TASK_WDT:  rrName = "TASK_WDT (watchdog tache -- boucle bloquee)"; break;
      case ESP_RST_WDT:       rrName = "WDT (autre watchdog)"; break;
      case ESP_RST_DEEPSLEEP: rrName = "DEEPSLEEP"; break;
      case ESP_RST_BROWNOUT:  rrName = "BROWNOUT (sous-tension detectee)"; break;
      case ESP_RST_SDIO:      rrName = "SDIO"; break;
      default: break;
    }
    Serial.printf("[BOOT] cause du dernier reset : %s (code=%d)\n", rrName, (int)rr); g_bootReason = String(rrName) + " (code=" + String((int)rr) + ")"; if (rr == ESP_RST_SW && g_rtcRestartMagic == 0xB007CAFEUL) { g_rtcRestartTag[sizeof(g_rtcRestartTag) - 1] = 0; g_bootReason += String(" via ") + g_rtcRestartTag; } g_rtcRestartMagic = 0;
  }
  {
    // v244 -- emplacement OTA en cours et son etat (0=nouveau 1=a verifier 2=valide 3=invalide 4=abandonne 5=indefini)
    const esp_partition_t *rp = esp_ota_get_running_partition();
    esp_ota_img_states_t ost = ESP_OTA_IMG_UNDEFINED;
    if (rp) esp_ota_get_state_partition(rp, &ost);
    Serial.printf("[BOOT] partition=%s etat=%d firmware=%d\n", rp ? rp->label : "?", (int)ost, (int)FW_VERSION_NUM);
  }
#ifdef OTA_CRASH_TEST
  Serial.println("[OTA-TEST] image de test qui plante volontairement 3 s apres le demarrage"); delay(3000); abort();
#endif

  // NVS doit etre explicitement (re)initialisee: apres un flash du merged.bin
  // (bootloader+partitions+app en un bloc), la zone NVS est ecrasee en 0xFF brut
  // par esptool merge_bin (comblement du trou entre partitions.bin et boot_app0.bin).
  // Sans ce nvs_flash_init() + erase de secours, esp_wifi peut echouer a se
  // connecter (NVS non formatee) puis planter (abort() dans lock_init_generic,
  // heap bas) lors du fallback WiFi.mode(WIFI_AP).
  {
    esp_err_t nvsErr = nvs_flash_init();
    if (nvsErr == ESP_ERR_NVS_NO_FREE_PAGES || nvsErr == ESP_ERR_NVS_NEW_VERSION_FOUND)
    {
      nvs_flash_erase();
      nvsErr = nvs_flash_init();
    }
    Serial.printf("[NVS] init: %s\n", esp_err_to_name(nvsErr));
  }

  // Vrai random seed: analogRead(A0) non connecte donne du bruit thermique
  randomSeed(analogRead(A0) * 12345L + micros());
  // Melanger le generateur
  for (int i = 0; i < 10; i++) random(100);
  

  // Heap allocations to reduce BSS (ESP32 DRAM linker limit on .dram0.bss)
  if (!sysCacheKeys)
  {
    sysCacheKeys = (char (*)[32])malloc(sizeof(char[32]) * SYS_CACHE_MAX);
    sysCacheVals = (char*)malloc(SYS_CACHE_MAX);
    sysCacheSlowVals = (char*)malloc(SYS_CACHE_MAX);
    // v137 -- BUCKET_CACHE_MAX (< SYS_CACHE_MAX) : 2592 octets au lieu de
    // 8100, voir changelog v137 en tete de fichier.
    sysCachePerLetterVals = (char (*)[BUCKET_COUNT])malloc(sizeof(char[BUCKET_COUNT]) * BUCKET_CACHE_MAX);
    gamesIdx = (GamesSysIdx*)malloc(sizeof(GamesSysIdx) * GAMES_IDX_MAX);
  }

  if (!sysCacheKeys || !sysCacheVals || !sysCacheSlowVals || !sysCachePerLetterVals || !gamesIdx)
  {
    Serial.println("[MEM] heap alloc failed - halting");
    while (1) { delay(100); yield(); }
  }

  HUB75_I2S_CFG::i2s_pins pins={R1_PIN,G1_PIN,B1_PIN,R2_PIN,G2_PIN,B2_PIN,A_PIN,B_PIN,C_PIN,D_PIN,E_PIN,LAT_PIN,OE_PIN,CLK_PIN};
  HUB75_I2S_CFG mxconfig(PANEL_RES_X,PANEL_RES_Y,PANEL_CHAIN,pins);
  mxconfig.latch_blanking=4; mxconfig.i2sspeed=HUB75_I2S_CFG::HZ_10M;
  mxconfig.min_refresh_rate=60; mxconfig.clkphase=false; mxconfig.double_buff=false;

  display=new MatrixPanel_I2S_DMA(mxconfig);
  display->begin(); display->setBrightness8(screenBrightness); display->clearScreen();
  otaShowPendingResult();   // v244 -- resultat de la mise a jour OTA qui vient de redemarrer le DMD (memoire RTC)

  spiSD.begin(VSPI_SCLK,VSPI_MISO,VSPI_MOSI,SD_CS_PIN);
  if(!SD.begin(SD_CS_PIN,spiSD)){
    showMessage("SD ERROR","NO CARD",display->color565(255,0,0));
    while(1){delay(100);yield();}
  }

  // Partie C (plan cache_master_gifs) -- renomme l'etiquette de volume FAT
  // en "RecalBoxDMD" si elle ne correspond pas deja (carte deplacee
  // frequemment entre le DMD et un PC pour inspection : une etiquette
  // reconnaissable facilite son identification parmi d'autres lecteurs
  // amovibles). f_getlabel()/f_setlabel() (API FatFs bas niveau, deja
  // compilees dans ce core ESP32 -- CONFIG_FATFS_USE_LABEL=y) operent sur
  // le chemin FatFs "0:", distinct du chemin VFS "/sdcard" utilise par
  // SD.begin() -- le volume est deja monte a ce point, aucun demontage/
  // remontage necessaire. Limite FAT classique : 11 caracteres exactement
  // ("RecalBox_DMD", 12, ne rentre pas -- "RecalBoxDMD" retenu, coherent
  // avec le nom de fichier de l'outil PC RecalBoxDMD_tool.py, lui non plus
  // sans underscore entre "Box" et "DMD"). Non bloquant : une erreur
  // quelconque (carte protegee en ecriture, etc.) est juste loguee, ne doit
  // jamais retarder/interrompre le boot.
  // v3 (2026-09-13) -- desactive temporairement pendant le diagnostic de la
  // boucle AP (v205-v208) : f_setlabel() echouait (FR_DISK_ERR) sur l'unite
  // de l'epoque, hypothese que cet echec invalidait le montage FatFs pour le
  // reste de la session. Root cause reelle CONFIRMEE DEPUIS (v208) : bug
  // distinct dans writeConfigFlags() (ecrivait meme apres un echec de
  // lecture), sans rapport avec f_setlabel(). Le FR_DISK_ERR de l'epoque
  // etait du a une carte SD defectueuse (confirme par l'utilisateur), pas au
  // firmware -- reactive.
  {
    char label[34];
    FRESULT flr = f_getlabel("0:", label, NULL);
    String current = (flr == FR_OK) ? String(label) : String("");
    current.trim();
    current.toUpperCase();
    if (current != "RECALBOXDMD") {
      FRESULT fsr = f_setlabel("0:RecalBoxDMD");
      if (fsr == FR_OK) {
        Serial.println("[SD] Etiquette renommee: " + current + " -> RecalBoxDMD");
      } else {
        Serial.println("[SD] Echec renommage etiquette (code FatFs " + String((int)fsr) + "), etiquette actuelle: " + current);
      }
    } else {
      Serial.println("[SD] Etiquette deja correcte (RecalBoxDMD)");
    }
  }

  gif.begin(LITTLE_ENDIAN_PIXELS);

  cfgRecoverAtBoot();   // v318
  {
    File cfg=SD.open("/config.ini");
    Serial.println("[BOOTCFG] config.ini open " + String(cfg ? "OK" : "ECHEC"));
    if(cfg){
      while(cfg.available()){
        String line=cfg.readStringUntil('\n');line.trim();
        if(line.startsWith("WIDGET_")) line = String("DECO_") + line.substring(7);   // v283 : cles renommees WIDGET_* (les anciennes DECO_* restent lues)
        if(line.startsWith("info=")||line.startsWith("info =")){
          String val=line.substring(line.indexOf('=')+1);val.trim();
          showInfo=(val!="0");
        }
        else if(line.startsWith("brightness=")){
          int v=line.substring(line.indexOf('=')+1).toInt();
          if(v>=0&&v<=100)screenBrightness=map(v,0,100,0,255);
        }
        else if(line.startsWith("CLOCK_ENABLED=")){clockEnabled=(line.substring(line.indexOf('=')+1).toInt()!=0); if(!g_decoSeen0)decoMode[0]=clockEnabled?1:0;}   // v269 : migration
        // v104 -- parsing SCORE_ENABLED/SCORE_INTERVAL_SEC/SCORE_DURATION/
        // GAME_INFO_ENABLED/ACHIEVEMENT_ENABLED/GAME_INFO_EVERY_N retire
        // (hi-score port supprime, test empirique rc=-4).
else if(line.startsWith("CLOCK_THEME=")){int s=line.substring(line.indexOf('=')+1).toInt();if(s>=-1&&s<CLOCK_THEME_TOTAL)clockTheme=s;}
else if(line.startsWith("CLOCK_THEMES_MASK=")){int s=line.substring(line.indexOf('=')+1).toInt();if(s==0x3FFF)s=0x7FFF;if(s>0&&s<=0x7FFF)clockThemeMask=s;}   // v300 : 15 themes ; l'ancien « tous » (0x3FFF) devient « tous »   // v262
        // v268 -- decor : options de sequence
        else if(line.startsWith("DECO_AMBC_") && line.length() > 12 && line[11] == '_'){ const int n = line[10] - '0'; String v = line.substring(line.indexOf('=') + 1); v.trim(); if (n >= 1 && n <= 8) decoAmbCol[n][(line[12] == 'b') ? 1 : 0] = hexColor(v); }   // v311
        else if(line.startsWith("DECO_LAVA_OIL=")){ String v=line.substring(line.indexOf('=')+1); v.trim(); decoAmbCol[8][0]=hexColor(v); }   // v300
        else if(line.startsWith("DECO_LAVA_WAX=")){ String v=line.substring(line.indexOf('=')+1); v.trim(); decoAmbCol[8][1]=hexColor(v); }
        else if(line.startsWith("DECO_BG=")){ decoWidgetsOnly = (line.substring(line.indexOf('=')+1).toInt() == 1); }   // v299
        else if(line.startsWith("DECO_TRIGGER=")){ int v=line.substring(line.indexOf('=')+1).toInt(); decoTrigMode=(v==1)?1:0; g_decoSeenTrig=true; }   // v269
        else if(line.startsWith("DECO_MAIN_ORDER=")){ int v=line.substring(line.indexOf('=')+1).toInt(); decoMainOrder=(v==1)?1:0; }
        else if(line.startsWith("DECO_ADD_MODE=")){ int v=line.substring(line.indexOf('=')+1).toInt(); decoAddMode=(v==1)?1:0; }
        else if(line.startsWith("DECO_ADD_COUNT=")){ int v=line.substring(line.indexOf('=')+1).toInt(); if(v>=1&&v<=10)decoAddCount=(uint8_t)v; }
        // v283 -- theme de citations
        else if(line.startsWith("DECO_QTHEME=")){ decoQuoteTheme = quoteSlugList(line.substring(line.indexOf('=')+1)); }
        // v274 -- decor : evenements et style d'ambiance
        else if(line.startsWith("DECO_AMB=")){ int v=line.substring(line.indexOf('=')+1).toInt(); if(v>=0&&v<=8)decoAmbStyle=(uint8_t)v; }
        else if(line.startsWith("DECO_EV_")){
          int eq=line.indexOf('='); int id=line.substring(8,eq).toInt();
          if(eq>0&&id>=1&&id<=DECO_EV_COUNT){ String v=line.substring(eq+1); int a=v.indexOf('|'), b=v.indexOf('|',a+1);
            if(a>0&&b>a){ decoEvName[id-1]=v.substring(0,a); decoEvDate[id-1]=(uint32_t)v.substring(a+1,b).toInt(); decoEvYearly[id-1]=(v.substring(b+1).toInt()!=0)?1:0; } }
        }
        // v273 -- decor : position de l'ephemeride
        else if(line.startsWith("DECO_LAT=")){ decoLat=line.substring(line.indexOf('=')+1).toFloat(); }
        else if(line.startsWith("DECO_LON=")){ decoLon=line.substring(line.indexOf('=')+1).toFloat(); }
        else if(line.startsWith("DECO_PLACE=")){ decoPlace=line.substring(line.indexOf('=')+1); decoPlace.trim(); if(decoPlace.length()>24) decoPlace=decoPlace.substring(0,24); }
        // v267 -- decor : DECO_MODE_n / DECO_DUR_n
        else if(line.startsWith("DECO_MODE_")||line.startsWith("DECO_DUR_")){
          int eq=line.indexOf('='); int us=line.lastIndexOf('_',eq); int id=line.substring(us+1,eq).toInt(); int v=line.substring(eq+1).toInt();
          if(id>=0&&id<DECO_ITEM_COUNT){
            if(line.startsWith("DECO_MODE_")){ if(v>=0&&v<=2){ decoMode[id]=(uint8_t)v; if(id==0){ clockEnabled=(v!=0); g_decoSeen0=true; } } }
            else if(v>=1&&v<=120){ decoDur[id]=(uint8_t)v; if(id==0){ clockDuration=v; g_decoSeen0=true; } }
          }
        }
        // v265 -- bouton physique
        else if(line.startsWith("BTN_ENABLED="))btnEnabled=(line.substring(line.indexOf('=')+1).toInt()!=0);
        else if(line.startsWith("BTN_PIN=")){int s=line.substring(line.indexOf('=')+1).toInt();if(s==0||s==21||s==2||(s>=34&&s<=39))btnPin=s;}   // pins libres seulement (HUB75/SD exclues)
        else if(line.startsWith("BTN_ACT_SHORT=")){int s=line.substring(line.indexOf('=')+1).toInt();if(s>=0&&s<=BTN_ACT_MAX)btnActShort=s;}
        else if(line.startsWith("BTN_ACT_DOUBLE=")){int s=line.substring(line.indexOf('=')+1).toInt();if(s>=0&&s<=BTN_ACT_MAX)btnActDouble=s;}
        else if(line.startsWith("BTN_ACT_LONG=")){int s=line.substring(line.indexOf('=')+1).toInt();if(s>=0&&s<=BTN_ACT_MAX)btnActLong=s;}
        else if(line.startsWith("BTN_ACT_VLONG=")){int s=line.substring(line.indexOf('=')+1).toInt();if(s>=0&&s<=BTN_ACT_MAX)btnActVLong=s;}
        else if(line.startsWith("BTN_LONG_MS=")){int s=line.substring(line.indexOf('=')+1).toInt();if(s>=500&&s<=5000)btnLongMs=s;}
        else if(line.startsWith("BTN_VLONG_MS=")){int s=line.substring(line.indexOf('=')+1).toInt();if(s>=3000&&s<=30000)btnVLongMs=s;}
        else if(line.startsWith("CLOCK_ANIM_")||line.startsWith("CLOCK_DIGIT_")){   // v294
          const int eq=line.indexOf('='); const int sl=line.substring(line.lastIndexOf('_',eq)+1,eq).toInt();
          if(eq>0&&sl>=0&&sl<5){ String v=line.substring(eq+1); v.trim(); const int32_t c=hexColor(v); if(line.startsWith("CLOCK_ANIM_")) clockAnimCol[sl]=c; else clockDigitCol[sl]=c; }
        }
        else if(line.startsWith("CLOCK_COLOR=")){
          String v=line.substring(line.indexOf('=')+1);v.trim();
          if(v.startsWith("#")&&v.length()==7){
            unsigned long cv=strtoul(v.substring(1).c_str(),NULL,16);
            clockNeonR=(cv>>16)&0xFF; clockNeonG=(cv>>8)&0xFF; clockNeonB=cv&0xFF;
            clockNeonCustomColor=true;
          } else {
            clockNeonCustomColor=false;
          }
        }
        else if(line.startsWith("CLOCK_INTERVAL="))clockIntervalGifs=line.substring(line.indexOf('=')+1).toInt();
        else if(line.startsWith("CLOCK_INTERVAL_MIN=")){clockIntervalMin=line.substring(line.indexOf('=')+1).toInt(); if(!g_decoSeenTrig)decoTrigMode=(clockIntervalMin>0)?1:0;}   // v269 : migration
        else if(line.startsWith("CLOCK_DURATION=")){clockDuration=line.substring(line.indexOf('=')+1).toInt(); if(!g_decoSeen0&&clockDuration>=1&&clockDuration<=120)decoDur[0]=(uint8_t)clockDuration;}   // v269 : migration
        else if(line.startsWith("TZ=")){clockTimeZone=line.substring(line.indexOf('=')+1);clockTimeZone.trim();}
        // Lu ICI (v45, demande explicite utilisateur), AVANT loadConfig() --
        // les 3 caches ci-dessous (systemes, default.raw565, jeux) ne servent
        // qu'a l'affichage GIF/MQTT (icones systeme/jeu, image de secours) --
        // JAMAIS utilises pendant le mode config (MQTT bloque par
        // g_sdOpInProgress, aucun GIF ouvert). Sur un boot "reboot cible" dont
        // le seul but est de liberer le heap au plus vite pour un upload, les
        // charger coute du temps ET de la RAM pour rien. loadConfig() (plus
        // bas) relit aussi cette cle -- lecture redondante mais harmless,
        // aucune ecriture entre les deux.
        else if(line.startsWith("force_config_boot="))g_skipPlaylistForConfig=(line.substring(line.indexOf('=')+1).toInt()!=0)||recalboxNativeMode;   // v251 -- || recalboxNativeMode : sinon force_config_boot=0, lu APRES recalbox_native_mode=1, annulait le saut de la playlist
        // v7 - 2026-09-17 - safe-modify - meme lecture EARLY que force_config_boot
        // juste au-dessus (AVANT loadConfig()) -- ce flag pose AUSSI
        // g_skipPlaylistForConfig (meme saut caches jeux/systemes + GIF/playlist,
        // voir vpinball_dmd.h) puisque le mode vpinball a besoin EXACTEMENT du
        // meme heap maximal, juste pour un usage different apres.
        else if(line.startsWith("force_vpinball_boot=")){g_bootForVpinball=(line.substring(line.indexOf('=')+1).toInt()!=0);if(g_bootForVpinball)g_skipPlaylistForConfig=true;}
        // v244 -- mise a jour OTA : meme principe (lecture EARLY, caches sautes pour garder un maximum de tas pour TLS) ; 2 = reinstalle meme si la version publiee n'est pas plus recente.
        else if(line.startsWith("force_ota_boot=")){g_otaForce=line.substring(line.indexOf('=')+1).toInt();g_bootForOta=(g_otaForce!=0);if(g_bootForOta)g_skipPlaylistForConfig=true;}
        // v233 -- mode Recalbox natif : meme chemin de boot que le boot cible vpinball (saut caches/playlist, heap maximal), mais PERMANENT (le flag n'est jamais consomme).
        else if(line.startsWith("recalbox_native_mode=")){recalboxNativeMode=(line.substring(line.indexOf('=')+1).toInt()!=0);if(recalboxNativeMode){g_bootForVpinball=true;g_skipPlaylistForConfig=true;}}
      }
      cfg.close();
    }
  }

  // v8 - 2026-09-17 - safe-modify - BUG REEL trouve suite a un test materiel
  // (retour utilisateur, DMD reste bloque en mode AP) : la consommation de
  // force_vpinball_boot vivait plus bas, dans le bloc g_skipPlaylistForConfig
  // (comme force_config_boot, dont elle copiait le pattern) -- MAIS
  // needWebConfigMode (plus bas, vrai si g_firstBoot OU playlist vide OU
  // recalboxIP vide) fait un `goto start_mqtt_task` AVANT ce bloc, le
  // court-circuitant ENTIEREMENT. Si g_firstBoot est vrai (raison
  // independante, non liee a vpinball) au moment ou un vrai paquet vpinball
  // declenche triggerVpinballBootReboot(), le flag ne serait ALORS JAMAIS
  // consomme -- restant a "1" indefiniment, chaque reboot suivant reprenant
  // le meme chemin needWebConfigMode sans jamais l'effacer : boucle
  // apparente "coince en mode AP" (needWebConfigMode affiche deja l'ecran
  // AP/config, independamment de vpinball). Fix : consommer ICI, tout de
  // suite apres lecture, avant TOUTE branche ulterieure (needWebConfigMode/
  // g_forceApRecovery/g_skipPlaylistForConfig) -- garantit qu'il ne reste
  // jamais bloque, quel que soit le chemin de boot emprunte ensuite.
  if (recalboxNativeMode) { g_bootForVpinball = true; g_skipPlaylistForConfig = true; }   // v251 -- garantie apres la lecture complete de config.ini, quelle que soit la position des lignes (bug reel : la playlist demarrait au boot en mode natif)
  if (g_bootForVpinball && !recalboxNativeMode) writeConfigFlag("force_vpinball_boot", "0"); // v233 -- en mode natif, g_bootForVpinball vient de recalbox_native_mode (permanent), rien a consommer
  if (g_bootForOta) writeConfigFlag("force_ota_boot", "0");   // v244 -- consomme AVANT toute branche : une mise a jour qui echoue ne doit jamais boucler

  showSplashScreen();  // Toujours affichÃ©, indÃ©pendamment de info=
  // v1 - 2026-09-17 - safe-modify - retour utilisateur : aucun affichage
  // pendant le reboot cible mode vpinball, remplace ici les ecrans de statut
  // habituels (bluetooth/WIFI OK/NTP, tous supprimes plus bas pour ce boot
  // precis, voir leurs sites d'appel) par UN SEUL message persistant, visible
  // pendant toute la duree de la connexion (~10-12s).
  if (g_bootForVpinball) showMessage(recalboxNativeMode ? "RECALBOX" : "VPINBALL", recalboxNativeMode ? "Mode natif" : "Connexion...", display->color565(255, 165, 0)); // v233
  if (g_bootForOta) showMessage("MISE A JOUR", "Connexion...", display->color565(255, 165, 0));   // v244
  

  // Charge le cache systÃ¨mes (systems_cache.dat). Si absent, on ne rescanner
  // que si l'utilisateur a info=1. Le script Python Ã©crit dÃ©jÃ  ce fichier.
  if (!g_skipPlaylistForConfig) {
  if(!loadSysDefaultCache()){
    if(showInfo)showMessage("MARQUEE","Indexation...",display->color565(100,100,255));
    buildSysDefaultCache();
  } else {
    Serial.println("[CACHE] utilise .dat existant, pas de scan recusrsif");
  }

  // Precharger le fallback default.raw565 en RAM des le setup
  // (pas au 1er appel de fallback). 8KB, heap dispo.
  ensureDefaultRaw565Cached();
  if (defaultRaw565Cached) Serial.println("[CACHE] default.raw565 en RAM");
  else                     Serial.println("[CACHE] default.raw565 absent");
  sysCacheLoadAttempted = true;
  } else {
    Serial.println("[CACHE] reboot cible mode config -- caches systemes/default.raw565 sautes");
  }

  loadConfig();
  rbNormalizeList();   // v316 : liste de Recalbox + IP active coherentes
  decoMode[6] = 0;     // v321 : widget statistiques retire

  // Pour les systÃ¨mes flags 'L' (lents), games_cache.bin est court-circuitÃ©
  // dans findInGamesCache(). Inutile de le charger pour ces systÃ¨mes.
  // On le charge quand mÃªme pour les systÃ¨mes 'N' qui en ont besoin.
  if (!g_skipPlaylistForConfig) {
  if(!loadGamesIndex())
    Serial.println("[GCACHE] "+gamesCacheFile+" absent");
  else
    Serial.println("[GCACHE] OK - "+String(gamesIdxCount)+" systemes");
  gamesCacheLoadAttempted = true;
  } else {
    Serial.println("[GCACHE] reboot cible mode config -- cache jeux saute");
  }
  Serial.println("[SYSMAX] plafond=" + String(RB_MAX_SYSTEMS) + " systemes en cache=" + String(sysCacheCount) + " index jeux=" + String(gamesIdxCount));
  Serial.println("[BOOT] apres chargement caches, heap libre=" + String(ESP.getFreeHeap()) + " maxalloc=" + String(ESP.getMaxAllocHeap()));

  // Boot silencieux (info=0): le titre (splash) reste affiche, le sablier coin
  // haut-droit se dessine par-dessus jusqu'a la fin du boot (WiFi/NTP).
  if(!showInfo) bootHourglassTick();

  
  // BT avant WiFi: si le Bluetooth est desactive, esp_bt_mem_release() libere
  // ~60 Ko de DRAM reserves au controleur BT. Fait apres le WiFi, ce heap
  // manquait pendant la connexion (ESP_ERR_NO_MEM dans esp_timer_create,
  // ppTask/wifi_sta_connect_internal) et provoquait un abort().
  setupWiFiFromConfig();
  Serial.println("[BOOT] apres setupWiFiFromConfig, heap libre=" + String(ESP.getFreeHeap()) + " maxalloc=" + String(ESP.getMaxAllocHeap()));
  // Attente connexion WiFi puis synchro NTP (ecran masque si info=0, cf initNTP())
  if (showInfo) {
    display->clearScreen();
    display->setTextWrap(false); display->setTextSize(1);
    display->setTextColor(display->color565(200, 200, 200));
    display->setCursor(1, 8); display->print("Brightness: ");
    display->setCursor(1, 20); display->print(String(screenBrightness * 100 / 255) + "%");
    delay(800);
  }
  
  initNTP();
  Serial.println("[BOOT] apres initNTP, heap libre=" + String(ESP.getFreeHeap()) + " maxalloc=" + String(ESP.getMaxAllocHeap()));
  if (g_bootForOta) runOtaUpdate();   // v244 -- ne revient jamais (redemarre toujours) ; voir ota_update.h

  // Entree en mode web config : condition unique (bug corrige 2026-08-05,
  // demande utilisateur -- logique cible en 3 etapes) combinant les 3
  // raisons reelles d'y entrer, la ou elles etaient auparavant eparpillees
  // et incompletes (g_firstBoot seul court-circuitait TOUT le reste via
  // goto, empechant le test playlistName de jamais s'executer tant qu'il
  // etait vrai ; recalboxIP n'etait lui jamais teste comme condition
  // d'entree nulle part dans ce fichier).
  bool needWebConfigMode = (playlistName.length()==0) || (recalboxIP.length()==0) || g_firstBoot;

  // Invite l'utilisateur a ouvrir la page web. Message choisi selon
  // l'etat REEL de connexion (bug corrige 2026-08-05) : ce bloc s'execute
  // apres CHAQUE appel a setupWiFiFromConfig() ci-dessus, donc aussi bien
  // juste apres un repli AP (WiFi.status()!=WL_CONNECTED, deja invite a
  // rejoindre RecalBox-DMD-Config par setupWiFiFromConfig() lui-meme --
  // meme message ici, coherent) QUE juste apres une VRAIE connexion STA
  // reussie (playlist/IP Recalbox manquantes, ou 2e phase du 1er
  // demarrage) -- dans ce dernier cas, "Connectez-vous au WiFi
  // RecalBox-DMD-Config" etait un contresens (ce reseau AP n'existe plus
  // a ce stade, le DMD est deja sur le reseau reel) : utilise le meme
  // message que les autres ecrans "page de configuration" du fichier.
  if (needWebConfigMode) {
    String ip = WiFi.localIP().toString();
    if (ip == "0.0.0.0") ip = WiFi.softAPIP().toString();
    if (ip == "0.0.0.0") ip = "192.168.4.1";
    g_sdOpMsg = (WiFi.status() == WL_CONNECTED) ? trConfigPageMsg() : trConnectWifiMsg();
    g_sdOpSubMsg = trOpenUrl(ip);
    g_sdOpSubMsgColor = 0x07E0;
    g_sdOpInProgress = true;
    currentMode = MODE_CONFIG;
    g_configDmdDirty = true;
    Serial.println("[BOOT] Mode web config - ouvrir http://" + ip);
  }

  mqttCmdMutex=xSemaphoreCreateMutex();
  pendingCmd=MqttCommand(MqttCommand::CMD_NONE,"");
  wifiResetMutex=xSemaphoreCreateMutex(); // v144 -- voir sa declaration
  // plGenStatusMutex/sdAccessMutex retires (2026-08-10) : playlistGenStep()
  // tourne exclusivement dans loop(), plus d'acces concurrent a proteger.
  if (needWebConfigMode) {
    goto start_mqtt_task;
  }

  if (g_forceApRecovery) {
    // Mode secours WiFi (marquee/cmd/wifi_recovery) : setupWiFiFromConfig()
    // a deja positionne l'ecran (g_sdOpMsg/currentMode=MODE_CONFIG) -- sauter
    // le chargement/affichage de la playlist qui l'ecraserait sinon (bug
    // trouve en test reel le 2026-07-21 : le boot continuait tout droit dans
    // showPlaylistInfoScreen()/openNextGif() apres le mode secours, qui
    // remettait currentMode=MODE_PLAYLIST avant meme que l'utilisateur ne
    // voie l'ecran "Mode secours WiFi").
    goto start_mqtt_task;
  }

  if (g_skipPlaylistForConfig) {
    // Reboot demande par triggerWebConfigMode() (web_config.h) pour repartir
    // en mode config avec un maximum de heap disponible -- ne JAMAIS lancer
    // la playlist/ouvrir de GIF sur ce boot precis (chaque GIF ouvert perd
    // durablement quelques Ko de heap via le buffer setvbuf(4096) alloue par
    // SD.open(), jamais recupere avant reboot -- et meme mettre en pause UN
    // SEUL GIF deja ouvert fragmente fortement le heap, confirme en test reel
    // 2026-07-27 puis reconfirme 2026-08-02). Flag consomme immediatement
    // (config.ini remis a "0") pour qu'un reboot normal ulterieur
    // ("Redemarrer") reparte bien en boot playlist standard, pas en boucle
    // sur ce chemin.
    writeConfigFlag("force_config_boot", "0");
    // v8 -- force_vpinball_boot n'est PLUS consomme ici : deplace bien plus
    // tot (juste apres lecture de config.ini, avant needWebConfigMode) --
    // voir le commentaire v8 la-bas pour le bug reel que ce deplacement
    // corrige (flag pouvant rester bloque a "1" si needWebConfigMode
    // court-circuite ce bloc-ci en premier).
    // Charge quand meme l'index playlist (gifCount), SANS jamais ouvrir de
    // GIF ni dessiner l'ecran playlist (showPlaylistInfoScreen()) -- lecture
    // seule d'un fichier .idx deja existant, cout heap negligeable (~7ms
    // mesures en conditions reelles). Sans ca, "Reprendre DMD" (resumePlaylist(),
    // qui ne fait rien si gifCount==0) laissait un ecran noir en sortie de
    // config -- gifCount ne serait sinon jamais initialise sur ce chemin.
    // Si le cache playlist est perime (signature differente), gifCount reste
    // a 0 pour ce boot precis (limite acceptee : cas rare, un vrai reboot
    // normal ulterieur reconstruira le cache comme d'habitude).
    if (playlistName.length() > 0) {
      uint32_t curSig = computeFileHash(playlistSourcePath);
      uint32_t savSig = readSavedSignature();
      if (curSig && curSig == savSig) {
        if (idxFileHandle) idxFileHandle.close();
        idxFileHandle = SD.open(playlistIdxPath, FILE_READ);
        if (idxFileHandle) {
          size_t idxSize = idxFileHandle.size();
          gifCount = (idxSize >= 4) ? (int)(idxSize / 4) : 0;
          if (!playlistRandom) {
            if (seqPlaylistFile) seqPlaylistFile.close();
            seqPlaylistFile = SD.open(playlistCachePath, FILE_READ);
            playIndex = 0;
          }
        }
      }
    }
    // v7 - 2026-09-17 - safe-modify - branche mode vpinball (heap max, voir
    // vpinball_dmd.h) au lieu du mode config habituel, quand ce reboot cible
    // a ete demande par triggerVpinballBootReboot() plutot que par
    // triggerWebConfigMode(). enterVpinballModeFromBoot() alloue le
    // decompresseur zlib pendant que le heap est encore proche de son
    // maximum post-boot -- voir DECISIONS.md pour l'historique complet
    // (tentative precedente de liberer des buffers EN DIRECT, insuffisante).
    // v8 -- garde AJOUTEE : n'entre reellement en mode vpinball que si le
    // WiFi est vraiment connecte (sinon setupVpinballDmd()/vpinballUdp
    // n'ont jamais demarre -- voir leur site d'appel, a l'interieur du
    // if(WiFi.status()==WL_CONNECTED) de setupWiFiFromConfig()). Sans cette
    // garde, un boot vpinball avec WiFi en echec appelait quand meme
    // enterVpinballModeFromBoot(), qui pouvait activer vpinballModeActive
    // (donc suspendre le switch(currentMode) dans loop(), voir sa garde) --
    // masquant l'ecran de secours WiFi/config que ce firmware doit montrer
    // dans ce cas.
    if (g_bootForVpinball && WiFi.status() == WL_CONNECTED)
    {
      enterVpinballModeFromBoot();
    }
    else if (g_bootForVpinball)
    {
      Serial.println("[BOOT] boot cible vpinball demande mais WiFi non connecte -- abandon, mode config normal");
      String ip = WiFi.localIP().toString();
      g_sdOpMsg = trConfigPageMsg();
      g_sdOpSubMsg = trOpenUrl(ip);
      g_sdOpSubMsgColor = 0x07E0;
      g_sdOpInProgress = true;
      currentMode = MODE_CONFIG;
      g_configDmdDirty = true;
    }
    else
    {
      String ip = WiFi.localIP().toString();
      g_sdOpMsg = trConfigPageMsg();
      g_sdOpSubMsg = trOpenUrl(ip);
      g_sdOpSubMsgColor = 0x07E0;
      g_sdOpInProgress = true;
      currentMode = MODE_CONFIG;
      g_configDmdDirty = true;
      Serial.println("[BOOT] Reboot cible mode config (heap max) -> http://" + ip + " gifCount=" + String(gifCount));
    }
    goto start_mqtt_task;
  }

  // Bloc "if(playlistName.length()==0)" retire (bug corrige 2026-08-05) :
  // entierement redondant avec needWebConfigMode ci-dessus, qui couvre
  // deja ce cas (et goto start_mqtt_task AVANT ce point si vrai) --
  // playlistName ne change jamais entre les deux, ce bloc ne pouvait
  // donc plus jamais s'executer.

  {
    Serial.println("[PLAYLIST] sig compute start t=" + String(millis()));
    uint32_t curSig=computeFileHash(playlistSourcePath);
    Serial.println("[PLAYLIST] sig compute done t=" + String(millis()) + " curSig=" + String(curSig));

    Serial.println("[PLAYLIST] saved signature start t=" + String(millis()));
    uint32_t savSig=readSavedSignature();
    Serial.println("[PLAYLIST] saved signature done t=" + String(millis()) + " savSig=" + String(savSig));

    bool haveCache = false;
    if (curSig && curSig==savSig)
    {
      File cacheF = SD.open(playlistCachePath, FILE_READ);
      File idxF   = SD.open(playlistIdxPath,   FILE_READ);
      haveCache   = (cacheF && idxF);

      if (cacheF) cacheF.close();
      if (idxF)   idxF.close();
    }
    Serial.println("[PLAYLIST] cacheCheck haveCache=" + String(haveCache) + " t=" + String(millis()));

    if(!haveCache){
      Serial.println("[PLAYLIST] rebuildPlaylistCache start t=" + String(millis()));
      int rebuildN = rebuildPlaylistCache();
      Serial.println("[PLAYLIST] rebuildPlaylistCache done n=" + String(rebuildN) + " t=" + String(millis()));
      Serial.println("[PLAYLIST] writeSignature start t=" + String(millis()));
      (void)writeSignature(curSig);
      Serial.println("[PLAYLIST] writeSignature done t=" + String(millis()));

      Serial.println("[PLAYLIST] buildOffsetIndex start t=" + String(millis()));
      gifCount=buildOffsetIndex();
      Serial.println("[PLAYLIST] buildOffsetIndex done gifCount=" + String(gifCount) + " t=" + String(millis()));
    }
    else
    {
      // Index deja present: on ne le reconstruit pas.
      Serial.println("[PLAYLIST] use cached idx start t=" + String(millis()));
      if(idxFileHandle) idxFileHandle.close();
      idxFileHandle = SD.open(playlistIdxPath, FILE_READ);
      if(!idxFileHandle){
        Serial.println("[PLAYLIST] cached idx open failed -> rebuild");
        Serial.println("[PLAYLIST] buildOffsetIndex start t=" + String(millis()));
        gifCount=buildOffsetIndex();
        Serial.println("[PLAYLIST] buildOffsetIndex done gifCount=" + String(gifCount) + " t=" + String(millis()));
      } else {
        size_t idxSize = idxFileHandle.size();
        gifCount = (idxSize >= 4) ? (int)(idxSize / 4) : 0;
        if(!playlistRandom){
          if(seqPlaylistFile) seqPlaylistFile.close();
          seqPlaylistFile = SD.open(playlistCachePath, FILE_READ);
          playIndex = 0;
        }
        Serial.println("[PLAYLIST] cached idx ok gifCount=" + String(gifCount) + " t=" + String(millis()));
      }
    }

    Serial.println("[PLAYLIST] showPlaylistInfoScreen start t=" + String(millis()));
    showPlaylistInfoScreen(); delay(1300);
    Serial.println("[PLAYLIST] showPlaylistInfoScreen done t=" + String(millis()));
    Serial.println("[BOOT] apres showPlaylistInfoScreen, heap libre=" + String(ESP.getFreeHeap()) + " maxalloc=" + String(ESP.getMaxAllocHeap()));
    if(gifCount==0){
      String ip = WiFi.localIP().toString();
      if (ip == "0.0.0.0") ip = WiFi.softAPIP().toString();
      if (ip == "0.0.0.0") ip = "192.168.4.1";
      g_sdOpMsg = trConfigPageMsg();
      g_sdOpSubMsg = trOpenUrl(ip);
      g_sdOpSubMsgColor = 0x07E0;
      g_sdOpInProgress = true;
      currentMode = MODE_CONFIG;
      g_configDmdDirty = true;
      Serial.println("[BOOT] Playlist empty -> config mode sur http://" + ip);
      goto start_mqtt_task;
    }
    g_playlistStartedThisBoot = true;
    playIndex=0;lastRandomIndex=-1;currentMode=MODE_PLAYLIST;openNextGif();
    Serial.println("[BOOT] apres 1er openNextGif, heap libre=" + String(ESP.getFreeHeap()) + " maxalloc=" + String(ESP.getMaxAllocHeap()));
  }

start_mqtt_task:
  decoStatsLoad();   // v281 -- statistiques Recalbox (/stats.dat)
  // v107 (2026-08-18) -- TEST EMPIRIQUE : mqttTask() deplace temporairement
  // du coeur 0 vers le coeur 1, pour tester l'hypothese d'une contention
  // avec loop() (LoopCore=0) comme cause du rc=-4/timeout observe toute la
  // journee (log broker correle, voir memoire projet -- CONNACK envoye
  // mais client timeout ~24-30s plus tard faute de PINGREQ a temps).
  // RESULTAT : hypothese REFUTEE sur materiel -- tempete demarree ~90s
  // apres boot avec mqttTask sur coeur 1, meme signature, aucune
  // amelioration (voir memoire projet pour le detail). Revert au coeur 0
  // (etat historique, identique a master -- voir memoire projet) faute de
  // benefice demontre.
  // v3 -- bascule FULL UDP (voir MQTT_ENABLED, sa declaration) : mqttTask()
  // n'est plus jamais cree quand MQTT_ENABLED=false -- ni connect() ni
  // subscribe() n'ont donc plus jamais lieu, eliminant completement
  // l'exposition au mur de plateforme MQTT.
  // v8 (2026-09-14) -- mqttTask() supprime (code mort, voir son
  // commentaire complet plus haut dans ce fichier) -- cet appel n'aurait de
  // toute facon plus rien a creer. Le label start_mqtt_task: ci-dessus est
  // CONSERVE (plusieurs goto y sautent encore, voir leurs sites d'appel)
  // meme si son nom ne reflete plus que du code qui suit, pas du MQTT.
  // v181 -- REVERT de v180 : la tache udpListenerTask() ETAIT active pendant
  // ~90s en conditions reelles (navigation lente) et a produit 3 crashes
  // abort()/PANIC consecutifs (backtraces confirmes : fs::FS::open()/
  // VFSImpl::open() echouant a allouer un nouveau descripteur fichier --
  // MEME famille de crash deja documentee 23/08 et 25/08 dans DECISIONS.md,
  // mais jamais en boucle de reboot repetee avant ce soir). Cause plausible
  // actee (pas prouvee a 100%, mais suffisante pour reverter sans plus
  // attendre) : cette tache reservait 8192 octets de PILE en PERMANENCE
  // dès le boot (alloues sur le heap par FreeRTOS, jamais liberes) -- le
  // tout 1er boot log de v180 montrait deja un heap anormalement bas juste
  // apres setupWebConfig() (~5400 octets, contre ~9000-19000+ observe sur
  // les boots precedents) : cette reservation supplementaire a
  // vraisemblablement fait basculer une situation deja tendue dans la zone
  // de crash. Desactivee ICI (creation commentee) -- le code de la tache
  // reste plus bas (v180) pour reference/reprise future avec un budget
  // heap different (stack plus petite, et/ou allocation STATIQUE au lieu
  // du heap via xTaskCreateStaticPinnedToCore) si cette piste est reprise.
  // Les 4 sites v177/v179 (correctifs ponctuels + garde heap) restent seuls
  // en place -- testes plusieurs heures ce soir sans aucun crash observe.
  // if(wifiEnabled && recalboxIP.length()>0)
  //   xTaskCreatePinnedToCore(udpListenerTask,"udpListener",8192,NULL,1,NULL,0);

  // Interface web de configuration
  if (wifiEnabled) setupWebConfig();
  Serial.println("[BOOT] apres setupWebConfig, heap libre=" + String(ESP.getFreeHeap()) + " maxalloc=" + String(ESP.getMaxAllocHeap()));
}

// --------------------------------------------------
// Loop
// --------------------------------------------------
// ==================================================================
// v266/v267 -- DECOR : sequence jouee a chaque declenchement du cycle (le MEME cycle que l'horloge : tous les N GIFs
// ou M minutes, voir clockIntervalGifs / clockIntervalMin). Creneau principal tire parmi l'horloge et les widgets
// « a la place de l'horloge » (decoMode == 1), jamais le meme deux fois de suite ; puis les widgets « en plus » (decoMode == 2)
// dans l'ordre des identifiants, chacun pendant decoDur[id] secondes. Sans widget active : l'horloge seule (comportement v266).
// Meme contrat de retour que showClock() : false = anormal, l'appelant repasse en MODE_BLACK ; une interruption (commande MQTT,
// page web) renvoie true et arrete la sequence.
// ==================================================================

// -- Widget DATE (id 1) : « MER 12 OCT » en grand, semaine ISO ou jour ferie (francais) dessous.
static int decoIsoWeek(const struct tm &t)
{
  const int y = t.tm_year + 1900;
  const int wd = (t.tm_wday + 6) % 7;   // lundi = 0
  int w = (t.tm_yday - wd + 10) / 7;
  auto weeksIn = [](int yy) {
    int p  = (yy + yy / 4 - yy / 100 + yy / 400) % 7;
    int yp = yy - 1;
    int pp = (yp + yp / 4 - yp / 100 + yp / 400) % 7;
    return (p == 4 || pp == 3) ? 53 : 52;
  };
  if (w < 1) return weeksIn(y - 1);
  if (w > weeksIn(y)) return 1;
  return w;
}

// Jours feries francais (retourne nullptr si le jour n'en est pas un). Paques : algorithme de Meeus/Jones/Butcher.
static const char *decoHolidayFr(const struct tm &t)
{
  const int d = t.tm_mday, mo = t.tm_mon + 1, y = t.tm_year + 1900;
  if (d == 1  && mo == 1)  return "JOUR DE L'AN";
  if (d == 1  && mo == 5)  return "FETE DU TRAVAIL";
  if (d == 8  && mo == 5)  return "VICTOIRE 1945";
  if (d == 14 && mo == 7)  return "FETE NATIONALE";
  if (d == 15 && mo == 8)  return "ASSOMPTION";
  if (d == 1  && mo == 11) return "TOUSSAINT";
  if (d == 11 && mo == 11) return "ARMISTICE";
  if (d == 25 && mo == 12) return "NOEL";
  const int a = y % 19, b = y / 100, c = y % 100, dd = b / 4, e = b % 4, f = (b + 8) / 25, g = (b - f + 1) / 3;
  const int h = (19 * a + b - dd - g + 15) % 30, i = c / 4, k = c % 4, l = (32 + 2 * e + 2 * i - h - k) % 7;
  const int m = (a + 11 * h + 22 * l) / 451;
  const int em = (h + l - 7 * m + 114) / 31, ed = ((h + l - 7 * m + 114) % 31) + 1;   // Paques
  static const struct { int off; const char *name; } moving[] = { {1, "LUNDI DE PAQUES"}, {39, "ASCENSION"}, {50, "LUNDI DE PENTECOTE"} };
  for (unsigned n = 0; n < sizeof(moving) / sizeof(moving[0]); n++) {
    struct tm x = {};
    x.tm_year = t.tm_year; x.tm_mon = em - 1; x.tm_mday = ed + moving[n].off; x.tm_hour = 12;
    mktime(&x);   // normalise le jour (debordement de mois)
    if (x.tm_mon == t.tm_mon && x.tm_mday == t.tm_mday) return moving[n].name;
  }
  return nullptr;
}

static void decoDrawDate(const struct tm &t)
{
  const bool en = (uiLanguage == "en"), es = (uiLanguage == "es");
  static const char *dFr[] = {"DIM", "LUN", "MAR", "MER", "JEU", "VEN", "SAM"};
  static const char *dEn[] = {"SUN", "MON", "TUE", "WED", "THU", "FRI", "SAT"};
  static const char *dEs[] = {"DOM", "LUN", "MAR", "MIE", "JUE", "VIE", "SAB"};
  static const char *mFr[] = {"JAN", "FEV", "MAR", "AVR", "MAI", "JUN", "JUL", "AOU", "SEP", "OCT", "NOV", "DEC"};
  static const char *mEn[] = {"JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"};
  static const char *mEs[] = {"ENE", "FEB", "MAR", "ABR", "MAY", "JUN", "JUL", "AGO", "SEP", "OCT", "NOV", "DIC"};
  const char *wd = (en ? dEn : es ? dEs : dFr)[t.tm_wday % 7];
  const char *mo = (en ? mEn : es ? mEs : mFr)[t.tm_mon % 12];
  char dayBuf[4]; snprintf(dayBuf, sizeof(dayBuf), "%d", t.tm_mday);
  display->clearScreen();
  display->setTextWrap(false);
  display->setTextSize(2);
  const int w1 = (3 + 1 + (int)strlen(dayBuf) + 1 + 3) * 12;
  int x = (128 - w1) / 2; if (x < 0) x = 0;
  display->setCursor(x, 1);
  display->setTextColor(0xFFE0); display->print(wd); display->print(' ');
  display->setTextColor(0xFFFF); display->print(dayBuf); display->print(' ');
  display->setTextColor(0x07FF); display->print(mo);
  display->setTextSize(1);
  char line2[28];
  const char *hol = (!en && !es) ? decoHolidayFr(t) : nullptr;
  if (hol) { snprintf(line2, sizeof(line2), "%s", hol); display->setTextColor(0x07E0); }
  else     { snprintf(line2, sizeof(line2), "%s%d - %d", en ? "WK" : "S", decoIsoWeek(t), t.tm_year + 1900); display->setTextColor(display->color565(200, 200, 200)); }
  int x2 = (128 - (int)strlen(line2) * 6) / 2; if (x2 < 0) x2 = 0;
  display->setCursor(x2, 22);
  display->print(line2);
}

// -- Widget EPHEMERIDE (id 2) : soleil (lever / coucher / duree du jour) et lune (phase, illumination).
// Equation du lever du soleil (formules de l'almanach, precision ~ 1-2 min) ; longitude positive a l'est.
// Retourne false si le soleil ne se leve / ne se couche pas ce jour-la (jour ou nuit polaire : *polarDay dit lequel).
static bool decoSunTimes(double lat, double lon, time_t now, time_t &rise, time_t &set, bool &polarDay)
{
  const double R = M_PI / 180.0;
  const double jd = (double)now / 86400.0 + 2440587.5;
  const double n  = ceil(jd - 2451545.0 + 0.0008);
  const double js = n - lon / 360.0;
  const double M  = fmod(357.5291 + 0.98560028 * js, 360.0);
  const double C  = 1.9148 * sin(M * R) + 0.0200 * sin(2 * M * R) + 0.0003 * sin(3 * M * R);
  const double lam = fmod(M + C + 180.0 + 102.9372, 360.0);
  const double jt  = 2451545.0 + js + 0.0053 * sin(M * R) - 0.0069 * sin(2 * lam * R);
  const double sd  = sin(lam * R) * sin(23.4397 * R);
  const double cd  = cos(asin(sd));
  const double cw  = (sin(-0.833 * R) - sin(lat * R) * sd) / (cos(lat * R) * cd);
  if (cw <= -1.0) { polarDay = true;  return false; }
  if (cw >=  1.0) { polarDay = false; return false; }
  const double w = acos(cw) / R;
  rise = (time_t)((jt - w / 360.0 - 2440587.5) * 86400.0);
  set  = (time_t)((jt + w / 360.0 - 2440587.5) * 86400.0);
  return true;
}

// Disque lunaire : partie eclairee a droite si la lune croit (hemisphere nord), inversee dans l'hemisphere sud.
static void decoDrawMoon(int cx, int cy, int rad, double age, bool south)
{
  const double SYN = 29.530588853;
  const double th = 2.0 * M_PI * age / SYN;
  const bool waxing = age < SYN / 2.0;
  const uint16_t lit = display->color565(255, 240, 180), dark = display->color565(30, 30, 40);
  for (int dy = -rad; dy <= rad; dy++) {
    const int w = (int)(sqrt((double)(rad * rad - dy * dy)) + 0.5);
    const int t = (int)(w * cos(th) + (cos(th) >= 0 ? 0.5 : -0.5));
    for (int dx = -w; dx <= w; dx++) {
      bool on = waxing ? (dx >= t) : (dx <= -t);
      if (south) on = waxing ? (dx <= -t) : (dx >= t);
      display->drawPixel(cx + dx, cy + dy, on ? lit : dark);
    }
  }
}

// Dessine l'ephemeride ; retourne false si elle ne peut pas etre calculee (position non definie).
static bool decoDrawEphemeris()
{
  if (decoLat == 0.0f && decoLon == 0.0f) return false;
  time_t now; time(&now);
  struct tm tl; localtime_r(&now, &tl);
  if (tl.tm_year < 100) return false;
  const bool en = (uiLanguage == "en"), es = (uiLanguage == "es");
  const char *sRise = en ? "SUNRISE" : es ? "SALIDA" : "LEVER";
  const char *sSet  = en ? "SUNSET"  : es ? "OCASO"  : "COUCHER";
  const char *sMoon = en ? "MOON"    : es ? "LUNA"   : "LUNE";
  time_t rise = 0, set = 0; bool polarDay = false;
  const bool ok = decoSunTimes(decoLat, decoLon, now, rise, set, polarDay);
  const double SYN = 29.530588853;
  double age = fmod((double)now / 86400.0 + 2440587.5 - 2451550.1, SYN); if (age < 0) age += SYN;
  const int illum = (int)(((1.0 - cos(2.0 * M_PI * age / SYN)) / 2.0) * 100.0 + 0.5);
  display->clearScreen();
  display->setTextWrap(false);
  display->setTextSize(1);
  decoDrawMoon(15, 16, 13, age, decoLat < 0);
  char b[28];
  String pl = decoPlace; if (pl.length() > 15) pl = pl.substring(0, 15); pl.toUpperCase();
  display->setTextColor(display->color565(150, 150, 150)); display->setCursor(34, 0);  display->print(pl);
  if (ok) {
    struct tm a, c; localtime_r(&rise, &a); localtime_r(&set, &c);
    const int dl = (int)((set - rise) / 60);
    display->setTextColor(0xFFE0);                              display->setCursor(34, 8);  snprintf(b, sizeof(b), "%s %02d:%02d", sRise, a.tm_hour, a.tm_min); display->print(b);
    display->setTextColor(display->color565(255, 140, 0));      display->setCursor(34, 16); snprintf(b, sizeof(b), "%s %02d:%02d", sSet, c.tm_hour, c.tm_min);   display->print(b);
    display->setTextColor(0x07FF);                              display->setCursor(34, 24); snprintf(b, sizeof(b), "%dH%02d %s %d%%", dl / 60, dl % 60, sMoon, illum); display->print(b);
  } else {
    display->setTextColor(0xFFE0);                              display->setCursor(34, 8);  display->print(polarDay ? (en ? "POLAR DAY" : es ? "DIA POLAR" : "JOUR POLAIRE") : (en ? "POLAR NIGHT" : es ? "NOCHE POLAR" : "NUIT POLAIRE"));
    display->setTextColor(0x07FF);                              display->setCursor(34, 24); snprintf(b, sizeof(b), "%s %d%%", sMoon, illum); display->print(b);
  }
  return true;
}
// ============ v274 -- Widget COMPTE A REBOURS (id 3) et widget AMBIANCE (id 4) ============

// Interruption commune des widgets (meme conditions que showClock() / decoWait()) : true = il faut s'arreter.
static bool decoStop(bool preview)
{
  static unsigned long s_lastUdp = 0;
  // v349 -- UNE REQUETE WEB ATTEND (connexion etablie, non traitee) : on ARRETE le widget (qui libere ses tampons en sortant : decoScratchRelease) et c'est loop() qui servira la page, tas complet.
  // Avant, la page etait servie ICI, dans la boucle du widget, avec 41-50 Ko libres (Sable 2 / Plasma) -> envoi TCP a 0 octet puis Wi-Fi « zombie ». Les apercus (preview) restent servis ici.
  if (!preview && webServer && webServer->hasPendingClient()) return true;
  handleWebConfig();
  yield();
  { unsigned long n = millis(); if (n - s_lastUdp >= 75 && ESP.getFreeHeap() >= UDP_POLL_IN_WAIT_MIN_HEAP) { s_lastUdp = n; handleUdpCommand(); } }
  if (!preview && g_sdOpInProgress) return true;
  if (preview && g_clockPreviewAbort) { g_clockPreviewAbort = false; return true; }
  if (hasPendingMqttCommand()) return true;
  return false;
}

// -- Compte a rebours : evenement le plus proche (jusqu'a 5, annuel ou non) --
static long decoJdn(int y, int m, int d)   // jours depuis 1970-01-01 (Howard Hinnant)
{
  y -= (m <= 2);
  const long era = (y >= 0 ? y : y - 399) / 400;
  const unsigned yoe = (unsigned)(y - era * 400);
  const unsigned doy = (153 * (m + (m > 2 ? -3 : 9)) + 2) / 5 + d - 1;
  const unsigned doe = yoe * 365 + yoe / 4 - yoe / 100 + doy;
  return era * 146097L + (long)doe - 719468L;
}
static bool decoLeap(int y) { return (y % 4 == 0 && y % 100 != 0) || y % 400 == 0; }

static bool decoPickEvent(int &idx, long &days, int &ey, int &em, int &ed)
{
  time_t now; time(&now); struct tm t; localtime_r(&now, &t);
  if (t.tm_year < 100) return false;
  const long today = decoJdn(t.tm_year + 1900, t.tm_mon + 1, t.tm_mday);
  long best = -1; idx = -1;
  for (int i = 0; i < DECO_EV_COUNT; i++) {
    if (!decoEvDate[i]) continue;
    int y = (int)(decoEvDate[i] / 10000), m = (int)((decoEvDate[i] / 100) % 100), d = (int)(decoEvDate[i] % 100);
    if (decoEvYearly[i]) {
      y = t.tm_year + 1900;
      int dd = (m == 2 && d == 29 && !decoLeap(y)) ? 28 : d;
      if (decoJdn(y, m, dd) < today) { y++; dd = (m == 2 && d == 29 && !decoLeap(y)) ? 28 : d; }
      d = dd;
    }
    const long diff = decoJdn(y, m, d) - today;
    if (diff < 0) continue;
    if (best < 0 || diff < best) { best = diff; idx = i; days = diff; ey = y; em = m; ed = d; }
  }
  return idx >= 0;
}

static long s_cdDays = -1;   // v301 -- nombre de jours du dernier decompte dessine (pour l'animation)
static bool decoWait(unsigned long durMs, bool preview);
static bool decoDrawCountdown()
{
  int idx, ey, em, ed; long days;
  if (!decoPickEvent(idx, days, ey, em, ed)) return false;
  s_cdDays = days;
  const bool en = (uiLanguage == "en"), es = (uiLanguage == "es");
  display->clearScreen();
  display->setTextWrap(false);
  String nm = decoEvName[idx]; nm.toUpperCase(); if (nm.length() > 14) nm = nm.substring(0, 14);
  char ds[8];   // v278 -- date en haut a droite (JJ/MM, MM/JJ en anglais) : ne chevauche plus le decompte
  if (en) snprintf(ds, sizeof(ds), "%02d/%02d", em, ed); else snprintf(ds, sizeof(ds), "%02d/%02d", ed, em);
  display->setTextSize(1);
  display->setTextColor(display->color565(210, 210, 210)); display->setCursor(0, 0); display->print(nm);
  display->setTextColor(display->color565(120, 120, 120)); display->setCursor(128 - 5 * 6, 0); display->print(ds);
  if (days <= 1) {
    const char *w = (days == 0) ? (en ? "TODAY" : es ? "HOY" : "AUJOURD'HUI") : (en ? "TOMORROW" : es ? "MANANA" : "DEMAIN");
    display->setTextSize(2);
    display->setTextColor(days == 0 ? display->color565(0, 255, 120) : 0xFFE0);
    const int adv = ((int)strlen(w) * 12 > 124) ? 11 : 12; int x = (128 - (int)strlen(w) * adv) / 2; if (x < 0) x = 0;   // v303 : pas serre si trop large
    for (const char *pc = w; *pc; pc++) { display->drawChar(x, 13, (unsigned char)*pc, days == 0 ? display->color565(0, 255, 120) : 0xFFE0, 0, 2); x += adv; }
  } else {
    char nb[8]; snprintf(nb, sizeof(nb), "%ld", days);
    const char *lb = en ? "DAYS" : es ? "DIAS" : "JOURS";
    const int wn = (int)strlen(nb) * 18, wl = (int)strlen(lb) * 12, total = wn + 6 + wl;
    int x0 = (128 - total) / 2; if (x0 < 0) x0 = 0;
    display->setTextSize(3); display->setTextColor(0xFFE0); display->setCursor(x0, 10); display->print(nb);
    display->setTextSize(2); display->setTextColor(0x07FF); display->setCursor(x0 + wn + 6, 16); display->print(lb);
  }  return true;
}

// v301 -- COMPTE A REBOURS ANIME : le nombre de jours « tourne » de 0 a sa valeur (~1 s, freinage progressif), puis l'unite respire (cyan <-> blanc) et des etincelles
// passent sur les chiffres ; le jour J (« AUJOURD'HUI ») et la veille declenchent un FEU D'ARTIFICE (particules a gravite, couleurs aleatoires). Zone animee : y 8..31, dessinee
// dans un canevas 128 x 24 (6 Ko de tas, libere ensuite) puis recopiee d'un bloc.
static bool decoCountAnimate(unsigned long durMs, bool preview)
{
  const long days = s_cdDays;
  GFXcanvas16 *cv = (ESP.getMaxAllocHeap() >= 14000) ? new GFXcanvas16(128, 24) : nullptr;
  if (!cv || !cv->getBuffer() || days < 0) { delete cv; return decoWait(durMs, preview); }
  const bool en = (uiLanguage == "en"), es = (uiLanguage == "es");
  const char *lb = en ? "DAYS" : es ? "DIAS" : "JOURS";
  const char *wd = (days == 0) ? (en ? "TODAY" : es ? "HOY" : "AUJOURD'HUI") : (en ? "TOMORROW" : es ? "MANANA" : "DEMAIN");
  char nbF[8]; snprintf(nbF, sizeof(nbF), "%ld", days);
  const int wn = (int)strlen(nbF) * 18, wl = (int)strlen(lb) * 12, total = wn + 6 + wl;
  int x0 = (128 - total) / 2; if (x0 < 0) x0 = 0;
  struct Pt { float x, y, vx, vy; uint8_t life; uint16_t col; };
  static Pt pts[40]; for (int i = 0; i < 40; i++) pts[i].life = 0;
  const unsigned long t0 = millis(); unsigned long last = 0; int f = 0, nextBurst = 8;
  while (millis() - t0 < durMs) {
    if (decoStop(preview)) { delete cv; return false; }
    if (millis() - last < 40) { delay(2); continue; }
    last = millis(); f++;
    cv->fillScreen(0); cv->setTextWrap(false);
    if (days <= 1) {
      cv->setTextSize(2); cv->setTextColor(days == 0 ? display->color565(0, 255, 120) : 0xFFE0);
      int x = (128 - (int)strlen(wd) * 12) / 2; if (x < 0) x = 0;
      cv->setCursor(x, 5); cv->print(wd);
      if (f >= nextBurst) {   // nouvelle salve : 14 particules
        nextBurst = f + (int)random(18, 34);
        const float bx = random(14, 114), by = random(3, 14); const uint16_t c = display->color565((uint8_t)random(120, 256), (uint8_t)random(60, 256), (uint8_t)random(60, 256));
        int placed = 0;
        for (int i = 0; i < 40 && placed < 14; i++) if (!pts[i].life) { const float an = placed * 6.2832f / 14.0f + random(0, 40) / 100.0f, sp = 0.9f + random(0, 90) / 100.0f; pts[i] = {bx, by, cosf(an) * sp, sinf(an) * sp * 0.8f, (uint8_t)random(14, 24), c}; placed++; }
      }
    } else {
      float p = f / 26.0f; if (p > 1.0f) p = 1.0f; const float e = 1.0f - (1.0f - p) * (1.0f - p) * (1.0f - p);   // freinage progressif
      const long cur = (long)lroundf(days * e);
      char nb[8]; snprintf(nb, sizeof(nb), "%ld", cur);
      cv->setTextSize(3); cv->setTextColor(0xFFE0);
      cv->setCursor(x0 + wn - (int)strlen(nb) * 18, 2); cv->print(nb);
      const float br = 0.5f + 0.5f * sinf(f * 0.12f);   // l'unite respire
      cv->setTextSize(2); cv->setTextColor(display->color565((uint8_t)(255 * br), 255, 255)); cv->setCursor(x0 + wn + 6, 8); cv->print(lb);
      if (p >= 1.0f) for (int k = 0; k < 3; k++) { const int sx = x0 + (int)random(0, wn), sy = 2 + (int)random(0, 20); cv->drawPixel(sx, sy, 0xFFFF); if (random(0, 3) == 0) { cv->drawPixel(sx + 1, sy, 0xFFFF); cv->drawPixel(sx - 1, sy, 0xFFFF); cv->drawPixel(sx, sy + 1, 0xFFFF); cv->drawPixel(sx, sy - 1, 0xFFFF); } }   // etincelles
    }
    for (int i = 0; i < 40; i++) if (pts[i].life) {   // particules du feu d'artifice
      Pt &q = pts[i]; q.x += q.vx; q.y += q.vy; q.vy += 0.07f; q.life--;
      const int px = (int)lroundf(q.x), py = (int)lroundf(q.y);
      if (px >= 0 && px < 128 && py >= 0 && py < 24) cv->drawPixel(px, py, q.life < 5 ? display->color565(90, 90, 90) : q.col);
    }
    display->drawRGBBitmap(0, 8, cv->getBuffer(), 128, 24);
  }
  delete cv; return true;
}
// -- Ambiances : plasma, pluie, etoiles, vie (aucune allocation dynamique : tampons statiques) --
static bool decoAmbPlasma(unsigned long durMs, bool preview)
{
  uint16_t *pal = s_amb.pal;
  decoPlasmaInit(pal);   // v292 : parametres aleatoires a chaque lancement, motif non repetitif
  if (decoAmbCol[1][0] >= 0) decoPlasmaPalette(pal, decoAmbCol[1][0]);   // v311 : couleur choisie = palette monochrome
  const unsigned long t0 = millis();
  while (millis() - t0 < durMs) {
    if (decoStop(preview)) return false;
    decoPlasmaStep();
    for (int y = 0; y < 32; y++)
      for (int x = 0; x < 128; x++) display->drawPixel(x, y, decoPlasmaAt(x, y, pal));
    delay(1);
  }
  return true;
}
static bool decoAmbRain(unsigned long durMs, bool preview)
{
  int16_t *head = s_amb.rain.head; uint8_t *len = s_amb.rain.len, *spd = s_amb.rain.spd;
  display->clearScreen();
  for (int x = 0; x < 128; x++) { head[x] = -(int)random(0, 40); len[x] = (uint8_t)random(6, 14); spd[x] = (uint8_t)random(1, 3); }
  int rR = 0, rG = 200, rB = 40; if (decoAmbCol[2][0] >= 0) { rR = (decoAmbCol[2][0] >> 16) & 255; rG = (decoAmbCol[2][0] >> 8) & 255; rB = decoAmbCol[2][0] & 255; }   // v311
  const uint16_t rHead = display->color565(rR + (255 - rR) * 3 / 4, rG + (255 - rG) * 3 / 4, rB + (255 - rB) * 3 / 4), rMid = display->color565(rR, rG, rB), rTail = display->color565(rR * 55 / 100, rG * 55 / 100, rB * 55 / 100);
  const unsigned long t0 = millis(); unsigned long last = 0; unsigned tick = 0;
  while (millis() - t0 < durMs) {
    if (decoStop(preview)) return false;
    if (millis() - last < 45) { delay(2); continue; }
    last = millis(); tick++;
    for (int x = 0; x < 128; x++) {
      if (spd[x] == 1 && (tick & 1)) continue;   // colonne lente : une image sur deux
      const int y = ++head[x];
      if (y >= 0 && y < 32)       display->drawPixel(x, y, rHead);
      if (y - 1 >= 0 && y - 1 < 32) display->drawPixel(x, y - 1, rMid);
      if (y - 3 >= 0 && y - 3 < 32) display->drawPixel(x, y - 3, rTail);
      const int e = y - len[x];
      if (e >= 0 && e < 32)       display->drawPixel(x, e, 0);
      if (e > 32) { head[x] = -(int)random(0, 30); len[x] = (uint8_t)random(6, 14); spd[x] = (uint8_t)random(1, 3); }
    }
  }
  return true;
}

static bool decoAmbStars(unsigned long durMs, bool preview)
{
  typedef AmbStar Star;
  Star *st = s_amb.st;
  display->clearScreen();
  auto spawn = [](Star &s) { s.x = random(-640, 640) / 10.0f; s.y = random(-160, 160) / 10.0f; s.z = random(30, 100) / 10.0f; s.px = -1; s.py = -1; };
  for (int i = 0; i < 48; i++) spawn(st[i]);
  int sR = 255, sG = 255, sB = 255; if (decoAmbCol[3][0] >= 0) { sR = (decoAmbCol[3][0] >> 16) & 255; sG = (decoAmbCol[3][0] >> 8) & 255; sB = decoAmbCol[3][0] & 255; }   // v311
  const unsigned long t0 = millis(); unsigned long last = 0;
  while (millis() - t0 < durMs) {
    if (decoStop(preview)) return false;
    if (millis() - last < 35) { delay(2); continue; }
    last = millis();
    for (int i = 0; i < 48; i++) {
      Star &s = st[i];
      if (s.px >= 0) display->drawPixel(s.px, s.py, 0);
      s.z -= 0.12f;
      if (s.z <= 0.4f) { spawn(s); continue; }
      const int px = 64 + (int)(s.x / s.z * 8.0f), py = 16 + (int)(s.y / s.z * 8.0f);
      if (px < 0 || px >= 128 || py < 0 || py >= 32) { spawn(s); continue; }
      int b = (int)(255.0f * (1.0f - s.z / 10.0f)); if (b < 40) b = 40;
      display->drawPixel(px, py, display->color565(sR * b / 255, sG * b / 255, sB * b / 255));
      s.px = (int16_t)px; s.py = (int16_t)py;
    }
  }
  return true;
}

static bool decoAmbLife(unsigned long durMs, bool preview)
{
  uint8_t (*g)[512] = s_amb.life;
  int cur = 0;
  auto get = [&](int b, int x, int y) -> int { x &= 127; y &= 31; const int i = y * 128 + x; return (g[b][i >> 3] >> (i & 7)) & 1; };
  auto put = [&](int b, int x, int y, int v) { const int i = y * 128 + x; if (v) g[b][i >> 3] |= (uint8_t)(1 << (i & 7)); else g[b][i >> 3] &= (uint8_t)~(1 << (i & 7)); };
  const uint16_t lifeC = (decoAmbCol[4][0] >= 0) ? display->color565((decoAmbCol[4][0] >> 16) & 255, (decoAmbCol[4][0] >> 8) & 255, decoAmbCol[4][0] & 255) : display->color565(0, 190, 60);   // v311
  auto reseed = [&]() {
    display->clearScreen();
    memset(g[cur], 0, 512);
    for (int y = 0; y < 32; y++) for (int x = 0; x < 128; x++) if (random(0, 100) < 28) { put(cur, x, y, 1); display->drawPixel(x, y, lifeC); }
  };
  reseed();
  const unsigned long t0 = millis(); unsigned long last = 0; int gens = 0;
  while (millis() - t0 < durMs) {
    if (decoStop(preview)) return false;
    if (millis() - last < 90) { delay(2); continue; }
    last = millis(); gens++;
    const int nx = 1 - cur; int changes = 0;
    for (int y = 0; y < 32; y++)
      for (int x = 0; x < 128; x++) {
        const int n = get(cur, x - 1, y - 1) + get(cur, x, y - 1) + get(cur, x + 1, y - 1) + get(cur, x - 1, y) + get(cur, x + 1, y) + get(cur, x - 1, y + 1) + get(cur, x, y + 1) + get(cur, x + 1, y + 1);
        const int old = get(cur, x, y), v = old ? (n == 2 || n == 3) : (n == 3);
        put(nx, x, y, v);
        if (v != old) { display->drawPixel(x, y, v ? lifeC : 0); changes++; }
      }
    cur = nx;
    if (changes < 6 || gens >= 300) { gens = 0; reseed(); }   // population figee ou trop ancienne : nouvelle graine
  }
  return true;
}

// -- LIQUIDE : "machine a vagues" (Dolphin Wave / La Vague). Le DMD est un bac ferme, plein d'eau transparente (invisible), contenant une nappe de LIQUIDE COLORE plus dense que l'eau.
// A chaque lancement on tire un TYPE de liquide (eau teintee, huile, sirop, miel, cire fondue, mercure) : chacun injecte dans le moteur sa couleur, sa viscosite (trainee, lissage, amortissement
// des ondelettes), son agitation de surface, la presence de gouttelettes, ET sa maniere d'etre incline (amplitude, vitesse, pauses) : le miel coule lentement donc forte pente mais bascules tres lentes,
// le mercure et l'eau sont vifs, etc. Modele : eau peu profonde 1D (Saint-Venant) dans le repere du bac, gravite inclinee, viscosite artificielle sur les fronts ; PAR-DESSUS, un champ d'ondelettes de surface
// (equation d'onde amortie, excitee par l'ecoulement, les fronts et les impacts) ; gouttelettes balistiques aux parois pour les liquides fluides. --
struct LiquidType { const char *name; uint8_t rgb[3]; float drag, nu, rdamp, rexc; uint8_t ampMin, ampMax; uint16_t spdMin, spdMax; uint8_t holdMin, holdMax, dMin, dMax; bool drops; };
static const LiquidType LQT[6] = {
  // nom            couleur          trainee  lissage ond.amort ond.exc  incl.(deg)  vitesse (x1e-4 rad/img)  pause (img)  profondeur  gouttes
  {"eau teintee",   {0, 205, 255},   0.002f,  0.012f, 0.012f,   1.00f,   9, 13,      80, 200,                 0, 30,       8, 14,      true},
  {"huile",         {0, 120, 255},   0.020f,  0.030f, 0.050f,   0.60f,   10, 15,     50, 200,                 0, 40,       9, 16,      true},
  {"sirop",         {0, 215, 120},   0.080f,  0.060f, 0.100f,   0.30f,   12, 18,     40, 120,                 10, 60,      9, 16,      false},
  {"miel",          {255, 165, 0},   0.550f,  0.150f, 0.300f,   0.05f,   18, 26,      6, 20,                  40, 120,     9, 15,      false},
  {"cire fondue",   {255, 85, 170},  0.250f,  0.100f, 0.200f,   0.10f,   16, 22,     15, 50,                  30, 90,      9, 15,      false},
  {"mercure",       {215, 225, 235}, 0.001f,  0.010f, 0.010f,   1.20f,   8, 12,     100, 300,                 0, 20,       8, 13,      true}};
static bool decoAmbLiquid(unsigned long durMs, bool preview)
{
  const int W = 128, H = 32, SUB = 6, ND = 10;
  // v339 -- tableaux sur le TAS pendant le widget seulement (3 Ko de statique permanent en moins : au-dela de ~90 Ko de statique l'envoi TCP du serveur web echoue, DECISIONS.md 3.20)
  struct LiqBuf { float h[W], hn[W], q[W - 1], r[W], rv[W]; int16_t topq[W]; float dpx[ND], dpy[ND], dvx[ND], dvy[ND]; bool dal[ND]; int16_t dox[ND], doy[ND]; };
  LiqBuf *lb = (LiqBuf *)malloc(sizeof(LiqBuf));
  if (!lb) { Serial.println("[DECO] liquide : tas insuffisant, widget saute"); return true; }
  struct LiqFree { void *p; ~LiqFree() { free(p); } } lbFree = { lb };   // liberation automatique a TOUTE sortie de la fonction
  float (&h)[W] = lb->h; float (&hn)[W] = lb->hn; float (&q)[W - 1] = lb->q; float (&r)[W] = lb->r; float (&rv)[W] = lb->rv; int16_t (&topq)[W] = lb->topq;
  float (&dpx)[ND] = lb->dpx; float (&dpy)[ND] = lb->dpy; float (&dvx)[ND] = lb->dvx; float (&dvy)[ND] = lb->dvy; bool (&dal)[ND] = lb->dal; int16_t (&dox)[ND] = lb->dox; int16_t (&doy)[ND] = lb->doy;
  static int s_lastLq = -1;
  int ti; do { ti = (int)random(0, 6); } while (ti == s_lastLq); s_lastLq = ti;
  const LiquidType &L = LQT[ti];
  const float jit = random(85, 120) / 100.0f;                         // petite variation de viscosite d'un lancement a l'autre, pour un meme type
  const float hm = (float)random(L.dMin, L.dMax + 1);                 // quantite de liquide : profondeur moyenne de la nappe (px)
  const float amp = random(L.ampMin * 10, L.ampMax * 10 + 1) / 10.0f * (float)M_PI / 180.0f;   // inclinaison maximale de ce type
  const float dt = 1.0f / SUB, g = 0.40f, drag = L.drag * jit, nu = L.nu * jit, rdamp = L.rdamp, rk = 0.30f, rexc = L.rexc;
  uint8_t oc[3] = {L.rgb[0], L.rgb[1], L.rgb[2]}; if (decoAmbCol[5][0] >= 0) { oc[0] = (decoAmbCol[5][0] >> 16) & 255; oc[1] = (decoAmbCol[5][0] >> 8) & 255; oc[2] = decoAmbCol[5][0] & 255; }   // v311 : couleur choisie (la physique du type reste)
  Serial.println(String("[DECO] liquide : ") + L.name + ", profondeur " + String(hm, 0) + " px, inclinaison max " + String(amp * 57.2958f, 1) + " deg, heap=" + String(ESP.getFreeHeap()));
  for (int i = 0; i < W; i++) { h[i] = hm; r[i] = 0; rv[i] = 0; topq[i] = H * 8; }
  for (int i = 0; i < W - 1; i++) q[i] = 0;
  for (int i = 0; i < ND; i++) { dal[i] = false; dox[i] = -1; }
  display->clearScreen();
  float th = 0, tgt = amp, spd = 0.01f; int hold = 0, cdL = 0, cdR = 0;
  auto pix = [&](int x, int y) -> uint16_t {   // couleur d'un pixel selon la surface de la colonne
    const int nt = topq[x]; if (nt >= H * 8) return 0;
    const float top = nt / 8.0f; const int ys = (int)top;
    if (y < ys) return 0;
    const float cov = (y == ys) ? (float)(ys + 1) - top : 1.0f;
    const float k = 1.0f - 0.35f * (float)y / (H - 1);
    float rr = oc[0] * k, gg = oc[1] * k, bb = oc[2] * k;
    if (y == ys) { rr = rr * 0.55f + 255 * 0.45f; gg = gg * 0.55f + 255 * 0.45f; bb = bb * 0.55f + 255 * 0.45f; }   // lisere clair a l'interface
    return display->color565((uint8_t)(rr * cov), (uint8_t)(gg * cov), (uint8_t)(bb * cov));
  };
  const uint16_t dropC = display->color565(min(255, oc[0] + 110), min(255, oc[1] + 110), 255);
  const unsigned long t0 = millis(); unsigned long last = 0;
  while (millis() - t0 < durMs) {
    if (decoStop(preview)) return false;
    if (millis() - last < 33) { delay(2); continue; }
    last = millis();
    if (fabsf(th - tgt) < 0.0001f) {   // cible atteinte : pause (propre au type), puis nouvelle inclinaison (de l'autre cote le plus souvent, 15 a 100 % du maximum, vitesse propre au type)
      if (--hold <= 0) { const float sg = (random(0, 100) < 80) ? (tgt > 0 ? -1.0f : 1.0f) : (tgt > 0 ? 1.0f : -1.0f); tgt = sg * amp * random(15, 101) / 100.0f; spd = random(L.spdMin, L.spdMax + 1) / 10000.0f; hold = (int)random(L.holdMin, L.holdMax + 1); }
    } else {
      const float dd = tgt - th; float ma = fabsf(dd * 0.06f);
      if (ma > spd) ma = spd; else if (ma < 0.25f * spd) ma = 0.25f * spd;
      if (ma >= fabsf(dd)) th = tgt; else th += (dd > 0 ? ma : -ma);
    }
    const float gx = sinf(th), gy = cosf(th);
    for (int s = 0; s < SUB; s++) {
      for (int i = 0; i < W - 1; i++) {
        const float hf = (h[i] + h[i + 1]) * 0.5f;
        float qq = q[i] + dt * (-gy * g * hf * (h[i + 1] - h[i]) + g * gx * hf) - dt * drag * q[i];
        if (qq > 0) { const float m = 0.4f * h[i] / dt; if (qq > m) qq = m; } else { const float m = -0.4f * h[i + 1] / dt; if (qq < m) qq = m; }
        q[i] = qq;
      }
      for (int i = 0; i < W; i++) {
        const float ql = i > 0 ? q[i - 1] : 0.0f, qr = i < W - 1 ? q[i] : 0.0f;
        h[i] += dt * (ql - qr);
      }
      for (int i = 0; i < W; i++) {
        const float a = i > 0 ? h[i - 1] : h[i], b = i < W - 1 ? h[i + 1] : h[i];
        float nl = nu + 0.4f * fabsf(b - a); if (nl > 2.0f) nl = 2.0f;
        float v = h[i] + nl * dt * (a - 2 * h[i] + b);
        hn[i] = v < 0 ? 0 : (v > 31.0f ? 31.0f : v);
      }
      memcpy(h, hn, sizeof(h));
    }
    // ondelettes de surface : equation d'onde amortie ; excitation par l'ecoulement local et les fronts, impulsion forte aux parois
    for (int x = 0; x < W; x++) {
      const float qa = fabsf(q[x < W - 1 ? x : W - 2]), gr = fabsf((x < W - 1 ? h[x + 1] : h[x]) - (x > 0 ? h[x - 1] : h[x]));
      if (h[x] > 0.5f) rv[x] += random(-1000, 1001) / 1000.0f * rexc * (0.02f + 0.02f * qa + 0.08f * gr);
    }
    for (int it = 0; it < 2; it++) {
      for (int x = 0; x < W; x++) {
        const float a = x > 0 ? r[x - 1] : r[x], b = x < W - 1 ? r[x + 1] : r[x];
        rv[x] += rk * (a + b - 2 * r[x]) - rdamp * rv[x] - 0.02f * r[x];
      }
      for (int x = 0; x < W; x++) { r[x] += rv[x]; if (r[x] > 2.5f) r[x] = 2.5f; else if (r[x] < -2.5f) r[x] = -2.5f; }
    }
    // impacts sur les parois : choc dans les ondelettes, et gerbe de gouttelettes pour les liquides fluides
    if (cdL > 0) cdL--; if (cdR > 0) cdR--;
    const float qL = q[0], qR = q[W - 2];
    for (int side = 0; side < 2; side++) {
      const float qi = side ? qR : -qL;   // flux dirige vers la paroi
      int &cd = side ? cdR : cdL;
      if (qi > 2.5f && cd == 0) {
        cd = 6; const int x0 = side ? W - 2 : 1, n = 2 + (int)(qi * 0.35f);
        if (L.drops) for (int k = 0; k < n && k < 5; k++) {
          for (int d = 0; d < ND; d++) if (!dal[d]) {
            dal[d] = true; dpx[d] = (float)x0; dpy[d] = H - h[x0] - 1.0f;
            dvx[d] = (side ? -1.0f : 1.0f) * random(10, 70) / 100.0f; dvy[d] = -(0.9f + random(0, 100) / 100.0f * (0.25f * qi + 0.6f)); dox[d] = -1; break;
          }
        }
        for (int k = 0; k < 4; k++) rv[side ? W - 1 - k : k] += 0.35f * rexc * (4 - k) / 4.0f * qi * 0.2f;
      }
    }
    // dessin : colonnes dont la surface a bouge (surface = nappe + ondelettes)
    for (int i = 0; i < ND; i++) if (dox[i] >= 0) { display->drawPixel(dox[i], doy[i], pix(dox[i], doy[i])); dox[i] = -1; }   // efface les gouttes (la colonne est redessinee juste apres si besoin)
    for (int x = 0; x < W; x++) {
      const float surf = h[x] + (h[x] > 0.4f ? r[x] : 0.0f);
      const int nt = (surf < 0.15f) ? H * 8 : (int)lroundf((H - surf) * 8.0f);
      if (nt == topq[x]) continue;
      const int ot = topq[x];
      const int ya = ((nt < ot ? nt : ot) >> 3) - 1, yb = ((nt > ot ? nt : ot) >> 3) + 1;
      topq[x] = nt;
      for (int y = (ya < 0 ? 0 : ya); y <= yb && y < H; y++) display->drawPixel(x, y, pix(x, y));
    }
    for (int i = 0; i < ND; i++) if (dal[i]) {   // gouttelettes : trajectoire balistique, reabsorbees par la nappe
      dvy[i] += 0.16f; dpx[i] += dvx[i]; dpy[i] += dvy[i];
      const int gx2 = (int)lroundf(dpx[i]), gy2 = (int)lroundf(dpy[i]);
      if (gx2 < 0 || gx2 >= W || gy2 >= H || (dvy[i] > 0 && gy2 >= topq[gx2] / 8 - 0)) { dal[i] = false; if (gx2 >= 0 && gx2 < W) rv[gx2] += 0.25f * rexc; continue; }
      if (gy2 >= 0) { dox[i] = gx2; doy[i] = gy2; display->drawPixel(gx2, gy2, dropC); }
    }
  }
  return true;
}

// -- SABLE DE COULEURS : coulees successives d'un point fixe (leger balancement), une couleur par coulee, buttes qui s'empilent --
static bool decoAmbSand(unsigned long durMs, bool preview)
{
  uint8_t *g = s_amb.sand; memset(g, 0, 2048);   // 4 bits par cellule : 0 = vide, 1..6 = couleur
  auto get = [&](int x, int y) -> int { const int i = y * 128 + x; const uint8_t b = g[i >> 1]; return (i & 1) ? (b >> 4) : (b & 15); };
  auto put = [&](int x, int y, int c) { const int i = y * 128 + x; uint8_t &b = g[i >> 1]; b = (i & 1) ? (uint8_t)((b & 0x0F) | (c << 4)) : (uint8_t)((b & 0xF0) | c); };
  const uint16_t col[7] = {0, display->color565(238, 205, 120), display->color565(205, 95, 55), display->color565(240, 232, 205),
                           display->color565(60, 170, 160), display->color565(150, 90, 175), display->color565(140, 98, 60)};
  display->clearScreen();
  const unsigned long t0 = millis(); unsigned long last = 0; unsigned frame = 0; int count = 0, blockedRun = 0;   // v296 : blockedRun = grains perdus d'affilee (haut bloque)
  int x0 = 64, colorIdx = 0, remain = 0, rate = 1, idle = 0; float amp = 3, freq = 0.7f, tp = 0;
  auto newPour = [&]() {   // nouvelle coulee : point fixe distinct, couleur differente, amplitude / duree / debit aleatoires
    int nx = x0;
    for (int tries = 0; tries < 8; tries++) { nx = (int)random(16, 112); if (abs(nx - x0) >= 24) break; }
    x0 = nx;
    int c; do { c = (int)random(1, 7); } while (c == colorIdx); colorIdx = c;
    amp = random(10, 90) / 10.0f; freq = random(40, 120) / 100.0f; remain = (int)random(110, 381); rate = (int)random(1, 4); tp = 0;
  };
  newPour();
  while (millis() - t0 < durMs) {
    if (decoStop(preview)) return false;
    if (millis() - last < 22) { delay(2); continue; }
    last = millis(); frame++;
    if (remain > 0) {
      for (int k = 0; k < rate && remain > 0; k++) {
        const int sx = x0 + (int)lroundf(amp * sinf(2.0f * (float)M_PI * freq * tp)); tp += 0.012f;
        if (sx >= 0 && sx < 128 && get(sx, 0) == 0) { put(sx, 0, colorIdx); display->drawPixel(sx, 0, col[colorIdx]); remain--; count++; blockedRun = 0; }
        else { remain--; blockedRun++; }   // case occupee : le grain est perdu (evite une boucle si la colonne est pleine)
      }
      if (remain == 0) idle = (int)random(4, 30);
    } else if (--idle <= 0) newPour();
    const bool ltr = (frame & 1);
    for (int y = 30; y >= 0; y--) {
      for (int xi = 0; xi < 128; xi++) {
        const int x = ltr ? xi : 127 - xi; const int c = get(x, y);
        if (!c) continue;
        int nx = x;
        if (get(x, y + 1) != 0) {
          const int dd = random(0, 2) ? 1 : -1;
          if (x + dd >= 0 && x + dd < 128 && get(x + dd, y + 1) == 0) nx = x + dd;
          else if (x - dd >= 0 && x - dd < 128 && get(x - dd, y + 1) == 0) nx = x - dd;
          else continue;
        }
        put(x, y, 0); display->drawPixel(x, y, 0); put(nx, y + 1, c); display->drawPixel(nx, y + 1, col[c]);
      }
    }
    if (count >= 3891 || blockedRun >= 400) {   // v296 : ecran REMPLI a >= 95 % (ou haut bloque) : balayage vers le bas puis nouvelles buttes
      for (int y = 0; y < 32; y++) { for (int x = 0; x < 128; x++) display->drawPixel(x, y, 0); if (decoStop(preview)) return false; delay(18); }
      memset(g, 0, 2048); count = 0; blockedRun = 0; newPour();
    }
  }
  return true;
}
// -- SABLE 2 (strates) : inspire du "Moving Sand Art". Une reserve de sable en ZONES de couleur (bandes epaisses, a frontieres ondulees), tres epaisse (elle depasse au-dessus
// de l'ecran), repose sur une etagere invisible percee de 1 a 3 breches d'1 pixel. Le sable glisse en pente douce vers la breche la plus proche (entonnoirs qui creusent les
// strates), tombe en filets fins et edifie en bas un cone par breche, qui garde l'ordre des couleurs. Quand une breche est bouchee par son cone, on tente d'en ouvrir de
// nouvelles (0 a 3 au hasard, ailleurs). Toutes bouchees et rien d'ajoute (ou reserve vide) : balayage, nouvelle palette, nouvelle reserve. La grille fait 64 lignes : les 32 du haut sont hors ecran. --
static bool decoAmbSand2(unsigned long durMs, bool preview)
{
  const int W = 128, H = 32, GH = 64, GMAX = 8;
  if (ESP.getMaxAllocHeap() < 4096 + 8000) { Serial.println("[DECO] sable2 : tas insuffisant"); return true; }
  uint8_t *g = (uint8_t *)malloc(W * GH / 2);
  if (!g) return true;
  memset(g, 0, W * GH / 2);   // 4 bits par cellule : 0 = vide, 1..4 = couleur de la palette ; ligne gy visible a l'ecran en y = gy - 32
  auto get = [&](int x, int y) -> int { const int i = y * W + x; const uint8_t b = g[i >> 1]; return (i & 1) ? (b >> 4) : (b & 15); };
  auto put = [&](int x, int y, int c) { const int i = y * W + x; uint8_t &b = g[i >> 1]; b = (i & 1) ? (uint8_t)((b & 0x0F) | (c << 4)) : (uint8_t)((b & 0xF0) | c); };
  static const uint8_t PAIR[6][2][3] = {{{245, 245, 245}, {60, 60, 70}}, {{0, 80, 255}, {255, 30, 30}}, {{255, 220, 0}, {130, 0, 200}},
                                        {{0, 200, 70}, {255, 0, 140}}, {{0, 220, 255}, {255, 110, 0}}, {{255, 255, 255}, {0, 90, 255}}};   // paires TRES contrastees
  uint16_t col[5]; col[0] = 0;
  int SY = 37, ng = 1, xgs[GMAX], blk[GMAX], quiet = 0, nMoves = 0; bool dead[GMAX], lifted = false; unsigned frame = 0, hold = 0;
  unsigned long cycleT0 = 0, liftT = 0; bool cycleOpen = true;
  uint8_t hgt[128], near[128], hp[128], slideP[128]; bool isGap[128]; float curPh = 0, curSp = 0.03f;   // v306 : irregularite : probabilite de glissement PAR COLONNE (sable plus ou moins collant) et courant lateral lent dans l'eau
  auto dr = [&](int x, int gy, int c) { if (gy >= 32) display->drawPixel(x, gy - 32, c ? col[c] : 0); };
  auto recomputeNear = [&]() {   // breche ACTIVE la plus proche de chaque colonne (255 = aucune)
    for (int x = 0; x < W; x++) { int b = 255, bd = 999; for (int k = 0; k < ng; k++) if (!dead[k]) { const int dd = abs(x - xgs[k]); if (dd < bd) { bd = dd; b = k; } } near[x] = (uint8_t)b; }
  };
  auto addGaps = [&](int n) {   // ouvre jusqu'a n breches ailleurs : pas a moins de 24 px d'une autre, et sans cone sous l'etagere
    for (int a = 0; a < n && ng < GMAX; a++) for (int tries = 0; tries < 30; tries++) {
      const int c = (int)random(8, 120); bool ok = (get(c, SY) == 0 && get(c, SY + 1) == 0 && get(c, SY - 1) != 0);
      for (int j = 0; j < ng && ok; j++) if (abs(c - xgs[j]) < 24) ok = false;
      if (ok) { xgs[ng] = c; blk[ng] = 0; dead[ng] = false; isGap[c] = true; ng++; break; }
    }
    recomputeNear();
  };
  auto newReserve = [&]() {
    const uint8_t (*pl)[3] = PAIR[random(0, 6)];   // DEUX couleurs seulement, tranchees
    col[1] = decoAmbCol[7][0] >= 0 ? display->color565((decoAmbCol[7][0] >> 16) & 255, (decoAmbCol[7][0] >> 8) & 255, decoAmbCol[7][0] & 255) : display->color565(pl[0][0], pl[0][1], pl[0][2]);   // v311 : couleurs choisies
    col[2] = decoAmbCol[7][1] >= 0 ? display->color565((decoAmbCol[7][1] >> 16) & 255, (decoAmbCol[7][1] >> 8) & 255, decoAmbCol[7][1] & 255) : display->color565(pl[1][0], pl[1][1], pl[1][2]); col[3] = col[1]; col[4] = col[2];
    const int vis = (int)random(5, 8); SY = 32 + vis;
    for (int x = 0; x < W; x++) isGap[x] = false;
    memset(g, 0, W * GH / 2);
    const int T = 32;   // v306 : reserve de 32 rangees x 128 = 4096 grains = EXACTEMENT le nombre de pixels de la dalle (remplissage final visee : 100 %)
    const float p1 = random(0, 628) / 100.0f, p2 = random(0, 628) / 100.0f, a1 = random(20, 45) / 10.0f, a2 = random(5, 12) / 10.0f, bt = random(80, 150) / 10.0f; const int off = (int)random(0, 4);
    for (int gy = SY - T; gy < SY; gy++) for (int x = 0; x < W; x++) {   // zones : bandes de 8 a 15 lignes, frontieres ondulees douces
      const float v = gy + a1 * sinf(x * 0.045f + p1) + a2 * sinf(x * 0.13f + p2) + 40.0f;
      const int c = 1 + ((int)(v / bt) + off) % 2;
      put(x, gy, c); dr(x, gy, c);
    }
    { const float q1 = random(0, 628) / 100.0f, q2 = random(0, 628) / 100.0f; for (int x = 0; x < W; x++) slideP[x] = (uint8_t)(25 + 60 * (0.5f + 0.25f * sinf(x * 0.06f + q1) + 0.25f * sinf(x * 0.17f + q2))); }
    curPh = random(0, 628) / 100.0f; curSp = random(15, 40) / 1000.0f;
    ng = 0; lifted = false; quiet = 0; hold = 0; cycleT0 = millis(); addGaps(1);
    const int extra = (int)random(0, 3);   // de 1 a 3 breches au depart
    addGaps(extra);
  };
  display->clearScreen();
  newReserve();
  const unsigned long t0 = millis(); unsigned long last = 0;
  while (millis() - t0 < durMs || (cycleOpen && millis() - t0 < 150000UL)) {   // v306e : la duree est un MINIMUM, on finit toujours le paysage en cours
    if (decoStop(preview)) { free(g); return false; }
    if (millis() - last < 30) { delay(2); continue; }
    last = millis(); frame++;
    if (hold) {   // paysage termine : on le laisse admirer, puis balayage et nouvelle reserve
      if (--hold == 0) {
        cycleOpen = false;
        if (millis() - t0 >= durMs) break;   // duree minimale atteinte et paysage termine : fin de l'ambiance
        for (int y = 0; y < H; y++) { for (int x = 0; x < W; x++) display->drawPixel(x, y, 0); if (decoStop(preview)) { free(g); return false; } delay(18); }
        newReserve(); cycleOpen = true;
      }
      continue;
    }
    nMoves = 0;
    if (!lifted) {
      // 1) derive en pente douce : le grain de surface glisse d'une colonne vers la breche active la plus proche si la colonne voisine (cote breche) est plus basse
      for (int x = 0; x < W; x++) { int t = 0; while (t < SY && get(x, t) == 0) t++; hgt[x] = (uint8_t)(SY - t); }
      for (int d = 1; d < 128; d++) for (int k = 0; k < ng; k++) for (int side = 0; side < 2; side++) {
        if (dead[k]) continue;
        const int x = side ? xgs[k] + d : xgs[k] - d, s = side ? -1 : 1;
        if (x < 0 || x >= W || near[x] != k || hgt[x] == 0 || random(0, 100) >= 40) continue;
        const int xt = x + s, ty = SY - hgt[x];
        if (xt == xgs[k]) {   // dans la breche : il tombe
          if (get(xt, SY) == 0) { const int c = get(x, ty); put(x, ty, 0); dr(x, ty, 0); put(xt, SY, c); dr(xt, SY, c); hgt[x]--; nMoves++; }
        } else if (hgt[x] > hgt[xt] && SY - hgt[xt] - 1 >= 0) {
          const int c = get(x, ty), ny = SY - hgt[xt] - 1;
          put(x, ty, 0); dr(x, ty, 0); put(xt, ny, c); dr(xt, ny, c); hgt[x]--; hgt[xt]++; nMoves++;
        }
      }
    }
    // 2) chute / eboulement ; sous l'etagere seules les breches sont franchissables (jusqu'a ce que l'etagere soit levee)
    const float cur = sinf(frame * curSp + curPh);   // courant lateral lent (-1..1) : fait deriver le filet, le cone n'est plus centre ni regulier
    const int passes = lifted ? 2 : 1;
    for (int pass = 0; pass < passes; pass++) {
      const bool ltr = ((frame + pass) & 1);
      for (int y = GH - 2; y >= 0; y--) for (int xi = 0; xi < W; xi++) {
        const int x = ltr ? xi : W - 1 - xi, c = get(x, y);
        if (!c) continue;
        int nx = x, ny = y + 1;
        const bool cross = (!lifted && y == SY - 1), water = (lifted || y >= SY - 1);   // sous l'etagere : le sable chute DANS L'EAU (plus lent, flotte et oscille)
        if (get(x, y + 1) != 0 || (cross && !isGap[x])) {   // pose : glisse en pente, lentement (l'eau freine l'eboulement)
          if (random(0, 100) >= (lifted ? 35 + (int)(slideP[x] * 0.6f) : (int)slideP[x])) continue;   // sable plus ou moins collant selon la colonne
          const int dd = random(0, 2) ? 1 : -1; bool moved = false;
          for (int k = 0; k < 2 && !moved; k++) {
            const int tx = x + (k ? -dd : dd);
            if (tx >= 0 && tx < W && get(tx, y + 1) == 0 && (!cross || isGap[tx])) { nx = tx; moved = true; }
          }
          if (!moved) continue;
          { const int dxs = nx - x; for (int r = 0; r < 4; r++) {   // le grain peut continuer a rouler sur la pente (eboulis, pente irreguliere)
              if (random(0, 100) >= 45) break; const int tx2 = nx + dxs; if (tx2 < 0 || tx2 >= W || ny + 1 >= GH || get(nx, ny + 1) == 0 || get(tx2, ny + 1) != 0) break; nx = tx2; ny++; } }
        } else if (water) {   // chute libre dans l'eau : vitesse reduite et balancement lateral (le grain « plane » en descendant)
          if (random(0, 100) >= 60) continue;
          { const int r = random(0, 100); int dir = 0; if (r < 35) dir = random(0, 2) ? 1 : -1; else if (r < 35 + (int)(30 * fabsf(cur))) dir = cur > 0 ? 1 : -1;
            if (dir) { const int tx = x + dir; if (tx >= 0 && tx < W && get(tx, y + 1) == 0 && get(tx, y) == 0 && (!cross || isGap[tx])) nx = tx; } }
        }
        put(x, y, 0); dr(x, y, 0); put(nx, ny, c); dr(nx, ny, c); nMoves++;
      }
    }
    if (lifted) {   // 3) nivellement : le grain de sommet d'une colonne DESCEND la pente (jusqu'au minimum local, 48 colonnes max) si la chute est >= 2 : les pyramides se resorbent, le sable s'etale en paysage plein
      for (int x = 0; x < W; x++) { int h = 0; while (h < GH && get(x, GH - 1 - h) != 0) h++; hp[x] = (uint8_t)h; }
      for (int xi = 0; xi < W; xi++) {
        const int x = (frame & 1) ? xi : W - 1 - xi;
        if (hp[x] < 2 || random(0, 100) >= 45) continue;
        int bestE = -1, bestDrop = 1;
        for (int sg = 0; sg < 2; sg++) {
          const int d = sg ? 1 : -1; int e = x, st = 0;
          while (st < 48) { const int n2 = e + d; if (n2 < 0 || n2 >= W || hp[n2] >= hp[e]) break; e = n2; st++; }
          const int drop = (int)hp[x] - (int)hp[e]; if (e != x && drop >= 2 && drop > bestDrop) { bestDrop = drop; bestE = e; }
        }
        if (bestE < 0) continue;
        const int sy = GH - hp[x], ty = GH - 1 - hp[bestE]; if (ty < 0) continue;
        const int c = get(x, sy); put(x, sy, 0); dr(x, sy, 0); put(bestE, ty, c); dr(bestE, ty, c); hp[x]--; hp[bestE]++; nMoves++;
      }
    }    // 4) fin de cycle : breche bouchee par son cone -> morte (+ 0 a 3 nouvelles breches) ; plus aucune active (ou reserve vide) -> l'etagere LEVE : toute la reserve s'effondre
    //    sur les cones puis se nivelle ; quand plus rien ne bouge : paysage plein (mesure du remplissage), pause, balayage
    if (!lifted) {
      bool changed = false;
      for (int k = 0; k < ng; k++) {
        if (dead[k]) continue;
        const int xg = xgs[k];
        if (get(xg, SY + 1) != 0 && xg > 0 && xg < W - 1 && get(xg - 1, SY + 2) != 0 && get(xg, SY + 2) != 0 && get(xg + 1, SY + 2) != 0) blk[k]++; else blk[k] = 0;
        if (blk[k] > 50) { dead[k] = true; changed = true; }
      }
      if (changed) { recomputeNear(); addGaps((int)random(0, 4)); }
      int alive = 0; for (int k = 0; k < ng; k++) if (!dead[k]) alive++;
      int left = 0; for (int x = 0; x < W; x++) left += hgt[x];
      if (alive == 0 || left <= 40) { lifted = true; quiet = 0; liftT = millis(); }
    } else {
      quiet = (nMoves == 0) ? quiet + 1 : 0;
      if (quiet >= 20 || millis() - liftT > 90000UL) {
        int fill = 0; for (int y = 32; y < GH; y++) for (int x = 0; x < W; x++) if (get(x, y)) fill++;
        Serial.println("[DECO] sable2 cycle : chute " + String((liftT - cycleT0) / 1000.0f, 1) + " s + effondrement/nivellement " + String((millis() - liftT) / 1000.0f, 1) + " s = " + String((millis() - cycleT0) / 1000.0f, 1) + " s, remplissage " + String(fill * 100.0f / 4096.0f, 1) + " %");
        hold = 130;   // ~4 s de contemplation
      }
    }
  }
  free(g);
  return true;
}// -- LAVA LAMP (ambiance 8) : couleur de l'HUILE et couleur de la CIRE au choix (page Widgets) ou tirees au hasard ; la temperature de l'huile monte pendant l'ambiance (cire de plus en plus elastique,
// excroissances de plus en plus hautes). Voir le bloc LAVA LAMP plus haut. --
static bool decoAmbLava(unsigned long durMs, bool preview)
{
  LavaSt *L = (LavaSt *)s_amb.sand;
  static const uint8_t OILS[6][3] = {{8, 20, 80}, {52, 8, 90}, {0, 60, 62}, {80, 30, 8}, {14, 44, 18}, {10, 10, 44}};      // bleu nuit, violet, sarcelle, brun, vert sombre, indigo
  static const uint8_t WAXS[6][3] = {{255, 110, 0}, {255, 60, 150}, {255, 225, 40}, {0, 225, 255}, {120, 255, 60}, {255, 60, 40}};   // orange, rose, jaune, cyan, vert, rouge
  uint8_t oil[3], wax[3];
  if (decoAmbCol[8][0] >= 0) { oil[0] = (decoAmbCol[8][0] >> 16) & 255; oil[1] = (decoAmbCol[8][0] >> 8) & 255; oil[2] = decoAmbCol[8][0] & 255; } else memcpy(oil, OILS[random(0, 6)], 3);
  if (decoAmbCol[8][1] >= 0) { wax[0] = (decoAmbCol[8][1] >> 16) & 255; wax[1] = (decoAmbCol[8][1] >> 8) & 255; wax[2] = decoAmbCol[8][1] & 255; } else memcpy(wax, WAXS[random(0, 6)], 3);
  lavaInit(L, oil, wax);
  Serial.println(String("[DECO] lava lamp : huile ") + oil[0] + "," + oil[1] + "," + oil[2] + " cire " + wax[0] + "," + wax[1] + "," + wax[2] + " heap=" + String(ESP.getFreeHeap()));
  display->clearScreen();
  const unsigned long t0 = millis(); unsigned long last = 0;
  const float ramp = (float)((durMs * 3UL / 4UL) < 45000UL ? (durMs * 3UL / 4UL) : 45000UL) / 1000.0f;   // la temperature monte de 0 % (cire figee) a 100 % sur ~75 % de la duree (45 s max)
  uint8_t lv[128];
  while (millis() - t0 < durMs) {
    if (decoStop(preview)) return false;
    if (millis() - last < 33) { delay(2); continue; }
    last = millis();
    const float t = (millis() - t0) / 1000.0f, tg = (t >= ramp || ramp < 0.5f) ? 1.0f : ((t / ramp < 0.1f) ? 0.0f : (t / ramp - 0.1f) / 0.9f);   // v306 : depart a FROID (0 %), puis chauffe progressive
    lavaStep(L, tg, t); lavaBuild(L, tg, t);
    for (int y = 0; y < 32; y++) { lavaRow(y, lv); for (int x = 0; x < 128; x++) display->drawPixel(x, y, lavaColor(L, y, lv[x])); }
  }
  return true;
}static const char *decoAmbName(int s) { return s == 1 ? "plasma" : s == 2 ? "pluie" : s == 3 ? "etoiles" : s == 4 ? "vie" : s == 5 ? "liquide" : s == 6 ? "sable" : s == 7 ? "sable2" : "lava"; }

static bool decoRunAmbiance(bool preview)
{
  int s = decoAmbStyle;
  static int s_lastAmb = 0;
  if (s < 1 || s > 8) { do { s = random(1, 9); } while (s == s_lastAmb); }
  s_lastAmb = s;
  const unsigned long dur = (unsigned long)decoDur[4] * 1000UL;
  Serial.println(String("[DECO] widget ambiance ") + decoAmbName(s) + " (" + String(decoDur[4]) + " s) heap=" + String(ESP.getFreeHeap()));
  bool ok = (s == 1) ? decoAmbPlasma(dur, preview) : (s == 2) ? decoAmbRain(dur, preview) : (s == 3) ? decoAmbStars(dur, preview) : (s == 4) ? decoAmbLife(dur, preview) : (s == 5) ? decoAmbLiquid(dur, preview) : (s == 6) ? decoAmbSand(dur, preview) : (s == 7) ? decoAmbSand2(dur, preview) : decoAmbLava(dur, preview);
  display->clearScreen();
  return ok;
}

// ============ v276 -- Widget METEO (id 5) : Open-Meteo en HTTP simple (sans cle, sans TLS), position = page Lieu ============
// Une requete GET d'environ 740 octets (JSON ~580 o) toutes les 30 min au plus, faite au debut du widget (ecran « METEO... »),
// bornee a ~3,5 s ; echec = on garde la derniere valeur (valable 3 h), sinon le widget est saute. Aucun tampon dynamique.
struct DecoWx { bool valid; float temp, tmax, tmin; int code; bool day; unsigned long fetchedMs; };
static DecoWx s_wx = {false, 0, 0, 0, 0, true, 0};
static unsigned long s_wxLastTry = 0; static bool s_wxTried = false;

static bool decoJsonNum(const char *from, const char *key, double &out)
{
  const char *p = strstr(from, key);
  if (!p) return false;
  p += strlen(key);
  while (*p == ' ' || *p == '[') p++;
  char *e; out = strtod(p, &e);
  return e != p;
}

static bool decoWeatherFetch()
{
  s_wxTried = true; s_wxLastTry = millis();
  if (WiFi.status() != WL_CONNECTED) { Serial.println("[WX] pas de Wi-Fi"); return false; }
  const uint32_t maxA = ESP.getMaxAllocHeap();
  if (maxA < 12000) { Serial.println("[WX] tas insuffisant maxalloc=" + String(maxA)); return false; }
  const unsigned long t0 = millis();
  WiFiClient c;
  if (!c.connect("api.open-meteo.com", 80, 3000)) { Serial.println("[WX] connexion impossible (" + String(millis() - t0) + " ms)"); return false; }
  char req[420];   // v277 : 300 octets tronquaient la requete (307 o necessaires)
  const int rl = snprintf(req, sizeof(req),
           "GET /v1/forecast?latitude=%.4f&longitude=%.4f&current=temperature_2m,weather_code,is_day&daily=temperature_2m_max,temperature_2m_min&timezone=auto&forecast_days=1 HTTP/1.1\r\n"
           "Host: api.open-meteo.com\r\nUser-Agent: RecalBoxDMD\r\nAccept: application/json\r\nAccept-Encoding: identity\r\nConnection: close\r\n\r\n",
           decoLat, decoLon);
  if (rl <= 0 || rl >= (int)sizeof(req)) { Serial.println("[WX] requete tronquee (" + String(rl) + " o)"); c.stop(); return false; }
  c.print(req);
  char buf[1100]; size_t n = 0;   // v339 : plus statique (1,1 Ko de statique en moins)
  while (millis() - t0 < 3500 && (c.connected() || c.available()) && n < sizeof(buf) - 1) {
    const int a = c.available();
    if (a > 0) { const int r = c.read((uint8_t *)buf + n, (a < (int)(sizeof(buf) - 1 - n)) ? a : (int)(sizeof(buf) - 1 - n)); if (r > 0) n += (size_t)r; }
    else { delay(5); yield(); }
  }
  buf[n] = 0; c.stop();
  const char *cur = strstr(buf, "\"current\":{"), *dai = strstr(buf, "\"daily\":{");
  double t = 0, wc = 0, id = 1, mx = 0, mn = 0;
  if (!cur || !dai || !decoJsonNum(cur, "\"temperature_2m\":", t) || !decoJsonNum(cur, "\"weather_code\":", wc) || !decoJsonNum(cur, "\"is_day\":", id)
      || !decoJsonNum(dai, "\"temperature_2m_max\":", mx) || !decoJsonNum(dai, "\"temperature_2m_min\":", mn)) {
    Serial.println("[WX] reponse inexploitable (" + String((unsigned)n) + " o, " + String(millis() - t0) + " ms)");
    return false;
  }
  s_wx.temp = (float)t; s_wx.code = (int)wc; s_wx.day = (id != 0); s_wx.tmax = (float)mx; s_wx.tmin = (float)mn; s_wx.fetchedMs = millis(); s_wx.valid = true;
  Serial.println("[WX] OK " + String(t, 1) + " C code=" + String((int)wc) + " " + String(mn, 0) + "/" + String(mx, 0) + " (" + String((unsigned)n) + " o, " + String(millis() - t0) + " ms, maxalloc avant=" + String(maxA) + " apres=" + String(ESP.getMaxAllocHeap()) + ")");
  return true;
}

// classes : 0 clair, 1 eclaircies, 2 couvert, 3 brume, 4 bruine, 5 pluie, 6 neige, 7 averses, 8 orage
static int decoWxClass(int code)
{
  if (code == 0) return 0;
  if (code == 1 || code == 2) return 1;
  if (code == 45 || code == 48) return 3;
  if (code >= 51 && code <= 57) return 4;
  if (code >= 61 && code <= 67) return 5;
  if (code >= 71 && code <= 77) return 6;
  if (code >= 80 && code <= 82) return 7;
  if (code == 85 || code == 86) return 6;
  if (code >= 95) return 8;
  return 2;
}

static void decoWxCloudG(Adafruit_GFX &g, int cx, int cy, uint16_t col)
{
  g.fillCircle(cx - 7, cy + 3, 5, col); g.fillCircle(cx, cy - 1, 7, col); g.fillCircle(cx + 8, cy + 3, 5, col);
  g.fillRect(cx - 7, cy + 3, 16, 6, col);
}

// v301 -- icone meteo ANIMEE : f = numero d'image (50 ms). Dessinee dans un petit canevas puis recopiee d'un bloc (aucun clignotement).
// Soleil : rayons qui tournent et pulsent ; lune : etoiles qui scintillent ; nuages : derive lente ; pluie / bruine : gouttes qui tombent ;
// neige : flocons qui dansent ; brume : bandes qui ondulent ; orage : eclairs periodiques avec lueur.
static void decoWxIconG(Adafruit_GFX &g, int cls, bool day, int f)
{
  const int cx = 18, cy = 15;
  const uint16_t yel = 0xFFE0, lgrey = display->color565(190, 190, 205), dgrey = display->color565(105, 105, 120), blue = display->color565(70, 130, 255), white = 0xFFFF;
  const int drift = (int)lroundf(2.0f * sinf(f * 0.07f));
  auto sun = [&](int x, int y, int r) {
    g.fillCircle(x, y, r, yel);
    const float a0 = f * 0.05f; const int ext = (f / 8) & 1;
    for (int a = 0; a < 8; a++) { const float an = a * M_PI / 4.0f + a0; g.drawLine(x + (int)lroundf((r + 2) * cosf(an)), y + (int)lroundf((r + 2) * sinf(an)), x + (int)lroundf((r + 5 + ext) * cosf(an)), y + (int)lroundf((r + 5 + ext) * sinf(an)), yel); }
  };
  auto moon = [&](int x, int y) {
    g.fillCircle(x, y, 8, display->color565(255, 240, 180)); g.fillCircle(x + 4, y - 3, 7, 0);
    for (int k = 0; k < 5; k++) { if (((f / 5) + k * 3) % 7 < 4) g.drawPixel((x * 7 + k * 13 + 5) % 34 + 1, (y * 5 + k * 9 + 3) % 28 + 2, k & 1 ? white : display->color565(150, 150, 190)); }   // etoiles qui scintillent
  };
  switch (cls) {
    case 0: if (day) sun(cx, cy, 7); else moon(cx, cy); break;
    case 1: if (day) sun(cx - 5, cy - 4, 5); else moon(cx - 5, cy - 4); decoWxCloudG(g, cx + 3 + drift, cy + 3, lgrey); break;
    case 2: decoWxCloudG(g, cx - 3 - drift, cy - 5, dgrey); decoWxCloudG(g, cx + 2 + drift, cy + 2, lgrey); break;
    case 3: for (int i = 0; i < 4; i++) g.drawFastHLine(cx - 12 + (int)lroundf(3.0f * sinf(f * 0.09f + i * 1.3f)), cy - 8 + i * 5, 22, dgrey); break;
    case 4: case 5: case 7: {   // bruine / pluie / averses : gouttes qui tombent (bruine : courtes et lentes)
      decoWxCloudG(g, cx + drift / 2, cy - 4, dgrey);
      const int n = (cls == 4) ? 4 : 5, sp = (cls == 4) ? 1 : 2;
      for (int i = 0; i < n; i++) { const int y = cy + 6 + ((f * sp + i * 5) % 16), x = cx - 10 + i * 5 + (y - cy) / 6; if (cls == 4) g.drawPixel(x, y, blue); else g.drawLine(x, y, x - 1, y + 3, blue); }
      break; }
    case 6:   // neige : flocons qui dansent
      decoWxCloudG(g, cx + drift / 2, cy - 4, lgrey);
      for (int i = 0; i < 6; i++) { const int y = cy + 6 + ((f + i * 4) % 17), x = cx - 11 + i * 4 + (int)lroundf(1.6f * sinf(f * 0.12f + i)); g.drawPixel(x, y, white); g.drawPixel(x + 1, y, white); g.drawPixel(x, y + 1, white); }
      break;
    default: {   // orage : eclair toutes les ~3 s (4 images), lueur du nuage
      const int ph = f % 60; const bool flash = ph < 4;
      decoWxCloudG(g, cx + drift / 2, cy - 4, flash ? lgrey : dgrey);
      if (flash || (ph >= 10 && ph < 12)) { g.drawLine(cx + 1, cy + 5, cx - 3, cy + 11, yel); g.drawLine(cx - 3, cy + 11, cx + 2, cy + 11, yel); g.drawLine(cx + 2, cy + 11, cx - 2, cy + 17, yel); }
      break; }
  }
}
static void decoWxIcon(int cls, bool day) { decoWxIconG(*display, cls, day, 0); }   // image fixe (premier dessin du widget)

// v301 -- animation de l'icone pendant toute la duree du widget (canevas 36 x 32 = 2,3 Ko de tas, libere ensuite)
static bool decoWait(unsigned long durMs, bool preview);
static bool decoWxAnimate(int cls, bool day, unsigned long durMs, bool preview)
{
  GFXcanvas16 *cv = (ESP.getMaxAllocHeap() >= 9000) ? new GFXcanvas16(36, 32) : nullptr;
  if (!cv || !cv->getBuffer()) { delete cv; return decoWait(durMs, preview); }
  const unsigned long t0 = millis(); unsigned long last = 0; int f = 0;
  while (millis() - t0 < durMs) {
    if (decoStop(preview)) { delete cv; return false; }
    if (millis() - last < 50) { delay(2); continue; }
    last = millis();
    cv->fillScreen(0); decoWxIconG(*cv, cls, day, f++);
    display->drawRGBBitmap(0, 0, cv->getBuffer(), 36, 32);
  }
  delete cv; return true;
}
static bool decoDrawWeather()
{
  if (!s_wx.valid || (millis() - s_wx.fetchedMs) > 3UL * 3600UL * 1000UL) return false;
  const bool en = (uiLanguage == "en"), es = (uiLanguage == "es");
  static const char *cFr[] = {"CLAIR", "ECLAIRCIES", "COUVERT", "BRUME", "BRUINE", "PLUIE", "NEIGE", "AVERSES", "ORAGE"};
  static const char *cEn[] = {"CLEAR", "PARTLY", "CLOUDY", "FOG", "DRIZZLE", "RAIN", "SNOW", "SHOWERS", "STORM"};
  static const char *cEs[] = {"DESPEJADO", "NUBES", "CUBIERTO", "NIEBLA", "LLOVIZNA", "LLUVIA", "NIEVE", "CHUBASCOS", "TORMENTA"};
  const int cls = decoWxClass(s_wx.code);
  display->clearScreen(); display->setTextWrap(false);
  decoWxIcon(cls, s_wx.day);
  String pl = decoPlace; if (pl.length() > 15) pl = pl.substring(0, 15); pl.toUpperCase();
  display->setTextSize(1); display->setTextColor(display->color565(150, 150, 150)); display->setCursor(38, 0); display->print(pl);
  char tb[12]; snprintf(tb, sizeof(tb), "%d", (int)lroundf(s_wx.temp));
  display->setTextSize(2); display->setTextColor(0xFFE0); display->setCursor(38, 9); display->print(tb); { const int dx = display->getCursorX(); display->drawCircle(dx + 3, 11, 2, 0xFFE0); display->setCursor(dx + 8, 9); display->print("C"); }   // degre dessine (pas de dependance a la table de caracteres)
  char ln[28]; snprintf(ln, sizeof(ln), "%s %d/%d", (en ? cEn : es ? cEs : cFr)[cls], (int)lroundf(s_wx.tmin), (int)lroundf(s_wx.tmax));
  display->setTextSize(1); display->setTextColor(0x07FF); display->setCursor(38, 25); display->print(ln);
  return true;
}

// -- Widget STATISTIQUES (id 6) --
static bool decoDrawStats()
{
  if (s_st.total == 0) return false;
  const bool en = (uiLanguage == "en"), es = (uiLanguage == "es");
  const int dk = decoStatsDayKey();
  const uint16_t today = (dk >= 0 && s_st.day == dk) ? s_st.today : 0;
  int bg = -1, bs = -1; uint16_t gn = 0, sn = 0;
  for (int i = 0; i < STAT_GAMES; i++) if (s_st.g[i].name[0] && s_st.g[i].n > gn) { gn = s_st.g[i].n; bg = i; }
  for (int i = 0; i < STAT_SYS; i++)   if (s_st.s[i].name[0] && s_st.s[i].n > sn) { sn = s_st.s[i].n; bs = i; }
  display->clearScreen(); display->setTextWrap(false); display->setTextSize(1);
  char ln[32];
  snprintf(ln, sizeof(ln), "%s : %u", en ? "TODAY" : es ? "HOY" : "AUJOURD'HUI", (unsigned)today);
  display->setTextColor(0xFFE0);                           display->setCursor(0, 0);  display->print(ln);
  snprintf(ln, sizeof(ln), "TOTAL : %lu", (unsigned long)s_st.total);
  display->setTextColor(0x07FF);                           display->setCursor(0, 8);  display->print(ln);
  const char *lg = en ? "GAME" : es ? "JUEGO" : "JEU";
  if (bg >= 0) {
    char cnt[8]; snprintf(cnt, sizeof(cnt), " x%u", (unsigned)gn);
    int room = 21 - (int)strlen(lg) - 2 - (int)strlen(cnt); if (room < 4) room = 4;
    char nm[28]; strncpy(nm, s_st.g[bg].name, sizeof(nm) - 1); nm[sizeof(nm) - 1] = 0; if ((int)strlen(nm) > room) nm[room] = 0;
    snprintf(ln, sizeof(ln), "%s: %s%s", lg, nm, cnt);
    display->setTextColor(0xFFFF);                         display->setCursor(0, 16); display->print(ln);
  }
  if (bs >= 0) {
    char cnt[8]; snprintf(cnt, sizeof(cnt), " x%u", (unsigned)sn);
    snprintf(ln, sizeof(ln), "SYS: %s%s", s_st.s[bs].name, cnt);
    display->setTextColor(display->color565(0, 220, 90));  display->setCursor(0, 24); display->print(ln);
  }
  return true;
}
// ============ v283 -- Widget CITATIONS (id 7) : themes en fichiers /widgets/quotes/<langue>/<theme>.txt ============
// Une citation par ligne ; « texte | suite » : la suite est l'AUTEUR (affiche « - AUTEUR ») ou, si le texte finit par « ? »,
// la REPONSE d'une devinette (affichee apres une pause, en jaune). Lignes vides et lignes commencant par '#' ignorees.
// Lecture d'UNE ligne par saut aleatoire dans le fichier : rien n'est charge en RAM (tampon statique de 320 octets).

// Themes d'origine embarques (copies sur la SD par decoQuotesRestore()). Contenu d'ESSAI : le jeu complet suit apres relecture.
static const char QT_FR_BISCUIT[] PROGMEM =
  "Un petit pas aujourd'hui vaut mieux qu'un grand projet demain.\n"
  "La patience est la cle qui ouvre toutes les portes.\n"
  "Celui qui sourit a la difficulte l'a deja a moitie vaincue.\n"
  "Le meilleur moment pour commencer, c'est maintenant.\n"
  "Une bonne nouvelle viendra de l'endroit ou vous ne l'attendiez pas.\n"
  "Ne comptez pas les jours : faites que les jours comptent.\n"
  "Votre prochaine partie sera la meilleure.\n"
  "Le bonheur se cache dans les petites choses du quotidien.\n"
  "Qui sait ecouter entend bien plus que celui qui parle.\n"
  "Une porte se ferme, un niveau secret s'ouvre.\n";
static const char QT_FR_BLAGUES[] PROGMEM =
  "Pourquoi les plongeurs plongent-ils toujours en arriere ? | Parce que sinon ils tomberaient dans le bateau.\n"
  "Que dit un escargot quand il croise une limace ? | Regarde le nudiste !\n"
  "Quel est le comble pour un joueur de jeux video ? | De perdre sa vie sur un coup de tete.\n"
  "Pourquoi les fantomes ne mentent-ils jamais ? | Parce qu'on voit a travers eux.\n"
  "Quel est le fruit prefere des robots ? | La pomme... d'Adam.\n";
static const char QT_EN_FORTUNE[] PROGMEM =
  "A small step today beats a big plan tomorrow.\n"
  "Patience is the key that opens every door.\n"
  "The best time to start is right now. | Proverb\n";
static const char QT_ES_FORTUNE[] PROGMEM =
  "Un pequeno paso hoy vale mas que un gran plan manana.\n"
  "La paciencia es la llave que abre todas las puertas.\n"
  "El mejor momento para empezar es ahora. | Refran\n";

static const char QT_FR_QUIZ[] PROGMEM =
  "Quel herisson bleu est la mascotte de Sega ? | SONIC / TAILS / KNUCKLES | 1\n"
  "Quel jeu d'arcade de 1980 met en scene un gobeur de pastilles jaune ? | GALAXIAN / PAC-MAN / DIG DUG | 2\n"
  "En quelle annee est sorti Space Invaders (Taito) ? | 1976 / 1977 / 1978 | 3\n"
  "Quel jeu de tennis d'Atari (1972) a popularise le jeu video ? | BREAKOUT / PONG / ASTEROIDS | 2\n"
  "Comment s'appellent les pieces du jeu Tetris ? | DOMINOS / TETROMINOS / PENTOMINOS | 2\n"
  "Quel editeur japonais a cree Street Fighter II ? | CAPCOM / SNK / KONAMI | 1\n"
  "Quelle console portable de Nintendo est sortie en 1989 ? | GAME BOY / GAME GEAR / LYNX | 1\n"
  "Combien de bits possede la Super Nintendo ? | 8 BITS / 16 BITS / 32 BITS | 2\n"
  "Quel personnage porte l'epee dans The Legend of Zelda ? | ZELDA / LINK / GANON | 2\n"
  "Quel studio a cree le jeu Donkey Kong en 1981 ? | NINTENDO / SEGA / ATARI | 1\n";
static const char QT_EN_QUIZ[] PROGMEM =
  "Which blue hedgehog is the mascot of Sega? | SONIC / TAILS / MARIO | 1\n"
  "Which 1972 Atari game made video games popular? | BREAKOUT / PONG / ASTEROIDS | 2\n"
  "How many bits does the Super Nintendo have? | 8 BITS / 16 BITS / 32 BITS | 2\n";
static const char QT_ES_QUIZ[] PROGMEM =
  "Que erizo azul es la mascota de Sega? | SONIC / TAILS / MARIO | 1\n"
  "Cuantos bits tiene la Super Nintendo? | 8 BITS / 16 BITS / 32 BITS | 2\n"
  "En que ano salio Space Invaders? | 1976 / 1977 / 1978 | 3\n";static const char QT_FR_CELEBRES[] PROGMEM =
  "Il y a un spectacle plus grand que la mer, c'est le ciel ; il y a un spectacle plus grand que le ciel, c'est l'interieur de l'ame. | Victor Hugo, Les Miserables\n"
  "Le bon sens est la chose du monde la mieux partagee : car chacun pense en etre si bien pourvu, que ceux meme qui sont les plus difficiles a contenter en toute autre chose n'ont point coutume d'en desirer plus qu'ils n'en ont. | Rene Descartes, Discours de la methode\n"
  "L'homme n'est qu'un roseau, le plus faible de la nature, mais c'est un roseau pensant. Il ne faut pas que l'univers entier s'arme pour l'ecraser. | Blaise Pascal, Pensees\n"
  "L'homme est ne libre, et partout il est dans les fers. Tel se croit le maitre des autres, qui ne laisse pas d'etre plus esclave qu'eux. | Jean-Jacques Rousseau, Du contrat social\n"
  "Patience et longueur de temps font plus que force ni que rage. | Jean de La Fontaine, Le Lion et le Rat\n"
  "La plus grande chose du monde, c'est de savoir etre a soi. Il faut se reserver une arriere-boutique toute notre, toute franche, en laquelle nous establissons notre vraye liberte. | Michel de Montaigne, Essais\n"
  "Il faut manger pour vivre, et non pas vivre pour manger. | Moliere, L'Avare\n"
  "Science sans conscience n'est que ruine de l'ame. | Francois Rabelais, Pantagruel\n"
  "Je me presse de rire de tout, de peur d'etre oblige d'en pleurer. | Beaumarchais, Le Barbier de Seville\n"
  "La raison du plus fort est toujours la meilleure : nous l'allons montrer tout a l'heure. | Jean de La Fontaine, Le Loup et l'Agneau\n";
static const char QT_EN_FAMOUS[] PROGMEM =
  "To be, or not to be, that is the question: whether 'tis nobler in the mind to suffer the slings and arrows of outrageous fortune, or to take arms against a sea of troubles and by opposing end them. | William Shakespeare, Hamlet\n"
  "All the world's a stage, and all the men and women merely players; they have their exits and their entrances, and one man in his time plays many parts. | William Shakespeare, As You Like It\n"
  "Four score and seven years ago our fathers brought forth on this continent, a new nation, conceived in Liberty, and dedicated to the proposition that all men are created equal. | Abraham Lincoln, Gettysburg Address\n";
static const char QT_ES_CELEBRES[] PROGMEM =
  "En un lugar de la Mancha, de cuyo nombre no quiero acordarme, no ha mucho tiempo que vivia un hidalgo de los de lanza en astillero, adarga antigua, rocin flaco y galgo corredor. | Miguel de Cervantes, Don Quijote\n"
  "La libertad, Sancho, es uno de los mas preciosos dones que a los hombres dieron los cielos; con ella no pueden igualarse los tesoros que encierra la tierra ni el mar encubre. | Miguel de Cervantes, Don Quijote\n"
  "Que toda la vida es sueno, y los suenos, suenos son. | Calderon de la Barca, La vida es sueno\n";
char g_quoteThemeName[26] = "";   // v304 -- theme de citations tire (choix du fond d'image)
const uint16_t *g_qBg = nullptr;   // fond de la citation en cours (nullptr = noir)
uint16_t g_qCq = 0, g_qCa = 0xFFFF, g_qShCol = 0; bool g_qShadow = true, g_qOutline = false; uint8_t g_qDim = 55; int g_qX0 = 0, g_qX1 = 128, g_qY0 = 0, g_qY1 = 32;   // v312 : + fenetre verticale (evite les bordures claires du fond)   // v308 : fenetre de texte propre au fond (ex. devinettes : seulement la partie jaune)   // v306d : ombre (couleur) et luminosite du fond (% ; 55 par defaut : les fonds clairs nuisaient a la lisibilite)   // v305 -- couleurs du texte (question / reponse) et ombre portee, propres au fond (fichier <fond>.col)
static bool g_quoteQuiz = false;   // v285 : theme « quiz » en cours (pause de reflexion plus longue avant la reponse)

struct DecoQuoteSet { const char *lang; const char *name; const char *data; };
static const DecoQuoteSet DECO_QUOTE_SETS[] = {
  {"fr", "biscuit-chinois", QT_FR_BISCUIT}, {"fr", "blagues", QT_FR_BLAGUES},
  {"fr", "quiz-retrogaming", QT_FR_QUIZ},   {"en", "fortune-cookie", QT_EN_FORTUNE},  {"es", "galleta-fortuna", QT_ES_FORTUNE},
  {"en", "retro-quiz", QT_EN_QUIZ},         {"es", "quiz-retrogaming", QT_ES_QUIZ},
  {"fr", "citations-celebres", QT_FR_CELEBRES}, {"en", "famous-quotes", QT_EN_FAMOUS}, {"es", "citas-celebres", QT_ES_CELEBRES}};

static bool decoQuoteLangOk(const String &l) { return l == "fr" || l == "en" || l == "es"; }

static void decoQuoteMkdirs(const String &lang)
{
  if (!SD.exists("/widgets")) SD.mkdir("/widgets");
  if (!SD.exists("/widgets/quotes")) SD.mkdir("/widgets/quotes");
  const String d = "/widgets/quotes/" + lang;
  if (!SD.exists(d.c_str())) SD.mkdir(d.c_str());
}

// Ecrit les themes d'origine de la langue (ecrase les fichiers du meme nom). Retourne le nombre de fichiers ecrits.
int decoQuotesRestore(const String &lang)
{
  if (!decoQuoteLangOk(lang) || ESP.getMaxAllocHeap() < 12000) return -1;
  decoQuoteMkdirs(lang);
  int n = 0;
  for (unsigned i = 0; i < sizeof(DECO_QUOTE_SETS) / sizeof(DECO_QUOTE_SETS[0]); i++) {
    if (lang != DECO_QUOTE_SETS[i].lang) continue;
    const String p = "/widgets/quotes/" + lang + "/" + DECO_QUOTE_SETS[i].name + ".txt";
    SD.remove(p.c_str());
    File f = SD.open(p.c_str(), FILE_WRITE);
    if (!f) continue;
    const char *s = DECO_QUOTE_SETS[i].data; const size_t len = strlen_P(s);
    for (size_t o = 0; o < len; o += 64) { char tmp[64]; const size_t c = (len - o < 64) ? (len - o) : 64; memcpy_P(tmp, s + o, c); f.write((const uint8_t *)tmp, c); }
    f.close(); n++;
  }
  Serial.println("[QUOTES] themes d'origine restaures (" + lang + ") : " + String(n));
  return n;
}

// Liste des themes (noms sans .txt) de la langue : retourne le nombre (max `maxN`), noms dans names[i] (24 car. max).
static int decoQuoteList(const String &lang, char names[][26], int *sizes, int maxN)
{
  int n = 0;
  const String d = "/widgets/quotes/" + lang;
  File dir = SD.open(d.c_str());
  if (!dir || !dir.isDirectory()) { if (dir) dir.close(); return 0; }
  for (File e = dir.openNextFile(); e && n < maxN; e = dir.openNextFile()) {
    if (!e.isDirectory()) {
      String nm = e.name(); const int sl = nm.lastIndexOf('/'); if (sl >= 0) nm = nm.substring(sl + 1);
      if (nm.endsWith(".txt") && nm.length() > 4 && nm.length() <= 29) {
        nm = nm.substring(0, nm.length() - 4);
        strncpy(names[n], nm.c_str(), 25); names[n][25] = 0; sizes[n] = (int)e.size(); n++;
      }
    }
    e.close();
  }
  dir.close();
  return n;
}

// UTF-8 -> ASCII (la police n'a pas d'accents) : sur place.
static void decoAscii(char *s)
{
  char *w = s;
  for (const unsigned char *r = (const unsigned char *)s; *r; ) {
    const unsigned char c = *r;
    if (c < 0x80) { *w++ = (char)c; r++; }
    else if (c == 0xC3 && r[1]) {   // lettres latines accentuees (U+00C0..U+00FF)
      static const char MAP[] = "AAAAAAACEEEEIIIIDNOOOOOxOUUUUYTsaaaaaaaceeeeiiiidnooooo/ouuuuyty";
      const unsigned char k = r[1];
      *w++ = (k >= 0x80 && k <= 0xBF) ? MAP[k - 0x80] : '?'; r += 2;
    }
    else if (c == 0xC5 && r[1] == 0x93) { *w++ = 'o'; *w++ = 'e'; r += 2; }   // oe
    else if (c == 0xE2 && r[1] == 0x80 && r[2]) { *w++ = (r[2] == 0x99 || r[2] == 0x98) ? '\'' : (r[2] == 0x93 || r[2] == 0x94) ? '-' : '"'; r += 3; }   // apostrophes, tirets, guillemets
    else { *w++ = '?'; r++; while ((*r & 0xC0) == 0x80) r++; }
  }
  *w = 0;
}

// Tire une citation au hasard : text (<= 239 car.) et suite (<= 79 car.) ; retourne false s'il n'y a rien a afficher.
static bool decoQuotePick(char *text, size_t tn, char *suite, size_t sn)
{
  if (ESP.getMaxAllocHeap() < 12000) return false;
  const String lang = decoQuoteLangOk(uiLanguage) ? uiLanguage : String("fr");
  char names[24][26]; int sizes[24];   // v339 : plus statiques
  int n = decoQuoteList(lang, names, sizes, 24);
  if (n == 0) { decoQuotesRestore(lang); n = decoQuoteList(lang, names, sizes, 24); }   // 1er lancement : themes d'origine
  if (n == 0) return false;
  int cand[24], nc = 0;   // v296 : themes coches (liste separee par des virgules) ; aucun valide = tous
  if (decoQuoteTheme.length()) for (int i = 0; i < n; i++) if (quoteListHas(decoQuoteTheme, names[i])) cand[nc++] = i;
  const int t = (nc > 0) ? cand[random(0, nc)] : (int)random(0, n);   // plusieurs coches : tirage au hasard entre eux
  g_quoteQuiz = (strstr(names[t], "quiz") != nullptr);   // v285
  strncpy(g_quoteThemeName, names[t], sizeof(g_quoteThemeName) - 1); g_quoteThemeName[sizeof(g_quoteThemeName) - 1] = 0;   // v304 : pour le fond
  const String path = "/widgets/quotes/" + lang + "/" + names[t] + ".txt";
  File f = SD.open(path.c_str());
  if (!f) return false;
  const uint32_t sz = f.size();
  char line[330];   // v339 : plus statique
  bool ok = false;
  for (int attempt = 0; attempt < 6 && !ok && sz > 0; attempt++) {
    uint32_t off = (sz > 1) ? (uint32_t)random(0, (long)sz) : 0;
    f.seek(off);
    if (off > 0) { while (f.available() && f.read() != '\n') {} }   // fin de la ligne coupee
    if (!f.available()) { f.seek(0); }                               // fin du fichier : retour au debut
    size_t l = 0; int ch;
    while (f.available() && (ch = f.read()) >= 0 && ch != '\n') { if (ch != '\r' && l < sizeof(line) - 1) line[l++] = (char)ch; }
    line[l] = 0;
    char *p = line; while (*p == ' ') p++;
    if (*p == 0 || *p == '#') continue;
    decoAscii(p);
    char *bar = strstr(p, " | ");
    suite[0] = 0;
    if (bar) { *bar = 0; strncpy(suite, bar + 3, sn - 1); suite[sn - 1] = 0; }
    strncpy(text, p, tn - 1); text[tn - 1] = 0;
    ok = (text[0] != 0);
  }
  f.close();
  return ok;
}

// Affichage : defilement vertical d'un texte (+ suite). POLICE ET STYLE DE L'ECRAN DESCRIPTION DES JEUX (drawScoreScreen) :
// TomThumb 3x5, tout en MAJUSCULES, or (255,200,0), lignes CENTREES (avances reelles tomThumbCharAdvance()), pas de ligne de 8 px
// (4 lignes dans 32 px). Le texte est dessine UNE fois dans un GFXcanvas1 (1 bit) puis une fenetre de 32 lignes est recopiee point a
// point a chaque image (voir v282). La suite (auteur / reponse) est en blanc.
#define QUOTE_STEP_MS 100   // 1 pixel toutes les 100 ms (~10 px/s, ~1 s par ligne) : a ajuster apres essai sur la dalle
// ============ v287 -- QCM (quiz a choix multiples) ============
// Decoupe un texte en <= maxLines lignes de <= maxPx pixels (avances TomThumb), retourne le nombre de lignes, ou -1 si ca ne tient pas.
static int decoWrapTT(const char *t, char (*lines)[40], uint8_t *widths, int maxLines, int maxPx)
{
  const int len = (int)strlen(t); int i = 0, n = 0;
  while (i < len) {
    while (i < len && t[i] == ' ') i++;
    if (i >= len) break;
    if (n >= maxLines) return -1;
    int j = i, last = -1, w = 0;
    for (; j < len && j - i < 38; j++) { const int a = tomThumbCharAdvance(t[j]); if (w + a > maxPx) break; w += a; if (t[j] == ' ') last = j; }
    int cut = (j >= len) ? len : ((last > i) ? last : j);
    int l = cut - i; memcpy(lines[n], t + i, l); lines[n][l] = 0;
    while (l > 0 && lines[n][l - 1] == ' ') lines[n][--l] = 0;
    int lw = 0; for (int k = 0; k < l; k++) lw += tomThumbCharAdvance(lines[n][k]);
    widths[n] = (uint8_t)(lw > 255 ? 255 : lw); n++;
    i = cut;
  }
  return n;
}

static int decoTTWidth(const char *s) { int w = 0; for (; *s; s++) w += tomThumbCharAdvance(*s); return w; }

// ==================================================================
// v304 -- FONDS D'IMAGE DES CITATIONS : /widgets/quotes/bg/<fond>.raw565 (128 x 32, 8 192 octets, uint16 RGB565 natifs, meme format que les images du DMD).
// Choix du fichier : <theme>.raw565 si present ; sinon fond generique selon le nom du theme (« quiz » -> quiz.raw565, avec « retro » : quiz-retrogaming.raw565 d'abord ;
// biscuit / fortune / galleta -> biscuit-chinois ; celebre / famous / citas -> citations-celebres ; blague / joke / chiste -> blagues ; devinette / riddle / adivin -> devinettes).
// Aucun fichier = fond noir comme avant. Le fond est lu UNE fois par citation dans le tampon raw565FullBuf (8 Ko, deja alloue par drawRaw565) ; texte avec ombre portee.
// ==================================================================
// v326 -- ecrit /widgets/quotes/bg/<fichier> depuis le firmware (PROGMEM) s'il est ABSENT de la SD (jamais d'ecrasement). `file` = « nom.raw565 » ou « nom.col ». Retourne true si le fichier existe ensuite.
static bool decoBgEnsure(const char *file)
{
  char path[72]; snprintf(path, sizeof(path), "/widgets/quotes/bg/%s", file);
  if (SD.exists(path)) return true;
  for (unsigned i = 0; i < sizeof(DECO_BG_ASSETS) / sizeof(DECO_BG_ASSETS[0]); i++) {
    if (strcmp(DECO_BG_ASSETS[i].file, file) != 0) continue;
    if (!SD.exists("/widgets")) SD.mkdir("/widgets");
    if (!SD.exists("/widgets/quotes")) SD.mkdir("/widgets/quotes");
    if (!SD.exists("/widgets/quotes/bg")) SD.mkdir("/widgets/quotes/bg");
    File w = SD.open(path, FILE_WRITE); if (!w) return false;
    const uint8_t *s = DECO_BG_ASSETS[i].data; const size_t len = DECO_BG_ASSETS[i].len; bool ok = true;
    for (size_t o = 0; o < len; o += 256) { uint8_t tmp[256]; const size_t c = (len - o < 256) ? (len - o) : 256; memcpy_P(tmp, s + o, c); if (w.write(tmp, c) != c) { ok = false; break; } }
    w.close(); if (!ok) SD.remove(path);
    Serial.println(String("[DECO] fond ") + file + (ok ? " ecrit sur la SD (embarque dans le firmware)" : " : ECHEC d'ecriture"));
    return ok;
  }
  return false;
}
static bool decoQuoteBgTry(const char *name)
{
  char path[64]; snprintf(path, sizeof(path), "/widgets/quotes/bg/%s.raw565", name);
  { char fn[40]; snprintf(fn, sizeof(fn), "%s.raw565", name); decoBgEnsure(fn); }   // v326 : fond d'origine absent de la SD -> ecrit depuis le firmware
  File f = SD.open(path, FILE_READ); if (!f) return false;
  const size_t total = (size_t)RAW565_W * RAW565_H * sizeof(uint16_t);
  bool ok = false;
  if (f.size() == total) {
    if (!raw565FullBuf) raw565FullBuf = (uint16_t *)malloc(total);
    if (raw565FullBuf && f.read((uint8_t *)raw565FullBuf, total) == total) ok = true;
  }
  f.close();
  if (ok) {
    g_qBg = raw565FullBuf;
    // v305 : couleurs propres au fond : /widgets/quotes/bg/<fond>.col = « RRGGBB RRGGBB [RRGGBB|-] » (question, reponse, ombre ; « - » = pas d'ombre)
    snprintf(path, sizeof(path), "/widgets/quotes/bg/%s.col", name);
    { char fn[40]; snprintf(fn, sizeof(fn), "%s.col", name); decoBgEnsure(fn); }   // v326
    File cf = SD.open(path, FILE_READ);
    if (cf) { char b[40]; const int n = cf.read((uint8_t *)b, sizeof(b) - 1); cf.close(); if (n > 0) { b[n] = 0; unsigned q = 0, a = 0; int dm = -1, wx0 = -1, wx1 = -1, wy0 = -1, wy1 = -1; char sh[8] = ""; if (sscanf(b, "%x %x %7s %d %d %d %d %d", &q, &a, sh, &dm, &wx0, &wx1, &wy0, &wy1) >= 2) { g_qCq = display->color565((q >> 16) & 255, (q >> 8) & 255, q & 255); g_qCa = display->color565((a >> 16) & 255, (a >> 8) & 255, a & 255); g_qShadow = (sh[0] != '-'); if (g_qShadow && sh[0]) { g_qOutline = (sh[0] == 'o' || sh[0] == 'O'); const unsigned sc = strtoul(g_qOutline ? sh + 1 : sh, nullptr, 16); g_qShCol = display->color565((sc >> 16) & 255, (sc >> 8) & 255, sc & 255); } if (dm >= 10 && dm <= 100) g_qDim = (uint8_t)dm; if (wx0 >= 0 && wx1 > wx0 + 30 && wx1 <= 128) { g_qX0 = wx0; g_qX1 = wx1; } if (wy0 >= 0 && wy1 > wy0 + 16 && wy1 <= 32) { g_qY0 = wy0; g_qY1 = wy1; } } } }
  }
  return ok;
}
static void decoQuoteBgLoadImpl();
static void decoQuoteBgLoad() { decoQuoteBgLoadImpl(); Serial.println(String("[DECO] fond citation : theme=") + g_quoteThemeName + (g_qBg ? " -> fond charge" : " -> aucun fond (noir)") + ", heap=" + String(ESP.getMaxAllocHeap())); }
static void decoQuoteBgLoadImpl()
{
  g_qBg = nullptr; g_qCq = display->color565(255, 200, 0); g_qCa = 0xFFFF; g_qShadow = true; g_qShCol = 0; g_qDim = 80; g_qX0 = 0; g_qX1 = 128; g_qY0 = 0; g_qY1 = 32; g_qOutline = true;   // v309 : CONTOUR noir complet des lettres par defaut, fond plus lumineux (80 %)
  // v314 : en lecture de playlist le tas est bas, mais le tampon raw565FullBuf (8 Ko) EXISTE deja (image brute des GIF raw565pack) : on le reutilise, la garde ne porte que sur l'ouverture du fichier ; sinon il faut pouvoir l'allouer
  if (ESP.getMaxAllocHeap() < (raw565FullBuf ? 4500 : 8192 + 4500)) { Serial.println("[DECO] fond citation : tas insuffisant (maxalloc=" + String(ESP.getMaxAllocHeap()) + ")"); return; }
  String n = g_quoteThemeName; n.toLowerCase();
  if (decoQuoteBgTry(g_quoteThemeName)) return;
  if (n.indexOf("quiz") >= 0) { if (n.indexOf("retro") >= 0 && decoQuoteBgTry("quiz-retrogaming")) return; decoQuoteBgTry("quiz"); return; }
  if (n.indexOf("biscuit") >= 0 || n.indexOf("fortune") >= 0 || n.indexOf("galleta") >= 0) { decoQuoteBgTry("biscuit-chinois"); return; }
  if (n.indexOf("celebre") >= 0 || n.indexOf("famous") >= 0 || n.indexOf("citas") >= 0) { decoQuoteBgTry("citations-celebres"); return; }
  if (n.indexOf("blague") >= 0 || n.indexOf("joke") >= 0 || n.indexOf("chiste") >= 0) { decoQuoteBgTry("blagues"); return; }
  if (n.indexOf("devinette") >= 0 || n.indexOf("riddle") >= 0 || n.indexOf("adivin") >= 0) { decoQuoteBgTry("devinettes"); return; }
}
static inline uint16_t decoQBgPx(int x, int y)   // pixel du fond, assombri (g_qDim %)
{
  if (!g_qBg) return 0;
  const uint16_t c = g_qBg[y * 128 + x]; if (g_qDim >= 100) return c;
  const uint32_t r = ((c >> 11) & 31) * g_qDim / 100, gg = ((c >> 5) & 63) * g_qDim / 100, b = (c & 31) * g_qDim / 100;
  return (uint16_t)((r << 11) | (gg << 5) | b);
}
static void decoQBgRect(int x, int y, int w, int h)   // repeint une zone avec le fond (ou en noir)
{
  for (int yy = y; yy < y + h; yy++) { if (yy < 0 || yy >= 32) continue; for (int xx = x; xx < x + w; xx++) if (xx >= 0 && xx < 128) display->drawPixel(xx, yy, decoQBgPx(xx, yy)); }
}
static void decoQText(int x, int y, uint16_t col, const char *s)   // texte TomThumb avec ombre portee noire quand il y a un fond
{
  if (g_qBg && g_qShadow) { display->setTextColor(g_qShCol); if (g_qOutline) { for (int oy = -1; oy <= 1; oy++) for (int ox = -1; ox <= 1; ox++) if (ox || oy) { display->setCursor(x + ox, y + oy); display->print(s); } } else { display->setCursor(x + 1, y + 1); display->print(s); } }
  display->setTextColor(col); display->setCursor(x, y); display->print(s);
}
// Retourne 1 = termine, 0 = interrompu, -1 = pas un QCM valide (l'appelant retombe sur l'affichage « question | reponse »).
static int decoDrawQcm(const char *qIn, const char *sIn, bool preview)
{
  char S[80], Q[240], ql[3][40]; uint8_t qw[3];   // v340 : plus statiques
  char al[3][2][40]; uint8_t aw[3][2]; int an[3], bx[3], bw[3], bh[3];   // v340 : lignes de chaque reponse (1 ou 2)
  strncpy(S, sIn, sizeof(S) - 1); S[sizeof(S) - 1] = 0;
  char *bar = strstr(S, " | "); if (!bar) return -1;
  *bar = 0; const int correct = atoi(bar + 3);
  char *ch[3]; int nc = 0; char *p = S;
  while (nc < 3) { ch[nc++] = p; char *sep = strstr(p, " / "); if (!sep) break; *sep = 0; p = sep + 3; }
  if (nc < 2 || correct < 1 || correct > nc) return -1;
  for (char *c = S; c < S + sizeof(S); c++) *c = (char)toupper((unsigned char)*c);
  strncpy(Q, qIn, sizeof(Q) - 1); Q[sizeof(Q) - 1] = 0; for (char *c = Q; *c; c++) *c = (char)toupper((unsigned char)*c);
  const int nql = decoWrapTT(Q, ql, qw, 3, 124);
  if (nql < 1) return -1;

  const uint16_t white = 0xFFFF, red = display->color565(255, 50, 50), green = display->color565(0, 230, 70), grey = display->color565(55, 55, 55), blueBar = display->color565(0, 110, 255), gold = display->color565(255, 200, 0);
  const uint16_t cc[3] = {red, white, green}, c2[2] = {red, green};
  const int zw = 128 / nc, cy = nql * 6 + 3;   // zone de chaque choix ; ordonnee du haut de la ligne des choix
  decoQuoteBgLoad();   // v304 : fond d'image du theme (ou noir)
  if (g_qBg) decoQBgRect(0, 0, 128, 32); else display->clearScreen();
  display->setTextWrap(false); display->setFont(&TomThumb);
  for (int i = 0; i < nql; i++) decoQText((128 - qw[i]) / 2, i * 6 + 5, white, ql[i]);
  // v340 -- une reponse trop longue passe sur 2 LIGNES (si la question tient sur 2 lignes au plus : sinon pas la place) au lieu d'etre tronquee ; plus de place nulle part = tronquee comme avant
  auto drawCh = [&](int k, uint16_t col) { for (int l = 0; l < an[k]; l++) decoQText(k * zw + (zw - aw[k][l]) / 2, cy + 5 + l * 6, col, al[k][l]); };
  for (int k = 0; k < nc; k++) {
    an[k] = 0;
    if (nql <= 2 && decoTTWidth(ch[k]) > zw - 2) {
      char tmp[80]; strncpy(tmp, ch[k], sizeof(tmp) - 1); tmp[sizeof(tmp) - 1] = 0;
      // v350 : la DERNIERE reponse sur 2 lignes est plus etroite de 8 px (le chiffre du decompte occupe x 119-127, y 25-31)
      int r = decoWrapTT(tmp, al[k], aw[k], 2, (k == nc - 1) ? zw - 10 : zw - 2);
      if (r < 0 && k == nc - 1) r = decoWrapTT(tmp, al[k], aw[k], 2, zw - 2);
      if (r >= 1 && r <= 2) an[k] = r;
    }
    if (an[k] == 0) {   // 1 ligne, tronquee a la largeur de sa zone (comportement d'avant)
      while (strlen(ch[k]) > 1 && decoTTWidth(ch[k]) > zw - 2) ch[k][strlen(ch[k]) - 1] = 0;
      strncpy(al[k][0], ch[k], sizeof(al[k][0]) - 1); al[k][0][sizeof(al[k][0]) - 1] = 0; aw[k][0] = (uint8_t)decoTTWidth(al[k][0]); an[k] = 1;
    }
    int mn = 128, mx = 0;
    for (int l = 0; l < an[k]; l++) { const int x = k * zw + (zw - aw[k][l]) / 2; if (x < mn) mn = x; if (x + aw[k][l] > mx) mx = x + aw[k][l]; }
    bx[k] = mn; bw[k] = mx - mn; bh[k] = 7 + (an[k] - 1) * 6;
    drawCh(k, nc == 2 ? c2[k] : cc[k]);
  }
  Serial.println("[DECO] qcm reponses : lignes=" + String(an[0]) + "/" + String(an[1]) + "/" + String(nc > 2 ? an[2] : 0) + " largeurs=" + String(aw[0][0]) + "," + String(aw[0][1]) + " " + String(aw[1][0]) + "," + String(aw[1][1]) + " " + String(nc > 2 ? aw[2][0] : 0) + "," + String(nc > 2 ? aw[2][1] : 0) + " zone=" + String(zw) + " | " + String(al[0][0]) + (an[0] > 1 ? String(" / ") + al[0][1] : String("")) + " ; " + String(al[1][0]) + (an[1] > 1 ? String(" / ") + al[1][1] : String("")) + " ; " + String(nc > 2 ? al[2][0] : "") + ((nc > 2 && an[2] > 1) ? String(" / ") + al[2][1] : String("")));
  Serial.println("[DECO] qcm : " + String(nql) + " ligne(s), " + String(nc) + " choix, bonne reponse " + String(correct) + ", heap=" + String(ESP.getFreeHeap()));
  // decompte : barre (118 px) + chiffre des secondes
  const unsigned long totalMs = (nql >= 3 ? 9000UL : 7000UL), t0 = millis();
  int lastW = 118, lastSec = -1; bool red3 = false;
  display->fillRect(0, 28, 118, 3, blueBar);
  while (millis() - t0 < totalMs) {
    if (decoStop(preview)) { display->setFont(NULL); return 0; }
    const unsigned long el = millis() - t0, left = totalMs - el;
    const int w = (int)(118UL * left / totalMs);
    if (w < lastW) decoQBgRect(w, 28, lastW - w, 3);
    lastW = w;
    if (left <= 3000UL && !red3) { red3 = true; display->fillRect(0, 28, w > 0 ? w : 0, 3, red); }
    const int sec = (int)((left + 999UL) / 1000UL);
    if (sec != lastSec) { lastSec = sec; decoQBgRect(119, 25, 9, 7); char sb[6]; snprintf(sb, sizeof(sb), "%d", sec); decoQText(122, 31, red3 ? red : gold, sb); }
    delay(40);
  }
  // reponse : les mauvais choix s'eteignent, le bon clignote puis reste souligne
  decoQBgRect(0, 25, 128, 7);
  const int a = correct - 1;
  for (int k = 0; k < nc; k++) if (k != a) { decoQBgRect(bx[k], cy, bw[k] + 2, bh[k]); drawCh(k, grey); }
  for (int b = 0; b < 6; b++) {
    decoQBgRect(bx[a], cy, bw[a] + 2, bh[a] + 2);
    if (b % 2 == 0) { drawCh(a, green); display->drawFastHLine(bx[a], cy + bh[a], bw[a], green); }
    const unsigned long e = millis() + 250UL; while (millis() < e) { if (decoStop(preview)) { display->setFont(NULL); return 0; } delay(20); }
  }
  decoQBgRect(bx[a], cy, bw[a] + 2, bh[a] + 2); drawCh(a, green); display->drawFastHLine(bx[a], cy + bh[a], bw[a], green);   // v313 : la bonne reponse RESTE affichee (soulignee) apres le clignotement
  const unsigned long e2 = millis() + 4500UL; while (millis() < e2) { if (decoStop(preview)) { display->setFont(NULL); return 0; } delay(20); }
  display->setFont(NULL);
  return 1;
}
// v286 -- icones du quiz (11x11) : bulle « ? » et coche, une chaine de 11 caracteres par ligne ('#' = allume)
static const char *const QUIZ_ICON_Q[11] = {".#########.", "#.........#", "#...###...#", "#..#...#..#", "#......#..#", "#.....#...#", "#....#....#", "#.........#", "#....#....#", ".#########.", "..##......."};
static const char *const QUIZ_ICON_OK[11] = {"..........#", ".........##", "........##.", "#......##..", "##....##...", ".##..##....", "..####.....", "...##......", "...........", "...........", "..........."};
static bool decoDrawQuote(const char *qIn, const char *suiteIn, bool preview)
{
  const int PITCH = 8;
  const bool quiz = g_quoteQuiz;
  decoQuoteBgLoad();   // v308 : fond d'image du theme (et sa fenetre de texte) AVANT la mise en lignes
  const int XO = quiz ? 14 : g_qX0, XE = g_qX1, WMAX = quiz ? 110 : (g_qX1 - g_qX0 - (g_qX0 > 0 || g_qX1 < 128 ? 2 : 4));   // quiz : 14 px reserves a gauche pour l'icone ; fond a fenetre : on reste dans la partie utile
  char Q[240], S[80], lines[16][40]; uint8_t widths[16]; int n = 0;   // v339 : plus statiques (1 Ko de statique en moins)
  strncpy(Q, qIn, sizeof(Q) - 1); Q[sizeof(Q) - 1] = 0; for (char *c = Q; *c; c++) *c = (char)toupper((unsigned char)*c);
  strncpy(S, suiteIn ? suiteIn : "", sizeof(S) - 1); S[sizeof(S) - 1] = 0; for (char *c = S; *c; c++) *c = (char)toupper((unsigned char)*c);
  auto wrap = [&](const char *t) {
    const int len = (int)strlen(t); int i = 0;
    while (i < len && n < 16) {
      while (i < len && t[i] == ' ') i++;
      if (i >= len) break;
      int j = i, last = -1, w = 0;
      for (; j < len && j - i < 38; j++) { const int a = tomThumbCharAdvance(t[j]); if (w + a > WMAX) break; w += a; if (t[j] == ' ') last = j; }
      int cut = (j >= len) ? len : ((last > i) ? last : j);
      int l = cut - i; memcpy(lines[n], t + i, l); lines[n][l] = 0;
      while (l > 0 && lines[n][l - 1] == ' ') lines[n][--l] = 0;
      int lw = 0; for (int k = 0; k < l; k++) lw += tomThumbCharAdvance(lines[n][k]);
      widths[n] = (uint8_t)(lw > 255 ? 255 : lw); n++;
      i = cut;
    }
  };
  wrap(Q);
  const int nq = n;                                             // lignes du texte
  const bool answer = (S[0] && Q[strlen(Q) - 1] == '?');        // devinette : reponse revelee apres une pause
  if (S[0] && n < 15) {
    lines[n][0] = 0; widths[n] = 0; n++;                        // ligne vide
    if (answer) wrap(S); else { char a[90]; snprintf(a, sizeof(a), "- %s", S); wrap(a); }
  }
  if (n == 0) return true;
  if (ESP.getMaxAllocHeap() < 8000) { Serial.println("[DECO] citation : tas insuffisant"); return true; }
  GFXcanvas1 cvs(128, n * PITCH);
  const uint8_t *buf = cvs.getBuffer();
  if (!buf) { Serial.println("[DECO] citation : canvas non alloue"); return true; }
  cvs.fillScreen(0); cvs.setTextWrap(false); cvs.setFont(&TomThumb); cvs.setTextColor(1);
  for (int i = 0; i < n; i++) { cvs.setCursor(XO + ((XE - XO) - widths[i]) / 2, i * PITCH + 5); cvs.print(lines[i]); }
  const int H = n * PITCH;
  const int VY0 = g_qY0, VY1 = g_qY1, VH = VY1 - VY0;   // v312 : fenetre verticale du texte (lignes de la dalle)
  const bool scrolls = H > VH;
  const int maxOff = scrolls ? (H - VH) : 0;
  const uint16_t cq = g_qCq, ca = g_qCa;   // v305 : couleurs du fond (or / blanc par defaut)
  Serial.println("[DECO] citation (TomThumb) : " + String(n) + " lignes (" + String(nq) + " de texte" + (answer ? ", reponse" : "") + "), " + (scrolls ? String("defile ") + String(maxOff) + " px" : String("fixe")) + ", heap=" + String(ESP.getFreeHeap()));
  int shownRows = H;   // lignes de pixels visibles (la reponse d'une devinette est masquee au debut)
  auto blit = [&](int off) {
    const int base = scrolls ? 0 : -((VH - H) / 2);
    for (int y = 0; y < 32; y++) {
      if (y < VY0 || y >= VY1) { for (int x = 0; x < 128; x++) display->drawPixel(x, y, decoQBgPx(x, y)); continue; }
      const int sy = base + off + (y - VY0);
      if (sy < 0 || sy >= H || sy >= shownRows) { for (int x = 0; x < 128; x++) display->drawPixel(x, y, decoQBgPx(x, y)); continue; }
      const uint16_t col = (sy / PITCH > nq) ? ca : cq;
      const uint8_t *row = buf + (size_t)sy * 16, *prv = (sy > 0 && sy - 1 < shownRows) ? buf + (size_t)(sy - 1) * 16 : nullptr, *nxt = (sy + 1 < H && sy + 1 < shownRows) ? buf + (size_t)(sy + 1) * 16 : nullptr;
      for (int x = 0; x < 128; x++) {
        uint16_t c;
        if (row[x >> 3] & (0x80 >> (x & 7))) c = col;
        else if (g_qBg && g_qShadow && g_qOutline && ((prv && ((x > 0 && (prv[(x - 1) >> 3] & (0x80 >> ((x - 1) & 7)))) || (prv[x >> 3] & (0x80 >> (x & 7))) || (x < 127 && (prv[(x + 1) >> 3] & (0x80 >> ((x + 1) & 7)))))) || (nxt && ((x > 0 && (nxt[(x - 1) >> 3] & (0x80 >> ((x - 1) & 7)))) || (nxt[x >> 3] & (0x80 >> (x & 7))) || (x < 127 && (nxt[(x + 1) >> 3] & (0x80 >> ((x + 1) & 7)))))) || (x > 0 && (row[(x - 1) >> 3] & (0x80 >> ((x - 1) & 7)))) || (x < 127 && (row[(x + 1) >> 3] & (0x80 >> ((x + 1) & 7)))))) c = g_qShCol;   // contour complet (8 voisins)
        else if (g_qBg && g_qShadow && !g_qOutline && prv && x > 0 && (prv[(x - 1) >> 3] & (0x80 >> ((x - 1) & 7)))) c = g_qShCol;   // ombre portee (texte decale de 1,1)
        else c = decoQBgPx(x, y);
        display->drawPixel(x, y, c);
      }
    }
  };
  auto icon = [&]() {
    if (!quiz) return;
    const char *const *ic = (shownRows < H) ? QUIZ_ICON_Q : QUIZ_ICON_OK;
    const uint16_t c = (shownRows < H) ? display->color565(0, 200, 255) : display->color565(0, 255, 120);
    for (int y = 0; y < 11; y++) for (int x = 0; x < 11; x++) display->drawPixel(x, y, (ic[y][x] == '#') ? c : decoQBgPx(x, y));
  };
  auto waitMs = [&](unsigned long ms) -> bool { const unsigned long e = millis() + ms; while (millis() < e) { if (decoStop(preview)) return false; delay(20); } return true; };
  int off = 0;
  if (answer) shownRows = nq * PITCH;
  blit(off); icon();
  unsigned long qWait = scrolls ? 3000UL : (4000UL + (unsigned long)strlen(Q) * 40UL);
  if (answer && g_quoteQuiz) qWait = 6000UL + (unsigned long)strlen(Q) * 40UL;   // v285 : temps de reflexion du quiz
  if (!waitMs(qWait)) return false;
  if (answer) { shownRows = H; blit(off); icon(); if (!waitMs(g_quoteQuiz ? 5000UL : (scrolls ? 1500UL : 4000UL))) return false; }
  if (scrolls) {
    for (off = 1; off <= maxOff; off++) {
      const unsigned long t0 = millis();
      if (decoStop(preview)) return false;
      blit(off); icon();
      while (millis() - t0 < QUOTE_STEP_MS) { if (decoStop(preview)) return false; delay(2); }
    }
    if (!waitMs(3000UL)) return false;
  }
  return true;
}
// Boucle commune d'un widget : retourne true si la duree est ecoulee ou si le widget a ete interrompu (le cycle s'arrete alors).
// Memes conditions d'arret que showClock() : commande MQTT en attente, page web ouverte (hors apercu), « Reprendre DMD » pendant un apercu.
static bool decoWait(unsigned long durMs, bool preview)
{
  const unsigned long t0 = millis();
  while (millis() - t0 < durMs) {
    if (decoStop(preview)) return false;
    delay(20);
  }
  return true;
}
// ==================================================================
// v302 -- FOND « CIEL » COMMUN (meteo x moment de la journee), anime : sert de decor aux widgets Meteo et Date (puis aux autres).
// Tout est dessine dans un canevas 128 x 32 (8 Ko de tas, libere ensuite) recopie d'un bloc a chaque image (50 ms) : aucun clignotement.
// Degrade selon l'heure locale (nuit, aube, matin, apres-midi, couchant), grise / assombri par la meteo ; petit astre (soleil / lune) qui parcourt le ciel
// selon l'heure ; etoiles la nuit ; nuages qui derivent ; pluie / bruine / averses ; neige ; brume ; orage avec eclairs. Textes avec ombre portee noire.
// ==================================================================
struct SkyKey { float h; uint8_t t[3], b[3]; };
static const SkyKey SKYK[9] = {{0.0f, {5, 8, 30}, {14, 20, 50}}, {4.5f, {5, 8, 30}, {14, 20, 50}}, {6.5f, {40, 50, 110}, {230, 120, 70}}, {9.0f, {50, 120, 220}, {140, 200, 250}},
  {14.0f, {30, 110, 230}, {120, 190, 245}}, {18.0f, {30, 110, 230}, {120, 190, 245}}, {19.8f, {50, 40, 110}, {240, 110, 60}}, {21.5f, {5, 8, 30}, {14, 20, 50}}, {24.0f, {5, 8, 30}, {14, 20, 50}}};
static inline uint8_t skyMix(uint8_t a, uint8_t b, float t) { return (uint8_t)(a + (b - a) * t); }
static void skyCols(float h, uint8_t *top, uint8_t *bot)
{
  for (int i = 0; i < 8; i++) if (h >= SKYK[i].h && h <= SKYK[i + 1].h) {
    const float t = (h - SKYK[i].h) / (SKYK[i + 1].h - SKYK[i].h);
    for (int c = 0; c < 3; c++) { top[c] = skyMix(SKYK[i].t[c], SKYK[i + 1].t[c], t); bot[c] = skyMix(SKYK[i].b[c], SKYK[i + 1].b[c], t); }
    return;
  }
  for (int c = 0; c < 3; c++) { top[c] = SKYK[0].t[c]; bot[c] = SKYK[0].b[c]; }
}
// v318 -- le ciel suit les heures REELLES de lever / coucher du soleil (ephemeride) : le modele du ciel est cale sur lever 6 h / coucher 21 h, l'heure reelle y est ramenee par une
// fonction lineaire par morceaux (jour : [lever, coucher] -> [6, 21] ; nuit : [coucher, lever] -> [21, 30]). Sans position (page Lieu) : modele tel quel.
static float s_skyRise = 6.0f, s_skySet = 21.0f;
static float skyEffHour(float h)
{
  while (h >= 24.0f) h -= 24.0f;
  const float r = s_skyRise, s = s_skySet;
  if (h >= r && h <= s) return 6.0f + (h - r) / (s - r) * 15.0f;
  const float n = (h > s) ? (h - s) : (h + 24.0f - s), nl = r + 24.0f - s;
  float e = 21.0f + n / nl * 9.0f; if (e >= 24.0f) e -= 24.0f;
  return e;
}
static void skyCloud(Adafruit_GFX &g, int x, int y, uint16_t col)
{
  g.fillCircle(x + 4, y + 5, 4, col); g.fillCircle(x + 11, y + 3, 5, col); g.fillCircle(x + 19, y + 5, 4, col); g.fillRect(x + 4, y + 5, 16, 4, col);
}
// cls : classe meteo 0..8 (voir decoWxClass) ; hour : heure locale decimale ; f : numero d'image
static void skyDraw(Adafruit_GFX &g, float hour, int cls, int f)
{
  uint8_t top[3], bot[3]; skyCols(hour, top, bot);
  static const float KG[9] = {0.0f, 0.2f, 0.55f, 0.5f, 0.55f, 0.65f, 0.55f, 0.65f, 0.8f};
  const uint8_t grey[3] = {95, 100, 115};
  for (int c = 0; c < 3; c++) { top[c] = skyMix(top[c], grey[c], KG[cls]); bot[c] = skyMix(bot[c], grey[c], KG[cls] * 0.8f); }
  if (cls == 8) { const uint8_t d1[3] = {10, 10, 24}, d2[3] = {30, 30, 50}; for (int c = 0; c < 3; c++) { top[c] = skyMix(top[c], d1[c], 0.5f); bot[c] = skyMix(bot[c], d2[c], 0.4f); } }
  const bool flash = (cls == 8 && (f % 60) < 3);
  for (int y = 0; y < 32; y++) {
    uint8_t c[3]; for (int k = 0; k < 3; k++) { c[k] = (uint8_t)(skyMix(top[k], bot[k], y / 31.0f) * 0.55f); }
    if (flash) { c[0] = skyMix(c[0], 200, 0.28f); c[1] = skyMix(c[1], 200, 0.28f); c[2] = skyMix(c[2], 255, 0.28f); }
    g.drawFastHLine(0, y, 128, display->color565(c[0], c[1], c[2]));
  }
  const bool night = (hour < 5.5f || hour >= 21.0f);
  if ((cls == 0 || cls == 1) && night) {   // etoiles qui scintillent
    for (int i = 0; i < 16; i++) if (((f / 5) + i * 3) % 7 < 5) g.drawPixel((i * 53 + 7) % 126 + 1, (i * 29 + 3) % 18 + 1, (i & 1) ? display->color565(190, 190, 220) : display->color565(110, 110, 150));
  }
  if (cls == 0 || cls == 1) {   // astre : soleil de 6 h a 21 h, lune la nuit
    if (!night) {
      float u = (hour - 6.0f) / 15.0f; if (u < 0) u = 0; if (u > 1) u = 1;
      const int x = (int)(8 + u * 112), y = (int)(24 - 20 * sinf((float)M_PI * u));
      // v307 : soleil ANIME : halo qui respire, rayons qui tournent lentement et dont la longueur ondule, coeur qui scintille
      const float pu = 0.5f + 0.5f * sinf(f * 0.11f), sh = 0.5f + 0.5f * sinf(f * 0.37f + 1.3f);
      g.fillCircle(x, y, 7 + (int)(pu * 2.0f), display->color565(46, 40, 10)); g.fillCircle(x, y, 5, display->color565(78, 68, 18));
      for (int a = 0; a < 12; a++) { const float an = a * (float)M_PI / 6.0f + f * 0.02f, r0 = 6.0f, r1 = 8.5f + 2.5f * sinf(f * 0.16f + a * 1.7f) + pu; g.drawLine(x + (int)lroundf(r0 * cosf(an)), y + (int)lroundf(r0 * sinf(an)), x + (int)lroundf(r1 * cosf(an)), y + (int)lroundf(r1 * sinf(an)), display->color565(150, 130, 34)); }
      g.fillCircle(x, y, 3, display->color565((uint8_t)(190 + 20 * sh), (uint8_t)(170 + 25 * sh), (uint8_t)(50 + 25 * sh)));
    } else {
      const float u = fmodf(hour + 3.0f, 24.0f) / 8.5f;
      const int x = (int)(10 + u * 108), y = (int)(20 - 14 * sinf((float)M_PI * u));
      g.drawCircle(x, y, 6 + (int)(1.5f * sinf(f * 0.09f) + 1.5f), display->color565(40, 40, 58));   // v307 : halo de lune qui respire
      g.fillCircle(x, y, 4, display->color565(190, 186, 155)); g.fillCircle(x + 2, y - 2, 3, display->color565((uint8_t)(top[0] * 0.55f * 0.55f), (uint8_t)(top[1] * 0.55f * 0.55f), (uint8_t)(top[2] * 0.55f * 0.55f)));
    }
  }
  if (cls == 1 || (cls >= 2 && cls != 3)) {   // nuages qui derivent
    const bool dark = (cls == 4 || cls == 5 || cls == 7 || cls == 8); const int n = (cls == 1) ? 2 : 5;
    const float k = (night ? 0.75f : 0.75f) * (dark ? 0.6f : 1.0f);
    const uint16_t col = night ? display->color565((uint8_t)(60 * k), (uint8_t)(65 * k), (uint8_t)(85 * k)) : display->color565((uint8_t)(170 * k), (uint8_t)(175 * k), (uint8_t)(190 * k));
    for (int i = 0; i < n; i++) { const int x = (int)fmodf(i * 61 + f * (0.35f + 0.1f * i), 190.0f) - 30, y = 1 + (i * 7) % 9; skyCloud(g, x, y, col); }
  }
  if (cls == 3) {   // brume : bandes qui ondulent
    for (int i = 0; i < 6; i++) {
      const int off = (int)(8 * sinf(f * 0.05f + i)), y = 3 + i * 5; uint8_t c[3]; for (int k = 0; k < 3; k++) c[k] = (uint8_t)(skyMix(top[k], bot[k], y / 31.0f) * 0.55f);
      const uint16_t bc = display->color565(skyMix(c[0], 190, 0.35f), skyMix(c[1], 190, 0.35f), skyMix(c[2], 200, 0.35f));
      for (int x = 0; x < 128; x++) if (((x + off + 400) % 40) < 28) g.drawPixel(x, y, bc);
    }
  }
  if (cls == 4 || cls == 5 || cls == 7 || cls == 8) {   // pluie / bruine / averses / orage
    const int n = (cls == 4) ? 14 : (cls == 5) ? 28 : (cls == 7) ? 22 : 34, sp = (cls == 4) ? 1 : (cls == 7) ? 2 : 3;
    const uint16_t dc = display->color565(110, 150, 255);
    for (int i = 0; i < n; i++) { const int x = (i * 37 + (f * sp) / 3) % 128, y = (f * sp + i * 11) % 44 - 8; if (cls == 4) g.drawPixel(x, y, dc); else g.drawLine(x, y, x - 1, y + 3, dc); }
  }
  if (cls == 6) {   // neige
    for (int i = 0; i < 40; i++) g.drawPixel((int)fmodf(i * 31 + 4 * sinf(f * 0.08f + i) + 128.0f, 128.0f), (f / 2 + i * 7) % 40 - 6, display->color565(235, 235, 245));
  }
  if (cls == 8 && flash) { const uint16_t y = 0xFFF0; g.drawLine(60, 0, 55, 9, y); g.drawLine(55, 9, 61, 9, y); g.drawLine(61, 9, 54, 20, y); }
}
static void skyText(Adafruit_GFX &g, int x, int y, int size, uint16_t col, const char *t)   // texte avec ombre portee noire
{
  g.setTextWrap(false); g.setTextSize(size);
  g.setTextColor(0); g.setCursor(x + 1, y + 1); g.print(t);
  g.setTextColor(col); g.setCursor(x, y); g.print(t);
}
// v306 -- texte dans une FENETRE [x0, x1[ avec decalage off (px) : seuls les caracteres entierement dans la fenetre sont dessines (defilement ping-pong d'un nom trop long)
static void skyTextWin(Adafruit_GFX &g, int x0, int x1, int off, int y, uint16_t col, const char *t)
{
  g.setTextWrap(false); g.setTextSize(1);
  for (int i = 0; t[i]; i++) { const int px = x0 - off + i * 6; if (px < x0 || px + 5 > x1) continue; char b[2] = {t[i], 0}; g.setTextColor(0); g.setCursor(px + 1, y + 1); g.print(b); g.setTextColor(col); g.setCursor(px, y); g.print(b); }
}
// Boucle d'animation : fg(canvas, image, ctx) dessine l'avant-plan par-dessus le ciel. Retour : 1 termine, 0 interrompu, -1 pas assez de tas (l'appelant se rabat sur l'affichage fixe).
// v310 -- le ciel est dessine par BANDES (1, 2 ou 4 selon le tas disponible) : en lecture de playlist le tas est bien plus bas qu'en apercu (GIF ouvert), et le canevas
// de 8 Ko d'avant echouait -> retour a l'ancien affichage sans ciel (constate par l'utilisateur). Une bande de 2 Ko suffit. L'avant-plan est redessine une fois par bande :
// tout etat qui avance (particules...) ne doit evoluer que pendant la bande 0 (g_skyPass == 0).
class SkyStrip : public Adafruit_GFX {
 public:
  uint16_t *buf; int bw, bh, oy;
  SkyStrip(uint16_t *b, int w, int h) : Adafruit_GFX(128, 32), buf(b), bw(w), bh(h), oy(0) {}
  void drawPixel(int16_t x, int16_t y, uint16_t c) override { y -= oy; if (x < 0 || x >= bw || y < 0 || y >= bh) return; buf[(size_t)y * bw + x] = c; }
};
// v325 -- fond IMAGE des widgets Recalbox a la place du ciel : /widgets/quotes/bg/rb-challenge | rb-rewards | rb-health .raw565 (128x32, 8 192 o) lu dans raw565FullBuf puis assombri a 55 % (texte lisible) ; absent ou tas insuffisant = ciel
static const uint16_t *g_skyBgImg = nullptr;
static bool decoRbBgLoad(const char *name)
{
  g_skyBgImg = nullptr;
  if (ESP.getMaxAllocHeap() < (raw565FullBuf ? 4500 : 8192 + 4500)) { Serial.println("[DECO] fond Recalbox : tas insuffisant (maxalloc=" + String(ESP.getMaxAllocHeap()) + ") -> ciel"); return false; }
  { char fn[40]; snprintf(fn, sizeof(fn), "%s.raw565", name); decoBgEnsure(fn); }   // v326 : ecrit depuis le firmware s'il manque
  char bgPath[64]; snprintf(bgPath, sizeof(bgPath), "/widgets/quotes/bg/%s.raw565", name);
  File f = SD.open(bgPath, FILE_READ); if (!f) { Serial.println(String("[DECO] fond Recalbox : ") + bgPath + " absent -> ciel"); return false; }
  const size_t total = (size_t)RAW565_W * RAW565_H * sizeof(uint16_t); bool ok = false;
  if (f.size() == total) { if (!raw565FullBuf) raw565FullBuf = (uint16_t *)malloc(total); if (raw565FullBuf && f.read((uint8_t *)raw565FullBuf, total) == total) ok = true; }
  f.close();
  if (!ok) return false;
  for (size_t i = 0; i < (size_t)RAW565_W * RAW565_H; i++) { const uint16_t v = raw565FullBuf[i]; const uint16_t r = ((v >> 11) & 31) * 55 / 100, g = ((v >> 5) & 63) * 55 / 100, b = (v & 31) * 55 / 100; raw565FullBuf[i] = (uint16_t)((r << 11) | (g << 5) | b); }
  g_skyBgImg = raw565FullBuf; return true;
}
static int decoSkyRun(unsigned long durMs, bool preview, int cls, void (*fg)(Adafruit_GFX &, int, void *), void *ctx)
{
  const size_t maxa = ESP.getMaxAllocHeap();
  const int ns = (maxa >= 8192 + 7000) ? 1 : (maxa >= 4096 + 4500) ? 2 : (maxa >= 2048 + 3500) ? 4 : (maxa >= 1024 + 3000) ? 8 : 0;   // v314 : jusqu'a 8 bandes de 1 Ko (le ciel doit TOUJOURS s'afficher)
  if (!ns) { Serial.println("[DECO] ciel : tas insuffisant (maxalloc=" + String((unsigned long)maxa) + ")"); return -1; }
  int nsU = ns; uint16_t *buf = nullptr;   // v321 : si l'allocation echoue malgre maxalloc (tas fragmente), on retente avec des bandes plus fines (1 Ko minimum)
  for (; nsU <= 8; nsU *= 2) { buf = (uint16_t *)malloc((size_t)128 * (32 / nsU) * 2); if (buf) break; }
  if (!buf) { Serial.println("[DECO] ciel : allocation impossible (maxalloc=" + String((unsigned long)maxa) + " libre=" + String((unsigned long)ESP.getFreeHeap()) + ")"); return -1; }
  const int sh = 32 / nsU;
  SkyStrip strip(buf, 128, sh);
  time_t now0; time(&now0); struct tm t0t; localtime_r(&now0, &t0t);
  const float h0 = t0t.tm_hour + t0t.tm_min / 60.0f + t0t.tm_sec / 3600.0f;
  s_skyRise = 6.0f; s_skySet = 21.0f;
  if (!(decoLat == 0.0f && decoLon == 0.0f) && t0t.tm_year >= 100) {
    time_t rs = 0, st = 0; bool pd = false;
    if (decoSunTimes(decoLat, decoLon, now0, rs, st, pd)) {
      struct tm ta, tb; localtime_r(&rs, &ta); localtime_r(&st, &tb);
      const float r = ta.tm_hour + ta.tm_min / 60.0f, s = tb.tm_hour + tb.tm_min / 60.0f;
      if (s > r + 4.0f) { s_skyRise = r; s_skySet = s; }
    }
  }
  const unsigned long t0 = millis(); unsigned long last = 0; int f = 0;
  while (millis() - t0 < durMs) {
    if (decoStop(preview)) { free(buf); return 0; }
    if (millis() - last < 50) { delay(2); continue; }
    last = millis();
    for (int k = 0; k < nsU; k++) {
      strip.oy = k * sh; g_skyPass = k;
      if (g_skyBgImg) memcpy(buf, g_skyBgImg + (size_t)k * sh * 128, (size_t)sh * 128 * sizeof(uint16_t)); else skyDraw(strip, skyEffHour(h0 + (millis() - t0) / 3600000.0f), cls, f);   // v325 : image de fond (widgets Recalbox) ou ciel
      fg(strip, f, ctx);
      display->drawRGBBitmap(0, k * sh, buf, 128, sh);
    }
    f++;
  }
  free(buf); return 1;
}// classe meteo courante (donnees valides) sinon ciel clair
static int decoSkyClass() { return (s_wx.valid && (millis() - s_wx.fetchedMs) <= 3UL * 3600UL * 1000UL) ? decoWxClass(s_wx.code) : 0; }

// ---- widget METEO sur le ciel ----
static const char *decoWxLabel(int cls)
{
  static const char *cFr[] = {"CLAIR", "ECLAIRCIES", "COUVERT", "BRUME", "BRUINE", "PLUIE", "NEIGE", "AVERSES", "ORAGE"};
  static const char *cEn[] = {"CLEAR", "PARTLY", "CLOUDY", "FOG", "DRIZZLE", "RAIN", "SNOW", "SHOWERS", "STORM"};
  static const char *cEs[] = {"DESPEJADO", "NUBES", "CUBIERTO", "NIEBLA", "LLOVIZNA", "LLUVIA", "NIEVE", "CHUBASCOS", "TORMENTA"};
  return (uiLanguage == "en" ? cEn : uiLanguage == "es" ? cEs : cFr)[cls];
}
static void skyWxFg(Adafruit_GFX &g, int f, void *ctx)
{
  (void)ctx;
  const bool ok = s_wx.valid && (millis() - s_wx.fetchedMs) <= 3UL * 3600UL * 1000UL;   // meteo injoignable : on garde le ciel clair (soleil le jour, lune la nuit) sans chiffres
  const int cls = ok ? decoWxClass(s_wx.code) : 0;
  const char *lb = ok ? decoWxLabel(cls) : (uiLanguage == "en" ? "OFFLINE" : uiLanguage == "es" ? "SIN DATOS" : "HORS LIGNE");
  String pl = decoPlace; pl.toUpperCase();
  const int winW = 125 - (int)strlen(lb) * 6 - 3 - 14, plW = (int)pl.length() * 6;   // fenetre du nom : on garde 14 px d'air avant l'etat du ciel
  int off = 0;
  if (plW > winW && winW > 12) { const int span = plW - winW, hold = 14, cyc = 2 * (span * 2 + hold); int t = f % cyc; if (t < hold) off = 0; else if (t < hold + span * 2) off = (t - hold) / 2; else if (t < 2 * hold + span * 2) off = span; else off = span - (t - 2 * hold - span * 2) / 2; if (off < 0) off = 0; }   // ping-pong : pause, aller (1 px / 2 images), pause, retour
  skyTextWin(g, 3, 3 + (plW > winW ? winW : plW), off, 1, display->color565(235, 235, 245), pl.c_str());
  skyText(g, 125 - (int)strlen(lb) * 6, 1, 1, 0xFFFF, lb);
  char tb[8]; if (ok) snprintf(tb, sizeof(tb), "%d", (int)lroundf(s_wx.temp)); else snprintf(tb, sizeof(tb), "--");
  const uint16_t ty = display->color565(255, 240, 120);
  skyText(g, 3, 11, 3, ty, tb);
  const int dx = 3 + (int)strlen(tb) * 18 + 2;
  g.drawCircle(dx + 2, 14, 2, 0); g.drawCircle(dx + 1, 13, 2, ty);
  skyText(g, dx + 6, 11, 2, ty, "C");
  if (!ok) return;
  // mini / maxi avec fleches : fleche bas (cyan) = mini, fleche haut (orange) = maxi
  char mn[6], mx[6]; snprintf(mn, sizeof(mn), "%d", (int)lroundf(s_wx.tmin)); snprintf(mx, sizeof(mx), "%d", (int)lroundf(s_wx.tmax));
  int sz = 2; auto width = [&](int s2) { return 7 + 2 + (int)strlen(mn) * 6 * s2 + 6 + 7 + 2 + (int)strlen(mx) * 6 * s2; };
  if (125 - width(2) < dx + 6 + 12 + 4) sz = 1;
  int x = 125 - width(sz); const int ty0 = (sz == 2) ? 17 : 23, ah = (sz == 2) ? 14 : 7, ay = ty0 + (ah - 6) / 2;
  const uint16_t cc = display->color565(140, 240, 255), co = display->color565(255, 170, 80);
  g.fillTriangle(x + 1, ay + 1, x + 7, ay + 1, x + 4, ay + 7, 0); g.fillTriangle(x, ay, x + 6, ay, x + 3, ay + 6, cc);   // fleche bas + ombre
  skyText(g, x + 9, ty0, sz, cc, mn); x += 9 + (int)strlen(mn) * 6 * sz + 6;
  g.fillTriangle(x + 4, ay + 1, x + 1, ay + 7, x + 7, ay + 7, 0); g.fillTriangle(x + 3, ay, x, ay + 6, x + 6, ay + 6, co);      // fleche haut + ombre
  skyText(g, x + 9, ty0, sz, co, mx);
}

// v306 -- nombre (taille 2, 14 px de haut) ecrase verticalement (echelle sf, ancre en haut) : effet « page de calendrier qui se tourne »
static void skyNumScaled(Adafruit_GFX &g, int x, int y, const char *txt, uint16_t col, float sf)
{
  GFXcanvas1 cv(24, 14); if (!cv.getBuffer()) return;
  cv.fillScreen(0); cv.setTextWrap(false); cv.setTextSize(2); cv.setTextColor(1); cv.setCursor(0, 0); cv.print(txt);
  const uint8_t *b = cv.getBuffer(); const int dh = (int)(14 * sf + 0.5f);
  for (int dy = 0; dy < dh; dy++) { int sy = (int)(dy / sf); if (sy > 13) sy = 13; for (int sx = 0; sx < 24; sx++) if (b[sy * 3 + (sx >> 3)] & (0x80 >> (sx & 7))) g.drawPixel(x + sx, y + dy, col); }
}// ---- widget DATE : carte calendrier blanche sur le ciel ----
struct SkyDateCtx { struct tm t; };
static void skyDateFg(Adafruit_GFX &g, int f, void *ctx)
{
  const struct tm &t = ((SkyDateCtx *)ctx)->t;
  const bool en = (uiLanguage == "en"), es = (uiLanguage == "es");
  static const char *dFr[] = {"DIM", "LUN", "MAR", "MER", "JEU", "VEN", "SAM"}; static const char *dEn[] = {"SUN", "MON", "TUE", "WED", "THU", "FRI", "SAT"}; static const char *dEs[] = {"DOM", "LUN", "MAR", "MIE", "JUE", "VIE", "SAB"};
  static const char *mFr[] = {"JAN", "FEV", "MAR", "AVR", "MAI", "JUN", "JUL", "AOU", "SEP", "OCT", "NOV", "DEC"}; static const char *mEn[] = {"JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"}; static const char *mEs[] = {"ENE", "FEB", "MAR", "ABR", "MAY", "JUN", "JUL", "AGO", "SEP", "OCT", "NOV", "DIC"};
  const char *wd = (en ? dEn : es ? dEs : dFr)[t.tm_wday % 7], *mo = (en ? mEn : es ? mEs : mFr)[t.tm_mon % 12];
  const char *hol = (!en && !es) ? decoHolidayFr(t) : nullptr;
  uint16_t band = display->color565(210, 35, 35), dayc = 0;
  if (hol) { band = display->color565(0, 150, 60); dayc = band; }
  else if (t.tm_wday == 0) dayc = display->color565(215, 30, 30);   // dimanche : date en rouge
  char dayBuf[4]; snprintf(dayBuf, sizeof(dayBuf), "%d", t.tm_mday);
  g.fillRect(2, 2, 32, 28, display->color565(245, 245, 240)); g.fillRect(2, 2, 32, 9, band);
  g.fillRect(9, 0, 2, 3, display->color565(230, 230, 235)); g.fillRect(26, 0, 2, 3, display->color565(230, 230, 235));
  g.setTextWrap(false); g.setTextSize(1); g.setTextColor(0xFFFF); g.setCursor(2 + (32 - (int)strlen(mo) * 6) / 2, 3); g.print(mo);
  // v306 : les pages se tournent depuis le 1er du mois jusqu'a aujourd'hui (rapide puis de plus en plus lent sur les 4 derniers jours) ; le dimanche des pages tournees est rouge
  const int today = t.tm_mday, slow = today > 4 ? 4 : today, fast = today - slow; int dShow = today; float sf = 1.0f;
  if (f < fast) { dShow = f + 1; sf = 0.55f; }
  else { int ff = f - fast, acc = 0; for (int k = 0; k < slow; k++) { const int dur = 2 + k; if (ff < acc + dur) { dShow = fast + k + 1; const int kk = ff - acc; sf = (kk == 0) ? 0.5f : (kk == 1 ? 0.8f : 1.0f); break; } acc += dur; } }
  if (dShow != today) { const int wdS = ((t.tm_wday - (today - dShow)) % 7 + 7) % 7; dayc = (wdS == 0) ? display->color565(215, 30, 30) : 0; snprintf(dayBuf, sizeof(dayBuf), "%d", dShow); }
  const int dx0 = 2 + (32 - (int)strlen(dayBuf) * 12) / 2;
  if (sf < 1.0f) skyNumScaled(g, dx0, 13, dayBuf, dayc, sf); else { g.setTextSize(2); g.setTextColor(dayc); g.setCursor(dx0, 13); g.print(dayBuf); }
  char wk[8], yr[8]; snprintf(wk, sizeof(wk), "%s%d", en ? "WK" : "S", decoIsoWeek(t)); snprintf(yr, sizeof(yr), "%d", t.tm_year + 1900);   // v306 : semaine et annee dans la colonne de droite (avant : espace vide)
  skyText(g, 42, hol ? 2 : 5, 3, 0xFFFF, wd);
  skyText(g, 125 - (int)strlen(wk) * 6, hol ? 4 : 8, 1, display->color565(230, 230, 240), wk);
  skyText(g, 125 - (int)strlen(yr) * 6, hol ? 13 : 17, 1, display->color565(190, 215, 255), yr);
  if (hol) { char line2[24]; snprintf(line2, sizeof(line2), "%.14s", hol); skyText(g, 42, 24, 1, display->color565(120, 255, 150), line2); }
}
// ---- v303 : COMPTE A REBOURS, EPHEMERIDE et STATISTIQUES sur le ciel ----
// texte 5x7 a l'echelle `size` avec un pas de `adv` pixels (pas serre : « AUJOURD'HUI » tient en 121 px au lieu de 132) et ombre portee
static void skyTextTight(Adafruit_GFX &g, int x, int y, int size, int adv, uint16_t col, const char *t)
{
  g.setTextWrap(false);
  for (int pass = 0; pass < 2; pass++) { int xx = x; for (const char *p = t; *p; p++) { g.drawChar(xx + (pass ? 0 : 1), y + (pass ? 0 : 1), (unsigned char)*p, pass ? col : 0, pass ? col : 0, size); xx += adv; } }
}
static void skyTri(Adafruit_GFX &g, int x, int y, bool up, uint16_t col)   // petit triangle 7 x 6 (haut / bas) avec ombre
{
  if (up) { g.fillTriangle(x + 4, y + 1, x + 1, y + 7, x + 7, y + 7, 0); g.fillTriangle(x + 3, y, x, y + 6, x + 6, y + 6, col); }
  else    { g.fillTriangle(x + 1, y + 1, x + 7, y + 1, x + 4, y + 7, 0); g.fillTriangle(x, y, x + 6, y, x + 3, y + 6, col); }
}
// -- compte a rebours --
struct SkyCdCtx { long days; char name[16]; char ds[8]; };
struct CdPt { float x, y, vx, vy; uint8_t life; uint16_t col; };
static CdPt *s_cdPts = nullptr; static int s_cdNextBurst = 8;   // v339 : alloue au 1er affichage, libere par decoScratchRelease() (0,8 Ko de statique en moins)
static void skyCountFg(Adafruit_GFX &g, int f, void *ctx)
{
  const SkyCdCtx *c = (const SkyCdCtx *)ctx; const bool en = (uiLanguage == "en"), es = (uiLanguage == "es");
  if (!s_cdPts) s_cdPts = (CdPt *)calloc(40, sizeof(CdPt));
  if (!s_cdPts) return;
  if (f == 0 && g_skyPass == 0) { for (int i = 0; i < 40; i++) s_cdPts[i].life = 0; s_cdNextBurst = 8; }
  skyText(g, 3, 1, 1, display->color565(240, 240, 245), c->name);
  skyText(g, 125 - 5 * 6, 1, 1, display->color565(190, 190, 205), c->ds);
  if (c->days <= 1) {
    const char *w = (c->days == 0) ? (en ? "TODAY" : es ? "HOY" : "AUJOURD'HUI") : (en ? "TOMORROW" : es ? "MANANA" : "DEMAIN");
    const int len = (int)strlen(w), adv = (len * 12 > 124) ? 11 : 12, x = (128 - len * adv) / 2;
    skyTextTight(g, x < 0 ? 0 : x, 13, 2, adv, c->days == 0 ? display->color565(0, 255, 120) : 0xFFE0, w);
    if (f >= s_cdNextBurst && g_skyPass == 0) {   // salve de feu d'artifice : 14 particules (bande 0 seulement)
      s_cdNextBurst = f + (int)random(10, 20);
      const float bx = random(14, 114), by = random(4, 22); const uint16_t cc = display->color565((uint8_t)random(120, 256), (uint8_t)random(60, 256), (uint8_t)random(60, 256));
      int placed = 0;
      for (int i = 0; i < 40 && placed < 14; i++) if (!s_cdPts[i].life) { const float an = placed * 6.2832f / 14.0f + random(0, 40) / 100.0f, sp = 0.9f + random(0, 90) / 100.0f; s_cdPts[i] = {bx, by, cosf(an) * sp, sinf(an) * sp * 0.8f, (uint8_t)random(12, 22), cc}; placed++; }
    }
  } else {
    float p = f / 20.0f; if (p > 1.0f) p = 1.0f; const float e = 1.0f - (1.0f - p) * (1.0f - p) * (1.0f - p);   // le nombre « defile » de 0 a sa valeur, freinage progressif
    char nbF[8]; snprintf(nbF, sizeof(nbF), "%ld", c->days);
    const char *lb = en ? "DAYS" : es ? "DIAS" : "JOURS";
    const int wn = (int)strlen(nbF) * 18, wl = (int)strlen(lb) * 12, total = wn + 6 + wl; int x0 = (128 - total) / 2; if (x0 < 0) x0 = 0;
    char nb[8]; snprintf(nb, sizeof(nb), "%ld", (long)lroundf(c->days * e));
    skyText(g, x0 + wn - (int)strlen(nb) * 18, 10, 3, 0xFFE0, nb);
    const float br = 0.5f + 0.5f * sinf(f * 0.15f);   // l'unite respire
    skyText(g, x0 + wn + 6, 16, 2, display->color565((uint8_t)(120 + 135 * br), 255, 255), lb);
    if (p >= 1.0f) for (int k = 0; k < 3; k++) { const int sx = x0 + (int)random(0, wn), sy = 10 + (int)random(0, 22); g.drawPixel(sx, sy, 0xFFFF); if (random(0, 3) == 0) { g.drawPixel(sx + 1, sy, 0xFFFF); g.drawPixel(sx - 1, sy, 0xFFFF); g.drawPixel(sx, sy + 1, 0xFFFF); g.drawPixel(sx, sy - 1, 0xFFFF); } }
  }
  for (int i = 0; i < 40; i++) if (s_cdPts[i].life) {
    CdPt &q = s_cdPts[i]; if (g_skyPass == 0) { q.x += q.vx; q.y += q.vy; q.vy += 0.07f; q.life--; }
    const int px = (int)lroundf(q.x), py = (int)lroundf(q.y);
    if (px >= 0 && px < 128 && py >= 0 && py < 32) g.drawPixel(px, py, q.life < 5 ? display->color565(90, 90, 90) : q.col);
  }
}
// -- ephemeride --
struct SkyEphCtx { bool ok, polarDay, south; struct tm a, c; int dl, illum; double age; char pl[16]; };
static bool decoEphCompute(void *ep)   // void * : prototypes generes avant les struct
{
  SkyEphCtx &e = *(SkyEphCtx *)ep;
  if (decoLat == 0.0f && decoLon == 0.0f) return false;
  time_t now; time(&now); struct tm tl; localtime_r(&now, &tl); if (tl.tm_year < 100) return false;
  time_t rise = 0, set = 0; e.polarDay = false; e.ok = decoSunTimes(decoLat, decoLon, now, rise, set, e.polarDay);
  const double SYN = 29.530588853; e.age = fmod((double)now / 86400.0 + 2440587.5 - 2451550.1, SYN); if (e.age < 0) e.age += SYN;
  e.illum = (int)(((1.0 - cos(2.0 * M_PI * e.age / SYN)) / 2.0) * 100.0 + 0.5); e.south = (decoLat < 0);
  if (e.ok) { localtime_r(&rise, &e.a); localtime_r(&set, &e.c); e.dl = (int)((set - rise) / 60); }
  String pl = decoPlace; if (pl.length() > 15) pl = pl.substring(0, 15); pl.toUpperCase(); strncpy(e.pl, pl.c_str(), sizeof(e.pl) - 1); e.pl[sizeof(e.pl) - 1] = 0;
  return true;
}
static void skyEphFg(Adafruit_GFX &g, int f, void *ctx)
{
  const SkyEphCtx *e = (const SkyEphCtx *)ctx; const bool en = (uiLanguage == "en"), es = (uiLanguage == "es");
  const char *sRise = en ? "SUNRISE" : es ? "SALIDA" : "LEVER", *sSet = en ? "SUNSET" : es ? "OCASO" : "COUCHER", *sMoon = en ? "MOON" : es ? "LUNA" : "LUNE";
  const float pu = 0.5f + 0.5f * sinf(f * 0.1f);   // halo qui respire autour de la lune
  g.drawCircle(15, 16, 15, display->color565((uint8_t)(40 + 50 * pu), (uint8_t)(38 + 45 * pu), (uint8_t)(20 + 25 * pu)));
  const double SYN = 29.530588853, th = 2.0 * M_PI * e->age / SYN; const bool waxing = e->age < SYN / 2.0;
  const uint16_t lit = display->color565(255, 240, 180), dark = display->color565(30, 30, 40);
  for (int dy = -13; dy <= 13; dy++) {
    const int w = (int)(sqrt((double)(13 * 13 - dy * dy)) + 0.5), t = (int)(w * cos(th) + (cos(th) >= 0 ? 0.5 : -0.5));
    for (int dx = -w; dx <= w; dx++) { bool on = waxing ? (dx >= t) : (dx <= -t); if (e->south) on = waxing ? (dx <= -t) : (dx >= t); g.drawPixel(15 + dx, 16 + dy, on ? lit : dark); }
  }
  char b[28];
  skyText(g, 36, 1, 1, display->color565(235, 235, 245), e->pl);
  if (e->ok) {
    skyTri(g, 36, 10, true, 0xFFE0);
    snprintf(b, sizeof(b), "%s %02d:%02d", sRise, e->a.tm_hour, e->a.tm_min); skyText(g, 46, 9, 1, 0xFFE0, b);
    skyTri(g, 36, 18, false, display->color565(255, 150, 40));
    snprintf(b, sizeof(b), "%s %02d:%02d", sSet, e->c.tm_hour, e->c.tm_min); skyText(g, 46, 17, 1, display->color565(255, 150, 40), b);
    snprintf(b, sizeof(b), "%dH%02d  %s %d%%", e->dl / 60, e->dl % 60, sMoon, e->illum); skyText(g, 36, 25, 1, display->color565(140, 240, 255), b);
  } else {
    skyText(g, 36, 12, 1, 0xFFE0, e->polarDay ? (en ? "POLAR DAY" : es ? "DIA POLAR" : "JOUR POLAIRE") : (en ? "POLAR NIGHT" : es ? "NOCHE POLAR" : "NUIT POLAIRE"));
    snprintf(b, sizeof(b), "%s %d%%", sMoon, e->illum); skyText(g, 36, 25, 1, display->color565(140, 240, 255), b);
  }
}
// -- statistiques --
struct SkyStCtx { uint16_t today; uint32_t total; bool hasG, hasS; char gname[24], sname[24]; uint16_t gn, sn; };
static bool decoStatsCompute(void *cp)
{
  SkyStCtx &c = *(SkyStCtx *)cp;
  if (s_st.total == 0) return false;
  const int dk = decoStatsDayKey(); c.today = (dk >= 0 && s_st.day == dk) ? s_st.today : 0; c.total = s_st.total;
  int bg = -1, bs = -1; uint16_t gn = 0, sn = 0;
  for (int i = 0; i < STAT_GAMES; i++) if (s_st.g[i].name[0] && s_st.g[i].n > gn) { gn = s_st.g[i].n; bg = i; }
  for (int i = 0; i < STAT_SYS; i++)   if (s_st.s[i].name[0] && s_st.s[i].n > sn) { sn = s_st.s[i].n; bs = i; }
  c.hasG = bg >= 0; c.hasS = bs >= 0; c.gn = gn; c.sn = sn;
  if (c.hasG) { strncpy(c.gname, s_st.g[bg].name, sizeof(c.gname) - 1); c.gname[sizeof(c.gname) - 1] = 0; }
  if (c.hasS) { strncpy(c.sname, s_st.s[bs].name, sizeof(c.sname) - 1); c.sname[sizeof(c.sname) - 1] = 0; }
  return true;
}
static void skyStatsFg(Adafruit_GFX &g, int f, void *ctx)
{
  const SkyStCtx *c = (const SkyStCtx *)ctx; const bool en = (uiLanguage == "en"), es = (uiLanguage == "es");
  float p = f / 20.0f; if (p > 1.0f) p = 1.0f; const float e = 1.0f - (1.0f - p) * (1.0f - p);   // les compteurs montent de 0 a leur valeur
  char ln[32];
  snprintf(ln, sizeof(ln), "%s : %u", en ? "TODAY" : es ? "HOY" : "AUJOURD'HUI", (unsigned)lroundf(c->today * e));
  skyText(g, 3, 1, 1, 0xFFE0, ln);
  snprintf(ln, sizeof(ln), "TOTAL : %lu", (unsigned long)lroundf(c->total * e));
  skyText(g, 3, 9, 1, display->color565(140, 240, 255), ln);
  const char *lg = en ? "GAME" : es ? "JUEGO" : "JUEGO"; if (!en && !es) lg = "JEU";
  if (c->hasG) {
    char cnt[8]; snprintf(cnt, sizeof(cnt), " x%u", (unsigned)c->gn);
    int room = 20 - (int)strlen(lg) - 2 - (int)strlen(cnt); if (room < 4) room = 4;
    char nm[28]; strncpy(nm, c->gname, sizeof(nm) - 1); nm[sizeof(nm) - 1] = 0; if ((int)strlen(nm) > room) nm[room] = 0;
    snprintf(ln, sizeof(ln), "%s: %s%s", lg, nm, cnt); skyText(g, 3, 17, 1, 0xFFFF, ln);
  }
  if (c->hasS) { char cnt[8]; snprintf(cnt, sizeof(cnt), " x%u", (unsigned)c->sn); snprintf(ln, sizeof(ln), "SYS: %.12s%s", c->sname, cnt); skyText(g, 3, 25, 1, display->color565(0, 230, 100), ln); }
}
// ---- v315 : widgets RECALBOX (8 challenge, 9 recompenses, 10 sante) sur le ciel ----
// decalage (px) d'un texte trop long dans une fenetre : pause, defilement, pause, retour
static int rbwPing(int f, int over)
{
  if (over <= 0) return 0;
  const int t = (f / 2) % (2 * (over + 10));
  if (t < over + 10) return t < over ? t : over;
  const int t2 = t - (over + 10); return over - (t2 < over ? t2 : over);
}
static void rbwTextFit(Adafruit_GFX &g, int x0, int x1, int f, int y, uint16_t col, const char *t)
{
  const int over = (int)strlen(t) * 6 - (x1 - x0);
  skyTextWin(g, x0, x1, rbwPing(f, over), y, col, t);
}
static void skyRbwChFg(Adafruit_GFX &g, int f, void *ctx)
{
  (void)ctx; const bool en = (uiLanguage == "en"), es = (uiLanguage == "es");
  char b[24];
  if (g_rbw.days >= 0) { snprintf(b, sizeof(b), "%d%s", g_rbw.days, en ? "D" : "J"); skyText(g, 125 - (int)strlen(b) * 6, 1, 1, g_rbw.days <= 2 ? display->color565(255, 120, 80) : display->color565(190, 215, 255), b); }
  rbwTextFit(g, 3, 98, f, 1, display->color565(240, 240, 245), g_rbw.chName);
  const bool pageA = ((f / 60) % 2) == 0 && g_rbw.nTop > 0;   // 3 s le classement, 3 s votre position
  if (pageA) {
    const uint16_t med[3] = { 0xFFE0, display->color565(200, 200, 215), display->color565(205, 127, 50) };
    for (int i = 0; i < g_rbw.nTop; i++) {
      const int y = 9 + i * 8;
      b[0] = (char)('1' + i); b[1] = 0; skyText(g, 3, y, 1, med[i], b);
      skyText(g, 11, y, 1, 0xFFFF, g_rbw.tn[i]);
      snprintf(b, sizeof(b), "%lu", (unsigned long)g_rbw.ts[i]); skyText(g, 114 - (int)strlen(b) * 6, y, 1, display->color565(140, 240, 255), b);
      if (g_rbw.tm[i] > 0) skyTri(g, 117, y - 1, true, display->color565(0, 230, 100));
      else if (g_rbw.tm[i] < 0) skyTri(g, 117, y - 1, false, display->color565(255, 70, 70));
      else g.drawFastHLine(118, y + 3, 5, display->color565(170, 170, 170));
    }
  } else if (g_rbw.rank > 0) {
    snprintf(b, sizeof(b), "#%d", g_rbw.rank); skyText(g, 4, 11, 3, 0xFFE0, b);
    skyText(g, 74, 11, 1, display->color565(190, 215, 255), "GG");
    snprintf(b, sizeof(b), "%d", g_rbw.ggs); skyText(g, 74, 20, 2, display->color565(0, 230, 100), b);
  } else {
    skyText(g, 4, 15, 2, display->color565(190, 215, 255), en ? "UNRANKED" : es ? "SIN PUESTO" : "NON CLASSE");
  }
}
// v324 -- recompenses : chaque page dure au moins 8 s (2 s de pause, defilement du texte trop long a 25 px/s, 3 s de pause finale) au lieu de 3 s ; la duree du widget couvre toutes les pages
static int rbwRwOver(int i) { const int a = (int)strlen(g_rbw.rn[i]) * 6 - 93, c = (int)strlen(g_rbw.rc[i]) * 6 - 93; const int o = a > c ? a : c; return o > 0 ? o : 0; }
static int rbwRwPageFrames(int i) { const int pf = 40 + rbwRwOver(i) + 60; return pf < 160 ? 160 : pf; }   // v329 : defilement 1 px / image (50 px/s) au lieu de 25 px/s
static int rbwRwTotalFrames() { int t = 0; for (int i = 0; i < g_rbw.nRw; i++) t += rbwRwPageFrames(i); return t < 1 ? 1 : t; }
static void rbwFitLocal(Adafruit_GFX &g, int x0, int x1, int fl, int y, uint16_t col, const char *t)
{
  const int over = (int)strlen(t) * 6 - (x1 - x0); int off = 0;
  if (over > 0) { off = fl - 40; if (off < 0) off = 0; if (off > over) off = over; }
  skyTextWin(g, x0, x1, off, y, col, t);
}
static void skyRbwRwFg(Adafruit_GFX &g, int f, void *ctx)
{
  (void)ctx; const bool en = (uiLanguage == "en"), es = (uiLanguage == "es");
  int ff = f % rbwRwTotalFrames(), i = 0;
  while (i < g_rbw.nRw - 1 && ff >= rbwRwPageFrames(i)) { ff -= rbwRwPageFrames(i); i++; }
  const int fl = ff;   // image locale a la page
  char b[16];
  skyText(g, 3, 1, 1, 0xFFE0, en ? "TO WIN" : es ? "A GANAR" : "A GAGNER");
  snprintf(b, sizeof(b), "%d/%d", i + 1, (int)g_rbw.nRw); skyText(g, 125 - (int)strlen(b) * 6, 1, 1, display->color565(190, 215, 255), b);
  const int bob = (int)lroundf(sinf(f * 0.2f) * 1.0f);
  const char *k = g_rbw.rk[i];
  if (!strcmp(k, "BADGE")) {   // medaille et rubans
    g.fillTriangle(8, 20 + bob, 15, 20 + bob, 9, 31, display->color565(200, 40, 40)); g.fillTriangle(13, 20 + bob, 20, 20 + bob, 19, 31, display->color565(200, 40, 40));
    g.fillCircle(14, 17 + bob, 8, 0); g.fillCircle(14, 16 + bob, 8, 0xFFE0); g.fillCircle(14, 16 + bob, 5, display->color565(255, 150, 0));
    g.drawPixel(14, 16 + bob, 0xFFFF); g.drawPixel(13, 16 + bob, 0xFFFF); g.drawPixel(15, 16 + bob, 0xFFFF); g.drawPixel(14, 15 + bob, 0xFFFF); g.drawPixel(14, 17 + bob, 0xFFFF);
  } else if (!strcmp(k, "AVATAR")) {   // tete et epaules
    g.fillCircle(15, 38 + bob, 12, 0); g.fillCircle(14, 37 + bob, 12, display->color565(60, 120, 255));
    g.fillCircle(15, 17 + bob, 6, 0); g.fillCircle(14, 16 + bob, 6, display->color565(255, 210, 160));
  } else {   // titre : banniere etoilee
    g.fillRect(6, 11 + bob, 18, 12, 0); g.fillRect(5, 10 + bob, 18, 12, display->color565(150, 70, 220));
    g.fillTriangle(6, 22 + bob, 24, 22 + bob, 15, 30, 0); g.fillTriangle(5, 21 + bob, 23, 21 + bob, 14, 29, display->color565(150, 70, 220));
    g.drawPixel(14, 14 + bob, 0xFFE0); g.drawPixel(13, 15 + bob, 0xFFE0); g.drawPixel(14, 15 + bob, 0xFFFF); g.drawPixel(15, 15 + bob, 0xFFE0); g.drawPixel(14, 16 + bob, 0xFFE0); g.drawPixel(12, 17 + bob, 0xFFE0); g.drawPixel(16, 17 + bob, 0xFFE0);
  }
  rbwFitLocal(g, 32, 125, fl, 11, 0xFFE0, g_rbw.rn[i]);
  rbwFitLocal(g, 32, 125, fl, 21, display->color565(140, 240, 255), g_rbw.rc[i]);
}
static void skyRbwHlFg(Adafruit_GFX &g, int f, void *ctx)
{
  (void)ctx; const bool en = (uiLanguage == "en"), es = (uiLanguage == "es");
  const char *lab[6] = { "TEMP", en ? "PWR" : "ALIM", en ? "CLK" : es ? "RELO" : "HORL", en ? "NET" : es ? "RED" : "RES", es ? "DISC" : "DISK", "MEM" };
  for (int i = 0; i < 6; i++) {
    const int cx = 3 + (i % 3) * 42, cy = 2 + (i / 3) * 10, st = g_rbw.hs[i] - '0';
    uint16_t c = display->color565(0, 220, 80);
    if (st == 1) c = ((f / 6) % 2) ? display->color565(255, 170, 0) : display->color565(120, 80, 0);
    else if (st >= 2) c = ((f / 4) % 2) ? display->color565(255, 40, 40) : display->color565(110, 10, 10);
    g.fillCircle(cx + 4, cy + 4, 4, 0); g.fillCircle(cx + 3, cy + 3, 3, c);
    skyText(g, cx + 10, cy, 1, 0xFFFF, lab[i]);
  }
  char b[28];
  const uint16_t ct = display->color565(140, 240, 255);
  if (g_rbw.temp >= 0) snprintf(b, sizeof(b), "%dC", g_rbw.temp); else snprintf(b, sizeof(b), "--");
  skyText(g, 3, 24, 1, g_rbw.hs[0] > '0' ? display->color565(255, 150, 60) : ct, b);
  if (g_rbw.mem >= 0) snprintf(b, sizeof(b), "RAM %d%%", g_rbw.mem); else snprintf(b, sizeof(b), "RAM --");
  skyText(g, 38, 24, 1, g_rbw.hs[5] > '0' ? display->color565(255, 150, 60) : ct, b);
  if (g_rbw.disk >= 0) snprintf(b, sizeof(b), "SD %d%%", g_rbw.disk); else snprintf(b, sizeof(b), "SD --");
  skyText(g, 86, 24, 1, g_rbw.hs[4] > '0' ? display->color565(255, 150, 60) : ct, b);
}
// Execute un widget. Retourne false si interrompu (la sequence s'arrete), true sinon (y compris widget sans donnees : saute).
// v339 -- tampons de widgets alloues A LA DEMANDE : liberes a la fin de CHAQUE widget et a l'ouverture du mode config (statiques permanents = seuil reseau, DECISIONS.md 3.20)
static void decoScratchRelease()
{
  s_lvN = 0; if (s_lvBalls) { LavaBall *p = s_lvBalls; s_lvBalls = nullptr; free(p); }
  if (s_cdPts) { CdPt *p = s_cdPts; s_cdPts = nullptr; free(p); }
}
static bool decoRunWidgetImpl(int id, bool preview);
static bool decoRunWidget(int id, bool preview) { const bool r = decoRunWidgetImpl(id, preview); decoScratchRelease(); return r; }
static bool decoRunWidgetImpl(int id, bool preview)
{
  if (!display) return true;
  if (!preview && g_sdOpInProgress) return false;
  // v314 -- UNE SEULE version de chaque widget : plus de repli sur l'ancien affichage (qui donnait l'impression de versions qui cohabitent selon le tas disponible) ;
  // si le ciel est vraiment impossible (tas < 4 Ko) le widget est saute et le journal le dit.
  auto skyOrSkip = [&](const char *name, unsigned long ms, int cls, void (*fg)(Adafruit_GFX &, int, void *), void *ctx) -> bool {
    const int r = decoSkyRun(ms, preview, cls, fg, ctx);
    display->clearScreen();
    if (r < 0) { Serial.println(String("[DECO] ") + name + " : ciel impossible (tas), widget saute"); return true; }
    return r == 1;
  };
  if (id == 1) {
    time_t now; struct tm ti;
    time(&now); localtime_r(&now, &ti);
    if (ti.tm_year < 100) { Serial.println("[DECO] date : heure non synchronisee, widget saute"); return true; }
    Serial.println("[DECO] widget date (" + String(decoDur[1]) + " s)");
    SkyDateCtx dc; dc.t = ti;
    return skyOrSkip("date", (unsigned long)decoDur[1] * 1000UL, decoSkyClass(), skyDateFg, &dc);
  }
  if (id == 2) {
    static SkyEphCtx ec;
    if (!decoEphCompute(&ec)) { Serial.println("[DECO] ephemeride : position ou heure non definie, widget saute"); return true; }
    Serial.println("[DECO] widget ephemeride (" + String(decoDur[2]) + " s)");
    return skyOrSkip("ephemeride", (unsigned long)decoDur[2] * 1000UL, decoSkyClass(), skyEphFg, &ec);
  }
  if (id == 3) {
    int idx, ey, em, ed; long days;
    if (!decoPickEvent(idx, days, ey, em, ed)) { Serial.println("[DECO] compte a rebours : aucun evenement a venir (ou heure non definie), widget saute"); return true; }
    static SkyCdCtx cc; cc.days = days; String nm = decoEvName[idx]; nm.toUpperCase(); if (nm.length() > 14) nm = nm.substring(0, 14); strncpy(cc.name, nm.c_str(), sizeof(cc.name) - 1); cc.name[sizeof(cc.name) - 1] = 0;
    if (uiLanguage == "en") snprintf(cc.ds, sizeof(cc.ds), "%02d/%02d", em, ed); else snprintf(cc.ds, sizeof(cc.ds), "%02d/%02d", ed, em);
    Serial.println("[DECO] widget compte a rebours (" + String(decoDur[3]) + " s)");
    return skyOrSkip("compte a rebours", (unsigned long)decoDur[3] * 1000UL, decoSkyClass(), skyCountFg, &cc);
  }
  if (id == 4) return decoRunAmbiance(preview);
  if (id == 7) {
    char qt[240], qs[80];   // v339 : plus statiques
    const int cnt = decoDur[7] < 1 ? 1 : (decoDur[7] > 10 ? 10 : decoDur[7]);   // v298 : la « duree » du widget = nombre de citations d'affilee (1 par defaut)
    for (int k = 0; k < cnt; k++) {
      if (!decoQuotePick(qt, sizeof(qt), qs, sizeof(qs))) { Serial.println("[DECO] citations : aucun theme / aucune citation, widget saute"); return true; }
      if (qs[0]) { const int r = decoDrawQcm(qt, qs, preview); if (r >= 0) { display->setFont(NULL); display->clearScreen(); if (r != 1) return false; continue; } }   // v287 : QCM
      const bool done = decoDrawQuote(qt, qs, preview);
      display->clearScreen();
      if (!done) return false;
    }
    return true;
  }
  if (id == 6) return true;   // v321 : widget « Statistiques Recalbox » RETIRE (decision utilisateur) : l'identifiant reste reserve, jamais joue
  if (id == 5) {
    if (decoLat == 0.0f && decoLon == 0.0f) { Serial.println("[DECO] meteo : position non definie (page Lieu), widget saute"); return true; }
    const bool stale = !s_wx.valid || (millis() - s_wx.fetchedMs) > 30UL * 60000UL;
    if (stale && (preview || !s_wxTried || (millis() - s_wxLastTry) > 120000UL)) {   // apres un echec : pas de nouvel essai avant 2 min (sauf apercu)
      display->clearScreen(); display->setTextWrap(false); display->setTextSize(1); display->setTextColor(display->color565(150, 150, 150));
      display->setCursor(40, 12); display->print("METEO...");
      decoWeatherFetch();
    }
    Serial.println("[DECO] widget meteo (" + String(decoDur[5]) + " s)");
    return skyOrSkip("meteo", (unsigned long)decoDur[5] * 1000UL, decoSkyClass(), skyWxFg, nullptr);
  }
  if (id == 8) {
    if (!g_rbw.ch) { Serial.println("[DECO] challenge Recalbox : aucune donnee (script RB absent ou pas de challenge), widget saute"); return true; }
    Serial.println("[DECO] widget challenge Recalbox (" + String(decoDur[8]) + " s)");
    decoRbBgLoad("rb-challenge"); const bool r8 = skyOrSkip("challenge", (unsigned long)decoDur[8] * 1000UL, decoSkyClass(), skyRbwChFg, nullptr); g_skyBgImg = nullptr; return r8;
  }
  if (id == 9) {
    if (g_rbw.nRw == 0) { Serial.println("[DECO] recompenses Recalbox : aucune donnee, widget saute"); return true; }
    Serial.println("[DECO] widget recompenses Recalbox (" + String(decoDur[9]) + " s)");
    unsigned long rwMs = (unsigned long)decoDur[9] * 1000UL; const unsigned long rwNeed = (unsigned long)rbwRwTotalFrames() * 50UL; if (rwMs < rwNeed) rwMs = rwNeed;   // v324 : toutes les recompenses sont vues au moins une fois
    decoRbBgLoad("rb-rewards"); const bool r9 = skyOrSkip("recompenses", rwMs, decoSkyClass(), skyRbwRwFg, nullptr); g_skyBgImg = nullptr; return r9;
  }
  if (id == 10) {
    if (!g_rbw.hl) { Serial.println("[DECO] sante Recalbox : aucune donnee, widget saute"); return true; }
    Serial.println("[DECO] widget sante Recalbox (" + String(decoDur[10]) + " s)");
    decoRbBgLoad("rb-health"); const bool r10 = skyOrSkip("sante", (unsigned long)decoDur[10] * 1000UL, decoSkyClass(), skyRbwHlFg, nullptr); g_skyBgImg = nullptr; return r10;
  }
  return true;   // identifiant inconnu : saute
}
static bool runDecoSequence()
{
  // Constitution des listes : creneau principal (horloge si affichee + widgets « a la place ») et widgets « en plus ».
  int pool[DECO_MAX]; int n = 0;
  int addList[DECO_MAX]; int nAdd = 0;
  for (int i = 0; i < DECO_ITEM_COUNT; i++) { if (i == 6) continue; if (decoMode[i] == 1) pool[n++] = i; else if (decoMode[i] == 2) addList[nAdd++] = i; }   // v321 : id 6 (statistiques) retire
  if (n == 0 && nAdd == 0) { g_clockForce = true; bool ok0 = showClock(); g_clockForce = false; return ok0; }   // rien d'actif (appel manuel) : l'horloge, jamais de sequence vide
  if (n > 0) {
    int pick = pool[0];
    if (decoMainOrder == 1) {   // tourniquet : prochain identifiant apres le dernier joue (horloge = 0)
      static int s_lastId = -1;
      for (int k = 0; k < n; k++) if (pool[k] > s_lastId) { pick = pool[k]; break; }
      s_lastId = pick;
    } else {                    // aleatoire, jamais le meme deux fois de suite
      static int s_lastMain = -1;
      if (n > 1) { do { pick = pool[random(0, n)]; } while (pick == s_lastMain); }
      s_lastMain = pick;
    }
    if (pick == 0) { if (!showClock()) return false; }
    else           { if (!decoRunWidget(pick, false)) return true; }   // interrompu : fin de sequence (l'appelant reprend la lecture)
  }
  if (nAdd > 1 && decoAddMode == 1) {   // melange (Fisher-Yates), puis on n'en garde que decoAddCount
    for (int k = nAdd - 1; k > 0; k--) { int j = random(0, k + 1); int tmp = addList[k]; addList[k] = addList[j]; addList[j] = tmp; }
  }
  if (decoAddMode == 1 && nAdd > decoAddCount) nAdd = decoAddCount;
  for (int k = 0; k < nAdd; k++) {
    if (g_sdOpInProgress || hasPendingMqttCommand()) return true;   // interruption pendant l'element precedent (showClock renvoie true meme interrompue)
    if (addList[k] == 0) { if (!showClock()) return false; }
    else if (!decoRunWidget(addList[k], false)) return true;
  }
  return true;
}
// ==================================================================
// v265 -- BOUTON PHYSIQUE (optionnel). Automate non bloquant appele a chaque tour de loop() : anti-rebond,
// appui court / double / long / tres long. Le geste est ensuite relie a une action (config.ini BTN_ACT_*).
// ==================================================================
// (parametre int : le prototype auto-genere par l'IDE est place avant la declaration de MqttCommand)
static void btnPostCmd(int t)
{
  if (mqttCmdMutex == nullptr) return;
  if (xSemaphoreTake(mqttCmdMutex, pdMS_TO_TICKS(50)) == pdTRUE)
  {
    pendingCmd = MqttCommand((MqttCommand::Type)t, "");
    xSemaphoreGive(mqttCmdMutex);
  }
}

// Ecran d'information (action 6) : 2 pages de 3 s, bloquant comme showClock() ; un appui sur le bouton l'interrompt.
static void btnShowInfoScreen()
{
  if (!display) return;
  String ip = WiFi.localIP().toString();
  if (ip == "0.0.0.0") ip = WiFi.softAPIP().toString();
  char ver[12];
  snprintf(ver, sizeof(ver), "v%d.%02d", FW_VERSION_NUM / 100, FW_VERSION_NUM % 100);
  String l2 = String(ver) + (WiFi.status() == WL_CONNECTED ? " " + String(WiFi.RSSI()) + "dBm" : String(" WiFi?"));
  String p2a = "HEAP " + String(ESP.getFreeHeap() / 1024) + "K";
  String p2b = "UP " + String((unsigned long)(millis() / 60000UL)) + "min";
  for (int page = 0; page < 2; page++)
  {
    if (page == 0) showMessage(ip, l2, 0x07FF);
    else           showMessage(p2a, p2b, 0x07FF);
    unsigned long t0 = millis();
    while (millis() - t0 < 3000)
    {
      delay(30);
      if (digitalRead(btnPin) == LOW) { while (digitalRead(btnPin) == LOW) delay(10); return; }
    }
  }
}

static void btnRunAction(int a)
{
  if (a <= 0) return;
  Serial.println("[BTN] action " + String(a));
  // Mode Recalbox natif : l'ecran appartient a EmulationStation, seules les actions de maintenance s'appliquent.
  const bool maint = (a == 7 || a == 9 || a == 10 || a == 6 || a == 4 || a == 5);
  if (recalboxNativeMode && !maint) { Serial.println("[BTN] ignore (mode natif)"); return; }
  switch (a)
  {
    case 1:   // GIF suivant
      if (!g_sdOpInProgress) requestNextGif = true;
      break;
    case 2:   // pause / reprise
      if (g_sdOpInProgress) webDmdResume();
      else { webDmdSetMainMsg("PAUSE"); webDmdPause("BOUTON : REPRISE", 0xFFE0); }
      break;
    case 3:   // sequence widgets immediate (consommee dans loop())
      if (!g_sdOpInProgress) g_btnClockNow = 1;
      break;
    case 11:  // horloge seule, forcee meme si l'horloge est desactivee (v269)
      if (!g_sdOpInProgress) g_btnClockNow = 2;
      break;
    case 4:   // luminosite : cycle 25 / 50 / 75 / 100 %
    {
      int curPct = (int)round(screenBrightness * 100.0 / 255.0);
      int next = (curPct < 25) ? 25 : (curPct < 50) ? 50 : (curPct < 75) ? 75 : (curPct < 100) ? 100 : 25;
      screenBrightness = map(next, 0, 100, 0, 255);
      if (display) display->setBrightness8(screenBrightness);
      writeConfigFlag("brightness", String(next));
      Serial.println("[BTN] luminosite -> " + String(next) + "%");
      break;
    }
    case 5:   // ecran eteint / allume (luminosite 0, lecture inchangee, rien n'est ecrit sur la SD)
    {
      static bool s_off = false;
      s_off = !s_off;
      if (display) display->setBrightness8(s_off ? 0 : screenBrightness);
      Serial.println(String("[BTN] ecran ") + (s_off ? "eteint" : "allume"));
      break;
    }
    case 6:   // ecran info
      btnShowInfoScreen();
      if (!g_sdOpInProgress && !recalboxNativeMode) requestNextGif = true;
      break;
    case 7:   // URL de la page de config
      btnPostCmd(MqttCommand::CMD_SHOW_CONFIG);
      break;
    case 8:   // reprendre DMD
      if (g_sdOpInProgress) webDmdResume();
      break;
    case 9:   // mode AP de secours
      btnPostCmd(MqttCommand::CMD_WIFI_RECOVERY);
      break;
    case 10:  // redemarrer
      btnPostCmd(MqttCommand::CMD_REBOOT);
      break;
  }
}

// v333 -- diagnostic : niveau lu sur la broche et duree de l'appui en cours (GET /load : btn_level, btn_low_ms, btn_armed)
volatile int g_btnLevel = -1; volatile unsigned long g_btnLowMs = 0; volatile bool g_btnArmed = false; volatile unsigned long g_btnLowSince = 0;
static void pollPhysicalButton()
{
  if (!btnEnabled) { g_btnArmed = false; return; }
  static bool s_init = false;
  if (!s_init) { pinMode(btnPin, INPUT_PULLUP); s_init = true; }
  const unsigned long now = millis();
  // v333 -- ARMEMENT : un bouton absent / une broche tenue a l'etat bas par le materiel (DMD1 rev 3.0 sans bouton : redemarrage a chaque enregistrement, action « tres long » = redemarrer) ne doit
  // JAMAIS declencher d'action. Le bouton n'est pris en compte qu'apres 1 s CONTINUE a l'etat haut (repos) ; une broche restee basse > 3 s apres un appui est declaree bloquee et desarmee jusqu'au prochain repos.
  {
    const int lv = digitalRead(btnPin); g_btnLevel = lv;
    if (lv == LOW) { if (g_btnLowSince == 0) g_btnLowSince = now; g_btnLowMs = now - g_btnLowSince; } else { g_btnLowSince = 0; g_btnLowMs = 0; }
    static unsigned long s_highSince = 0;
    if (lv == HIGH) { if (s_highSince == 0) s_highSince = now; if (!g_btnArmed && now - s_highSince >= 1000) { g_btnArmed = true; Serial.println("[BTN] arme (repos haut >= 1 s)"); } }
    else s_highSince = 0;
    if (g_btnArmed && lv == LOW && g_btnLowMs > (unsigned long)btnVLongMs + 3000UL) { g_btnArmed = false; Serial.println("[BTN] broche bloquee a l'etat bas : desarme"); }
    if (!g_btnArmed) return;
  }
  static bool s_stable = false;          // etat anti-rebondi (true = appuye)
  static bool s_raw = false;
  static unsigned long s_rawSince = 0, s_pressAt = 0, s_releaseAt = 0;
  static bool s_vlongFired = false;
  static uint8_t s_clicks = 0;
  const bool raw = (digitalRead(btnPin) == LOW);
  if (raw != s_raw) { s_raw = raw; s_rawSince = now; }
  if (raw != s_stable && now - s_rawSince >= 30)
  {
    s_stable = raw;
    if (s_stable) { s_pressAt = now; s_vlongFired = false; }
    else if (!s_vlongFired)
    {
      const unsigned long held = now - s_pressAt;
      if (held >= (unsigned long)btnLongMs) { s_clicks = 0; btnRunAction(btnActLong); }
      else
      {
        s_clicks++;
        s_releaseAt = now;
        // Pas d'action « double » configuree : l'appui court part tout de suite, sans delai d'attente.
        if (btnActDouble == 0) { s_clicks = 0; btnRunAction(btnActShort); }
        else if (s_clicks >= 2) { s_clicks = 0; btnRunAction(btnActDouble); }
      }
    }
  }
  if (s_stable && !s_vlongFired && now - s_pressAt >= (unsigned long)btnVLongMs)
  {
    s_vlongFired = true; s_clicks = 0;
    btnRunAction(btnActVLong);
  }
  if (!s_stable && s_clicks == 1 && now - s_releaseAt >= 350)
  {
    s_clicks = 0;
    btnRunAction(btnActShort);
  }
}

void loop()
{
  // v111 -- INSTRUMENTATION DIAGNOSTIC TEMPORAIRE (a retirer une fois la
  // cause confirmee) : detecteur GENERIQUE de changement de currentMode --
  // plus de 40 sites d'ecriture differents dans ce fichier, impossible a
  // tous instrumenter individuellement. Capture ICI, au tout debut de
  // loop() (avant tout traitement de cette iteration), la valeur de
  // currentMode telle qu'elle etait a la FIN de l'iteration precedente --
  // n'importe quelle transition, peu importe le site qui l'a causee, est
  // ainsi loguee. Objectif : confirmer/infirmer qu'une sortie prematuree de
  // MODE_SCORE (bug "flash fugace" rapporte par l'utilisateur, ni le
  // diagnostic cmd= existant ni le log "score expire" ne l'ont captee)
  // passe bien par une ecriture directe de currentMode plutot que par un
  // mecanisme non encore identifie.
  {
    static DisplayMode s_lastLoggedMode = MODE_PLAYLIST;
    static bool s_first = true;
    if (s_first) { s_lastLoggedMode = currentMode; s_first = false; }
    else if (currentMode != s_lastLoggedMode) {
      Serial.println("[DIAG] currentMode " + String((int)s_lastLoggedMode) + " -> " + String((int)currentMode)
                     + " t=" + String(millis()));
      s_lastLoggedMode = currentMode;
    }
  }
  // v87 (2026-08-17) -- INSTRUMENTATION DIAGNOSTIC TEMPORAIRE : episode reel
  // observe sur materiel -- rafale de std::bad_alloc rattrapees (chunk 1,
  // pre-chargement du GIF suivant pendant une rotation playlist normale,
  // heap coince a maxalloc=4596) suivie de 65s de silence TOTAL avant
  // qu'une commande MQTT deja en attente (posee des la connexion reussie)
  // ne soit enfin traitee -- alors que processPendingMqttCommand() est
  // censee etre appelee sans aucune condition a CHAQUE iteration (voir
  // juste en dessous). Hypothese a confirmer/infirmer : le cout du
  // throw/catch C++ lui-meme (chunk 1, try/catch autour de SD.open()) sous
  // heap deja critique pourrait etre bien plus eleve que prevu sur ESP32.
  // Heartbeat INCONDITIONNEL (2s, ne depend d'aucun etat) pour savoir OU
  // loop() se trouve reellement si ce silence se reproduit -- si meme ce
  // heartbeat s'arrete, loop() est vraiment bloque (pas juste "coince en
  // MODE_BLACK sans rien logger"). A retirer une fois la cause confirmee.
  {
    static unsigned long s_loopDiagLastMs = 0;
    if (millis() - s_loopDiagLastMs >= 2000)
    {
      s_loopDiagLastMs = millis();
      // v109 -- instrumentation diagnostic (voir memoire projet worktree
      // dev-mame-score-mqtt-bridge : corruption memoire silencieuse
      // suspectee de longue date, jamais localisee -- hypothese testee ici :
      // depassement de PILE de loopTask, pas de heap. uxTaskGetStackHighWaterMark()
      // renvoie le MINIMUM historique d'octets de pile libres jamais atteint
      // depuis le demarrage de la tache (valeur qui ne fait QUE decroitre,
      // jamais remonter) -- inutile de capturer pile au bon moment, ce log
      // periodique (2s, deja existant) suffit a reveler le pire cas atteint
      // au fil d'une session, meme si le pic de pile lui-meme ne dure que
      // quelques ms (ex. pendant la chaine d'appels profonde drawRaw565()->
      // fs::FS::open()->VFS->FatFs->SPI vue dans le crash TASK_WDT du
      // 2026-08-18). stackMin exprime en OCTETS (uxTaskGetStackHighWaterMark
      // renvoie des words sur ESP32/FreeRTOS -- xPortGetFreeHeapSize non
      // utilise ici, conversion *4 le rend directement comparable a la
      // taille de pile allouee en octets, ex. 8192 par defaut pour loopTask).
      uint32_t stackMinWords = uxTaskGetStackHighWaterMark(nullptr);
      Serial.println("[LOOPDIAG] t=" + String(millis())
                     + " mode=" + String((int)currentMode)
                     + " gifOpened=" + String(gifOpened)
                     + " gifRawPackMode=" + String(gifRawPackMode)
                     + " requestNextGif=" + String(requestNextGif)
                     + " nextGifPathLen=" + String(nextGifPath.length())
                     + " free=" + String(ESP.getFreeHeap())
                     + " maxalloc=" + String(ESP.getMaxAllocHeap())
                     // v143 -- minFreeHeap= (ESP.getMinFreeHeap(), plancher
                     // historique jamais remis a zero) + connectAttempts=
                     // (g_totalConnectAttempts) : suivi continu (pas
                     // seulement au moment des tentatives MQTT) pour
                     // corroborer une derive lente vs un declenchement lie
                     // au nombre de cycles connect()/subscribe() ecoules.
                     + " minFreeHeap=" + String(ESP.getMinFreeHeap())
                     + " connectAttempts=" + String(g_totalConnectAttempts)
                     + " pendingType=" + String((int)pendingCmd.type)
                     + " stackMinBytes=" + String(stackMinWords));   // v341 : uxTaskGetStackHighWaterMark() renvoie DEJA des octets sur ce core (l'ancien *4 gonflait la marge : 19 072 affiches = 4 768 reels)
      // v9 -- separe de la ligne [LOOPDIAG] ci-dessus (v8, meme contenu) :
      // la ligne combinee etait systematiquement affichee tronquee/corrompue
      // en usage reel (confirme sur des centaines de cycles consecutifs,
      // meme motif chaque fois -- pas un artefact ponctuel) une fois ces
      // champs ajoutes a la chaine deja longue de la ligne [LOOPDIAG]
      // principale. Cause exacte non confirmee (String trop longue/trop de
      // concatenations chainees dans un seul appel, ou limite du buffer
      // Serial) -- separer en 2 appels distincts plus courts est la
      // reponse la plus sure sans avoir a trancher laquelle des deux.
      long udpAgoMs = (g_lastUdpSeenMs > 0) ? (long)(millis() - g_lastUdpSeenMs) : -1;
      Serial.println("[LOOPDIAG2] udpSeen=" + String(g_udpPacketsSeen)
                     + " udpKept=" + String(g_udpPacketsKept)
                     + " udpAgoMs=" + String(udpAgoMs)
                     + " wifiStatus=" + String((int)WiFi.status())
                     + " rssi=" + String(WiFi.RSSI()));
      // v192 -- ligne SEPAREE et COURTE (voir commentaire v9 juste au-dessus
      // : une ligne trop longue/trop de concatenations se corrompt en usage
      // reel) -- etat power-save WiFi reel, jamais visible jusqu'ici.
      // 0=WIFI_PS_NONE (sain), 1=WIFI_PS_MIN_MODEM (suspect, DTIM), 2=
      // WIFI_PS_MAX_MODEM. esp_wifi_get_ps() peut echouer avant que le
      // driver WiFi soit pleinement initialise (tres tot au boot) -- err
      // ignoree, psmode reste alors a sa valeur precedente (ou -1 au tout
      // 1er appel, jamais un etat reel confondu avec NONE=0).
      {
        static int8_t s_lastPsMode = -1;
        wifi_ps_type_t psMode;
        if (esp_wifi_get_ps(&psMode) == ESP_OK) s_lastPsMode = (int8_t)psMode;
        Serial.println("[WIFIPS] mode=" + String(s_lastPsMode));
        // v193 -- CAUSE TROUVEE (lecture du code source WiFiGeneric.cpp du
        // core 3.3.11) : WiFi.setSleep(false) est un NO-OP SILENCIEUX tant
        // que WiFi.STA.started()==false au moment de l'appel -- il se
        // contente alors de memoriser la valeur voulue dans une variable
        // interne (_sleepEnabled) JAMAIS relue/appliquee nulle part
        // ensuite, et renvoie true (faux succes). Exactement le cas de cette
        // branche : setSleep(false) pose dans setup() AVANT WiFi.begin()
        // (STA pas encore demarree) -- confirme sur materiel : [WIFIPS]
        // mode=1 (WIFI_PS_MIN_MODEM) en PERMANENCE depuis le tout premier
        // log apres connexion jusqu'a 100s+ d'uptime, jamais 0, y compris
        // pendant un [UDPGAP] capture en direct. Fix auto-correcteur ICI
        // (independant de savoir OU exactement WiFi.setSleep(false) a ete
        // avale silencieusement) : appel direct a esp_wifi_set_ps()
        // (contourne le wrapper Arduino defaillant) des que l'etat mesure
        // n'est pas deja WIFI_PS_NONE, reappuye a chaque cycle ~2s tant que
        // necessaire -- assez tot pour couper le power-save avant qu'il
        // n'ait l'occasion de causer une seule coupure de reception.
        if (s_lastPsMode != (int8_t)WIFI_PS_NONE)
        {
          esp_err_t psErr = esp_wifi_set_ps(WIFI_PS_NONE);
          Serial.println("[WIFIPS] power-save actif (mode=" + String(s_lastPsMode)
                         + ") -> esp_wifi_set_ps(WIFI_PS_NONE) direct, err=" + String((int)psErr));
        }
      }
    }
  }
  // processPendingMqttCommand() APPELE EN PREMIER (2026-08-09, v62) --
  // AVANT handleWebConfig() -- voir changelog v62 : webServer->handleClient()
  // et mqttClient.loop() (mqttTask()) passent tous deux par la meme couche
  // socket LWIP bas niveau ; si handleWebConfig() se bloque sur un verrou
  // LWIP retenu ailleurs (meme famille que le deadlock mqttTask/LWIP deja
  // documente), TOUT le reste de cette iteration de loop() -- y compris
  // processPendingMqttCommand() -- restait bloque avec lui, laissant
  // pendingCmd (un seul slot) se faire ecraser silencieusement par chaque
  // nouveau message MQTT recu entre-temps (rien n'etait jamais traite ni
  // logue). Ne resout pas la cause racine (verrou hors de portee du code
  // applicatif) mais garantit que la derniere commande en attente AU DEBUT
  // de l'iteration est bien consommee avant tout risque de blocage sur
  // handleWebConfig().
  processPendingMqttCommand();
  // v1 -- piste UDP (voir TRANSPORT_PLAN_UDP.md) : parsePacket() non
  // bloquant, meme raisonnement de placement que processPendingMqttCommand()
  // juste au-dessus (consommer/poser pendingCmd tot dans l'iteration, avant
  // tout risque de blocage plus bas type handleWebConfig()).
  handleUdpCommand();
  pollVpinballUdp(); // Phase 2 vpinball/libdmdutil -- no-op si featVpinballDmd desactive
  otaHealthTick();   // v244 -- valide la nouvelle image apres 60 s de fonctionnement sain (sinon retour arriere automatique)
  // v4 -- resync UDP (voir sendUdpHello()) : detecte la transition
  // deconnecte->connecte (couvre AUSSI le tout 1er boot, s_wifiWasConnected
  // demarre a false -- voir changelog v182, le hello dedie de
  // setupWiFiFromConfig() a ete retire, cette couverture-ci est desormais
  // la SEULE source du hello de boot). Comparaison d'etat simple (static
  // bool), cout nul hors transition -- recalboxIP deja resolu au boot, pas
  // de nouvelle requete mDNS ici (WiFi.status() seul suffit a detecter la
  // transition).
  // v182 -- BOOT_HELLO_MIN_DELAY_MS=5000 : retarde SPECIFIQUEMENT le hello
  // de la toute 1ere connexion (boot) jusqu'a ce que le heap ait eu le
  // temps de se stabiliser apres le reste de setup() (playlist, 1er GIF,
  // config web -- CRASH REEL confirme sur materiel sinon, voir DECISIONS.md
  // et le changelog v182 pour le detail complet). N'affecte QUE le tout
  // premier appel (s_bootFirstLoopMs fige au tout premier passage ici) --
  // toute reconnexion WiFi ULTERIEURE (loin du boot, heap deja stable au
  // fonctionnement normal) reste immediate, comme avant.
  {
    static bool s_wifiWasConnected = false;
    static unsigned long s_bootFirstLoopMs = 0;
    if (s_bootFirstLoopMs == 0) s_bootFirstLoopMs = millis();
    const unsigned long BOOT_HELLO_MIN_DELAY_MS = 5000UL;
    bool wifiNowConnected = (WiFi.status() == WL_CONNECTED);
    bool bootGraceElapsed = (millis() - s_bootFirstLoopMs) >= BOOT_HELLO_MIN_DELAY_MS;
    if (wifiNowConnected && !s_wifiWasConnected && bootGraceElapsed)
    {
      sendUdpHello(); broadcastFeatureStatus();
      // v176 -- ecran "RecalBox connectee" (CMD_WAITING_MQTT) retabli (retour
      // utilisateur : verifie qu'aucune des 4 alertes -- connectee/
      // deconnectee/pas de wifi/pas de recalbox -- ne s'affichait plus en
      // UDP, toutes les 4 vivaient exclusivement dans mqttTask(), mort
      // depuis MQTT_ENABLED=false). L'affichage/effacement de cet ecran
      // (drawRecalboxConnectedOverlay(), g_mqttConnectedScreenUntilMs,
      // delai minimum) est deja transport-agnostique -- ne verifie que
      // pendingCmd.type, jamais mqttClient -- donc fonctionne tel quel une
      // fois seulement POSTE depuis l'UDP.
      // v10 (2026-09-14) -- BUG REEL corrige (retour utilisateur : "RecalBox
      // connecte" affiche alors que RB1 est eteinte) : ce point ne postait
      // CMD_WAITING_MQTT qu'en reaction au WiFi, jamais a une confirmation
      // reelle de RB1 -- sendUdpHello() ci-dessus est fire-and-forget,
      // "reussit" meme sans personne pour l'entendre. Ne poste plus
      // directement ici : pose g_pendingConnectedScreenOnPong, consomme
      // au 1er vrai PONG recu ensuite (voir son handler plus haut dans
      // handleUdpCommand()) -- preuve que RB1 est reellement joignable.
      g_pendingConnectedScreenOnPong = true;
      s_wifiWasConnected = true;
    }
    else if (!wifiNowConnected)
    {
      // v182 -- ne marque la transition consommee QUE sur un vrai envoi
      // (ci-dessus) -- si le delai de grace n'est pas encore ecoule
      // (wifiNowConnected && !s_wifiWasConnected && !bootGraceElapsed),
      // s_wifiWasConnected reste false et ce bloc retentera au prochain
      // tour de loop(), jusqu'a ce que le delai soit passe -- le hello de
      // boot n'est donc jamais perdu, juste retarde.
      s_wifiWasConnected = false;
    }
  }
  // v200 - 2026-09-12 - safe-modify - UDPREARM RETIRE ENTIEREMENT (retour
  // utilisateur explicite, apres toute la chasse au bug de cette session --
  // "tous ces ping/pong et rearm sont toujours necessaire ?") : ce
  // mecanisme (v10, ci-dessous, MITIGATION jamais confirmee comme un vrai
  // fix) recreait le socket UDP (stop()+begin()) toutes les 30s au cas ou
  // il aurait ete bloque. Sur TOUTE cette session de mesure intensive
  // (v195 a v199 : accumulateurs de temps bloque, max par-appel, sonde
  // active a 1s pendant une coupure detectee), AUCUN episode n'a jamais
  // montre une reception reellement figee (la sonde active obtient
  // TOUJOURS une reponse en quelques dizaines de ms, jamais de
  // "probes>1") -- rien ne prouve que ce rearm ait jamais debloque quoi
  // que ce soit. Pire : stop()+begin() ouvre forcement une breve fenetre
  // sans aucun listener UDP cote OS -- si un vrai paquet arrivait pile a
  // ce moment, il serait perdu, ce qui pourrait avoir CONTRIBUE a une
  // partie des coupures observees plutot que les resoudre. Retire sans
  // remplacement -- voir DECISIONS.md pour le detail complet de
  // l'investigation qui a mene a ce retrait.
  // v175 -- FILET DE SECURITE RETABLI (retour utilisateur decisif : "sur un
  // reboot sain, le 1er marquee suffit a figer le DMD qui ne repasse meme
  // plus en playlist automatique apres 60s d'inactivite" -- observation qui
  // a permis de trouver la vraie cause de la PERMANENCE du symptome, meme si
  // la cause du blocage reseau lui-meme reste non elucidee). Ce filet
  // existait deja, IDENTIQUE dans l'esprit, a l'interieur de mqttTask() (voir
  // MQTT_OFFLINE_FALLBACK_MS/g_lastMqttUsefulMs juste au-dessus dans ce
  // fichier) -- mort depuis MQTT_ENABLED=false (v161) comme les alertes
  // "RecalBox (dé)connectee" (voir commentaire v3 pres de MQTT_ENABLED) :
  // sous MQTT, un reseau bloque finissait TOUJOURS par etre rattrape ici
  // apres 60s ; en full UDP, plus AUCUN mecanisme ne surveillait
  // l'inactivite reseau -- un blocage UDP (n'importe laquelle sa cause
  // exacte) devenait donc un gel PERMANENT au lieu d'un simple hoquet de 60-
  // 90s. Reimplemente ici sur g_lastUdpSeenMs (deja suivi, MAJ a CHAQUE
  // paquet vu par handleUdpCommand(), pas seulement les paquets retenus)
  // au lieu de g_lastMqttUsefulMs -- meme seuil MQTT_OFFLINE_FALLBACK_MS
  // (60s), meme mecanisme de reprise (g_pendingDefault, slot dedie deja
  // utilise partout ailleurs). Verifie a chaque iteration de loop() (cout
  // nul : une comparaison d'entiers) mais ne DECLENCHE qu'une fois par
  // episode de blocage (garde currentMode!=MODE_PLAYLIST, comme l'original).
  {
    unsigned long nowMs2 = millis();
    if (g_lastUdpSeenMs > 0 && (nowMs2 - g_lastUdpSeenMs) >= MQTT_OFFLINE_FALLBACK_MS
        && currentMode != MODE_PLAYLIST && gifCount > 0 && !g_sdOpInProgress)
    {
      Serial.println("[UDP] injoignable (" + String(MQTT_OFFLINE_FALLBACK_MS / 1000)
                     + "s sans paquet) -> reprise playlist");
      if (mqttCmdMutex != nullptr && xSemaphoreTake(mqttCmdMutex, pdMS_TO_TICKS(100)) == pdTRUE)
      {
        g_pendingDefault = true;
        xSemaphoreGive(mqttCmdMutex);
      }
    }
  }
  // v176 -- "Pas de wifi" retablie (retour utilisateur : verifie qu'aucune
  // des 4 n'etait fonctionnelle en UDP -- voir aussi CMD_WAITING_MQTT
  // ci-dessus pour "RecalBox connectee"). Vivait dans mqttTask()
  // (wifiDownStreak, mort depuis MQTT_ENABLED=false) -- reimplementee ici,
  // independante de tout ce qui suit UDP (WiFi.status() seul suffit,
  // comme l'original). L'affichage/effacement (showNoWifiRecalboxAlert(),
  // clignotement, effacement sur tout vrai CMD_* recu) est deja
  // transport-agnostique, inchange.
  // v183 -- "RecalBox non connectee" RETIREE d'ici, deplacee dans le bloc
  // ping/pong dedie plus bas (voir son commentaire complet + DECISIONS.md)
  // -- l'ancienne logique (silence applicatif = deconnexion) confondait un
  // DMD sain sans navigation active avec une vraie injoignabilite de RB1,
  // cause du bug de boucle infinie documente dans DECISIONS.md.
  {
    static unsigned long s_wifiDownSinceMs = 0;
    static int s_wifiAlertCount = 0;
    const int UDP_ALERT_MAX_COUNT = 3;
    const unsigned long UDP_ALERT_REPEAT_MS = 20000UL;
    unsigned long nowMs3 = millis();
    if (WiFi.status() != WL_CONNECTED)
    {
      if (s_wifiDownSinceMs == 0) s_wifiDownSinceMs = nowMs3;
      if (!g_sdOpInProgress && s_wifiAlertCount < UDP_ALERT_MAX_COUNT)
      {
        unsigned long downMs = nowMs3 - s_wifiDownSinceMs;
        bool dueNow = (s_wifiAlertCount == 0 && downMs >= 1000UL)
                    || (s_wifiAlertCount > 0 && downMs >= (unsigned long)s_wifiAlertCount * UDP_ALERT_REPEAT_MS);
        if (dueNow) { g_noWifiRecalboxPending = true; s_wifiAlertCount++; }
      }
    }
    else
    {
      s_wifiDownSinceMs = 0;
      s_wifiAlertCount = 0;
    }
  }
  // v183 -- ping/pong dedie (voir sa declaration/DECISIONS.md) -- pilote
  // l'alerte "RecalBox non connectee" (declenchement ET reset du
  // compteur). Independant du hello de mesure v174 (UDPREARM plus bas,
  // qui garde son role de diagnostic du gel de reception, jamais utilise
  // pour une alerte de connectivite).
  {
    static int s_recalboxDisconnectedAlertCount = 0;
    const int UDP_ALERT_MAX_COUNT = 3;
    unsigned long nowMsPing = millis();
    // v190 -- detection de DEBUT de coupure, verifiee a CHAQUE loop() (pas
    // seulement au cycle 15s ci-dessous) pour un horodatage de debut
    // precis. Basee sur g_lastUdpSeenMs (n'importe quel paquet recu, pas
    // seulement le ping dedie) -- volontairement DECOUPLEE de pingMissed
    // plus bas, qui peut rester vrai meme si du VRAI trafic (une commande
    // reelle, ou le pong d'un autre ping comme UDPREARM) est arrive entre-
    // temps -- voir g_udpGapStartMs pour le detail complet du pourquoi.
    if (WiFi.status() == WL_CONNECTED && g_udpGapStartMs == 0
        && g_lastUdpSeenMs != 0 && (nowMsPing - g_lastUdpSeenMs) >= UDP_PING_INTERVAL_MS)
    {
      g_udpGapStartMs = g_lastUdpSeenMs;
      // v192 -- psmode releve ICI (debut de coupure) -- voir commentaire
      // complet pres du releve jumeau en fin de coupure.
      wifi_ps_type_t psModeStart;
      int8_t psStartVal = (esp_wifi_get_ps(&psModeStart) == ESP_OK) ? (int8_t)psModeStart : -1;
      Serial.print("[UDPGAP] debut coupure (dernier paquet vu il y a ");
      Serial.print(nowMsPing - g_lastUdpSeenMs);
      Serial.print("ms) psmode=");
      Serial.print(psStartVal);
      // v197 -- fenetre CAUSALE (avant le gel, pas pendant) : ces
      // accumulateurs ne sont PAS remis a zero ici (seulement a la
      // reception d'un vrai paquet) -- ils refletent donc exactement le
      // temps bloque/rendu entre le dernier paquet recu et l'instant ou
      // le silence est detecte. A comparer au "sdMax"/"frameMax" du
      // "fin coupure" jumeau : si un pic ici (sdMax/frameMax) coincide
      // avec le debut du gel, hypothese "collision SD/reception"
      // fortement confirmee -- si les 2 restent petits ici alors que le
      // gel demarre quand meme, la cause est ailleurs qu'un blocage SD.
      Serial.print(" sdBlockedMs=");
      Serial.print(g_sdBlockedAccumMs);
      Serial.print(" sdMax=");
      Serial.print(g_sdBlockedMaxMs);
      Serial.print(" frameRenderMs=");
      Serial.print(g_frameRenderAccumMs);
      Serial.print(" frameMax=");
      Serial.println(g_frameRenderMaxMs);
    }
    // v198 -- sonde active pendant un [UDPGAP] en cours (voir declaration
    // de g_lastGapProbeMs) -- INDEPENDANTE du cycle g_lastPingSentMs
    // ci-dessous, expres pour ne pas perturber le rythme de detection de
    // l'alerte "RecalBox non connectee". Le PONG resultant reutilise le
    // handler [UDPCHK] generique existant (latence affichee relative a
    // g_lastPingSentMs, potentiellement perimee ici -- cosmetique
    // uniquement, aucune decision ne s'appuie dessus) ; ce qui compte est
    // g_udpGapProbeCount, logue a la fin de coupure.
    if (g_udpGapStartMs != 0 && WiFi.status() == WL_CONNECTED
        && (nowMsPing - g_lastGapProbeMs) >= 1000)
    {
      g_lastGapProbeMs = nowMsPing;
      g_udpGapProbeCount++;
      sendUdpPing();
    }
    if (WiFi.status() == WL_CONNECTED && (nowMsPing - g_lastPingSentMs) >= UDP_PING_INTERVAL_MS)
    {
      // Le ping envoye au cycle precedent (g_lastPingSentMs) n'a jamais
      // recu son pong depuis -- ce cycle est rate. g_lastPingSentMs==0 =
      // tout premier ping depuis le boot, pas encore de cycle a juger.
      unsigned long previousPingSentMs = g_lastPingSentMs;
      bool pingMissed = (previousPingSentMs != 0) && (g_lastPongSeenMs < previousPingSentMs);
      g_lastPingSentMs = nowMsPing;
      sendUdpPing();
      // v200 - 2026-09-12 - safe-modify - BUG REEL corrige (retour
      // utilisateur : "cette alerte est fausse, le DMD n'est pas
      // deconnecte") : UN SEUL ping dedie rate suffisait a afficher
      // l'alerte "RecalBox hors ligne" -- or toute cette session de
      // mesure (v195-v199) a montre que la reception repond TOUJOURS en
      // quelques dizaines de ms des qu'on la teste reellement (sonde
      // active, jamais de probes>1) : un ping isole perdu est un
      // evenement UDP normal (fire-and-forget, aucune garantie de
      // livraison), pas une preuve de deconnexion. static
      // s_consecutivePingMissed compte les cycles RATES D'AFFILEE (remis
      // a 0 des qu'un pong arrive a temps) -- l'alerte n'est plus
      // declenchee qu'a partir de 2 ratés consecutifs (~30s de silence
      // confirme sur 2 cycles independants), ce qu'un simple paquet isole
      // perdu ne peut plus produire.
      static int s_consecutivePingMissed = 0;
      if (!pingMissed)
      {
        // pong recu a temps -- connexion saine, un futur episode
        // redeclenchera bien ses 3 affichages depuis le debut.
        s_recalboxDisconnectedAlertCount = 0;
        s_consecutivePingMissed = 0;
      }
      else
      {
        s_consecutivePingMissed++;
        if (recalboxIPCount > 1 && recalboxTarget == 0) rbProbeOthers();   // v316 : l'active ne repond pas -> sonder les autres Recalbox de la liste
        g_resendFeaturesOnNextPong = true; // v226 -- voir sa declaration
        // v190 -- l'ancien log "ping rate -- deconnexion... en cours
        // depuis ~Xms" ici (v186) mesurait UN SEUL ping dedie manque,
        // indiscernable d'un simple paquet isole perdu -- remplace par le
        // suivi d'episode [UDPGAP] debut/fin ci-dessus/dans le drain loop,
        // qui se base sur TOUT paquet recu et donne une duree reelle sans
        // ambiguite. Le compteur d'alerte reste logge ici, utile pour
        // suivre le fonctionnement de l'alerte affichee elle-meme.
        Serial.print("[UDPCHK] ping rate (consecutif=");
        Serial.print(s_consecutivePingMissed);
        Serial.print(" alerteCount=");
        Serial.print(s_recalboxDisconnectedAlertCount);
        Serial.println("/3)");
      }
      if (pingMissed && s_consecutivePingMissed >= 2 && !g_sdOpInProgress && currentMode != MODE_PLAYLIST
               && s_recalboxDisconnectedAlertCount < UDP_ALERT_MAX_COUNT)
      {
        g_recalboxDisconnectedPending = true;
        s_recalboxDisconnectedAlertCount++;
      }
    }
  }
  // playlistGenStep() (2026-08-10, RETOUR de cette architecture -- voir
  // changelog v67) : avance la generation de playlist d'un pas borne, cout
  // quasi nul quand aucune generation n'est active (un seul if). Appelee
  // ici, avant handleWebConfig(), meme position qu'a l'origine (avant le
  // 2026-07-30).
  playlistGenStep();
  handleWebConfig(); maintainWiFi(); maintainApRecovery();
  pollPhysicalButton();   // v265 -- bouton physique (sortie immediate si desactive)
  decoStatsService();     // v281 -- ecriture differee des statistiques (jamais pendant une partie)
  // Alerte "No wifi, No Recalbox" (2026-08-05, demande utilisateur) --
  // repli ici pour le cas ou la demande (g_noWifiRecalboxPending, posee
  // par mqttTask()) survient alors qu'aucune playlist n'est en cours de
  // lecture (MODE_BLACK, aucun GIF charge, etc.) : rien a proteger d'une
  // coupure en plein milieu dans ce cas, applique immediatement. Si une
  // playlist tourne (MODE_PLAYLIST), c'est plutot le case MODE_PLAYLIST
  // ci-dessous (entre deux GIFs) qui consomme cette demande.
  if (g_noWifiRecalboxPending && currentMode != MODE_PLAYLIST) {
    showNoWifiRecalboxAlert();
  }
  // Idem pour "RecalBox non connectee" (2026-08-05) -- meme repli hors
  // MODE_PLAYLIST, voir commentaire ci-dessus.
  if (g_recalboxDisconnectedPending && currentMode != MODE_PLAYLIST) {
    showRecalboxDisconnectedAlert();
  }
  // Application differee d'un "default" recu trop tot (v49, 2026-08-03,
  // demande explicite utilisateur) : voir CMD_DEFAULT/declaration de
  // MQTT_WAITING_MIN_DISPLAY_MS pour le detail complet -- ici, on se
  // contente d'appliquer l'action memorisee des que le delai minimum
  // d'affichage de l'ecran "RecalBox connectee" est ecoule.
  if (g_mqttDefaultPendingAfterMinDisplay && millis() >= g_mqttWaitingMinDisplayUntilMs)
  {
    g_mqttDefaultPendingAfterMinDisplay = false;
    g_mqttConnectedScreenUntilMs = 0;
    // Idem pour l'alerte "No wifi, No Recalbox" (2026-08-05) : un vrai
    // contenu MQTT reprend la main, plus besoin d'attendre son
    // expiration ni de laisser une demande en attente perimee.
    g_noWifiRecalboxScreenActive = false;
    g_noWifiRecalboxPending = false;
    g_recalboxDisconnectedScreenActive = false;
    g_recalboxDisconnectedPending = false;
    // v85 (2026-08-17) -- BUG REEL confirme sur materiel (log + observation
    // ecran) : ce chemin appelle resumePlaylist() DIRECTEMENT, en
    // contournant le case CMD_DEFAULT de processPendingMqttCommand() (voir
    // ce case pour le raisonnement complet) -- donc s'il s'applique APRES
    // qu'une vraie partie ait demarre entre-temps (le "default" etait
    // differe depuis l'ecran de connexion, potentiellement plusieurs
    // dizaines de secondes plus tot), l'affichage repassait bien en
    // MODE_PLAYLIST mais g_inGameMarquee restait bloque a true -- etat
    // incoherent (currentMode==MODE_PLAYLIST mais "en jeu" du point de vue
    // de l'alternance hi-score/game_info, qui exige MODE_PNG/MODE_GIF pour
    // se declencher -- ne se declenche donc plus JAMAIS, silencieusement,
    // jusqu'au prochain vrai CMD_STOP/CMD_DEFAULT/CMD_SYSTEM/CMD_INGAME).
    // C'etait la cause du bug "overlay ne s'affiche jamais" (voir memoire
    // projet) -- PAS une corruption memoire.
    // v104 -- g_inGameMarquee retire (hi-score port supprime).
    Serial.println("[CMD] default differe applique -> reprise playlist");
    resumePlaylist();
  }
  // Clignotement du texte "RecalBox connectee" pendant tout l'affichage
  // (demande utilisateur 2026-07-29) -- sans effet si un vrai media a deja
  // pris la main. Toggle simple ~2 fois/seconde, pas de garde-fou de cout
  // necessaire (juste un redessin de bande + eventuellement 2 print, deja
  // fait a chaque CMD_WAITING_MQTT).
  // v45 (2026-08-03) -- reprise automatique de la playlist par delai fixe
  // RETIREE (demande explicite utilisateur, comportement confirme errone en
  // test reel) : la logique voulue est d'attendre INDEFINIMENT un vrai
  // message MQTT tant que la Recalbox reste connectee -- c'est elle qui
  // decide quand revenir a la playlist (CMD_DEFAULT, pont marquee sur
  // veille/lecture d'un clip), jamais un delai arbitraire cote DMD.
  // g_mqttConnectedScreenUntilMs n'est plus un horodatage d'expiration mais
  // un simple drapeau "ecran d'attente actif" (pose a CMD_WAITING_MQTT,
  // remis a 0 des qu'un vrai contenu prend la main : CMD_DEFAULT/CMD_SYSTEM/
  // CMD_GAME/CMD_STOP) -- utilise uniquement pour piloter ce clignotement.
  if (g_mqttConnectedScreenUntilMs != 0 && currentMode == MODE_PNG && currentPngPath == String(DEFAULT_RAW565_PATH) && !g_sdOpInProgress)
  {
    static unsigned long lastBlinkMs = 0;
    static bool blinkVisible = true;
    if (millis() - lastBlinkMs > 400)
    {
      blinkVisible = !blinkVisible;
      drawRecalboxConnectedOverlay(blinkVisible);
      lastBlinkMs = millis();
    }
  }
  // Clignotement + auto-resolution de l'alerte "No wifi, No Recalbox"
  // (2026-08-05, demande utilisateur) -- bloc jumeau du precedent mais
  // drapeau/duree distincts (voir declaration de g_noWifiRecalboxScreenActive) :
  // ecran TEMPORISE (5s, NO_WIFI_ALERT_DISPLAY_MS), pas d'attente indefinie
  // d'un message externe qui ne viendra jamais tant que le WiFi est down.
  if (g_noWifiRecalboxScreenActive && currentMode == MODE_PNG && currentPngPath == String(DEFAULT_RAW565_PATH) && !g_sdOpInProgress)
  {
    static unsigned long lastNoWifiBlinkMs = 0;
    static bool noWifiBlinkVisible = true;
    if (millis() - lastNoWifiBlinkMs > 400)
    {
      noWifiBlinkVisible = !noWifiBlinkVisible;
      drawNoWifiNoRecalboxOverlay(noWifiBlinkVisible);
      lastNoWifiBlinkMs = millis();
    }
    if (millis() >= g_noWifiRecalboxUntilMs)
    {
      g_noWifiRecalboxScreenActive = false;
      // v104 -- g_inGameMarquee retire (hi-score port supprime).
      Serial.println("[WIFI] No wifi, No Recalbox -- delai ecoule, reprise playlist");
      resumePlaylist();
    }
  }
  // Clignotement + auto-resolution de l'alerte "RecalBox non connectee"
  // (2026-08-05, demande utilisateur) -- bloc jumeau du precedent (WiFi
  // OK mais mqttClient.state()==-2, drapeau/duree distincts).
  if (g_recalboxDisconnectedScreenActive && currentMode == MODE_PNG && currentPngPath == String(DEFAULT_RAW565_PATH) && !g_sdOpInProgress)
  {
    static unsigned long lastRecalboxDiscBlinkMs = 0;
    static bool recalboxDiscBlinkVisible = true;
    if (millis() - lastRecalboxDiscBlinkMs > 400)
    {
      recalboxDiscBlinkVisible = !recalboxDiscBlinkVisible;
      drawRecalboxDisconnectedOverlay(recalboxDiscBlinkVisible);
      lastRecalboxDiscBlinkMs = millis();
    }
    if (millis() >= g_recalboxDisconnectedUntilMs)
    {
      g_recalboxDisconnectedScreenActive = false;
      // v104 -- g_inGameMarquee retire (hi-score port supprime).
      Serial.println("[CMD] RecalBox non connectee -- delai ecoule, reprise playlist");
      // v189 -- marque explicitement que CE passage en playlist est force
      // par une coupure applicative (pas un choix reel) -- consomme au
      // prochain PONG recu pour rattraper l'etat reel (voir sa declaration).
      g_recalboxDisconnectedForcedPlaylist = true;
      resumePlaylist();
    }
  }
  // Progression de playlistGenTask() affichee sur le DMD (voir
  // PlaylistGenStatus/webDmdOverlayLine2(), web_config.h) -- uniquement si le
  // mode config est DEJA actif (jamais pour l'imposer : la tache elle-meme
  // ne touche jamais gif/display/currentMode -- voir le commentaire complet
  // pres de PlaylistGenStatus, juste avant #include "web_config.h"). Si
  // l'utilisateur a repris le DMD pendant le scan (currentMode != MODE_CONFIG),
  // on ne touche a rien -- la lecture GIF continue sans interference.
  // Throttle 2s, large marge sous les 5000ms d'expiration du message DMD
  // (SD_OP_SUBMSG_EXPIRE_MS).
  {
    static unsigned long lastPlGenDmdMs = 0;
    if (millis() - lastPlGenDmdMs > 2000)
    {
      // plGenStatusMutex retire (2026-08-10) : plus d'acces concurrent
      // possible, tout tourne desormais dans loop().
      bool active = g_plGenStatus.active;
      String dirName = g_plGenStatus.curDirName;
      int gifs = g_plGenStatus.curDirGifs;
      if (active && currentMode == MODE_CONFIG)
      {
        webDmdOverlayLine2(plGenDmdText(dirName, gifs), 0x07E0);
      }
      lastPlGenDmdMs = millis();
    }
  }
  // v104 -- bloc declencheur d'alternance score/game_info (TRIGDIAG inclus)
  // retire entierement (hi-score port supprime, test empirique rc=-4).
  if(requestReboot) {delay(100);rbRestart("ino:15638");}

  // v1 - 2026-09-17 - safe-modify - Mode vpinball actif (voir vpinball_dmd.h,
  // enterVpinballMode()/exitVpinballMode()) : le pipeline GIF/playlist normal
  // est entierement SUSPENDU pendant qu'une table vpinball envoie des
  // trames reelles -- ni openNextGif() ni le switch(currentMode) (rendu
  // GIF/PNG/score/playlist) ne s'executent, exactement comme si loop()
  // s'arretait ici pour cette iteration. Tout ce qui precede ce point
  // (WebServer, WiFi/MQTT, handleUdpCommand(), pollVpinballUdp()) continue
  // de tourner normalement -- seul le rendu GIF/playlist, qui detient les
  // gros buffers (gifRawFrameBuf/gifRawDelayCache/raw565FullBuf) liberes
  // par enterVpinballMode() pour faire de la place au decompresseur zlib
  // vpinball (~11 Ko), est mis en pause. Choisi ICI (juste avant le switch,
  // qui est la toute derniere chose de loop() -- rien apres a sauter par
  // erreur) plutot que dans le switch lui-meme, pour ne toucher a aucun des
  // ~700 lignes de logique par-mode deja fragiles/documentees ailleurs.
  if (vpinballModeActive) { return; }

  // v265 -- action « horloge » du bouton : meme enchainement que l'horloge planifiee (showClock() puis GIF frais).
  if(g_btnClockNow)
  {
    const uint8_t btnKind=g_btnClockNow; g_btnClockNow=0;
    if(!g_sdOpInProgress&&(currentMode==MODE_GIF||currentMode==MODE_PLAYLIST))
    {
      bool okSeq;
      if(btnKind==2){ g_clockForce=true; okSeq=showClock(); g_clockForce=false; }   // horloge seule forcee
      else okSeq=runDecoSequence();
      if(!okSeq) currentMode=MODE_BLACK;
      else if(!g_sdOpInProgress){ if(nextGifFile){nextGifFile.close();nextGifFile=File();} requestNextGif=true; }
    }
  }
  if(requestNextGif&&!g_sdOpInProgress){requestNextGif=false;openNextGif();}

  switch(currentMode)
  {
  case MODE_PLAYLIST:
    if(!gifOpened){display->clearScreen();currentMode=MODE_BLACK;break;}
    {
      // v196 -- mesure du rendu de frame lui-meme (voir g_frameRenderAccumMs)
      // -- SEUL ce site jumeau (+ MODE_GIF) fait un vrai SD.read() par
      // frame, en continu, sans le yield/poll UDP deja present dans la
      // boucle d'attente juste en dessous.
      unsigned long t0Frame = millis();
      int fd=0; bool frameOk=gifPlayFrameCompat(false,&fd);
      unsigned long dFrame = millis() - t0Frame;
      g_frameRenderAccumMs += dFrame;
      if (dFrame > g_frameRenderMaxMs) g_frameRenderMaxMs = dFrame;  // v197
      if(!frameOk){
        // Alerte "No wifi, No Recalbox" (2026-08-05, demande utilisateur) :
        // le GIF courant vient de se terminer naturellement (frameOk==false)
        // -- point d'insertion volontairement choisi ICI, AVANT openNextGif(),
        // pour ne jamais couper une animation en plein milieu. L'alerte
        // affichee prend la main pour 5s (voir showNoWifiRecalboxAlert()),
        // puis resumePlaylist() (appele automatiquement dans loop() a
        // l'expiration du delai) enchaine sur le GIF suivant normalement --
        // la rotation reprend sans perte de position.
        if (g_noWifiRecalboxPending) {
          showNoWifiRecalboxAlert();
          break;
        }
        // Idem pour "RecalBox non connectee" (2026-08-05) -- meme
        // placement entre deux GIFs.
        if (g_recalboxDisconnectedPending) {
          showRecalboxDisconnectedAlert();
          break;
        }
        // v269 -- cycle du decor : actif des qu'un element l'est ; declencheur = nombre de GIFs OU temps ecoule (entre deux GIFs)
        const bool decoOn = decoAnyActive();
        const bool trigTime = (decoTrigMode == 1 && clockIntervalMin > 0);
        if(decoOn && !trigTime) clockGifCounter++;
        openNextGif();
        if(decoOn)
        {
          const int gifEvery = (clockIntervalGifs < 1) ? 10 : clockIntervalGifs;
          const bool fire = trigTime ? ((millis() - g_decoLastMs) >= (unsigned long)clockIntervalMin * 60000UL) : (clockGifCounter >= gifEvery);
          if(fire)
          {
            clockGifCounter = 0; g_decoLastMs = millis();
            if(!runDecoSequence()) { currentMode = MODE_BLACK; break; }
            if(g_sdOpInProgress) { break; }
            if(nextGifFile) { nextGifFile.close(); nextGifFile = File(); }
            break;
          }
        }
        break;
      }
      if(fd<=0)fd=10;
      // v97 -- BUG REEL confirme sur materiel (abort() decode via addr2line,
      // ELF verifie) : MEME cause que le crash deja corrige en v91/v95
      // (getNextGif()->getNextGifRandom()->SD.open() double-echec
      // d'allocation, non rattrapable par le try/catch existant), mais un
      // 3e site d'appel DIFFERENT, jamais protege -- celui-ci dans la boucle
      // de frame MODE_GIF elle-meme (prefetch du GIF suivant pendant la
      // lecture), distinct des 2 deja corriges dans openNextGif(). Meme
      // seuil dedie (PREFETCH_NEXT_GIF_MIN_HEAP=8000, v95) -- pire cas si
      // heap trop bas : prefetch simplement saute, retente a la frame
      // suivante (aucun impact visuel, le GIF en cours continue).
      if(nextGifPath.length()==0 && ESP.getMaxAllocHeap()>=PREFETCH_NEXT_GIF_MIN_HEAP)nextGifPath=getNextGif();
      unsigned long t=millis();
      // v128 -- delay(0)->delay(1), meme raisonnement/meme fix que la boucle
      // jumelle case MODE_GIF (rawpack) plus bas -- voir son commentaire
      // complet. Ce site touche SD moins souvent (prefetch, pas par frame)
      // mais c'est exactement le meme motif, applique par coherence.
      // v177 -- VERSION ATTENUEE de v172 (reverte en v173 -- voir son
      // changelog complet pour le risque identifie : appeler
      // handleUdpCommand() a CHAQUE tick de 1ms, soit jusqu'a ~1000x/s,
      // multipliait les tentatives de malloc(1460) internes a la librairie
      // UDP sous heap deja bas, cause plausible d'un gel reel observe sur
      // materiel). Ici : au plus 1 appel toutes les UDP_POLL_IN_WAIT_MS
      // (75ms) -- borne le pire cas de latence a ~75-100ms (au lieu de
      // jusqu'a ~1.25s mesure en reel sans ce fix) tout en divisant la
      // frequence d'appel par ~75x par rapport a v172. Static locale a ce
      // site (independante du site jumeau MODE_GIF juste plus bas).
      {
        static unsigned long s_lastUdpPollInWaitMs = 0;
        const unsigned long UDP_POLL_IN_WAIT_MS = 75;
        while((long)(millis()-t)<fd)
        {
          if(hasPendingMqttCommand())break;
          processPendingMqttCommand();
          unsigned long nowPoll=millis();
          // v180 -- garde heap ajoutee (voir declaration de UDP_POLL_IN_WAIT_MIN_HEAP) : "vaut mieux un lag qu'un blocage".
          if(nowPoll-s_lastUdpPollInWaitMs>=UDP_POLL_IN_WAIT_MS && ESP.getFreeHeap()>=UDP_POLL_IN_WAIT_MIN_HEAP){s_lastUdpPollInWaitMs=nowPoll;handleUdpCommand();}
          delay(1);
        }
      }
      // Pre-chargement opportuniste (deja optionnel avant : ne fait rien si
      // nextGifFile est deja pris). sdAccessMutex retire (2026-08-10).
      if(nextGifPath.length()>0&&!nextGifFile){
        nextGifFile=SD.open(nextGifPath.c_str());
      }
    }
    break;

  case MODE_GIF:
    if(!gifOpened){display->clearScreen();currentMode=MODE_BLACK;break;}
    {
      // v196 -- meme mesure que le site jumeau MODE_PLAYLIST, voir son
      // commentaire complet + la declaration de g_frameRenderAccumMs.
      unsigned long t0Frame = millis();
      int fd=0; bool frameOk=gifPlayFrameCompat(false,&fd);
      unsigned long dFrame = millis() - t0Frame;
      g_frameRenderAccumMs += dFrame;
      if (dFrame > g_frameRenderMaxMs) g_frameRenderMaxMs = dFrame;  // v197
      if(!frameOk){
        gifResetCompat();
        // v104 -- point de coupure overlay score/game_info/achievement retire
        // (hi-score port supprime, test empirique rc=-4).
        break;
      }
      if(fd<=0)fd=10;
      unsigned long t=millis();
      // v128 -- delay(0) -> delay(1) (retour utilisateur : deconnexions MQTT
      // courtes pendant la veille gameclip, correlees a un rendu MODE_GIF/
      // gifRawPackMode=1 prolonge -- voir DECISIONS.md). Cause trouvee :
      // drawGifRaw565Frame() (appelee par gifPlayFrameCompat() juste avant
      // cette boucle) fait un SD.read() a CHAQUE frame, en continu pendant
      // toute la duree de l'animation -- son propre commentaire, deja
      // present avant cette session, documente ce point precis comme "le
      // point de contention le plus frequent... deadlock mqttTask/LWIP".
      // delay(0) (~taskYIELD(), quasi aucun temps rendu a l'ordonnanceur)
      // remplace par delay(1) (vrai yield d'au moins 1 tick) -- laisse une
      // fenetre reelle au traitement WiFi/LWIP pendant les lectures SD
      // repetees. N'affecte pas la duree totale d'attente (la boucle
      // continue de cibler fd ms, juste avec des iterations moins
      // frequentes/plus efficaces) ni la fluidite visible de l'animation.
      // v177 -- meme motif que le site jumeau MODE_PLAYLIST plus haut (voir
      // son commentaire complet) : handleUdpCommand() au plus 1x/75ms au
      // lieu de v172 (chaque tick 1ms, reverte en v173, risque de malloc
      // repete sous heap bas). Static locale INDEPENDANTE de celle du site
      // MODE_PLAYLIST (2 cases mutuellement exclusives du meme switch, pas
      // besoin de partager).
      {
        static unsigned long s_lastUdpPollInWaitMs2 = 0;
        const unsigned long UDP_POLL_IN_WAIT_MS = 75;
        while((long)(millis()-t)<fd)
        {
          if(hasPendingMqttCommand())break;
          processPendingMqttCommand();
          unsigned long nowPoll=millis();
          // v180 -- garde heap ajoutee (voir declaration de UDP_POLL_IN_WAIT_MIN_HEAP) : "vaut mieux un lag qu'un blocage".
          if(nowPoll-s_lastUdpPollInWaitMs2>=UDP_POLL_IN_WAIT_MS && ESP.getFreeHeap()>=UDP_POLL_IN_WAIT_MIN_HEAP){s_lastUdpPollInWaitMs2=nowPoll;handleUdpCommand();}
          delay(1);
        }
      }
    }
    break;

  case MODE_PNG:
    if(currentPngPath.length()==0){
      // si un mask doit rester visible (LENT), on n'efface pas l'Ã©cran ici
      if(displayedMaskSysName.length()==0) display->clearScreen();
      currentMode=MODE_BLACK;break;
    }
    if(!pngDrawn)
    {
      if(currentPngAsyncWanted)
      {
        // Lancer le decode async si necessaire
        if(!asyncPngInProgress && !asyncPngReady)
        {
          // async PNG doit Ãªtre dÃ©clenchÃ© uniquement depuis CMD_GAME (slow PNG),
          // on Ã©vite donc de relancer ici pour ne pas spammer des tÃ¢ches.
        }
        // Fallback sÃ©curitÃ© si lâ€™async ne devient jamais prÃªt
        // Si lâ€™async sâ€™est terminÃ©e (Ã©chec ou abandon) sans devenir ready, fallback immÃ©diatement
        else if(!asyncPngInProgress && !asyncPngReady)
        {
          Serial.println("[PNG-ASYNC] async ended -> fallback drawPng reqId=" + String(asyncPngActiveRequestId)
                         + " path=" + currentPngPath);
          asyncPngCancel = true;
          drawPng(currentPngPath);
          pngDrawn = true;
          currentPngAsyncWanted = false;
          asyncPngReady = false;
        }
        else if(!asyncPngReady && asyncPngStartMs > 0 && (millis() - asyncPngStartMs) > 1500UL)
        {
          Serial.println("[PNG-ASYNC] timeout(1500ms) fallback drawPng reqId=" + String(asyncPngActiveRequestId) + " path=" + currentPngPath);
          asyncPngCancel = true;
          drawPng(currentPngPath);
          pngDrawn = true;
          currentPngAsyncWanted = false;
          asyncPngReady = false;
        }

        // Si pret, blit et on repasse en etat PNG affiche
        if(asyncPngReady)
        {
          // Ne pas effacer le mask tant qu'il doit rester affichÃ© : on recouvre directement en blit
          if(displayedMaskSysName.length()==0) display->clearScreen();
          blitPngAsyncFbToDisplay();
          asyncPngReady = false;
          currentPngAsyncWanted = false;
          pngDrawn = true;
        }
      }
      else
      {
        // Comportement normal (PNG "N")
        drawPng(currentPngPath);
        pngDrawn = true;
      }
    }
    // v104 -- consommation de l'overlay en attente retiree (hi-score port
    // supprime, test empirique rc=-4).
    {
      // v179 -- meme defaut que MODE_PLAYLIST/MODE_GIF (v177)/showClock()
      // (voir leurs commentaires complets) trouve par l'audit systematique
      // de TOUS les appelants de hasPendingMqttCommand() (demande
      // utilisateur explicite : chercher tous les sites d'un coup plutot
      // que de les decouvrir un par un). Attente courte (100ms max, donc
      // impact deja limite avant meme ce fix) mais meme correction par
      // coherence/completude.
      static unsigned long s_lastUdpPollInPngWaitMs = 0;
      const unsigned long UDP_POLL_IN_PNGWAIT_MS = 75;
      unsigned long t=millis();
      while((long)(millis()-t)<100)
      {
        if(hasPendingMqttCommand())break;
        processPendingMqttCommand();
        unsigned long nowPoll=millis();
        if(nowPoll-s_lastUdpPollInPngWaitMs>=UDP_POLL_IN_PNGWAIT_MS && ESP.getFreeHeap()>=UDP_POLL_IN_WAIT_MIN_HEAP){s_lastUdpPollInPngWaitMs=nowPoll;handleUdpCommand();}
        delay(1);
      }
    }
    break;

  case MODE_CONFIG:
    // Message de statut transitoire (webDmdPause(), ex: "Mise en cache...")
    // expire apres SD_OP_SUBMSG_EXPIRE_MS sans mise a jour -- retour au
    // message persistant (IP du DMD, pose par triggerWebConfigMode()) plutot
    // que de rester affiche indefiniment une fois le process termine.
    // g_sdOpSubMsgSetAt reste a 0 (donc cette condition jamais vraie) tant
    // que webDmdPause() n'a jamais ete appelee -- les ecrans de boot/secours
    // WiFi (g_sdOpSubMsg assigne directement) ne sont pas concernes.
    if (g_sdOpSubMsgSetAt != 0 && g_sdOpSubMsg != g_sdOpPersistentSubMsg &&
        millis() - g_sdOpSubMsgSetAt > SD_OP_SUBMSG_EXPIRE_MS) {
      g_sdOpSubMsg = g_sdOpPersistentSubMsg;
      g_sdOpSubMsgColor = g_sdOpPersistentSubMsgColor;
      g_sdOpSubMsgSetAt = millis();
      g_configDmdDirty = true;
    }
    if (g_configDmdDirty) {
      webDmdForceRedraw();
    }
    // Defilement ligne 1 -- pas de 4px/tick (au lieu de 1px, 2026-08-09,
    // demande utilisateur : le message WiFi de secours coupait la fin du
    // texte avant d'avoir eu le temps de defiler jusqu'au SSID/IP dans la
    // fenetre de 6s entre 2 bascules, voir maintainApRecovery()).
    {
      bool scroll1 = (g_sdOpMsg.length() * 6) > 128;
      if (scroll1 && millis() - g_sdOpLastScroll1 > 100) {
        g_sdOpScrollOffset1 = (g_sdOpScrollOffset1 + 4) % (g_sdOpMsg.length() * 6 + 32);
        g_sdOpLastScroll1 = millis();
        display->fillRect(0, 4, 128, 8, 0);
        display->setTextColor(0xFFE0);
        display->setCursor(1 - g_sdOpScrollOffset1, 4);
        display->print(g_sdOpMsg);
      }
    }
    // Defilement ligne 2 -- meme acceleration + drawSdOpSubMsgAt() pour
    // le rendu 2-couleurs (voir g_sdOpSubMsgWhiteFrom). Pause ~1.8s des
    // que la fin de la chaine (le SSID/IP en blanc) devient entierement
    // visible a l'ecran (2026-08-09, demande utilisateur), au lieu de
    // continuer a defiler sans jamais s'arreter dessus.
    {
      int textW2 = (int)g_sdOpSubMsg.length() * 6;
      bool scroll2 = textW2 > 128;
      if (scroll2 && millis() - g_sdOpLastScroll > 100) {
        if (g_sdOpSubMsgPauseUntil != 0 && (long)(millis() - g_sdOpSubMsgPauseUntil) < 0) {
          // En pause : ne pas avancer le defilement pour l'instant.
        } else {
          g_sdOpSubMsgPauseUntil = 0;
          int revealOffset = textW2 - 128; // fin de chaine tout juste entierement visible
          int newOffset = g_sdOpScrollOffset + 4;
          bool justRevealed = (g_sdOpScrollOffset < revealOffset) && (newOffset >= revealOffset);
          g_sdOpScrollOffset = newOffset % (textW2 + 32);
          g_sdOpLastScroll = millis();
          display->fillRect(0, 24, 128, 8, 0);
          drawSdOpSubMsgAt(1 - g_sdOpScrollOffset);
          if (justRevealed) g_sdOpSubMsgPauseUntil = millis() + 1800UL;
        }
      }
    }
    delay(1);
    break;

  case MODE_SCORE:
    // v110 -- retour AUTOMATIQUE au jeu, timer 100% local (voir entete
    // changelog) : ne consomme aucun message MQTT pour revenir, garantie
    // anti-blocage explicitement demandee par l'utilisateur.
    if ((long)(millis() - g_scoreShowUntilMs) >= 0) {
      currentMode = g_modeBeforeScore;
      // MODE_PNG saute son dessin si pngDrawn==true (voir case MODE_PNG) --
      // jamais touche pendant l'affichage du score, donc encore a true ici :
      // sans ce reset, l'ecran resterait fige sur le score apres le retour
      // de mode. MODE_GIF/MODE_PLAYLIST n'ont pas besoin de ca :
      // gifPlayFrameCompat() redessine integralement a chaque appel.
      if (currentMode == MODE_PNG) pngDrawn = false;
      Serial.println("[CMD] score expire -> retour au jeu (mode=" + String((int)currentMode) + ")");
    }
    delay(1);
    break;

  case MODE_BLACK:
  default:
    if (g_sdOpInProgress) {
      processPendingMqttCommand();
      delay(1);
    }
    // v92 -- BUG REEL confirme sur materiel (ecran noir fige ~2min30 observe
    // sur ce build meme, suite a un nom de fichier tronque faisant echouer
    // openNextGif()) : ce case n'avait JAMAIS retente quoi que ce soit --
    // contrairement au blocage heap (qui pose requestNextGif=true et retente,
    // voir openNextGif()), un simple echec d'ouverture (fichier tronque/
    // corrompu, ou desormais aussi le repli CMD_GAME totalement echoue,
    // v92 plus haut) laissait l'ecran noir INDEFINIMENT jusqu'a un evenement
    // MQTT externe fortuit. Fix : retente periodique (meme mecanisme
    // requestNextGif que le blocage heap, rate-limite a 3s pour ne pas
    // marteler la SD) -- getNextGifRandom()/Sequential() tirera tres
    // probablement un index DIFFERENT du fichier fautif, donc pas de boucle
    // infinie sur le meme fichier corrompu.
    //
    // v106 (2026-08-18) -- BUG REEL confirme sur materiel : ce retry se
    // declenchait AUSSI pendant un scroll rapide sur un systeme "lent"
    // (isSlow, ex. mame gros romset) -- le repli CMD_GAME sur ROM non
    // cachee (case 'cached=?', voir plus haut) pose deliberement
    // currentMode=MODE_BLACK comme simple astuce technique pour eviter un
    // clearScreen() (le mask/repli visuel reste affiche, ecran PAS
    // reellement noir/vide), mais laisse ce case le traiter comme un VRAI
    // echec bloque -- au bout de 3s sans nouvelle commande (facilement
    // atteint entre deux ROM du meme defilement rapide), la playlist
    // normale se relancait par-dessus, provoquant des flashs de GIFs
    // aleatoires visibles EN PLEIN MILIEU d'un defilement actif. Distinction
    // fiable trouvee : ce repli pose aussi pngDrawn=true (contenu reellement
    // affiche), alors que les VRAIS cas bloques vises par le fix v92
    // (fichier gif corrompu, repli CMD_GAME totalement echoue) posent tous
    // pngDrawn=false. Fix : ne retenter que si pngDrawn est faux.
    if (decoWidgetsOnly && !g_sdOpInProgress && !pngDrawn && !hasPendingMqttCommand())   // v299 : WIDGETS SEULS -- enchainement continu (le declencheur n'a plus de sens) ; ecran occupe par un jeu / un score (pngDrawn) ou une page web (g_sdOpInProgress) : on ne touche a rien
    {
      const unsigned long tSeq = millis();
      runDecoSequence();   // renvoie false si anormal : on reboucle simplement ; true y compris si interrompu (commande MQTT / page web), traite au tour suivant
      const unsigned long el = millis() - tSeq;
      if (el < 600) delay(600 - el);   // garde-fou : widgets tous sautes (meteo sans donnee...) = pas de boucle serree
      break;
    }
    if (!g_sdOpInProgress && !pngDrawn)
    {
      static unsigned long s_lastBlackRetryMs = 0;
      if (millis() - s_lastBlackRetryMs >= 3000)
      {
        s_lastBlackRetryMs = millis();
        requestNextGif = true;
      }
    }
    break;
  }
}
