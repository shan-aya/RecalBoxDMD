// ============================================
// web_config.h — Interface web de configuration
//
// safe-modify — Historique des modifications
// ============================================
// Version actuelle : v122
//
// v122 — 2026-12-19 — safe-modify — PLUSIEURS PLAGES PAR WIDGET (firmware 4.52, 3 max, jours propres à chacune) : /load et /save répètent l'id (« 0@08:00-12:00/12345;0@18:00-22:00/67 »), config.ini WIDGET_WIN_<n>=seg,seg ; page /config/schedule : bouton « + plage », suppression d'une plage.
// v121 — 2026-12-16 — safe-modify — Page Réglages : état « EmulationStation connecté » sous la case des alertes RetroAchievements (firmware v447).
// v120 — 2026-12-13 — safe-modify — Page Widgets (demande utilisateur) : « Planification des widgets » au-dessus de « RAZ durées des widgets », meme largeur, une ligne d'explication a cote de chaque bouton ; titre de la page de planification renomme pareil.
//
// v119 — 2026-12-13 — safe-modify — PERIODES D'ACTIVATION DES WIDGETS (firmware v443) : nouvelle page /config/schedule (WEB_CONFIG_SCHEDULE_HTML, FR/EN/ES), bouton « Horaires » dans la page Widgets (3 commentaires HTML/JS retires pour tenir dans le budget : brouillon v353 = seules les cles changees par la page sont ecrites ; v352 = selections non enregistrees restaurees ; v114 = objet flottant), /load /save deco_win, config.ini WIDGET_WIN_<n>.
// v118 — 2026-12-08 — safe-modify — APERCU DE LUMINOSITE (firmware v442) : handleWebConfigSetBrightness() lance l'apercu (requestClockPreview("b"), au plus 1 demande/s) et repousse sa fin (g_brightPrevLastMs) ; handleWebConfigSave() et triggerWebConfigModeSoft() l'arretent (g_clockPreviewAbort). Aucune page HTML/JS modifiee.
// v117 — 2026-12-08 — safe-modify — RECENSEMENT ANONYME (firmware v441) : config.ini re-emet anon_stats (sinon perdu a la prochaine sauvegarde) ; /load annonce census (1 = le DMD envoie lui-meme, 0 = coupe par anon_stats=0). Aucune page HTML/JS modifiee.
// v116 — 2026-11-16 — safe-modify — PAGE DE SECOURS DU PAQUET DE PAGES (retour utilisateur : « réessayer » génère plusieurs redémarrages sans information, l'URL reste sur /webpack-retry (texte brut REBOOT), et on revient en boucle sur la page de secours) : page de secours réécrite (FR/EN/ES, bouton = POST /webpack-retry, plus de redémarrage par simple GET), GET /webpack-status (état + cause du dernier échec + essais) interrogé toutes les 3 s pendant les redémarrages, temps écoulé, redirection automatique vers / quand les pages sont là, message d'échec explicite (paquet non publié / Wi-Fi / heure / mémoire) avec le nom du fichier à copier à la main. Cause conservée en mémoire RTC par ota_update.h v10 (webPackLastErr).
//
// v115 — 2026-11-16 — safe-modify — GIFS DU JEU : MODE MIXTE (page Affichage > GIFs du jeu) : case feat_game_gifs_mixed + « ? » (info-bulle FR/EN/ES), /load, /save, config.ini (firmware v426). Coche : un jeu qui a des GIFs dans /gifs_jeux ne lit que ceux-la ; sans GIF dans le dossier -> recherche automatique dans /gifs. Decoche (defaut) : dossier non vide = exclusif, sinon auto.
//
// v114 — 2026-11-09 — safe-modify — Page Widgets : case « Objet flottant » (widget Liquide, styles Liquide et Aleatoire ; FR/EN/ES), cle deco_liqobj dans GK / /load / /save, config.ini WIDGET_LIQ_OBJ ; l'apercu envoie « ~-1,<0|1> » (hasard + avec / sans objet, pour cet apercu seulement). Envoi /upload kind=webpack : paquet de pages /web/pack_<8 hex>.bin (nom strictement controle, 1 Ko a 256 Ko) pour les essais et pour l'installation Wi-Fi (firmware v418).
//
// v113 — 2026-11-09 — safe-modify — Objets flottants du widget Liquide (dev/liquid-floaters, firmware v418) : envoi /upload kind=lqspr (dir = nom du sprite, ecrit /widgets/liquid/<nom>.spr, 12 a 131072 octets, jamais le nom du client ; a faire apres /prepare-upload comme la page web : sinon la lecture des GIF peut tronquer l'ecriture SD). L'apercu des widgets (POST /clock-preview theme=w4:5:<duree>~<type>[,<objet>]) peut forcer le type de liquide (0..5) et avec / sans objet, le temps de l'apercu seulement (traite dans RecalBox_DMD.ino).
// v112 — 2026-11-07 — safe-modify — Widget Scores en direct (id 11) : DECO_MAX/DECO_ITEM_COUNT 12, nouvelle page /config/sports (competitions ESPN a cocher 3 max, equipes favorites 4 max avec liste proposee chargee par le NAVIGATEUR en HTTPS, prochains matchs), /load /save sports_leagues / sports_teams / sports_next, config.ini WIDGET_SPORTS_*, ligne « Scores en direct » + bouton « Equipes » dans la page Widgets (FR/EN/ES) (firmware v405).
// v111 — 2026-11-07 — safe-modify — Page Horloge : 9 themes (Mario, Level 1-1 et Lava retires ; Matrix/Fire/Rainbow = styles du theme Neon via le nouveau selecteur clock_neon_style), masque 9 bits (511), cle CLOCK_SCHEMA=2 ecrite avant CLOCK_THEME, /load clock_neon_style, /save valide clock_theme (-1..8) et clock_neon_style (0..3), page Couleurs : 5 lignes (Neon, Plasma, Vie, Etoiles, Pluie) ; apercu « theme=4:<style> » (firmware v404).
// v110 — 2026-10-27 — safe-modify — Section « Theme Recalbox » : « Logos reels des consoles » (feat_reels_mode : desactive / tous les themes / seulement les themes coches) + liste a cocher construite a partir des themes installes sur la SD (GET /reels_installed) et des themes deja annonces par la Recalbox (reels_seen), case « Cocher automatiquement les nouveaux themes » (reels_auto_new), aide FR/EN/ES. /load, /save (liste assainie, effet immediat), config.ini (feat_reels_mode, reels_auto_new, reels_themes, reels_seen) et brouillon de page. Firmware v398.
// v109 — 2026-10-13 — safe-modify — Page Widgets : couleurs d'ambiance = pastilles + boutons AUTO (tirage lisible) / RAZ (couleurs d'origine) SOUS la liste des styles ; liste deroulante des themes de citations sous les boutons Apercu + Citations, a leur largeur (firmware v314).
// v108 — 2026-10-13 — safe-modify — Page Widgets : tailles de boutons / champs HOMOGENES (classes wrow, wsel, wnum, wact, wb : hauteur 34 px), Meteo au-dessus d'Ambiance, sections (separateurs apres Meteo et apres Ambiance), ligne de COULEURS alignee sous les champs de selection et proposee pour tous les styles d'ambiance concernes (plasma, pluie, etoiles, vie, liquide, sable 2, lava lamp) ; cles deco_amb_ca_n / deco_amb_cb_n (firmware v311).
// v107 — 2026-10-13 — safe-modify — Boutons « Enreg. & Redemarrer » retires des pages qui n'ont pas besoin de redemarrage (Horloge : appliquee en direct ; Medias : envois sans redemarrage), conserves sur Affichage, Playlist, Wi-Fi, Bouton (broche) et Accueil ; envoi /upload kind=qbg (fonds d'image des citations) (firmware v304).
// v107 — 2026-10-13 — safe-modify — Widgets : ambiance 8 « Lava lamp » (couleurs de l'huile et de la cire au choix ou hasard : deco_lava_oil / deco_lava_wax, WIDGET_LAVA_OIL/WAX), theme d'horloge 14 « Lava lamp » (couleurs : page Horloge et page Couleurs, slot 4, masque 15 themes) (firmware v300).
// v107 — 2026-10-13 — safe-modify — Widgets : reglage « Fond » (playlist de GIFs / widgets seuls sans playlist), deco_bg / WIDGET_BG, declencheur masque en mode widgets seuls (firmware v299).
// v106 — 2026-10-13 — safe-modify — Widgets : themes de citations en LISTE DEROULANTE A COCHER (24 max), duree du widget Citations = nombre de citations, durees par defaut par widget + bouton « Durees par defaut », ambiance « Sable 2 (strates) » (firmware v298).
// v105 — 2026-10-13 — safe-modify — Widget Citations : themes a COCHER dans la ligne du widget (au lieu de la liste deroulante) : aucun coche = tous, plusieurs = tirage au hasard entre eux ; deco_qtheme = liste separee par des virgules (6 max), quoteSlugList() / quoteListHas() (firmware v296).
//
// v104 — 2026-10-13 — safe-modify — Couleurs des horloges : nouvelle page /config/clockcolors (Neon, Plasma, Vie, Etoiles, Pluie : couleur de l'animation et/ou des chiffres, « Auto » = couleurs d'origine, apercu EN DIRECT sur le DMD par POST /clock-color puis /clock-preview), cles clk_anim_n / clk_digit_n dans /load /save, CLOCK_ANIM_n / CLOCK_DIGIT_n dans config.ini ; bouton « Couleurs » dans la page Horloge (firmware v294).
//
// v103 — 2026-10-13 — safe-modify — Page Horloge : 4 nouveaux themes (10 Plasma, 11 Vie, 12 Etoiles, 13 Pluie : fond anime du widget Ambiance), masque de tirage aleatoire sur 14 cases (0x3FFF) (firmware v292).
//
// v102 — 2026-10-13 — safe-modify — Ambiances : styles 5 (Liquide) et 6 (Sable) dans le menu du widget, /save deco_amb jusqu'a 6 (firmware v288).
//
// v101 — 2026-10-12 — safe-modify — Page Citations : le compteur affiche le theme en cours d'edition ; bouton « Enregistrer » aussi sous la zone de texte (firmware v286).
//
// v100 — 2026-10-12 — safe-modify — WIDGET CITATIONS : page /config/quotes (themes par langue : liste, edition en zone de texte, import .txt, suppression, restauration des themes d'origine), envoi en flux par /upload (kind=quote, 64 Ko max), GET /quotes-list /quotes-get, POST /quotes-delete /quotes-restore ; choix du theme dans la page Widgets (deco_qtheme) ; RENOMMAGE : /config/widgets (ancienne adresse /config/deco conservee), config.ini [WIDGETS] / WIDGET_* (firmware v283).
//
// v99 — 2026-10-12 — safe-modify — Widget Citation (id 7, PROTOTYPE de defilement vertical) dans le tableau de la page Widgets ; DECO_ITEM_COUNT 8 (firmware v282).
//
// v98 — 2026-10-12 — safe-modify — Widget Statistiques Recalbox (id 6) dans le tableau de la page Widgets, bouton « Remettre a zero » (POST /stats-reset), DECO_ITEM_COUNT 7 (firmware v281).
//
// v97 — 2026-10-12 — safe-modify — Page d'accueil : les boutons « Enregistrer » et « Enreg. & Redemarrer » passent en BAS de page (apres le menu des sections) au lieu du milieu, dans la section Mode natif (firmware v280).
//
// v96 — 2026-10-12 — safe-modify — Bouton « Retour aux widgets » de la page Horloge place apres « Enregistrer » (meme ordre que les pages Lieu et Evenements : Enregistrer, Retour, Reprendre DMD) (firmware v279).
//
// v95 — 2026-10-12 — safe-modify — Page Evenements : liste deroulante de dates predefinies repetables chaque annee, groupees par pays (France / Royaume-Uni-Etats-Unis / Espagne : Saint-Sylvestre, Noel, Nochebuena, Bonfire Night...), le groupe de la langue de la page en premier ; bouton « Ajouter » = premiere ligne libre, date = prochaine occurrence, « chaque annee » coche. Page Horloge : bouton « Retour aux widgets » (firmware v278).
//
// v94 — 2026-10-12 — safe-modify — DECOR etape 4 : widget Meteo (id 5) dans le tableau de la page Widgets (bouton Lieu partage avec l'ephemeride) ; DECO_ITEM_COUNT 6 (firmware v276).
//
// v93 — 2026-10-12 — safe-modify — Page Widgets : le bouton Apercu envoie le style d'ambiance et la duree affiches (POST /clock-preview theme=w<id>:<style>:<duree>) au lieu de lire le reglage enregistre (firmware v275).
//
// v92 — 2026-10-12 — safe-modify — DECOR etape 3 : widgets COMPTE A REBOURS (id 3) et AMBIANCE (id 4) ; nouvelle page /config/events (jusqu'a 5 evenements : nom, date, chaque annee) ; /load /save deco_ev_1..5 (« NOM|AAAA-MM-JJ|0/1 ») et deco_amb ; config.ini DECO_EV_n / DECO_AMB ; boutons « Evenements » et choix du style d'ambiance dans la page Widgets (firmware v274).
//
// v91 — 2026-10-12 — safe-modify — DECOR etape 2b : widget EPHEMERIDE (id 2) ; nouvelle page /config/place (WEB_CONFIG_PLACE_HTML : recherche ville / code postal par le NAVIGATEUR via le geocodage Open-Meteo, nom modifiable, latitude, longitude, fuseau horaire deplace depuis la page Horloge) ; /load /save deco_lat / deco_lon / deco_place ; config.ini DECO_LAT / DECO_LON / DECO_PLACE ; boutons « Lieu » sur la ligne Ephemeride de la page Widgets (firmware v273).
//
// v90 — 2026-10-12 — safe-modify — Mise a jour OTA (page d'accueil) : popup plein ecran rouge « ECRAN DU DMD ETEINT - NE PAS DEBRANCHER - mise a jour en cours » (fr/en/es, cle ota_popup), affiche des le clic sur « Mettre a jour maintenant » et retire a la fin (ok / echec / delai) (firmware v272).
// v89 — 2026-10-12 — safe-modify — Page Widgets & Horloge : Enregistrer affiche « Enregistrement... » sur le DMD des le clic et apres la sauvegarde, comme les autres pages (firmware v271).
// v88 — 2026-10-12 — safe-modify — Page Horloge : choisir « Aleatoire » ferme l'apercu en cours (POST /clock-preview theme=stop) ; menu « Widgets & Horloge » (firmware v270).
// v87 — 2026-10-12 — safe-modify — DECOR -> WIDGETS : l'horloge devient le widget 0 (deco_mode_0 / deco_dur_0), onglet Horloge retire de la navigation (page /config/clock ouverte par « Choix d'horloge », sans activation / intervalle / duree), cycle regle dans la page Widgets (deco_trigger GIFs ou temps, clock_interval, clock_interval_min) ; /save n'accepte plus clock_enabled / clock_duration ; page Bouton : actions 3 et 11 (firmware v269).
// v86 — 2026-10-12 — safe-modify — DECOR : options de sequence (deco_main_order, deco_add_mode, deco_add_count) (firmware v268).
// v85 — 2026-10-12 — safe-modify — DECOR etape 2a : tableau des widgets (etat, duree, apercu), widget Date (id 1), /load /save deco_mode_N / deco_dur_N, section [DECO] de config.ini (firmware v267).
// v84 — 2026-10-12 — safe-modify — DECOR etape 1 : nouvelle page /config/widgets (coquille) (firmware v266).
// v83 — 2026-10-12 — safe-modify — Lien « Bouton » place apres « Medias » dans la navigation et l'accueil (firmware v265).
// v90 (suite) : messages « lancez la boite a outils PC ... Mode 9 » remplaces par « lancez l'application RecalBoxDMD_toolkit sur PC ... » (fr/en/es).
// v90 (suite 2) : bouton « Telecharger la boite a outils » renomme « Telecharger RecalBoxDMD_toolkit » (fr/en/es).
// NOTE v90 : les en-tetes v83 a v89 n'avaient pas ete ecrits au fil de l'eau (remplacements sans effet) ; consolides ici.
//
// v82 — 2026-10-12 — safe-modify — BOUTON PHYSIQUE : nouvelle page /config/button (WEB_CONFIG_BUTTON_HTML, copie allegee de la page Horloge) : activation, broche, action associee a chaque geste (court, double, long, tres long) et seuils ; /load btn_*, /save btn_* ; section [BUTTON] ajoutee a la reecriture complete de config.ini (sinon perdue a la 1re sauvegarde d'une autre page) ; liens de navigation « Bouton » dans les 5 pages + accueil (firmware v265).
//
// v81 —2026-10-12 — safe-modify — Page Horloge : mise en page des cases de themes (le min-width:120px de « .row input » elargissait chaque case a cocher et la separait de son libelle) ; grille a colonnes regulieres, case collee a son libelle.
//
// v80 — 2026-10-12 — safe-modify — HORLOGE : themes admis au tirage « Aleatoire » (demande utilisateur) : 10 cases a cocher (page Horloge, visibles seulement si Theme = Aleatoire), cle config.ini CLOCK_THEMES_MASK (bit i = theme i, 1023 = tous), /load clock_themes_mask, /save clock_themes_mask ; impossible de decocher la derniere case.
//
// v79 — 2026-10-11 — safe-modify — GET /nstat : etat du flux ZeDMD du mode natif en JSON (diagnostic sans redemarrer le DMD ; vpinball_dmd.h v19).
//
// v78 — 2026-10-11 — safe-modify — LE DMD N'ENTRE PLUS EN MODE CONFIG SUR UNE REQUETE SPECULATIVE (retour utilisateur : « le DMD rentre en mode config des que je tape 192. ») : le navigateur precharge / prerend l'URL auto-completee des les premiers caracteres ; isSpeculativeRequest() (en-tetes Purpose, Sec-Purpose, X-moz collectes par collectHeaders) fait ignorer triggerWebConfigModeSoft() pour ces requetes ; native.js appelle /dmd-open quand une page prerendue est activee ou quand la page est servie depuis le cache (transferSize 0), pour que l'ouverture reelle declenche bien l'affichage.
//
// v77 — 2026-10-11 — safe-modify — Page Wi-Fi, IP STATIQUE (retour utilisateur : cocher la case sans rien d'autre donnait « IP CFG ERR » au redemarrage, rien n'indiquait de remplir les autres champs) : (1) /load renvoie la connexion actuelle (wifi_cur_ip / gw / mask / dns) ; (2) cocher la case PRE-REMPLIT IP, passerelle, masque, DNS depuis cette detection ; (3) la case se decoche toute seule si la detection ne suffit pas ; (4) Enregistrer / Enreg. & Redemarrer sont refuses tant qu'IP, passerelle ou masque manque ; (5) cote firmware, /save n'active JAMAIS une IP statique incomplete.
//
// v76 — 2026-10-11 — safe-modify — Retour test : UN SEUL jeu de boutons Enregistrer / Enreg. & Redemarrer (dans la section Mode natif, en bas) au lieu de deux ; « Demarrage silencieux » n'est plus grise en mode natif (il masque les ecrans WiFi/NTP du demarrage, qui existent aussi en mode natif).
//
// v75 — 2026-10-11 — safe-modify — Mode Recalbox natif dans sa PROPRE section (sous Affichage) ; quand il est coche, les cases Pinball, Alertes RA et Demarrage silencieux sont GRISEES mais GARDENT leur valeur (plus de decochage force, /load renvoie la vraie valeur de feat_vpinball_dmd) : decocher le mode natif retrouve les reglages d'avant. Cle i18n sec_native FR/EN/ES.
//
// v74 — 2026-10-11 — safe-modify — FUSION de la branche mode natif : case « Mode Recalbox natif » (recalbox_native_mode) et case « Alertes RetroAchievements d'ES » (feat_ra_window), aide d'adresse IP pour dmd.zedmd.wifi, pages grisees en mode natif (/native.js) ; conserves a cote de l'OTA, de la langue prioritaire et du retrait du Bluetooth. Textes FR/EN/ES.
//
//
// v73 — 2026-10-05 — safe-modify — Section « Theme Recalbox » : nouvelle case « Langue prioritaire » (feat_lang_priority, defaut decoche, firmware v247) : coche = quand le theme n'a pas de variante pour la langue de la Recalbox, le DMD prefere l'image par defaut traduite aux logos de base du theme (peut differer de l'ecran de la Recalbox) ; decoche = le DMD affiche ce que la Recalbox affiche. Textes FR/EN/ES, /load, /save, config.ini, brouillon de page.
//
// v72 — 2026-10-04 — safe-modify — MISE A JOUR OTA, INTERFACE (firmware v244) : page d'accueil, l'avis « Nouvelle version disponible » propose le bouton « Mettre a jour maintenant » (POST /ota/start) puis
//   interroge /load jusqu'au retour du DMD (ota_last : en-cours -> ok:<v> | ok:deja-a-jour | echec:<cause>) ; le lien USB (Web Installer) reste en secours. Case et nom Bluetooth RETIRES de la page Wi-Fi (le Bluetooth
//   n'existe plus dans le firmware ; les cles bluetooth_* restent lues/reecrites dans config.ini pour ne rien perdre). Libelles « Wi-Fi » -> « Wi-Fi ».
//
// v71 — 2026-10-04 — safe-modify — MISE A JOUR OTA (firmware v244) : route POST /ota/start (declenche le redemarrage en mode mise a jour, bridge otaRequestFromWeb() de ota_update.h), GET /load expose
//   ota_last, la reecriture complete de config.ini re-emet ota_last. L'interface (bouton, retrait de la case Bluetooth) vient a la phase 2.
// --- Entrees de la branche dev/recalbox-native-mode (numerotees v71 / v72 sur cette branche) ---
// Version actuelle : v72
//
// v72 — 2026-10-04 — safe-modify — Case « Alertes RetroAchievements d'ES (experimental) » (config.ini feat_ra_window, /load, /save, brouillon partage de l'accueil, redemarrage requis) : prototype de la fenetre RA,
//   voir RecalBox_DMD.ino v244 / vpinball_dmd.h v14. /handshake actif aussi avec cette option. Textes FR/EN/ES.
//
// v71 — 2026-10-04 — safe-modify — MODE RECALBOX NATIF : sous la case, une aide AFFICHE L'ADRESSE a saisir dans la Recalbox (dmd.zedmd.wifi=<IP de cette page>) et conseille une IP FIXE.
//   Constat du jour : les noms .local (mDNS) ne se resolvent PAS sur la Recalbox (nsswitch « files dns », sans nss-mdns -- meme recalbox.local echoue) ; le nom court passe par le DNS de la
//   box (DHCP) mais l'entree peut etre perimee (dmd-marquee -> ancienne IP) ; et le nom par defaut de la Recalbox « zedmd-wifi » designe un VRAI ZeDMD s'il y en a un sur le reseau. Seule une
//   adresse IP fixe est fiable. Textes FR/EN/ES dans NATIVE_JS.
//
// v68 — 2026-10-03 — safe-modify — FUSION de master dans la branche dev/recalbox-native-mode : les deux branches avaient pris les numeros v66 et v67 (ici v66/v67 du 2026-10-02 = mode natif ; les v66/v67 du 2026-10-03 ci-dessous = suivi du theme et version du firmware, issus de master).
//
//
//
// v70 — 2026-10-04 — safe-modify — Page d'accueil : avis « mettre a jour les scripts Recalbox » et consigne « lancez la boite a outils PC puis un Mode 9 ». GET /load expose scripts_bundle (version annoncee par
//   dmd_udp_resync v11) et rb_age (secondes depuis le 1er paquet de la Recalbox) ; le navigateur compare scripts_bundle au champ « scripts » de manifest.json (deja lu pour le firmware). Scripts anciens (qui
//   n'annoncent rien) : reconnus quand la Recalbox parle depuis >= 90 s sans avoir annonce de version. Nouveau firmware disponible : la consigne Mode 9 est ajoutee a l'avis.
//
// v69 — 2026-10-04 — safe-modify — BUG REEL (retour utilisateur : « j'avais active Pinball et a la reouverture la case est decochee ») : chaque page n'envoyait QUE ses propres champs, et la page d'accueil
//   (luminosite / demarrage silencieux / Pinball) n'avait AUCUN brouillon -> un reglage fait sur une page puis « Enregistrer » clique sur une autre etait perdu en silence. Regle voulue : on passe d'une
//   page a l'autre en reglant ce qu'on veut, PUIS un seul Enregistrer / Enreg. & Redemarrer (de n'importe quelle page) enregistre l'ensemble. Corrige : brouillon localStorage partage (dmd_draft_home / basic /
//   playlist / network / clock) fusionne par allBody() dans CHAQUE enregistrement (accueil compris) et efface en bloc apres un succes ; A la SORTIE (Reprendre DMD / Redemarrer), s'il reste des reglages non enregistres (de n'importe quelle page), une BOITE DE DIALOGUE du site (pas le confirm()/beforeunload du navigateur)
//   l'indique et propose Enregistrer / Quitter quand meme (+ Annuler) ; rien d'autre ne s'affiche : naviguer entre les pages, fermer l'onglet ou actualiser reste libre, les reglages restent en attente.
//
// v68 — 2026-10-04 — safe-modify — La reecriture COMPLETE de config.ini (sauvegarde depuis les pages BASIC/NETWORK/CLOCK/MEDIA) re-emet theme_last / lang_last / region_last
//   (dernier theme, langue et region recus de la Recalbox, memorises par RecalBox_DMD.ino v239) -- sinon ces cles seraient perdues a la 1re sauvegarde web (meme piege que feat_*).
//
// v67 — 2026-10-03 — safe-modify — Page d'accueil de la config web : affiche la VERSION DU FIRMWARE ("Firmware v2.37", champ fw_version ajoute a GET /load,
//   lu dans le marqueur binaire FW_VERSION_MARKER) et, si une version plus recente est publiee, un avis "Nouvelle version disponible : vX.YY - Mettre a jour"
//   (lien vers le Web Installer). La comparaison est faite par le NAVIGATEUR de l'utilisateur, qui lit https://shan-aya.github.io/RecalBoxDMD/install/manifest.json :
//   le DMD n'a besoin d'aucun acces Internet ni de TLS (zero RAM/CPU cote ESP32) ; hors ligne ou en cas d'echec : aucun avis, silencieusement. Textes FR/EN/ES.
//
// v66 — 2026-10-03 — safe-modify — Nouvelle section "Theme Recalbox" (page Affichage) : case feat_theme_follow (defaut coche) = le DMD suit le theme
//   Recalbox pour les logos systeme (RecalBox_DMD.ino v234). Exposee par GET /load, ecrite dans config.ini, appliquee aussitot a la sauvegarde
//   (themeApplyWanted()). Textes FR/EN/ES + aide (?).
//
// v67 — 2026-10-02 — safe-modify — MODE RECALBOX NATIF, suite (retour utilisateur) : tout ce qui ne fonctionne plus dans ce mode est GRISE/inactif (tuiles et liens Affichage-avance/Playlist/Horloge/Medias, controles de ces pages avec bandeau, Demarrage silencieux) et la case Mode Pinball est DECOCHEE+grisee (le mode natif la remplace) -- en direct des qu'on coche la case, sans attendre la sauvegarde. Script commun /native.js (route + PROGMEM NATIVE_JS) inclus dans les 6 pages ; /load renvoie feat_vpinball_dmd=0 en mode natif.
// v66 — 2026-10-02 — safe-modify — MODE RECALBOX NATIF : case a cocher (page BASIC), chargee/enregistree via /load, /save et config.ini (recalbox_native_mode), /handshake actif aussi dans ce mode, confirmation avant activation (toutes les fonctions du firmware sont desactivees, l'ecran est pilote par la Recalbox seule). Textes fr/en/es.
// v65 — 2026-09-13 — safe-modify — BUG REEL corrige (signale par
//   l'utilisateur en plein diagnostic de la boucle AP : "dans le champ
//   selectionner reseau il affiche 3 fois mon reseau 2.4ghz"). Cause :
//   WiFi.scanNetworks() sur ESP32 retourne UNE ENTREE PAR BSSID (par point
//   d'acces physique), pas par SSID -- un routeur mesh/repeteur qui diffuse
//   le meme nom sur plusieurs bornes produisait donc autant de doublons
//   dans la liste JSON de handleWebConfigScanWiFi(). Fix : deduplication
//   par SSID (garde le meilleur RSSI de chaque nom), tri par signal
//   decroissant, reseaux caches (SSID vide) ignores. Sans lien confirme
//   avec la boucle AP elle-meme (WiFi.begin(ssid,...) laisse de toute
//   facon le driver choisir la meilleure BSSID pour un SSID donne) --
//   corrige car c'est un bug reel independant, la cause de la boucle AP
//   reste a l'investigation (voir DECISIONS.md).
//
// v64 — 2026-08-23 — safe-modify — BUG REEL corrige (signale par
//   l'utilisateur : "les pages web n'ont pas de champs pre-remplis",
//   recoupe avec le gel reseau periodique du DMD deja confirme/documente en
//   memoire projet, ~27s, mini_sniffer). fetch('/load')/fetch('/lang') NE
//   REJETTENT PAS pendant un gel -- la connexion est acceptee puis reste en
//   suspens sans jamais resoudre NI rejeter, donc le .catch() deja present
//   (msg_load_error) ne se declenche jamais : page silencieusement vide,
//   sans le moindre message. Reproduit en reel le 2026-08-23 (requete
//   /load : 1er essai timeout ~15s, 2e reussi immediatement). Fix : nouveau
//   helper fetchTimeout() (AbortController, motif deja en usage ailleurs
//   dans ce fichier pour l'upload JS/le polling playlist) applique a /lang
//   ET /load dans les 4 pages (Affichage/Playlist/Reseau/Horloge) ; /load
//   beneficie en plus d'une retentative automatique unique
//   (fetchLoadRetry()) avant d'abandonner et d'afficher msg_load_error.
//   Root cause du symptome horloge signale ce soir (nom du theme affiche en
//   boucle sur chaque GIF, jamais l'horloge elle-meme) : clock_interval=0 ET
//   clock_duration=0 encore en config.ini -- restes bloques a 0 depuis avant
//   le fix v61/enforceClockDefaults() car la page Horloge, deja vide a
//   cause de CE bug-ci, n'a jamais pu etre re-sauvegardee correctement.
//   Consequence attendue : ouvrir la page Horloge maintenant doit charger
//   les vraies valeurs (0/0) puis enforceClockDefaults() les corrige a
//   10/60 dans le FORMULAIRE -- sauvegarder pour que ca persiste en
//   config.ini.
//
// v63 — 2026-08-20 — safe-modify — Case "RA / Navigation" grisee et
//   desactivee (demande utilisateur explicite) : ce reglage n'a
//   actuellement AUCUN effet cote script RB (dmd_achievement.sh ne lit que
//   ra_ingame -- afficher le nombre de succes obtenus/total pour un jeu
//   survole en navigation necessiterait une nouvelle source de donnees,
//   non implementee) -- attribut disabled + opacite reduite + infobulle,
//   popup d'aide mise a jour en consequence. A reactiver le jour ou la
//   fonctionnalite existe reellement.
//
// v62 — 2026-08-20 — safe-modify — Refonte round-robin hi-score/infos/
//   description (voir dmd_score.sh v6/RecalBox_DMD.ino v111 pour le detail
//   complet) : 2 nouveaux reglages page Affichage — "Repetition en
//   navigation" (feat_repeat_browse_cycles, ratio separe du contexte "en
//   jeu") et "Delai d'immobilite (navigation)" (feat_dwell_seconds, etait
//   fixe a 5s en dur cote script, plancher de securite 3s impose ici ET
//   cote firmware). Popups d'aide dediees ajoutees, texte du popup
//   "Repetition en jeu" mis a jour (nouvelle semantique ratio, plus
//   "paquet groupe").
//
// v61 — 2026-08-20 — safe-modify — 3 restaurations/ajouts demandes par
//   l'utilisateur apres relecture des pages Reseau/Horloge :
//   (1) Page Reseau : avertissement IP statique reapparu (perdu lors d'une
//   refonte anterieure, retrouve via git log -S), + popup d'aide au survol
//   sur "Bluetooth" (motif featInfo porte depuis la page Affichage --
//   CSS/JS dediee ajoutee, cette page ne l'avait pas).
//   (2) Page Horloge : indication "Duree d'affichage avant reprise des
//   GIFs" reajoutee sous le champ Duree (sec) -- existait sous forme de
//   title="" avant un refactor, jamais migree vers le motif .hint deja en
//   usage juste au-dessus (Intervalle min).
//   (3) Page Horloge : hint Intervalle (min) complete -- aucune trace d'un
//   avertissement identique trouvee dans DECISIONS.md/memoire/historique
//   git malgre recherche explicite (a signaler si retrouve ailleurs), mais
//   coherent avec la philosophie deja actee du projet (repetition hi-score
//   exprimee en cycles plutot qu'en secondes, meme raisonnement : un
//   minuteur peut deriver, un compteur d'evenements non) -- recommande
//   l'intervalle en nombre de GIFs plutot qu'en minutes.
//   (4) BUG REEL corrige : icone "?" Bluetooth placee A L'INTERIEUR d'un
//   element data-i18n (h2) -- applyLang() ecrase innerHTML au chargement,
//   effacant l'icone immediatement. Deplacee dans un span dedie, sibling.
//   (5) BUG REEL corrige : .hint (page Horloge) debordait horizontalement
//   -- flex:0 0 100% + margin-left:150px depasse la largeur du conteneur
//   de 150px de plus que necessaire. Fix : flex-basis en calc(100% - 150px).
//   (6) Alerte IP statique completee (demande utilisateur, motif retrouve
//   dans la page AP -- "laisser vide pour DHCP") : precise desormais de ne
//   PAS cocher la case si le routeur/box assigne deja une IP fixe.
//   (7) BUG REEL corrige (demande utilisateur) : clock_interval/
//   clock_duration pouvaient valoir 0 avec l'horloge activee (consequence
//   directe du bug de brouillon (6) ci-dessus qui avait ecrit 0 dans les
//   deux). Nouvelle fonction enforceClockDefaults() -- valeurs par defaut
//   (10 GIFs / 60s) appliquees a l'ouverture de page ET avant sauvegarde.
//   (8) Avertissement IP statique deplace juste apres la case a cocher
//   "IP statique" (etait plus bas, apres tous les champs gateway/masque/
//   DNS) -- demande utilisateur, plus proche du reglage concerne.
//   (9) Coherence demandee : les 6 icones "?" page Affichage deplacees
//   APRES le libelle concerne (au lieu d'avant), meme convention que
//   l'icone Bluetooth (page Reseau, ajoutee juste avant).
//   (10) Texte "Apercu applique en direct" repositionne : centre sur le
//   slider de luminosite lui-meme (margin-left:150px, decalage identique a
//   la largeur fixe du libelle) au lieu du milieu de la page entiere, et
//   rapproche verticalement (margin-top negatif).
//
// v60 — 2026-08-20 — safe-modify — 4 correctifs/ajouts suite retours utilisateur
//   en test live sur la page Horloge et le topnav :
//   (1) BUG REEL : brouillon localStorage (g(k,dv), 4 pages) laissait une
//   chaine VIDE ecraser silencieusement la vraie valeur serveur a chaque
//   rechargement -- observe sur clock_interval/clock_duration (vides a
//   l'ouverture, puis ecrits a 0 dans config.ini par la sauvegarde
//   suivante). Fix : chaine vide desormais traitee comme "pas de brouillon".
//   (2) BUG REEL : selectionner "Aleatoire" manuellement dans le theme
//   horloge declenchait quand meme un apercu (un theme tire au sort etait
//   affiche) -- la garde -1 existait deja pour l'apercu auto a l'ouverture
//   de page (v58) mais pas dans le gestionnaire de selection manuelle.
//   (3) Chevauchement visuel topnav / lien Aide+selecteur langue (coin
//   haut-droit, position absolue) -- provoque par l'ajout de l'onglet
//   "Playlist" (v112) qui a elargi la rangee de navigation. Fix : marge
//   haute ajoutee au topnav pour le degager structurellement de la zone du
//   coin, quel que soit le nombre d'onglets.
//   (4) Popup d'aide ajoutee pour "Demarrage silencieux" (meme motif que
//   hi-score/infos/description/RA/repetition), demande utilisateur.
//
// v59 — 2026-08-20 — safe-modify — Page Affichage : fix bug reel popups
//   d'aide (hi-score/infos/description/RA/repetition) qui clignotaient/ne
//   restaient pas affichees au survol (#featInfoBackdrop plein ecran
//   passait au-dessus de l'icone "?" et lui faisait perdre son survol ->
//   boucle ouverture/fermeture) — fix pointer-events:none sur le backdrop,
//   pointer-events:auto sur .help-box seule. Icone "?" deplacee en debut de
//   ligne (avant le libelle) sur les 5 lignes concernees, demande
//   utilisateur.
//
// v58 — 2026-08-11 — safe-modify — Demande utilisateur, 2 ajouts sur
//   l'apercu en direct des themes horloge (v57) + luminosite (v55) :
//   (1) Page Horloge (loadConfig()) : des l'ouverture de la page, le theme
//   deja preselectionne (config sauvegardee ou brouillon localStorage)
//   declenche desormais l'apercu automatiquement, sans avoir a re-cliquer
//   dessus -- SAUF si "Aleatoire" (-1) est preselectionne (rien de
//   pertinent a previsualiser pour un tirage non encore effectue).
//   (2) Petit texte ajoute sous le selecteur de theme (page Horloge) et
//   sous le curseur de luminosite (page Affichage) pour indiquer que
//   l'ajustement s'applique en direct sur le DMD physique -- ces 2
//   mecanismes (v55 luminosite, v57 horloge) etaient jusqu'ici muets sur ce
//   comportement, seulement documentes en commentaire code.
//
// v57 — 2026-08-11 — safe-modify — Apercu en direct des themes horloge
//   (voir RecalBox_DMD.ino v72 pour le detail complet du mecanisme cote
//   firmware). Nouvel endpoint POST /clock-preview (handleWebConfigClockPreview(),
//   arg "theme" = "-1".."9" ou "stop") -- pont vers requestClockPreview()
//   defini dans RecalBox_DMD.ino (ce fichier est inclus AVANT le type
//   MqttCommand/pendingCmd, d'ou le pont plutot qu'un acces direct). Cote
//   JS (page Horloge, WEB_CONFIG_CLOCK_HTML) : le <select id="clock_theme">
//   envoie desormais la selection immediatement sur "onchange" (plus besoin
//   de "Sauvegarder"), et un navigator.sendBeacon() sur pagehide/beforeunload
//   envoie "theme=stop" pour arreter l'apercu quand on quitte la page
//   (Basic/Network/Media etant des pages separees, pas des onglets JS).
//   Pas encore teste sur materiel reel.
//
// v56 — 2026-08-11 — safe-modify — Luminosite DMD appliquee en direct (sans
//   reboot), demande explicite utilisateur (worktree dev/live-brightness,
//   voir aussi RecalBox_DMD.ino v71 pour la commande MQTT associee).
//   handleWebConfigSave() appelle desormais display->setBrightness8() juste
//   apres avoir mis a jour screenBrightness (effet immediat au clic
//   "Sauvegarder", au lieu d'attendre le prochain reboot). Nouvel endpoint
//   POST /set-brightness (handleWebConfigSetBrightness()) : met a jour
//   screenBrightness en RAM et appelle setBrightness8() SANS toucher a
//   /config.ini (ca reste le role de "Sauvegarder") -- utilise pour
//   l'apercu live pendant le drag du curseur de luminosite. Cote JS, le
//   slider #brightness envoie desormais un fetch throttle (>=120ms entre
//   deux envois pendant le drag) vers /set-brightness sur "input", plus un
//   envoi garanti sur "change" (relachement) pour ne pas perdre la valeur
//   finale. Pas encore teste sur materiel reel.
//
// v55 — 2026-08-10 — safe-modify — Page Medias (WEB_CONFIG_MEDIA_HTML),
//   texte d'accompagnement de la section "Envoi GIF" (desc_upload, FR/EN/ES) :
//   la phrase pour un transfert consequent renvoyait vers un ajout manuel
//   sur la carte SD ("retirez la carte SD et copiez-la depuis un PC"),
//   incoherent avec la page Playlist (desc_gen_playlist) qui renvoie deja
//   vers l'utilitaire RecalboxDMD_tool sur PC pour le meme type de cas
//   (volume important). Alignee sur la meme formulation/le meme outil.
//
// v54 — 2026-08-10 — safe-modify — Retour de la generation de playlist a
//   une machine a etats dans loop() (playlistGenStep()), retire de sa tache
//   FreeRTOS dediee (playlistGenTask(), introduite v31/2026-07-29). Cause :
//   bissection sur materiel reel (voir memoire projet, plusieurs heures de
//   diagnostic) a identifie cette architecture (playlistGenTask() ET
//   sdAccessMutex, pris a CHAQUE frame GIF affichee meme hors generation)
//   comme le point de bascule d'un deadlock mqttTask/LWIP touchant le
//   fonctionnement NORMAL du DMD (MQTT + affichage GIF continu, pas
//   seulement pendant une generation) -- mecanisme exact non elucide malgre
//   investigation poussee (rien dans ce code ne s'executait pourtant
//   pendant les scenarios qui plantaient), mais la disparition du crash a
//   la revert de cette architecture est reproductible sur plusieurs tests
//   intensifs. Priorite utilisateur explicite : fiabilite MQTT/affichage
//   (coeur du projet) avant confort de generation de playlist (bonus).
//   Toute la logique metier (generation hybride cache+scan, marqueur FULL,
//   embarquement automatique dans le fichier maitre, garde-fous heap,
//   detection de perte d'ecriture) preservee a l'identique -- seul le
//   mecanisme d'execution change (etapes bornees a
//   PLGEN_MAX_FILES_PER_STEP=20 fichiers par appel de loop(), au lieu d'une
//   tache separee). playlistGenTask()/scanFoldersToPlaylistFile()/
//   PlaylistGenRequest retires, remplaces par playlistGenStep()/
//   PlGenScanState (nouvel etat persistant g_plGenScan). sdAccessMutex ET
//   plGenStatusMutex retires entierement (plus aucun acces concurrent
//   possible, tout tourne desormais dans loop()) -- voir aussi
//   RecalBox_DMD.ino (gifPlayFrameCompat()/openNextGif(), revenus a leur
//   forme d'origine sans mutex). Compromis assume : l'affichage GIF/le
//   serveur web peuvent etre legerement moins fluides pendant une
//   generation ACTIVE (action rare, declenchee manuellement) qu'avec la
//   tache dediee -- comportement acceptable et explicitement valide par
//   l'utilisateur. Pas encore teste sur materiel reel.
//
// v53 — 2026-08-07 — safe-modify — Fix bug signale par l'utilisateur suite
//   au test reel du v52 : l'overlay "Chargement en cours..." ne s'affichait
//   que sur la page Playlist, et meme la, juste avant la fin du chargement
//   au lieu de juste apres le clic sur l'onglet -- laissant plusieurs
//   secondes de blanc/vide faisant penser a un crash. Cause : ce sont 6
//   pages HTML separees avec navigation classique (<a href="/config/...">),
//   pas une SPA -- "premier element du <body>" ne s'affiche que quand le
//   navigateur commence a peindre le NOUVEAU document, ce qui depend du
//   temps de transfert reseau de cette page, jamais du moment du clic.
//   Fix : nouvelle fonction showPageLoadingOverlay() + onclick sur tous
//   les liens de navigation interne des 6 pages (menu + basic/network/
//   clock/media) -- affichage instantane sur la page SOURCE (deja
//   chargee), independant du reseau, avant que la navigation ne parte.
//   Le mecanisme existant (masquage via hidePageLoadingOverlay() en fin
//   de bootstrap sur la page de destination) reste inchange.
//   PAS ENCORE teste sur mobile reel.
//
// v52 — 2026-08-05 — safe-modify — Overlay "Chargement en cours..." sur les
//   6 pages (demande utilisateur : ~3s d'attente sur mobile avant
//   affichage, impression de plantage/envie de F5). <div
//   id="pageLoadingOverlay"> pose en tout premier enfant de <body>, avant
//   tout script -- visible des que le navigateur commence a peindre la
//   page, meme fond #1a1a2e que le body reel (pas de flash de couleur).
//   Masque via hidePageLoadingOverlay(), accrochee en .finally() sur la
//   chaine de bootstrap existante (fetch('/lang')...) de chacune des 6
//   pages, succes ET echec. Couvre "avant la premiere page" (deja present
//   dans le tout premier octet de <body>) et "entre chaque page" (chaque
//   page recharge son propre overlay). Compilation via compile.ps1 : OK.
//   JS revalide (node --check) sur les 6 pages. PAS ENCORE teste sur
//   mobile reel.
//
//
// v51 — 2026-08-05 — safe-modify — Fusion dev/tous-txt-filter -> master.
//   Voir plus bas pour le detail complet (chaine v51...v32 ci-dessous,
//   apportee par dev/tous-txt-filter) et l'entree "v31 (branche master,
//   2026-08-01)" plus bas pour le detail du travail propre a master
//   fusionne ici (nettoyage playlists apres suppression de dossier).
//
// v51 — 2026-08-05 — safe-modify — Volet web de la refonte premier
//   demarrage/AP/mode config (voir RecalBox_DMD.ino v51 pour le volet
//   firmware/ecran physique). Resume :
//   1. first_boot n'est plus efface par le simple affichage d'une page
//      (clearFirstBoot() retiree de triggerWebConfigModeSoft() et du
//      duplicata upload) -- ne passe a 0 que dans handleWebConfigSave() si
//      playlist ET IP Recalbox sont non vides au moment de la sauvegarde.
//   2. Modale d'accueil (checklist + aide detaillee par fonctionnalite) +
//      lien "Aide" permanent, dupliques sur les 5 pages (MENU/BASIC/
//      NETWORK/CLOCK/MEDIA), exposee via first_boot dans /lang. Gate
//      sessionStorage (dmd_help_seen) pour n'afficher qu'une fois par
//      onglet -- bug corrige : elle reapparaissait a chaque navigation.
//   3. Bouton MEDIA "Enreg. & Redemarrer" (relabelage, comportement AJAX
//      deja immediat inchange) -- manquait par rapport aux 3 autres pages.
//   4. checkEssentialFields() (WiFi/playlist/IP Recalbox) avant
//      doReboot()/dmdResume()/saveAndReboot() -- confirm() listant les
//      champs vides, jamais bloquant (annulable).
//   5. Bug corrige : language= disparaissait de config.ini a chaque
//      sauvegarde BASIC/NETWORK/CLOCK/MEDIA (handleWebConfigSave() ne la
//      reemettait jamais, contrairement a first_boot=) -- meme valeur RAM
//      (uiLanguage) desormais toujours reecrite.
//   6. Brouillon localStorage multi-pages (dmd_draft_basic/_network/_clock)
//      -- 1er essai (window.onbeforeunload sur _formDirty) EXPLICITEMENT
//      REJETE par l'utilisateur ("pas d'alerte bloquante, un vrai
//      correctif"). Remplace par une vraie persistance cote navigateur :
//      chaque champ modifie est ecrit dans localStorage, relu et applique
//      PAR-DESSUS les valeurs serveur au chargement de chaque page -- plus
//      aucun champ perdu en naviguant entre pages, sans le moindre
//      avertissement. La sauvegarde reelle (config.ini) continue de
//      n'avoir lieu que sur clic explicite Enregistrer/Enreg.&Redemarrer,
//      qui efface alors le brouillon.
//   Compilation via compile.ps1 : OK (64% flash, 28% RAM). JS revalide
//   (node --check) sur les 6 pages a chaque etape. Test materiel reel EN
//   COURS (2026-08-05) : messages d'alerte web + DMD + modale d'aide
//   confirmes OK ; reste (brouillon localStorage, alerte champs essentiels,
//   fix language=, indicateurs rouge/orange) PAS ENCORE teste.
//
// v50 — 2026-08-03 — safe-modify — setTimeout(3000) (v49) confirme SANS
//   EFFET par lecture du code source NetworkClient.cpp : write() envoie via
//   send(..., MSG_DONTWAIT), qui ignore purement SO_SNDTIMEO -- le vrai
//   blocage (10-25s, escalade mesuree 10021/18244/24894ms) vient d'une
//   boucle de retry codee en dur dans la bibliotheque (10 x select() 1s,
//   RESET a chaque octet transmis), non configurable depuis ce sketch.
//   sendGzipHtml() reecrit : envoi manuel par blocs de 1024 octets (en-tete
//   HTTP construit a la main + webServer->client().write() en boucle) au
//   lieu d'un seul appel send_P() sur toute la page -- un bloc qui echoue
//   COMPLETEMENT (write() renvoie moins que demande) est detecte des ce
//   premier bloc perdu, connexion coupee immediatement au lieu de laisser
//   la lib s'acharner sur le reste. Plafonne le pire cas a ~10s au lieu de
//   18-25s. Demande explicite utilisateur (piste "grossir les paquets pour
//   mobile") verifiee et infirmee au passage : send_P() envoie deja TOUTE
//   la page en un seul write(), aucune "taille de paquet" a agrandir de ce
//   cote -- c'est la segmentation TCP/MSS, hors de portee du sketch.
//   Compilation via compile.ps1 : OK. PAS ENCORE teste sur materiel reel.
//
// v49 — 2026-08-03 — safe-modify — Cause racine CONFIRMEE par
//   l'instrumentation v48 (test reel iOS) : send_P() bloque 10 a 25
//   SECONDES en escalade (10021ms -> 18244ms -> 24894ms) sur des envois de
//   quelques Ko, heap libre qui degringole par paliers pendant que maxalloc
//   reste fige -- signature d'une connexion abandonnee par le client (iOS
//   retente, le serveur mono-thread reste coince a ecrire sur l'ancienne
//   connexion). Fix : webServer->client().setTimeout(3000) avant send_P()
//   dans sendGzipHtml() -- aucun timeout d'ecriture n'etait pose sur ce
//   chemin (contrairement a l'upload). Compilation via compile.ps1 : OK.
//   PAS ENCORE teste sur materiel reel.
//
// v48 — 2026-08-03 — safe-modify — Test reel iOS Safari (setNoDelay v47 pas
//   suffisant) : nouvelle donnee cle -- meme les pages qui REUSSISSENT
//   mettent 10s+ a s'afficher (pas seulement celles qui echouent), motif
//   degressif (MENU/BASIC ok mais lents, puis tout echoue en boucle a partir
//   de NETWORK/CLOCK/MEDIA). Heap toujours sain sur les requetes mesurables
//   (maxalloc=8692). Piste non-firmware ajoutee (Private Relay iCloud+ /
//   permission "Reseau local" iOS, connue pour introduire des delais
//   massifs ou des echecs sur du trafic IP locale) -- a verifier cote
//   utilisateur. Instrumentation ajoutee dans sendGzipHtml() : chrono
//   dedie autour de send_P() (ecriture TCP bloquante) + log heap juste
//   avant, sur CHAQUE envoi de page (pas seulement le repli memoire faible
//   existant) -- objectif : distinguer un envoi reseau reellement lent
//   (send_P() long) d'un ralentissement situe ailleurs (acceptation de
//   connexion, cote client). Compilation via compile.ps1 : OK. PAS ENCORE
//   teste sur materiel reel.
//
// v47 — 2026-08-03 — safe-modify — Test reel iOS Safari (question
//   utilisateur) : page blanche a repetition, "Safari ne peut pas ouvrir la
//   page... connexion reseau perdue" -- meme sur MENU (page la plus legere,
//   6.7 Ko gzip), pas specifique a MEDIA. Log serie confirme la requete
//   atteignant bien le serveur (triggerWebConfigModeSoft() s'execute a
//   chaque tentative) et le garde heap de sendGzipHtml() (maxalloc<4096) ne
//   se declenchant pas -- la coupure n'est donc pas expliquee par ce
//   garde-fou existant. Hypothese testee : Nagle + mode economie d'energie
//   WiFi mobile (voir commentaire dans sendGzipHtml()). Fix applique :
//   webServer->client().setNoDelay(true) avant l'envoi de chaque page.
//   Compilation via compile.ps1 : OK. PAS ENCORE teste sur materiel reel --
//   necessite un vrai test iOS pour confirmer/infirmer cette hypothese.
//
// v46 — 2026-08-03 — safe-modify — Analyse .har + log serie reels (question
//   utilisateur : la generation de playlist simple genere des erreurs web
//   pendant le scan de gros dossiers hors cache -- le reboot cible
//   aiderait-il ?). Diagnostic : NON, pas de la fragmentation heap -- le
//   .har montre la quasi-totalite des requetes /generate-playlist-status
//   echouant a EXACTEMENT ~9000-9016ms (timeout client, pas une erreur
//   serveur) sur un dossier de 1400+ fichiers (Arcade), pendant que le log
//   serie confirme le scan progressant normalement en parallele (aucun heap
//   critique). Le commentaire existant affirmant que playlistGenTask()
//   (tache FreeRTOS dediee, 2026-07-28) avait elimine ce risque est donc
//   FAUX en pratique sur un tres gros dossier -- cause exacte non
//   identifiee (le code cede la main via vTaskDelay(1) et ne garde aucun
//   mutex longtemps, ca semble suffisant en lecture statique). Correctif
//   applique (option choisie par l'utilisateur -- rapide, faible risque) :
//   AbortController du polling /generate-playlist-status remonte de 9000ms
//   a 25000ms, meme marge que le polling d'upload. N'accelere pas le scan
//   (toujours limite par la degradation FAT32 deja documentee sur ce
//   projet), reduit seulement les faux "echecs" affiches pendant qu'il
//   tourne encore. Compilation via compile.ps1 : OK. PAS ENCORE teste sur
//   materiel reel.
//
// v45 — 2026-08-03 — safe-modify — Bug reel confirme (test materiel : "DMD
//   bloque, aucun affichage web/DMD/serial" apres un reboot cible declenche
//   par /prepare-upload) : le JS de uploadGif() faisait location.reload()
//   une fois le serveur revenu -- une navigation/rechargement de page
//   detruit les objets File du navigateur correspondant aux fichiers
//   selectionnes par l'utilisateur, abandonnant silencieusement l'upload en
//   cours sans aucune indication (d'ou "rien ne s'affiche" : la page MEDIA
//   fraichement rechargee est juste... vide de toute activite, en attente
//   d'un nouveau clic sur Uploader que rien ne suggerait de refaire).
//   Corrige : plus de reload, on attend juste (poll sur /lang, endpoint
//   leger qui ne re-arme pas webDmdPause()) que le serveur reponde de
//   nouveau puis on POURSUIT la meme fonction JS avec les memes fichiers
//   deja en memoire -- upload repris automatiquement, aucune perte de
//   selection, aucun reclic requis.
//   Precision demandee par l'utilisateur : masquer la liste de dossiers/
//   suppression pendant la copie (idee initiale evoquee) ne liberait AUCUNE
//   RAM cote ESP32 (uniquement cosmetique navigateur, cf. discussion) --
//   ABANDONNEE sur cette base, aucun changement d'affichage fait ici.
//   Compilation via compile.ps1 : OK. PAS ENCORE teste sur materiel reel.
//
// v44 — 2026-08-02 — safe-modify — Demande explicite utilisateur : le reboot
//   cible mode config (v43) ne doit se declencher qu'au clic sur "Uploader"
//   (page MEDIA), pas a l'ouverture de N'IMPORTE QUELLE page de config --
//   ouvrir MEDIA pour juste supprimer un dossier, ou BASIC/NETWORK/CLOCK
//   pour un reglage, ne justifie pas un reboot. Aucune preuve par ailleurs
//   que l'ecriture de playlists souffre du meme plafond heap que l'ecriture
//   GIF volumineuse de l'upload (confirme par l'utilisateur : /add-to-
//   playlists-batch, execute en fin de CHAQUE upload, n'a jamais echoue
//   dans les tests recents, y compris en fin de gros lot). `triggerWebConfigMode()`
//   (bool, avec reboot) et `sendRebootingPage()` (page HTML de patience)
//   supprimes -- remplaces par `triggerWebConfigModeSoft()` (jamais de
//   reboot, utilisee par TOUTES les pages + handleDmdOpen + UPLOAD_FILE_START)
//   et une nouvelle route `POST /prepare-upload` (`handleWebConfigPrepareUpload()`)
//   appelee par le JS de la page MEDIA juste avant le premier fichier d'un
//   upload (clic sur "Uploader") : reponse JSON `{"reboot":bool}` au lieu
//   d'une page HTML complete (cet appel part d'une page deja chargee, pas
//   d'une navigation) -- si true, le JS affiche un message d'attente et
//   attend (poll) le retour du serveur avant de recharger toute la page.
//   Compilation via compile.ps1 : OK. PAS ENCORE teste sur materiel reel.
//
// v43 — 2026-08-02 — safe-modify — Test reel du garde heap<6000 (v42) :
//   bloquait ~99% des uploads MEDIA des que la playlist avait tourne un
//   moment (maxalloc reste bloque a 4596, jamais de recuperation meme apres
//   le delai(10) de v91) -- ce n'est pas un creux transitoire mais un
//   plancher STABLE, deja documente en memoire projet : chaque SD.open()
//   d'un GIF alloue un buffer setvbuf(4096) jamais recycle proprement,
//   plafonnant durablement le heap. Ce plancher avait deja motive un reboot
//   cible mode config (commit "v88", 2026-07-27), retire ensuite (commit
//   "v93") sur la foi d'une comparaison qui portait en realite sur un autre
//   symptome (nombre de requetes HTTP par upload) -- la cause racine du
//   plafond heap n'a donc jamais ete corrigee. Decision utilisateur
//   (2026-08-02) : reintroduire ce reboot cible sur CE firmware, et traiter
//   la vraie correction de fond (fopen()/setvbuf() statique pour la lecture
//   GIF) separement sur une branche dev dediee. `triggerWebConfigMode()`
//   repasse en `bool` (`false` = reboot deja declenche, reponse deja
//   envoyee via la nouvelle `sendRebootingPage()` -- l'appelant doit
//   s'arreter sans repondre) ; les 6 points d'appel (handleDmdOpen + les 5
//   handlers de page) verifient desormais la valeur de retour. Le point
//   d'appel dans `UPLOAD_FILE_START` (v41) reste volontairement en pause
//   inline SANS passer par `triggerWebConfigMode()` -- un reboot depuis ce
//   callback enverrait sa reponse HTTP en plein milieu du corps multipart
//   entrant, cassant la requete en cours (meme classe de bug que le
//   `send()` premature deja corrige sur ce chemin). Cote .ino : restauration
//   a l'identique de `g_skipPlaylistForConfig`/`force_config_boot`,
//   `g_playlistStartedThisBoot`, et du bloc de boot dedie qui saute
//   entierement la playlist/l'ouverture de GIF quand le flag est pose.
//   `requestReboot` (variable + check dans loop()) etait reste orphelin
//   depuis le retrait de juillet -- reutilise tel quel. Compilation via
//   compile.ps1 : OK. PAS ENCORE teste sur materiel reel.
//
// v42 — 2026-08-02 — safe-modify — Test reel 151 fichiers (v41) : crash
//   DIFFERENT des precedents malgre le try/catch (v40) -- abort() dans
//   lock_init_generic() (newlib), appele depuis fopen()->__sfp() lors de
//   l'ouverture du fichier cible (SD.open() dans UPLOAD_FILE_START),
//   backtrace decodee via addr2line. Cet abort() est un appel direct (assert
//   interne newlib sur l'allocation du mutex de flux FILE*), PAS une
//   exception C++ -- le try/catch de handleWebConfig() ne peut structurel-
//   lement pas l'intercepter. Cause racine identifiee : le garde heap
//   critique (ESP.getMaxAllocHeap()<6000, avec retry-apres-delai(10ms), voir
//   v91 ancien historique) qui refusait proprement l'upload AVANT le
//   SD.open() a ete perdu lors de la refonte multi-fichiers (v34-v40) --
//   plus rien n'empechait d'atteindre SD.open() avec un heap deja au plus
//   bas. Reintroduit a l'identique en tete de UPLOAD_FILE_START, avant toute
//   operation SD (mkdir/exists/open), pour retablir le refus propre a la
//   place du crash. Compilation via compile.ps1 : OK. PAS ENCORE teste sur
//   materiel reel.
//
// v41 — 2026-08-02 — safe-modify — Retour utilisateur : nettement plus
//   d'echecs d'upload qu'avant cette session (151 fichiers sans aucun
//   echec auparavant). Deux corrections : (1) AbortController remonte de
//   12s a 25s -- 12s coupait prematurement des transferts LENTS MAIS QUI
//   AURAIENT REUSSI (jusqu'a ~11s observes sous heap tendu, tres proche de
//   l'ancienne limite), plus court que le timeout serveur lui-meme (15s) ;
//   25s laisse une marge confortable au-dessus des deux. (2)
//   HTTP_UPLOAD_BUFLEN RETIRE completement (retour au defaut bibliotheque,
//   1436) -- sa reduction ralentissait les transferts (plus d'appels
//   SD.write() par fichier) sans benefice net demontre, et le try/catch de
//   handleWebConfig() (v40) rend cette customisation inutile : le crash
//   est desormais sans consequence quelle que soit la taille du buffer.
//   Ajout d'une passe de re-tentative finale (2026-08-02, retour test reel
//   sur un lot de 34 fichiers -- 13 echecs en fin de lot) : apres le lot
//   principal, les fichiers en echec beneficient d'une seconde chance
//   (pause 1.5s puis jusqu'a 3 nouvelles tentatives chacun) une fois le
//   reste du lot termine, le tas ayant eu le temps de se stabiliser un
//   peu. Compilation via compile.ps1 : OK (0 erreur, 63% flash, 28% RAM).
//   PAS ENCORE teste sur materiel reel.
//
// v40 — 2026-08-02 — safe-modify — Retour test reel : descendre
//   HTTP_UPLOAD_BUFLEN a 256 n'ameliore pas clairement les choses (effet
//   contraire possible non anticipe -- bien plus d'appels SD.write() par
//   gros fichier, potentiellement plus de fragmentation cumulee cote
//   bibliotheque SD/FatFs) et ralentit nettement les transferts -- remis a
//   512 (meilleur compromis observe). Nouvelle ligne de defense
//   PRINCIPALE : handleWebConfig() enveloppe desormais
//   webServer->handleClient() dans un try/catch -- les exceptions C++ sont
//   bien compilees dans ce build (confirme : __cxa_throw present dans
//   toutes les traces de crash decodees, jamais genere avec
//   -fno-exceptions), donc l'exception std::bad_alloc levee par
//   WebServer::_parseForm() (operator new() de HTTPUpload echoue sous heap
//   fragmente) devrait desormais etre rattrapee AVANT std::terminate()/
//   abort() -- convertit un crash+reboot complet en simple echec de LA
//   requete en cours, loop() continue normalement. Risque assume, non
//   verifie : la bibliotheque n'est pas concue pour etre interrompue par
//   une exception en cours de route, son etat interne pourrait rester
//   incoherent pour l'appel suivant -- a tester en priorite. Egalement :
//   handleWebConfigUploadFile() reengage desormais le mode config
//   (triggerWebConfigMode()) des le premier octet d'un upload si pas deja
//   actif (g_sdOpInProgress) -- couvre le cas ou le navigateur relance
//   l'upload tout seul apres un crash+reboot SANS recharger de page
//   d'abord, qui laissait sinon MQTT/lecture GIF actifs pendant l'upload.
//   Compilation via compile.ps1 : OK (0 erreur, 63% flash, 28% RAM). PAS
//   ENCORE teste sur materiel reel.
//
// v39 — 2026-08-02 — safe-modify — HTTP_UPLOAD_BUFLEN descendu de 512 a 256
//   (retour test reel : 512 reduisait la frequence du crash sans l'eliminer
//   -- 0 crash sur un run de 15 fichiers, 2 crashs sur le suivant). Ajout
//   AbortController (12s) sur le fetch d'upload JS -- detection d'echec
//   reseau plus rapide que le timeout TCP systeme (15-70s+ mesures dans le
//   .har navigateur), relance une tentative plus tot. Compilation via
//   compile.ps1 : OK (0 erreur, 63% flash, 28% RAM). PAS ENCORE reteste sur
//   materiel reel.
//
// v38 — 2026-08-02 — safe-modify — Retour a l'upload fichier par fichier
//   (abandon du regroupement par paquets de v36, confirme en test reel ne
//   pas reduire la frequence du crash -- celui-ci se produit par fichier
//   traite dans le corps multipart, pas par connexion) -- simplification
//   demandee par l'utilisateur pour isoler proprement l'effet du seul
//   correctif HTTP_UPLOAD_BUFLEN=512 (v37). Ajout d'un log diagnostique
//   temporaire au demarrage (sizeof(HTTPUpload)/HTTP_UPLOAD_BUFLEN) pour
//   confirmer que la redefinition est bien prise en compte par la
//   bibliotheque. Compilation via compile.ps1 : OK (0 erreur, 63% flash,
//   28% RAM). PAS ENCORE teste sur materiel reel.
//
// v37 — 2026-08-02 — safe-modify — Cause racine reelle du crash upload
//   trouvee (le regroupement par lot de v36 ne la corrigeait pas, confirme
//   en test reel -- 2 crashs sur 15 fichiers, frequence inchangee) : lu le
//   source de la bibliotheque WebServer (Parsing.cpp ligne ~496),
//   _currentUpload.reset(new HTTPUpload()) alloue une structure qui
//   EMBARQUE un buffer uint8_t[HTTP_UPLOAD_BUFLEN] -- 1436 octets par
//   defaut, EN UN SEUL BLOC CONTIGU, a CHAQUE fichier rencontre dans le
//   corps multipart (independant du nombre de connexions). #define
//   HTTP_UPLOAD_BUFLEN 512 AVANT le premier #include <WebServer.h> du
//   projet (personnalisation legitime prevue par la bibliotheque via son
//   garde #ifndef, pas un patch de son code source) -- reduit d'environ
//   2.8x la taille de l'allocation critique. Compilation via compile.ps1 :
//   OK (0 erreur, 63% flash, 28% RAM -- inchange, HTTPUpload est allouee
//   dynamiquement, pas globale). PAS ENCORE teste sur materiel reel.
//
// v36 — 2026-08-02 — safe-modify — Fiabilisation de l'upload MEDIA (hors
//   plan cache_master_gifs, suite a analyse .har navigateur pendant la
//   session de test) : cause racine identifiee -- WebServer force
//   "Connection: close" sur CHAQUE reponse (WebServer.cpp de la
//   bibliotheque, non modifiable), donc chaque requete HTTP = une nouvelle
//   poignee de main TCP, individuellement exposee a une perte de paquet
//   SYN/ACK WiFi (net::ERR_CONNECTION_RESET/ABORTED confirmes dans le .har,
//   15-70s de blocage sur l'etablissement de connexion, jamais un
//   ralentissement de traitement serveur). handleWebConfigUploadFile()
//   generalisee pour accepter PLUSIEURS fichiers dans une seule requete
//   multipart (uploadCurName/uploadBatchResults/uploadBatchOkCount,
//   reponse JSON {ok,files:[{name,ok,err}]} au lieu d'un texte simple) ;
//   uploadGif() (JS) regroupe desormais les fichiers par paquets de 4 --
//   moins de poignees de main TCP necessaires pour un meme lot, sans
//   requete unique demesuree (limite la pression heap). Repli automatique
//   sur upload fichier-par-fichier (methode individuelle deja fiable) si un
//   paquet echoue au niveau reseau apres 3 tentatives -- reuploader un
//   fichier deja reussi est sans consequence (idempotent). Compilation via
//   compile.ps1 : OK (0 erreur, 63% flash, 28% RAM). PAS ENCORE teste sur
//   materiel reel.
//
// v35 — 2026-08-02 — safe-modify — Retours test reel sur Partie A :
//   (1) le redemarrage apres suppression de dossier(s) lie(s) a des
//   playlists n'est plus automatique -- popup confirm() oui/non
//   (msg_confirm_reboot_playlists, remplace msg_folders_deleted_reboot)
//   laisse l'utilisateur choisir le moment ; bloquant par nature, empeche
//   aussi toute autre action pendant que la decision est en attente.
//   (2) Cache sessionStorage partage entre les pages Affichage et MEDIA
//   (cle 'dmd_gifdirs_cache', readDirsCache()/writeDirsCache()) pour la
//   liste des dossiers /gifs -- demande utilisateur : le va-et-vient
//   frequent entre les deux pages redemandait /lsgifdirs a chaque fois,
//   avec le risque d'echec reseau deja documente cette session. Affichage
//   immediat depuis le cache si present, rafraichissement en arriere-plan
//   qui remet le cache a jour ensuite (jamais bloquant sur le reseau).
//   Compilation via compile.ps1 : OK (0 erreur, 63% flash, 28% RAM). PAS
//   ENCORE reteste sur materiel reel.
//
// v34 — 2026-08-02 — safe-modify — Portage de la Partie A du plan
//   "cache_master_gifs" (jusque-la seulement sur master) dans ce worktree
//   dev/tous-txt-filter, pour permettre de tester A+B+C ensemble sur le
//   meme firmware pendant la session de test materiel en cours : nouvelle
//   fonction stripDeletedFoldersFromPlaylist() (reutilise le
//   writeBufChecked() deja present ici pour Partie B) branchee dans
//   handleWebConfigDeleteFolders() -- chaque suppression de dossier retire
//   desormais les lignes mortes des playlists concernees (cache_master_gifs.dat
//   exclu de ce nettoyage, jamais lu playlist par playlist a la lecture DMD)
//   et supprime leurs compagnons .cache/.sig/.idx. Cote JS (page MEDIA,
//   deleteSelected()) : message explicite puis redemarrage automatique
//   (doReboot(true)) si des playlists ont ete mises a jour. Nouvelles cles
//   i18n FR/EN/ES : msg_folders_deleted_reboot. Compilation via
//   compile.ps1 : OK (0 erreur, 63% flash, 28% RAM). PAS ENCORE teste sur
//   materiel reel (portage identique au code deja teste sur master, mais
//   jamais verifie sur CE worktree precis).
//
// v33 — 2026-08-02 — safe-modify — Retrait du compte de fichiers par
//   dossier (page Affichage), a titre de test suite a un crash reel
//   out-of-memory (abort() dans WebServer::_parseForm(), heap epuise
//   pendant un upload) observe en session de test materiel -- tentative
//   d'isoler si le scan de TOUS_MASTER_PATH dans handleWebConfigListGifDirs()
//   (+ le tableau static String dirNames[128]) et le nouvel endpoint
//   /lsgifdircount contribuaient a la pression heap ambiante. Retour a la
//   version simple de /lsgifdirs (liste de noms uniquement) ;
//   handleWebConfigGifCountFolder()/route /lsgifdircount retires ;
//   loadGenDirs() (JS) revient a un affichage sans compte, tri alphabetique
//   CONSERVE (pur JS, aucun cout heap firmware). Reste du plan (Partie
//   B hybride/marqueur FULL, Partie C etiquette SD) inchange. Compilation
//   via compile.ps1 : OK (0 erreur, 63% flash, 28% RAM -- variables
//   globales legerement reduites, 94444 vs 96532 octets, coherent avec le
//   retrait du tableau static). PAS ENCORE reteste sur materiel reel.
//
// v32 — 2026-08-01 — safe-modify — Partie B du plan "cache_master_gifs"
//   (simplification radicale, apres une longue serie de bugs reels trouves
//   en test materiel sur tousSyncTask()) : RETRAIT COMPLET de
//   tousSyncTask()/resync incrementale (struct ChangedFolderInfo,
//   fnv1aString(), defines TOUS_SYNC_MAX_*, handleWebConfigResyncTous(),
//   route /resync-tous, bouton "Resynchroniser l'index GIFs" + i18n
//   FR/EN/ES associes, champs isResync/foldersChanged/linesAdded/
//   linesRemoved de PlaylistGenStatus) -- elimine du meme coup la limite
//   des 1024 fichiers/dossier (n'existait que dans le code retire).
//   REMPLACE par une generation de playlist HYBRIDE :
//   handleWebConfigGeneratePlaylist() verifie desormais PAR DOSSIER (pas
//   globalement) la presence dans cache_master_gifs.dat (corrige au passage
//   un bug ou cocher un dossier neuf a cote de dossiers en cache produisait
//   une playlist silencieusement incomplete), filtre la portion deja en
//   cache (filterMasterIntoFile(), quasi instantane) et ne scanne que les
//   dossiers neufs (scanFoldersToPlaylistFile(), inchangee) -- qui sont
//   ensuite EMBARQUES AUTOMATIQUEMENT dans le fichier maitre
//   (appendMatchingLines(), plus besoin de rescanner /gifs/). Marqueur
//   "# FULL:dossier1,dossier2" ecrit en tete de chaque playlist generee par
//   le DMD (toujours des dossiers entiers) : handleWebConfigAddToPlaylists
//   Batch() le lit desormais pour decider si un nouveau fichier uploade
//   doit y etre ajoute (plus precis que l'ancien fileContainsNeedle() seul,
//   qui aurait pu polluer une playlist hybride cree cote PC -- retrocompat
//   totale pour les playlists sans marqueur). cache_master_gifs.dat est
//   desormais une cible d'ajout INCONDITIONNELLE lors d'un upload (avant :
//   seulement s'il referencait deja le dossier). /lsgifdirs renvoie
//   {name,count} (compte depuis le cache, "?" si dossier jamais vu) +
//   nouvel endpoint /lsgifdircount?dir= (compte exact d'UN SEUL dossier, a
//   la demande -- jamais /lsgiffiles, retiree v92, jamais reintroduite) ;
//   page Affichage : tri alphabetique + affichage/rafraichissement du
//   compte a la coche. Compilation via compile.ps1 : OK (0 erreur, 63%
//   flash, 29% RAM). PAS ENCORE teste sur materiel reel -- chantier volumineux,
//   tester en priorite : generation cache-seul, generation hybride
//   (cache+scan), premiere generation jamais lancee (bootstrap), upload
//   vers dossier neuf, playlist hybride creee cote PC (marqueur # FULL:
//   absent cote outil PC pour l'instant, session separee a prevoir).
//
// v31 — 2026-07-29 — safe-modify — BRANCHE DEV (dev/freertos-playlist-scan) :
//   playlistGenStep() (machine a etats appelee depuis loop()) remplacee par
//   playlistGenTask(), tache FreeRTOS dediee (cf. RecalBox_DMD.ino v37) --
//   un scan de dossier lent (Arcade/Consoles/Halloween/Vertical_DMD, confirme
//   plusieurs secondes/fichier par moments) ne bloque plus la page web ni le
//   bouton Arreter. Tout acces SD encadre par sdAccessMutex, non-bloquant
//   cote loop()/lecture GIF, bloquant cote tache. Bugs materiels reels
//   trouves et corriges pendant cette session : creation de tache jamais
//   verifiee (echec silencieux si heap insuffisant), pile 8192 trop grande
//   ramenee a 4096, un acces SD (forceDeleteFile sur arret demande) hors
//   mutex -- seul crash reel observe, corrige. Ajout d'un garde-fou heap
//   critique (ESP.getMaxAllocHeap() < 4096 -> arret propre au lieu d'un
//   abort()) suite a un second crash identique en scan normal (fragmentation
//   heap sur un tres long scan), avec message distinct cote utilisateur
//   ("memoire insuffisante" vs "annulee"). Bouton Arreter (JS) rendu robuste
//   (retry 3x) apres un cas reel de requete perdue laissant le bouton
//   desactive sans effet. Cache par dossier avec peremption par mtime
//   ESSAYE puis ABANDONNE le meme jour : 4 bugs reels trouves d'affilee
//   (descripteurs simultanes -> abort() fopen()/lock_init_generic(), dossier
//   modifie pendant son enumeration -> 0 fichier trouve, flush incrementaux
//   perdant des fichiers, comptages erratifs persistant meme apres passage
//   en RAM-only) -- le dernier test reel a confirme que le probleme venait
//   de ce code de cache lui-meme (pas de la creation/destruction repetee de
//   tache, hypothese testee et infirmee via une tache persistante puis
//   revertee). Retire entierement : playlistGenTask() revenue a un scan
//   direct simple, sans aucun cache par dossier. A remplacer eventuellement
//   par une approche filtrage-de-texte sur un TOUS.txt tenu a jour (evite
//   toute re-enumeration de /gifs/<dossier>), pas encore concue en detail.
//
// v31 (branche master, fusionnee 2026-08-05) — 2026-08-01 — safe-modify —
//   Partie A du plan "cache_master_gifs" (nettoyage des playlists apres
//   suppression de dossier, plan valide plusieurs sessions plus tot, jamais
//   implemente jusqu'ici) : nouvelle fonction
//   stripDeletedFoldersFromPlaylist() (+ portage de writeBufChecked(),
//   retries sur ecriture SD partielle) branchee dans
//   handleWebConfigDeleteFolders() -- chaque suppression de dossier
//   reellement effectuee retire desormais les lignes mortes de TOUTES les
//   playlists qui le referencaient, supprime leurs compagnons
//   .cache/.sig/.idx, et la reponse HTTP l'indique. Cote JS (page MEDIA,
//   deleteSelected()) : si la reponse signale des playlists mises a jour,
//   affiche un message explicite puis enchaine automatiquement sur un
//   redemarrage (doReboot(true), skip confirm) -- necessaire car la session
//   de lecture en cours a deja son cache playlist charge en RAM et n'est
//   jamais corrigee a chaud (limitation assumee). Nouvelles cles i18n
//   FR/EN/ES : msg_folders_deleted_reboot. Compilation via compile.ps1 :
//   OK (0 erreur, 62% flash, 28% RAM). PAS ENCORE teste sur materiel reel
//   au moment de cette entree -- voir plus haut (v51) pour l'etat de test
//   materiel le plus recent.
//
// v30 — 2026-07-23 — safe-modify — Bug confirme (retour utilisateur :
//   "recalbox_ip disparu du config.ini") : handleWebConfigSaveAP() faisait
//   encore SD.remove("/config.ini") puis ne reecrivait que 6 cles WiFi --
//   EXACTEMENT le meme bug deja corrige le 2026-07-21 (voir memoire
//   projet), reintroduit par la refonte multi-pages qui repartait d'un
//   instantane anterieur a ce fix. Chaque passage par la page AP (premier
//   boot ou mode secours WiFi) effacait donc recalbox_ip/playlist/
//   brightness/clock_*/language -- expliquant que les scripts Recalbox
//   (MQTT, installes et fonctionnels cote firmware/GitHub) semblaient ne
//   "rien faire" : le DMD n'avait plus l'IP pour se connecter au broker
//   MQTT de la Recalbox. Fix : re-applique le patch cle-par-cle
//   (writeConfigFlag()) au lieu du remove+rewrite complet -- preserve
//   desormais toutes les autres cles. Compilation verifiee OK (62%
//   flash). PAS ENCORE reteste sur materiel reel.
//
// v29 — 2026-07-23 — safe-modify — Parite fonctionnelle page fractionnee
//   vs ancienne page unique (retour test reel utilisateur), sur les 4
//   pages BASIC/NETWORK/CLOCK/MEDIA (backend deja intact, tous les
//   handlers /save /lsgifdirs /generate-playlist /delete-playlist /upload
//   etc. existaient toujours -- uniquement le FRONTEND avait regresse) :
//   (1) Bug SSID non recupere du config.ini corrige : scanWiFi() faisait
//   sel.innerHTML='' puis reconstruisait la liste depuis /scan-wifi SANS
//   jamais re-selectionner le SSID sauvegarde (charge juste avant par
//   loadConfig() puis efface par le scan) -- nouvelle variable savedSsid
//   memorisee avant le scan, re-selectionnee dans la liste scannee (ou
//   ajoutee en option separee si absente du scan).
//   (2) Barre de navigation permanente (topnav, 4 liens) ajoutee en haut
//   des 4 pages -- demande utilisateur, remplace le simple lien "Retour
//   au menu".
//   (3) Actions de bas de page manquantes restaurees sur les 4 pages :
//   Enregistrer / Enregistrer & Redemarrer / Redemarrer (/reboot) /
//   Reprendre DMD (/dmd-resume) -- absentes de la refonte, seul un simple
//   bouton "Enregistrer" existait.
//   (4) CLOCK : clock_theme et clock_tz etaient des <input> texte brut
//   (l'utilisateur devait connaitre les numeros de theme/codes POSIX) --
//   remplaces par les <select> complets de l'ancienne page (10 themes
//   nommes, liste pays/UTC).
//   (5) BASIC : ajout suppression de playlist (existait dans l'ancienne
//   page, absente de la refonte). MEDIA : ajout boutons "Tout/Rien
//   selectionner" pour les dossiers de la playlist generee.
//   (6) Esthetique alignee sur l'ancienne page (sections cartes, h2 avec
//   bordure, boutons colores par fonction) au lieu du style plat minimal
//   de la refonte -- retour utilisateur "esthetiquement moins beau".
//   Tailles apres regeneration gzip : BASIC 2345, NETWORK 2436, CLOCK
//   2581, MEDIA 2567 octets (AP inchangee, 3102) -- toutes tres en-dessous
//   du seuil ~12.5 Ko a risque (voir v28). Compilation verifiee OK (62%
//   flash, +4 Ko negligeable). PAS ENCORE teste sur materiel reel.
//
// v28 — 2026-07-23 — safe-modify — Reintegration multilingue (page AP
//   uniquement, decision utilisateur) suite au constat v27 : le passage a
//   l'architecture multi-pages (session anterieure) avait ete fait a
//   partir d'une base predatant TOUT travail i18n (meme l'ancien systeme
//   navigateur-only), pas seulement mon integration backend -- les 6
//   nouvelles pages etaient 100% francais en dur, y compris WEB_CONFIG_AP_HTML.
//   Reconstruit entierement sur cette page (dict AP_I18N fr/en/es inline,
//   data-i18n/data-i18n-placeholder, tr()/applyLang()/setLang(),
//   selecteur #langSelect) -- PAS sur les 5 autres pages (MENU/BASIC/
//   NETWORK/CLOCK/MEDIA), volontairement laissees en francais pour
//   l'instant (portee reduite, decision utilisateur : ce chantier sur les
//   6 pages aurait ete disproportionne). Priorite de langue : localStorage
//   > config.ini (nouvelle route GET /lang) > navigator.language > 'fr'.
//   setLang() persiste immediatement via POST /save-language (nouvelle
//   route, valide fr/en/es, writeConfigFlag("language", lang) + met a jour
//   uiLanguage en RAM). Nouveau extern String uiLanguage (variable definie
//   dans RecalBox_DMD.ino, forward-declaree ici comme les autres globals
//   partages). Page AP : 4969->8712 octets HTML, gzip 1995->3102 octets --
//   reste tres en-dessous du seuil ~12.5KB souponne d'etre a l'origine des
//   coupures reseau ayant motive le fractionnement (voir note v27).
//   Compilation verifiee OK (62% flash, +2KB negligeable).
//
// v27 — 2026-07-23 — safe-modify — Fix erreur de compilation reelle :
//   triggerWebConfigMode(const String&) est appelee par handleDmdOpen()
//   avant sa definition (celle-ci n'apparait que plus bas, juste avant
//   handleWebConfigRoot() qui l'utilise aussi) -- "not declared in this
//   scope". Fix : forward declaration ajoutee avant handleDmdPause()/
//   handleDmdOpen(). NOTE : le passage a l'architecture multi-pages
//   (WEB_CONFIG_MENU/BASIC/NETWORK/CLOCK/MEDIA_HTML, routes /config/*) est
//   deja present dans ce fichier au moment de ce fix mais n'a jamais ete
//   documente dans ce changelog (toujours v26) -- vraisemblablement une
//   session anterieure. Voir memoire projet pour la remise en etat en
//   cours (travail multilingue backend -- uiLanguage/route /lang/
//   /save-language -- absent de cette architecture, a reintegrer).
//
// v26 — 2026-07-14 — Integration horloge: 10eme theme "Level 1-1" dans le dropdown (+ i18n
//   FR/EN/ES). Section couleur Neon refaite: un seul champ couleur "clock_neon_color" + case
//   "Personnalisee" (clock_neon_color_enabled) remplacent les 2 selecteurs clock_neon_color1/2 -
//   cle config.ini CLOCK_COLOR remplace CLOCK_NEON_COLOR1/CLOCK_NEON_COLOR2.
// v25 — 2026-07-13 — Fuseau horaire: select pays/UTC-5..+5 au lieu du champ texte POSIX
//   (valeur = code POSIX injecte directement, aucun changement backend). Nouvelle case
//   "Demarrage silencieux" (section Affichage) <-> variable showInfo (inversee: cochee = info=0).
// v24 — 2026-07-02 — lsgifdirs retourne name+count (rapide, pas de string building). Tooltip liste fichiers chargé au survol via /lsgiffiles?dir=
// v20 — 2026-07-02 — showMsg push sur DMD (couleur succes/échec), msg_welcome "WEB DMD CONFIG"+IP, défilement DMD
// v19 — 2026-07-02 — Fix: deleteFolderRecursive chemin relatif (f.name() sans path), forceDeleteFile/rmdir avec fullPath
// v18 — 2026-07-02 — Page web ouverte = DMD en mode attente avec msg permanent, plus de resume auto, shutdown clock
// v17 — 2026-07-02 — SUPPRIME /gifcount + async count (causait freeze SD SPI au refresh page), test msg chargement supprime
// v16 — 2026-07-02 — Fix: delay(1) dans toutes les boucles SD longues — WDT timeout bloquait le resume DMD
// v15 — 2026-07-02 — Fix: refreshPlaylistSelect error visible, delay(1) dans lsplaylists/lsgifdirs/gifcount, async gifcount
// v14 — 2026-07-02 — Fix: lsgifdirs revert noms simples (WDT), /gifcount asynchrone, bouton reboot + i18n
// v13 — 2026-07-02 — Fix: msg flottant (position:fixed), uploadFile reset + uploadSuccess flag, add-to-playlists await, rename trick pour RO FAT32, chemin sous-dossier GIF fixe, delays DMD, rmdir rename fallback
// v12 — 2026-07-02 — Fix: mkdir workaround (RO), forceDeleteFile, msg DMD persistant MODE_BLACK, msg web scrollIntoView, compteur GIFs + tooltip, test msg chargement
// v11 — 2026-07-02 — Fix: ${name}->${0}, nettoyage filename, logs, rmdir fallback, showMsg dans dmdPause
// v10 — 2026-07-02 — Pause DMD pdt operations SD (upload/delete/gen), resume auto
// v9 — 2026-07-02 — Multi-upload, deletion dossiers, dropdown upload, regen playlists auto
// v8 — 2026-07-02 — i18n FR/EN/ES, auto-detect langue navigateur
// v7 — 2026-07-02 — Tooltips sur tous les champs
// ============================================

#ifndef WEB_CONFIG_H
#define WEB_CONFIG_H

// Fiabilisation upload (2026-08-02) -- HTTP_UPLOAD_BUFLEN (WebServer.h,
// taille du buffer interne alloue en un seul bloc a chaque fichier par
// WebServer::_parseForm(), cause du crash out-of-memory documente ici
// pendant cette session -- voir memoire projet) a ete redefini a 512 puis
// 256 pour tenter de reduire la frequence du crash. RETIRE (retour test
// reel, retour utilisateur : nettement plus d'echecs qu'avant cette
// session sur de gros lots -- 151 fichiers sans aucun echec auparavant) --
// un buffer plus petit multiplie le nombre d'appels UPLOAD_FILE_WRITE
// (donc de SD.write()) par fichier (~1500 vs ~270 pour 390 Ko a 256 vs
// 1436 octets), ralentissant nettement les transferts sans benefice net
// demontre. Le vrai filet de securite est desormais le try/catch dans
// handleWebConfig() (voir plus bas) : rend cette customisation inutile,
// le crash est maintenant sans consequence (requete en echec, pas de
// reboot) quelle que soit la taille du buffer -- autant garder le defaut
// de la bibliotheque (1436) pour la vitesse.

#include <WiFi.h>
#include <WebServer.h>
#include <dirent.h>   // v343 : opendir/readdir (vfsListNames)
#include <vector>
#include <mbedtls/sha256.h>   // v406 : webPackOk(true)
extern int g_bootAnimTry;   // v433/v425 : defini dans le .ino ; la remise a zero du compteur sert aux enregistrements Wi-Fi plus haut dans ce fichier
#include "web_config_html_gz.h"
#include "fw_channel.h"   // v428 : FW_CHANNEL (stable | alpha), verrouille a la compilation
// NETMEM (build de diagnostic sur base 4.28, branche dev/fw-netmem-428, NON publiable) : lecture des connexions TCP de lwIP et de la memoire interne / DMA
#include "lwip/tcpip.h"
#include "lwip/priv/tcp_priv.h"
#include "lwip/udp.h"
#include "lwip/sockets.h"
#include "esp_heap_caps.h"
void netStep(const char *tag);   // RecalBox_DMD.ino (NETSTEP, build de diagnostic 04/12)

extern int    screenBrightness;
extern void   requestClockPreview(const String &arg); // v72, RecalBox_DMD.ino
extern bool   wifiEnabled;
extern String wifiSSID;
extern String wifiPassword;
extern bool   wifiStaticEnabled;
extern String wifiStaticIP;
extern String wifiGateway;
extern String wifiSubnet;
extern String wifiDNS1;
extern String wifiDNS2;
extern bool   bluetoothEnabled;
extern String bluetoothName;
extern bool   showInfo;
// v110 -- reglages hi-score/info/description/RA (voir declaration/changelog
// complet dans RecalBox_DMD.ino, pres de showInfo).
extern bool   featHiscoreIngame;
extern bool   featGameGifs;        // v421 : GIFs du jeu intercales pendant la partie
extern bool   featGameGifsMixed;   // v426 : mode mixte (dossier /gifs_jeux + repli auto)
extern int    gameGifCount;
extern bool   featDemoGifs;        // v421 : GIFs du jeu pendant la veille « demo de jeux »
extern bool   anonStats;           // v441 : recensement anonyme des DMD (config.ini anon_stats)
extern bool   featHiscoreBrowse;
extern bool   featInfoIngame;
extern bool   featInfoBrowse;
extern bool   featDescriptionIngame;
extern bool   featDescriptionBrowse;
extern bool   featRaIngame;
extern bool   featRaBrowse;
extern bool   featVpinballDmd; // v211, RecalBox_DMD.ino -- integration vpinball/libdmdutil
extern bool   recalboxNativeMode; // v233, RecalBox_DMD.ino -- mode Recalbox natif
extern bool   featRaWindow;       // v72, RecalBox_DMD.ino -- fenetre RA (prototype)
extern uint32_t g_esDmdIp;  // client ZeDMD vu sur /handshake
extern bool esDmdSeen();
extern int    featRepeatCycles;
extern int    featRepeatBrowseCycles; // v111, RecalBox_DMD.ino
extern int    featDwellSeconds;       // v111, RecalBox_DMD.ino
extern bool   featDemoFollow;         // v215, RecalBox_DMD.ino
extern bool   featClipFollow;         // v215, RecalBox_DMD.ino
extern bool   featThemeFollow;        // v234, RecalBox_DMD.ino
extern bool   featLangPriority;       // v247, RecalBox_DMD.ino
extern void   themeApplyWanted();     // v234, RecalBox_DMD.ino (applique le theme voulu selon featThemeFollow)
extern String g_themeWanted, g_themeLangWanted, g_themeRegionWanted;   // v239, RecalBox_DMD.ino (derniers theme / langue / region recus, memorises dans config.ini)
extern int    g_reelsMode;            // v398, RecalBox_DMD.ino (logos reels : 0 off / 1 tous / 2 coches)
extern bool   g_reelsAutoNew;         // v398
extern String g_reelsChecked, g_reelsSeen;   // v398 (listes ",a,b,")
static String reelsSanitizeList(const String &raw);   // v398, definie plus bas (avant handleDmdLeave)
extern void   broadcastFeatureStatus(); // v110, RecalBox_DMD.ino
extern String playlistName;
extern bool   playlistRandom;
extern String recalboxIP;
extern String g_bootReason;
static void sendJsonBounded(const String &json);   // v334
extern volatile int g_btnLevel; extern volatile unsigned long g_btnLowMs; extern volatile bool g_btnArmed;
void rbRestart(const char *tag);
bool cfgCommitTmp();
extern String recalboxIPs[4];
extern uint8_t recalboxIPCount;
extern uint8_t recalboxTarget;
String rbListCsv();
void rbApplyFromWeb(const String &csv, int target);
extern String mqttEventTopic;
extern bool   clockEnabled;
extern int    clockTheme;
extern int    clockThemeMask;   // v80
extern int    clockNeonStyle;   // v404 : 0 Neon, 1 Matrix, 2 Fire, 3 Rainbow
// v82 -- bouton physique (definis dans RecalBox_DMD.ino, voir pollPhysicalButton())
#define BTN_ACT_MAX 12
extern bool   btnEnabled;
// v85 -- decor : identifiants 0 = horloge, 1.. = widgets ; mode 0 off / 1 a la place de l'horloge / 2 en plus (RecalBox_DMD.ino, runDecoSequence())
#define DECO_MAX 12
#define DECO_ITEM_COUNT 12   // v405 : + widget Scores en direct (id 11)
#define DECO_EV_COUNT 10    // v92 -- evenements du compte a rebours (5 jusqu'en v352 ; 10 depuis v353)
extern uint8_t decoMode[DECO_MAX];
extern uint8_t decoDur[DECO_MAX];
#define DECO_WIN_SLOTS 3   // v122 -- plages par widget (meme valeur que dans RecalBox_DMD.ino)
extern uint32_t decoWin[DECO_MAX][DECO_WIN_SLOTS];   // v119 -- periodes d'activation (0 = toujours), voir decoWinParse() dans RecalBox_DMD.ino ; v122 : 3 plages par widget
uint32_t decoWinParse(const char *p);
void decoWinFormat(uint32_t w, char *out, size_t n);
void decoWinFormatList(int id, char *out, size_t n);   // v122
extern String playlistLast;   // v352
extern bool decoWidgetsOnly;   // v107 -- fond : false = playlist de GIFs, true = widgets seuls (sans playlist)
extern uint8_t decoMainOrder, decoAddMode, decoAddCount, decoTrigMode;   // v86/v87
extern float decoLat, decoLon;     // v91 -- position de l'ephemeride (page /config/place)
extern String decoPlace;
extern int32_t decoAmbCol[9][2];   // v107/v311 -- couleurs d'ambiance par style (-1 = auto)
extern int32_t clockAnimCol[5];    // v103 -- couleur d'animation / de chiffres des themes ambiants 10..13 (0xRRGGBB, -1 = auto)
extern int32_t clockDigitCol[5];
extern uint16_t g_clkColorVer;     // incremente a chaque changement en direct (/clock-color)
static int32_t hexColor(const String &s) { if (s.length() != 7 || s[0] != '#') return -1; return (int32_t)(strtoul(s.c_str() + 1, NULL, 16) & 0xFFFFFF); }
static String colorHex(int32_t c) { if (c < 0) return String(""); char b[8]; snprintf(b, sizeof(b), "#%06lX", (unsigned long)(c & 0xFFFFFF)); return String(b); }
extern void decoStatsReset();   // v98 -- statistiques Recalbox (RecalBox_DMD.ino)
bool sportsTeamsFetch(const char *path, String &out);   // v406 -- defini dans le .ino (lecture HTTP en flux des equipes ESPN)
extern String sportsLeagues;   // v405 -- widget Scores (id 11) : competitions ESPN « sport/ligue » separees par des virgules (3 max)
extern String sportsTeams;     // v405 -- abreviations d'equipes favorites separees par des virgules (4 max), "" = tous les matchs
extern bool   sportsNext;      // v405 -- afficher aussi les prochains matchs
extern bool   g_sportsDirty;   // v405 -- reglages changes : le cache de scores est jete
// v405 -- liste « a,b,c » nettoyee : upper=false -> chemins ESPN « sport/ligue » (minuscules, [a-z0-9/._-]) ; upper=true -> abreviations d'equipes (MAJUSCULES, [A-Z0-9], 5 car. max)
static String sportsCleanList(const String &in, int maxItems, bool upper)
{
  String out; int start = 0, cnt = 0;
  while (start <= (int)in.length() && cnt < maxItems) {
    const int c = in.indexOf(',', start);
    const String raw = (c < 0) ? in.substring(start) : in.substring(start, c);
    String ok;
    for (unsigned k = 0; k < raw.length() && ok.length() < (upper ? 5u : 40u); k++) {
      char ch = raw[k];
      if (upper) { if (ch >= 'a' && ch <= 'z') ch -= 32; if ((ch >= 'A' && ch <= 'Z') || (ch >= '0' && ch <= '9')) ok += ch; }
      else { if (ch >= 'A' && ch <= 'Z') ch += 32; if ((ch >= 'a' && ch <= 'z') || (ch >= '0' && ch <= '9') || ch == '/' || ch == '.' || ch == '_' || ch == '-') ok += ch; }
    }
    if (ok.length() >= 2 && (upper || ok.indexOf('/') > 0)) { if (out.length()) out += ","; out += ok; cnt++; }
    if (c < 0) break;
    start = c + 1;
  }
  return out;
}
extern String decoQuoteTheme;                       // v100/v104 -- themes de citations coches (liste separee par des virgules, "" = tous)
extern int decoQuotesRestore(const String &lang);   // v100 -- copie les themes d'origine sur la SD
// v100 -- nom de theme sur : minuscules, [a-z0-9_-], espaces -> '-', 24 caracteres max (sert de nom de fichier)
static String quoteSlug(const String &in);
// v104 -- liste de themes « a,b,c » (24 au maximum depuis v106), chaque nom nettoye par quoteSlug()
static String quoteSlugList(const String &in)
{
  String out; int start = 0, cnt = 0;
  while (start <= (int)in.length() && cnt < 24) {
    const int c = in.indexOf(',', start);
    String tok = quoteSlug((c < 0) ? in.substring(start) : in.substring(start, c));
    if (tok.length()) { if (out.length()) out += ","; out += tok; cnt++; }
    if (c < 0) break;
    start = c + 1;
  }
  return out;
}
static bool quoteListHas(const String &list, const char *name)
{
  int start = 0;
  while (start <= (int)list.length()) {
    const int c = list.indexOf(',', start);
    const String tok = (c < 0) ? list.substring(start) : list.substring(start, c);
    if (tok == name) return true;
    if (c < 0) break;
    start = c + 1;
  }
  return false;
}
static String quoteSlug(const String &in)
{
  String o;
  for (unsigned i = 0; i < in.length() && o.length() < 24; i++) {
    char c = in[i];
    if (c >= 'A' && c <= 'Z') c += 32;
    if ((c >= 'a' && c <= 'z') || (c >= '0' && c <= '9') || c == '-' || c == '_') o += c;
    else if (c == ' ') o += '-';
  }
  return o;
}
extern String decoEvName[DECO_EV_COUNT];     // v92
extern uint32_t decoEvDate[DECO_EV_COUNT];   // YYYYMMDD, 0 = vide
extern uint8_t decoEvYearly[DECO_EV_COUNT];
extern uint8_t decoEvOn[DECO_EV_COUNT];       // v353 : 0 = evenement desactive (conserve, non affiche)
extern uint8_t decoAmbStyle;                 // 0 = aleatoire, 1 plasma, 2 pluie, 3 etoiles, 4 vie
extern int    btnPin, btnActShort, btnActDouble, btnActLong, btnActVLong, btnLongMs, btnVLongMs;
extern bool   brightSchedOn; extern String brightSchedStr;   // v357 : planificateur de luminosite
extern void   brightSchedSet(const String &in); extern void brightSchedReapply();
// v104 -- extern scoreEnabled/scoreIntervalSec/scoreDuration/gameInfoEnabled/
// g_gameInfoEveryN/achievementEnabled retires (hi-score port supprime cote
// .ino, test empirique rc=-4).
extern int    clockIntervalGifs;
extern int    clockIntervalMin;
extern int    clockDuration;
extern String clockTimeZone;
extern bool    clockNeonCustomColor;
extern uint8_t clockNeonR, clockNeonG, clockNeonB;
extern bool   requestReboot;
extern bool   g_playlistStartedThisBoot;
extern bool   g_firstBoot;
extern String uiLanguage;
extern void webDmdPause(const String &msg, uint16_t color = 0xFFFF);
extern volatile bool g_diagActive;   // v391 : mode diagnostic Wi-Fi / Recalbox (RecalBox_DMD.ino)
extern volatile uint8_t g_diagWebReq; extern volatile unsigned long g_diagWebSeenMs;
String diagJson();
extern void webDmdTouch();                          // v388 : signe de vie des pages web (battement, televersement)
extern void webDmdLeaveSoon(unsigned long delayMs);   // v388 : une page annonce son depart (pagehide)
extern String nativeStatusJson();   // v79 -- vpinball_dmd.h
extern void webDmdResume();
extern void webDmdSetMainMsg(const String &msg);
extern void clearFirstBoot();
extern String g_sdOpSubMsg; extern String g_sdOpPersistentSubMsg; extern uint16_t g_sdOpPersistentSubMsgColor;   // v399 : message « de fond » (adresse de la page) vers lequel revient le message transitoire
extern bool   g_sdOpInProgress;
extern bool   g_brightPrevShown; extern unsigned long g_brightPrevLastMs; extern volatile bool g_clockPreviewAbort;   // v118 : apercu de luminosite (firmware v442)

static WebServer *webServer = nullptr;
static File uploadFile;
static String uploadDir;
static unsigned long uploadStartMs;
static int uploadTotalBytes;
static bool uploadSuccess = false;
static String uploadErrorMsg;
// Fiabilisation upload par lot (2026-08-02, retour test reel + analyse HAR
// navigateur) -- WebServer::send() force TOUJOURS "Connection: close"
// (WebServer.cpp, code de la bibliotheque, non modifiable depuis ce
// projet) : chaque requete HTTP a besoin de sa propre poignee de main TCP.
// Uploader N fichiers = N connexions separees, chacune individuellement
// exposee a une perte de paquet SYN/ACK WiFi (confirme par analyse des
// .har navigateur : net::ERR_CONNECTION_RESET/ABORTED apres 15-70s de
// blocage sur l'etablissement de connexion, PAS un ralentissement cote
// traitement serveur, deja mesure a 2-3ms). Regrouper plusieurs fichiers
// dans UNE SEULE requete multipart (voir handleWebConfigUploadFile()) migre
// autant de cycles START/WRITE/END sur la MEME connexion, reduisant le
// nombre de poignees de main necessaires proportionnellement a la taille du
// lot cote JS (uploadGif()). uploadCurName : nom du fichier de LA PART en
// cours de traitement (utile car un seul UPLOAD_FILE_* callback partage
// pour toutes les parts d'une meme requete). uploadBatchResults : resultat
// JSON accumule au fil des UPLOAD_FILE_END successifs de la requete
// courante, lu et remis a zero par handleWebConfigUpload() (appelee une
// seule fois, apres la derniere part).
static String uploadCurName;
static bool uploadIsBg = false;   // v107 -- envoi d'un fond d'image de citations (kind=qbg) : /widgets/quotes/bg/<fond>.raw565, 8 192 octets exactement
static bool uploadIsQuote = false;   // v100 -- envoi d'un theme de citations (/widgets/quotes/<langue>/<theme>.txt, 64 Ko max)
static bool uploadIsWp = false;      // v418 -- envoi du PAQUET DE PAGES web (kind=webpack) : /web/pack_<8 hex>.bin, 262 144 octets au plus ; verifie ensuite par taille + sha256 au demarrage (webPackOk)
static bool uploadIsSpr = false;     // v418 -- envoi d'un sprite d'objet flottant (kind=lqspr) : /widgets/liquid/<nom>.spr, 131 072 octets au plus (voir liquid_floaters.h)
static bool uploadIsDef = false;     // image de secours (kind=defimg) : /systems/_defaults/default.raw565, 8 192 octets exactement ; ecrite en .tmp puis renommee
static bool uploadDefOk = false;     // l'image de secours vient d'etre validee et renommee (resultat « ok » a rapporter alors que uploadFile est deja ferme)
extern void defaultRaw565Invalidate();   // RecalBox_DMD.ino : recharge le cache RAM de default.raw565 au prochain affichage
static String uploadBatchResults;
static int uploadBatchOkCount = 0;

// v92 -- bloc WEB_CONFIG_HTML (ancienne page monolithique pre-fractionnement,
// jamais servie par aucun handler depuis le passage aux 6 pages minces)
// retire integralement lors de la reconstruction depuis cette base -- code
// mort, cf. plan de reconstruction.
extern String g_scriptBundle;            // v70, RecalBox_DMD.ino (CMD=scriptver)
extern unsigned long g_firstUdpSeenMs;    // v70
extern String g_otaLast;                  // v71, ota_update.h (resultat de la derniere mise a jour OTA)
String webPackLastErr();                  // v116, ota_update.h (cause du dernier echec de telechargement du paquet de pages)
extern int  g_bootAnimTry;                // v116, RecalBox_DMD.ino (essais de telechargement du jour : 0..2)
extern void otaRequestFromWeb(bool force, const String &chan); // v71, ota_update.h (v428 : chan = changement de canal alpha|stable)
extern const char FW_VERSION_MARKER[];  // v67 : "RBDMD_FWVER=M.mm;" (defini dans RecalBox_DMD.ino) -> fw_version de GET /load
static const char WEB_CONFIG_MENU_HTML[] PROGMEM = R"rawliteral(
<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>RecalBox DMD</title>
<link rel="stylesheet" href="/cfg.css?h=@@CFGCSS@@">
<link rel="icon" href="data:,">
<script src="/cfg.js?h=@@CFGJS@@" onerror="try{if(!sessionStorage.cfgR){sessionStorage.cfgR=1;location.reload();}}catch(e){}"></script>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Segoe UI',Tahoma,sans-serif;background:#1a1a2e;color:#eee;padding:16px;max-width:700px;margin:auto}
.logo-wrap{text-align:center;margin:4px 0 10px}
.logo-wrap img{max-width:100%;height:auto;border-radius:8px}
.tagline{text-align:center;color:#aaa;font-size:13px;margin:0 0 14px}
.menu{display:grid;gap:10px}
.btn-row{display:flex;gap:10px;justify-content:center;margin:14px 0 4px;flex-wrap:wrap}
.hbtn{padding:12px 20px;border:none;border-radius:6px;font-size:13px;font-weight:bold;cursor:pointer}
.btn{display:block;padding:12px 14px;border-radius:8px;background:#0f3460;color:#eee;font-weight:600;text-decoration:none;text-align:center}
.btn:hover{background:#16478a}
.small{font-size:12px;color:#9ca3af;margin-top:10px;text-align:center}
h2{color:#8ab4f8;font-size:15px;margin:0 0 10px;border-left:3px solid #8ab4f8;padding-left:8px}
body{position:relative}
#pageLoadingOverlay{position:fixed;inset:0;background:#1a1a2e;color:#eee;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:16px;font-weight:600;z-index:99999;text-align:center;padding:20px;gap:14px}
#pageLoadingOverlay .pgspin{width:34px;height:34px;border:4px solid #333;border-top-color:#8ab4f8;border-radius:50%;animation:pgspin .8s linear infinite}
@keyframes pgspin{to{transform:rotate(360deg)}}
</style>
</head>
<body>
<div id="pageLoadingOverlay"><div class="pgspin"></div><div data-i18n="loading_text">Chargement en cours...</div></div>
<select id="langSelect" onchange="setLang(this.value)"><option value="fr">FR</option><option value="en">EN</option><option value="es">ES</option></select>
<span id="helpLink" onclick="showHelpModal()" data-i18n="help_link">Aide</span>
<div id="helpBackdrop" class="help-backdrop" onclick="if(event.target===this)closeHelpModal()">
<div class="help-box">
<button class="help-close" onclick="closeHelpModal()">&times;</button>
<h2 data-i18n="help_title">Bienvenue</h2>
<p data-i18n="help_intro"></p>
<h3 data-i18n="help_checklist_title"></h3>
<ul>
<li data-i18n="help_check_ip"></li>
<li data-i18n="help_check_playlist"></li>
<li data-i18n="help_check_wifi"></li>
</ul>
<p id="helpUrlReminder"></p>
<h3 data-i18n="help_features_title"></h3>
<ul>
<li data-i18n="help_feat_playlists"></li>
<li data-i18n="help_feat_clock"></li>
<li data-i18n="help_feat_display"></li>
<li data-i18n="help_feat_network"></li>
</ul>
</div>
</div>
<div class="logo-wrap"><img src="data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAQQAAAC4CAMAAAAyqWKCAAABgFBMVEX///////7+///+/v78/f39/Pz8/P38/Pz8/Pv9+Pj5/f76+vr19/ft8u/t6urk5+bf3dzWysik4rW3w7bArKibq5oU//oX/dAe6aAktyb6lqH3kYv9jxT9ixT6iRS4nJiLkox0kZFemHNvjIWtYEN+enlrdWxiXltWYVVUR0NXOy9VOi8ikiMheyEyaDMOZxcwVTMRU1URUVAIVhVFSkRDQj9FOjk/OjkfSSYhPSEGRwcGPAfqERHnDQ3nCQrKDg5PJSI7KSY5Hx45GBg5Dg47CgonMiYnKCIsHh0bGxkjFBMZEREtCQkXCQgMMhANKx8QJx8IJQsLHgsKGQsMEhEGEwcNDQwGCwcOBgYHBgYKBAQFAwMEBAQEAgIEAQEBLgEBIQIBGQIBEwEBEAEBDQEBDAECCQIACQACBwYABgABBQICBAIABAACAwMCAwIBAwEAAwACAgICAQEBAgEBAgABAQIBAQEBAQAAAQEAAgAAAQAGAAEBAAEBAAAAAAIAAADxh9TrAAA7VklEQVR42u29i0NS2f7/zaR+tbxhwMyx5oyAyqVgQwPKrab0FITEjvtFSfbm6jaQi4ZC0vrXf++1NiiWOtl0HpvzzJpGAQFdLz739VlrK8g/gyj+QfAPhH8g/APhbw2h1xt+63UJvd37RxL+5yWh1+sdHx936Diko9Fo1JrxZBffiShIPm9VKJJKjHQL5aPG0RGe0enITz8+xmt7/wsQgKB3Mph/6+DgoPF+X6pIfLQm7UuE58s2azEvkiRPaoIo7YPM4QF9KuPAKPztIfRkOZAZtFotyuD9fqVS5XmQqABC1WEbQJBwp9E4YAgOD48OZWHofbUwfBuEk1bn7Hbnv6UI9H+mCUBANQGCsF8pFT18qVwZSoJPAIT3Vc4tVd4D02ELCI47EIbjTu/4qzF8G4Q+ORnebOX+WxR6dCqHsjYcHTSYMpRFwWYTiyWxdgYh5iGSl69WoA2Ng8PjQ2pGekd46TG7Rb4Cw7dB2MvsjorFf0EXSI8pdufwiFnEA9LYb0AZioJXb/HmRaHM+xiEfIn3VIpeXmpUKo1e72C/hxdQa9rtMUk6/hpRuDGEDv1wfl+OkBYVhjYJbuyQeue7S8HJCf0sIQbU6B+Qo3QsiWlWi3mLTmfxlQqAULVZCr58N+rJCpy7nN4/SqdzlVj2gFDhOaYG5aTT+yqNuCmEk3p9rxPS/fxk9z1m3uqnl9WP0iR38p0lQRaDY8bg4Jik48lkvCxJScFn0+ttQkko8d6y1SL68sTtbhE3X4xG4+mDbCyeTmc7hEoPKHbxNsw0/IlO3FgS+v0+efvzz2/79ONvkaBOq15OkO9nGKgmQA4YBaoLR4ekEk+mk8nDfVEQRMFnsfiEvK/q5QpWi+D1FTmuIrqjBM/i+WQrFYtnU1lyfNjAK6lVYeNPxOFmEE5I+smTt+EnPz/5WH9/Qjr1/oZOp1Prgt9TI2QRxh/ObCITg2J8vyfwQpVIQt5iycMmNN2caFkUbL40Z694bb5orEp6os+b76Si6WyqBdNArQmVg+M/1YmbQaiTyC8//6yDNrxN9zuAQNbVOteyWvd2t/O9NKLXbQwwUGUgjXgyHq0QwRetkmYh6hMWLdVSLVp1c4JlMW8TCMd1qh7e54ngWUR0OIR2PLYHYWg0ZAyA0G02mt9ZEnQ/Y/wCiei06sSsfrQbWdYtb7Q6ne8jBTVJkpq9Htx9p3EEIS8n46QAsZeSeZ+Hj1YtelLM8l0Hl7cs+rioyHG7xBOTYrzH44uKkmBzVNNRWAbSqB0xhTruStWqdB2Fm7vIj9CGnymJJ/06tYvr6cAydCJBWt+FQbMa5QtSl/qgxiFJJyvJCsl7BSlvgm+MSkfEoq/5YtGYzeJbXPTarICQ7Nl5iEmSdyzqOaHqteV3Y8l0qtdrNDpUGKQSVaXu1enmjSE09mAXdcHU71QSSJDOX6de0i2HyOF3sIi93n6B43zVRu/45KhB0ulk/FMlL9Qqds39+7YaKZclTl/gYm6PzeJdXLTlrTzHRXkuUhJLhMQtSqWeJ6LNS5LxdOrwqHFMTWul4Da5S42r7cKNIRzu7cIuwif2O7JdVKt1y+ZIqv2dLOJ+0c3lK82j44ZE0tlikqSjRQIb+C89XyqIYjDI6WNc0Q1JsC3+y+LmvCYuETF5PGI0GpPKdv2/Fh2fiNfbLRWz6c6RhFCjUS14OV+52ft+knDS6AMC2durdzo5sgEZeBRJfEevUKsKvrLUbdQkIh4VC6QgdAm0f9EnCtFoMWRKcPp4TOB4m8WyeN8CFTFxqYTJY3KRZBQWo2CDfFShQLWieJCUSBOBhlQWfYVq9ztD+MXd3zuEO+iTzIY/TROIduf7IIBrqEU9ktRoSlIxydvSUTi8KD71/UI0mmzvmrgWILgdHAcu/7q/CLOg52K8KeDRB0u1dJSPkzwoFE4x7Xy+USlWj46PalXRXaTG9rupA2nvphO5/vmk+7lcrvWXKQwY9I4azahbkkitKxV5i9vjifAefN0piDU8q+nhiZUTHTYrGCzen8UXm96SFzk+YgpE46RLigKRHDZviRTyFZ+jEu2i2EIhlKTmIY0cv1fEyL62+/Ld7W0aH3xCyt//Dgh6R0eNbszTS/JNqRv3xbaT2VQqGU+EgpFgIFixO02cHSqgx7h///78/H29flGvN5n09ogetKIxjnO73TbLosUrCPmqxbabJEfQrKK7KnWPrqyzKG6cRO+GX70K7xBKoUVCKyvrm1uhnY/b30UXjuASenEPagQd4vFkd9KpVCgUDARcfr/L6XLZ6eA4jkJYpMMGy6DXG0wGf9wUFLkoZ/HG4lGfw2G1CbWCWF50NIqIvpoVj1Sjmdj3gdAn2y+ePXv2/MWrfqffOtxZeUDHwxWwyH57eWXAAP6s222CQK8pVN1uAg+JkUokQiBBBzKIZDyGafK81+HwYtg4O+9xOt3FmDPi5ng7ySWFqJAkBR+qj6KYX4xWKqVmV+KbiJyQUF1OQXFDXQCDp8+ePX36/BVpn0FgIDa+PX+QU4WjwxOEeIeYAJHydjAwqNUaNtRqlWphYUF5cahUyvkFrb3t4uLFQtTv5lL2ZHaV/chEolGhRLyCY7Fd4PdJhe9RCLTedJlhUNyMwUfIwYtXr0DieZi86wDCytbm+qMVwNggrc5fYEDj+6OjTveo2eN9Oc5D6toFLR2r8tBqAUNFSczPzbIxr5xe4Bw1P5ckKKyY+F7EQ5wm1d352VlVsBEV81LFml60klh83x3rNbq00tStdS9Jpm4EYZeEnz19AfXffYXvH9+R0MMHxj7pHe1uPnjwmuz8BWXo7lekaq1x1O12a8Rn9ZCUWqkdHRqNTIKCWFiYmwGDGY3VfcpzybLoibmhCe5KatW/Ng9JmNUSsSDmSdSWXOQJ746RRvcIolCrSJe5yptA6LfJq2fPwmT3XWv3xdPnmUOy9eDBen0nt9Naf/Ag9Jcg1CpivlDFn9pDsOz2SgnVHPSAzv1MIzRDYYA4qHBbqbW6Cc+Vq+542m6XCNyncXXNuKBWLihn1oiwH00Sm8e2mLbz5D1Sqe5RrYxfUul+QeEbIPQ/tnc/vnj6LHxCIACbZCf3fnvlwcPwN2ZQrLbelQqc3leVKIMkFyWBhRnV0CKcmQWKQB5quyekMTjAwFYq8IlPdi5bSdt7Aa3BqVJpQWlGlRWFeHy/YMkucolYhdBK3WGlZNO7y/vfAcIr0t/tM0lo9dapFiBYAoSV7U7729cXmhVA8MKZN0icixE/RH1BpQaHIQq1Wq1dNRigERqNShNwmhZWPR6I+16Sj3tydnuQ+INkddVpWNCoICjKKQPxxSMCsXHWRZRlSIN630rRpreVpb8EgdqE50+fv9mFTXj+9MVO6/jRg4ehne1j0geE3cPWN3vHw4ZUzjsKleY+icDOueZm1QsLqgUVVYGBYTQMxjKzEMsaI+8hvKOW5IOcxVTzZFMB4teY1oBOCUlQzc0FBXcq38wvphZtpNQl3e5RAzm1Tag2oXN/yTvsUg/5QvYOJzsQgAcIER5tvnj44NHxtzgHufaFpRWpGvWWKw3GwDmj1Kig2AtKTTCVCCYQIcRiMZ7nHQ6bzcoi5kULFD3vbST5ZNJuCCRiJJCqry67tHOQA6UKX3/SdG28hJKk27dYy8WKkAWQFr2FahPrM8cXPOUN44Q2jROeynHCu9b2eZjwYL230/km54iP6BCRrcS7JVHyuJvEMLOghRTMK+c0fj4ZH4xYTEAaiTDJ4+asFqs7CAbdhvQpl8P7oLoaJM5Vk3NeuTCP6GFhXjU3uyZySa8EUXAUPB7hqEtJi+6CVGvQ0HHUU94EQusgl9vbfvXiOSLGMI2b+6kNhAgPWaz0+jBbb9/cHBwjy6OCINWQN1X33L2WYVa9qlFRChq/J01rjqPC2+01kQoUC9VC3tetpBKeNZMepCqBekJr8GvmF+Zn5ueAYGFhVpVzuPMCsbhL0ag7WiIN+kqaSdFCyzdCaNdbw/ram/A7MsygdndCW6831zfp7fc3jBlZqIwoqVar7feiXA9xLomtGajxg15r/e5cVayUy+VKBUuwdJRRVkFmlOf5aD5KpGg0ErRbHHy0gjjJpDWZ5hA8zE7PKlULs5AIU9ca9Uo+aytacntEqg+1kh3VxqMmopHut0BAUXUvFVgzrwWCe4TkZNlv1+vZOiH7icAGfpD6SHKtGxrFbhPTgxxIJMohwAEEv5F5AJXW45GKvjJSVCL1qtLxUbNJbxMK/5ScnraToi9pN1lttbSY9lSC2tU11RzCyRkNoqUFqheaUN7tze9bE4UK745WaJqe5qo1UMe6Ng0dh2bhayHstD4GltVKRKtzSt1aGBj2cjtwjlnUGZ065RxCWaV6JUhZ3QhCUyoXCmUKIeYgYilNgi7T6ir1iRo7qeerlZhEpCop5suoqggwCVEsRiWLeD7pVgWvmMdCjECiMWLQmgzwC8p5ZU6jgFGdUynvGxBA5YnfLaWTdr7cbzSbFYfUbDarJbFQrZ2LwldCyJHsivKeQh73ZtXm1PAnKfPC7PAHd5XmvVbuRtGyVOU5d6FSq2HlhESTWRkCjQ0XNCki5nnXRjpJM8hA4K3f40E2zTntHA0YljVrBFkz73DzAk9cWpMTdgQUDMSJkBquRbWgCZTdQjFl30vuu92FRqPbqPiazW6tkuc4UereEEKOpHQziqnxyYnJiampSYUCGAIB+reZ1bMKxSQemxyfnJ5UzOrS7dyNUoaqR88hQJD6UTcghCBXRhoSAcOCJohZ2vSrHrfb7nTaQcDJmUwmg16/rNWrphcMLhJP5r1ekU8eaQyu1QWaa2oC6ThEYR4QVBrTLu8pEk+8KHm4eKHUO6q4DxtHUsWH0rzUvZlNyJHQ0r3x6fEx+QMfn8QtSpumKoqxqclx+ujY1PTU9Ng9Xbrx/qspIFsqizYUViVSdviIIEZ7QaPJAAwGYFCpAiTqtWk1mPgq/W91kEtgriqVYtlkCCB9rBaFGDFqXGZE04ioTcFu0j4/jWBhQa3Se4gnKUX4ZinG8cVir9nEb0EKUXB4aeB4Ewg7H1JL+LQZgIkJNmF53jKRwfc7ePjO9MQ93fZB/evtYq1a9glVWAROyPcFqETa7VlbNZpMNIlWq1wkmvdB4EIJVlWJQCPsnBXFJQNNr0ymQMyT7KdPQxqn36BCgK3W+pOkFVyeQbBAI24uneQLab6bKlndokAVwc2ddKvlvEAt4w0gtOp7uvHpaZnB+EAcxianoARQA3p3fFxxR4E8fuwnxfT4zMrHeutrKSCer7pj1W7cwcMziGg+Ij2322UwwkXgo9eonCQtFvMonRYEUYS3LBdLklRFoIBFeq3WaXKF+EJL4LNJf8CIIFvjjJESiXs0cwtKZBsaA2LrWDWyn2xaraWm1JR8Fd67X8HiZa1xEwhYXVibHZ8e2r67is8HeExM35ldCaypx8bGpu/MrX/lSj2DIEnueK3kqLyP5kmRTzq8XeK2eQzAwNIlFIkqguDzojsF4YJYKMKZFJJiAQGD16bXrJr8gViB9m+l3QGjRrsayYmFMok44R9o4qF1xlBai6STu7bFKh+rVX1x2JkjycP3Gii8fjWEnVZYrZhmn/+YQrmyMq8Yv8Dgzpji3j3FtA61loBSMTk2rVCHv8pFyMVlqetJwgsQtzXfFvQWmzfeQoLsMRphG2gZRWVAmyKejGV5EWFSsZQHkSrBokzRZ7OYVp32YLpJBIFUPAEn5lwVEG6kPauwi2polMHdi4rxVPG97V+8nuuWfchRfY3eW5RZjo6+GkK7/nHl7jizBJNjs+aP27p7E6MUxsYmlDrd/OzGSSqbobQmJu9CIdpfC2Gf8IDgw+ftxTfHYn4n9Z7wFofRIFNYXdBmu14fQVDgRf4ELUAClY/xDqtXEG2LCJFc/mAVvZ1lFNmc7sN8mVTzVd6PVFxFU1ATjygiXhC8ixwWa4veSkPyHkFHSA09Xl8LIUe2lIopJvXT43PrJx3z3NSZn8Cj02PqwN6+ec5MsiS0MIZnTimUwU+5r3MOWHDq5xH6eLFm4vOVS1VY70rqA4labKYBBe2CJl60untAgOxRwJf7Gm/Mq8GiY/40b+HW/KgmVAhsHaxrTMhjBSafr3hQXVFraAJuL5f5aDmfX+SLYsEhSMSb70Jy+rXuWUr9ZxDaOQjCJBUE+vHPmPu4yxRjMCAdayQDGVCuZ4IQEkBgopBr/zkEZPiIYPuI+KplbxR+y1FAYiBUPUFCkhab02AyMcOg0sR6VruYpxB4mkijaUnEmrTFW+gUbFZXwO8JtkgXFLL7PkkSJMmWj0XwMo0WpsXoIXkhHXXb8gIaW4plr69bJj6xV0Ndd+Alr4HQqWNkO0HlmGwRZhEWrJG+mUUHZxAUgJDKftAplGrlzNw94KHCEe5k8eJrKwyI3JHX1aRa0SFWCwW7RxQgsD5gKPhDhGQtljWD0WxkMcN9D1bf0j4AsFvoEiTWl7wURjEvnApuo9Nj98ebfSEvASHmWnUsirwLkbcGztbojJXyvNvn8OY5aJDbJxUgdPi9teYwiVJc4xVOMOpwDXcQCkzeUZoRuiK1zWJBzAwLOFCHqZ/UoY/7fiVAqc0u3czYOH405yR1vPjaRs/ee/TklSvweaIjWhDynD3v4yxoUsyX9gIh0tuxWuywjkwlVEo7cXBxtGVgQX4Rq29s/WnRK9ryhVPC6412dwBJRsHrhUFAo7OwaEt6jNQ7QJoM9l4+n3dYsKybzyNGF4qwrIViqZyW3u9fDwEdGCmMTFo3jchofOqebrRbZegvqGGcUq/o5qEFSkhxWndvcpw+OU1fvEeu7mTqkWA8Yud5GPuC4KB5kNXhox+vBTJ7gIJh7dRmcYOCE6U1E1xlz2vlseLshk2Yn7mvpCvSog2LsTV0snAmp98fKfWKAv+eFGy2gnVRiPhX2bIF3sJTcFjpO3t9NnCAhS3nvT6et8eCCZZIKq5mYF5S47919qHj81W/3kunUFXfT6VTG2eSQCn8dPcOdOGe7kMm1V+fVYyPTf+kXqcv1q3tnHSubtBCGt04qpGou1jwgkLeZvM6LIs2b75QavsDZJ94bW5IM5IJkFAaqhSTZdFL1+Qx0LLgXUS1DD6RVGNmkycSSUolrztZtC368ou2/YCT1SahUBwyDBve2GuDHonefC/qrTSx+E+rCtdIAvrSzPh0f1IozbJvUIzdhSdc2iCnj5d0S8o7Y3fOzMIEdRCwiupQZ2+XudNJxQJe9pPi3rz56rU5OMgT1JRq+6BQEBkFlM3wiaFPMVrouvw9fMSgYDY7jUbnmmFBD4mxum2OPCsyLqKTz5aP+tDebDIRUnKZ/MFAIo7WnFjBK5S8iwKtTDhNoLCqcZe9Fry3hcmBr4ZK3jE1Cd3j4+sg5EhwQTGNsQQW8od+BzHRjJnAO9wb8Q7MQcytwT8GlbpURpabScW8eYm+WqFOdQ6ublulC7BoxyAROwydDz7Qij/UYuEFD1p0/P5ykQgOrxMETFS1F7QIHW0cZ/fwNghNPOr28GBni9xXGdKkinVZvz/oiVUcMfS/STZbLYLwO+s3rBq19wMILzBsDq/DW3xrz2J9dqTMqLgqVHbOjiM1mNYxUydHx9OY7WHLPDc+PTkKYUox/xqR0rb6nnppjuEZH5vR6ZBTTo/NB8jeVRA+dVg/uiSVJZ7LQ2BpXwFmZ80XPNF8gQSDokDQu+00OV2MgkqTF30+L/InE/oU3JzbhwjS6jUo1QvaIOklnSa/P4Z1KNjWfLVoiyYDptU1knYZDapl+F8bMzjevNuOrBUFjGMsrH+6BkL93d7y9NTEnXsLZrXibMbTiBjJrvHu5PSFuHli7O4KYmbYCTyRhZbjyCWdC/fGJsZpxHBVNtU/pe3HTVKDqfaggryop4q+aLM4UEMU4xGx0hby3YqPUlhD0IC5aDwwoOBgsdrwHChQyW/x3EfyuKBxprpll2HNk8XOGEGsNknUUYu5jMZAqJJ0rd63U/9K398CP1xEWYl0jz8d94+vgXCA9VDF9MS0Lhi8YAKh/AH1T2NjFzOoCcX8ygb1mhCRO3IYqVgKB3XT1FqkTupX68PJcXcfHatJAXkirAF1fVb4c6QGdEGVfs3v930+u8nkHFBwC7QtAULtywv4l7R4l5E7qjXq1eBpm7hNLk8ihnwTGSdx8GUPXhVwJciaRu+zsfcHPp8QF1Gio0vhpH8NhD0SmFfM/KROQNNluyhTgB9UTisuGXfnZmmYNHSbgJACR3yH37xynbYPdehn/bEIH8V8qD7YoLQ0TqTDiZwgEEkKIhYYOIPJ5UQUbdDct6KUBHGHQCC2qLotHhUrLazGqlK13fPqXXy8kowXaIplTUahCv6AP5gw6Lm8jdoE+ot4VKn5CDmEIFwjCe1c3zwzNQnhP7wA4aJBHH14XKEYsRM0k0zliHkW77F2dV492JqCfixUCFBKp0FdRDOvUGrYQqQGJQWTP+7Nk7wDFNacNLvW3Nd7fWhzL6CgUBBSljxyJBoUuYQDoVEuEYfeZLe7AkG/PXHqsMFaGk1Bvz/hX9XzyD5hR5FpS13227FuQq4xjPVOaol9iifkcwiTU5dxGJuYmlRcsJXKUOcEmfX0Pd3eu6uMwjEUond80NiXquVSsVDwOQS/irYhINY1UUOA4fInkEIKNisUwonoUX9/Rg8j6vNFo6IocTanhpZfVo3RCrYB5NGj46YNTRw63oJpycrH7EaDM4gw3LTKIRjxCYVCqVzFIlTj8Pj0mBxfk0Dl6NxnxpbCuc8hfOWgiSTJwa7MsBvX6YNcWKlSDGIVDIwBMUqXHoOxOP7cUrGCbMdWFi0Wkxl2YXVZCwooqMAgVIoxi6ClZVmDwSOUfQXYS0eVoMmjjDI9qvnIyEuItozBoCsYNBhgSMVisVSFa2gedUDg+LrKEnOQE9Ow7NnLIIxfMi6DkN3T3YNXdV2tD/1er9+n1Vbq2NG96lehKpKM7Teq+w20Be6XyqLYRAuTx1pIWxZNNGTSruo1s5pqF1FP6dTqNa2aKAMnmhZFgVo9rNQXMc0C5tto7Fpscc5gdIYCgazLwKUFsYl+d3SKHsE/9o5J/xoIcJDsz18nl0GYmIDsXxhTE5Pjl0Ggscb0veW9d/Wrd9FAGBA+16SeGCcu9aqLT3ZI9Vj0Noql/SLp1069BZ9NitrEbdOi3ug00SYF9CAEG3mxyduCWrgMpJq8iLJM3lEslNHaK0biSdr5iYbQoN5n1xsMfohCzmhwS3lYn1qNRsvUJh9fB+GgPxTkSyDQYtqX4zOLOXX24hkaNNav20tEaytNLEMSl8bo59P486siwWaOAilKpFI5aaK1HflhYYdbNNGyO8ss7aRRatsEKDwYmFz5976yWC7yjnwkUDkNrG34ETwmsjvEoBf1GoMJ+W82YDDFEH3RvmnEy0jk+73rIOTgIMeoSWt9CWH8zpyOtfePjmXd7J3/+xICEyiF8vXVRgGuGrqJgKlAGaCAXi52i7FU1IuNCxwygxgsug2ajjoA2t31tLYAk+k0OYRegfi8fuQG9D4Pb9kTirzbW4hFfQUSieyE1uxwt2JQ47DfXza4kP73nAZ7FbtjSlVQ75z2+/3r+hNatJg0PUGd2xeGcQpVo+zeFyOtm7rgHmQIWVqmHr/OSRKqmMfd42IR62hrEb6KKiAfzxLZm1GhKNIQUShhLTaxsAAXaYR9NC5acoVyyVakUmBcc3rykpd2skd9MX+04LYVSMBPPHqNftGK9yGa+yYqCqkgikwVLNGXYDTxa/ud6wxj/WQY5mD9IHVeOWAJI0LBFvq5L45sG6sz0+MX4wS6NvtadpKt1jUQIA3wAGurfuzlEqWSx+9KGLWD/pyzNSeEQwsLZlqCNjtN+vseyYcMYW11jYaSaz7UFxt5hzdoskc8wSAvVojHT7yLmnnlfY3B70f3M0Qh8N5vdCaTUbFDt5T0T0+vhbDDdPmnpdRJq3VCZ3cGYRyGInCSrX8OoZ6l1faZ8REI7NUfrnWSrJOXtutI+8RpjMTBoJl0u1xBtpYkNytp2fo0/aeB6MPdIVrgFq0fsAzhSKyaaW615smXfMclfHGgeJ9L13gbX2rYI3CQaP6ma/wghaqYP5R2Gj3VhCDWEC3JGwWvhHDuIHPtw9YessHxEQaXL6zgNesjFMYn8fHvtFo7e8v3psdnnZe+5mznX6N76nTG0oKAyoJ9zRVcVcEXutDTjeFac8oDcZOZ6r8LDGzE5oPpNBhcNKKye/exMCOWeQvMXiW5VyY7/Nv0ez962xapaaGvda25UoHATsBoilZSBVFqdlh/79X9CecOMkf3tjhnhquNk2BwlX5jKRqFhyEFlKCd8qtdc8zC7tSvhHB8SHJra4hixEN0Zrr8AY1GnrUT1RSn0ywnEnRgQRrr0pZFroE9TrCKWIQDA5MlX8zXykLB6hPLcX+g0kp3a/FU8jDgriYpBfsaJeoMpgLB906Ds5LYSWI/2fHxtfWE1pmDrA9jxwm5nIAy05WtKHAkyCOnWVA9QRehOsibcv1rnOSgtf2QZF2eMnasndIcMAAG7MM3DYfZbJIzKszYZceGF64MOajYYmjcxE+cegvJl+NxMc/5ijG3KbgfS0h0V3D6fdCejCE1R+rl8rtca4FQkNpGfzMBX9TsnYxQUFyaQY4NY/5O/cQ8q5iZmpiaVtxbWL+mHafFNGJsmj11XpaY+sBJBi4zCrIyHB2n/DFyiiZOYje5Ii6V1gUpGGgBPkKXC9LsHCiFnaNlditPiMNn0pjorgeLTcQuqVhUECwOn5+3VbABiKDpQyjsV0N2X5RRoLrlMpoCKeJCsJBOkaJIA6bulRCGDhLyjP2e/fpBXSevMsxhMzB96KoBCq+X5KfODySGmZfJKSzZXLIWIzdpdA8TOfSV7ZMWxwV4k8oAg2+GEjhHB4PhkhlUbTg5Q7B57rONHxaaUFeK0RjvXbTx9hTZj9cPsOCEzg3yvpexe0soU5iQhgX8ftQWQjmUHSuJOilV0KtwNQTmIKk2tLI5OrLZtFk9h4YkcxqeP3fNQFyQwlNn5tRrn7LZPYQT6Gh6zTKxy/SBdSzVSoValTaypvVc3KlRrppMdjc6EKzYxuNhptFP+1Q4uYPz/r+sBUeeFE5teTVbe7CiWiaUyyK6G233F31Jkky2junxEjYfAs3TYgNhAi3Te+wMpsng8q8a/JUU+snRtNS9cvFFdpDUJJyP7dcboa9sYd8OuAKjW4GGb5a7dC2yKZVKxWKtUovpOTQhqvScFfmuQ66u0Nwfn3OeLcTa2M4vi9cWlURYRZMS1UK6+08k+9CHQIQHBLGWTO+L0VMsR3hrJI9e/ybt+IzS+iWEBtG2QW9Cg1c8lW5WUWK7UhJYN4JiWjGjW1s/G66NwIZr/avGRiAYcK0HhgNLUnizS52k3KiCTZzdSjWiN60u0M8WCwOVeu7dzs7Ou3dUug5aHcQhp+33OEMDcCzYvVAoFx0ejQW1c4sV5QERcWLME4vyVp8gogNDbGFhwnuC/aGCt3qQ2xV8lVYWZ21QiHq9lsYf9myiU2vWrlaHFrVlNCm8Nzt3NtC3Nzty9/oxT/8fDixOylHDu8v1gaCsTnu3tFqq4FgXQBvGhSdhm0YVy7QInr2UgZuUY4gV/TaRnh/gq2L5yu2Oxfy8O+KIi+Wkr1rFh+4lxOsQbOLZ/mPk6QLvYBwQdjGFqHa7V7rIYbYwNqH4LmPsLIi+DAJBwNyQ/Mt6ziGrgVdA4I8ocE0OFUzBBkmECOpmEiMiFYRKKeYQhFKpgGVXi+DwiR57LG6PiKJDQPdK3I8VFj4V9zmyWKvdd5lYmOUMEWz3yLMSLeqVWkMilZOkq10kHOQcS5nGJ78YU98wxuV06pJMkv4BWHg5JAGTzUc/aBRaRRzS4lKeI9TEyJrS1MpBGYQCVm9xekAybXWIlVKp5KMLjqDm5orYOi1GvbQJnLejrhaM8b5EPJ3LdVXD96nu9kmtkMcv8WLd226Cm5S14TIIzKkpJhXfdUxeaRTodv6gx+fgrI58kXrR1rFfSVuT5aHN10xjCjtr7EYBcV9WEPod3TvVHqrNYGPnkhVPvHd6iZUuqMbQ8a5Szs6Ymi1aXe1XoryNc/N8IpclV0aM9aFJ+J7jCqPA/ohO0IPTH/gsvd/sVCrESDf0VcsoBpbKwh7RKhb8dFdogNbF/Gx7KBabsFs0SG8j5yry9v22RzwlEfqAy9/s+e2uRLeX9duDIjo+49GqaWZugT9to3xFQZymIm43/z7V+WEgtBKJcgVVnmYNxxvAfu0TowpFtkGQJBJJSzcvYBPgvKlSWWbdImPzTopmYXri/6YXPOVCnC8ko5WufU4O6VbTzhkFVmh5pcJQVilVfK/lwTaa1cJuD/VXuvGQ0ENo0DhAfhAI3ffv0b5dpW3uzWYPX08lP8uf5e2gGp5o1fImuIWFuF/LGrlUsyqiRRM7GpmVM1qpIvJCNL4fXZb3CS3MrNnnlU7sjVuYMxGtSkudjR+LVPZmu4eDJFDPZD3utf1s4weAwIKlJl1yKFUxypViqUJ6h2UPSxlpQWVVYyCor4SifN2k0cZJigbP/lW1trmq0qai0YpWtVo9wCbQYrKSJgEWWqtVfhc2y0kdj0oNidGusnQb9Rmj0Ok3iuiNKUOxqqi8y+06tw6BlZnpeoOIYzDEOHp2sGexLWIVRYjFkrkAMkcJhVTsoO+ZV425AN0SB8FYNUjmVUOSNKsGrbHarhRKheJB18T2zWlXtX6/VuvHjqDVVRcBTVajAgezp9ouifEY/V0IRWld/geAIPfwAUOtEvV57BGYwkoRlmsfLi6eSCRSLvOas+kyO32HuxWkVBUszyOVCJiNpoM1VEdOTwWsREiDN4uvGpxIkvwmYwDwXOiCNhj9ZE2uqNCVLJdT7PXQDiva3bwv2Rxp27pVCGcYYBQqEWe0imp4N5uUywi0gIDO5RoWpPleu4uqMtoPUGNB847JVMCXWLcrouzaTCB54iOpFC284RVmZyBkcrKKrDPQA4MUTqCy5RNrqCpUDqF6dnsSZ7hBCrpXbvq4MYSxiYnxO+MTE2PfAkGmQJefyiXeISKIy6IOSKtJ8h5Iu9A1aQwx0u45tcuxmEHeQK7RFLBGj5psyaAxFGgtFhKfHrRprWqcJECLUMDll1CQS0tFMVooosnBFDule+4KWIuUd0xf1eB9Ywh3xscnfjrrfb8pBEaBdXBVyvmo1Mym1gxounGzVhQ756sQkz6KtvYDQb/AE6TUFqTYJoNo0nNiUSjwKq1AS7JwHymct2RHJ4/dxB1UcchCPIiknKxqPfunh4ijJNFnN3gODop8QZaCCxum/yKEn+7evXvvzr27dye+DcKwtNKki5HFg1TAzqMMSmMlmHDxHRqyC13SLNc6gt5+Wq0V0eWOrWFlmoDTHg23Poq9DzhMg0uf4qFSrUptRIxmDE7jsr207G6ekioWH0knxnPOdLZak+3hxfMD/hIENHerV4zaWa1xRT01NvYtEM4o1KTmfioZLWIt9v3Be3oAZa4tCJ/ILrwaTh7E4Ws1PISH6+kyckIba8ijR3F16To0aRYL6UrufWc/dxqhpwxAOkxYqyf72FCIM2ybXRzQ4QlkD5rNLxn8NQh0dpldl9K1uz3shL8xhDMM3V46W6FnkGKO8uZHt1dEvoMDc9LY8oA0g37KJTFZoY0ItLVZPlPF6kB7TqF82qbTKpYaSVqUpueuoL8Rb+XLo5GBhiLN96V4Itvrdr88k+8yCEj9BvtasLY2vDU1PjbMDOmD7Ps06rHpk3Xl+klaNzM9PQVpGDxDfuEY2yDD2mGvgTDAQLJpfJJdWC2qDXRXB87Qciwucmhh4ZPoRXXgABX0M0Vjp6UoxECPLiycr2W1ekXUVop5r5vDBpncaQWtYDC0BfEU4kKLU4ViEXsO9/d7rVwZ53ZecsTOX7QJgNB3Kdf7ad3lXTx3vkISBmn1+/T7I7S5lpkk0I2wAt0ZbbdYONTYhCSWJ90ch9P4SjD2mJ7Doscq26LN6quVfJVe2ee1c24vn0QzPLohbUKlKtpsKEILVE5AgdYPDtGw/hUHywwgTA7ObkF0Tje9sTNdZmfYI/Qcixn2jT44o0vjsIN1sm1kx77M3B2e+jJPnz2loPdnxv4UAk3i5Q9p+Cmhw5CuGktFAVVUUou9o4k2tkbjCB2CjRFRdOnSjjyUUIQY2jgiHOoIFYqzJPLohPMKxUq1eknClj34SghYKdh4TSuEG1suJRZ0X2/4A68DWnUg+DqwsbHx2qg0B/wbKDwGN9SAsAEI78IbG3iOWs1ehi2TRqUrtLE0u7QRdA06l/4EAg767J0fOgUTcdSkO7wrWDQT+P1mOh1DFBkMxtNWu0T3SrN+d1gEHGYtijhcBj9LpBLJA9SgsNWtUGx2j/s427wx3BrODmrtoWDS+ToI/6dYypA9wxKGGh27ZGMB9z8tL4VJZmlEErTbJLw0kATiWlhid/dIYgkd0GR9dmmr/9r8GjsqpyenvgLCpcdvHSG8LRVh2PdJJxVKsH2BTc5zGrUJ7ChCr9URwzqEh0uHAhRCLLlPaj5REgu0H+WQrTh+bgG+GoI61AqpmVrPmlvZ1yZzKJVAA3crKJe+ZrQrK4jJUnjSQBJgE7BSgbuJVmDurrnVwrqVGizIa7zN5ORNIIzIA/bGwKOVcSgnL53V8EPEGiN50WtBP3je6ij4eglrOX62QiBRBqUuDuo5Oh6+DbnZkcUDdVigExqbnpz+v1nz4fbGMj10cV6dAoR7M/foOsLuxw3dcqIVWsKs4R1aKd29AYTDwPzs2ofW2uyMLtj6+C6I3ujJiRtJwigEukuqRzeMe+2xZLJcqPRJENkCiXa9VggD9vMQH4nxlAEWppOFqN1bQHR0jCNDur2vZXCVJGQg+T9NT0zRHU44dJGOOTyYNeiWl7F5Hr9zfWl5j4TVkP+NBT/pu3TLWbxGVyfZZZzSicUL3FxfWSd7y3MTN1OHUQ5ddtLBcQMHC/CxGDat9I9O424KgeeKOMHbwUveXsydOO1hj2AyKvA4madGX9Y7Z/BtEOjys8tMd3qO0UWYNfPjx+vrj9Xz5nUzW18xKo0us/kx7pnnseXHOE/vrq+b18xqNb7glnlNN2/CW9zFj81fZxiv0ImujKLWHTb9HWPzKN/DFk+35LDW0O4axU0y3NJF6HpOtztC4BuOMR+4yDs4J+HuTyxBmsGyC1tHmVHMDldgpmbZg/h65y6+jM2yn9DX3B3empnC16lxPHNuamzyxhAuagXl0MJZ1L0u6+nguG4aTew9r434ogTH1HINeno9NODkoHFh/iONGDeFMDWaE45d29c8sgFmsDNk9Mlj8huNT30ThIsYcCZoRz6wv+d29NLIJXCcGKGXNug53D12RDW9GsRn7L7p0gbDiBFLLWfnBAzGmOJsFWZseGMC9YTRu2P0rnxLfgv6o6+IGL8SQ08+kRw9uxW6sxgQ0ANf7NGmDPaD4y8EiHzLRS7+v60s3YzC2d3D0y4gCLjOBYNw1D+krZnD7d//gxDO0qveqNWUIUQBoUDKjUtOf74Jgr8FhKt2FJJm4ztcA+pvDYH8964D9Q+EAQTsZxz/rgNv+PeThKnpye86pqf+XpJAW5bm7333Mb9G/jtXSvrvXBuu09lZ0333sbbT6fydLpB3ckL2vvug7/q3ukpgJ4f2ue87dn5kXbh8vwM7RuT7js4/14sk/1w08x8I/0AgX3vJvX8gYFsZ3FH9/8cQOq32+dXGyKXnILJx8r8MoV7PBbGwt/U6tNP6cpXwAz2mSb7GzNUY2/Lo/F0hdA5aH0NLDx4+fPhgKfjlChkClvehyNtIJJLYgzRc/T50h2n/T67vKI8fD0Kn/45dI4QN8+vXmdZni4b9fmb5l59/wfh999K5vWu3t8PhLB17H66TBswfIrP740HoZPdePzy/ZsyDpYsXTDlpJJ48efKzPHSRRGLvsoP9Pj3+7bcVOv5z9K7dv2L+mP7ux116lFz/B4MAz+haejA6Vl5vvyMj16B7+8vPZwPS8JZc1Ih+K/MmHFr59dd///u3X3978aH+oXUZBgrh1QuMVy9x7ab+7iXicIsQsq9XHlwcS4nhPD996Kd/f/LzhfEktVfvjzqWT5u/sfHvX//9628rjx49erl7+PkM+52Tjx9xXRIMXLTo2cuTH0oSdsjrh2rl3Lw8fTQt06/m0LsztxH55efPxnJq5HKM/YPM1qNff6VyAEn4N6Px4gP5XGX6LSYF9HoM9MpNL8Lh8E77cwN5axBwroCaLlzKEJTzMo2V7RM6jZP+3u86nLT3GYXfM/XzK018eimLwWAAB6Th5cfO6AT7uy1cm+QZvSAFo/DsGb0sw/YPAyHXD+AkTwwqAbii0ey8+hxCq5dZ/hnXaRhQuI+bsiyEzjaUZV8/GogBG7Ji/LayN+pncRVDXIziqczgbDwPw030fwQI/UNcjVmtnmeioFayzS0MwiGDcJLS3Z+9Oz+QhftgJd+KDIzG7qet335TzikfDuVA/eAhLMOvKxuhET9L5eDZ8z/+GEL4Azfp5VpwiY4fAgJpf9zewIFtM2zq6+hnYDhWdmRJqKeX8ekPZIFeAmwgFQMP8ekdIDxAb4D6N1kMluYhScwyrGSHdoHKwQs4zwtiQCE8ffbqoo+4JQhtksE19QLrAwibAUBgtzK7bRYn7a7pjLr5GSYAOOMTiKhC/PJ2sOkaZ98wZZpXP2RysABBUv/KZOEMAr1W0bMlHLz/8I8/mBw8fQiNW6HqAX/ZJv3bhlAnqaUH5jNJ2HxNJ0yd5MrmIU2t05G3a5tmXL+FQnCum9XTMoShOtSPt9TzTIfUiBEezjDrwmThHEKbhFdWsNd99sFAGZ6qZ2Znlp4xIi92+7cOoXWYXXmATxgCzdTBOZAEXEWItA/ruELrk42NlYEkrG24lmRJoP5BXoP9lF03Mx2iEFZwOV+qM7j975VMu30GGuzonmXlQ6oGD9mFStTQD+ordzs/AAR6lUX6F8ohs1J2Dg/oxQbbh+9xwWKd07wCMLIkuHTzd+eHsUILgvxu8xG2sa/My5KwgoMydPNMEn5dyQ0loUWveq2mV2K5p34GOVCy7d9Agts/iCRsXwgX1XODgIFBgCRgvoikZO9Ar1w9dA+/0KASgv7bbwzCzCyDsE4xUSC48zLbGq6gbG+giQwvnVPTIGEF3gh3ZuYYhI8/HoTzcQ7h/uxonDC4yawChfDro0dUVJTnEGaYr8C9FJWFPo0V1130BxARzPvZI5x+gDuzsiSckL8FhJFxHjyeScKvNE5gVoDOG1Zhfk5JIeAHIQphl2SeP320xkRkdgjBdQ4h/PHkbwZhJJs8kwQ4xrn5JRYnUP8wz1wkg/CGSQLZef7sxfr62rkkUCJDdWAXNev87SEgMPr1LHD+FeouAzmHgMs5wivio6cOARBePHrEiChX/qD+Add8HGbetxUsnfwlCL3sipwxjKYOg4TyDAK9sOfTBzgEBKEBzZ2ePl/Bpo35FZpL0Pv/IxBGEqjzTGoIgV7YE4ERrTo9lSH8sQKHs4A7LK3+gSAsrfwVSfj3NRCoOjx79gdLmgbjLH/4USDsGFl9cSUll9iW1pf+KxDOZ/1MJnKO5NXJ7u1CQHEs85hlDVkXkwXjsfHBaNg8nPOfQTivqoxCeDdUh8/GKJGRoPHWUmlcXRCXgNg8zJINiIR5eztkppHjylavz3IHecpvBzR+GTzwBYRzszDAQWPGT63+5RAuADkPGm+v0NrHdVNeZ3DB+hBMV4heO+ghLlqf6VPn3Ur4dTRe/p38Lk9+eXsoG28HEH6lruG3kQrbAMcNINy6JPRP6iFsqAthM3dma2sLc+9vb66vb8lrkydkFx/9L/7dvTSruz8JouZ4URKGlfZHv/16Xl77u0HIbm2sP1rfDOUym67HriCuk5N5vbE5LI4d1unKS+KkfkI1AzPf22PV5yeRPUS7nU87j1fkaYczdO4scfoPvlwO4enTHxNCK7TJzmrb3ML3R+sbWxk88OjRRqZ1wiShjhXICLaznhym3v7+Nt1i9WcswPTlont7JwVZ+O3Fy0zm8QvIAsURlrFcLwkXDCO5ZQg5CgFbqzaQ7eK7a2NTvr8ZoqWj/k7i7e9Pfk/k6p9yb3//PZIjJx/aCWBJD3oBO+0PWH+j0935hBAaOMLZzMtH9NbKykvyYQDhqTzvV+FzHs9/HAiwiptUHejZfi4KgUrF40ePqUjQIz0pgydP3kYSqbdP6A2cEJz+HSPRPxm62PCbN1uZdue4ncWq7kqYfGh/YrLwn+xOny099bHsIs/7zcmLoRy8ygx53D6EnRCF8HhdZvDoMfuOhTRACOVIPxHB3CEKbyNUIPAvkkrINBL14bXOX754/TpMb7XD4VA42+r3j7Y3H71YCZ2tQu22X7FEKZz5+OrVCI+BfLz4+CNAcMkUHmPy8g2qHluhLDxkhEkCnb88zmgMKLRhQuji4/bJyWF48/HjzTCdTzsVAo6zFfp2h669PH+DBa3+yYDH9m74lYzhxYvtW4aQCW1tDs65BAP8YwTWGYRM5wzC2RjSgGyk2eu3MPNHjzZfhjOhl8Cx8TJcp7vWHz9+HDorGfX7B2FcCDyDtcfOLnTjOXhQQG9o5Phie3v3dosqdQZhQz7MEwQgEo9lrdgIhjI7uS8gnMGAmaA2I0xnjhdsvnz5kuLADSgFFY5Hm6FsZ1hkDL988+ZNhpqR/kfweENXIXfbWJN58fzlyW2X13YyVB02Lhxs6mI0qCRkE8wmXAWhTU5zgPCYCtAmBlUnSuE/mxsymMF5sqfZ8CswehnePkRslnkJIGHGo4WlaSoftwvhw3Y4FNz6nALTho3NLRwRcK0k4GjwLHSATv4xHY/YgI/dkG9CKE7oBdlz4VcMwss34VxG5vEqc9JvUx4A8vG80norEOrbmRDVh0vOud3cGkB4eyWEVL0/hHA+znFQzciNCMJL2qAy4IFbuWz4DbsZPm+9vw0InXpuOxQMXioJm8EQg3CFKFAIib2dzBcQRsbmy1AWH3J7MNsBh895UDXp3C6EzFXqMIDw9u0VFCiE3E74GgiQhFDmgNqdoSSMjlfnj70K524XQjYRCqGLc+MSkxDcktXhUgpMErLbDMLG5Qw2KASYxp3wZRBGeYS3T2/TJuwwCJuXQmCSAAqXQaAhJChkmDpcLgoMApX0P4VAI4jbhsD0YeMSQTiDcKk2vKU/DcOsnnmDz7WBSkKm3tk+1/6rJCG8c5sQcnAPW19Q2BiB8PYqSYjIEPBivPoLCo8ZhK1wJpfLZMJv/gxCpnN7NiGXpT6SBY2jFBiD4FAdLhMFWRsSCfbiyyDIkrAFfUBo8Kc2IZPJ3aqLzCQgCsELFDZGIQRlozAqDL8PTcJ1EGASGATIQfjMRW5eJQkDfbgVCJ3cdpZCGJEF+h3+MTgCAeOzLIo+xGzCmRx9SYFCQC5JGWTCjAAbV0CQ9eGWbEKG6kNwSGEw4BmGDJg+XDALshy8lSWBQmBidLkkAAIbodCQwYDC6O3bhjAwCgzC5hDDJhhsnUNg+nCBArv/Vv7pVZLweGMIIcMgbG2ej5cjNwfBIwzoyW1CYJFCENX24R+2tcV0YcBAFoURuyDLgSwIjEJw8xIKlAENNcLMKNDYnFLe/GLIEDLhzE7n1iDUzyjIILZo3iQzgKJk5HlSBGzmv5/pwlAQmEXZ+pzC4zNBoBC2w7Ij/QzCxrkoUElg/uGWiio52SoMJo4/lppEhAgMwnbmXBTo5h/5O/tfFoTMwMN+QUHWqiA1CXjOEMJw+vihrHcDUbhlCMxJDikMB0XABCEDKTmnwDhERhnIEIaicE5BZgAXI0OgRYsRCrLhoRwGEN5Q27lDL850SxCwNR8UEqMUQgMG27kd1NfOFeLtGYohA1hVTJBZhSGGx0wVhhaBmQTGWH7OCIQRo8BQ3SIEKgo7mQw1CxcGlYOdXG4IITIUA1kUBgwYv6EobI76WMYgOLCLDNTWmSgwVdj8AkKGllZub9MHKFAb+DkDXPeoThOsxAWNGHUMOzQvGJnhCIFzQdjODNVta9Qm/FgQIArUOG5nhxwy9LOjckCPb8idUUicScLwAXpVsp0BhQtxgOxnGYRtZllkUF88Z8iAQcjdqiRgrjn2l7I/+OwGIGBAFnKJy0dup14fQhiR9qEYDJRhW2Yqi8LLl1dC2GYQ/h8ET1+rVmOJBQAAAABJRU5ErkJggg==" alt="RecalBox"></div>
<div class="tagline" data-i18n="tagline">Configuration DMD</div>
<div class="section">
<div class="menu">
<a class="btn" href="/config/settings" onclick="showPageLoadingOverlay()" data-i18n="menu_settings">&#x2699; R&eacute;glages</a>
<a class="btn" href="/config/basic" onclick="showPageLoadingOverlay()" data-i18n="menu_basic">&#x1F4A1; Affichage</a>
<a class="btn" href="/config/playlist" onclick="showPageLoadingOverlay()" data-i18n="menu_playlist">&#x1F4BF; Playlist</a>
<a class="btn" href="/config/network" onclick="showPageLoadingOverlay()" data-i18n="menu_network">&#x1F4F6; Wi-Fi</a>
<a class="btn" href="/config/widgets" onclick="showPageLoadingOverlay()" data-i18n="menu_deco">&#x2728; Widgets &amp; Horloge</a>
<a class="btn" href="/config/media" onclick="showPageLoadingOverlay()" data-i18n="menu_media">&#x1F4BF; M&eacute;dias</a>
<a class="btn" href="/config/button" onclick="showPageLoadingOverlay()" data-i18n="menu_button">&#x1F518; Bouton</a>
<a class="btn" href="/config/diag" onclick="showPageLoadingOverlay()" data-i18n="menu_diag">&#x1FA7A; Diagnostic</a>
</div>
<div class="small" data-i18n="small_hint">Page fractionn&eacute;e pour un chargement rapide et fiable sur ESP32.</div>
<div class="btn-row">
<button type="button" class="hbtn btn-save" onclick="cfgSaveReboot()" data-i18n="btn_save_reboot">&#x1F504; Enreg. &amp; Red&eacute;marrer</button>
<button type="button" class="hbtn" style="background:#2d6a4f;color:#fff" onclick="cfgResume()" data-i18n="btn_resume">&#x25B6; Reprendre DMD</button>
</div>
<div id="msg" class="msg"></div>
</div>
<script>
const HELP_I18N=window.CFG_HELP;
const MENU_I18N={
fr:{menu_settings:'&#x2699; Réglages',title:'RecalBox DMD',tagline:'Configuration DMD',menu_basic:'&#x1F4A1; Affichage',menu_playlist:'&#x1F4BF; Playlist',menu_network:'&#x1F4F6; Wi-Fi',menu_deco:'&#x2728; Widgets &amp; Horloge',menu_media:'&#x1F4BF; Médias',menu_button:'&#x1F518; Bouton',menu_diag:'&#x1FA7A; Diagnostic',small_hint:'Page fractionnée pour un chargement rapide et fiable sur ESP32.',...HELP_I18N.fr},
en:{menu_settings:'&#x2699; Settings',title:'RecalBox DMD',tagline:'DMD Configuration',menu_basic:'&#x1F4A1; Display',menu_playlist:'&#x1F4BF; Playlist',menu_network:'&#x1F4F6; Wi-Fi',menu_deco:'&#x2728; Widgets &amp; Clock',menu_media:'&#x1F4BF; Media',menu_button:'&#x1F518; Button',menu_diag:'&#x1FA7A; Diagnostics',small_hint:'Split page for fast, reliable loading on ESP32.',...HELP_I18N.en},
es:{menu_settings:'&#x2699; Ajustes',title:'RecalBox DMD',tagline:'Configuración DMD',menu_basic:'&#x1F4A1; Pantalla',menu_playlist:'&#x1F4BF; Playlist',menu_network:'&#x1F4F6; Wi-Fi',menu_deco:'&#x2728; Widgets y Reloj',menu_media:'&#x1F4BF; Medios',menu_button:'&#x1F518; Botón',menu_diag:'&#x1FA7A; Diagnóstico',small_hint:'Página dividida para una carga rápida y fiable en ESP32.',...HELP_I18N.es}
};
let currentLang='fr';
function showPageLoadingOverlay(){var el=document.getElementById('pageLoadingOverlay');if(el)el.style.display='flex';}
function hidePageLoadingOverlay(){var el=document.getElementById('pageLoadingOverlay');if(el)el.style.display='none';}
function tr(k){return (MENU_I18N[currentLang]&&MENU_I18N[currentLang][k])||(window.CFG_I18N&&CFG_I18N[currentLang]&&CFG_I18N[currentLang][k])||MENU_I18N.fr[k]||(window.CFG_I18N&&CFG_I18N.fr&&CFG_I18N.fr[k])||k;}
function applyLang(backendLang){
  const stored=localStorage.getItem('dmd_lang');
  if(stored&&MENU_I18N[stored]){currentLang=stored;}
  else if(backendLang&&MENU_I18N[backendLang]){currentLang=backendLang;}
  else{const nav=(navigator.language||'').substring(0,2);currentLang=MENU_I18N[nav]?nav:'fr';}
  document.documentElement.lang=currentLang;
  document.title=tr('title');
  document.querySelectorAll('[data-i18n]').forEach(function(el){el.innerHTML=tr(el.dataset.i18n);});
  document.getElementById('langSelect').value=currentLang;
}
function setLang(code){
  localStorage.setItem('dmd_lang',code);
  applyLang();
  fetch('/save-language',{method:'POST',body:'language='+code,headers:{'Content-Type':'application/x-www-form-urlencoded'}}).catch(function(){});
}
function showMsgLocal(t,ok){var el=document.getElementById('msg');el.textContent=t;el.className='msg '+(ok?'ok':'err');el.style.display='block';setTimeout(function(){el.style.display='none';},5000);}
// /load : lu par cfg.js au passage (version du firmware -> avis de mise a jour affiche en haut de CHAQUE page, accueil comprise)
fetch('/lang').then(function(r){return r.json();}).then(function(d){applyLang(d.language);if(d.first_boot==='1'&&!sessionStorage.getItem('dmd_help_seen')){sessionStorage.setItem('dmd_help_seen','1');showHelpModal();}}).catch(function(){applyLang();}).then(function(){return fetch('/load');}).catch(function(){}).finally(hidePageLoadingOverlay);
</script>
<script src="/native.js"></script>
</body>
</html>
)rawliteral";

// v347 -- page REGLAGES (/config/settings) : ex-contenu de l'accueil (luminosite, mode natif, firmware / mise a jour OTA)
static const char WEB_CONFIG_SETTINGS_HTML[] PROGMEM = R"rawliteral(
<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>RecalBox DMD - R&eacute;glages</title>
<link rel="stylesheet" href="/cfg.css?h=@@CFGCSS@@">
<link rel="icon" href="data:,">
<script src="/cfg.js?h=@@CFGJS@@" onerror="try{if(!sessionStorage.cfgR){sessionStorage.cfgR=1;location.reload();}}catch(e){}"></script>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Segoe UI',Tahoma,sans-serif;background:#1a1a2e;color:#eee;padding:16px;max-width:700px;margin:auto}
.fwbox{text-align:center;color:#9ca3af;font-size:13px;margin:-6px 0 12px}
.fwbox b{color:#ffd146}
.otabtn{margin:8px 6px 4px 0;padding:8px 14px;border-radius:6px;border:1px solid #ffd146;background:#ffd146;color:#1b1b1b;font-weight:bold;cursor:pointer}
.otabtn:disabled{opacity:.6;cursor:default}
.fwnew{margin-top:6px;padding:8px 10px;border-radius:6px;background:#3a2410;border:1px solid #7a4a12;color:#ffcf8a}
.fwnew a{color:#ffd146;font-weight:700}
.btn{display:block;padding:12px 14px;border-radius:8px;background:#0f3460;color:#eee;font-weight:600;text-decoration:none;text-align:center}
.btn:hover{background:#16478a}
.small{font-size:12px;color:#9ca3af;margin-top:10px;text-align:center}
h2{color:#8ab4f8;font-size:15px;margin:0 0 10px;border-left:3px solid #8ab4f8;padding-left:8px}
.row input{flex:1;min-width:120px;padding:8px 10px;border:1px solid #333;border-radius:4px;background:#0f3460;color:#eee;font-size:14px}
.featinfo{flex:0 0 20px;width:20px;height:20px;border-radius:50%;background:#0f3460;color:#8ab4f8;text-align:center;line-height:20px;font-size:13px;font-weight:bold;cursor:pointer;margin-left:8px;margin-right:8px}
#featInfoBackdrop{pointer-events:none}
#featInfoBackdrop .help-box{pointer-events:auto}
.btn-row{display:flex;gap:10px;justify-content:center;margin:14px 0 4px;flex-wrap:wrap}
.hbtn{padding:12px 20px;border:none;border-radius:6px;font-size:13px;font-weight:bold;cursor:pointer}
.desc{font-size:12px;color:#aaa;margin-bottom:8px}
body{position:relative}
#pageLoadingOverlay{position:fixed;inset:0;background:#1a1a2e;color:#eee;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:16px;font-weight:600;z-index:99999;text-align:center;padding:20px;gap:14px}
#pageLoadingOverlay .pgspin{width:34px;height:34px;border:4px solid #333;border-top-color:#8ab4f8;border-radius:50%;animation:pgspin .8s linear infinite}
@keyframes pgspin{to{transform:rotate(360deg)}}
</style>
</head>
<body>
<div id="otaPop" style="display:none;position:fixed;top:0;left:0;right:0;bottom:0;z-index:100000;background:#b00020;color:#fff;align-items:center;justify-content:center;text-align:center;font-weight:700;font-size:24px;line-height:1.4;padding:24px"><div id="otaPopTxt"></div></div>
<div id="pageLoadingOverlay"><div class="pgspin"></div><div data-i18n="loading_text">Chargement en cours...</div></div>
<select id="langSelect" onchange="setLang(this.value)"><option value="fr">FR</option><option value="en">EN</option><option value="es">ES</option></select>
<span id="helpLink" onclick="showHelpModal()" data-i18n="help_link">Aide</span>
<div id="helpBackdrop" class="help-backdrop" onclick="if(event.target===this)closeHelpModal()">
<div class="help-box">
<button class="help-close" onclick="closeHelpModal()">&times;</button>
<h2 data-i18n="help_title">Bienvenue</h2>
<p data-i18n="help_intro"></p>
<h3 data-i18n="help_checklist_title"></h3>
<ul>
<li data-i18n="help_check_ip"></li>
<li data-i18n="help_check_playlist"></li>
<li data-i18n="help_check_wifi"></li>
</ul>
<p id="helpUrlReminder"></p>
<h3 data-i18n="help_features_title"></h3>
<ul>
<li data-i18n="help_feat_playlists"></li>
<li data-i18n="help_feat_clock"></li>
<li data-i18n="help_feat_display"></li>
<li data-i18n="help_feat_network"></li>
</ul>
</div>
</div>
<div class="topnav">
<a href="/" onclick="showPageLoadingOverlay()" data-i18n="nav_home">&#x1F3E0; Accueil</a>
<a href="/config/settings" onclick="showPageLoadingOverlay()" class="active" data-i18n="nav_settings">&#x2699; R&eacute;glages</a>
<a href="/config/basic" onclick="showPageLoadingOverlay()" data-i18n="nav_basic">&#x1F4A1; Affichage</a>
<a href="/config/playlist" onclick="showPageLoadingOverlay()" data-i18n="nav_playlist">&#x1F4BF; Playlist</a>
<a href="/config/network" onclick="showPageLoadingOverlay()" data-i18n="nav_network">&#x1F4F6; Wi-Fi</a>
<a href="/config/widgets" onclick="showPageLoadingOverlay()" data-i18n="nav_deco">&#x2728; Widgets &amp; Horloge</a>
<a href="/config/media" onclick="showPageLoadingOverlay()" data-i18n="nav_media">&#x1F4BF; M&eacute;dias</a>
<a href="/config/button" onclick="showPageLoadingOverlay()" data-i18n="nav_button">&#x1F518; Bouton</a>
</div>
<h1 data-i18n="h1">R&eacute;glages</h1>
<div class="fwbox"><span data-i18n="fw_label">Firmware</span> <b id="fwCur"></b><div id="fwNew" class="fwnew" style="display:none"></div><div id="scrNew" class="fwnew" style="display:none"></div></div>
<div class="section">
<h2 data-i18n="sec_display">&#x1F4A1; Affichage</h2>
<div class="row"><label for="brightness" data-i18n="lbl_brightness">Luminosit&eacute; (%)</label><input id="brightness" type="range" min="0" max="100" value="50" oninput="onBrightnessInput(this)" onchange="sendBrightness(this.value,true)"><span id="bval" style="margin-left:8px;color:#ffd146;min-width:24px">50</span></div>
<div class="desc" data-i18n="desc_brightness_live" style="text-align:center;margin-left:150px;margin-top:-4px">&#x1F4A1; Aper&ccedil;u appliqu&eacute; en direct sur l'&eacute;cran DMD.</div>
<div class="row"><label data-i18n="bs_label">Planificateur</label><span class="featinfo" style="visibility:hidden">?</span><input id="bright_sched_on" type="checkbox"><a class="hbtn" href="/config/brightness" onclick="showPageLoadingOverlay()" data-i18n="bs_open" style="background:#0f3460;color:#eee;text-decoration:none;margin-left:14px">Configurer</a></div>
<div class="row"><label data-i18n="lbl_silent_boot">D&eacute;marrage silencieux</label><span class="featinfo" onmouseenter="showFeatInfo('silent_boot')" onmouseleave="closeFeatInfo()">?</span><input id="silent_boot" type="checkbox"></div>
<!-- Option Pinball (VPX) : SANS redemarrage du DMD au lancement d'une table (mode en place, depuis firmware v217) ; seul l'activation de l'option demande un redemarrage (setupVpinballDmd() ne s'execute qu'au boot). Sortie : fin de partie (endgame) ou 5 s sans image. v230 : cocher l'option = AUTORISE le script Recalbox dmd_vpx_config a modifier VPinballX-configgen.ini (la bulle "?" l'annonce en FR/EN/ES) ; l'etat est envoye a la Recalbox dans FEATURES (vpinball_dmd=0|1). -->
<div class="row"><label data-i18n="lbl_vpinball">Mode Pinball (VPX)</label><span class="featinfo" onmouseenter="showFeatInfo('vpinball')" onmouseleave="closeFeatInfo()">?</span><input id="feat_vpinball_dmd" type="checkbox"></div>
<!-- v72 : fenetre RA (prototype) : les alertes RetroAchievements rendues par EmulationStation (badge + titre) s'affichent sur le DMD en mode normal. Redemarrage requis. -->
<div class="row"><label data-i18n="lbl_ra_window">Alertes RetroAchievements d'ES</label><span class="featinfo" onmouseenter="showFeatInfo('ra_window')" onmouseleave="closeFeatInfo()">?</span><input id="feat_ra_window" type="checkbox"></div>
<small id="es_dmd_status" hidden></small>
</div>
<!-- v66 / v75 : Mode Recalbox natif (redemarrage requis), dans sa PROPRE section : il desactive TOUTES les fonctions du firmware, l'ecran est pilote par la Recalbox seule. Les autres cases gardent leur valeur (grisees, jamais decochees). -->
<div class="section" id="nativeSection">
<h2 data-i18n="sec_native">&#x1F5A5; Mode Recalbox natif</h2>
<div class="row"><label data-i18n="lbl_native">Mode Recalbox natif</label><span class="featinfo" onmouseenter="showFeatInfo('native')" onmouseleave="closeFeatInfo()">?</span><input id="recalbox_native_mode" type="checkbox"></div>
</div>
<div class="btn-row">
<button type="button" class="hbtn btn-save" onclick="saveDisplay(false)" data-i18n="btn_save">&#x1F4BE; Enregistrer</button>
<button type="button" class="hbtn btn-reboot" onclick="saveDisplay(true)" data-i18n="btn_save_reboot">&#x1F504; Enreg. &amp; Red&eacute;marrer</button>
<button type="button" class="hbtn" style="background:#2d6a4f;color:#fff" onclick="cfgResume()" data-i18n="btn_resume">&#x25B6; Reprendre DMD</button>
</div>
<div id="featInfoBackdrop" class="help-backdrop">
<div class="help-box" onmouseenter="cancelCloseFeatInfo()" onmouseleave="closeFeatInfo()">
<button class="help-close" onclick="closeFeatInfo()">&times;</button>
<h2 id="featInfoTitle"></h2>
<p id="featInfoBody" style="white-space:pre-line"></p>
</div>
</div>
<div id="msg" class="msg"></div>
<script>
const HELP_I18N=window.CFG_HELP;
const MENU_I18N={
fr:{title:'RecalBox DMD - Réglages',h1:'Réglages',sec_display:'&#x1F4A1; Affichage',lbl_brightness:'Luminosité (%)',desc_brightness_live:'&#x1F4A1; Aperçu appliqué en direct sur l\'écran DMD.',lbl_silent_boot:'Démarrage silencieux',lbl_vpinball:'Mode Pinball (VPX)',es1:'✅ ES connecté',es0:'⚠️ ES non vu : succès en texte (ZeDMD WiFi ?)',lbl_ra_window:'Alertes RetroAchievements d\'ES (expérimental)',sec_native:'&#x1F5A5; Mode Recalbox natif',lbl_native:'Mode Recalbox natif',confirm_native:'Le mode Recalbox natif DESACTIVE toutes les fonctions de ce firmware (playlist, hi-scores, infos, RetroAchievements, horloge, commandes des scripts) : l\'ecran sera pilote uniquement par la Recalbox. Seuls la page web, le WiFi et la mise a jour restent actifs. Redemarrage necessaire pour appliquer. Continuer ?',msg_saved:'Enregistré',msg_rebooting:'Redémarrage...',fw_label:'Firmware',fw_new:'&#x2B06; Nouvelle version disponible : v{v}',fw_upd:'Mettre à jour',fw_usb:'ou par USB (Web Installer)',fw_ota_btn:'Mettre à jour maintenant (Wi-Fi)',ota_running:'Mise à jour en cours (environ 2 min). L\'écran du DMD s\'éteint un moment : ne coupez pas l\'alimentation.',ota_popup:'ÉCRAN DU DMD ÉTEINT<br><br>NE PAS DÉBRANCHER<br><br>Mise à jour en cours…',ota_ok:'Mis à jour en v{v}. La page se recharge…',ota_uptodate:'Le DMD est déjà à jour.',ota_fail:'Échec de la mise à jour ({e}). Le DMD a gardé son ancien firmware.',ota_timeout:'Le DMD ne répond plus après 6 minutes. Vérifiez-le (alimentation, Wi-Fi) avant de réessayer.',scr_new:'&#x2B06; Scripts Recalbox à mettre à jour : lancez l\'application RecalBoxDMD_toolkit sur PC et faites un Mode 9, puis redémarrez la Recalbox.',scr_dl:'Télécharger RecalBoxDMD_toolkit',...HELP_I18N.fr},
en:{title:'RecalBox DMD - Settings',h1:'Settings',sec_display:'&#x1F4A1; Display',lbl_brightness:'Brightness (%)',desc_brightness_live:'&#x1F4A1; Live preview applied directly on the DMD screen.',lbl_silent_boot:'Silent boot',lbl_vpinball:'Pinball mode (VPX)',es1:'✅ ES connected',es0:'⚠️ ES not seen: achievements as text (ZeDMD WiFi?)',lbl_ra_window:'ES RetroAchievements alerts (experimental)',sec_native:'&#x1F5A5; Native Recalbox mode',lbl_native:'Native Recalbox mode',confirm_native:'Native Recalbox mode DISABLES every feature of this firmware (playlist, high scores, info screens, RetroAchievements, clock, script commands): the screen will be driven by Recalbox only. Only the web page, WiFi and updates stay active. A reboot is needed to apply. Continue?',msg_saved:'Saved',msg_rebooting:'Rebooting...',fw_label:'Firmware',fw_new:'&#x2B06; New version available: v{v}',fw_upd:'Update',fw_usb:'or via USB (Web Installer)',fw_ota_btn:'Update now (Wi-Fi)',ota_running:'Update in progress (about 2 min). The DMD screen goes dark for a while: do not unplug the power.',ota_popup:'DMD SCREEN OFF<br><br>DO NOT UNPLUG<br><br>Update in progress…',ota_ok:'Updated to v{v}. Reloading the page…',ota_uptodate:'The DMD is already up to date.',ota_fail:'Update failed ({e}). The DMD kept its previous firmware.',ota_timeout:'The DMD has not answered for 6 minutes. Check it (power, Wi-Fi) before trying again.',scr_new:'&#x2B06; Recalbox scripts need updating: run the RecalBoxDMD_toolkit application on PC and do a Mode 9, then restart the Recalbox.',scr_dl:'Download RecalBoxDMD_toolkit',...HELP_I18N.en},
es:{title:'RecalBox DMD - Ajustes',h1:'Ajustes',sec_display:'&#x1F4A1; Pantalla',lbl_brightness:'Brillo (%)',desc_brightness_live:'&#x1F4A1; Vista previa aplicada en directo en la pantalla DMD.',lbl_silent_boot:'Arranque silencioso',lbl_vpinball:'Modo Pinball (VPX)',es1:'✅ ES conectado',es0:'⚠️ ES no visto: logros en texto (¿ZeDMD WiFi?)',lbl_ra_window:'Alertas RetroAchievements de ES (experimental)',sec_native:'&#x1F5A5; Modo Recalbox nativo',lbl_native:'Modo Recalbox nativo',confirm_native:'El modo Recalbox nativo DESACTIVA todas las funciones de este firmware (playlist, puntuaciones, informacion, RetroAchievements, reloj, comandos de scripts): la pantalla sera controlada solo por Recalbox. Solo siguen activos la pagina web, el WiFi y las actualizaciones. Hace falta reiniciar. Continuar?',msg_saved:'Guardado',msg_rebooting:'Reiniciando...',fw_label:'Firmware',fw_new:'&#x2B06; Nueva versión disponible: v{v}',fw_upd:'Actualizar',fw_usb:'o por USB (Web Installer)',fw_ota_btn:'Actualizar ahora (Wi-Fi)',ota_running:'Actualización en curso (unos 2 min). La pantalla del DMD se apaga un rato: no corte la alimentación.',ota_popup:'PANTALLA DEL DMD APAGADA<br><br>NO DESENCHUFAR<br><br>Actualización en curso…',ota_ok:'Actualizado a v{v}. Recargando la página…',ota_uptodate:'El DMD ya está actualizado.',ota_fail:'Error en la actualización ({e}). El DMD conserva su firmware anterior.',ota_timeout:'El DMD no responde desde hace 6 minutos. Revíselo (alimentación, Wi-Fi) antes de reintentar.',scr_new:'&#x2B06; Hay que actualizar los scripts de Recalbox: ejecute la aplicación RecalBoxDMD_toolkit en el PC y haga un Modo 9, luego reinicie la Recalbox.',scr_dl:'Descargar RecalBoxDMD_toolkit',...HELP_I18N.es}
};
let currentLang='fr';
// Overlay "Chargement en cours..." (2026-08-05, demande utilisateur :
// ~3s d'attente sur mobile avant affichage, impression de plantage/envie
// de F5). Present des le tout premier octet du <body> (avant tout script)
// donc visible des que le navigateur commence a peindre la page, meme si
// le reste du transfert (page + donnees /lang, /load) prend encore du
// temps -- masque via hidePageLoadingOverlay(), appelee en toute fin de
// la chaine de bootstrap (succes ET echec, voir .finally() plus bas).
function showPageLoadingOverlay(){var el=document.getElementById('pageLoadingOverlay');if(el)el.style.display='flex';}
function hidePageLoadingOverlay(){var el=document.getElementById('pageLoadingOverlay');if(el)el.style.display='none';}
function tr(k){return (MENU_I18N[currentLang]&&MENU_I18N[currentLang][k])||(window.CFG_I18N&&CFG_I18N[currentLang]&&CFG_I18N[currentLang][k])||MENU_I18N.fr[k]||(window.CFG_I18N&&CFG_I18N.fr&&CFG_I18N.fr[k])||k;}
function applyLang(backendLang){
  const stored=localStorage.getItem('dmd_lang');
  if(stored&&MENU_I18N[stored]){currentLang=stored;}
  else if(backendLang&&MENU_I18N[backendLang]){currentLang=backendLang;}
  else{const nav=(navigator.language||'').substring(0,2);currentLang=MENU_I18N[nav]?nav:'fr';}
  document.documentElement.lang=currentLang;
  document.title=tr('title');
  document.querySelectorAll('[data-i18n]').forEach(function(el){el.innerHTML=tr(el.dataset.i18n);});
  document.getElementById('langSelect').value=currentLang;
  renderFw();
}
function setLang(code){
  localStorage.setItem('dmd_lang',code);
  applyLang();
  fetch('/save-language',{method:'POST',body:'language='+code,headers:{'Content-Type':'application/x-www-form-urlencoded'}}).catch(function(){});
}
// v69 -- brouillon PARTAGE : tous les reglages modifies sur n'importe quelle page restent en attente (localStorage) et sont envoyes ENSEMBLE par n'importe quel bouton
// Enregistrer / Enreg. & Redemarrer, de n'importe quelle page. Pour QUITTER (Reprendre DMD / Redemarrer) avec des reglages non enregistres, une boite de dialogue le signale et
// propose Enregistrer / Quitter quand meme (confirmLeave). Aucune alerte ailleurs : naviguer entre les pages ou fermer l'onglet reste libre.
const DMD_DRAFT_KEYS=['dmd_draft_home','dmd_draft_basic','dmd_draft_playlist','dmd_draft_network','dmd_draft_clock','dmd_draft_widgets'];
function anyDraft(){try{return DMD_DRAFT_KEYS.some(function(k){return localStorage.getItem(k)!==null;});}catch(e){return false;}}
function allBody(own){const p=new URLSearchParams();DMD_DRAFT_KEYS.forEach(function(k){try{const raw=localStorage.getItem(k);if(!raw)return;const o=JSON.parse(raw);Object.keys(o).forEach(function(id){const v=o[id];if((v===''&&!/^(clk_anim_|clk_digit_|deco_ev_)/.test(id))||v===undefined||v===null)return;if(/^(wifi_|bluetooth_)/.test(id))return;p.set(id,(typeof v==='boolean')?(v?'1':'0'):String(v));});}catch(e){}});if(own)own.forEach(function(v,k){p.set(k,v);});return p;}
function clearAllDrafts(){DMD_DRAFT_KEYS.forEach(function(k){try{localStorage.removeItem(k);}catch(e){}});}
// Boite de dialogue de SORTIE (Reprendre DMD / Redemarrer) : s'il reste des reglages non enregistres, elle l'indique et propose Enregistrer / Quitter quand meme (+ Annuler pour rester). Rien ne s'affiche sinon.
let _leaveBox=null;
function saveAllNow(){if(typeof saveConfig==='function')return Promise.resolve(saveConfig());const f=(typeof queuedFetch==='function')?queuedFetch:fetch;return f('/save',{method:'POST',body:allBody(null),headers:{'Content-Type':'application/x-www-form-urlencoded'}}).then(function(r){return r.text();}).then(function(x){if(x.includes('OK'))clearAllDrafts();}).catch(function(){});}
function confirmLeave(proceed){
  if(!anyDraft()){proceed(false);return;}
  const T={fr:{m:"Des modifications ne sont pas enregistrées.",s:"Enregistrer",q:"Quitter quand même",c:"Annuler"},en:{m:"Some changes are not saved.",s:"Save",q:"Leave anyway",c:"Cancel"},es:{m:"Hay cambios sin guardar.",s:"Guardar",q:"Salir de todos modos",c:"Cancelar"}};
  const L=T[document.documentElement.lang]||T.fr;
  if(_leaveBox){_leaveBox.remove();_leaveBox=null;}
  const ov=document.createElement('div');ov.style.cssText='position:fixed;left:0;top:0;right:0;bottom:0;z-index:100;background:rgba(0,0,0,.65);display:flex;align-items:center;justify-content:center;padding:16px';
  const bx=document.createElement('div');bx.style.cssText='background:#1a1a2e;color:#fff;border:2px solid #ffd146;border-radius:10px;padding:18px 20px;max-width:420px;width:100%;text-align:center;font-size:15px';
  const mt=document.createElement('div');mt.textContent=L.m;mt.style.cssText='margin-bottom:14px;font-weight:bold';bx.appendChild(mt);
  const row=document.createElement('div');row.style.cssText='display:flex;gap:10px;justify-content:center;flex-wrap:wrap';
  const close=function(){ov.remove();_leaveBox=null;};
  const mk=function(txt,css,fn){const x=document.createElement('button');x.type='button';x.textContent=txt;x.style.cssText='cursor:pointer;border-radius:6px;padding:8px 14px;font-size:14px;'+css;x.onclick=fn;row.appendChild(x);return x;};
  mk(L.s,'border:0;background:#ffd146;color:#1a1a2e;font-weight:bold',function(){close();saveAllNow().then(function(){if(!anyDraft())proceed(false);});});
  mk(L.q,'border:1px solid #fff;background:transparent;color:#fff',function(){close();clearAllDrafts();if(typeof _formDirty!=='undefined')_formDirty=false;proceed(true);});
  mk(L.c,'border:0;background:transparent;color:#aaa;text-decoration:underline',close);
  bx.appendChild(row);ov.appendChild(bx);document.body.appendChild(ov);_leaveBox=ov;
}
const HOME_DRAFT_KEY='dmd_draft_home';
function saveHomeDraft(){try{localStorage.setItem(HOME_DRAFT_KEY,JSON.stringify({brightness:document.getElementById('brightness').value,info:document.getElementById('silent_boot').checked?'0':'1',feat_vpinball_dmd:document.getElementById('feat_vpinball_dmd').checked?'1':'0',recalbox_native_mode:(document.getElementById('recalbox_native_mode')||{}).checked?'1':'0',feat_ra_window:(document.getElementById('feat_ra_window')||{}).checked?'1':'0',bright_sched_on:(document.getElementById('bright_sched_on')||{}).checked?'1':'0'}));}catch(e){}}
function loadHomeDraft(){try{const raw=localStorage.getItem(HOME_DRAFT_KEY);return raw?JSON.parse(raw):null;}catch(e){return null;}}
// Cadre "Affichage" (luminosite / demarrage silencieux / mode pinball) --
// copie depuis la page /config/basic (voir ses fonctions du meme nom).
const HOME_INFO_I18N={
fr:{
  silent_boot:{t:'Demarrage silencieux',b:'Active : au demarrage, le DMD affiche uniquement le titre/logo, sans details techniques. Desactive (par defaut) : affiche aussi l\'adresse IP detectee, la synchronisation de l\'heure, etc. -- utile pour diagnostiquer un probleme de connexion au demarrage.'},
  ra_window:{t:'Alertes RetroAchievements d\'ES',b:'Affiche sur ce DMD l\'alerte de succes dessinee par EmulationStation. Regler dans Recalbox dmd.zedmd.wifi = IP de ce DMD, puis redemarrer DMD et Recalbox. Tant qu\'ES ne s\'est pas connecte, le succes s\'affiche en texte. Pendant Pinball, seulement en partie vpinball. Experimental.'},
  native:{t:'Mode Recalbox natif',b:'Active : le DMD n\'execute plus AUCUNE de ses fonctions (playlist, hi-scores, infos, RetroAchievements, horloge, scripts) et devient un simple afficheur pilote par la Recalbox elle-meme (EmulationStation / libdmdutil, protocole ZeDMD-WiFi). Seuls la page web, le WiFi et la mise a jour restent actifs. Redemarrage necessaire. Pour revenir au mode normal : decochez puis redemarrez.'},
  vpinball:{t:'Mode Pinball (VPX)',b:'Active : le DMD affiche en direct l\'ecran DMD des tables Visual Pinball (VPX) lancees depuis Recalbox, comme un ZeDMD-WiFi (a declarer cote Recalbox : plugin DMDUtil, ZeDMDWiFiAddr = IP de ce DMD).\n\nAucun redemarrage du DMD au lancement d\'une table : l\'image de la table s\'affiche directement, et le DMD reprend son fonctionnement normal tout seul a la fin de la partie (ou environ 5 s apres l\'arret de l\'image). Pendant la table, la playlist et les ecrans Recalbox sont suspendus. Desactive (par defaut) : aucun changement de comportement. Effet au prochain redemarrage du DMD (bouton Enreg. & Redemarrer).\n\nATTENTION : cocher cette option autorise un script de la Recalbox a MODIFIER automatiquement le fichier de configuration de Visual Pinball (VPinballX-configgen.ini : plugins DMDUtil/ZeDMD WiFi et AlphaDMD), au demarrage de la Recalbox et apres chaque partie. Decochee, le script est inactif et aucun fichier de la Recalbox n\'est touche.'}
},
en:{
  silent_boot:{t:'Silent boot',b:'Enabled: on startup, the DMD shows only the title/logo, no technical details. Disabled (default): also shows the detected IP address, time sync, etc. -- useful to diagnose a connection issue at startup.'},
  ra_window:{t:'ES RetroAchievements alerts',b:'Shows EmulationStation\'s achievement alert on this DMD. In Recalbox set dmd.zedmd.wifi = this DMD\'s IP, then reboot DMD and Recalbox. Until ES has connected, achievements show as text. With Pinball, only during a vpinball game. Experimental.'},
  native:{t:'Native Recalbox mode',b:'Enabled: the DMD runs NONE of its own features (playlist, high scores, info screens, RetroAchievements, clock, scripts) and becomes a plain display driven by Recalbox itself (EmulationStation / libdmdutil, ZeDMD-WiFi protocol). Only the web page, WiFi and updates stay active. A reboot is needed. To go back to normal mode: untick, then reboot.'},
  vpinball:{t:'Pinball mode (VPX)',b:'Enabled: the DMD shows the live DMD screen of Visual Pinball (VPX) tables launched from Recalbox, like a ZeDMD-WiFi (set up on the Recalbox side: DMDUtil plugin, ZeDMDWiFiAddr = this DMD\'s IP).\n\nNo DMD reboot when a table starts: the table image is shown right away, and the DMD goes back to normal operation by itself when the game ends (or about 5 s after the table stops sending frames). While a table is running, the playlist and Recalbox screens are suspended. Disabled (default): no change in behavior. Takes effect at the next DMD reboot (Save & Reboot button).\n\nWARNING: ticking this option allows a Recalbox script to AUTOMATICALLY MODIFY the Visual Pinball configuration file (VPinballX-configgen.ini: DMDUtil/ZeDMD WiFi and AlphaDMD plugins), at Recalbox startup and after each game. Unticked, the script does nothing and no Recalbox file is touched.'}
},
es:{
  silent_boot:{t:'Inicio silencioso',b:'Activado: al arrancar, el DMD muestra solo el titulo/logo, sin detalles tecnicos. Desactivado (por defecto): tambien muestra la IP detectada, la sincronizacion horaria, etc. -- util para diagnosticar un problema de conexion al arrancar.'},
  ra_window:{t:'Alertas RetroAchievements de ES',b:'Muestra en este DMD la alerta de logro de EmulationStation. En Recalbox pon dmd.zedmd.wifi = IP de este DMD y reinicia DMD y Recalbox. Mientras ES no se conecte, el logro se muestra como texto. Con Pinball, solo en partidas vpinball. Experimental.'},
  native:{t:'Modo Recalbox nativo',b:'Activado: el DMD no ejecuta NINGUNA de sus funciones (playlist, puntuaciones, informacion, RetroAchievements, reloj, scripts) y pasa a ser una simple pantalla controlada por la propia Recalbox (EmulationStation / libdmdutil, protocolo ZeDMD-WiFi). Solo siguen activos la pagina web, el WiFi y las actualizaciones. Hace falta reiniciar. Para volver al modo normal: desmarque y reinicie.'},
  vpinball:{t:'Modo Pinball (VPX)',b:'Activado: el DMD muestra en directo la pantalla DMD de las mesas de Visual Pinball (VPX) lanzadas desde Recalbox, como un ZeDMD-WiFi (a configurar en Recalbox: plugin DMDUtil, ZeDMDWiFiAddr = IP de este DMD).\n\nSin reinicio del DMD al lanzar una mesa: la imagen de la mesa se muestra directamente, y el DMD vuelve solo al funcionamiento normal al terminar la partida (o unos 5 s despues de que la mesa deje de enviar imagen). Mientras corre una mesa, la playlist y las pantallas de Recalbox quedan suspendidas. Desactivado (por defecto): sin cambios de comportamiento. Efecto en el proximo reinicio del DMD (boton Guardar y reiniciar).\n\nATENCION: marcar esta opcion permite que un script de la Recalbox MODIFIQUE automaticamente el archivo de configuracion de Visual Pinball (VPinballX-configgen.ini: plugins DMDUtil/ZeDMD WiFi y AlphaDMD), al arrancar la Recalbox y despues de cada partida. Sin marcar, el script no hace nada y no se toca ningun archivo de la Recalbox.'}
}
};
let _featInfoCloseTimer=null;
function showFeatInfo(key){
  if(_featInfoCloseTimer){clearTimeout(_featInfoCloseTimer);_featInfoCloseTimer=null;}
  const d=(HOME_INFO_I18N[currentLang]&&HOME_INFO_I18N[currentLang][key])||HOME_INFO_I18N.fr[key];
  if(!d)return;
  document.getElementById('featInfoTitle').textContent=d.t;
  document.getElementById('featInfoBody').textContent=d.b;
  document.getElementById('featInfoBackdrop').classList.add('show');
}
function closeFeatInfo(){
  if(_featInfoCloseTimer)clearTimeout(_featInfoCloseTimer);
  _featInfoCloseTimer=setTimeout(function(){document.getElementById('featInfoBackdrop').classList.remove('show');},200);
}
function cancelCloseFeatInfo(){if(_featInfoCloseTimer){clearTimeout(_featInfoCloseTimer);_featInfoCloseTimer=null;}}
function showMsgLocal(txt,ok){const el=document.getElementById('msg');el.textContent=txt;el.className='msg '+(ok?'ok':'err');el.style.display='block';if(window._msgTimer)clearTimeout(window._msgTimer);window._msgTimer=setTimeout(function(){el.style.display='none';},5000);}
function stripAccents(s){return s.normalize('NFD').replace(new RegExp('['+String.fromCharCode(768)+'-'+String.fromCharCode(879)+']','g'),'').replace(/[^ -~]/g,'?');}
// Comme showMsg() des autres pages : affiche AUSSI le message sur la 2e ligne du DMD (/dmd-pause).
function showMsg(txt,ok){showMsgLocal(txt,ok);fetch('/dmd-pause',{method:'POST',body:new URLSearchParams({msg:stripAccents(txt),color:ok?'1':'2'}),headers:{'Content-Type':'application/x-www-form-urlencoded'}}).catch(function(){});}
let _brightnessLastSentMs=0;
function sendBrightness(val,force){
  const now=Date.now();
  if(!force&&(now-_brightnessLastSentMs)<120)return;
  _brightnessLastSentMs=now;
  fetch('/set-brightness',{method:'POST',body:new URLSearchParams({value:val}),headers:{'Content-Type':'application/x-www-form-urlencoded'}}).catch(function(){});
}
function onBrightnessInput(el){document.getElementById('bval').textContent=el.value;sendBrightness(el.value,false);}
function fetchTimeout(u,o,ms){const c=new AbortController();const t=setTimeout(function(){c.abort();},ms);return fetch(u,Object.assign({},o,{signal:c.signal})).finally(function(){clearTimeout(t);});}
let _mu='',_iu='',_tk='',_fwCur='',_fwLatest='',_fwChecked=false,_scrCur='',_scrLatest='',_rbAge=0,_otaBusy=false;
// v72 -- mise a jour OTA : le DMD redemarre en mode mise a jour (ecran eteint ~1 min), telecharge depuis GitHub, redemarre ; la page attend son retour et lit ota_last.
function otaPop(on){var p=document.getElementById('otaPop');if(!p)return;if(on){document.getElementById('otaPopTxt').innerHTML=tr('ota_popup');p.style.display='flex';}else{p.style.display='none';}}
function startOta(){
  var b=document.getElementById('otaBtn'),st=document.getElementById('otaState');
  if(!b||_otaBusy)return;
  _otaBusy=true;b.disabled=true;st.textContent=tr('ota_running');otaPop(true);
  fetch('/ota/start?lang='+encodeURIComponent(currentLang),{method:'POST'}).catch(function(){});
  var t0=Date.now();
  function done(txt){_otaBusy=false;otaPop(false);st.textContent=txt;}
  function poll(){
    setTimeout(function(){
      if(Date.now()-t0>360000){done(tr('ota_timeout'));b.disabled=false;return;}
      fetchTimeout('/load?_='+Date.now(),{cache:'no-store'},4000).then(function(r){return r.json();}).then(function(d){
        var o=String(d.ota_last||'');
        if(o===''||o==='en-cours'){poll();return;}
        if(o.indexOf('ok:deja')===0){done(tr('ota_uptodate'));return;}
        if(o.indexOf('ok:')===0){done(tr('ota_ok').replace('{v}',o.substring(3)));setTimeout(function(){location.reload();},4000);return;}
        done(tr('ota_fail').replace('{e}',o.replace(/^echec:/,'')));b.disabled=false;
      }).catch(poll);
    },3000);
  }
  poll();
}
function vnum(s){var m=/^(\d+)\.(\d+)$/.exec(s||'');return m?parseInt(m[1],10)*100+parseInt(m[2],10):0;}
function renderFw(){
  var cur=document.getElementById('fwCur'),nw=document.getElementById('fwNew');
  if(!cur||!nw)return;
  cur.textContent=_fwCur?('v'+_fwCur):'';
  var sn=document.getElementById('scrNew');
  var fwNewer=vnum(_fwCur)>0&&vnum(_fwLatest)>vnum(_fwCur);
  if(_otaBusy)return;
  if(fwNewer){nw.innerHTML=tr('fw_new').replace('{v}',_fwLatest)+'<br><button type="button" id="otaBtn" class="otabtn" onclick="startOta()">'+tr('fw_ota_btn')+'</button><a href="'+_iu+'" target="_blank" rel="noopener">'+tr('fw_usb')+'</a><div id="otaState"></div>'+'<br>'+cfgNotes(_fwLatest);nw.style.display='block';}
  else{nw.style.display='none';}
  // scripts Recalbox : version annoncee par dmd_udp_resync (vide = anciens scripts si la Recalbox parle depuis >= 90 s, sinon inconnue -> pas d'avis) ; avis independant du firmware (la consigne Mode 9 n'apparait que si les scripts publies sont plus recents)
  var latest=parseInt(_scrLatest,10)||0,have=_scrCur!==''?parseInt(_scrCur,10):(_rbAge>=90?0:-1);
  if(sn){if(latest>0&&have>=0&&have<latest){sn.innerHTML=tr('scr_new')+' &ndash; <a href="'+cfgTk(_tk)+'" target="_blank" rel="noopener">'+tr('scr_dl')+'</a> &ndash; '+cfgNotes('',latest,_tk);sn.style.display='block';}else{sn.style.display='none';}}
}
function checkFwOnline(){
  if(_fwChecked||!_fwCur)return;
  _fwChecked=true;
  fetchTimeout(_mu,{cache:'no-store'},6000).then(function(r){return r.json();}).then(function(m){_fwLatest=String((m&&(self._cfgPi&&m.pi||m.version))||'');_scrLatest=String((m&&m.scripts)||'');_tk=String((m&&m.toolkit)||'');renderFw();}).catch(function(){});
}
function loadDisplay(){
  return fetchTimeout('/load',{},45000).catch(function(){return fetchTimeout('/load',{},45000);}).then(function(r){return r.json();}).then(function(d){
    const hd=loadHomeDraft();
    const hv=function(k,dv){return (hd&&hd[k]!==undefined&&hd[k]!=='')?hd[k]:dv;};
    const b=Math.max(0,Math.min(100,parseInt(hv('brightness',d.brightness||50),10)));
    document.getElementById('brightness').value=b;
    document.getElementById('bval').textContent=b;
    document.getElementById('silent_boot').checked=(hv('info',d.info)==='0');
    document.getElementById('bright_sched_on').checked=(hv('bright_sched_on',d.bright_sched_on)==='1');
    document.getElementById('feat_vpinball_dmd').checked=(hv('feat_vpinball_dmd',d.feat_vpinball_dmd)==='1');
    document.getElementById('recalbox_native_mode').checked=(hv('recalbox_native_mode',d.recalbox_native_mode)==='1');window._nativeInit=(d.recalbox_native_mode==='1');
    document.getElementById('feat_ra_window').checked=(hv('feat_ra_window',d.feat_ra_window)==='1');
    var es=document.getElementById('es_dmd_status'),ek=d.es_dmd_seen==='1'?'es1':'es0';es.dataset.i18n=ek;es.textContent=tr(ek);es.hidden=d.feat_ra_window!=='1';
    _mu=String(d.fw_mu||'');_iu=String(d.fw_iu||'');_fwCur=String(d.fw_version||'');_scrCur=String(d.scripts_bundle||'');_rbAge=parseInt(d.rb_age||'0',10)||0;renderFw();checkFwOnline();
  }).catch(function(){showMsgLocal(tr('msg_net_error'),false);});
}
function saveDisplay(reboot){
  const nativeEl=document.getElementById('recalbox_native_mode');
  if(nativeEl.checked&&!window._nativeInit&&!confirm(tr('confirm_native'))){nativeEl.checked=false;return Promise.resolve();}
  showMsg(tr('msg_saving'),true);
  const body=allBody(new URLSearchParams({brightness:document.getElementById('brightness').value,info:document.getElementById('silent_boot').checked?'0':'1',feat_vpinball_dmd:document.getElementById('feat_vpinball_dmd').checked?'1':'0',recalbox_native_mode:nativeEl.checked?'1':'0',feat_ra_window:document.getElementById('feat_ra_window').checked?'1':'0',bright_sched_on:document.getElementById('bright_sched_on').checked?'1':'0'}));
  return fetch('/save',{method:'POST',body:body,headers:{'Content-Type':'application/x-www-form-urlencoded'}}).then(function(r){return r.text();}).then(function(t){
    if(!t.includes('OK')){showMsg(t,false);return;}
    clearAllDrafts();
    window._nativeInit=nativeEl.checked;
    if(reboot){showMsg(tr('msg_rebooting'),true);setTimeout(function(){fetch('/reboot').catch(function(){});},400);}
    else{showMsg(tr('msg_saved'),true);}
  }).catch(function(){showMsg(tr('msg_net_error'),false);});
}
['brightness','silent_boot','feat_vpinball_dmd','recalbox_native_mode','feat_ra_window','bright_sched_on'].forEach(function(id){var el=document.getElementById(id);if(el){el.addEventListener(id==='brightness'?'input':'change',saveHomeDraft);}});
fetch('/lang').then(function(r){return r.json();}).then(function(d){applyLang(d.language);if(d.first_boot==='1'&&!sessionStorage.getItem('dmd_help_seen')){sessionStorage.setItem('dmd_help_seen','1');showHelpModal();}}).catch(function(){applyLang();}).then(loadDisplay).finally(hidePageLoadingOverlay);
// Reprise auto a la fermeture -- ESSAYEE puis RETIREE (2026-07-29) :
// aucun moyen fiable de distinguer une vraie fermeture d'un simple
// rafraichissement de page (habitude trop ancree pour l'utilisateur, faux
// positifs trop frequents).
</script>
<script src="/native.js"></script>
</body>
</html>
)rawliteral";

static const char WEB_CONFIG_BASIC_HTML[] PROGMEM = R"rawliteral(
<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>RecalBox DMD - Affichage</title>
<link rel="stylesheet" href="/cfg.css?h=@@CFGCSS@@">
<link rel="icon" href="data:,">
<script src="/cfg.js?h=@@CFGJS@@" onerror="try{if(!sessionStorage.cfgR){sessionStorage.cfgR=1;location.reload();}}catch(e){}"></script>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Segoe UI',Tahoma,sans-serif;background:#1a1a2e;color:#eee;padding:16px;max-width:700px;margin:auto}
h2{color:#8ab4f8;font-size:15px;margin:0 0 10px;border-left:3px solid #8ab4f8;padding-left:8px}
.featcol{display:flex;align-items:center;gap:4px;font-size:12px;color:#ccc;margin-right:16px}
.featcol input[type=checkbox]{flex:0 0 18px;width:18px;height:18px;margin:0}
.featinfo{flex:0 0 20px;width:20px;height:20px;border-radius:50%;background:#0f3460;color:#8ab4f8;text-align:center;line-height:20px;font-size:13px;font-weight:bold;cursor:pointer;margin-left:8px;margin-right:8px}
#featInfoBackdrop{pointer-events:none}
#featInfoBackdrop .help-box{pointer-events:auto}
.btn-row{display:flex;gap:10px;justify-content:center;margin:18px 0;flex-wrap:wrap}
.btn{padding:12px 20px;border:none;border-radius:6px;font-size:13px;font-weight:bold;cursor:pointer}
.btn-resume{background:#2d6a4f;color:#fff}
.desc{font-size:12px;color:#aaa;margin-bottom:8px}
body{position:relative}
#pageLoadingOverlay{position:fixed;inset:0;background:#1a1a2e;color:#eee;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:16px;font-weight:600;z-index:99999;text-align:center;padding:20px;gap:14px}
#pageLoadingOverlay .pgspin{width:34px;height:34px;border:4px solid #333;border-top-color:#8ab4f8;border-radius:50%;animation:pgspin .8s linear infinite}
@keyframes pgspin{to{transform:rotate(360deg)}}
</style>
</head>
<body>
<div id="pageLoadingOverlay"><div class="pgspin"></div><div data-i18n="loading_text">Chargement en cours...</div></div>
<select id="langSelect" onchange="setLang(this.value)"><option value="fr">FR</option><option value="en">EN</option><option value="es">ES</option></select>
<span id="helpLink" onclick="showHelpModal()" data-i18n="help_link">Aide</span>
<div id="helpBackdrop" class="help-backdrop" onclick="if(event.target===this)closeHelpModal()">
<div class="help-box">
<button class="help-close" onclick="closeHelpModal()">&times;</button>
<h2 data-i18n="help_title">Bienvenue</h2>
<p data-i18n="help_intro"></p>
<h3 data-i18n="help_checklist_title"></h3>
<ul>
<li data-i18n="help_check_ip"></li>
<li data-i18n="help_check_playlist"></li>
<li data-i18n="help_check_wifi"></li>
</ul>
<p id="helpUrlReminder"></p>
<h3 data-i18n="help_features_title"></h3>
<ul>
<li data-i18n="help_feat_playlists"></li>
<li data-i18n="help_feat_clock"></li>
<li data-i18n="help_feat_display"></li>
<li data-i18n="help_feat_network"></li>
</ul>
</div>
</div>
<div class="topnav">
<a href="/" onclick="showPageLoadingOverlay()" data-i18n="nav_home">&#x1F3E0; Accueil</a>
<a href="/config/settings" onclick="showPageLoadingOverlay()" data-i18n="nav_settings">&#x2699; R&eacute;glages</a>
<a href="/config/basic" onclick="showPageLoadingOverlay()" class="active" data-i18n="nav_basic">&#x1F4A1; Affichage</a>
<a href="/config/playlist" onclick="showPageLoadingOverlay()" data-i18n="nav_playlist">&#x1F4BF; Playlist</a>
<a href="/config/network" onclick="showPageLoadingOverlay()" data-i18n="nav_network">&#x1F4F6; Wi-Fi</a>
<a href="/config/widgets" onclick="showPageLoadingOverlay()" data-i18n="nav_deco">&#x2728; Widgets &amp; Horloge</a>
<a href="/config/media" onclick="showPageLoadingOverlay()" data-i18n="nav_media">&#x1F4BF; M&eacute;dias</a>
<a href="/config/button" onclick="showPageLoadingOverlay()" data-i18n="nav_button">&#x1F518; Bouton</a>
</div>
<h1 data-i18n="h1">Affichage</h1>
<form id="basicForm" onsubmit="saveConfig(event)">
<div class="section">
<h2 data-i18n="sec_features">&#x1F3C6; Hi-score / Infos / RetroAchievements</h2>
<div class="desc" data-i18n="desc_features">Choisissez ce qui s'affiche sur le DMD, et dans quel contexte. C'est la Recalbox qui decide quand envoyer -- ces cases ne font qu'autoriser ou non chaque type de contenu.</div>
<div class="row featrow"><label data-i18n="lbl_feat_hiscore">Hi-score</label><span class="featinfo" onmouseenter="showFeatInfo('hiscore')" onmouseleave="closeFeatInfo()">?</span>
<span class="featcol"><input id="feat_hiscore_ingame" type="checkbox"><span data-i18n="lbl_col_ingame">En jeu</span></span>
<span class="featcol"><input id="feat_hiscore_browse" type="checkbox"><span data-i18n="lbl_col_browse">Navigation</span></span>
</div>
<div class="row featrow"><label data-i18n="lbl_feat_info">Infos jeu</label><span class="featinfo" onmouseenter="showFeatInfo('info')" onmouseleave="closeFeatInfo()">?</span>
<span class="featcol"><input id="feat_info_ingame" type="checkbox"><span data-i18n="lbl_col_ingame">En jeu</span></span>
<span class="featcol"><input id="feat_info_browse" type="checkbox"><span data-i18n="lbl_col_browse">Navigation</span></span>
</div>
<div class="row featrow"><label data-i18n="lbl_feat_description">Description</label><span class="featinfo" onmouseenter="showFeatInfo('description')" onmouseleave="closeFeatInfo()">?</span>
<span class="featcol"><input id="feat_description_ingame" type="checkbox"><span data-i18n="lbl_col_ingame">En jeu</span></span>
<span class="featcol"><input id="feat_description_browse" type="checkbox"><span data-i18n="lbl_col_browse">Navigation</span></span>
</div>
<div class="row featrow"><label data-i18n="lbl_feat_ra">RetroAchievements</label><span class="featinfo" onmouseenter="showFeatInfo('ra')" onmouseleave="closeFeatInfo()">?</span>
<span class="featcol"><input id="feat_ra_ingame" type="checkbox"><span data-i18n="lbl_col_ingame">En jeu</span></span>
<span class="featcol" style="opacity:.4" title="Pas encore implemente cote script RB -- ce reglage n'a actuellement aucun effet"><input id="feat_ra_browse" type="checkbox" disabled><span data-i18n="lbl_col_browse">Navigation</span></span>
</div>
<div class="row"><label data-i18n="lbl_repeat_cycles">R&eacute;p&eacute;tition en jeu</label><span class="featinfo" onmouseenter="showFeatInfo('repeat')" onmouseleave="closeFeatInfo()">?</span><input id="feat_repeat_cycles" type="range" min="0" max="10" step="1" oninput="updateRepeatCyclesLabel(this.value)"><span id="repeatCyclesVal" style="margin-left:8px;color:#ffd146;min-width:90px;font-size:12px"></span></div>
<div class="row"><label data-i18n="lbl_repeat_browse_cycles">R&eacute;p&eacute;tition en navigation</label><span class="featinfo" onmouseenter="showFeatInfo('repeat_browse')" onmouseleave="closeFeatInfo()">?</span><input id="feat_repeat_browse_cycles" type="range" min="0" max="10" step="1" oninput="updateRepeatBrowseCyclesLabel(this.value)"><span id="repeatBrowseCyclesVal" style="margin-left:8px;color:#ffd146;min-width:90px;font-size:12px"></span></div>
<div class="row"><label data-i18n="lbl_dwell_seconds">D&eacute;lai d'immobilit&eacute; (navigation)</label><span class="featinfo" onmouseenter="showFeatInfo('dwell')" onmouseleave="closeFeatInfo()">?</span><input id="feat_dwell_seconds" type="range" min="3" max="20" step="1" oninput="updateDwellSecondsLabel(this.value)"><span id="dwellSecondsVal" style="margin-left:8px;color:#ffd146;min-width:40px;font-size:12px"></span></div>
</div>
<div class="section">
<h2 data-i18n="sec_veille">&#x1F4A4; Veille Recalbox</h2>
<div class="desc" data-i18n="desc_veille">Que montrer sur le DMD pendant les veilles &laquo; jeu &raquo; de la Recalbox. Coch&eacute; : le logo du jeu affich&eacute; en veille est suivi. D&eacute;coch&eacute; : playlist + widgets/horloge (selon vos r&eacute;glages), comme pendant les autres veilles (bouncing...).</div>
<div class="row featrow"><label data-i18n="lbl_demo_follow">D&eacute;mo de jeux</label><span class="featinfo" onmouseenter="showFeatInfo('demo_follow')" onmouseleave="closeFeatInfo()">?</span>
<span class="featcol"><input id="feat_demo_follow" type="checkbox" onchange="demoGifsSync()"><span data-i18n="lbl_col_logo">Logo</span></span>
<span class="featcol" id="demoGifsCol"><input id="feat_demo_gifs" type="checkbox"><span data-i18n="lbl_col_gifs">GIFs</span><span class="featinfo" onmouseenter="showFeatInfo('demo_gifs')" onmouseleave="closeFeatInfo()">?</span></span>
</div>
<div class="row featrow"><label data-i18n="lbl_clip_follow">Clips vid&eacute;o de jeux</label><span class="featinfo" onmouseenter="showFeatInfo('clip_follow')" onmouseleave="closeFeatInfo()">?</span>
<span class="featcol"><input id="feat_clip_follow" type="checkbox"><span data-i18n="lbl_col_logo">Logo</span></span>
</div>
</div>
<div class="section">
<h2 data-i18n="sec_gg">&#x1F39E; GIFs du jeu</h2>
<div class="desc" data-i18n="desc_gg">Les GIFs du jeu s'ajoutent &agrave; la rotation r&eacute;gl&eacute;e plus haut (logo, hi-score, infos...) : apr&egrave;s les autres &eacute;crans, le DMD joue le nombre de GIFs choisi puis revient au logo. Pour corriger une mauvaise d&eacute;tection, utilisez le Toolkit sur PC, onglet personnalisation.</div>
<div class="row"><label data-i18n="lbl_gg">GIFs en cours de jeu</label><span class="featinfo" onmouseenter="showFeatInfo('gg_play')" onmouseleave="closeFeatInfo()">?</span><input id="feat_game_gifs" type="checkbox"></div>
<div class="row"><label data-i18n="lbl_gg_mixed">Mode mixte</label><span class="featinfo" onmouseenter="showFeatInfo('gg_mixed')" onmouseleave="closeFeatInfo()">?</span><input id="feat_game_gifs_mixed" type="checkbox"></div>
<div class="row"><label data-i18n="lbl_gg_cnt">GIFs par passage</label><span class="featinfo" style="visibility:hidden">?</span><input id="game_gif_count" type="range" min="1" max="5" step="1" value="1" oninput="document.getElementById('ggIntVal').textContent=this.value"><span id="ggIntVal" style="margin-left:8px;color:#ffd146;min-width:24px;font-size:12px">1</span></div>
</div>
<div class="section">
<h2 data-i18n="sec_theme">&#x1F3A8; Th&egrave;me Recalbox</h2>
<div class="desc" data-i18n="desc_theme">Logos syst&egrave;me du th&egrave;me choisi dans Recalbox. Coch&eacute; (par d&eacute;faut) : le DMD affiche les logos de ce th&egrave;me pr&eacute;sents sur la carte SD. D&eacute;coch&eacute; : toujours les logos par d&eacute;faut.</div>
<div class="row"><label data-i18n="lbl_theme_follow">Suivre le th&egrave;me Recalbox</label><span class="featinfo" onmouseenter="showFeatInfo('theme_follow')" onmouseleave="closeFeatInfo()">?</span><input id="feat_theme_follow" type="checkbox"></div>
<div class="row"><label data-i18n="lbl_lang_priority">Langue prioritaire (th&egrave;me sans variante)</label><span class="featinfo" onmouseenter="showFeatInfo('lang_priority')" onmouseleave="closeFeatInfo()">?</span><input id="feat_lang_priority" type="checkbox"></div>
<div class="row"><label data-i18n="lbl_reels_mode">Logos r&eacute;els des consoles</label><span class="featinfo" onmouseenter="showFeatInfo('reels')" onmouseleave="closeFeatInfo()">?</span><select id="feat_reels_mode" onchange="reelsToggle()"><option value="0" data-i18n="opt_reels_off">D&eacute;sactiv&eacute;</option><option value="1" data-i18n="opt_reels_all">Tous les th&egrave;mes</option><option value="2" data-i18n="opt_reels_sel">Seulement les th&egrave;mes coch&eacute;s</option></select></div>
<div id="reelsBox" style="display:none">
<div class="row"><label data-i18n="lbl_reels_auto">Cocher automatiquement les nouveaux th&egrave;mes</label><input id="reels_auto_new" type="checkbox"></div>
<div class="desc" data-i18n="reels_hint">Th&egrave;mes concern&eacute;s :</div>
<div id="reelsList" class="desc"></div>
</div>
</div>
<div id="featInfoBackdrop" class="help-backdrop">
<div class="help-box" onmouseenter="cancelCloseFeatInfo()" onmouseleave="closeFeatInfo()">
<button class="help-close" onclick="closeFeatInfo()">&times;</button>
<h2 id="featInfoTitle"></h2>
<p id="featInfoBody" style="white-space:pre-line"></p>
</div>
</div>
<div class="btn-row">
<button type="submit" class="btn btn-save" data-i18n="btn_save">&#x1F4BE; Enregistrer</button>
<button type="button" class="btn btn-reboot" onclick="saveAndReboot()" data-i18n="btn_save_reboot">&#x1F504; Enreg. &amp; Red&eacute;marrer</button>
<button type="button" class="btn btn-del" onclick="doReboot()" data-i18n="btn_reboot">&#x1F504; Red&eacute;marrer</button>
<button type="button" class="btn btn-resume" onclick="dmdResume()" data-i18n="btn_resume">&#x25B6; Reprendre DMD</button>
</div>
</form>
<div id="msg" class="msg"></div>
<script>
const HELP_I18N=window.CFG_HELP;
// v111 -- popup d'exemple/description par type de contenu (hi-score/infos/
// description/RA) + slider de repetition -- demande utilisateur explicite
// (2026-08-20). Reutilise le CSS .help-backdrop/.help-box deja existant
// (voir helpBackdrop plus haut) via un 2e backdrop dedie (featInfoBackdrop)
// -- pas de nouveau CSS necessaire, juste rempli dynamiquement selon la
// touche cliquee (evite 4 modals HTML statiques distincts).
const FEAT_INFO_I18N={
fr:{
  demo_gifs:{t:'Veille : GIFs du jeu en demo',b:'Pendant la veille "demo de jeux", apres le logo du jeu, le DMD joue 1 GIF dont le nom correspond au titre du jeu, puis revient au logo, en boucle.\n\nCoche : actif. Decoche (par defaut) : le logo seul.\n\nLe nombre est fixe a 1 GIF (aucun reglage en demo). Il faut que la case Logo soit cochee. Les clips video n ont pas cette option : ils sont trop courts.'},
  demo_follow:{t:'Veille : demo de jeux',b:'Quand la Recalbox est en veille "demo de jeux" (lance des jeux au hasard).\n\nCoche (par defaut) : le DMD affiche le logo/marquee du jeu lance en demo, et change a chaque nouveau jeu.\nDecoche : le DMD reste sur la playlist (avec widgets et horloge selon vos reglages), comme pendant les autres veilles (bouncing, etc.), sans suivre les jeux de la demo.'},
  reels:{t:'Logos reels des consoles',b:'Remplace les logos de region et de base du theme par les vrais logos des consoles (logos monde + variantes USA / Europe / Japon selon la region de la Recalbox), telecharges par le Mode 1 du toolkit (theme logos-reels). La variante de langue du theme garde la priorite. Les logos absents du set (genres, favoris...) restent ceux du theme. Mode Seulement les themes coches : cochez les themes concernes ; la liste regroupe les themes installes sur la SD et ceux deja annonces par la Recalbox.'},
  lang_priority:{t:'Langue prioritaire (theme sans variante)',b:'Decoche (par defaut) : le DMD affiche ce que la Recalbox affiche : logo du theme pour votre langue, puis pour votre region, puis logo de base du theme (souvent en anglais). L image par defaut traduite ne sert que si le theme n a aucun logo pour ce systeme.\n\nCoche : si le theme n a pas de variante pour la langue de la Recalbox, le DMD prefere l image par defaut traduite (dossier systems/_defaults/fr ou es, installe par le Mode 2 du toolkit) au logo de base du theme. Le DMD peut alors differer de l ecran de la Recalbox. Une variante de langue fournie par le theme reste toujours prioritaire. S applique au prochain changement de systeme.'},
  theme_follow:{t:'Suivi du theme Recalbox',b:'Coche (par defaut) : quand la Recalbox annonce son theme, le DMD affiche les logos systeme de ce theme presents sur la carte SD (dossier systems/_defaults/_themes). Un logo absent retombe sur le logo par defaut.\n\nDecoche : le DMD ignore le theme et affiche toujours les logos par defaut. Le theme annonce par la Recalbox est conserve et s applique des que la case est recochee.'},
  clip_follow:{t:'Veille : clips video de jeux',b:'Quand la Recalbox est en veille "clips video de jeux" (lit des extraits video pre-enregistres).\n\nCoche (par defaut) : le DMD affiche le logo/marquee du jeu du clip en cours.\nDecoche : le DMD reste sur la playlist (avec widgets et horloge selon vos reglages), comme pendant les autres veilles (bouncing, etc.).'},
  gg_mixed:{t:'Mode mixte',b:'Decoche (par defaut) : si le dossier /gifs_jeux contient au moins un GIF, le DMD ne lit QUE ce dossier (mode exclusif) : un jeu qui n\'y a aucun GIF n\'a pas de GIF. Sans dossier, ou dossier vide : recherche automatique dans /gifs (mode auto).\n\nCoche (mode mixte) : un jeu qui a des GIFs dans /gifs_jeux ne lit QUE ceux-la (aucune recherche automatique pour lui) ; un jeu qui n\'en a aucun dans ce dossier retombe sur la recherche automatique dans /gifs. Sans effet si le dossier /gifs_jeux est vide ou absent.'},
  gg_play:{t:'GIFs en cours de jeu',b:'Coche : pendant une partie, le DMD joue des GIFs du jeu en cours dans la rotation (apres les autres ecrans : logo, hi-score, infos...), puis revient au logo. Le nombre de GIFs par passage se regle juste en dessous. Recherche automatique : le DMD cherche dans /gifs les GIFs dont le nom est exactement le titre du jeu ; voir aussi « Mode mixte » et le dossier /gifs_jeux. Fonctionne aussi quand la repetition en jeu est a 0 (la rotation ne contient alors que les GIFs). En veille demo des jeux : 1 GIF a chaque passage.\n\nDecoche (par defaut) : aucun GIF du jeu.'},
  hiscore:{t:'Hi-score',b:'Affiche le meilleur score enregistre pour le jeu en cours (uniquement les jeux reconnus par le DMD -- voir dmd_score.sh). Exemple affiche :\n\nHI-SCORE\n1 MAA 283200\n2 CAP 30000\n3 COM 29000'},
  info:{t:'Infos jeu',b:'Affiche developpeur, editeur, annee, nombre de joueurs et note du jeu (si disponibles dans la base Recalbox). Exemple affiche :\n\nDeveloppeur: Capcom\nEditeur: Capcom\nAnnee: 1990\nJoueurs: 1-2\nNote: 4/5'},
  description:{t:'Description',b:'Affiche le resume/synopsis du jeu (si disponible dans la base Recalbox). Exemple affiche :\n\n"1941 est la suite directe de 1943 sorti sur la generation precedente de borne..."'},
  ra:{t:'RetroAchievements',b:'Affiche le nom du succes RetroAchievements au moment ou vous le debloquez, pendant la partie. Exemple affiche :\n\nSUCCES\nRibs to Go\n\n(La case "Navigation" est desactivee -- afficher le nombre de succes obtenus/total pour un jeu survole n\'est pas encore implemente.)'},
  repeat:{t:'Repetition en jeu',b:'Ratio marquee/panneau pendant une partie (0 = jamais de rappel). Le marquee du jeu s\'affiche N fois entre chaque panneau (hi-score, description, infos, chacun a son tour), en boucle continue tant que la partie dure. Exprime en cycles marquee (pas en secondes) pour ne jamais risquer de chevauchement.'},
  repeat_browse:{t:'Repetition en navigation',b:'Meme principe que "Repetition en jeu" (voir ci-dessus), applique a la navigation dans les listes de jeux plutot qu\'en partie -- reglage independant, sa propre valeur.'},
  dwell:{t:'Delai d\'immobilite (navigation)',b:'Temps (secondes) a rester immobile sur un jeu en navigation avant que les panneaux hi-score/infos/description commencent a s\'afficher. Un minimum de 3s est impose pour ne jamais se declencher pendant un defilement normal.'}
},
en:{
  demo_gifs:{t:'Sleep: game GIFs in demo',b:'During the "game demo" sleep mode, after the game logo, the DMD plays 1 GIF whose name matches the game title, then goes back to the logo, in a loop.\n\nChecked: enabled. Unchecked (default): the logo only.\n\nThe number is fixed at 1 GIF (no setting in demo mode). The Logo box must be ticked. Video clips do not have this option: they are too short.'},
  demo_follow:{t:'Sleep: game demos',b:'When the Recalbox is in the "game demo" sleep mode (launches random games).\n\nChecked (default): the DMD shows the logo/marquee of the game launched in the demo, and changes with each new game.\nUnchecked: the DMD stays on the playlist (with widgets and clock per your settings), like during the other sleep modes (bouncing, etc.), without following the demo games.'},
  reels:{t:'Real console logos',b:'Replaces the theme region and base logos with the real console logos (world logos + USA / Europe / Japan variants following the Recalbox region), downloaded by toolkit Mode 1 (logos-reels theme). The theme language variant keeps priority. Logos missing from the set (genres, favorites...) stay the theme ones. Only checked themes mode: tick the themes concerned; the list gathers the themes installed on the SD and those already announced by the Recalbox.'},
  lang_priority:{t:'Language first (theme without variant)',b:'Unchecked (default): the DMD shows what the Recalbox shows: the theme logo for your language, then for your region, then the theme base logo (often English). The translated default image is only used when the theme has no logo at all for that system.\n\nChecked: when the theme has no variant for the Recalbox language, the DMD prefers the translated default image (systems/_defaults/fr or es folder, installed by the toolkit Mode 2) over the theme base logo. The DMD may then differ from the Recalbox screen. A language variant provided by the theme always wins. Applies at the next system change.'},
  theme_follow:{t:'Following the Recalbox theme',b:'Checked (default): when the Recalbox announces its theme, the DMD shows the system logos of that theme found on the SD card (systems/_defaults/_themes folder). A missing logo falls back to the default logo.\n\nUnchecked: the DMD ignores the theme and always shows the default logos. The theme announced by the Recalbox is remembered and applied as soon as the box is ticked again.'},
  clip_follow:{t:'Sleep: game video clips',b:'When the Recalbox is in the "game video clips" sleep mode (plays pre-recorded video excerpts).\n\nChecked (default): the DMD shows the logo/marquee of the game in the current clip.\nUnchecked: the DMD stays on the playlist (with widgets and clock per your settings), like during the other sleep modes (bouncing, etc.).'},
  gg_mixed:{t:'Mixed mode',b:'Unchecked (default): if the /gifs_jeux folder contains at least one GIF, the DMD reads ONLY that folder (exclusive mode): a game with no GIF in it gets no GIF. No folder, or an empty folder: automatic search in /gifs (auto mode).\n\nChecked (mixed mode): a game that has GIFs in /gifs_jeux plays ONLY those (no automatic search for it); a game with none in that folder falls back to the automatic search in /gifs. No effect if the /gifs_jeux folder is empty or missing.'},
  gg_play:{t:'In-game GIFs',b:'Checked: during a game, the DMD plays GIFs of the current game in the rotation (after the other screens: logo, hi-score, info...), then returns to the logo. The number of GIFs per pass is set just below. Automatic search: the DMD looks in /gifs for GIFs whose name is exactly the game title; see also "Mixed mode" and the /gifs_jeux folder. Also works when in-game repetition is 0 (the rotation then only contains the GIFs). In the games\' demo sleep: 1 GIF per pass.\n\nUnchecked (default): no game GIFs.'},
  hiscore:{t:'Hi-score',b:'Shows the best recorded score for the current game (only games recognized by the DMD). Example shown:\n\nHI-SCORE\n1 MAA 283200\n2 CAP 30000\n3 COM 29000'},
  info:{t:'Game info',b:'Shows developer, publisher, year, player count and rating (if available in the Recalbox database). Example shown:\n\nDeveloper: Capcom\nPublisher: Capcom\nYear: 1990\nPlayers: 1-2\nRating: 4/5'},
  description:{t:'Description',b:'Shows the game synopsis (if available in the Recalbox database). Example shown:\n\n"1941 is the direct sequel to 1943 from the previous cabinet generation..."'},
  ra:{t:'RetroAchievements',b:'Shows the RetroAchievements name the moment you unlock it, during gameplay. Example shown:\n\nSUCCESS\nRibs to Go'},
  repeat:{t:'In-game repeat',b:'Marquee/panel ratio during a game (0 = never). The game marquee shows N times between each panel (hi-score, description, info, taking turns), looping continuously for as long as the game lasts. Expressed in marquee cycles (not seconds) so it can never overlap.'},
  repeat_browse:{t:'Browse repeat',b:'Same idea as "In-game repeat" (see above), applied to browsing game lists instead of playing -- independent setting, its own value.'},
  dwell:{t:'Dwell delay (browsing)',b:'How long (seconds) to stay still on a game while browsing before the hi-score/info/description panels start showing. A minimum of 3s is enforced so it never triggers during normal scrolling.'}
},
es:{
  demo_gifs:{t:'Reposo: GIFs del juego en demo',b:'Durante el reposo "demo de juegos", tras el logo del juego, el DMD reproduce 1 GIF cuyo nombre coincide con el titulo del juego y vuelve al logo, en bucle.\n\nMarcado: activo. Desmarcado (por defecto): solo el logo.\n\nEl numero esta fijado en 1 GIF (sin ajuste en demo). La casilla Logo debe estar marcada. Los clips de video no tienen esta opcion: son demasiado cortos.'},
  demo_follow:{t:'Reposo: demos de juegos',b:'Cuando Recalbox esta en reposo "demo de juegos" (lanza juegos al azar).\n\nMarcado (por defecto): el DMD muestra el logo/marquee del juego lanzado en la demo, y cambia con cada juego nuevo.\nDesmarcado: el DMD se queda en la playlist (con widgets y reloj segun tus ajustes), como en los demas reposos (bouncing, etc.), sin seguir los juegos de la demo.'},
  reels:{t:'Logos reales de consolas',b:'Sustituye los logos de region y base del tema por los logos reales de las consolas (logos mundo + variantes EE.UU. / Europa / Japon segun la region de Recalbox), descargados por el Modo 1 del toolkit (tema logos-reels). La variante de idioma del tema conserva la prioridad. Los logos ausentes del set (generos, favoritos...) siguen siendo los del tema. Modo Solo los temas marcados: marque los temas afectados; la lista reune los temas instalados en la SD y los ya anunciados por Recalbox.'},
  lang_priority:{t:'Idioma prioritario (tema sin variante)',b:'Desmarcado (por defecto): el DMD muestra lo que muestra Recalbox: logo del tema para su idioma, luego para su region, luego logo base del tema (a menudo en ingles). La imagen por defecto traducida solo se usa si el tema no tiene ningun logo para ese sistema.\n\nMarcado: si el tema no tiene variante para el idioma de Recalbox, el DMD prefiere la imagen por defecto traducida (carpeta systems/_defaults/fr o es, instalada por el Modo 2 del toolkit) al logo base del tema. El DMD puede entonces diferir de la pantalla de Recalbox. Una variante de idioma del propio tema siempre tiene prioridad. Se aplica en el proximo cambio de sistema.'},
  theme_follow:{t:'Seguir el tema de Recalbox',b:'Marcado (por defecto): cuando Recalbox anuncia su tema, el DMD muestra los logos de sistema de ese tema presentes en la tarjeta SD (carpeta systems/_defaults/_themes). Un logo ausente vuelve al logo por defecto.\n\nDesmarcado: el DMD ignora el tema y muestra siempre los logos por defecto. El tema anunciado por Recalbox se conserva y se aplica en cuanto se vuelve a marcar.'},
  clip_follow:{t:'Reposo: clips de video de juegos',b:'Cuando Recalbox esta en reposo "clips de video de juegos" (reproduce extractos de video pregrabados).\n\nMarcado (por defecto): el DMD muestra el logo/marquee del juego del clip en curso.\nDesmarcado: el DMD se queda en la playlist (con widgets y reloj segun tus ajustes), como en los demas reposos (bouncing, etc.).'},
  gg_mixed:{t:'Modo mixto',b:'Desmarcado (por defecto): si la carpeta /gifs_jeux contiene al menos un GIF, el DMD lee SOLO esa carpeta (modo exclusivo): un juego sin GIF en ella no tiene GIF. Sin carpeta, o carpeta vacia: busqueda automatica en /gifs (modo auto).\n\nMarcado (modo mixto): un juego que tiene GIFs en /gifs_jeux reproduce SOLO esos (sin busqueda automatica); un juego sin ninguno en esa carpeta vuelve a la busqueda automatica en /gifs. Sin efecto si la carpeta /gifs_jeux esta vacia o no existe.'},
  gg_play:{t:'GIFs durante el juego',b:'Marcado: durante una partida, el DMD reproduce GIFs del juego en curso en la rotacion (tras las demas pantallas: logo, hi-score, info...) y vuelve al logo. El numero de GIFs por pasada se ajusta justo debajo. Busqueda automatica: el DMD busca en /gifs los GIFs cuyo nombre es exactamente el titulo del juego; ver tambien "Modo mixto" y la carpeta /gifs_jeux. Funciona tambien con la repeticion en juego a 0 (la rotacion solo contiene los GIFs). En el reposo demo de los juegos: 1 GIF por pasada.\n\nDesmarcado (por defecto): ningun GIF del juego.'},
  hiscore:{t:'Hi-score',b:'Muestra la mejor puntuacion registrada para el juego actual (solo juegos reconocidos por el DMD). Ejemplo mostrado:\n\nHI-SCORE\n1 MAA 283200\n2 CAP 30000\n3 COM 29000'},
  info:{t:'Info del juego',b:'Muestra desarrollador, editor, ano, numero de jugadores y valoracion (si estan disponibles en la base de Recalbox). Ejemplo mostrado:\n\nDesarrollador: Capcom\nEditor: Capcom\nAno: 1990\nJugadores: 1-2\nValoracion: 4/5'},
  description:{t:'Descripcion',b:'Muestra la sinopsis del juego (si esta disponible en la base de Recalbox). Ejemplo mostrado:\n\n"1941 es la secuela directa de 1943 de la generacion anterior de recreativa..."'},
  ra:{t:'RetroAchievements',b:'Muestra el nombre del logro RetroAchievements en el momento en que lo desbloqueas, durante la partida. Ejemplo mostrado:\n\nLOGRO\nRibs to Go'},
  repeat:{t:'Repeticion en juego',b:'Ratio marquee/panel durante una partida (0 = nunca). El marquee del juego se muestra N veces entre cada panel (hi-score, descripcion, info, cada uno por turno), en bucle continuo mientras dure la partida. Expresado en ciclos de marquee (no en segundos) para que nunca pueda solaparse.'},
  repeat_browse:{t:'Repeticion en navegacion',b:'Mismo principio que "Repeticion en juego" (ver arriba), aplicado a la navegacion por listas de juegos en lugar de jugar -- ajuste independiente, su propio valor.'},
  dwell:{t:'Retardo de inmovilidad (navegacion)',b:'Tiempo (segundos) a permanecer inmovil sobre un juego en navegacion antes de que empiecen a mostrarse los paneles hi-score/info/descripcion. Se impone un minimo de 3s para que nunca se active durante un desplazamiento normal.'}
}
};
// v112 -- ouverture au SURVOL (demande utilisateur explicite, remplace le
// clic) -- delai avant fermeture (200ms) + annulation si la souris entre
// dans la fenetre elle-meme (onmouseenter/onmouseleave sur .help-box) :
// sans ca, la fenetre (centree a l'ecran, loin de la petite icone "?") se
// refermerait avant meme que la souris ait eu le temps de l'atteindre pour
// lire le contenu.
//
// v113 -- BUG REEL corrige (popup "clignotait"/ne restait pas affichee) :
// #featInfoBackdrop est plein ecran (position:fixed;inset:0) et passait
// AU-DESSUS de l'icone "?" des son apparition (z-index), ce qui lui faisait
// perdre son survol CSS -> mouseleave se declenchait sur l'icone MEME SI la
// souris n'avait pas bouge -> fermeture -> l'icone redevenait survolable ->
// mouseenter -> reouverture -> boucle de clignotement. Fix : le backdrop
// recoit pointer-events:none (les evenements souris traversent jusqu'a
// l'icone en dessous, qui garde donc son survol normalement), seule
// .help-box (le contenu reellement visible) repasse en pointer-events:auto
// pour rester cliquable (bouton fermer). L'icone "?" est aussi deplacee en
// DEBUT de ligne (avant le libelle) sur les 5 lignes hi-score/infos/
// description/RA/repetition, a la demande utilisateur.
let _featInfoCloseTimer=null;
function showFeatInfo(key){
  if(_featInfoCloseTimer){clearTimeout(_featInfoCloseTimer);_featInfoCloseTimer=null;}
  const d=(FEAT_INFO_I18N[currentLang]&&FEAT_INFO_I18N[currentLang][key])||FEAT_INFO_I18N.fr[key];
  if(!d)return;
  document.getElementById('featInfoTitle').textContent=d.t;
  document.getElementById('featInfoBody').textContent=d.b;
  document.getElementById('featInfoBackdrop').classList.add('show');
}
function closeFeatInfo(){
  if(_featInfoCloseTimer)clearTimeout(_featInfoCloseTimer);
  _featInfoCloseTimer=setTimeout(()=>{document.getElementById('featInfoBackdrop').classList.remove('show');},200);
}
function cancelCloseFeatInfo(){if(_featInfoCloseTimer){clearTimeout(_featInfoCloseTimer);_featInfoCloseTimer=null;}}
function updateRepeatCyclesLabel(v){
  const el=document.getElementById('repeatCyclesVal');
  if(!el)return;
  el.textContent=(v==0)?tr('lbl_repeat_never'):tr('lbl_repeat_every').replace('{0}',v);
}
// v111 -- meme motif que updateRepeatCyclesLabel() ci-dessus, contexte
// navigation (feat_repeat_browse_cycles) -- reutilise les memes cles i18n
// lbl_repeat_never/lbl_repeat_every (meme semantique : 0=jamais, sinon
// "toutes les N cycles").
function updateRepeatBrowseCyclesLabel(v){
  const el=document.getElementById('repeatBrowseCyclesVal');
  if(!el)return;
  el.textContent=(v==0)?tr('lbl_repeat_never'):tr('lbl_repeat_every').replace('{0}',v);
}
function updateDwellSecondsLabel(v){
  const el=document.getElementById('dwellSecondsVal');
  if(!el)return;
  el.textContent=v+'s';
}
const PAGE_I18N={
fr:{title:'RecalBox DMD - Affichage',h1:'Affichage',sec_veille:'&#x1F4A4; Veille Recalbox',desc_veille:'Que montrer sur le DMD pendant les veilles « jeu » de la Recalbox. Coché : le logo du jeu affiché en veille est suivi. Décoché : playlist + widgets/horloge (selon vos réglages), comme pendant les autres veilles (bouncing...).',lbl_demo_follow:'Démo de jeux',lbl_clip_follow:'Clips vidéo de jeux',sec_theme:'&#x1F3A8; Thème Recalbox',desc_theme:'Logos système du thème choisi dans Recalbox. Coché (par défaut) : le DMD affiche les logos de ce thème présents sur la carte SD. Décoché : toujours les logos par défaut.',lbl_theme_follow:'Suivre le thème Recalbox',lbl_reels_mode:'Logos réels des consoles',opt_reels_off:'Désactivé',opt_reels_all:'Tous les thèmes',opt_reels_sel:'Seulement les thèmes cochés',lbl_reels_auto:'Cocher automatiquement les nouveaux thèmes',reels_hint:'Thèmes concernés (installés sur la SD ou déjà annoncés par la Recalbox) :',reels_none:'Aucun thème connu pour le moment : sélectionnez un thème dans Recalbox.',lbl_lang_priority:'Langue prioritaire (thème sans variante)',sec_features:'&#x1F3C6; Hi-score / Infos / RetroAchievements',desc_features:'Choisissez ce qui s\'affiche sur le DMD, et dans quel contexte. C\'est la Recalbox qui décide quand envoyer -- ces cases ne font qu\'autoriser ou non chaque type de contenu.',lbl_feat_hiscore:'Hi-score',lbl_feat_info:'Infos jeu',lbl_feat_description:'Description',lbl_feat_ra:'RetroAchievements',lbl_col_ingame:'En jeu',lbl_col_browse:'Navigation',lbl_repeat_cycles:'Répétition en jeu',lbl_repeat_browse_cycles:'Répétition en navigation',lbl_dwell_seconds:'Délai d\'immobilité (navigation)',lbl_repeat_never:'Jamais',lbl_repeat_every:'toutes les {0} cycles',msg_confirm_reboot:'Redémarrer l\'ESP32 ?',msg_rebooting:'Redémarrage...',...HELP_I18N.fr},
en:{title:'RecalBox DMD - Display',h1:'Display',sec_veille:'&#x1F4A4; Recalbox sleep',desc_veille:'What to show on the DMD during the Recalbox \'game\' sleep modes. Checked: the logo of the game shown during sleep is followed. Unchecked: playlist + widgets/clock (per your settings), like during the other sleep modes (bouncing...).',lbl_demo_follow:'Game demos',lbl_clip_follow:'Game video clips',sec_theme:'&#x1F3A8; Recalbox theme',desc_theme:'System logos of the theme selected in Recalbox. Checked (default): the DMD shows the logos of that theme found on the SD card. Unchecked: always the default logos.',lbl_theme_follow:'Follow the Recalbox theme',lbl_reels_mode:'Real console logos',opt_reels_off:'Disabled',opt_reels_all:'All themes',opt_reels_sel:'Only checked themes',lbl_reels_auto:'Tick new themes automatically',reels_hint:'Themes concerned (installed on the SD or already announced by the Recalbox):',reels_none:'No known theme yet: select a theme in Recalbox.',lbl_lang_priority:'Language first (theme without variant)',sec_features:'&#x1F3C6; Hi-score / Info / RetroAchievements',desc_features:'Choose what shows on the DMD, and in which context. The Recalbox decides when to send it -- these checkboxes just allow or block each content type.',lbl_feat_hiscore:'Hi-score',lbl_feat_info:'Game info',lbl_feat_description:'Description',lbl_feat_ra:'RetroAchievements',lbl_col_ingame:'In-game',lbl_col_browse:'Browsing',lbl_repeat_cycles:'In-game repeat',lbl_repeat_browse_cycles:'Browse repeat',lbl_dwell_seconds:'Dwell delay (browsing)',lbl_repeat_never:'Never',lbl_repeat_every:'every {0} cycles',msg_confirm_reboot:'Reboot the ESP32?',msg_rebooting:'Rebooting...',...HELP_I18N.en},
es:{title:'RecalBox DMD - Pantalla',h1:'Pantalla',sec_veille:'&#x1F4A4; Reposo de Recalbox',desc_veille:'Qué mostrar en el DMD durante los reposos « juego » de Recalbox. Marcado: se sigue el logo del juego mostrado en reposo. Desmarcado: playlist + widgets/reloj (según tus ajustes), como en los demás reposos (bouncing...).',lbl_demo_follow:'Demos de juegos',lbl_clip_follow:'Clips de vídeo de juegos',sec_theme:'&#x1F3A8; Tema de Recalbox',desc_theme:'Logos de sistema del tema elegido en Recalbox. Marcado (por defecto): el DMD muestra los logos de ese tema presentes en la tarjeta SD. Desmarcado: siempre los logos por defecto.',lbl_theme_follow:'Seguir el tema de Recalbox',lbl_reels_mode:'Logos reales de consolas',opt_reels_off:'Desactivado',opt_reels_all:'Todos los temas',opt_reels_sel:'Solo los temas marcados',lbl_reels_auto:'Marcar automáticamente los temas nuevos',reels_hint:'Temas afectados (instalados en la SD o ya anunciados por Recalbox):',reels_none:'Ningún tema conocido por ahora: seleccione un tema en Recalbox.',lbl_lang_priority:'Idioma prioritario (tema sin variante)',sec_features:'&#x1F3C6; Hi-score / Info / RetroAchievements',desc_features:'Elija qué se muestra en el DMD, y en qué contexto. Recalbox decide cuándo enviarlo -- estas casillas solo permiten o bloquean cada tipo de contenido.',lbl_feat_hiscore:'Hi-score',lbl_feat_info:'Info del juego',lbl_feat_description:'Descripción',lbl_feat_ra:'RetroAchievements',lbl_col_ingame:'En juego',lbl_col_browse:'Navegación',lbl_repeat_cycles:'Repetición en juego',lbl_repeat_browse_cycles:'Repetición en navegación',lbl_dwell_seconds:'Retardo de inmovilidad (navegación)',lbl_repeat_never:'Nunca',lbl_repeat_every:'cada {0} ciclos',msg_confirm_reboot:'¿Reiniciar el ESP32?',msg_rebooting:'Reiniciando...',...HELP_I18N.es}
};
/* v421 -- GIFs du jeu : traductions (recherche automatique par titre, aucune liste) */
Object.assign(PAGE_I18N.fr,{sec_gg:'&#x1F39E; GIFs du jeu',desc_gg:'Les GIFs du jeu s\'ajoutent &agrave; la rotation r&eacute;gl&eacute;e plus haut (logo, hi-score, infos...) : apr&egrave;s les autres &eacute;crans, le DMD joue le nombre de GIFs choisi puis revient au logo. Pour corriger une mauvaise d&eacute;tection, utilisez le Toolkit sur PC, onglet personnalisation.',lbl_gg:'GIFs en cours de jeu',lbl_gg_mixed:'Mode mixte',lbl_gg_cnt:'GIFs par passage',lbl_col_logo:'Logo',lbl_col_gifs:'GIFs'});
Object.assign(PAGE_I18N.en,{sec_gg:'&#x1F39E; Game GIFs',desc_gg:'Game GIFs are added to the rotation set above (logo, hi-score, info...): after the other screens, the DMD plays the chosen number of GIFs, then returns to the logo. To fix a wrong detection, use the PC Toolkit, Customization tab.',lbl_gg:'In-game GIFs',lbl_gg_mixed:'Mixed mode',lbl_gg_cnt:'GIFs per pass',lbl_col_logo:'Logo',lbl_col_gifs:'GIFs'});
Object.assign(PAGE_I18N.es,{sec_gg:'&#x1F39E; GIFs del juego',desc_gg:'Los GIFs del juego se a&ntilde;aden a la rotaci&oacute;n ajustada arriba (logo, hi-score, info...): tras las dem&aacute;s pantallas, el DMD reproduce el n&uacute;mero de GIFs elegido y vuelve al logo. Para corregir una detecci&oacute;n err&oacute;nea, use la Caja de herramientas del PC, pesta&ntilde;a Personalizaci&oacute;n.',lbl_gg:'GIFs durante el juego',lbl_gg_mixed:'Modo mixto',lbl_gg_cnt:'GIFs por pasada',lbl_col_logo:'Logo',lbl_col_gifs:'GIFs'});
function demoGifsSync(){const l=document.getElementById('feat_demo_follow'),g=document.getElementById('feat_demo_gifs'),c=document.getElementById('demoGifsCol');if(!l||!g)return;g.disabled=!l.checked;if(c)c.style.opacity=l.checked?'':'.4';}   /* sans mode Logo en veille demo, la veille suit la playlist + les widgets : aucun GIF du jeu */
let currentLang='fr';
// Overlay "Chargement en cours..." (2026-08-05, demande utilisateur :
// ~3s d'attente sur mobile avant affichage, impression de plantage/envie
// de F5). Present des le tout premier octet du <body> (avant tout script)
// donc visible des que le navigateur commence a peindre la page, meme si
// le reste du transfert (page + donnees /lang, /load) prend encore du
// temps -- masque via hidePageLoadingOverlay(), appelee en toute fin de
// la chaine de bootstrap (succes ET echec, voir .finally() plus bas).
function showPageLoadingOverlay(){var el=document.getElementById('pageLoadingOverlay');if(el)el.style.display='flex';}
function hidePageLoadingOverlay(){var el=document.getElementById('pageLoadingOverlay');if(el)el.style.display='none';}
function tr(k){return (PAGE_I18N[currentLang]&&PAGE_I18N[currentLang][k])||(window.CFG_I18N&&CFG_I18N[currentLang]&&CFG_I18N[currentLang][k])||PAGE_I18N.fr[k]||(window.CFG_I18N&&CFG_I18N.fr&&CFG_I18N.fr[k])||k;}
function trTpl(k,v){return tr(k).replace('${0}',v);}
function applyLang(backendLang){
  const stored=localStorage.getItem('dmd_lang');
  if(stored&&PAGE_I18N[stored]){currentLang=stored;}
  else if(backendLang&&PAGE_I18N[backendLang]){currentLang=backendLang;}
  else{const nav=(navigator.language||'').substring(0,2);currentLang=PAGE_I18N[nav]?nav:'fr';}
  document.documentElement.lang=currentLang;
  document.title=tr('title');
  document.querySelectorAll('[data-i18n]').forEach(function(el){el.innerHTML=tr(el.dataset.i18n);});
  document.querySelectorAll('[data-i18n-placeholder]').forEach(function(el){el.placeholder=tr(el.dataset.i18nPlaceholder);});
  document.getElementById('langSelect').value=currentLang;
}
function setLang(code){
  localStorage.setItem('dmd_lang',code);
  applyLang();
  fetch('/save-language',{method:'POST',body:'language='+code,headers:{'Content-Type':'application/x-www-form-urlencoded'}}).catch(function(){});
}
let _formDirty=false;
// v69 -- brouillon PARTAGE : tous les reglages modifies sur n'importe quelle page restent en attente (localStorage) et sont envoyes ENSEMBLE par n'importe quel bouton
// Enregistrer / Enreg. & Redemarrer, de n'importe quelle page. Pour QUITTER (Reprendre DMD / Redemarrer) avec des reglages non enregistres, une boite de dialogue le signale et
// propose Enregistrer / Quitter quand meme (confirmLeave). Aucune alerte ailleurs : naviguer entre les pages ou fermer l'onglet reste libre.
const DMD_DRAFT_KEYS=['dmd_draft_home','dmd_draft_basic','dmd_draft_playlist','dmd_draft_network','dmd_draft_clock','dmd_draft_widgets'];
function anyDraft(){try{return DMD_DRAFT_KEYS.some(function(k){return localStorage.getItem(k)!==null;});}catch(e){return false;}}
function allBody(own){const p=new URLSearchParams();DMD_DRAFT_KEYS.forEach(function(k){try{const raw=localStorage.getItem(k);if(!raw)return;const o=JSON.parse(raw);Object.keys(o).forEach(function(id){const v=o[id];if((v===''&&!/^(clk_anim_|clk_digit_|deco_ev_)/.test(id))||v===undefined||v===null)return;if(/^(wifi_|bluetooth_)/.test(id))return;p.set(id,(typeof v==='boolean')?(v?'1':'0'):String(v));});}catch(e){}});if(own)own.forEach(function(v,k){p.set(k,v);});return p;}
function clearAllDrafts(){DMD_DRAFT_KEYS.forEach(function(k){try{localStorage.removeItem(k);}catch(e){}});}
// Boite de dialogue de SORTIE (Reprendre DMD / Redemarrer) : s'il reste des reglages non enregistres, elle l'indique et propose Enregistrer / Quitter quand meme (+ Annuler pour rester). Rien ne s'affiche sinon.
let _leaveBox=null;
function saveAllNow(){if(typeof saveConfig==='function')return Promise.resolve(saveConfig());const f=(typeof queuedFetch==='function')?queuedFetch:fetch;return f('/save',{method:'POST',body:allBody(null),headers:{'Content-Type':'application/x-www-form-urlencoded'}}).then(function(r){return r.text();}).then(function(x){if(x.includes('OK'))clearAllDrafts();}).catch(function(){});}
function confirmLeave(proceed){
  if(!anyDraft()){proceed(false);return;}
  const T={fr:{m:"Des modifications ne sont pas enregistrées.",s:"Enregistrer",q:"Quitter quand même",c:"Annuler"},en:{m:"Some changes are not saved.",s:"Save",q:"Leave anyway",c:"Cancel"},es:{m:"Hay cambios sin guardar.",s:"Guardar",q:"Salir de todos modos",c:"Cancelar"}};
  const L=T[document.documentElement.lang]||T.fr;
  if(_leaveBox){_leaveBox.remove();_leaveBox=null;}
  const ov=document.createElement('div');ov.style.cssText='position:fixed;left:0;top:0;right:0;bottom:0;z-index:100;background:rgba(0,0,0,.65);display:flex;align-items:center;justify-content:center;padding:16px';
  const bx=document.createElement('div');bx.style.cssText='background:#1a1a2e;color:#fff;border:2px solid #ffd146;border-radius:10px;padding:18px 20px;max-width:420px;width:100%;text-align:center;font-size:15px';
  const mt=document.createElement('div');mt.textContent=L.m;mt.style.cssText='margin-bottom:14px;font-weight:bold';bx.appendChild(mt);
  const row=document.createElement('div');row.style.cssText='display:flex;gap:10px;justify-content:center;flex-wrap:wrap';
  const close=function(){ov.remove();_leaveBox=null;};
  const mk=function(txt,css,fn){const x=document.createElement('button');x.type='button';x.textContent=txt;x.style.cssText='cursor:pointer;border-radius:6px;padding:8px 14px;font-size:14px;'+css;x.onclick=fn;row.appendChild(x);return x;};
  mk(L.s,'border:0;background:#ffd146;color:#1a1a2e;font-weight:bold',function(){close();saveAllNow().then(function(){if(!anyDraft())proceed(false);});});
  mk(L.q,'border:1px solid #fff;background:transparent;color:#fff',function(){close();clearAllDrafts();if(typeof _formDirty!=='undefined')_formDirty=false;proceed(true);});
  mk(L.c,'border:0;background:transparent;color:#aaa;text-decoration:underline',close);
  bx.appendChild(row);ov.appendChild(bx);document.body.appendChild(ov);_leaveBox=ov;
}
function stripAccents(s){return s.normalize('NFD').replace(new RegExp('['+String.fromCharCode(768)+'-'+String.fromCharCode(879)+']','g'),'').replace(/[^ -~]/g,'?');}
function showMsg(txt,ok){const el=document.getElementById('msg');el.textContent=txt;el.className='msg '+(ok?'ok':'err');el.style.display='block';if(window._msgTimer)clearTimeout(window._msgTimer);window._msgTimer=setTimeout(()=>{el.style.display='none';},5000);fetch('/dmd-pause',{method:'POST',body:new URLSearchParams({msg:stripAccents(txt),color:ok?'1':'2'}),headers:{'Content-Type':'application/x-www-form-urlencoded'}}).catch(()=>{});}
// showMsg() sans miroir DMD : necessaire pour la confirmation de reprise
// (dmdResume()) -- /dmd-pause remet justement le DMD en mode pause/config,
// ce qui annulait la reprise a peine effectuee (ecran fige juste apres
// "DMD repris", confirme en test reel).
function showMsgLocal(txt,ok){const el=document.getElementById('msg');el.textContent=txt;el.className='msg '+(ok?'ok':'err');el.style.display='block';if(window._msgTimer)clearTimeout(window._msgTimer);window._msgTimer=setTimeout(()=>{el.style.display='none';},5000);}
function serialize(){return new URLSearchParams({feat_demo_gifs:document.getElementById('feat_demo_gifs').checked?'1':'0',feat_game_gifs:document.getElementById('feat_game_gifs').checked?'1':'0',game_gif_count:document.getElementById('game_gif_count').value,feat_game_gifs_mixed:document.getElementById('feat_game_gifs_mixed').checked?'1':'0',feat_hiscore_ingame:document.getElementById('feat_hiscore_ingame').checked?'1':'0',feat_hiscore_browse:document.getElementById('feat_hiscore_browse').checked?'1':'0',feat_info_ingame:document.getElementById('feat_info_ingame').checked?'1':'0',feat_info_browse:document.getElementById('feat_info_browse').checked?'1':'0',feat_description_ingame:document.getElementById('feat_description_ingame').checked?'1':'0',feat_description_browse:document.getElementById('feat_description_browse').checked?'1':'0',feat_ra_ingame:document.getElementById('feat_ra_ingame').checked?'1':'0',feat_ra_browse:document.getElementById('feat_ra_browse').checked?'1':'0',feat_repeat_cycles:document.getElementById('feat_repeat_cycles').value,feat_repeat_browse_cycles:document.getElementById('feat_repeat_browse_cycles').value,feat_dwell_seconds:document.getElementById('feat_dwell_seconds').value,feat_demo_follow:document.getElementById('feat_demo_follow').checked?'1':'0',feat_clip_follow:document.getElementById('feat_clip_follow').checked?'1':'0',feat_theme_follow:document.getElementById('feat_theme_follow').checked?'1':'0',feat_lang_priority:document.getElementById('feat_lang_priority').checked?'1':'0',feat_reels_mode:document.getElementById('feat_reels_mode').value,reels_auto_new:document.getElementById('reels_auto_new').checked?'1':'0',...(window._reels?{reels_themes:reelsCsv()}:{})});}
// v398 -- logos reels : liste des themes a cocher = themes installes sur la SD (/reels_installed) + themes deja annonces par la Recalbox (reels_seen) + deja coches. Aucune liste a maintenir.
function reelsCsv(){const c=(window._reels&&window._reels.checked)||[];return c.length?(','+c.join(',')+','):'';}
function reelsToggle(){document.getElementById('reelsBox').style.display=document.getElementById('feat_reels_mode').value==='2'?'block':'none';}
function reelsRender(){const R=window._reels;if(!R)return;const all=Array.from(new Set(R.installed.concat(R.seen,R.checked))).sort((a,b)=>a.toLowerCase()<b.toLowerCase()?-1:1);const box=document.getElementById('reelsList');box.innerHTML='';if(!all.length){box.textContent=tr('reels_none');return;}all.forEach(n=>{const l=document.createElement('label');l.style.display='block';const c=document.createElement('input');c.type='checkbox';c.checked=R.checked.indexOf(n)>=0;c.onchange=function(){const i=R.checked.indexOf(n);if(c.checked&&i<0)R.checked.push(n);if(!c.checked&&i>=0)R.checked.splice(i,1);};l.appendChild(c);l.appendChild(document.createTextNode(' '+n));box.appendChild(l);});}
// Brouillon localStorage (2026-08-05, correctif "reglages perdus si on
// change de page"). Luminosite / demarrage silencieux / mode pinball ne
// sont plus sur cette page : deplaces vers la page d'accueil (menu).
const DRAFT_KEY='dmd_draft_basic';
const DRAFT_FIELDS=['feat_reels_mode','reels_auto_new','feat_demo_follow','feat_clip_follow','feat_theme_follow','feat_lang_priority','feat_hiscore_ingame','feat_hiscore_browse','feat_info_ingame','feat_info_browse','feat_description_ingame','feat_description_browse','feat_ra_ingame','feat_ra_browse','feat_repeat_cycles','feat_repeat_browse_cycles','feat_dwell_seconds'];
function loadDraft(){try{const raw=localStorage.getItem(DRAFT_KEY);return raw?JSON.parse(raw):null;}catch(e){return null;}}
function saveDraft(){const o={};DRAFT_FIELDS.forEach(id=>{const el=document.getElementById(id);if(!el)return;o[id]=(el.type==='checkbox')?el.checked:el.value;});localStorage.setItem(DRAFT_KEY,JSON.stringify(o));}
function clearDraft(){localStorage.removeItem(DRAFT_KEY);}
function checkEssentialFields(){return fetch('/load').then(r=>r.json()).then(d=>{const missing=[];if(!d.wifi_ssid)missing.push(tr('essential_wifi'));if(d.deco_bg!=='1'&&!d.playlist)missing.push(tr('essential_playlist'));if(d.deco_bg!=='1'&&!d.recalbox_ip)missing.push(tr('essential_ip'));if(!missing.length)return true;return confirm(tr('msg_essential_missing').replace('{fields}',missing.join(', ')));}).catch(()=>true);}
function saveConfig(e){if(e&&e.preventDefault)e.preventDefault();showMsg(tr('msg_saving'),true);return fetch('/save',{method:'POST',body:allBody(serialize()),headers:{'Content-Type':'application/x-www-form-urlencoded'}}).then(r=>r.text()).then(t=>{showMsg(t.includes('OK')?tr('msg_saving'):t,t.includes('OK'));if(t.includes('OK')){_formDirty=false;clearAllDrafts();}}).catch(()=>showMsg(tr('msg_net_error'),false));}
function doReboot(skipConfirm){checkEssentialFields().then(ok=>{if(!ok)return;if(!skipConfirm&&!confirm(tr('msg_confirm_reboot')))return;confirmLeave(function(){showMsg(tr('msg_rebooting'),true);fetch('/reboot').catch(()=>{});});});}
// skipConfirm=true (2026-07-29) : "Enreg. & Redemarrer" a deja un intitule
// explicite -- redemander confirmation juste apres la sauvegarde est
// redondant, contrairement au bouton "Redemarrer" seul.
function saveAndReboot(){saveConfig().then(()=>setTimeout(()=>doReboot(true),400));}
function dmdResume(){checkEssentialFields().then(ok=>{if(!ok)return;confirmLeave(function(discarded){fetch('/dmd-resume',{method:'POST'}).then(()=>{showMsgLocal(tr('msg_dmd_resumed'),true);if(discarded)setTimeout(()=>location.reload(),1200);}).catch(()=>showMsg(tr('msg_net_error'),false));});});}
// Reprise auto a la fermeture -- ESSAYEE puis RETIREE (2026-07-29) : aucun
// moyen fiable de distinguer une vraie fermeture d'onglet/navigateur d'un
// simple rafraichissement de page (habitude trop ancree pour l'utilisateur,
// faux positifs trop frequents -- ni le JS ni le serveur ne peuvent
// distinguer les deux cas, une connexion qui se ferme se ressemble dans
// tous les cas).
// v64 -- BUG REEL corrige (demande utilisateur, "les pages web n'ont pas de
// champs pre-remplis") : un gel reseau du DMD (deja confirme/documente,
// gel TCP pouvant durer ~27s) ne fait PAS forcement echouer fetch('/load')
// ou fetch('/lang') -- la connexion est acceptee puis reste en suspens SANS
// jamais resoudre ni rejeter la promesse, tant que le firmware est bloque.
// Le .catch() existant (montre msg_load_error) ne sert donc a rien dans ce
// cas precis : ni .then() ni .catch() ne se declenchent jamais, la page
// reste juste vide indefiniment sans le moindre message. Fix : timeout
// explicite (AbortController, meme motif deja en usage ailleurs dans ce
// fichier pour l'upload JS/le polling de generation playlist) qui force un
// vrai rejet au bout de 15s -- /load beneficie en plus d'une retentative
// automatique unique (15s de gel, PUIS une 2e tentative typiquement propre,
// confirme en test reel le 2026-08-23 : 1er essai timeout, 2e reussi
// immediatement) avant d'abandonner et d'afficher msg_load_error.
function fetchTimeout(u,o,ms){const c=new AbortController();const t=setTimeout(()=>c.abort(),ms);return fetch(u,Object.assign({},o,{signal:c.signal})).finally(()=>clearTimeout(t));}
function fetchLoadRetry(){return fetchTimeout('/load',{},45000).catch(()=>fetchTimeout('/load',{},45000)).then(r=>r.json());}
function loadConfig(){const draft=loadDraft();return fetchLoadRetry().then(d=>{
  // v113 -- BUG REEL corrige : une chaine VIDE laissee dans le brouillon
  // (ex. un champ nombre momentanement vide pendant une frappe, sauvegarde
  // par saveDraft() a CHAQUE evenement 'input') passait le test
  // "!==undefined" et ecrasait donc silencieusement la vraie valeur
  // sauvegardee cote serveur a chaque rechargement de page -- observe en
  // reel sur clock_interval/clock_duration (champs vides a l'ouverture,
  // PUIS ecrits a 0 dans config.ini par la sauvegarde suivante, symptome
  // "les champs sont a zero apres F5"). Une chaine vide est desormais
  // traitee comme "pas de brouillon pour ce champ" -- ne change rien pour
  // les cases a cocher (false !== '').
  const g=(k,dv)=>(draft&&draft[k]!==undefined&&draft[k]!=='')?draft[k]:dv;
  document.getElementById('feat_demo_follow').checked=g('feat_demo_follow',d.feat_demo_follow!=='0');
  document.getElementById('feat_clip_follow').checked=g('feat_clip_follow',d.feat_clip_follow!=='0');
  document.getElementById('feat_theme_follow').checked=g('feat_theme_follow',d.feat_theme_follow!=='0');
  document.getElementById('feat_lang_priority').checked=g('feat_lang_priority',d.feat_lang_priority==='1');
  document.getElementById('feat_reels_mode').value=g('feat_reels_mode',d.feat_reels_mode||'0');
  document.getElementById('reels_auto_new').checked=g('reels_auto_new',d.reels_auto_new==='1');
  window._reels={checked:(d.reels_themes||'').split(',').filter(Boolean),seen:(d.reels_seen||'').split(',').filter(Boolean),installed:[]};
  reelsToggle();reelsRender();
  fetchTimeout('/reels_installed',{},15000).then(r=>r.json()).then(a=>{window._reels.installed=a;reelsRender();}).catch(()=>{});
  document.getElementById('feat_hiscore_ingame').checked=g('feat_hiscore_ingame',d.feat_hiscore_ingame==='1');
  document.getElementById('feat_game_gifs').checked=(d.feat_game_gifs==='1');
  document.getElementById('feat_game_gifs_mixed').checked=(d.feat_game_gifs_mixed==='1');
  document.getElementById('feat_demo_gifs').checked=(d.feat_demo_gifs!=='0');   // defaut : coche
  demoGifsSync(); setTimeout(demoGifsSync,60);   // grise « GIFs » si « Logo » est decoche (la veille suit alors la playlist + les widgets)   // v421 (hors brouillon : toujours la valeur du DMD)
  {const gi=parseInt(d.game_gif_count,10)||1;document.getElementById('game_gif_count').value=gi;document.getElementById('ggIntVal').textContent=gi;}
  document.getElementById('feat_hiscore_browse').checked=g('feat_hiscore_browse',d.feat_hiscore_browse==='1');
  document.getElementById('feat_info_ingame').checked=g('feat_info_ingame',d.feat_info_ingame==='1');
  document.getElementById('feat_info_browse').checked=g('feat_info_browse',d.feat_info_browse==='1');
  document.getElementById('feat_description_ingame').checked=g('feat_description_ingame',d.feat_description_ingame==='1');
  document.getElementById('feat_description_browse').checked=g('feat_description_browse',d.feat_description_browse==='1');
  document.getElementById('feat_ra_ingame').checked=g('feat_ra_ingame',d.feat_ra_ingame==='1');
  document.getElementById('feat_ra_browse').checked=g('feat_ra_browse',d.feat_ra_browse==='1');
  { const rc=g('feat_repeat_cycles',d.feat_repeat_cycles||'3'); document.getElementById('feat_repeat_cycles').value=rc; updateRepeatCyclesLabel(rc); }
  { const rbc=g('feat_repeat_browse_cycles',d.feat_repeat_browse_cycles||'3'); document.getElementById('feat_repeat_browse_cycles').value=rbc; updateRepeatBrowseCyclesLabel(rbc); }
  { const dw=g('feat_dwell_seconds',d.feat_dwell_seconds||'5'); document.getElementById('feat_dwell_seconds').value=dw; updateDwellSecondsLabel(dw); }
  if(draft)_formDirty=true; // reboot/reprise doivent quand meme avertir : la config.ini reelle n'a pas ce brouillon
}).catch(()=>showMsg(tr('msg_load_error'),false));}
fetchTimeout('/lang',{},45000).then(r=>r.json()).then(d=>{applyLang(d.language);if(d.first_boot==='1'&&!sessionStorage.getItem('dmd_help_seen')){sessionStorage.setItem('dmd_help_seen','1');showHelpModal();}return loadConfig();}).catch(()=>{applyLang();return loadConfig();}).finally(hidePageLoadingOverlay);
document.getElementById('basicForm').addEventListener('input',()=>{_formDirty=true;saveDraft();});
</script>
<script src="/native.js"></script>
</body>
</html>
)rawliteral";

// v112 -- page PLAYLIST scindee depuis BASIC (demande utilisateur explicite,
// 2026-08-20 : "reduit la taille des pages web, adapte le nom/titre au
// contenu") -- suite au blocage reel observe sur MEDIA (13926o, connexion
// abandonnee par une navigation rapide entre onglets, ~18.5s de gel firmware,
// voir DECISIONS.md/memoire projet). BASIC (devenue "Affichage" ci-dessus)
// etait passee a 19256o gzip apres l'ajout du sous-systeme hi-score --
// desormais la page la plus grosse. Scission choisie par l'utilisateur :
// "Affichage" garde luminosite + hi-score/infos/RA (ce qui s'AFFICHE), cette
// page garde playlist par defaut + gestion des playlists (generation/
// suppression). Contenu/JS repris a l'identique de l'ancienne section BASIC,
// aucun changement fonctionnel -- seulement deplace + route dediee
// /config/playlist.
static const char WEB_CONFIG_PLAYLIST_HTML[] PROGMEM = R"rawliteral(
<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>RecalBox DMD - Playlist</title>
<link rel="stylesheet" href="/cfg.css?h=@@CFGCSS@@">
<link rel="icon" href="data:,">
<script src="/cfg.js?h=@@CFGJS@@" onerror="try{if(!sessionStorage.cfgR){sessionStorage.cfgR=1;location.reload();}}catch(e){}"></script>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Segoe UI',Tahoma,sans-serif;background:#1a1a2e;color:#eee;padding:16px;max-width:700px;margin:auto}
body.gen-busy .topnav a{pointer-events:none;opacity:.4}
h2{color:#8ab4f8;font-size:15px;margin:0 0 10px;border-left:3px solid #8ab4f8;padding-left:8px}
.btn-row{display:flex;gap:10px;justify-content:center;margin:18px 0;flex-wrap:wrap}
.btn{padding:12px 20px;border:none;border-radius:6px;font-size:13px;font-weight:bold;cursor:pointer}
.btn-resume{background:#2d6a4f;color:#fff}
.btn-gen{background:#2d6a4f;color:#fff}
.desc{font-size:12px;color:#aaa;margin-bottom:8px}
.dirs{margin:8px 0;max-height:220px;overflow-y:auto}
.dirs label{display:flex;align-items:center;gap:8px;font-size:14px;padding:3px 0}
.dirs label span.name{flex:1}
.mini-row{display:flex;gap:8px;margin-bottom:8px}
.mini-btn{padding:4px 10px;border:none;border-radius:4px;background:#1a6b9e;color:#fff;font-size:11px;cursor:pointer}
body{position:relative}
#pageLoadingOverlay{position:fixed;inset:0;background:#1a1a2e;color:#eee;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:16px;font-weight:600;z-index:99999;text-align:center;padding:20px;gap:14px}
#pageLoadingOverlay .pgspin{width:34px;height:34px;border:4px solid #333;border-top-color:#8ab4f8;border-radius:50%;animation:pgspin .8s linear infinite}
@keyframes pgspin{to{transform:rotate(360deg)}}
</style>
</head>
<body>
<div id="pageLoadingOverlay"><div class="pgspin"></div><div data-i18n="loading_text">Chargement en cours...</div></div>
<select id="langSelect" onchange="setLang(this.value)"><option value="fr">FR</option><option value="en">EN</option><option value="es">ES</option></select>
<span id="helpLink" onclick="showHelpModal()" data-i18n="help_link">Aide</span>
<div id="helpBackdrop" class="help-backdrop" onclick="if(event.target===this)closeHelpModal()">
<div class="help-box">
<button class="help-close" onclick="closeHelpModal()">&times;</button>
<h2 data-i18n="help_title">Bienvenue</h2>
<p data-i18n="help_intro"></p>
<h3 data-i18n="help_checklist_title"></h3>
<ul>
<li data-i18n="help_check_ip"></li>
<li data-i18n="help_check_playlist"></li>
<li data-i18n="help_check_wifi"></li>
</ul>
<p id="helpUrlReminder"></p>
<h3 data-i18n="help_features_title"></h3>
<ul>
<li data-i18n="help_feat_playlists"></li>
<li data-i18n="help_feat_clock"></li>
<li data-i18n="help_feat_display"></li>
<li data-i18n="help_feat_network"></li>
</ul>
</div>
</div>
<div class="topnav">
<a href="/" onclick="showPageLoadingOverlay()" data-i18n="nav_home">&#x1F3E0; Accueil</a>
<a href="/config/settings" onclick="showPageLoadingOverlay()" data-i18n="nav_settings">&#x2699; R&eacute;glages</a>
<a href="/config/basic" onclick="showPageLoadingOverlay()" data-i18n="nav_basic">&#x1F4A1; Affichage</a>
<a href="/config/playlist" onclick="showPageLoadingOverlay()" class="active" data-i18n="nav_playlist">&#x1F4BF; Playlist</a>
<a href="/config/network" onclick="showPageLoadingOverlay()" data-i18n="nav_network">&#x1F4F6; Wi-Fi</a>
<a href="/config/widgets" onclick="showPageLoadingOverlay()" data-i18n="nav_deco">&#x2728; Widgets &amp; Horloge</a>
<a href="/config/media" onclick="showPageLoadingOverlay()" data-i18n="nav_media">&#x1F4BF; M&eacute;dias</a>
<a href="/config/button" onclick="showPageLoadingOverlay()" data-i18n="nav_button">&#x1F518; Bouton</a>
</div>
<h1 data-i18n="h1">Playlist</h1>
<form id="playlistForm" onsubmit="saveConfig(event)">
<div class="section">
<h2 data-i18n="sec_playlist">&#x1F4BF; Playlist</h2>
<div class="row"><label for="playlist" data-i18n="lbl_playlist_file">Playlist par d&eacute;faut</label><select id="playlist"></select><div class="hint" data-i18n="hint_playlist_bg"></div></div>
<div class="row"><label data-i18n="lbl_random">Lecture al&eacute;atoire</label><input id="random" type="checkbox"></div>
</div>
<div class="section">
<h2 data-i18n="sec_manage_playlists">&#x2699; Gestion des playlists</h2>
<div class="desc" data-i18n="desc_gen_playlist">Cochez des dossiers pour g&eacute;n&eacute;rer une nouvelle playlist.</div>
<div class="mini-row">
<button type="button" class="mini-btn" onclick="selectAllGenDirs(true)" data-i18n="btn_select_all">Tout s&eacute;lectionner</button>
<button type="button" class="mini-btn" onclick="selectAllGenDirs(false)" data-i18n="btn_select_none">Rien s&eacute;lectionner</button>
</div>
<div id="genDirList" class="dirs"></div>
<div class="row"><label for="loadPlaylistSelect" data-i18n="lbl_load_playlist">Modifier une playlist existante</label><select id="loadPlaylistSelect" onchange="loadPlaylistForEdit()"><option value="">---</option></select></div>
<div class="row"><label for="playlistName" data-i18n="lbl_playlist_name">Nom playlist</label><input id="playlistName" data-i18n-placeholder="placeholder_playlist_name" placeholder="ex: MaPlaylist"></div>
<div class="btn-row"><button type="button" class="btn btn-gen" onclick="generatePlaylist()" data-i18n="btn_gen_playlist">&#x2699; G&eacute;n&eacute;rer playlist</button><button type="button" class="btn btn-del" id="genStopBtn" style="display:none" onclick="stopGeneratePlaylist()" data-i18n="btn_stop_gen">&#x23F9; Arr&ecirc;ter</button></div>
<div class="row"><label for="deletePlaylistSelect" data-i18n="lbl_delete_playlist">Supprimer</label><select id="deletePlaylistSelect"></select></div>
<div class="btn-row"><button type="button" class="btn btn-del" onclick="deletePlaylist()" data-i18n="btn_delete_playlist">&#x1F5D1; Supprimer playlist</button></div>
</div>
<div class="section" id="seasonSec">
<h2 data-i18n="sec_season">&#x1F384; Playlists saisonni&egrave;res</h2>
<div class="desc" data-i18n="desc_season">Planifiez une playlist sur une p&eacute;riode qui se r&eacute;p&egrave;te chaque ann&eacute;e.</div>
<div id="seasonRules"></div>
<div class="btn-row"><button type="button" class="btn" onclick="seasonAdd()" data-i18n="btn_season_add">+ Ajouter une p&eacute;riode</button><button type="button" class="btn btn-save" id="seasonSaveBtn" onclick="seasonSave()" data-i18n="btn_season_save">&#x1F4BE; Enregistrer les p&eacute;riodes</button></div>
<div id="seasonMsg" class="hint"></div>
</div>
<div class="btn-row">
<button type="submit" class="btn btn-save" data-i18n="btn_save">&#x1F4BE; Enregistrer</button>
<button type="button" class="btn btn-reboot" onclick="saveAndReboot()" data-i18n="btn_save_reboot">&#x1F504; Enreg. &amp; Red&eacute;marrer</button>
<button type="button" class="btn btn-del" onclick="doReboot()" data-i18n="btn_reboot">&#x1F504; Red&eacute;marrer</button>
<button type="button" class="btn btn-resume" onclick="dmdResume()" data-i18n="btn_resume">&#x25B6; Reprendre DMD</button>
</div>
</form>
<div id="msg" class="msg"></div>
<script>
const HELP_I18N={
fr:{help_link:'Aide',help_title:'Bienvenue sur la configuration du DMD',help_intro:'Voici ce qu\'il reste à vérifier avant de sauvegarder, et un résumé de ce que permet cette interface.',help_checklist_title:'À vérifier avant de sauvegarder',help_check_ip:'IP Recalbox renseignée (page Wi-Fi)',help_check_playlist:'Playlist par défaut renseignée (page Playlist)',help_check_wifi:'Le Wi-Fi est déjà validé à ce stade — inutile d\'y retoucher, sauf si vous voulez le changer',help_url_reminder:'Cette page reste accessible à tout moment en tapant l\'IP du DMD dans un navigateur — actuellement {ip}',help_features_title:'Ce que permet cette interface',help_feat_playlists:'GIFs (page Médias) : ajouter des GIFs sur la carte SD (upload direct depuis le navigateur, création de dossiers) — les playlists qui référencent un dossier modifié sont mises à jour automatiquement',help_feat_clock:'Horloge (page Horloge) : thème, couleur néon, intervalle et durée d\'affichage, fuseau horaire',help_feat_display:'Affichage (page Affichage) : luminosité, démarrage silencieux, hi-score/infos/RetroAchievements. Playlist (cette page) : sélection de la playlist par défaut, création/suppression de playlists à partir des dossiers de GIFs',help_feat_network:'Réseau (page Wi-Fi) : IP Recalbox (connexion MQTT/UDP), Wi-Fi (réseau, mot de passe, IP statique)'},
en:{help_link:'Help',help_title:'Welcome to the DMD configuration',help_intro:'Here is what\'s left to check before saving, and a summary of what this interface lets you do.',help_checklist_title:'To check before saving',help_check_ip:'Recalbox IP filled in (Wi-Fi page)',help_check_playlist:'Default playlist filled in (Playlist page)',help_check_wifi:'Wi-Fi is already validated at this stage — no need to touch it again, unless you want to change it',help_url_reminder:'This page stays accessible at any time by typing the DMD\'s IP in a browser — currently {ip}',help_features_title:'What this interface lets you do',help_feat_playlists:'GIFs (Media page): add GIFs to the SD card (direct upload from the browser, folder creation) — playlists referencing a modified folder are updated automatically',help_feat_clock:'Clock (Clock page): theme, custom neon color, display interval and duration, time zone',help_feat_display:'Display (Display page): brightness, silent boot, hi-score/info/RetroAchievements. Playlist (this page): default playlist selection, creating/deleting playlists from GIF folders',help_feat_network:'Network (Wi-Fi page): Recalbox IP (MQTT/UDP connection), Wi-Fi (network, password, static IP)'},
es:{help_link:'Ayuda',help_title:'Bienvenido a la configuración del DMD',help_intro:'Esto es lo que falta comprobar antes de guardar, y un resumen de lo que permite esta interfaz.',help_checklist_title:'A comprobar antes de guardar',help_check_ip:'IP de Recalbox indicada (página Wi-Fi)',help_check_playlist:'Playlist por defecto indicada (página Playlist)',help_check_wifi:'El Wi-Fi ya está validado en esta etapa — no hace falta tocarlo, salvo que quiera cambiarlo',help_url_reminder:'Esta página sigue accesible en cualquier momento escribiendo la IP del DMD en un navegador — actualmente {ip}',help_features_title:'Qué permite esta interfaz',help_feat_playlists:'GIFs (página Medios): añadir GIFs a la tarjeta SD (subida directa desde el navegador, creación de carpetas) — las playlists que referencian una carpeta modificada se actualizan automáticamente',help_feat_clock:'Reloj (página Reloj): tema, color neón personalizado, intervalo y duración de visualización, zona horaria',help_feat_display:'Pantalla (página Pantalla): brillo, arranque silencioso, hi-score/info/RetroAchievements. Playlist (esta página): selección de la playlist por defecto, creación/eliminación de playlists a partir de las carpetas de GIFs',help_feat_network:'Red (página Wi-Fi): IP de Recalbox (conexión MQTT/UDP), Wi-Fi (red, contraseña, IP estática)'}
};
function showHelpModal(){
  document.getElementById('helpBackdrop').classList.add('show');
  const p=document.getElementById('helpUrlReminder');
  if(p) p.textContent=((HELP_I18N[currentLang]&&HELP_I18N[currentLang].help_url_reminder)||HELP_I18N.fr.help_url_reminder).replace('{ip}',window.location.host);
}
function closeHelpModal(){document.getElementById('helpBackdrop').classList.remove('show');}
const PAGE_I18N={
fr:{title:'RecalBox DMD - Playlist',h1:'Playlist',sec_playlist:'&#x1F4BF; Playlist',lbl_playlist_file:'Playlist par défaut',hint_playlist_bg:'Choisir une playlist active automatiquement le fond « Playlist de GIFs » (page Widgets).',lbl_random:'Lecture aléatoire',lbl_delete_playlist:'Supprimer',btn_delete_playlist:'&#x1F5D1; Supprimer playlist',msg_confirm_reboot:'Redémarrer l\'ESP32 ?',msg_rebooting:'Redémarrage...',msg_select_playlist:'Sélectionnez une playlist à supprimer',msg_confirm_delete:'Supprimer ${0} ?',msg_confirm_delete_default:'ATTENTION : ${0} est actuellement la playlist par defaut ! La supprimer peut empecher le DMD de demarrer normalement. Continuer ?',msg_deleting:'Suppression...',sec_manage_playlists:'&#x2699; Gestion des playlists',desc_gen_playlist:'Cochez des dossiers pour générer une nouvelle playlist. &#x26A0;&#xFE0F; La création n\'est performante que sur des dossiers avec un nombre limité de fichiers. Pour des playlists contenant des dossiers conséquents, passez par l\'utilitaire RecalboxDMD_tool sur PC.',btn_select_all:'Tout sélectionner',btn_select_none:'Rien sélectionner',lbl_playlist_name:'Nom playlist',placeholder_playlist_name:'ex: MaPlaylist',btn_gen_playlist:'&#x2699; Générer playlist',msg_no_playlist_name:'Donnez un nom à la playlist',msg_select_folder:'Choisissez au moins un dossier',msg_generating:'Generation...',lbl_load_playlist:'Modifier une playlist existante',msg_scanning:'Analyse',msg_gen_busy:'Generation deja en cours ailleurs',msg_gen_start_error:'Impossible de demarrer la generation',msg_gen_leave_warning:'Une generation de playlist est en cours. Quitter la page ?',btn_stop_gen:'&#x23F9; Arreter',msg_confirm_stop_gen:'Arreter la generation ? La playlist en cours de creation sera supprimee.',msg_stopping_gen:'Arret playlist en cours, veuillez patienter...',msg_stop_gen_failed:'Echec de la demande d\'arret (reseau) -- reessayez',...HELP_I18N.fr},
en:{title:'RecalBox DMD - Playlist',h1:'Playlist',sec_playlist:'&#x1F4BF; Playlist',lbl_playlist_file:'Default playlist',hint_playlist_bg:'Choosing a playlist automatically sets the background to “GIF playlist” (Widgets page).',lbl_random:'Random playback',lbl_delete_playlist:'Delete',btn_delete_playlist:'&#x1F5D1; Delete playlist',msg_confirm_reboot:'Reboot the ESP32?',msg_rebooting:'Rebooting...',msg_select_playlist:'Select a playlist to delete',msg_confirm_delete:'Delete ${0}?',msg_confirm_delete_default:'WARNING: ${0} is currently the default playlist! Deleting it may prevent the DMD from starting normally. Continue?',msg_deleting:'Deleting...',sec_manage_playlists:'&#x2699; Playlist management',desc_gen_playlist:'Check folders to generate a new playlist. &#x26A0;&#xFE0F; Generation is only fast on folders with a limited number of files. For playlists covering large folders, use the RecalboxDMD_tool utility on PC instead.',btn_select_all:'Select all',btn_select_none:'Select none',lbl_playlist_name:'Playlist name',placeholder_playlist_name:'e.g. MyPlaylist',btn_gen_playlist:'&#x2699; Generate playlist',msg_no_playlist_name:'Please name the playlist',msg_select_folder:'Select at least one folder',msg_generating:'Generating...',lbl_load_playlist:'Edit an existing playlist',msg_scanning:'Scanning',msg_gen_busy:'A generation is already running',msg_gen_start_error:'Could not start generation',msg_gen_leave_warning:'A playlist generation is in progress. Leave the page?',btn_stop_gen:'&#x23F9; Stop',msg_confirm_stop_gen:'Stop generation? The playlist being created will be deleted.',msg_stopping_gen:'Stopping playlist generation, please wait...',msg_stop_gen_failed:'Stop request failed (network) -- please retry',...HELP_I18N.en},
es:{title:'RecalBox DMD - Playlist',h1:'Playlist',sec_playlist:'&#x1F4BF; Lista',lbl_playlist_file:'Lista predeterminada',hint_playlist_bg:'Elegir una lista activa automáticamente el fondo « Lista de GIFs » (página Widgets).',lbl_random:'Reproducción aleatoria',lbl_delete_playlist:'Eliminar',btn_delete_playlist:'&#x1F5D1; Eliminar lista',msg_confirm_reboot:'¿Reiniciar el ESP32?',msg_rebooting:'Reiniciando...',msg_select_playlist:'Selecciona una lista para eliminar',msg_confirm_delete:'¿Eliminar ${0}?',msg_confirm_delete_default:'ATENCIÓN: ¡${0} es actualmente la lista predeterminada! Eliminarla puede impedir que el DMD arranque normalmente. ¿Continuar?',msg_deleting:'Eliminando...',sec_manage_playlists:'&#x2699; Gestión de listas',desc_gen_playlist:'Marque las carpetas para generar una nueva lista. &#x26A0;&#xFE0F; La creación solo es rápida en carpetas con un número limitado de archivos. Para listas con carpetas voluminosas, use la utilidad RecalboxDMD_tool en el PC.',btn_select_all:'Seleccionar todo',btn_select_none:'Deseleccionar todo',lbl_playlist_name:'Nombre de la lista',placeholder_playlist_name:'ej: MiLista',btn_gen_playlist:'&#x2699; Generar lista',msg_no_playlist_name:'Póngale un nombre a la lista',msg_select_folder:'Elija al menos una carpeta',msg_generating:'Generando...',lbl_load_playlist:'Editar una lista existente',msg_scanning:'Analizando',msg_gen_busy:'Ya hay una generación en curso',msg_gen_start_error:'No se pudo iniciar la generación',msg_gen_leave_warning:'Hay una generación de lista en curso. ¿Salir de la página?',btn_stop_gen:'&#x23F9; Detener',msg_confirm_stop_gen:'¿Detener la generación? La lista en creación se eliminará.',msg_stopping_gen:'Deteniendo la generación de la lista, espere...',...HELP_I18N.es}
};
let currentLang='fr';
function showPageLoadingOverlay(){var el=document.getElementById('pageLoadingOverlay');if(el)el.style.display='flex';}
function hidePageLoadingOverlay(){var el=document.getElementById('pageLoadingOverlay');if(el)el.style.display='none';}
let _plNameAutoFilled=false; // suivi de la suggestion auto de nom (voir updatePlaylistNameSuggestion())
function tr(k){return (PAGE_I18N[currentLang]&&PAGE_I18N[currentLang][k])||(window.CFG_I18N&&CFG_I18N[currentLang]&&CFG_I18N[currentLang][k])||PAGE_I18N.fr[k]||(window.CFG_I18N&&CFG_I18N.fr&&CFG_I18N.fr[k])||k;}
function trTpl(k,v){return tr(k).replace('${0}',v);}
function applyLang(backendLang){
  const stored=localStorage.getItem('dmd_lang');
  if(stored&&PAGE_I18N[stored]){currentLang=stored;}
  else if(backendLang&&PAGE_I18N[backendLang]){currentLang=backendLang;}
  else{const nav=(navigator.language||'').substring(0,2);currentLang=PAGE_I18N[nav]?nav:'fr';}
  document.documentElement.lang=currentLang;
  document.title=tr('title');
  document.querySelectorAll('[data-i18n]').forEach(function(el){el.innerHTML=tr(el.dataset.i18n);});
  document.querySelectorAll('[data-i18n-placeholder]').forEach(function(el){el.placeholder=tr(el.dataset.i18nPlaceholder);});
  document.getElementById('langSelect').value=currentLang;
}
function setLang(code){
  localStorage.setItem('dmd_lang',code);
  applyLang();
  fetch('/save-language',{method:'POST',body:'language='+code,headers:{'Content-Type':'application/x-www-form-urlencoded'}}).catch(function(){});
}
let _formDirty=false;
// v69 -- brouillon PARTAGE : tous les reglages modifies sur n'importe quelle page restent en attente (localStorage) et sont envoyes ENSEMBLE par n'importe quel bouton
// Enregistrer / Enreg. & Redemarrer, de n'importe quelle page. Pour QUITTER (Reprendre DMD / Redemarrer) avec des reglages non enregistres, une boite de dialogue le signale et
// propose Enregistrer / Quitter quand meme (confirmLeave). Aucune alerte ailleurs : naviguer entre les pages ou fermer l'onglet reste libre.
const DMD_DRAFT_KEYS=['dmd_draft_home','dmd_draft_basic','dmd_draft_playlist','dmd_draft_network','dmd_draft_clock','dmd_draft_widgets'];
function anyDraft(){try{return DMD_DRAFT_KEYS.some(function(k){return localStorage.getItem(k)!==null;});}catch(e){return false;}}
function allBody(own){const p=new URLSearchParams();DMD_DRAFT_KEYS.forEach(function(k){try{const raw=localStorage.getItem(k);if(!raw)return;const o=JSON.parse(raw);Object.keys(o).forEach(function(id){const v=o[id];if((v===''&&!/^(clk_anim_|clk_digit_|deco_ev_)/.test(id))||v===undefined||v===null)return;if(/^(wifi_|bluetooth_)/.test(id))return;p.set(id,(typeof v==='boolean')?(v?'1':'0'):String(v));});}catch(e){}});if(own)own.forEach(function(v,k){p.set(k,v);});return p;}
function clearAllDrafts(){DMD_DRAFT_KEYS.forEach(function(k){try{localStorage.removeItem(k);}catch(e){}});}
// Boite de dialogue de SORTIE (Reprendre DMD / Redemarrer) : s'il reste des reglages non enregistres, elle l'indique et propose Enregistrer / Quitter quand meme (+ Annuler pour rester). Rien ne s'affiche sinon.
let _leaveBox=null;
function saveAllNow(){if(typeof saveConfig==='function')return Promise.resolve(saveConfig());const f=(typeof queuedFetch==='function')?queuedFetch:fetch;return f('/save',{method:'POST',body:allBody(null),headers:{'Content-Type':'application/x-www-form-urlencoded'}}).then(function(r){return r.text();}).then(function(x){if(x.includes('OK'))clearAllDrafts();}).catch(function(){});}
function confirmLeave(proceed){
  if(!anyDraft()){proceed(false);return;}
  const T={fr:{m:"Des modifications ne sont pas enregistrées.",s:"Enregistrer",q:"Quitter quand même",c:"Annuler"},en:{m:"Some changes are not saved.",s:"Save",q:"Leave anyway",c:"Cancel"},es:{m:"Hay cambios sin guardar.",s:"Guardar",q:"Salir de todos modos",c:"Cancelar"}};
  const L=T[document.documentElement.lang]||T.fr;
  if(_leaveBox){_leaveBox.remove();_leaveBox=null;}
  const ov=document.createElement('div');ov.style.cssText='position:fixed;left:0;top:0;right:0;bottom:0;z-index:100;background:rgba(0,0,0,.65);display:flex;align-items:center;justify-content:center;padding:16px';
  const bx=document.createElement('div');bx.style.cssText='background:#1a1a2e;color:#fff;border:2px solid #ffd146;border-radius:10px;padding:18px 20px;max-width:420px;width:100%;text-align:center;font-size:15px';
  const mt=document.createElement('div');mt.textContent=L.m;mt.style.cssText='margin-bottom:14px;font-weight:bold';bx.appendChild(mt);
  const row=document.createElement('div');row.style.cssText='display:flex;gap:10px;justify-content:center;flex-wrap:wrap';
  const close=function(){ov.remove();_leaveBox=null;};
  const mk=function(txt,css,fn){const x=document.createElement('button');x.type='button';x.textContent=txt;x.style.cssText='cursor:pointer;border-radius:6px;padding:8px 14px;font-size:14px;'+css;x.onclick=fn;row.appendChild(x);return x;};
  mk(L.s,'border:0;background:#ffd146;color:#1a1a2e;font-weight:bold',function(){close();saveAllNow().then(function(){if(!anyDraft())proceed(false);});});
  mk(L.q,'border:1px solid #fff;background:transparent;color:#fff',function(){close();clearAllDrafts();if(typeof _formDirty!=='undefined')_formDirty=false;proceed(true);});
  mk(L.c,'border:0;background:transparent;color:#aaa;text-decoration:underline',close);
  bx.appendChild(row);ov.appendChild(bx);document.body.appendChild(ov);_leaveBox=ov;
}
function stripAccents(s){return s.normalize('NFD').replace(new RegExp('['+String.fromCharCode(768)+'-'+String.fromCharCode(879)+']','g'),'').replace(/[^ -~]/g,'?');}
function showMsg(txt,ok){const el=document.getElementById('msg');el.textContent=txt;el.className='msg '+(ok?'ok':'err');el.style.display='block';if(window._msgTimer)clearTimeout(window._msgTimer);window._msgTimer=setTimeout(()=>{el.style.display='none';},5000);fetch('/dmd-pause',{method:'POST',body:new URLSearchParams({msg:stripAccents(txt),color:ok?'1':'2'}),headers:{'Content-Type':'application/x-www-form-urlencoded'}}).catch(()=>{});}
function showMsgLocal(txt,ok){const el=document.getElementById('msg');el.textContent=txt;el.className='msg '+(ok?'ok':'err');el.style.display='block';if(window._msgTimer)clearTimeout(window._msgTimer);window._msgTimer=setTimeout(()=>{el.style.display='none';},5000);}
function serialize(){return new URLSearchParams({playlist:document.getElementById('playlist').value,random:document.getElementById('random').checked?'1':'0'});}
const DRAFT_KEY='dmd_draft_playlist';
const DRAFT_FIELDS=['playlist','random'];
function loadDraft(){try{const raw=localStorage.getItem(DRAFT_KEY);return raw?JSON.parse(raw):null;}catch(e){return null;}}
function saveDraft(){const o={};DRAFT_FIELDS.forEach(id=>{const el=document.getElementById(id);if(!el)return;o[id]=(el.type==='checkbox')?el.checked:el.value;});localStorage.setItem(DRAFT_KEY,JSON.stringify(o));}
function clearDraft(){localStorage.removeItem(DRAFT_KEY);}
function checkEssentialFields(){return fetch('/load').then(r=>r.json()).then(d=>{const missing=[];if(!d.wifi_ssid)missing.push(tr('essential_wifi'));if(d.deco_bg!=='1'&&!d.playlist)missing.push(tr('essential_playlist'));if(d.deco_bg!=='1'&&!d.recalbox_ip)missing.push(tr('essential_ip'));if(!missing.length)return true;return confirm(tr('msg_essential_missing').replace('{fields}',missing.join(', ')));}).catch(()=>true);}
function saveConfig(e){if(e&&e.preventDefault)e.preventDefault();showMsg(tr('msg_saving'),true);return fetch('/save',{method:'POST',body:allBody(serialize()),headers:{'Content-Type':'application/x-www-form-urlencoded'}}).then(r=>r.text()).then(t=>{showMsg(t.includes('OK')?tr('msg_saving'):t,t.includes('OK'));if(t.includes('OK')){_formDirty=false;clearAllDrafts();}}).catch(()=>showMsg(tr('msg_net_error'),false));}
function doReboot(skipConfirm){checkEssentialFields().then(ok=>{if(!ok)return;if(!skipConfirm&&!confirm(tr('msg_confirm_reboot')))return;confirmLeave(function(){showMsg(tr('msg_rebooting'),true);fetch('/reboot').catch(()=>{});});});}
function saveAndReboot(){saveConfig().then(()=>setTimeout(()=>doReboot(true),400));}
function dmdResume(){checkEssentialFields().then(ok=>{if(!ok)return;confirmLeave(function(discarded){fetch('/dmd-resume',{method:'POST'}).then(()=>{showMsgLocal(tr('msg_dmd_resumed'),true);if(discarded)setTimeout(()=>location.reload(),1200);}).catch(()=>showMsg(tr('msg_net_error'),false));});});}
async function fillPlaylists(selVal){
  for(let attempt=0;attempt<5;attempt++){
    try{
      const pl=await(await fetch('/lsplaylists')).json();
      const sel=document.getElementById('playlist');const del=document.getElementById('deletePlaylistSelect');const load=document.getElementById('loadPlaylistSelect');
      sel.innerHTML='';del.innerHTML='';load.innerHTML='';
      const opt=document.createElement('option');opt.value='';opt.textContent='---';sel.appendChild(opt);
      const opt2=document.createElement('option');opt2.value='';opt2.textContent='---';del.appendChild(opt2);
      const opt3=document.createElement('option');opt3.value='';opt3.textContent='---';load.appendChild(opt3);
      pl.forEach(p=>{const o=document.createElement('option');o.value=p;o.textContent=p;if(p===selVal)o.selected=true;sel.appendChild(o);const o2=document.createElement('option');o2.value=p;o2.textContent=p;del.appendChild(o2);const o3=document.createElement('option');o3.value=p;o3.textContent=p;load.appendChild(o3);});
      if(typeof markSeasonal==='function')markSeasonal();   /* v401 : cadran sur les playlists saisonnieres */
      return;
    }catch(e){ if(attempt<4) await new Promise(r=>setTimeout(r,500)); }
  }
}
function deletePlaylist(){const name=document.getElementById('deletePlaylistSelect').value;if(!name){showMsg(tr('msg_select_playlist'),false);return;}
  if(seasonUsed.has(name)&&!confirm(trTpl('season_del_warn',name)))return;   /* v401 : playlist utilisee par une periode saisonniere */
  const isDefault=document.getElementById('playlist').value===name;
  if(isDefault){if(!confirm(trTpl('msg_confirm_delete_default',name)))return;}
  else if(!confirm(trTpl('msg_confirm_delete',name)))return;
  showMsgLocal(tr('msg_deleting'),true);
  fetch('/delete-playlist',{method:'POST',body:new URLSearchParams({name:name}),headers:{'Content-Type':'application/x-www-form-urlencoded'}}).then(r=>r.text()).then(t=>{showMsg(t,t.includes('OK'));fillPlaylists('');}).catch(()=>showMsg(tr('msg_net_error'),false));}
function readDirsCache(){
  try{
    const raw=sessionStorage.getItem('dmd_gifdirs_cache');
    return raw?JSON.parse(raw):null;
  }catch(e){return null;}
}
function writeDirsCache(dirs){
  try{sessionStorage.setItem('dmd_gifdirs_cache',JSON.stringify(dirs));}catch(e){}
}
function renderGenDirs(dirs){
  const list=document.getElementById('genDirList');
  const sorted=dirs.slice().sort((a,b)=>{
    const na=(a&&typeof a==='object')?a.name:a;
    const nb=(b&&typeof b==='object')?b.name:b;
    return na.localeCompare(nb);
  });
  list.innerHTML='';
  sorted.forEach(d=>{
    const name=(d&&typeof d==='object')?d.name:d;
    const row=document.createElement('label');
    row.innerHTML='<input type="checkbox" value="'+name+'"><span class="name">&#x1F4C1; '+name+'</span>';
    list.appendChild(row);
  });
}
async function loadGenDirs(){
  const cached=readDirsCache();
  if(cached&&cached.length)renderGenDirs(cached);
  for(let attempt=0;attempt<5;attempt++){
    if(attempt>0)await new Promise(r=>setTimeout(r,500));
    try{
      const dirs=await(await fetch('/lsgifdirs')).json();
      if(!dirs.length&&attempt<4)continue;
      renderGenDirs(dirs);
      writeDirsCache(dirs);
      return;
    }catch(e){}
  }
}
function selectAllGenDirs(v){document.querySelectorAll('#genDirList input').forEach(i=>i.checked=v);updatePlaylistNameSuggestion();}
function updatePlaylistNameSuggestion(){
  if(document.getElementById('loadPlaylistSelect').value)return;
  const checked=[].slice.call(document.querySelectorAll('#genDirList input:checked'));
  const nameEl=document.getElementById('playlistName');
  if(checked.length===1){
    if(_plNameAutoFilled||nameEl.value==='') { nameEl.value=checked[0].value; _plNameAutoFilled=true; }
  } else if(_plNameAutoFilled){
    nameEl.value=''; _plNameAutoFilled=false;
  }
}
document.getElementById('genDirList').addEventListener('change',function(e){if(e.target&&e.target.type==='checkbox')updatePlaylistNameSuggestion();});
document.getElementById('playlistName').addEventListener('focus',function(){if(_plNameAutoFilled){this.value='';_plNameAutoFilled=false;}});
function loadPlaylistForEdit(){
  const raw=document.getElementById('loadPlaylistSelect').value;
  if(!raw){
    selectAllGenDirs(false);
    document.getElementById('playlistName').value='';
    _plNameAutoFilled=false;
    return;
  }
  const name=raw.replace(/\.txt$/i,'');
  _plNameAutoFilled=false;
  document.getElementById('playlistName').value=name;
  fetch('/playlist-dirs?name='+encodeURIComponent(name)).then(r=>r.json()).then(dirs=>{
    document.querySelectorAll('#genDirList input[type=checkbox]').forEach(c=>{c.checked=dirs.indexOf(c.value)>=0;});
  }).catch(()=>showMsg(tr('msg_net_error'),false));
}
function setPageBusy(busy){document.querySelectorAll('button,input,select').forEach(e=>{if(e.id!=='genStopBtn')e.disabled=busy;});document.body.classList.toggle('gen-busy',busy);
  document.getElementById('genStopBtn').style.display=busy?'inline-block':'none';
  if(busy)document.getElementById('genStopBtn').disabled=false;
  _pageBusy=busy; refreshBeforeUnload();
}
let _pageBusy=false;
function refreshBeforeUnload(){
  window.onbeforeunload = _pageBusy ? function(){return tr('msg_gen_leave_warning');} : null;
}
let _stopRequestPending=false;
async function stopGeneratePlaylist(){
  if(!confirm(tr('msg_confirm_stop_gen')))return;
  const msgEl=document.getElementById('msg');
  if(window._msgTimer)clearTimeout(window._msgTimer);
  msgEl.className='msg ok';msgEl.style.display='block';msgEl.textContent=tr('msg_stopping_gen');
  document.getElementById('genStopBtn').disabled=true;
  _stopRequestPending=true;
  let ok=false;
  for(let attempt=0;attempt<3&&!ok;attempt++){
    if(attempt>0)await new Promise(r=>setTimeout(r,500));
    try{const r=await fetch('/generate-playlist-stop',{method:'POST'});ok=r.ok;}catch(e){ok=false;}
  }
  _stopRequestPending=false;
  if(!ok){
    msgEl.className='msg err';
    msgEl.textContent=tr('msg_stop_gen_failed');
    document.getElementById('genStopBtn').disabled=false;
  }
}
async function generatePlaylist(){
  const name=document.getElementById('playlistName').value.trim();
  const dirs=[].slice.call(document.querySelectorAll('#genDirList input:checked')).map(i=>i.value).join(',');
  if(!name){showMsg(tr('msg_no_playlist_name'),false);return;}
  if(!dirs){showMsg(tr('msg_select_folder'),false);return;}
  setPageBusy(true);
  const msgEl=document.getElementById('msg');
  if(window._msgTimer)clearTimeout(window._msgTimer);
  msgEl.className='msg ok';msgEl.style.display='block';msgEl.textContent=tr('msg_generating');
  function finishGen(resultText,ok){
    msgEl.textContent=resultText||tr('msg_gen_start_error');
    msgEl.className='msg '+(ok?'ok':'err');
    if(window._msgTimer)clearTimeout(window._msgTimer);
    window._msgTimer=setTimeout(()=>{msgEl.style.display='none';},5000);
    fetch('/dmd-pause',{method:'POST',body:new URLSearchParams({msg:stripAccents(resultText||''),color:'1'}),headers:{'Content-Type':'application/x-www-form-urlencoded'}}).catch(()=>{});
    document.getElementById('playlistName').value='';
    fillPlaylists('');
  }
  let started=false;
  try{
    const r=await fetch('/generate-playlist',{method:'POST',body:new URLSearchParams({name:name,dirs:dirs}),headers:{'Content-Type':'application/x-www-form-urlencoded'}});
    const t=await r.text();
    started=t.includes('STARTED');
    if(!started){
      if(r.ok&&t.startsWith('OK')){
        finishGen(t,true);
        setPageBusy(false);
        return;
      }
      msgEl.textContent=(r.status===409)?tr('msg_gen_busy'):t;msgEl.className='msg err';
      if(window._msgTimer)clearTimeout(window._msgTimer);
      window._msgTimer=setTimeout(()=>{msgEl.style.display='none';},5000);
    }
  }catch(e){
    try{
      const st=await(await fetch('/generate-playlist-status')).json();
      started=!!st.active;
    }catch(e2){started=false;}
    if(!started){
      msgEl.textContent=tr('msg_net_error');msgEl.className='msg err';
      if(window._msgTimer)clearTimeout(window._msgTimer);
      window._msgTimer=setTimeout(()=>{msgEl.style.display='none';},5000);
    }
  }
  if(!started){setPageBusy(false);return;}
  while(true){
    await new Promise(res=>setTimeout(res,700));
    if(_stopRequestPending)continue;
    let st;
    try{
      const ctrl=new AbortController();
      const abortTimer=setTimeout(()=>ctrl.abort(),25000);
      st=await(await fetch('/generate-playlist-status',{signal:ctrl.signal})).json();
      clearTimeout(abortTimer);
    }catch(e){continue;}
    if(!st.active){
      finishGen(st.result,st.done);
      break;
    }
    msgEl.textContent=tr('msg_scanning')+': '+st.dir+' ('+st.dirIdx+'/'+st.totalDirs+') - '+st.curDirGifs+' GIFs ('+st.gifs+' total)';
  }
  setPageBusy(false);
}
// v64 -- BUG REEL corrige, voir le commentaire complet dans WEB_CONFIG_HTML
// (page Affichage) -- meme fix duplique ici (gel reseau du DMD => fetch qui
// ne resout ni ne rejette jamais, .catch() existant inutile dans ce cas).
function fetchTimeout(u,o,ms){const c=new AbortController();const t=setTimeout(()=>c.abort(),ms);return fetch(u,Object.assign({},o,{signal:c.signal})).finally(()=>clearTimeout(t));}
function fetchLoadRetry(){return fetchTimeout('/load',{},45000).catch(()=>fetchTimeout('/load',{},45000)).then(r=>r.json());}
function loadConfig(){const draft=loadDraft();return fetchLoadRetry().then(d=>{
  // v113 -- BUG REEL corrige : une chaine VIDE laissee dans le brouillon
  // (ex. un champ nombre momentanement vide pendant une frappe, sauvegarde
  // par saveDraft() a CHAQUE evenement 'input') passait le test
  // "!==undefined" et ecrasait donc silencieusement la vraie valeur
  // sauvegardee cote serveur a chaque rechargement de page -- observe en
  // reel sur clock_interval/clock_duration (champs vides a l'ouverture,
  // PUIS ecrits a 0 dans config.ini par la sauvegarde suivante, symptome
  // "les champs sont a zero apres F5"). Une chaine vide est desormais
  // traitee comme "pas de brouillon pour ce champ" -- ne change rien pour
  // les cases a cocher (false !== '').
  const g=(k,dv)=>(draft&&draft[k]!==undefined&&draft[k]!=='')?draft[k]:dv;
  fillPlaylists((wdGet().deco_bg==='1')?'':g('playlist',d.playlist||''));   /* v352 : fond « widgets seuls » en attente = aucune playlist */
  document.getElementById('random').checked=g('random',d.random==='1');
  if(draft)_formDirty=true;
}).catch(()=>showMsg(tr('msg_load_error'),false));}
fetchTimeout('/lang',{},45000).then(r=>r.json()).then(d=>{applyLang(d.language);if(d.first_boot==='1'&&!sessionStorage.getItem('dmd_help_seen')){sessionStorage.setItem('dmd_help_seen','1');showHelpModal();}return loadConfig();}).catch(()=>{applyLang();return loadConfig();}).then(loadGenDirs).finally(hidePageLoadingOverlay);
/* v401 -- PLANIFICATION SAISONNIERE : regles de /playlists/seasons.ini (GET/POST /season-rules). Enregistrement IMMEDIAT par son propre bouton (fichier sur la SD, pas config.ini : hors brouillon partage). Meme logique de chevauchement que playlist_seasons.h (firmware) : le serveur refuse (409) deux periodes EXCLUSIVES qui se recouvrent. */
Object.assign(PAGE_I18N.fr,{sec_season:'&#x1F384; Playlists saisonni&egrave;res',desc_season:'Planifiez une playlist sur une p&eacute;riode qui se r&eacute;p&egrave;te chaque ann&eacute;e (f&ecirc;tes du calendrier ou dates libres). <b>Exclusive</b> : remplace la playlist par d&eacute;faut. <b>Mix&eacute;e</b> : s\'ajoute &agrave; la playlist par d&eacute;faut. Pris en compte au changement de jour ou au red&eacute;marrage. &#x1F552; marque, dans les listes de playlists, celles qui sont utilis&eacute;es par une p&eacute;riode.',btn_season_add:'+ Ajouter une p&eacute;riode',btn_season_save:'&#x1F4BE; Enregistrer les p&eacute;riodes',season_free:'Dates libres',fete_halloween:'Halloween',fete_noel:'No&euml;l',fete_nouvelan:'Nouvel An',fete_valentin:'Saint-Valentin',fete_paques:'P&acirc;ques',season_from:'du',season_to:'au',season_mode_excl:'Exclusive',season_mode_mix:'Mix&eacute;e',season_none:'Aucune p&eacute;riode planifi&eacute;e.',season_max:'8 p&eacute;riodes au maximum.',season_need_playlist:'Choisissez une playlist pour chaque p&eacute;riode.',season_err_dates:'Dates invalides (format JJ/MM, les deux dates sont n&eacute;cessaires pour des dates libres).',season_err_overlap:'Refus&eacute; : deux p&eacute;riodes exclusives se recouvrent.',season_err_line:'Enregistrement refus&eacute; par le DMD.',season_saved:'P&eacute;riodes enregistr&eacute;es.',season_conf_block:'Recouvre la p&eacute;riode ${0} : deux p&eacute;riodes exclusives ne peuvent pas se recouvrir.',season_conf_warn:'Recouvre la p&eacute;riode ${0} (autoris&eacute; : l\'une est mix&eacute;e ; l\'exclusive l\'emporte).',season_absent:'(absente)',season_del:'Supprimer',season_del_warn:'La playlist « ${0} » est utilisée par une période de playlists saisonnières. Si vous la supprimez, cette période sera ignorée (le DMD jouera la playlist par défaut). Supprimer quand même ?'});
Object.assign(PAGE_I18N.en,{sec_season:'&#x1F384; Seasonal playlists',desc_season:'Schedule a playlist for a period that repeats every year (calendar holidays or custom dates). <b>Exclusive</b>: replaces the default playlist. <b>Mixed</b>: is added to the default playlist. Applied at the day change or at the next restart. &#x1F552; marks, in the playlist lists, the playlists used by a period.',btn_season_add:'+ Add a period',btn_season_save:'&#x1F4BE; Save periods',season_free:'Custom dates',fete_halloween:'Halloween',fete_noel:'Christmas',fete_nouvelan:'New Year',fete_valentin:'Valentine\'s Day',fete_paques:'Easter',season_from:'from',season_to:'to',season_mode_excl:'Exclusive',season_mode_mix:'Mixed',season_none:'No scheduled period.',season_max:'8 periods maximum.',season_need_playlist:'Choose a playlist for each period.',season_err_dates:'Invalid dates (DD/MM format, both dates are required for custom dates).',season_err_overlap:'Refused: two exclusive periods overlap.',season_err_line:'Save refused by the DMD.',season_saved:'Periods saved.',season_conf_block:'Overlaps period ${0}: two exclusive periods cannot overlap.',season_conf_warn:'Overlaps period ${0} (allowed: one is mixed; the exclusive one wins).',season_absent:'(missing)',season_del:'Delete',season_del_warn:'The playlist “${0}” is used by a seasonal playlist period. If you delete it, that period will be ignored (the DMD will play the default playlist). Delete anyway?'});
Object.assign(PAGE_I18N.es,{sec_season:'&#x1F384; Listas de temporada',desc_season:'Programa una lista para un per&iacute;odo que se repite cada a&ntilde;o (fiestas del calendario o fechas libres). <b>Exclusiva</b>: sustituye a la lista predeterminada. <b>Mixta</b>: se a&ntilde;ade a la lista predeterminada. Se aplica al cambiar de d&iacute;a o al reiniciar. &#x1F552; marca, en las listas de playlists, las que usa un per&iacute;odo.',btn_season_add:'+ A&ntilde;adir un per&iacute;odo',btn_season_save:'&#x1F4BE; Guardar per&iacute;odos',season_free:'Fechas libres',fete_halloween:'Halloween',fete_noel:'Navidad',fete_nouvelan:'A&ntilde;o Nuevo',fete_valentin:'San Valent&iacute;n',fete_paques:'Pascua',season_from:'del',season_to:'al',season_mode_excl:'Exclusiva',season_mode_mix:'Mixta',season_none:'Ning&uacute;n per&iacute;odo programado.',season_max:'M&aacute;ximo 8 per&iacute;odos.',season_need_playlist:'Elige una lista para cada per&iacute;odo.',season_err_dates:'Fechas no v&aacute;lidas (formato DD/MM, hacen falta las dos fechas en fechas libres).',season_err_overlap:'Rechazado: dos per&iacute;odos exclusivos se solapan.',season_err_line:'Guardado rechazado por el DMD.',season_saved:'Per&iacute;odos guardados.',season_conf_block:'Se solapa con el per&iacute;odo ${0}: dos per&iacute;odos exclusivos no pueden solaparse.',season_conf_warn:'Se solapa con el per&iacute;odo ${0} (permitido: uno es mixto; gana el exclusivo).',season_absent:'(ausente)',season_del:'Eliminar',season_del_warn:'La playlist «${0}» la usa un período de playlists de temporada. Si la eliminas, ese período se ignorará (el DMD reproducirá la playlist por defecto). ¿Eliminar de todos modos?'});
const SEASON_FETES={halloween:[1015,1102],noel:[1210,1226],nouvelan:[1227,103],valentin:[207,214],paques:null};
const SEASON_MAX=8;
let seasonRules=[],seasonPl=[];
let seasonUsed=new Set();   /* v401 : playlists (avec .txt) citees par une regle enregistree */
const SEASON_MARK='\uD83D\uDD52 ';   /* cadran d'horloge */
function markSeasonal(){['playlist','deletePlaylistSelect','loadPlaylistSelect'].forEach(function(id){const sel=document.getElementById(id);if(!sel)return;[].forEach.call(sel.options,function(o){if(o.value)o.textContent=(seasonUsed.has(o.value)?SEASON_MARK:'')+o.value;});});}
function seasonSetUsed(){seasonUsed=new Set(seasonRules.map(function(r){return r.playlist;}).filter(Boolean));markSeasonal();}
function sMD(s){if(!s||!s.trim())return 0;const m=/^\s*(\d{1,2})\s*[\/.-]\s*(\d{1,2})\s*$/.exec(s);if(!m)return -1;const d=+m[1],mo=+m[2];return(mo>=1&&mo<=12&&d>=1&&d<=31)?mo*100+d:-1;}
function sFmt(md){return md>0?String(md%100).padStart(2,'0')+'/'+String(Math.floor(md/100)).padStart(2,'0'):'';}
function sDays(y,m,d){return Math.round(Date.UTC(y,m-1,d)/86400000);}
function sEaster(y){const a=y%19,b=Math.floor(y/100),c=y%100,d=Math.floor(b/4),e=b%4,f=Math.floor((b+8)/25),g=Math.floor((b-f+1)/3),h=(19*a+b-d-g+15)%30,i=Math.floor(c/4),k=c%4,l=(32+2*e+2*i-h-k)%7,m=Math.floor((a+11*h+22*l)/451),mo=Math.floor((h+l-7*m+114)/31),da=((h+l-7*m+114)%31)+1;return sDays(y,mo,da);}
function sSpan(r,y){if(r.fete==='paques'&&!(r.start>0&&r.end>0)){const E=sEaster(y);return[E-7,E+1];}let st=r.start,en=r.end;if(!(st>0&&en>0)){const p=SEASON_FETES[r.fete];st=p[0];en=p[1];}return[sDays(y,Math.floor(st/100),st%100),sDays(y+(en<st?1:0),Math.floor(en/100),en%100)];}
function sMDok(md){const m=Math.floor(md/100),d=md%100;return md===0||(m>=1&&m<=12&&d>=1&&d<=31);}
function sValid(r){if(r.start<0||r.end<0||!sMDok(r.start)||!sMDok(r.end))return false;if(r.fete)return(r.start>0)===(r.end>0);return r.start>0&&r.end>0;}
function sConflict(a,b){if(!sValid(a)||!sValid(b))return 0;const y0=new Date().getFullYear();for(let y=y0;y<y0+40;y++){const A=sSpan(a,y);for(let dy=-1;dy<=1;dy++){const B=sSpan(b,y+dy);if(A[0]<=B[1]&&B[0]<=A[1])return(a.mode!=='mix'&&b.mode!=='mix')?2:1;}}return 0;}
function seasonMsg(t,ok){const e=document.getElementById('seasonMsg');if(!e)return;e.innerHTML=t;e.style.color=ok?'#4caf50':'#ff6b6b';}
function seasonRender(){
  const box=document.getElementById('seasonRules');if(!box)return;box.innerHTML='';
  let blocking=false;
  if(!seasonRules.length){const h=document.createElement('div');h.className='hint';h.innerHTML=tr('season_none');box.appendChild(h);}
  seasonRules.forEach((r,i)=>{
    const row=document.createElement('div');row.style.cssText='display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin:8px 0;padding:8px;border:1px solid #555;border-radius:6px';
    const mkSel=(opts,val,fn)=>{const s=document.createElement('select');opts.forEach(o=>{const e=document.createElement('option');e.value=o[0];e.innerHTML=o[1];if(o[0]===val)e.selected=true;s.appendChild(e);});s.onchange=()=>fn(s.value);return s;};
    row.appendChild(mkSel([['',tr('season_free')]].concat(Object.keys(SEASON_FETES).map(k=>[k,tr('fete_'+k)])),r.fete,v=>{r.fete=v;seasonRender();}));
    const mkDate=(key)=>{const inp=document.createElement('input');inp.type='text';inp.size=6;inp.maxLength=5;inp.value=sFmt(r[key]);const def=r.fete&&SEASON_FETES[r.fete]?SEASON_FETES[r.fete][key==='start'?0:1]:0;inp.placeholder=def?sFmt(def):(r.fete==='paques'?'auto':'JJ/MM');if(r[key]<0)inp.style.borderColor='#ff6b6b';inp.onchange=()=>{r[key]=sMD(inp.value);seasonRender();};return inp;};
    const t1=document.createElement('span');t1.innerHTML=tr('season_from');const t2=document.createElement('span');t2.innerHTML=tr('season_to');
    row.appendChild(t1);row.appendChild(mkDate('start'));row.appendChild(t2);row.appendChild(mkDate('end'));
    const pls=seasonPl.slice();if(r.playlist&&pls.indexOf(r.playlist)<0)pls.push(r.playlist);
    row.appendChild(mkSel([['','---']].concat(pls.map(p=>[p,p.replace(/&/g,'&amp;').replace(/</g,'&lt;')+(seasonPl.indexOf(p)<0?' '+tr('season_absent'):'')])),r.playlist,v=>{r.playlist=v;seasonRender();}));
    row.appendChild(mkSel([['excl',tr('season_mode_excl')],['mix',tr('season_mode_mix')]],r.mode,v=>{r.mode=v;seasonRender();}));
    const del=document.createElement('button');del.type='button';del.className='mini-btn';del.innerHTML='&#x1F5D1; '+tr('season_del');del.onclick=()=>{seasonRules.splice(i,1);seasonRender();};row.appendChild(del);
    let worst=0,other=-1;seasonRules.forEach((o,j)=>{if(j===i)return;const c=sConflict(r,o);if(c>worst){worst=c;other=j;}});
    if(worst){const w=document.createElement('div');w.style.cssText='flex-basis:100%;font-size:13px;color:'+(worst===2?'#ff6b6b':'#ffb74d');w.innerHTML=(worst===2?'&#x26D4; ':'&#x26A0; ')+trTpl(worst===2?'season_conf_block':'season_conf_warn',other+1);row.appendChild(w);if(worst===2)blocking=true;}
    box.appendChild(row);
  });
  const sb=document.getElementById('seasonSaveBtn');if(sb)sb.disabled=blocking;
}
function seasonAdd(){if(seasonRules.length>=SEASON_MAX){seasonMsg(tr('season_max'),false);return;}seasonRules.push({fete:'noel',start:0,end:0,playlist:'',mode:'excl'});seasonMsg('',true);seasonRender();}
async function seasonSave(){
  for(const r of seasonRules){if(!r.playlist){seasonMsg(tr('season_need_playlist'),false);return;}if(!sValid(r)){seasonMsg(tr('season_err_dates'),false);return;}}
  const lines=seasonRules.map(r=>'fete='+r.fete+(r.start>0&&r.end>0?'|start='+String(r.start).padStart(4,'0')+'|end='+String(r.end).padStart(4,'0'):'')+'|playlist='+r.playlist+'|mode='+r.mode);
  try{const res=await fetch('/season-rules',{method:'POST',body:lines.join('\n'),headers:{'Content-Type':'text/plain'}});
    if(res.ok){seasonSetUsed();seasonMsg(tr('season_saved'),true);}else if(res.status===409)seasonMsg(tr('season_err_overlap'),false);else seasonMsg(tr('season_err_line'),false);
  }catch(e){seasonMsg(tr('msg_net_error'),false);}
}
async function seasonInit(){
  for(let a=0;a<4;a++){try{seasonPl=await(await fetch('/lsplaylists')).json();break;}catch(e){await new Promise(r=>setTimeout(r,500));}}
  for(let a=0;a<4;a++){try{const j=await(await fetch('/season-rules')).json();seasonRules=j.rules.map(r=>({fete:r.fete,start:r.start,end:r.end,playlist:r.playlist,mode:r.mode}));break;}catch(e){await new Promise(r=>setTimeout(r,500));}}
  seasonRender();seasonSetUsed();
}
(function(){const al=applyLang;applyLang=function(b){al(b);seasonRender();};})();
setTimeout(seasonInit,2500);
document.getElementById('playlistForm').addEventListener('input',(ev)=>{if(ev.target&&ev.target.closest&&ev.target.closest('#seasonSec'))return;_formDirty=true;saveDraft();});
document.getElementById('playlist').addEventListener('change',function(){if(this.value)wdPatch({deco_bg:'0'});});   /* v352 : choisir une playlist = fond « playlist de GIFs » */
</script>
<script src="/native.js"></script>
</body>
</html>
)rawliteral";

static const char WEB_CONFIG_NETWORK_HTML[] PROGMEM = R"rawliteral(
<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>RecalBox DMD - Wi-Fi</title>
<link rel="stylesheet" href="/cfg.css?h=@@CFGCSS@@">
<link rel="icon" href="data:,">
<script src="/cfg.js?h=@@CFGJS@@" onerror="try{if(!sessionStorage.cfgR){sessionStorage.cfgR=1;location.reload();}}catch(e){}"></script>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Segoe UI',Tahoma,sans-serif;background:#1a1a2e;color:#eee;padding:16px;max-width:700px;margin:auto}
h2{color:#8ab4f8;font-size:15px;margin:0 0 10px;border-left:3px solid #8ab4f8;padding-left:8px}
.desc{font-size:12px;color:#aaa;margin-bottom:8px}
.featinfo{flex:0 0 20px;width:20px;height:20px;border-radius:50%;background:#0f3460;color:#8ab4f8;text-align:center;line-height:20px;font-size:13px;font-weight:bold;cursor:pointer;margin-right:8px;display:inline-block}
#featInfoBackdrop{pointer-events:none}
#featInfoBackdrop .help-box{pointer-events:auto}
.btn-row{display:flex;gap:10px;justify-content:center;margin:18px 0;flex-wrap:wrap}
.btn{padding:12px 20px;border:none;border-radius:6px;font-size:13px;font-weight:bold;cursor:pointer}
.btn-resume{background:#2d6a4f;color:#fff}
body{position:relative}
#pageLoadingOverlay{position:fixed;inset:0;background:#1a1a2e;color:#eee;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:16px;font-weight:600;z-index:99999;text-align:center;padding:20px;gap:14px}
#pageLoadingOverlay .pgspin{width:34px;height:34px;border:4px solid #333;border-top-color:#8ab4f8;border-radius:50%;animation:pgspin .8s linear infinite}
@keyframes pgspin{to{transform:rotate(360deg)}}
</style>
</head>
<body>
<div id="pageLoadingOverlay"><div class="pgspin"></div><div data-i18n="loading_text">Chargement en cours...</div></div>
<select id="langSelect" onchange="setLang(this.value)"><option value="fr">FR</option><option value="en">EN</option><option value="es">ES</option></select>
<span id="helpLink" onclick="showHelpModal()" data-i18n="help_link">Aide</span>
<div id="helpBackdrop" class="help-backdrop" onclick="if(event.target===this)closeHelpModal()">
<div class="help-box">
<button class="help-close" onclick="closeHelpModal()">&times;</button>
<h2 data-i18n="help_title">Bienvenue</h2>
<p data-i18n="help_intro"></p>
<h3 data-i18n="help_checklist_title"></h3>
<ul>
<li data-i18n="help_check_ip"></li>
<li data-i18n="help_check_playlist"></li>
<li data-i18n="help_check_wifi"></li>
</ul>
<p id="helpUrlReminder"></p>
<h3 data-i18n="help_features_title"></h3>
<ul>
<li data-i18n="help_feat_playlists"></li>
<li data-i18n="help_feat_clock"></li>
<li data-i18n="help_feat_display"></li>
<li data-i18n="help_feat_network"></li>
</ul>
</div>
</div>
<div class="topnav">
<a href="/" onclick="showPageLoadingOverlay()" data-i18n="nav_home">&#x1F3E0; Accueil</a>
<a href="/config/settings" onclick="showPageLoadingOverlay()" data-i18n="nav_settings">&#x2699; R&eacute;glages</a>
<a href="/config/basic" onclick="showPageLoadingOverlay()" data-i18n="nav_basic">&#x1F4A1; Affichage</a>
<a href="/config/playlist" onclick="showPageLoadingOverlay()" data-i18n="nav_playlist">&#x1F4BF; Playlist</a>
<a href="/config/network" onclick="showPageLoadingOverlay()" class="active" data-i18n="nav_network">&#x1F4F6; Wi-Fi</a>
<a href="/config/widgets" onclick="showPageLoadingOverlay()" data-i18n="nav_deco">&#x2728; Widgets &amp; Horloge</a>
<a href="/config/media" onclick="showPageLoadingOverlay()" data-i18n="nav_media">&#x1F4BF; M&eacute;dias</a>
<a href="/config/button" onclick="showPageLoadingOverlay()" data-i18n="nav_button">&#x1F518; Bouton</a>
</div>
<h1 data-i18n="h1">Wi-Fi</h1>
<form id="networkForm" onsubmit="saveConfig(event)">
<div class="section">
<h2 data-i18n="sec_wifi">&#x1F4F6; Wi-Fi</h2>
<div class="row"><label data-i18n="lbl_enabled">Activ&eacute;</label><input id="wifi_enabled" type="checkbox"></div>
<div class="row"><label for="wifi_ssid" data-i18n="lbl_network">R&eacute;seau</label><select id="wifi_ssid"><option value="" data-i18n="opt_scanning">-- Scan en cours... --</option></select></div>
<div class="row"><label for="wifi_password" data-i18n="lbl_password">Mot de passe</label><input id="wifi_password" type="password"></div>
<div class="row"><label data-i18n="lbl_static_ip">IP statique</label><input id="wifi_static_enabled" type="checkbox"></div>
<div class="desc" data-i18n="desc_static_ip">&#x26A0;&#xFE0F; Ne cochez PAS cette case si votre routeur/box attribue d&eacute;j&agrave; une IP fixe au DMD (r&eacute;servation DHCP) -- le DHCP normal suffit dans ce cas. &Agrave; activer uniquement si vous configurez l'IP manuellement. Une IP/passerelle/masque incorrect peut rendre le DMD injoignable sur le r&eacute;seau ; en cas de probl&egrave;me, un mode de secours (point d'acc&egrave;s Wi-Fi) est pr&eacute;vu pour reconfigurer -- voir le manuel.</div>
<div class="row"><label for="wifi_static_ip" data-i18n="lbl_fixed_ip">IP fixe</label><input id="wifi_static_ip"></div>
<div class="row"><label for="wifi_gateway" data-i18n="lbl_gateway">Passerelle</label><input id="wifi_gateway"></div>
<div class="row"><label for="wifi_subnet" data-i18n="lbl_subnet">Masque</label><input id="wifi_subnet"></div>
<div class="row"><label for="wifi_dns1" data-i18n="lbl_dns1">DNS 1</label><input id="wifi_dns1"></div>
<div class="row"><label for="wifi_dns2" data-i18n="lbl_dns2">DNS 2</label><input id="wifi_dns2"></div>
</div>
<div id="featInfoBackdrop" class="help-backdrop">
<div class="help-box" onmouseenter="cancelCloseFeatInfo()" onmouseleave="closeFeatInfo()">
<button class="help-close" onclick="closeFeatInfo()">&times;</button>
<h2 id="featInfoTitle"></h2>
<p id="featInfoBody" style="white-space:pre-line"></p>
</div>
</div>
<div class="section">
<h2 data-i18n="sec_mqtt">&#x1F310; MQTT</h2>
<div class="row"><label for="recalbox_ip" data-i18n="lbl_mqtt_ip">IP Recalbox</label><input id="recalbox_ip" placeholder="192.168.0.35, 192.168.0.50"></div>
<div class="row"><label for="recalbox_target" data-i18n="lbl_rb_target">Recalbox cible</label><select id="recalbox_target"><option value="0" data-i18n="rb_auto">Automatique</option><option value="1">1</option><option value="2">2</option><option value="3">3</option><option value="4">4</option></select></div>
<div class="hint" id="rbActive"></div>
</div>
<div class="btn-row">
<button type="submit" class="btn btn-save" data-i18n="btn_save">&#x1F4BE; Enregistrer</button>
<button type="button" class="btn btn-reboot" onclick="saveAndReboot()" data-i18n="btn_save_reboot">&#x1F504; Enreg. &amp; Red&eacute;marrer</button>
<button type="button" class="btn btn-del" onclick="doReboot()" data-i18n="btn_reboot">&#x1F504; Red&eacute;marrer</button>
<button type="button" class="btn btn-resume" onclick="dmdResume()" data-i18n="btn_resume">&#x25B6; Reprendre DMD</button>
</div>
</form>
<div id="msg" class="msg"></div>
<script>
const HELP_I18N=window.CFG_HELP;
// v60 -- popup d'aide au survol pour Bluetooth, meme motif que la page
// Affichage (voir web_config.h la-bas pour le raisonnement complet sur
// pointer-events:none/le bug de clignotement corrige) -- ici un seul champ
// (bt), pas besoin d'un objet FEAT_INFO_I18N complet.
const BT_INFO_I18N={
fr:{t:'Bluetooth',b:'Diffuse un port serie sans fil (Bluetooth Classic SPP) sous le nom choisi -- utile pour consulter les logs du DMD sans cable USB. Desactive par defaut : libere de la memoire (~60 Ko) utile au reste du firmware.'},
en:{t:'Bluetooth',b:'Broadcasts a wireless serial port (Bluetooth Classic SPP) under the chosen name -- useful to view the DMD logs without a USB cable. Disabled by default: frees up memory (~60 KB) for the rest of the firmware.'},
es:{t:'Bluetooth',b:'Difunde un puerto serie inalambrico (Bluetooth Classic SPP) con el nombre elegido -- util para consultar los logs del DMD sin cable USB. Desactivado por defecto: libera memoria (~60 KB) para el resto del firmware.'}
};
let _featInfoCloseTimer=null;
function showFeatInfo(key){
  if(_featInfoCloseTimer){clearTimeout(_featInfoCloseTimer);_featInfoCloseTimer=null;}
  const d=BT_INFO_I18N[currentLang]||BT_INFO_I18N.fr;
  document.getElementById('featInfoTitle').textContent=d.t;
  document.getElementById('featInfoBody').textContent=d.b;
  document.getElementById('featInfoBackdrop').classList.add('show');
}
function closeFeatInfo(){
  if(_featInfoCloseTimer)clearTimeout(_featInfoCloseTimer);
  _featInfoCloseTimer=setTimeout(()=>{document.getElementById('featInfoBackdrop').classList.remove('show');},200);
}
function cancelCloseFeatInfo(){if(_featInfoCloseTimer){clearTimeout(_featInfoCloseTimer);_featInfoCloseTimer=null;}}
const PAGE_I18N={
fr:{title:'RecalBox DMD - Wi-Fi',h1:'Wi-Fi',sec_wifi:'&#x1F4F6; Wi-Fi',sec_mqtt:'&#x1F310; MQTT/UDP',lbl_enabled:'Activé',lbl_network:'Réseau',lbl_password:'Mot de passe',lbl_static_ip:'IP statique',lbl_fixed_ip:'IP fixe',lbl_gateway:'Passerelle',lbl_subnet:'Masque',lbl_dns1:'DNS 1',lbl_dns2:'DNS 2',lbl_mqtt_ip:'IP Recalbox (une ou plusieurs, séparées par des virgules)',lbl_rb_target:'Recalbox cible',rb_auto:'Automatique (première joignable)',rb_active:'Recalbox active :',desc_static_ip:'&#x26A0;&#xFE0F; Ne cochez PAS cette case si votre routeur/box attribue déjà une IP fixe au DMD (réservation DHCP) -- le DHCP normal suffit dans ce cas. À activer uniquement si vous configurez l\'IP manuellement. Une IP/passerelle/masque incorrect peut rendre le DMD injoignable sur le réseau ; en cas de problème, un mode de secours (point d\'accès Wi-Fi) est prévu pour reconfigurer -- voir le manuel.',opt_scanning:'-- Scan en cours... --',opt_select:'-- Sélectionnez --',opt_scan_error:'Erreur scan',msg_confirm_reboot:'Redémarrer l\'ESP32 ?',msg_rebooting:'Redémarrage...',...HELP_I18N.fr},
en:{title:'RecalBox DMD - Wi-Fi',h1:'Wi-Fi',sec_wifi:'&#x1F4F6; Wi-Fi',sec_mqtt:'&#x1F310; MQTT/UDP',lbl_enabled:'Enabled',lbl_network:'Network',lbl_password:'Password',lbl_static_ip:'Static IP',lbl_fixed_ip:'Fixed IP',lbl_gateway:'Gateway',lbl_subnet:'Subnet mask',lbl_dns1:'DNS 1',lbl_dns2:'DNS 2',lbl_mqtt_ip:'Recalbox IP (one or more, comma-separated)',lbl_rb_target:'Target Recalbox',rb_auto:'Automatic (first reachable)',rb_active:'Active Recalbox:',desc_static_ip:'&#x26A0;&#xFE0F; Do NOT check this box if your router/box already assigns a fixed IP to the DMD (DHCP reservation) -- normal DHCP is enough in that case. Only enable this if you are configuring the IP manually. An incorrect IP/gateway/subnet mask can make the DMD unreachable on the network; if that happens, a recovery mode (Wi-Fi access point) is provided to reconfigure it -- see the manual.',opt_scanning:'-- Scanning... --',opt_select:'-- Select --',opt_scan_error:'Scan error',msg_confirm_reboot:'Reboot the ESP32?',msg_rebooting:'Rebooting...',...HELP_I18N.en},
es:{title:'RecalBox DMD - Wi-Fi',h1:'Wi-Fi',sec_wifi:'&#x1F4F6; Wi-Fi',sec_mqtt:'&#x1F310; MQTT/UDP',lbl_enabled:'Activado',lbl_network:'Red',lbl_password:'Contraseña',lbl_static_ip:'IP estática',lbl_fixed_ip:'IP fija',lbl_gateway:'Puerta de enlace',lbl_subnet:'Máscara de subred',lbl_dns1:'DNS 1',lbl_dns2:'DNS 2',lbl_mqtt_ip:'IP de Recalbox (una o varias, separadas por comas)',lbl_rb_target:'Recalbox destino',rb_auto:'Automático (la primera accesible)',rb_active:'Recalbox activa:',desc_static_ip:'&#x26A0;&#xFE0F; NO marque esta casilla si su router/box ya asigna una IP fija al DMD (reserva DHCP) -- el DHCP normal es suficiente en ese caso. Actívelo solo si configura la IP manualmente. Una IP/puerta de enlace/máscara incorrecta puede dejar el DMD inaccesible en la red; en caso de problema, hay un modo de recuperación (punto de acceso Wi-Fi) previsto para reconfigurar -- ver el manual.',opt_scanning:'-- Escaneando... --',opt_select:'-- Seleccione --',opt_scan_error:'Error de escaneo',msg_confirm_reboot:'¿Reiniciar el ESP32?',msg_rebooting:'Reiniciando...',...HELP_I18N.es}
};
let currentLang='fr';
// Overlay "Chargement en cours..." (2026-08-05, demande utilisateur :
// ~3s d'attente sur mobile avant affichage, impression de plantage/envie
// de F5). Present des le tout premier octet du <body> (avant tout script)
// donc visible des que le navigateur commence a peindre la page, meme si
// le reste du transfert (page + donnees /lang, /load) prend encore du
// temps -- masque via hidePageLoadingOverlay(), appelee en toute fin de
// la chaine de bootstrap (succes ET echec, voir .finally() plus bas).
function showPageLoadingOverlay(){var el=document.getElementById('pageLoadingOverlay');if(el)el.style.display='flex';}
function hidePageLoadingOverlay(){var el=document.getElementById('pageLoadingOverlay');if(el)el.style.display='none';}
function tr(k){return (PAGE_I18N[currentLang]&&PAGE_I18N[currentLang][k])||(window.CFG_I18N&&CFG_I18N[currentLang]&&CFG_I18N[currentLang][k])||PAGE_I18N.fr[k]||(window.CFG_I18N&&CFG_I18N.fr&&CFG_I18N.fr[k])||k;}
function applyLang(backendLang){
  const stored=localStorage.getItem('dmd_lang');
  if(stored&&PAGE_I18N[stored]){currentLang=stored;}
  else if(backendLang&&PAGE_I18N[backendLang]){currentLang=backendLang;}
  else{const nav=(navigator.language||'').substring(0,2);currentLang=PAGE_I18N[nav]?nav:'fr';}
  document.documentElement.lang=currentLang;
  document.title=tr('title');
  document.querySelectorAll('[data-i18n]').forEach(function(el){el.innerHTML=tr(el.dataset.i18n);});
  document.getElementById('langSelect').value=currentLang;
}
function setLang(code){
  localStorage.setItem('dmd_lang',code);
  applyLang();
  fetch('/save-language',{method:'POST',body:'language='+code,headers:{'Content-Type':'application/x-www-form-urlencoded'}}).catch(function(){});
}
let savedSsid='';
let _formDirty=false;
// v69 -- brouillon PARTAGE : tous les reglages modifies sur n'importe quelle page restent en attente (localStorage) et sont envoyes ENSEMBLE par n'importe quel bouton
// Enregistrer / Enreg. & Redemarrer, de n'importe quelle page. Pour QUITTER (Reprendre DMD / Redemarrer) avec des reglages non enregistres, une boite de dialogue le signale et
// propose Enregistrer / Quitter quand meme (confirmLeave). Aucune alerte ailleurs : naviguer entre les pages ou fermer l'onglet reste libre.
const DMD_DRAFT_KEYS=['dmd_draft_home','dmd_draft_basic','dmd_draft_playlist','dmd_draft_network','dmd_draft_clock','dmd_draft_widgets'];
function anyDraft(){try{return DMD_DRAFT_KEYS.some(function(k){return localStorage.getItem(k)!==null;});}catch(e){return false;}}
function allBody(own){const p=new URLSearchParams();DMD_DRAFT_KEYS.forEach(function(k){try{const raw=localStorage.getItem(k);if(!raw)return;const o=JSON.parse(raw);Object.keys(o).forEach(function(id){const v=o[id];if((v===''&&!/^(clk_anim_|clk_digit_|deco_ev_)/.test(id))||v===undefined||v===null)return;if(/^(wifi_|bluetooth_)/.test(id))return;p.set(id,(typeof v==='boolean')?(v?'1':'0'):String(v));});}catch(e){}});if(own)own.forEach(function(v,k){p.set(k,v);});return p;}
function clearAllDrafts(){DMD_DRAFT_KEYS.forEach(function(k){try{localStorage.removeItem(k);}catch(e){}});}
// Boite de dialogue de SORTIE (Reprendre DMD / Redemarrer) : s'il reste des reglages non enregistres, elle l'indique et propose Enregistrer / Quitter quand meme (+ Annuler pour rester). Rien ne s'affiche sinon.
let _leaveBox=null;
function saveAllNow(){if(typeof saveConfig==='function')return Promise.resolve(saveConfig());const f=(typeof queuedFetch==='function')?queuedFetch:fetch;return f('/save',{method:'POST',body:allBody(null),headers:{'Content-Type':'application/x-www-form-urlencoded'}}).then(function(r){return r.text();}).then(function(x){if(x.includes('OK'))clearAllDrafts();}).catch(function(){});}
function confirmLeave(proceed){
  if(!anyDraft()){proceed(false);return;}
  const T={fr:{m:"Des modifications ne sont pas enregistrées.",s:"Enregistrer",q:"Quitter quand même",c:"Annuler"},en:{m:"Some changes are not saved.",s:"Save",q:"Leave anyway",c:"Cancel"},es:{m:"Hay cambios sin guardar.",s:"Guardar",q:"Salir de todos modos",c:"Cancelar"}};
  const L=T[document.documentElement.lang]||T.fr;
  if(_leaveBox){_leaveBox.remove();_leaveBox=null;}
  const ov=document.createElement('div');ov.style.cssText='position:fixed;left:0;top:0;right:0;bottom:0;z-index:100;background:rgba(0,0,0,.65);display:flex;align-items:center;justify-content:center;padding:16px';
  const bx=document.createElement('div');bx.style.cssText='background:#1a1a2e;color:#fff;border:2px solid #ffd146;border-radius:10px;padding:18px 20px;max-width:420px;width:100%;text-align:center;font-size:15px';
  const mt=document.createElement('div');mt.textContent=L.m;mt.style.cssText='margin-bottom:14px;font-weight:bold';bx.appendChild(mt);
  const row=document.createElement('div');row.style.cssText='display:flex;gap:10px;justify-content:center;flex-wrap:wrap';
  const close=function(){ov.remove();_leaveBox=null;};
  const mk=function(txt,css,fn){const x=document.createElement('button');x.type='button';x.textContent=txt;x.style.cssText='cursor:pointer;border-radius:6px;padding:8px 14px;font-size:14px;'+css;x.onclick=fn;row.appendChild(x);return x;};
  mk(L.s,'border:0;background:#ffd146;color:#1a1a2e;font-weight:bold',function(){close();saveAllNow().then(function(){if(!anyDraft())proceed(false);});});
  mk(L.q,'border:1px solid #fff;background:transparent;color:#fff',function(){close();clearAllDrafts();if(typeof _formDirty!=='undefined')_formDirty=false;proceed(true);});
  mk(L.c,'border:0;background:transparent;color:#aaa;text-decoration:underline',close);
  bx.appendChild(row);ov.appendChild(bx);document.body.appendChild(ov);_leaveBox=ov;
}
function stripAccents(s){return s.normalize('NFD').replace(new RegExp('['+String.fromCharCode(768)+'-'+String.fromCharCode(879)+']','g'),'').replace(/[^ -~]/g,'?');}
function showMsg(txt,ok){const el=document.getElementById('msg');el.textContent=txt;el.className='msg '+(ok?'ok':'err');el.style.display='block';if(window._msgTimer)clearTimeout(window._msgTimer);window._msgTimer=setTimeout(()=>{el.style.display='none';},5000);fetch('/dmd-pause',{method:'POST',body:new URLSearchParams({msg:stripAccents(txt),color:ok?'1':'2'}),headers:{'Content-Type':'application/x-www-form-urlencoded'}}).catch(()=>{});}
function showMsgLocal(txt,ok){const el=document.getElementById('msg');el.textContent=txt;el.className='msg '+(ok?'ok':'err');el.style.display='block';if(window._msgTimer)clearTimeout(window._msgTimer);window._msgTimer=setTimeout(()=>{el.style.display='none';},5000);}
function serialize(){return new URLSearchParams({wifi_enabled:document.getElementById('wifi_enabled').checked?'1':'0',wifi_ssid:document.getElementById('wifi_ssid').value,wifi_password:document.getElementById('wifi_password').value,wifi_static_enabled:document.getElementById('wifi_static_enabled').checked?'1':'0',wifi_static_ip:document.getElementById('wifi_static_ip').value,wifi_gateway:document.getElementById('wifi_gateway').value,wifi_subnet:document.getElementById('wifi_subnet').value,wifi_dns1:document.getElementById('wifi_dns1').value,wifi_dns2:document.getElementById('wifi_dns2').value,recalbox_ip:document.getElementById('recalbox_ip').value,recalbox_target:document.getElementById('recalbox_target').value});}
// Brouillon localStorage -- voir le commentaire complet sur la page BASIC
// (correctif "reglages perdus si on change de page", 2026-08-05).
const DRAFT_KEY='dmd_draft_network';
const DRAFT_FIELDS=['wifi_enabled','wifi_ssid','wifi_password','wifi_static_enabled','wifi_static_ip','wifi_gateway','wifi_subnet','wifi_dns1','wifi_dns2','recalbox_ip','recalbox_target'];
function loadDraft(){try{const raw=localStorage.getItem(DRAFT_KEY);return raw?JSON.parse(raw):null;}catch(e){return null;}}
function saveDraft(){const o={};DRAFT_FIELDS.forEach(id=>{const el=document.getElementById(id);if(!el)return;o[id]=(el.type==='checkbox')?el.checked:el.value;});localStorage.setItem(DRAFT_KEY,JSON.stringify(o));}
function clearDraft(){localStorage.removeItem(DRAFT_KEY);}
function checkEssentialFields(){return fetch('/load').then(r=>r.json()).then(d=>{const missing=[];if(!d.wifi_ssid)missing.push(tr('essential_wifi'));if(d.deco_bg!=='1'&&!d.playlist)missing.push(tr('essential_playlist'));if(d.deco_bg!=='1'&&!d.recalbox_ip)missing.push(tr('essential_ip'));if(!missing.length)return true;return confirm(tr('msg_essential_missing').replace('{fields}',missing.join(', ')));}).catch(()=>true);}
function saveConfig(e){if(e&&e.preventDefault)e.preventDefault();showMsg(tr('msg_saving'),true);return fetch('/save',{method:'POST',body:allBody(serialize()),headers:{'Content-Type':'application/x-www-form-urlencoded'}}).then(r=>r.text()).then(t=>{showMsg(t.includes('OK')?tr('msg_saving'):t,t.includes('OK'));if(t.includes('OK')){_formDirty=false;clearAllDrafts();}}).catch(()=>showMsg(tr('msg_net_error'),false));}
function doReboot(skipConfirm){checkEssentialFields().then(ok=>{if(!ok)return;if(!skipConfirm&&!confirm(tr('msg_confirm_reboot')))return;confirmLeave(function(){showMsg(tr('msg_rebooting'),true);fetch('/reboot').catch(()=>{});});});}
// skipConfirm=true (2026-07-29) : "Enreg. & Redemarrer" a deja un intitule
// explicite -- redemander confirmation juste apres la sauvegarde est
// redondant, contrairement au bouton "Redemarrer" seul.
function saveAndReboot(){saveConfig().then(()=>setTimeout(()=>doReboot(true),400));}
function dmdResume(){checkEssentialFields().then(ok=>{if(!ok)return;confirmLeave(function(discarded){fetch('/dmd-resume',{method:'POST'}).then(()=>{showMsgLocal(tr('msg_dmd_resumed'),true);if(discarded)setTimeout(()=>location.reload(),1200);}).catch(()=>showMsg(tr('msg_net_error'),false));});});}
// Reprise auto a la fermeture -- ESSAYEE puis RETIREE (2026-07-29) : aucun
// moyen fiable de distinguer une vraie fermeture d'onglet/navigateur d'un
// simple rafraichissement de page (habitude trop ancree pour l'utilisateur,
// faux positifs trop frequents -- ni le JS ni le serveur ne peuvent
// distinguer les deux cas, une connexion qui se ferme se ressemble dans
// tous les cas).
// v77 -- IP statique : cocher la case pre-remplit IP / passerelle / masque / DNS depuis la connexion actuelle (detection), et l'enregistrement est refuse tant que IP, passerelle ou masque manque
// (sinon le DMD affiche « IP CFG ERR » au redemarrage et retombe en DHCP -- retour utilisateur 2026-10-11 : rien n'indiquait qu'il fallait remplir les autres champs).
(function(){
  const M={fr:{static_need:'IP statique : renseignez aussi la passerelle et le masque (ou décochez la case).',static_filled:'Champs pré-remplis avec votre connexion actuelle : choisissez l\'IP fixe voulue (hors plage DHCP de la box) puis enregistrez.'},
           en:{static_need:'Static IP: also fill in the gateway and the subnet mask (or untick the box).',static_filled:'Fields pre-filled from your current connection: pick the fixed IP you want (outside your router\'s DHCP range), then save.'},
           es:{static_need:'IP estática: indica también la puerta de enlace y la máscara (o desmarca la casilla).',static_filled:'Campos rellenados con tu conexión actual: elige la IP fija que quieras (fuera del rango DHCP del router) y guarda.'}};
  for(const l in M){PAGE_I18N[l]=Object.assign(PAGE_I18N[l]||{},M[l]);}
  const el=id=>document.getElementById(id);
  window.staticOk=function(){
    if(!el('wifi_static_enabled').checked)return true;
    if(el('wifi_static_ip').value.trim()&&el('wifi_gateway').value.trim()&&el('wifi_subnet').value.trim())return true;
    showMsg(tr('static_need'),false);return false;
  };
  window.staticPrefill=function(notify){
    if(!el('wifi_static_enabled').checked)return;
    fetchLoadRetry().then(d=>{
      let changed=false;
      const put=(id,v)=>{if(v&&!el(id).value.trim()){el(id).value=v;changed=true;}};
      put('wifi_static_ip',d.wifi_cur_ip);put('wifi_gateway',d.wifi_cur_gw);put('wifi_subnet',d.wifi_cur_mask);
      put('wifi_dns1',d.wifi_cur_dns||d.wifi_cur_gw);
      if(changed){_formDirty=true;saveDraft();if(notify)showMsg(tr('static_filled'),true);}
      // la case ne reste cochee que si IP + passerelle + masque sont renseignes (detection impossible -> case decochee)
      if(!(el('wifi_static_ip').value.trim()&&el('wifi_gateway').value.trim()&&el('wifi_subnet').value.trim())){el('wifi_static_enabled').checked=false;saveDraft();showMsg(tr('static_need'),false);}
    }).catch(function(){el('wifi_static_enabled').checked=false;saveDraft();showMsg(tr('static_need'),false);});
  };
  el('wifi_static_enabled').addEventListener('change',function(){if(this.checked)staticPrefill(true);});
  const _sc=saveConfig;saveConfig=function(e){if(!window.staticOk()){if(e&&e.preventDefault)e.preventDefault();return Promise.resolve();}return _sc(e);};
  const _sar=saveAndReboot;saveAndReboot=function(){if(!window.staticOk())return;_sar();};
})();
function scanWiFi(tries){
  tries=tries||0;
  const sel=document.getElementById('wifi_ssid');
  fetch('/scan-wifi').then(r=>r.json()).then(nets=>{
    if((!nets||!nets.length)&&tries<8){setTimeout(function(){scanWiFi(tries+1);},2500);return;} /* v351 : 1re requete = scan asynchrone demarre, liste vide : on redemande */
    sel.innerHTML='';
    const opt=document.createElement('option');opt.value='';opt.textContent=tr('opt_select');sel.appendChild(opt);
    let found=false;
    nets.forEach(n=>{const o=document.createElement('option');o.value=n;o.textContent=n;if(n===savedSsid){o.selected=true;found=true;}sel.appendChild(o);});
    if(savedSsid&&!found){const o=new Option(savedSsid,savedSsid,true,true);sel.add(o);}
  }).catch(()=>{sel.innerHTML='';const opt=document.createElement('option');opt.value=savedSsid;opt.textContent=savedSsid||tr('opt_scan_error');sel.appendChild(opt);});
}
// v64 -- BUG REEL corrige, voir le commentaire complet dans WEB_CONFIG_HTML
// (page Affichage) -- meme fix duplique ici (gel reseau du DMD => fetch qui
// ne resout ni ne rejette jamais, .catch() existant inutile dans ce cas).
function fetchTimeout(u,o,ms){const c=new AbortController();const t=setTimeout(()=>c.abort(),ms);return fetch(u,Object.assign({},o,{signal:c.signal})).finally(()=>clearTimeout(t));}
function fetchLoadRetry(){return fetchTimeout('/load',{},45000).catch(()=>fetchTimeout('/load',{},45000)).then(r=>r.json());}
function loadConfig(){const draft=loadDraft();fetchLoadRetry().then(d=>{
  // v113 -- BUG REEL corrige : une chaine VIDE laissee dans le brouillon
  // (ex. un champ nombre momentanement vide pendant une frappe, sauvegarde
  // par saveDraft() a CHAQUE evenement 'input') passait le test
  // "!==undefined" et ecrasait donc silencieusement la vraie valeur
  // sauvegardee cote serveur a chaque rechargement de page -- observe en
  // reel sur clock_interval/clock_duration (champs vides a l'ouverture,
  // PUIS ecrits a 0 dans config.ini par la sauvegarde suivante, symptome
  // "les champs sont a zero apres F5"). Une chaine vide est desormais
  // traitee comme "pas de brouillon pour ce champ" -- ne change rien pour
  // les cases a cocher (false !== '').
  const g=(k,dv)=>(draft&&draft[k]!==undefined&&draft[k]!=='')?draft[k]:dv;
  document.getElementById('wifi_enabled').checked=g('wifi_enabled',d.wifi_enabled==='1');
  savedSsid=g('wifi_ssid',d.wifi_ssid||''); // scanWiFi() se charge de le (re)selectionner, meme si absent du scan (fallback deja en place)
  document.getElementById('wifi_password').value=g('wifi_password',d.wifi_password||'');
  document.getElementById('wifi_static_enabled').checked=g('wifi_static_enabled',d.wifi_static_enabled==='1');
  document.getElementById('wifi_static_ip').value=g('wifi_static_ip',d.wifi_static_ip||'');
  document.getElementById('wifi_gateway').value=g('wifi_gateway',d.wifi_gateway||'');
  document.getElementById('wifi_subnet').value=g('wifi_subnet',d.wifi_subnet||'');
  document.getElementById('wifi_dns1').value=g('wifi_dns1',d.wifi_dns1||'');
  document.getElementById('wifi_dns2').value=g('wifi_dns2',d.wifi_dns2||'');
  document.getElementById('recalbox_ip').value=g('recalbox_ip',d.recalbox_ip||'');document.getElementById('recalbox_target').value=g('recalbox_target',d.recalbox_target||'0');document.getElementById('rbActive').textContent=d.recalbox_active?(tr('rb_active')+' '+d.recalbox_active):'';
  scanWiFi();
  if(document.getElementById('wifi_static_enabled').checked&&(!document.getElementById('wifi_gateway').value||!document.getElementById('wifi_subnet').value))staticPrefill(false);   // v77 -- config incomplete deja enregistree : complete avec la detection
  if(draft)_formDirty=true; // reboot/reprise doivent quand meme avertir : la config.ini reelle n'a pas ce brouillon
}).catch(()=>showMsg(tr('msg_load_error'),false));}
fetchTimeout('/lang',{},45000).then(r=>r.json()).then(d=>{applyLang(d.language);if(d.first_boot==='1'&&!sessionStorage.getItem('dmd_help_seen')){sessionStorage.setItem('dmd_help_seen','1');showHelpModal();}loadConfig();}).catch(()=>{applyLang();loadConfig();}).finally(hidePageLoadingOverlay);
document.getElementById('networkForm').addEventListener('input',()=>{_formDirty=true;saveDraft();});
</script>
<script src="/native.js"></script>
</body>
</html>
)rawliteral";

static const char WEB_CONFIG_CLOCK_HTML[] PROGMEM = R"rawliteral(
<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>RecalBox DMD - Horloge</title>
<link rel="stylesheet" href="/cfg.css?h=@@CFGCSS@@">
<link rel="icon" href="data:,">
<script src="/cfg.js?h=@@CFGJS@@" onerror="try{if(!sessionStorage.cfgR){sessionStorage.cfgR=1;location.reload();}}catch(e){}"></script>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Segoe UI',Tahoma,sans-serif;background:#1a1a2e;color:#eee;padding:16px;max-width:700px;margin:auto}
.btn-row{display:flex;gap:10px;justify-content:center;margin:18px 0;flex-wrap:wrap}
.btn{padding:12px 20px;border:none;border-radius:6px;font-size:13px;font-weight:bold;cursor:pointer}
.btn-resume{background:#2d6a4f;color:#fff}
body{position:relative}
#pageLoadingOverlay{position:fixed;inset:0;background:#1a1a2e;color:#eee;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:16px;font-weight:600;z-index:99999;text-align:center;padding:20px;gap:14px}
#pageLoadingOverlay .pgspin{width:34px;height:34px;border:4px solid #333;border-top-color:#8ab4f8;border-radius:50%;animation:pgspin .8s linear infinite}
@keyframes pgspin{to{transform:rotate(360deg)}}
</style>
</head>
<body>
<div id="pageLoadingOverlay"><div class="pgspin"></div><div data-i18n="loading_text">Chargement en cours...</div></div>
<select id="langSelect" onchange="setLang(this.value)"><option value="fr">FR</option><option value="en">EN</option><option value="es">ES</option></select>
<span id="helpLink" onclick="showHelpModal()" data-i18n="help_link">Aide</span>
<div id="helpBackdrop" class="help-backdrop" onclick="if(event.target===this)closeHelpModal()">
<div class="help-box">
<button class="help-close" onclick="closeHelpModal()">&times;</button>
<h2 data-i18n="help_title">Bienvenue</h2>
<p data-i18n="help_intro"></p>
<h3 data-i18n="help_checklist_title"></h3>
<ul>
<li data-i18n="help_check_ip"></li>
<li data-i18n="help_check_playlist"></li>
<li data-i18n="help_check_wifi"></li>
</ul>
<p id="helpUrlReminder"></p>
<h3 data-i18n="help_features_title"></h3>
<ul>
<li data-i18n="help_feat_playlists"></li>
<li data-i18n="help_feat_clock"></li>
<li data-i18n="help_feat_display"></li>
<li data-i18n="help_feat_network"></li>
</ul>
</div>
</div>
<div class="topnav">
<a href="/" onclick="showPageLoadingOverlay()" data-i18n="nav_home">&#x1F3E0; Accueil</a>
<a href="/config/settings" onclick="showPageLoadingOverlay()" data-i18n="nav_settings">&#x2699; R&eacute;glages</a>
<a href="/config/basic" onclick="showPageLoadingOverlay()" data-i18n="nav_basic">&#x1F4A1; Affichage</a>
<a href="/config/playlist" onclick="showPageLoadingOverlay()" data-i18n="nav_playlist">&#x1F4BF; Playlist</a>
<a href="/config/network" onclick="showPageLoadingOverlay()" data-i18n="nav_network">&#x1F4F6; Wi-Fi</a>
<a href="/config/widgets" onclick="showPageLoadingOverlay()" data-i18n="nav_deco">&#x2728; Widgets &amp; Horloge</a>
<a href="/config/media" onclick="showPageLoadingOverlay()" data-i18n="nav_media">&#x1F4BF; M&eacute;dias</a>
<a href="/config/button" onclick="showPageLoadingOverlay()" data-i18n="nav_button">&#x1F518; Bouton</a>
</div>
<h1 data-i18n="h1">Horloge</h1>
<form id="clockForm" onsubmit="saveConfig(event)">
<div class="section">
<div class="row"><label for="clock_tz" data-i18n="lbl_tz">Fuseau horaire</label><select id="clock_tz"></select><div class="hint" data-i18n="hint_tz"></div></div>
<div class="row"><label for="clock_theme" data-i18n="lbl_theme">Th&egrave;me</label>
<select id="clock_theme" onchange="onClockThemeChanged(this.value)">
<option value="-1" data-i18n="opt_random">Al&eacute;atoire</option>
<option value="0" data-i18n="opt_tetris">Tetris</option>
<option value="1" data-i18n="opt_pacman">Pac-Man</option><option value="2" data-i18n="opt_spaceinv">Space Invaders</option>
<option value="3" data-i18n="opt_pong">Pong</option><option value="4" data-i18n="opt_neon">Neon</option><option value="5" data-i18n="opt_plasma">Plasma</option><option value="6" data-i18n="opt_life">Vie</option><option value="7" data-i18n="opt_stars">&Eacute;toiles</option><option value="8" data-i18n="opt_rain">Pluie</option>
</select>
<div class="hint" data-i18n="hint_theme_live">&#x1F4A1; Aper&ccedil;u affich&eacute; en direct sur l'&eacute;cran DMD tant que cette page est ouverte.</div>
</div>
<div class="row" id="neonStyleRow" style="display:none"><label for="clock_neon_style" data-i18n="lbl_neon_style">Style Neon</label><select id="clock_neon_style" onchange="onNeonStyleChanged(this.value)"><option value="0" data-i18n="opt_neon">Neon</option><option value="1" data-i18n="opt_matrix">Matrix</option><option value="2" data-i18n="opt_fire">Fire</option><option value="3" data-i18n="opt_rainbow">Rainbow</option></select><div class="hint" data-i18n="hint_neon_style">Le th&egrave;me Neon existe en 4 styles.</div></div>
<div class="row" id="clockMaskRow" style="display:none"><label data-i18n="lbl_mask">Th&egrave;mes du tirage</label>
<div id="clockMaskBox" style="flex:1;display:grid;grid-template-columns:repeat(auto-fill,minmax(125px,1fr));gap:8px 10px"></div>
<input id="clock_themes_mask" type="hidden" value="511">
<div class="hint" data-i18n="hint_mask">Cochez les th&egrave;mes que le tirage al&eacute;atoire peut choisir (au moins un).</div>
</div>
<div class="row" id="clkColRow" style="display:none"><label data-i18n="lbl_colors">Couleurs</label><span id="cc_aw" style="display:inline-flex;align-items:center;gap:4px;font-size:12px;color:#aaa"><span data-i18n="cc_anim">Animation</span><input id="cc_a" type="color" style="flex:0 0 46px;min-width:0;height:34px;padding:2px"></span><span style="display:inline-flex;align-items:center;gap:4px;font-size:12px;color:#aaa;margin-left:8px"><span data-i18n="cc_digit">Chiffres</span><input id="cc_d" type="color" style="flex:0 0 46px;min-width:0;height:34px;padding:2px"></span><button type="button" class="btn btn-del" id="cc_auto" style="margin-left:8px;padding:8px 12px">AUTO</button><button type="button" class="btn btn-del" id="cc_raz" style="margin-left:6px;padding:8px 12px">RAZ</button><div class="hint" data-i18n="hint_cc">Appliqu&eacute; en direct sur le DMD. AUTO = couleurs al&eacute;atoires lisibles ; RAZ = couleurs d'origine.</div></div>
</div>
</div>
<div class="btn-row">
<button type="submit" class="btn btn-save" data-i18n="btn_save">&#x1F4BE; Enregistrer</button>
<a class="btn btn-del" href="/config/widgets" onclick="showPageLoadingOverlay()" style="text-decoration:none" data-i18n="back_w">Retour aux widgets</a>
<a class="btn btn-del" href="/config/clockcolors" onclick="showPageLoadingOverlay()" style="text-decoration:none" data-i18n="colors_btn">Couleurs</a>
<button type="button" class="btn btn-del" onclick="doReboot()" data-i18n="btn_reboot">&#x1F504; Red&eacute;marrer</button>
<button type="button" class="btn btn-resume" onclick="dmdResume()" data-i18n="btn_resume">&#x25B6; Reprendre DMD</button>
</div>
</form>
<div id="msg" class="msg"></div>
<script>
const HELP_I18N=window.CFG_HELP;
const PAGE_I18N={
fr:{title:'RecalBox DMD - Horloge',h1:'Horloge',lbl_enabled:'Activée',lbl_theme:'Thème',lbl_mask:'Thèmes du tirage',hint_mask:'Cochez les thèmes que le tirage aléatoire peut choisir (au moins un).',hint_theme_live:'&#x1F4A1; Aperçu affiché en direct sur l\'écran DMD tant que cette page est ouverte.',lbl_colors:'Couleurs',cc_anim:'Animation',cc_digit:'Chiffres',hint_cc:'Appliqué en direct sur le DMD. AUTO = couleurs aléatoires lisibles ; RAZ = couleurs d\'origine.',lbl_neon_color:'Couleur Neon',lbl_neon_style:'Style Neon',hint_neon_style:'Le thème Neon existe en 4 styles (Neon, Matrix, Fire, Rainbow).',lbl_custom:'Personnalisée',hint_neon:'Thème Neon uniquement',lbl_interval_gifs:'Intervalle (GIFs)',lbl_interval_min:'Intervalle (min)',hint_interval_min:'0 = désactivé. Préférez l\'intervalle en nombre de GIFs ci-dessus : un compteur de GIFs ne peut pas dériver, contrairement à un minuteur.',lbl_duration:'Durée (sec)',hint_duration:'Durée d\'affichage de l\'horloge avant de reprendre les GIFs.',lbl_tz:'Fuseau horaire',hint_tz:'Heure de l\'horloge et de la date ; se règle aussi sur la page Lieu.',opt_random:'Aléatoire',opt_tetris:'Tetris',opt_pacman:'Pac-Man',opt_spaceinv:'Space Invaders',opt_pong:'Pong',opt_neon:'Neon',opt_matrix:'Matrix',opt_fire:'Fire',opt_rainbow:'Rainbow',opt_plasma:'Plasma',opt_life:'Vie',opt_stars:'Étoiles',opt_rain:'Pluie',opt_tz_ce:'France / Espagne / Allemagne / Italie',opt_tz_uk:'Angleterre (UK) / Portugal',opt_tz_usa_e:'USA - Est (New York)',opt_tz_usa_c:'USA - Centre (Chicago)',opt_tz_usa_m:'USA - Montagnes (Denver)',opt_tz_usa_p:'USA - Pacifique (Los Angeles)',opt_tz_ee:'Grèce / Roumanie / Finlande',back_w:'Retour aux widgets',colors_btn:'Couleurs',msg_confirm_reboot:'Redémarrer l\'ESP32 ?',msg_rebooting:'Redémarrage...',...HELP_I18N.fr},
en:{title:'RecalBox DMD - Clock',h1:'Clock',lbl_enabled:'Enabled',lbl_theme:'Theme',lbl_mask:'Random draw themes',hint_mask:'Tick the themes the random draw may pick (at least one).',hint_theme_live:'&#x1F4A1; Live preview shown directly on the DMD screen while this page is open.',lbl_colors:'Colors',cc_anim:'Animation',cc_digit:'Digits',hint_cc:'Applied live on the DMD. AUTO = random readable colors; RAZ = original colors.',lbl_neon_color:'Neon color',lbl_neon_style:'Neon style',hint_neon_style:'The Neon theme comes in 4 styles (Neon, Matrix, Fire, Rainbow).',lbl_custom:'Custom',hint_neon:'Neon theme only',lbl_interval_gifs:'Interval (GIFs)',lbl_interval_min:'Interval (min)',hint_interval_min:'0 = disabled. Prefer the GIF-count interval above: a GIF counter cannot drift, unlike a timer.',lbl_duration:'Duration (sec)',hint_duration:'How long the clock stays displayed before resuming GIFs.',lbl_tz:'Timezone',hint_tz:'Used by the clock and the date; also set on the Place page.',opt_random:'Random',opt_tetris:'Tetris',opt_pacman:'Pac-Man',opt_spaceinv:'Space Invaders',opt_pong:'Pong',opt_neon:'Neon',opt_matrix:'Matrix',opt_fire:'Fire',opt_rainbow:'Rainbow',opt_plasma:'Plasma',opt_life:'Life',opt_stars:'Stars',opt_rain:'Rain',opt_tz_ce:'France / Spain / Germany / Italy',opt_tz_uk:'England (UK) / Portugal',opt_tz_usa_e:'USA - East (New York)',opt_tz_usa_c:'USA - Central (Chicago)',opt_tz_usa_m:'USA - Mountain (Denver)',opt_tz_usa_p:'USA - Pacific (Los Angeles)',opt_tz_ee:'Greece / Romania / Finland',back_w:'Back to widgets',colors_btn:'Colors',msg_confirm_reboot:'Reboot the ESP32?',msg_rebooting:'Rebooting...',...HELP_I18N.en},
es:{title:'RecalBox DMD - Reloj',h1:'Reloj',lbl_enabled:'Activado',lbl_theme:'Tema',lbl_mask:'Temas del sorteo',hint_mask:'Marque los temas que el sorteo aleatorio puede elegir (al menos uno).',hint_theme_live:'&#x1F4A1; Vista previa mostrada en directo en la pantalla DMD mientras esta página esté abierta.',lbl_colors:'Colores',cc_anim:'Animación',cc_digit:'Dígitos',hint_cc:'Se aplica en directo en el DMD. AUTO = colores aleatorios legibles; RAZ = colores originales.',lbl_neon_color:'Color Neon',lbl_neon_style:'Estilo Neon',hint_neon_style:'El tema Neon tiene 4 estilos (Neon, Matrix, Fire, Rainbow).',lbl_custom:'Personalizado',hint_neon:'Solo tema Neon',lbl_interval_gifs:'Intervalo (GIFs)',lbl_interval_min:'Intervalo (min)',hint_interval_min:'0 = desactivado. Prefiera el intervalo en número de GIFs de arriba: un contador de GIFs no puede desviarse, a diferencia de un temporizador.',lbl_duration:'Duración (seg)',hint_duration:'Duración de la visualización del reloj antes de reanudar los GIFs.',lbl_tz:'Zona horaria',hint_tz:'La usan el reloj y la fecha; también se ajusta en la página Lugar.',opt_random:'Aleatorio',opt_tetris:'Tetris',opt_pacman:'Pac-Man',opt_spaceinv:'Space Invaders',opt_pong:'Pong',opt_neon:'Neon',opt_matrix:'Matrix',opt_fire:'Fire',opt_rainbow:'Rainbow',opt_plasma:'Plasma',opt_life:'Vida',opt_stars:'Estrellas',opt_rain:'Lluvia',opt_tz_ce:'Francia / España / Alemania / Italia',opt_tz_uk:'Inglaterra (UK) / Portugal',opt_tz_usa_e:'EE.UU. - Este (Nueva York)',opt_tz_usa_c:'EE.UU. - Centro (Chicago)',opt_tz_usa_m:'EE.UU. - Montañas (Denver)',opt_tz_usa_p:'EE.UU. - Pacífico (Los Ángeles)',opt_tz_ee:'Grecia / Rumanía / Finlandia',back_w:'Volver a los widgets',colors_btn:'Colores',msg_confirm_reboot:'¿Reiniciar el ESP32?',msg_rebooting:'Reiniciando...',...HELP_I18N.es}
};
let currentLang='fr';
// Overlay "Chargement en cours..." (2026-08-05, demande utilisateur :
// ~3s d'attente sur mobile avant affichage, impression de plantage/envie
// de F5). Present des le tout premier octet du <body> (avant tout script)
// donc visible des que le navigateur commence a peindre la page, meme si
// le reste du transfert (page + donnees /lang, /load) prend encore du
// temps -- masque via hidePageLoadingOverlay(), appelee en toute fin de
// la chaine de bootstrap (succes ET echec, voir .finally() plus bas).
function showPageLoadingOverlay(){var el=document.getElementById('pageLoadingOverlay');if(el)el.style.display='flex';}
function hidePageLoadingOverlay(){var el=document.getElementById('pageLoadingOverlay');if(el)el.style.display='none';}
function tr(k){return (PAGE_I18N[currentLang]&&PAGE_I18N[currentLang][k])||(window.CFG_I18N&&CFG_I18N[currentLang]&&CFG_I18N[currentLang][k])||PAGE_I18N.fr[k]||(window.CFG_I18N&&CFG_I18N.fr&&CFG_I18N.fr[k])||k;}
function applyLang(backendLang){
  const stored=localStorage.getItem('dmd_lang');
  if(stored&&PAGE_I18N[stored]){currentLang=stored;}
  else if(backendLang&&PAGE_I18N[backendLang]){currentLang=backendLang;}
  else{const nav=(navigator.language||'').substring(0,2);currentLang=PAGE_I18N[nav]?nav:'fr';}
  document.documentElement.lang=currentLang;
  document.title=tr('title');
  const savedTheme=document.getElementById('clock_theme').value;
  document.querySelectorAll('[data-i18n]').forEach(function(el){el.innerHTML=tr(el.dataset.i18n);});
  document.getElementById('clock_theme').value=savedTheme;
  buildTz();
  document.getElementById('langSelect').value=currentLang;
}
function setLang(code){
  localStorage.setItem('dmd_lang',code);
  applyLang();
  fetch('/save-language',{method:'POST',body:'language='+code,headers:{'Content-Type':'application/x-www-form-urlencoded'}}).catch(function(){});
}
let _formDirty=false;
// v69 -- brouillon PARTAGE : tous les reglages modifies sur n'importe quelle page restent en attente (localStorage) et sont envoyes ENSEMBLE par n'importe quel bouton
// Enregistrer / Enreg. & Redemarrer, de n'importe quelle page. Pour QUITTER (Reprendre DMD / Redemarrer) avec des reglages non enregistres, une boite de dialogue le signale et
// propose Enregistrer / Quitter quand meme (confirmLeave). Aucune alerte ailleurs : naviguer entre les pages ou fermer l'onglet reste libre.
const DMD_DRAFT_KEYS=['dmd_draft_home','dmd_draft_basic','dmd_draft_playlist','dmd_draft_network','dmd_draft_clock','dmd_draft_widgets'];
function anyDraft(){try{return DMD_DRAFT_KEYS.some(function(k){return localStorage.getItem(k)!==null;});}catch(e){return false;}}
function allBody(own){const p=new URLSearchParams();DMD_DRAFT_KEYS.forEach(function(k){try{const raw=localStorage.getItem(k);if(!raw)return;const o=JSON.parse(raw);Object.keys(o).forEach(function(id){const v=o[id];if((v===''&&!/^(clk_anim_|clk_digit_|deco_ev_)/.test(id))||v===undefined||v===null)return;if(/^(wifi_|bluetooth_)/.test(id))return;p.set(id,(typeof v==='boolean')?(v?'1':'0'):String(v));});}catch(e){}});if(own)own.forEach(function(v,k){p.set(k,v);});return p;}
function clearAllDrafts(){DMD_DRAFT_KEYS.forEach(function(k){try{localStorage.removeItem(k);}catch(e){}});}
// Boite de dialogue de SORTIE (Reprendre DMD / Redemarrer) : s'il reste des reglages non enregistres, elle l'indique et propose Enregistrer / Quitter quand meme (+ Annuler pour rester). Rien ne s'affiche sinon.
let _leaveBox=null;
function saveAllNow(){if(typeof saveConfig==='function')return Promise.resolve(saveConfig());const f=(typeof queuedFetch==='function')?queuedFetch:fetch;return f('/save',{method:'POST',body:allBody(null),headers:{'Content-Type':'application/x-www-form-urlencoded'}}).then(function(r){return r.text();}).then(function(x){if(x.includes('OK'))clearAllDrafts();}).catch(function(){});}
function confirmLeave(proceed){
  if(!anyDraft()){proceed(false);return;}
  const T={fr:{m:"Des modifications ne sont pas enregistrées.",s:"Enregistrer",q:"Quitter quand même",c:"Annuler"},en:{m:"Some changes are not saved.",s:"Save",q:"Leave anyway",c:"Cancel"},es:{m:"Hay cambios sin guardar.",s:"Guardar",q:"Salir de todos modos",c:"Cancelar"}};
  const L=T[document.documentElement.lang]||T.fr;
  if(_leaveBox){_leaveBox.remove();_leaveBox=null;}
  const ov=document.createElement('div');ov.style.cssText='position:fixed;left:0;top:0;right:0;bottom:0;z-index:100;background:rgba(0,0,0,.65);display:flex;align-items:center;justify-content:center;padding:16px';
  const bx=document.createElement('div');bx.style.cssText='background:#1a1a2e;color:#fff;border:2px solid #ffd146;border-radius:10px;padding:18px 20px;max-width:420px;width:100%;text-align:center;font-size:15px';
  const mt=document.createElement('div');mt.textContent=L.m;mt.style.cssText='margin-bottom:14px;font-weight:bold';bx.appendChild(mt);
  const row=document.createElement('div');row.style.cssText='display:flex;gap:10px;justify-content:center;flex-wrap:wrap';
  const close=function(){ov.remove();_leaveBox=null;};
  const mk=function(txt,css,fn){const x=document.createElement('button');x.type='button';x.textContent=txt;x.style.cssText='cursor:pointer;border-radius:6px;padding:8px 14px;font-size:14px;'+css;x.onclick=fn;row.appendChild(x);return x;};
  mk(L.s,'border:0;background:#ffd146;color:#1a1a2e;font-weight:bold',function(){close();saveAllNow().then(function(){if(!anyDraft())proceed(false);});});
  mk(L.q,'border:1px solid #fff;background:transparent;color:#fff',function(){close();clearAllDrafts();if(typeof _formDirty!=='undefined')_formDirty=false;proceed(true);});
  mk(L.c,'border:0;background:transparent;color:#aaa;text-decoration:underline',close);
  bx.appendChild(row);ov.appendChild(bx);document.body.appendChild(ov);_leaveBox=ov;
}
function stripAccents(s){return s.normalize('NFD').replace(new RegExp('['+String.fromCharCode(768)+'-'+String.fromCharCode(879)+']','g'),'').replace(/[^ -~]/g,'?');}
function showMsg(txt,ok){const el=document.getElementById('msg');el.textContent=txt;el.className='msg '+(ok?'ok':'err');el.style.display='block';if(window._msgTimer)clearTimeout(window._msgTimer);window._msgTimer=setTimeout(()=>{el.style.display='none';},5000);fetch('/dmd-pause',{method:'POST',body:new URLSearchParams({msg:stripAccents(txt),color:ok?'1':'2'}),headers:{'Content-Type':'application/x-www-form-urlencoded'}}).catch(()=>{});}
function showMsgLocal(txt,ok){const el=document.getElementById('msg');el.textContent=txt;el.className='msg '+(ok?'ok':'err');el.style.display='block';if(window._msgTimer)clearTimeout(window._msgTimer);window._msgTimer=setTimeout(()=>{el.style.display='none';},5000);}
function serialize(){const p=new URLSearchParams({clock_theme:document.getElementById('clock_theme').value,clock_themes_mask:document.getElementById('clock_themes_mask').value,clock_tz:document.getElementById('clock_tz').value});const n=CS[4]||{a:'',d:''};p.set('clock_neon_color_enabled',n.d?'1':'0');p.set('clock_neon_color',n.d||'#ff2878');for(let s=0;s<4;s++){const c=CS[5+s]||{a:'',d:''};p.set('clk_anim_'+s,c.a);p.set('clk_digit_'+s,c.d);}p.set('clock_neon_style',document.getElementById('clock_neon_style').value);return p;}
// Brouillon localStorage -- voir le commentaire complet sur la page BASIC
// (correctif "reglages perdus si on change de page", 2026-08-05).
const DRAFT_KEY='dmd_draft_clock';
const DRAFT_FIELDS=['clock_theme','clock_themes_mask','clock_neon_style','clock_tz'];
const TZS=[['CET-1CEST,M3.5.0,M10.5.0/3', 'France / Espagne / Allemagne / Italie', 'France / Spain / Germany / Italy', 'Francia / España / Alemania / Italia'], ['GMT0BST,M3.5.0/1,M10.5.0', 'Angleterre (UK) / Portugal', 'England (UK) / Portugal', 'Inglaterra (UK) / Portugal'], ['EET-2EEST,M3.5.0/3,M10.5.0/4', 'Grèce / Roumanie / Finlande', 'Greece / Romania / Finland', 'Grecia / Rumanía / Finlandia'], ['EST5EDT,M3.2.0,M11.1.0', 'USA - Est (New York)', 'USA - East (New York)', 'EE.UU. - Este (Nueva York)'], ['CST6CDT,M3.2.0,M11.1.0', 'USA - Centre (Chicago)', 'USA - Central (Chicago)', 'EE.UU. - Centro (Chicago)'], ['MST7MDT,M3.2.0,M11.1.0', 'USA - Montagnes (Denver)', 'USA - Mountain (Denver)', 'EE.UU. - Montañas (Denver)'], ['PST8PDT,M3.2.0,M11.1.0', 'USA - Pacifique (Los Angeles)', 'USA - Pacific (Los Angeles)', 'EE.UU. - Pacífico (Los Ángeles)'], ['UTC5', 'UTC-5', 'UTC-5', 'UTC-5'], ['UTC4', 'UTC-4', 'UTC-4', 'UTC-4'], ['UTC3', 'UTC-3', 'UTC-3', 'UTC-3'], ['UTC2', 'UTC-2', 'UTC-2', 'UTC-2'], ['UTC1', 'UTC-1', 'UTC-1', 'UTC-1'], ['UTC0', 'UTC+0', 'UTC+0', 'UTC+0'], ['UTC-1', 'UTC+1', 'UTC+1', 'UTC+1'], ['UTC-2', 'UTC+2', 'UTC+2', 'UTC+2'], ['UTC-3', 'UTC+3', 'UTC+3', 'UTC+3'], ['UTC-4', 'UTC+4', 'UTC+4', 'UTC+4'], ['UTC-5', 'UTC+5', 'UTC+5', 'UTC+5']];
function buildTz(){const s=document.getElementById('clock_tz');if(!s)return;const prev=s.value;const li={fr:1,en:2,es:3}[currentLang]||1;s.innerHTML='';TZS.forEach(function(z){const o=document.createElement('option');o.value=z[0];o.textContent=z[li];s.appendChild(o);});if(prev)setTz(prev);}
function setTz(v){const s=document.getElementById('clock_tz');if(!s||!v)return;s.value=v;if(s.value!==v){const o=document.createElement('option');o.value=v;o.textContent=v;s.appendChild(o);s.value=v;}}
function loadDraft(){try{const raw=localStorage.getItem(DRAFT_KEY);return raw?JSON.parse(raw):null;}catch(e){return null;}}
function saveDraft(){const o={};DRAFT_FIELDS.forEach(id=>{const el=document.getElementById(id);if(!el)return;o[id]=(el.type==='checkbox')?el.checked:el.value;});localStorage.setItem(DRAFT_KEY,JSON.stringify(o));}
// v72 -- apercu en direct du theme horloge sur le DMD physique, immediat a
// la selection (pas de bouton dedie). Independant du brouillon localStorage
// ci-dessus et du bouton "Sauvegarder" -- affichage uniquement, /config.ini
// n'est jamais touche par cet appel.
// v80 -- themes admis au tirage « Aleatoire » : 10 cases (une par option 0..9 du
// <select>, libelles repris tels quels donc deja traduits), valeur cumulee dans
// le champ cache #clock_themes_mask (bit i = theme i). La derniere case cochee
// ne peut pas etre decochee. Ligne visible seulement si Theme = Aleatoire.
function clockMaskValue(){let m=0;document.querySelectorAll('#clockMaskBox input').forEach(c=>{if(c.checked)m|=(1<<Number(c.dataset.bit));});return m;}
function syncClockMask(ev){
  let m=clockMaskValue();
  if(!m&&ev&&ev.target){ev.target.checked=true;m=clockMaskValue();}
  document.getElementById('clock_themes_mask').value=String(m||511);
}
function buildClockMask(mask){
  const box=document.getElementById('clockMaskBox');
  const sel=document.getElementById('clock_theme');
  let m=Number(mask);if(!(m>0&&m<=511))m=511;
  box.innerHTML='';
  for(let i=0;i<9;i++){
    const opt=sel.querySelector('option[value="'+i+'"]');
    const lb=document.createElement('label');
    lb.style.cssText='flex:0 0 auto;font-size:14px;display:flex;align-items:center;gap:8px;cursor:pointer';
    const cb=document.createElement('input');
    cb.type='checkbox';cb.dataset.bit=String(i);cb.checked=!!(m&(1<<i));
    cb.style.cssText='flex:0 0 18px;width:18px;height:18px;min-width:0;margin:0;padding:0';
    cb.addEventListener('input',syncClockMask);
    const sp=document.createElement('span');sp.textContent=opt?opt.textContent:String(i);
    lb.appendChild(cb);lb.appendChild(sp);box.appendChild(lb);
  }
  document.getElementById('clock_themes_mask').value=String(m);
}
function showClockMask(){const tv=document.getElementById('clock_theme').value;document.getElementById('clockMaskRow').style.display=(tv==='-1')?'':'none';document.getElementById('neonStyleRow').style.display=(tv==='4'||tv==='-1')?'':'none';ccShow();}
// Couleurs du theme previsualise : Neon = chiffres ; Plasma / Vie / Etoiles / Pluie = animation + chiffres. Meme etat serveur que la page Couleurs (/clock-color puis /load), applique en direct.
const CD={4:{s:-1,a:null,d:'#ff2878'},5:{s:0,a:'#ff40a0',d:'#ffffff'},6:{s:1,a:'#00be3c',d:'#ffffff'},7:{s:2,a:'#ffffff',d:'#ffe678'},8:{s:3,a:'#00c828',d:'#c8ffc8'}};let CS={};
function ccLoad(d){const h=function(v){return(v&&v[0]==='#')?v:'';};CS[4]={a:'',d:d.clock_neon_color_enabled==='1'?h(d.clock_neon_color):''};for(let s=0;s<4;s++)CS[5+s]={a:h(d['clk_anim_'+s]),d:h(d['clk_digit_'+s])};}
function ccShow(){const t=document.getElementById('clock_theme').value,c=CD[t],r=document.getElementById('clkColRow');if(!c||!CS[t]||(t==='4'&&document.getElementById('clock_neon_style').value!=='0')){r.style.display='none';return;}r.style.display='';document.getElementById('cc_aw').style.display=c.a===null?'none':'';document.getElementById('cc_a').value=CS[t].a||c.a||'#ffffff';document.getElementById('cc_d').value=CS[t].d||c.d;}
let _ccT=0;function ccPush(){const t=document.getElementById('clock_theme').value,c=CD[t],s=CS[t];if(!c||!s)return;clearTimeout(_ccT);_ccT=setTimeout(function(){const b=new URLSearchParams(c.s<0?{n:s.d}:{slot:c.s,a:s.a,d:s.d});fetch('/clock-color',{method:'POST',body:b,headers:{'Content-Type':'application/x-www-form-urlencoded'}}).then(function(){return fetch('/clock-preview',{method:'POST',body:'theme='+t,headers:{'Content-Type':'application/x-www-form-urlencoded'}});}).catch(function(){});_formDirty=true;},150);}
function ccIn(){const t=document.getElementById('clock_theme').value,c=CD[t];if(!c)return;CS[t]={a:c.a===null?'':document.getElementById('cc_a').value,d:document.getElementById('cc_d').value};ccPush();}
function hx(h,s,l){h=((h%360)+360)%360;s/=100;l/=100;const k=function(n){return(n+h/30)%12;},a=s*Math.min(l,1-l),f=function(n){const v=l-a*Math.max(-1,Math.min(k(n)-3,9-k(n),1));return('0'+Math.round(255*v).toString(16)).slice(-2);};return'#'+f(0)+f(8)+f(4);}
function ccAuto(){const t=document.getElementById('clock_theme').value,c=CD[t];if(!c)return;const h=Math.random()*360;if(c.a===null)CS[t]={a:'',d:hx(h,100,58)};else{const dk=Math.random()<.5;CS[t]={a:hx(h,88,dk?30:42),d:hx(h+150+Math.random()*60,92,dk?88:84)};}ccShow();ccPush();}
function ccRaz(){const t=document.getElementById('clock_theme').value;if(!CD[t])return;CS[t]={a:'',d:''};ccShow();ccPush();}
document.addEventListener('DOMContentLoaded',function(){document.getElementById('cc_a').oninput=ccIn;document.getElementById('cc_d').oninput=ccIn;document.getElementById('cc_auto').onclick=ccAuto;document.getElementById('cc_raz').onclick=ccRaz;});
function onNeonStyleChanged(){ccShow();const th=document.getElementById('clock_theme').value;if(th==='4')onClockThemeChanged(th);}
function onClockThemeChanged(theme){
  showClockMask();
  // v73 -- BUG REEL corrige (demande utilisateur) : "Aleatoire" (-1)
  // declenchait quand meme un apercu (un theme tire au sort etait affiche),
  // alors qu'un seul theme previsualise n'a pas de sens pour un reglage qui
  // doit justement varier a chaque rotation. La garde "!== '-1'" existait
  // deja pour l'apercu AUTOMATIQUE a l'ouverture de page (v58) mais pas ici,
  // dans le gestionnaire de selection MANUELLE -- desormais coherente aux
  // deux endroits.
  if(theme==='-1'){fetch('/clock-preview',{method:'POST',body:'theme=stop',headers:{'Content-Type':'application/x-www-form-urlencoded'}}).catch(()=>{});return;}   // v88 -- Aleatoire : ferme l'apercu en cours, retour a l'ecran de config
  fetch('/clock-preview',{method:'POST',body:'theme='+encodeURIComponent(theme)+(theme==='4'?':'+document.getElementById('clock_neon_style').value:''),headers:{'Content-Type':'application/x-www-form-urlencoded'}}).catch(()=>{});
}
// Arret de l'apercu en quittant la page (Basic/Network/Media sont des pages
// separees, pas des onglets JS -- un vrai dechargement de page a donc lieu
// a chaque navigation). navigator.sendBeacon() (pas fetch) est le seul
// moyen fiable d'envoyer une requete PENDANT le dechargement ; le Blob type
// "application/x-www-form-urlencoded" est necessaire pour que
// webServer->hasArg("theme") le reconnaisse cote firmware (un sendBeacon
// avec une simple string finit en text/plain, non reconnu comme formulaire
// par WebServer). Pas de filet de securite additionnel (choix utilisateur) :
// si sendBeacon echoue (fermeture brutale du navigateur), l'apercu reste
// affiche jusqu'au prochain evenement MQTT ou reboot.
function stopClockPreview(){
  try{navigator.sendBeacon('/clock-preview',new Blob(['theme=stop'],{type:'application/x-www-form-urlencoded'}));}catch(e){}
}
window.addEventListener('pagehide',stopClockPreview);
window.addEventListener('beforeunload',stopClockPreview);
function clearDraft(){localStorage.removeItem(DRAFT_KEY);}
function checkEssentialFields(){return fetch('/load').then(r=>r.json()).then(d=>{const missing=[];if(!d.wifi_ssid)missing.push(tr('essential_wifi'));if(d.deco_bg!=='1'&&!d.playlist)missing.push(tr('essential_playlist'));if(d.deco_bg!=='1'&&!d.recalbox_ip)missing.push(tr('essential_ip'));if(!missing.length)return true;return confirm(tr('msg_essential_missing').replace('{fields}',missing.join(', ')));}).catch(()=>true);}
function saveConfig(e){if(e&&e.preventDefault)e.preventDefault();showMsg(tr('msg_saving'),true);return fetch('/save',{method:'POST',body:allBody(serialize()),headers:{'Content-Type':'application/x-www-form-urlencoded'}}).then(r=>r.text()).then(t=>{showMsg(t.includes('OK')?tr('msg_saving'):t,t.includes('OK'));if(t.includes('OK')){_formDirty=false;clearAllDrafts();}}).catch(()=>showMsg(tr('msg_net_error'),false));}
function doReboot(skipConfirm){checkEssentialFields().then(ok=>{if(!ok)return;if(!skipConfirm&&!confirm(tr('msg_confirm_reboot')))return;confirmLeave(function(){showMsg(tr('msg_rebooting'),true);fetch('/reboot').catch(()=>{});});});}
// skipConfirm=true (2026-07-29) : "Enreg. & Redemarrer" a deja un intitule
// explicite -- redemander confirmation juste apres la sauvegarde est
// redondant, contrairement au bouton "Redemarrer" seul.
function saveAndReboot(){saveConfig().then(()=>setTimeout(()=>doReboot(true),400));}
function dmdResume(){checkEssentialFields().then(ok=>{if(!ok)return;confirmLeave(function(discarded){fetch('/dmd-resume',{method:'POST'}).then(()=>{showMsgLocal(tr('msg_dmd_resumed'),true);if(discarded)setTimeout(()=>location.reload(),1200);}).catch(()=>showMsg(tr('msg_net_error'),false));});});}
// Reprise auto a la fermeture -- ESSAYEE puis RETIREE (2026-07-29) : aucun
// moyen fiable de distinguer une vraie fermeture d'onglet/navigateur d'un
// simple rafraichissement de page (habitude trop ancree pour l'utilisateur,
// faux positifs trop frequents -- ni le JS ni le serveur ne peuvent
// distinguer les deux cas, une connexion qui se ferme se ressemble dans
// tous les cas).
// v64 -- BUG REEL corrige, voir le commentaire complet dans WEB_CONFIG_HTML
// (page Affichage) -- meme fix duplique ici (gel reseau du DMD => fetch qui
// ne resout ni ne rejette jamais, .catch() existant inutile dans ce cas).
// C'est cette page precisement qui a revele le bug (champs Horloge vides,
// clock_interval/clock_duration restes a 0 en config.ini faute d'avoir pu
// etre corriges via un formulaire jamais rempli).
function fetchTimeout(u,o,ms){const c=new AbortController();const t=setTimeout(()=>c.abort(),ms);return fetch(u,Object.assign({},o,{signal:c.signal})).finally(()=>clearTimeout(t));}
function fetchLoadRetry(){return fetchTimeout('/load',{},45000).catch(()=>fetchTimeout('/load',{},45000)).then(r=>r.json());}
function loadConfig(){const draft=loadDraft();fetchLoadRetry().then(d=>{
  // v113 -- BUG REEL corrige : une chaine VIDE laissee dans le brouillon
  // (ex. un champ nombre momentanement vide pendant une frappe, sauvegarde
  // par saveDraft() a CHAQUE evenement 'input') passait le test
  // "!==undefined" et ecrasait donc silencieusement la vraie valeur
  // sauvegardee cote serveur a chaque rechargement de page -- observe en
  // reel sur clock_interval/clock_duration (champs vides a l'ouverture,
  // PUIS ecrits a 0 dans config.ini par la sauvegarde suivante, symptome
  // "les champs sont a zero apres F5"). Une chaine vide est desormais
  // traitee comme "pas de brouillon pour ce champ" -- ne change rien pour
  // les cases a cocher (false !== '').
  const g=(k,dv)=>(draft&&draft[k]!==undefined&&draft[k]!=='')?draft[k]:dv;
  document.getElementById('clock_theme').value=g('clock_theme',d.clock_theme||'0');
  document.getElementById('clock_neon_style').value=g('clock_neon_style',d.clock_neon_style||'0');
  buildTz();setTz(g('clock_tz',d.clock_tz||'CET-1CEST,M3.5.0,M10.5.0/3'));
  buildClockMask(g('clock_themes_mask',d.clock_themes_mask||'511'));
  showClockMask();
  ccLoad(d);
  if(draft)_formDirty=true; // reboot/reprise doivent quand meme avertir : la config.ini reelle n'a pas ce brouillon
  // v58 -- demande utilisateur : preview immediat du theme deja
  // preselectionne (config sauvegardee ou brouillon ci-dessus) a
  // l'ouverture de la page, sans avoir a re-cliquer dessus -- SAUF si
  // "Aleatoire" (-1) est preselectionne (rien de pertinent a previsualiser
  // pour un tirage non encore effectue).
  const initialTheme=document.getElementById('clock_theme').value;
  if(initialTheme!=='-1') onClockThemeChanged(initialTheme);
  
}).catch(()=>showMsg(tr('msg_load_error'),false));}
fetchTimeout('/lang',{},45000).then(r=>r.json()).then(d=>{applyLang(d.language);if(d.first_boot==='1'&&!sessionStorage.getItem('dmd_help_seen')){sessionStorage.setItem('dmd_help_seen','1');showHelpModal();}loadConfig();}).catch(()=>{applyLang();loadConfig();}).finally(hidePageLoadingOverlay);
document.getElementById('clockForm').addEventListener('input',()=>{_formDirty=true;saveDraft();});
</script>
<script src="/native.js"></script>
</body>
</html>
)rawliteral";

static const char WEB_CONFIG_BUTTON_HTML[] PROGMEM = R"rawliteral(
<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>RecalBox DMD - Bouton</title>
<link rel="stylesheet" href="/cfg.css?h=@@CFGCSS@@">
<link rel="icon" href="data:,">
<script src="/cfg.js?h=@@CFGJS@@" onerror="try{if(!sessionStorage.cfgR){sessionStorage.cfgR=1;location.reload();}}catch(e){}"></script>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Segoe UI',Tahoma,sans-serif;background:#1a1a2e;color:#eee;padding:16px;max-width:700px;margin:auto}
.btn-row{display:flex;gap:10px;justify-content:center;margin:18px 0;flex-wrap:wrap}
.btn{padding:12px 20px;border:none;border-radius:6px;font-size:13px;font-weight:bold;cursor:pointer}
.btn-resume{background:#2d6a4f;color:#fff}
body{position:relative}
#pageLoadingOverlay{position:fixed;inset:0;background:#1a1a2e;color:#eee;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:16px;font-weight:600;z-index:99999;text-align:center;padding:20px;gap:14px}
#pageLoadingOverlay .pgspin{width:34px;height:34px;border:4px solid #333;border-top-color:#8ab4f8;border-radius:50%;animation:pgspin .8s linear infinite}
@keyframes pgspin{to{transform:rotate(360deg)}}
</style>
</head>
<body>
<div id="pageLoadingOverlay"><div class="pgspin"></div><div data-i18n="loading_text">Chargement en cours...</div></div>
<select id="langSelect" onchange="setLang(this.value)"><option value="fr">FR</option><option value="en">EN</option><option value="es">ES</option></select>
<span id="helpLink" onclick="showHelpModal()" data-i18n="help_link">Aide</span>
<div id="helpBackdrop" class="help-backdrop" onclick="if(event.target===this)closeHelpModal()">
<div class="help-box">
<button class="help-close" onclick="closeHelpModal()">&times;</button>
<h2 data-i18n="help_title">Bienvenue</h2>
<p data-i18n="help_intro"></p>
<h3 data-i18n="help_checklist_title"></h3>
<ul>
<li data-i18n="help_check_ip"></li>
<li data-i18n="help_check_playlist"></li>
<li data-i18n="help_check_wifi"></li>
</ul>
<p id="helpUrlReminder"></p>
<h3 data-i18n="help_features_title"></h3>
<ul>
<li data-i18n="help_feat_playlists"></li>
<li data-i18n="help_feat_clock"></li>
<li data-i18n="help_feat_display"></li>
<li data-i18n="help_feat_network"></li>
</ul>
</div>
</div>
<div class="topnav">
<a href="/" onclick="showPageLoadingOverlay()" data-i18n="nav_home">&#x1F3E0; Accueil</a>
<a href="/config/settings" onclick="showPageLoadingOverlay()" data-i18n="nav_settings">&#x2699; R&eacute;glages</a>
<a href="/config/basic" onclick="showPageLoadingOverlay()" data-i18n="nav_basic">&#x1F4A1; Affichage</a>
<a href="/config/playlist" onclick="showPageLoadingOverlay()" data-i18n="nav_playlist">&#x1F4BF; Playlist</a>
<a href="/config/network" onclick="showPageLoadingOverlay()" data-i18n="nav_network">&#x1F4F6; Wi-Fi</a>
<a href="/config/widgets" onclick="showPageLoadingOverlay()" data-i18n="nav_deco">&#x2728; Widgets &amp; Horloge</a>
<a href="/config/media" onclick="showPageLoadingOverlay()" data-i18n="nav_media">&#x1F4BF; M&eacute;dias</a>
<a href="/config/button" onclick="showPageLoadingOverlay()" class="active" data-i18n="nav_button">&#x1F518; Bouton</a>
</div>
<h1 data-i18n="h1">Bouton</h1>
<form id="btnForm" onsubmit="saveConfig(event)">
<div class="section">
<div class="row"><label data-i18n="lbl_enabled">Activ&eacute;</label><input id="btn_enabled" type="checkbox"><div class="hint" data-i18n="hint_enabled">Bouton physique reli&eacute; entre la broche choisie et GND.</div></div>
<div class="row"><label for="btn_pin" data-i18n="lbl_pin">Broche (GPIO)</label>
<select id="btn_pin"><option value="21">21</option><option value="0">0 (BOOT)</option><option value="2">2</option></select>
<div class="hint" data-i18n="hint_pin">21 = brochage RetroPixelLED-Lite. Un changement de broche demande un red&eacute;marrage.</div></div>
</div>
<div class="section">
<div class="row"><label for="btn_act_short" data-i18n="lbl_short">Appui court</label><select id="btn_act_short"></select></div>
<div class="row"><label for="btn_act_double" data-i18n="lbl_double">Double appui</label><select id="btn_act_double"></select><div class="hint" data-i18n="hint_double">Sans action, l'appui court part imm&eacute;diatement (sinon il attend 0,35 s pour distinguer un double appui).</div></div>
<div class="row"><label for="btn_act_long" data-i18n="lbl_long">Appui long</label><select id="btn_act_long"></select></div>
<div class="row"><label for="btn_act_vlong" data-i18n="lbl_vlong">Appui tr&egrave;s long</label><select id="btn_act_vlong"></select><div class="hint" data-i18n="hint_vlong">Seul geste qui propose les actions de maintenance (mode Wi-Fi de secours, red&eacute;marrage).</div></div>
</div>
<div class="section">
<div class="row"><label for="btn_long_ms" data-i18n="lbl_long_ms">Seuil appui long (ms)</label><input id="btn_long_ms" type="number" min="500" max="5000" step="100"></div>
<div class="row"><label for="btn_vlong_ms" data-i18n="lbl_vlong_ms">Seuil tr&egrave;s long (ms)</label><input id="btn_vlong_ms" type="number" min="3000" max="30000" step="500"></div>
</div>
<div class="btn-row">
<button type="submit" class="btn btn-save" data-i18n="btn_save">&#x1F4BE; Enregistrer</button>
<button type="button" class="btn btn-reboot" onclick="saveAndReboot()" data-i18n="btn_save_reboot">&#x1F504; Enreg. &amp; Red&eacute;marrer</button>
<button type="button" class="btn btn-del" onclick="doReboot()" data-i18n="btn_reboot">&#x1F504; Red&eacute;marrer</button>
<button type="button" class="btn btn-resume" onclick="dmdResume()" data-i18n="btn_resume">&#x25B6; Reprendre DMD</button>
</div>
</form>
<div id="msg" class="msg"></div>
<script>
const HELP_I18N=window.CFG_HELP;
const PAGE_I18N={
fr:{title:'RecalBox DMD - Horloge',h1:'Horloge',lbl_enabled:'Activée',lbl_theme:'Thème',lbl_mask:'Thèmes du tirage',hint_mask:'Cochez les thèmes que le tirage aléatoire peut choisir (au moins un).',hint_theme_live:'&#x1F4A1; Aperçu affiché en direct sur l\'écran DMD tant que cette page est ouverte.',lbl_neon_color:'Couleur Neon',lbl_custom:'Personnalisée',hint_neon:'Thème Neon uniquement',lbl_interval_gifs:'Intervalle (GIFs)',lbl_interval_min:'Intervalle (min)',hint_interval_min:'0 = désactivé. Préférez l\'intervalle en nombre de GIFs ci-dessus : un compteur de GIFs ne peut pas dériver, contrairement à un minuteur.',lbl_duration:'Durée (sec)',hint_duration:'Durée d\'affichage de l\'horloge avant de reprendre les GIFs.',lbl_tz:'Fuseau horaire',opt_random:'Aléatoire',opt_tetris:'Tetris',opt_pacman:'Pac-Man',opt_spaceinv:'Space Invaders',opt_pong:'Pong',opt_neon:'Neon',opt_matrix:'Matrix',opt_fire:'Fire',opt_rainbow:'Rainbow',opt_tz_ce:'France / Espagne / Allemagne / Italie',opt_tz_uk:'Angleterre (UK) / Portugal',opt_tz_usa_e:'USA - Est (New York)',opt_tz_usa_c:'USA - Centre (Chicago)',opt_tz_usa_m:'USA - Montagnes (Denver)',opt_tz_usa_p:'USA - Pacifique (Los Angeles)',opt_tz_ee:'Grèce / Roumanie / Finlande',msg_confirm_reboot:'Redémarrer l\'ESP32 ?',msg_rebooting:'Redémarrage...',title:'RecalBox DMD - Bouton',h1:'Bouton',lbl_enabled:'Activé',hint_enabled:'Bouton physique relié entre la broche choisie et GND.',lbl_pin:'Broche (GPIO)',hint_pin:'21 = brochage RetroPixelLED-Lite. Un changement de broche demande un redémarrage.',lbl_short:'Appui court',lbl_double:'Double appui',hint_double:'Sans action, l\'appui court part immédiatement (sinon il attend 0,35 s pour distinguer un double appui).',lbl_long:'Appui long',lbl_vlong:'Appui très long',hint_vlong:'Seul geste qui propose les actions de maintenance (mode Wi-Fi de secours, redémarrage).',lbl_long_ms:'Seuil appui long (ms)',lbl_vlong_ms:'Seuil très long (ms)',act0:'Aucune action',act1:'GIF suivant',act2:'Pause / reprise',act3:'Séquence widgets maintenant',act4:'Luminosité (cycle 25-100 %)',act5:'Écran éteint / allumé',act6:'Écran d\'information (IP, version, Wi-Fi)',act7:'Afficher l\'URL de config',act8:'Reprendre DMD',act9:'Mode Wi-Fi de secours (AP)',act10:'Redémarrer',act11:'Horloge seule maintenant (forcée)',act12:'Diagnostic Wi-Fi / Recalbox (signal, latence)',...HELP_I18N.fr},
en:{title:'RecalBox DMD - Clock',h1:'Clock',lbl_enabled:'Enabled',lbl_theme:'Theme',lbl_mask:'Random draw themes',hint_mask:'Tick the themes the random draw may pick (at least one).',hint_theme_live:'&#x1F4A1; Live preview shown directly on the DMD screen while this page is open.',lbl_neon_color:'Neon color',lbl_custom:'Custom',hint_neon:'Neon theme only',lbl_interval_gifs:'Interval (GIFs)',lbl_interval_min:'Interval (min)',hint_interval_min:'0 = disabled. Prefer the GIF-count interval above: a GIF counter cannot drift, unlike a timer.',lbl_duration:'Duration (sec)',hint_duration:'How long the clock stays displayed before resuming GIFs.',lbl_tz:'Timezone',opt_random:'Random',opt_tetris:'Tetris',opt_pacman:'Pac-Man',opt_spaceinv:'Space Invaders',opt_pong:'Pong',opt_neon:'Neon',opt_matrix:'Matrix',opt_fire:'Fire',opt_rainbow:'Rainbow',opt_tz_ce:'France / Spain / Germany / Italy',opt_tz_uk:'England (UK) / Portugal',opt_tz_usa_e:'USA - East (New York)',opt_tz_usa_c:'USA - Central (Chicago)',opt_tz_usa_m:'USA - Mountain (Denver)',opt_tz_usa_p:'USA - Pacific (Los Angeles)',opt_tz_ee:'Greece / Romania / Finland',msg_confirm_reboot:'Reboot the ESP32?',msg_rebooting:'Rebooting...',title:'RecalBox DMD - Button',h1:'Button',lbl_enabled:'Enabled',hint_enabled:'Physical button wired between the chosen pin and GND.',lbl_pin:'Pin (GPIO)',hint_pin:'21 = RetroPixelLED-Lite pinout. Changing the pin requires a reboot.',lbl_short:'Short press',lbl_double:'Double press',hint_double:'With no action, the short press fires immediately (otherwise it waits 0.35 s to tell a double press apart).',lbl_long:'Long press',lbl_vlong:'Very long press',hint_vlong:'Only gesture offering the maintenance actions (rescue Wi-Fi mode, reboot).',lbl_long_ms:'Long press threshold (ms)',lbl_vlong_ms:'Very long threshold (ms)',act0:'No action',act1:'Next GIF',act2:'Pause / resume',act3:'Widgets sequence now',act4:'Brightness (cycle 25-100 %)',act5:'Screen off / on',act6:'Info screen (IP, version, Wi-Fi)',act7:'Show config URL',act8:'Resume DMD',act9:'Rescue Wi-Fi mode (AP)',act10:'Reboot',act11:'Clock only now (forced)',act12:'Wi-Fi / Recalbox diagnostics (signal, latency)',...HELP_I18N.en},
es:{title:'RecalBox DMD - Reloj',h1:'Reloj',lbl_enabled:'Activado',lbl_theme:'Tema',lbl_mask:'Temas del sorteo',hint_mask:'Marque los temas que el sorteo aleatorio puede elegir (al menos uno).',hint_theme_live:'&#x1F4A1; Vista previa mostrada en directo en la pantalla DMD mientras esta página esté abierta.',lbl_neon_color:'Color Neon',lbl_custom:'Personalizado',hint_neon:'Solo tema Neon',lbl_interval_gifs:'Intervalo (GIFs)',lbl_interval_min:'Intervalo (min)',hint_interval_min:'0 = desactivado. Prefiera el intervalo en número de GIFs de arriba: un contador de GIFs no puede desviarse, a diferencia de un temporizador.',lbl_duration:'Duración (seg)',hint_duration:'Duración de la visualización del reloj antes de reanudar los GIFs.',lbl_tz:'Zona horaria',opt_random:'Aleatorio',opt_tetris:'Tetris',opt_pacman:'Pac-Man',opt_spaceinv:'Space Invaders',opt_pong:'Pong',opt_neon:'Neon',opt_matrix:'Matrix',opt_fire:'Fire',opt_rainbow:'Rainbow',opt_tz_ce:'Francia / España / Alemania / Italia',opt_tz_uk:'Inglaterra (UK) / Portugal',opt_tz_usa_e:'EE.UU. - Este (Nueva York)',opt_tz_usa_c:'EE.UU. - Centro (Chicago)',opt_tz_usa_m:'EE.UU. - Montañas (Denver)',opt_tz_usa_p:'EE.UU. - Pacífico (Los Ángeles)',opt_tz_ee:'Grecia / Rumanía / Finlandia',msg_confirm_reboot:'¿Reiniciar el ESP32?',msg_rebooting:'Reiniciando...',title:'RecalBox DMD - Botón',h1:'Botón',lbl_enabled:'Activado',hint_enabled:'Botón físico conectado entre el pin elegido y GND.',lbl_pin:'Pin (GPIO)',hint_pin:'21 = patillaje RetroPixelLED-Lite. Cambiar el pin requiere reiniciar.',lbl_short:'Pulsación corta',lbl_double:'Doble pulsación',hint_double:'Sin acción, la pulsación corta actúa de inmediato (si no, espera 0,35 s para distinguir una doble pulsación).',lbl_long:'Pulsación larga',lbl_vlong:'Pulsación muy larga',hint_vlong:'Único gesto que ofrece las acciones de mantenimiento (modo Wi-Fi de rescate, reinicio).',lbl_long_ms:'Umbral pulsación larga (ms)',lbl_vlong_ms:'Umbral muy larga (ms)',act0:'Ninguna acción',act1:'GIF siguiente',act2:'Pausa / reanudar',act3:'Secuencia de widgets ahora',act4:'Brillo (ciclo 25-100 %)',act5:'Pantalla apagada / encendida',act6:'Pantalla de información (IP, versión, Wi-Fi)',act7:'Mostrar URL de configuración',act8:'Reanudar DMD',act9:'Modo Wi-Fi de rescate (AP)',act10:'Reiniciar',act11:'Solo reloj ahora (forzado)',act12:'Diagnóstico Wi-Fi / Recalbox (señal, latencia)',...HELP_I18N.es}
};
let currentLang='fr';
// Overlay "Chargement en cours..." (2026-08-05, demande utilisateur :
// ~3s d'attente sur mobile avant affichage, impression de plantage/envie
// de F5). Present des le tout premier octet du <body> (avant tout script)
// donc visible des que le navigateur commence a peindre la page, meme si
// le reste du transfert (page + donnees /lang, /load) prend encore du
// temps -- masque via hidePageLoadingOverlay(), appelee en toute fin de
// la chaine de bootstrap (succes ET echec, voir .finally() plus bas).
function showPageLoadingOverlay(){var el=document.getElementById('pageLoadingOverlay');if(el)el.style.display='flex';}
function hidePageLoadingOverlay(){var el=document.getElementById('pageLoadingOverlay');if(el)el.style.display='none';}
function tr(k){return (PAGE_I18N[currentLang]&&PAGE_I18N[currentLang][k])||(window.CFG_I18N&&CFG_I18N[currentLang]&&CFG_I18N[currentLang][k])||PAGE_I18N.fr[k]||(window.CFG_I18N&&CFG_I18N.fr&&CFG_I18N.fr[k])||k;}
function applyLang(backendLang){
  const stored=localStorage.getItem('dmd_lang');
  if(stored&&PAGE_I18N[stored]){currentLang=stored;}
  else if(backendLang&&PAGE_I18N[backendLang]){currentLang=backendLang;}
  else{const nav=(navigator.language||'').substring(0,2);currentLang=PAGE_I18N[nav]?nav:'fr';}
  document.documentElement.lang=currentLang;
  document.title=tr('title');
  document.querySelectorAll('[data-i18n]').forEach(function(el){el.innerHTML=tr(el.dataset.i18n);});
  buildActionSelects();
  document.getElementById('langSelect').value=currentLang;
}
function setLang(code){
  localStorage.setItem('dmd_lang',code);
  applyLang();
  fetch('/save-language',{method:'POST',body:'language='+code,headers:{'Content-Type':'application/x-www-form-urlencoded'}}).catch(function(){});
}
let _formDirty=false;
// v69 -- brouillon PARTAGE : tous les reglages modifies sur n'importe quelle page restent en attente (localStorage) et sont envoyes ENSEMBLE par n'importe quel bouton
// Enregistrer / Enreg. & Redemarrer, de n'importe quelle page. Pour QUITTER (Reprendre DMD / Redemarrer) avec des reglages non enregistres, une boite de dialogue le signale et
// propose Enregistrer / Quitter quand meme (confirmLeave). Aucune alerte ailleurs : naviguer entre les pages ou fermer l'onglet reste libre.
const DMD_DRAFT_KEYS=['dmd_draft_home','dmd_draft_basic','dmd_draft_playlist','dmd_draft_network','dmd_draft_clock','dmd_draft_widgets'];
function anyDraft(){try{return DMD_DRAFT_KEYS.some(function(k){return localStorage.getItem(k)!==null;});}catch(e){return false;}}
function allBody(own){const p=new URLSearchParams();DMD_DRAFT_KEYS.forEach(function(k){try{const raw=localStorage.getItem(k);if(!raw)return;const o=JSON.parse(raw);Object.keys(o).forEach(function(id){const v=o[id];if((v===''&&!/^(clk_anim_|clk_digit_|deco_ev_)/.test(id))||v===undefined||v===null)return;if(/^(wifi_|bluetooth_)/.test(id))return;p.set(id,(typeof v==='boolean')?(v?'1':'0'):String(v));});}catch(e){}});if(own)own.forEach(function(v,k){p.set(k,v);});return p;}
function clearAllDrafts(){DMD_DRAFT_KEYS.forEach(function(k){try{localStorage.removeItem(k);}catch(e){}});}
// Boite de dialogue de SORTIE (Reprendre DMD / Redemarrer) : s'il reste des reglages non enregistres, elle l'indique et propose Enregistrer / Quitter quand meme (+ Annuler pour rester). Rien ne s'affiche sinon.
let _leaveBox=null;
function saveAllNow(){if(typeof saveConfig==='function')return Promise.resolve(saveConfig());const f=(typeof queuedFetch==='function')?queuedFetch:fetch;return f('/save',{method:'POST',body:allBody(null),headers:{'Content-Type':'application/x-www-form-urlencoded'}}).then(function(r){return r.text();}).then(function(x){if(x.includes('OK'))clearAllDrafts();}).catch(function(){});}
function confirmLeave(proceed){
  if(!anyDraft()){proceed(false);return;}
  const T={fr:{m:"Des modifications ne sont pas enregistrées.",s:"Enregistrer",q:"Quitter quand même",c:"Annuler"},en:{m:"Some changes are not saved.",s:"Save",q:"Leave anyway",c:"Cancel"},es:{m:"Hay cambios sin guardar.",s:"Guardar",q:"Salir de todos modos",c:"Cancelar"}};
  const L=T[document.documentElement.lang]||T.fr;
  if(_leaveBox){_leaveBox.remove();_leaveBox=null;}
  const ov=document.createElement('div');ov.style.cssText='position:fixed;left:0;top:0;right:0;bottom:0;z-index:100;background:rgba(0,0,0,.65);display:flex;align-items:center;justify-content:center;padding:16px';
  const bx=document.createElement('div');bx.style.cssText='background:#1a1a2e;color:#fff;border:2px solid #ffd146;border-radius:10px;padding:18px 20px;max-width:420px;width:100%;text-align:center;font-size:15px';
  const mt=document.createElement('div');mt.textContent=L.m;mt.style.cssText='margin-bottom:14px;font-weight:bold';bx.appendChild(mt);
  const row=document.createElement('div');row.style.cssText='display:flex;gap:10px;justify-content:center;flex-wrap:wrap';
  const close=function(){ov.remove();_leaveBox=null;};
  const mk=function(txt,css,fn){const x=document.createElement('button');x.type='button';x.textContent=txt;x.style.cssText='cursor:pointer;border-radius:6px;padding:8px 14px;font-size:14px;'+css;x.onclick=fn;row.appendChild(x);return x;};
  mk(L.s,'border:0;background:#ffd146;color:#1a1a2e;font-weight:bold',function(){close();saveAllNow().then(function(){if(!anyDraft())proceed(false);});});
  mk(L.q,'border:1px solid #fff;background:transparent;color:#fff',function(){close();clearAllDrafts();if(typeof _formDirty!=='undefined')_formDirty=false;proceed(true);});
  mk(L.c,'border:0;background:transparent;color:#aaa;text-decoration:underline',close);
  bx.appendChild(row);ov.appendChild(bx);document.body.appendChild(ov);_leaveBox=ov;
}
function stripAccents(s){return s.normalize('NFD').replace(new RegExp('['+String.fromCharCode(768)+'-'+String.fromCharCode(879)+']','g'),'').replace(/[^ -~]/g,'?');}
function showMsg(txt,ok){const el=document.getElementById('msg');el.textContent=txt;el.className='msg '+(ok?'ok':'err');el.style.display='block';if(window._msgTimer)clearTimeout(window._msgTimer);window._msgTimer=setTimeout(()=>{el.style.display='none';},5000);fetch('/dmd-pause',{method:'POST',body:new URLSearchParams({msg:stripAccents(txt),color:ok?'1':'2'}),headers:{'Content-Type':'application/x-www-form-urlencoded'}}).catch(()=>{});}
function showMsgLocal(txt,ok){const el=document.getElementById('msg');el.textContent=txt;el.className='msg '+(ok?'ok':'err');el.style.display='block';if(window._msgTimer)clearTimeout(window._msgTimer);window._msgTimer=setTimeout(()=>{el.style.display='none';},5000);}
const ACTS_ALL=[0,1,2,3,4,5,6,7,8,9,10,11,12];
const ACTS_NOMAINT=[0,1,2,3,4,5,6,7,8,11,12];   // les actions 9 (AP de secours) et 10 (redemarrage) : appui tres long seulement
function buildActionSelects(){
  [['btn_act_short',ACTS_NOMAINT],['btn_act_double',ACTS_NOMAINT],['btn_act_long',ACTS_NOMAINT],['btn_act_vlong',ACTS_ALL]].forEach(function(p){
    const sel=document.getElementById(p[0]);if(!sel)return;
    const prev=sel.value;
    sel.innerHTML='';
    p[1].forEach(function(id){const o=document.createElement('option');o.value=String(id);o.textContent=tr('act'+id).replace(/&#x[0-9A-F]+;/g,'');sel.appendChild(o);});
    if(prev!=='')sel.value=prev;
  });
}
function serialize(){return new URLSearchParams({btn_enabled:document.getElementById('btn_enabled').checked?'1':'0',btn_pin:document.getElementById('btn_pin').value,btn_act_short:document.getElementById('btn_act_short').value,btn_act_double:document.getElementById('btn_act_double').value,btn_act_long:document.getElementById('btn_act_long').value,btn_act_vlong:document.getElementById('btn_act_vlong').value,btn_long_ms:document.getElementById('btn_long_ms').value,btn_vlong_ms:document.getElementById('btn_vlong_ms').value});}
function checkEssentialFields(){return fetch('/load').then(r=>r.json()).then(d=>{const missing=[];if(!d.wifi_ssid)missing.push(tr('essential_wifi'));if(d.deco_bg!=='1'&&!d.playlist)missing.push(tr('essential_playlist'));if(d.deco_bg!=='1'&&!d.recalbox_ip)missing.push(tr('essential_ip'));if(!missing.length)return true;return confirm(tr('msg_essential_missing').replace('{fields}',missing.join(', ')));}).catch(()=>true);}
function saveConfig(e){if(e&&e.preventDefault)e.preventDefault();showMsg(tr('msg_saving'),true);return fetch('/save',{method:'POST',body:allBody(serialize()),headers:{'Content-Type':'application/x-www-form-urlencoded'}}).then(r=>r.text()).then(t=>{showMsg(t.includes('OK')?tr('msg_saving'):t,t.includes('OK'));if(t.includes('OK')){_formDirty=false;clearAllDrafts();}}).catch(()=>showMsg(tr('msg_net_error'),false));}
function doReboot(skipConfirm){checkEssentialFields().then(ok=>{if(!ok)return;if(!skipConfirm&&!confirm(tr('msg_confirm_reboot')))return;confirmLeave(function(){showMsg(tr('msg_rebooting'),true);fetch('/reboot').catch(()=>{});});});}
// skipConfirm=true (2026-07-29) : "Enreg. & Redemarrer" a deja un intitule
// explicite -- redemander confirmation juste apres la sauvegarde est
// redondant, contrairement au bouton "Redemarrer" seul.
function saveAndReboot(){saveConfig().then(()=>setTimeout(()=>doReboot(true),400));}
function dmdResume(){checkEssentialFields().then(ok=>{if(!ok)return;confirmLeave(function(discarded){fetch('/dmd-resume',{method:'POST'}).then(()=>{showMsgLocal(tr('msg_dmd_resumed'),true);if(discarded)setTimeout(()=>location.reload(),1200);}).catch(()=>showMsg(tr('msg_net_error'),false));});});}
// Reprise auto a la fermeture -- ESSAYEE puis RETIREE (2026-07-29) : aucun
// moyen fiable de distinguer une vraie fermeture d'onglet/navigateur d'un
// simple rafraichissement de page (habitude trop ancree pour l'utilisateur,
// faux positifs trop frequents -- ni le JS ni le serveur ne peuvent
// distinguer les deux cas, une connexion qui se ferme se ressemble dans
// tous les cas).
// v64 -- BUG REEL corrige, voir le commentaire complet dans WEB_CONFIG_HTML
// (page Affichage) -- meme fix duplique ici (gel reseau du DMD => fetch qui
// ne resout ni ne rejette jamais, .catch() existant inutile dans ce cas).
// C'est cette page precisement qui a revele le bug (champs Horloge vides,
// clock_interval/clock_duration restes a 0 en config.ini faute d'avoir pu
// etre corriges via un formulaire jamais rempli).
function fetchTimeout(u,o,ms){const c=new AbortController();const t=setTimeout(()=>c.abort(),ms);return fetch(u,Object.assign({},o,{signal:c.signal})).finally(()=>clearTimeout(t));}
function fetchLoadRetry(){return fetchTimeout('/load',{},45000).catch(()=>fetchTimeout('/load',{},45000)).then(r=>r.json());}
function loadConfig(){fetchLoadRetry().then(d=>{
  document.getElementById('btn_enabled').checked=(d.btn_enabled==='1');
  document.getElementById('btn_pin').value=d.btn_pin||'21';
  document.getElementById('btn_act_short').value=d.btn_act_short||'1';
  document.getElementById('btn_act_double').value=d.btn_act_double||'3';
  document.getElementById('btn_act_long').value=d.btn_act_long||'2';
  document.getElementById('btn_act_vlong').value=d.btn_act_vlong||'6';
  document.getElementById('btn_long_ms').value=d.btn_long_ms||'1500';
  document.getElementById('btn_vlong_ms').value=d.btn_vlong_ms||'10000';
}).catch(()=>showMsg(tr('msg_load_error'),false));}
fetchTimeout('/lang',{},45000).then(r=>r.json()).then(d=>{applyLang(d.language);if(d.first_boot==='1'&&!sessionStorage.getItem('dmd_help_seen')){sessionStorage.setItem('dmd_help_seen','1');showHelpModal();}loadConfig();}).catch(()=>{applyLang();loadConfig();}).finally(hidePageLoadingOverlay);
document.getElementById('btnForm').addEventListener('input',()=>{_formDirty=true;});
</script>
<script src="/native.js"></script>
</body>
</html>
)rawliteral";

static const char WEB_CONFIG_BRIGHT_HTML[] PROGMEM = R"rawliteral(
<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>RecalBox DMD - Luminosit&eacute;</title>
<link rel="stylesheet" href="/cfg.css?h=@@CFGCSS@@">
<link rel="icon" href="data:,">
<script src="/cfg.js?h=@@CFGJS@@" onerror="try{if(!sessionStorage.cfgR){sessionStorage.cfgR=1;location.reload();}}catch(e){}"></script>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Segoe UI',Tahoma,sans-serif;background:#1a1a2e;color:#eee;padding:16px;max-width:700px;margin:auto}
.btn-row{display:flex;gap:10px;justify-content:center;margin:18px 0;flex-wrap:wrap}
.btn{padding:12px 20px;border:none;border-radius:6px;font-size:13px;font-weight:bold;cursor:pointer}
.btn-resume{background:#2d6a4f;color:#fff}
body{position:relative}
#pageLoadingOverlay{position:fixed;inset:0;background:#1a1a2e;color:#eee;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:16px;font-weight:600;z-index:99999;text-align:center;padding:20px;gap:14px}
#pageLoadingOverlay .pgspin{width:34px;height:34px;border:4px solid #333;border-top-color:#8ab4f8;border-radius:50%;animation:pgspin .8s linear infinite}
@keyframes pgspin{to{transform:rotate(360deg)}}
</style>
</head>
<body>
<div id="pageLoadingOverlay"><div class="pgspin"></div><div data-i18n="loading_text">Chargement en cours...</div></div>
<select id="langSelect" onchange="setLang(this.value)"><option value="fr">FR</option><option value="en">EN</option><option value="es">ES</option></select>
<span id="helpLink" onclick="showHelpModal()" data-i18n="help_link">Aide</span>
<div id="helpBackdrop" class="help-backdrop" onclick="if(event.target===this)closeHelpModal()">
<div class="help-box">
<button class="help-close" onclick="closeHelpModal()">&times;</button>
<h2 data-i18n="help_title">Bienvenue</h2>
<p data-i18n="help_intro"></p>
<h3 data-i18n="help_checklist_title"></h3>
<ul>
<li data-i18n="help_check_ip"></li>
<li data-i18n="help_check_playlist"></li>
<li data-i18n="help_check_wifi"></li>
</ul>
<p id="helpUrlReminder"></p>
<h3 data-i18n="help_features_title"></h3>
<ul>
<li data-i18n="help_feat_playlists"></li>
<li data-i18n="help_feat_clock"></li>
<li data-i18n="help_feat_display"></li>
<li data-i18n="help_feat_network"></li>
</ul>
</div>
</div>
<div class="topnav">
<a href="/" onclick="showPageLoadingOverlay()" data-i18n="nav_home">&#x1F3E0; Accueil</a>
<a href="/config/settings" onclick="showPageLoadingOverlay()" data-i18n="nav_settings">&#x2699; R&eacute;glages</a>
<a href="/config/basic" onclick="showPageLoadingOverlay()" data-i18n="nav_basic">&#x1F4A1; Affichage</a>
<a href="/config/playlist" onclick="showPageLoadingOverlay()" data-i18n="nav_playlist">&#x1F4BF; Playlist</a>
<a href="/config/network" onclick="showPageLoadingOverlay()" data-i18n="nav_network">&#x1F4F6; Wi-Fi</a>
<a href="/config/widgets" onclick="showPageLoadingOverlay()" data-i18n="nav_deco">&#x2728; Widgets &amp; Horloge</a>
<a href="/config/media" onclick="showPageLoadingOverlay()" data-i18n="nav_media">&#x1F4BF; M&eacute;dias</a>
<a href="/config/button" onclick="showPageLoadingOverlay()" data-i18n="nav_button">&#x1F518; Bouton</a>
</div>
<h1 data-i18n="h1">Planificateur de luminosit&eacute;</h1>
<div class="hint" data-i18n="intro" style="margin:8px 0"></div>
<form id="bsForm" onsubmit="saveConfig(event)">
<div class="section">
<div id="bsRows"></div>
<div id="bsEmpty" class="hint" data-i18n="empty" style="margin:8px 0"></div>
<div class="btn-row"><button type="button" class="btn btn-resume" id="bsAdd" onclick="addSlot()" data-i18n="add">+ Ajouter une plage</button></div>
<div id="bsState" class="hint"></div>
</div>
<div class="btn-row">
<button type="submit" class="btn btn-save" data-i18n="btn_save">&#x1F4BE; Enregistrer</button>
<a class="btn btn-del" href="/config/settings" onclick="showPageLoadingOverlay()" data-i18n="back" style="text-decoration:none">&larr; R&eacute;glages</a>
<button type="button" class="btn btn-resume" onclick="dmdResume()" data-i18n="btn_resume">&#x25B6; Reprendre DMD</button>
</div>
</form>
<div id="msg" class="msg"></div>
<script>
const HELP_I18N=window.CFG_HELP;
const PAGE_I18N={
fr:{title:'RecalBox DMD - Luminosité',h1:'Planificateur de luminosité',intro:'Chaque plage s\'applique à partir de son heure, jusqu\'à la plage suivante (la dernière court jusqu\'à la première du lendemain). 0 % éteint l\'écran. L\'heure est celle du fuseau réglé dans Horloge. Un réglage manuel de la luminosité reste valable jusqu\'à la plage suivante.',empty:'Aucune plage : la luminosité reste celle de la page Réglages.',add:'+ Ajouter une plage',back:'← Réglages',on:'Planificateur activé.',off:'Planificateur désactivé : cochez « Activer » dans Réglages.',max:'24 plages au maximum.',dup:'Deux plages ont la même heure.',off0:'éteint',...HELP_I18N.fr},
en:{title:'RecalBox DMD - Brightness',h1:'Brightness scheduler',intro:'Each slot applies from its time until the next slot (the last one runs until the first of the next day). 0 % turns the screen off. Time uses the timezone set in Clock. A manual brightness change stays until the next slot.',empty:'No slot: brightness stays as set in Settings.',add:'+ Add a slot',back:'← Settings',on:'Scheduler enabled.',off:'Scheduler disabled: tick “Enable” in Settings.',max:'24 slots maximum.',dup:'Two slots have the same time.',off0:'off',...HELP_I18N.en},
es:{title:'RecalBox DMD - Brillo',h1:'Programador de brillo',intro:'Cada tramo se aplica desde su hora hasta el siguiente (el último dura hasta el primero del día siguiente). 0 % apaga la pantalla. La hora usa la zona horaria de Reloj. Un cambio manual de brillo dura hasta el siguiente tramo.',empty:'Ningún tramo: el brillo es el de Ajustes.',add:'+ Añadir un tramo',back:'← Ajustes',on:'Programador activado.',off:'Programador desactivado: marque « Activar » en Ajustes.',max:'24 tramos como máximo.',dup:'Dos tramos tienen la misma hora.',off0:'apagado',...HELP_I18N.es}
};

let currentLang='fr';
// Overlay "Chargement en cours..." (2026-08-05, demande utilisateur :
// ~3s d'attente sur mobile avant affichage, impression de plantage/envie
// de F5). Present des le tout premier octet du <body> (avant tout script)
// donc visible des que le navigateur commence a peindre la page, meme si
// le reste du transfert (page + donnees /lang, /load) prend encore du
// temps -- masque via hidePageLoadingOverlay(), appelee en toute fin de
// la chaine de bootstrap (succes ET echec, voir .finally() plus bas).
function showPageLoadingOverlay(){var el=document.getElementById('pageLoadingOverlay');if(el)el.style.display='flex';}
function hidePageLoadingOverlay(){var el=document.getElementById('pageLoadingOverlay');if(el)el.style.display='none';}
function tr(k){return (PAGE_I18N[currentLang]&&PAGE_I18N[currentLang][k])||(window.CFG_I18N&&CFG_I18N[currentLang]&&CFG_I18N[currentLang][k])||PAGE_I18N.fr[k]||(window.CFG_I18N&&CFG_I18N.fr&&CFG_I18N.fr[k])||k;}
function applyLang(backendLang){
  const stored=localStorage.getItem('dmd_lang');
  if(stored&&PAGE_I18N[stored]){currentLang=stored;}
  else if(backendLang&&PAGE_I18N[backendLang]){currentLang=backendLang;}
  else{const nav=(navigator.language||'').substring(0,2);currentLang=PAGE_I18N[nav]?nav:'fr';}
  document.documentElement.lang=currentLang;
  document.title=tr('title');
  document.querySelectorAll('[data-i18n]').forEach(function(el){el.innerHTML=tr(el.dataset.i18n);});
  renderRows();
  document.getElementById('langSelect').value=currentLang;
}
function setLang(code){
  localStorage.setItem('dmd_lang',code);
  applyLang();
  fetch('/save-language',{method:'POST',body:'language='+code,headers:{'Content-Type':'application/x-www-form-urlencoded'}}).catch(function(){});
}
let _formDirty=false;
// v69 -- brouillon PARTAGE : tous les reglages modifies sur n'importe quelle page restent en attente (localStorage) et sont envoyes ENSEMBLE par n'importe quel bouton
// Enregistrer / Enreg. & Redemarrer, de n'importe quelle page. Pour QUITTER (Reprendre DMD / Redemarrer) avec des reglages non enregistres, une boite de dialogue le signale et
// propose Enregistrer / Quitter quand meme (confirmLeave). Aucune alerte ailleurs : naviguer entre les pages ou fermer l'onglet reste libre.
const DMD_DRAFT_KEYS=['dmd_draft_home','dmd_draft_basic','dmd_draft_playlist','dmd_draft_network','dmd_draft_clock','dmd_draft_widgets'];
function anyDraft(){try{return DMD_DRAFT_KEYS.some(function(k){return localStorage.getItem(k)!==null;});}catch(e){return false;}}
function allBody(own){const p=new URLSearchParams();DMD_DRAFT_KEYS.forEach(function(k){try{const raw=localStorage.getItem(k);if(!raw)return;const o=JSON.parse(raw);Object.keys(o).forEach(function(id){const v=o[id];if((v===''&&!/^(clk_anim_|clk_digit_|deco_ev_)/.test(id))||v===undefined||v===null)return;if(/^(wifi_|bluetooth_)/.test(id))return;p.set(id,(typeof v==='boolean')?(v?'1':'0'):String(v));});}catch(e){}});if(own)own.forEach(function(v,k){p.set(k,v);});return p;}
function clearAllDrafts(){DMD_DRAFT_KEYS.forEach(function(k){try{localStorage.removeItem(k);}catch(e){}});}
// Boite de dialogue de SORTIE (Reprendre DMD / Redemarrer) : s'il reste des reglages non enregistres, elle l'indique et propose Enregistrer / Quitter quand meme (+ Annuler pour rester). Rien ne s'affiche sinon.
let _leaveBox=null;
function saveAllNow(){if(typeof saveConfig==='function')return Promise.resolve(saveConfig());const f=(typeof queuedFetch==='function')?queuedFetch:fetch;return f('/save',{method:'POST',body:allBody(null),headers:{'Content-Type':'application/x-www-form-urlencoded'}}).then(function(r){return r.text();}).then(function(x){if(x.includes('OK'))clearAllDrafts();}).catch(function(){});}
function confirmLeave(proceed){
  if(!anyDraft()){proceed(false);return;}
  const T={fr:{m:"Des modifications ne sont pas enregistrées.",s:"Enregistrer",q:"Quitter quand même",c:"Annuler"},en:{m:"Some changes are not saved.",s:"Save",q:"Leave anyway",c:"Cancel"},es:{m:"Hay cambios sin guardar.",s:"Guardar",q:"Salir de todos modos",c:"Cancelar"}};
  const L=T[document.documentElement.lang]||T.fr;
  if(_leaveBox){_leaveBox.remove();_leaveBox=null;}
  const ov=document.createElement('div');ov.style.cssText='position:fixed;left:0;top:0;right:0;bottom:0;z-index:100;background:rgba(0,0,0,.65);display:flex;align-items:center;justify-content:center;padding:16px';
  const bx=document.createElement('div');bx.style.cssText='background:#1a1a2e;color:#fff;border:2px solid #ffd146;border-radius:10px;padding:18px 20px;max-width:420px;width:100%;text-align:center;font-size:15px';
  const mt=document.createElement('div');mt.textContent=L.m;mt.style.cssText='margin-bottom:14px;font-weight:bold';bx.appendChild(mt);
  const row=document.createElement('div');row.style.cssText='display:flex;gap:10px;justify-content:center;flex-wrap:wrap';
  const close=function(){ov.remove();_leaveBox=null;};
  const mk=function(txt,css,fn){const x=document.createElement('button');x.type='button';x.textContent=txt;x.style.cssText='cursor:pointer;border-radius:6px;padding:8px 14px;font-size:14px;'+css;x.onclick=fn;row.appendChild(x);return x;};
  mk(L.s,'border:0;background:#ffd146;color:#1a1a2e;font-weight:bold',function(){close();saveAllNow().then(function(){if(!anyDraft())proceed(false);});});
  mk(L.q,'border:1px solid #fff;background:transparent;color:#fff',function(){close();clearAllDrafts();if(typeof _formDirty!=='undefined')_formDirty=false;proceed(true);});
  mk(L.c,'border:0;background:transparent;color:#aaa;text-decoration:underline',close);
  bx.appendChild(row);ov.appendChild(bx);document.body.appendChild(ov);_leaveBox=ov;
}
function stripAccents(s){return s.normalize('NFD').replace(new RegExp('['+String.fromCharCode(768)+'-'+String.fromCharCode(879)+']','g'),'').replace(/[^ -~]/g,'?');}
function showMsg(txt,ok){const el=document.getElementById('msg');el.textContent=txt;el.className='msg '+(ok?'ok':'err');el.style.display='block';if(window._msgTimer)clearTimeout(window._msgTimer);window._msgTimer=setTimeout(()=>{el.style.display='none';},5000);fetch('/dmd-pause',{method:'POST',body:new URLSearchParams({msg:stripAccents(txt),color:ok?'1':'2'}),headers:{'Content-Type':'application/x-www-form-urlencoded'}}).catch(()=>{});}
function showMsgLocal(txt,ok){const el=document.getElementById('msg');el.textContent=txt;el.className='msg '+(ok?'ok':'err');el.style.display='block';if(window._msgTimer)clearTimeout(window._msgTimer);window._msgTimer=setTimeout(()=>{el.style.display='none';},5000);}
let SLOTS=[];
function renderRows(){
  const box=document.getElementById('bsRows');if(!box)return;box.innerHTML='';
  SLOTS.forEach(function(s,i){
    const r=document.createElement('div');r.className='row';
    const ti=document.createElement('input');ti.type='time';ti.value=s.t;ti.style.maxWidth='120px';ti.onchange=function(){s.t=ti.value||s.t;_formDirty=true;};
    const rg=document.createElement('input');rg.type='range';rg.min=0;rg.max=100;rg.value=s.p;rg.style.flex='1';
    const v=document.createElement('span');v.style.cssText='min-width:64px;text-align:right;color:#ffd146';v.textContent=s.p===0?tr('off0'):s.p+' %';
    rg.oninput=function(){s.p=Number(rg.value);v.textContent=s.p===0?tr('off0'):s.p+' %';_formDirty=true;};
    const x=document.createElement('button');x.type='button';x.className='btn btn-del';x.style.padding='6px 10px';x.innerHTML='&times;';x.onclick=function(){SLOTS.splice(i,1);_formDirty=true;renderRows();};
    r.appendChild(ti);r.appendChild(rg);r.appendChild(v);r.appendChild(x);box.appendChild(r);
  });
  document.getElementById('bsEmpty').style.display=SLOTS.length?'none':'';
  document.getElementById('bsAdd').style.display=SLOTS.length>=24?'none':'';
}
function addSlot(){if(SLOTS.length>=24){showMsgLocal(tr('max'),false);return;}
  const used=SLOTS.map(function(s){return s.t;});let h=8;while(h<32&&used.indexOf(('0'+(h%24)).slice(-2)+':00')>=0)h++;
  SLOTS.push({t:('0'+(h%24)).slice(-2)+':00',p:100});_formDirty=true;renderRows();}
function parseSlots(s){const o=[];(s||'').split(',').forEach(function(x){const m=/^(\d\d):(\d\d)=(\d+)$/.exec(x.trim());if(m)o.push({t:m[1]+':'+m[2],p:Math.min(100,Number(m[3]))});});o.sort(function(a,b){return a.t<b.t?-1:1;});return o;}
function serialize(){const seen={};let dup=false;SLOTS.forEach(function(s){if(seen[s.t])dup=true;seen[s.t]=1;});if(dup){showMsgLocal(tr('dup'),false);}
  const st=SLOTS.slice().sort(function(a,b){return a.t<b.t?-1:1;}).map(function(s){return s.t+'='+s.p;}).join(',');return new URLSearchParams({bright_sched:st});}
function checkEssentialFields(){return fetch('/load').then(r=>r.json()).then(d=>{const missing=[];if(!d.wifi_ssid)missing.push(tr('essential_wifi'));if(d.deco_bg!=='1'&&!d.playlist)missing.push(tr('essential_playlist'));if(d.deco_bg!=='1'&&!d.recalbox_ip)missing.push(tr('essential_ip'));if(!missing.length)return true;return confirm(tr('msg_essential_missing').replace('{fields}',missing.join(', ')));}).catch(()=>true);}
function saveConfig(e){if(e&&e.preventDefault)e.preventDefault();showMsg(tr('msg_saving'),true);return fetch('/save',{method:'POST',body:allBody(serialize()),headers:{'Content-Type':'application/x-www-form-urlencoded'}}).then(r=>r.text()).then(t=>{showMsg(t.includes('OK')?tr('msg_saving'):t,t.includes('OK'));if(t.includes('OK')){_formDirty=false;clearAllDrafts();}}).catch(()=>showMsg(tr('msg_net_error'),false));}
function doReboot(skipConfirm){checkEssentialFields().then(ok=>{if(!ok)return;if(!skipConfirm&&!confirm(tr('msg_confirm_reboot')))return;confirmLeave(function(){showMsg(tr('msg_rebooting'),true);fetch('/reboot').catch(()=>{});});});}
// skipConfirm=true (2026-07-29) : "Enreg. & Redemarrer" a deja un intitule
// explicite -- redemander confirmation juste apres la sauvegarde est
// redondant, contrairement au bouton "Redemarrer" seul.
function saveAndReboot(){saveConfig().then(()=>setTimeout(()=>doReboot(true),400));}
function dmdResume(){checkEssentialFields().then(ok=>{if(!ok)return;confirmLeave(function(discarded){fetch('/dmd-resume',{method:'POST'}).then(()=>{showMsgLocal(tr('msg_dmd_resumed'),true);if(discarded)setTimeout(()=>location.reload(),1200);}).catch(()=>showMsg(tr('msg_net_error'),false));});});}
// Reprise auto a la fermeture -- ESSAYEE puis RETIREE (2026-07-29) : aucun
// moyen fiable de distinguer une vraie fermeture d'onglet/navigateur d'un
// simple rafraichissement de page (habitude trop ancree pour l'utilisateur,
// faux positifs trop frequents -- ni le JS ni le serveur ne peuvent
// distinguer les deux cas, une connexion qui se ferme se ressemble dans
// tous les cas).
// v64 -- BUG REEL corrige, voir le commentaire complet dans WEB_CONFIG_HTML
// (page Affichage) -- meme fix duplique ici (gel reseau du DMD => fetch qui
// ne resout ni ne rejette jamais, .catch() existant inutile dans ce cas).
// C'est cette page precisement qui a revele le bug (champs Horloge vides,
// clock_interval/clock_duration restes a 0 en config.ini faute d'avoir pu
// etre corriges via un formulaire jamais rempli).
function fetchTimeout(u,o,ms){const c=new AbortController();const t=setTimeout(()=>c.abort(),ms);return fetch(u,Object.assign({},o,{signal:c.signal})).finally(()=>clearTimeout(t));}
function fetchLoadRetry(){return fetchTimeout('/load',{},45000).catch(()=>fetchTimeout('/load',{},45000)).then(r=>r.json());}
function loadConfig(){fetchLoadRetry().then(d=>{
  SLOTS=parseSlots(d.bright_sched);renderRows();
  document.getElementById('bsState').textContent=d.bright_sched_on==='1'?tr('on'):tr('off');
}).catch(()=>showMsg(tr('msg_load_error'),false));}
fetchTimeout('/lang',{},45000).then(r=>r.json()).then(d=>{applyLang(d.language);if(d.first_boot==='1'&&!sessionStorage.getItem('dmd_help_seen')){sessionStorage.setItem('dmd_help_seen','1');showHelpModal();}loadConfig();}).catch(()=>{applyLang();loadConfig();}).finally(hidePageLoadingOverlay);
document.getElementById('bsForm').addEventListener('input',()=>{_formDirty=true;});
</script>
<script src="/native.js"></script>
</body>
</html>
)rawliteral";

static const char WEB_CONFIG_DECO_HTML[] PROGMEM = R"rawliteral(
<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>RecalBox DMD - Widgets & Horloge</title>
<link rel="stylesheet" href="/cfg.css?h=@@CFGCSS@@">
<link rel="icon" href="data:,">
<script src="/cfg.js?h=@@CFGJS@@" onerror="try{if(!sessionStorage.cfgR){sessionStorage.cfgR=1;location.reload();}}catch(e){}"></script>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Segoe UI',Tahoma,sans-serif;background:#1a1a2e;color:#eee;padding:16px;max-width:700px;margin:auto}
.wrow select,.wrow input[type=number]{height:34px;padding:0 10px;font-size:13px;min-width:0;box-sizing:border-box}
.wsel{flex:0 0 150px!important}
.wnum{flex:0 0 64px!important;margin-left:8px}
.wact{flex:1 1 200px;display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin-left:8px}
.wb{height:34px;padding:0 12px;display:inline-flex;align-items:center;font-size:13px;font-weight:bold;text-decoration:none;border-radius:6px;border:1px solid #555;background:#555;color:#fff;cursor:pointer;box-sizing:border-box;white-space:nowrap}
.wcol{display:none;flex-wrap:nowrap;gap:6px;align-items:center;justify-content:space-between;align-self:flex-end;width:150px;margin:0;white-space:nowrap}
.acol{display:flex;flex-direction:column;align-items:flex-start;gap:8px;flex:none;width:150px}
.acol .wsel{flex:none!important;width:150px}
.wcol .cl{display:inline-flex;align-items:center;gap:5px;font-size:12px;color:#aaa;white-space:nowrap}
.wcol .wb{height:34px;padding:0 10px;font-size:12px;justify-content:center}
.wcol input[type=color]{flex:none!important;width:38px;min-width:0!important;height:34px;padding:2px;margin:0}
.wrow.top{align-items:flex-start}
.wamb select{flex:none!important;width:150px}
.wgap{height:1px;background:#2a3b66;margin:18px 0 20px}
.btn-row{display:flex;gap:10px;justify-content:center;margin:18px 0;flex-wrap:wrap}
.btn{padding:12px 20px;border:none;border-radius:6px;font-size:13px;font-weight:bold;cursor:pointer}
.btn-resume{background:#2d6a4f;color:#fff}
body{position:relative}
#pageLoadingOverlay{position:fixed;inset:0;background:#1a1a2e;color:#eee;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:16px;font-weight:600;z-index:99999;text-align:center;padding:20px;gap:14px}
#pageLoadingOverlay .pgspin{width:34px;height:34px;border:4px solid #333;border-top-color:#8ab4f8;border-radius:50%;animation:pgspin .8s linear infinite}
@keyframes pgspin{to{transform:rotate(360deg)}}
</style>
</head>
<body>
<div id="pageLoadingOverlay"><div class="pgspin"></div><div data-i18n="loading">Chargement en cours...</div></div>
<select id="langSelect" onchange="setLang(this.value)"><option value="fr">FR</option><option value="en">EN</option><option value="es">ES</option></select>
<div class="topnav">
<a href="/" onclick="showPageLoadingOverlay()" data-i18n="nav_home">&#x1F3E0; Accueil</a>
<a href="/config/settings" onclick="showPageLoadingOverlay()" data-i18n="nav_settings">&#x2699; R&eacute;glages</a>
<a href="/config/basic" onclick="showPageLoadingOverlay()" data-i18n="nav_basic">&#x1F4A1; Affichage</a>
<a href="/config/playlist" onclick="showPageLoadingOverlay()" data-i18n="nav_playlist">&#x1F4BF; Playlist</a>
<a href="/config/network" onclick="showPageLoadingOverlay()" data-i18n="nav_network">&#x1F4F6; Wi-Fi</a>
<a href="/config/widgets" onclick="showPageLoadingOverlay()" class="active" data-i18n="nav_deco">&#x2728; Widgets &amp; Horloge</a>
<a href="/config/media" onclick="showPageLoadingOverlay()" data-i18n="nav_media">&#x1F4BF; M&eacute;dias</a>
<a href="/config/button" onclick="showPageLoadingOverlay()" data-i18n="nav_button">&#x1F518; Bouton</a>
</div>
<h1 data-i18n="h1">Widgets &amp; Horloge</h1>
<div class="section">
<p style="font-size:14px;line-height:1.5" data-i18n="intro"></p>
</div>
<div class="section">
<div class="row"><label data-i18n="lbl_bg">Fond</label><select id="deco_bg"></select><div class="hint" data-i18n="hint_bg"></div></div>
<div class="row" id="rowT"><label data-i18n="lbl_trig">Déclencheur</label><select id="deco_trigger"></select></div>
<div class="row" id="rowG"><label for="clock_interval" data-i18n="lbl_every_gifs">GIFs</label><input id="clock_interval" type="number" min="1" max="999"></div>
<div class="row" id="rowM"><label for="clock_interval_min" data-i18n="lbl_every_min">min</label><input id="clock_interval_min" type="number" min="1" max="999"></div>
</div>
<div class="section" id="wbox"></div>
<div class="section" style="display:grid;grid-template-columns:max-content 1fr;gap:8px 10px;align-items:center"><a class="btn btn-del" href="/config/schedule" onclick="showPageLoadingOverlay()" style="text-decoration:none;text-align:center;font-family:Arial,sans-serif" data-i18n="sch"></a><small data-i18n="schx"></small><button type="button" class="btn btn-del" id="defDurBt" style="font-family:Arial,sans-serif" data-i18n="defdur"></button><small data-i18n="ddx"></small></div>
<div class="section">
<div class="row"><label data-i18n="lbl_main">Créneau principal</label><select id="deco_main_order"></select><div class="hint" data-i18n="hint_main"></div></div>
<div class="row"><label data-i18n="lbl_add">En plus de</label><select id="deco_add_mode"></select><input id="deco_add_count" type="number" min="1" max="10" style="flex:0 0 70px;min-width:0"><div class="hint" data-i18n="hint_add"></div></div>
</div>
<div class="section">
<div class="row"><label data-i18n="cyc">Cycle</label><span id="cyc"></span></div>
<div class="row"><label data-i18n="seq_main">Créneau principal</label><span id="seq1"></span></div>
<div class="row"><label data-i18n="seq_add">Puis</label><span id="seq2"></span></div>
</div>
<div class="btn-row">
<button type="button" class="btn btn-save" onclick="saveDeco()" data-i18n="save">Enregistrer</button>
<button type="button" class="btn btn-resume" onclick="resumeDmd()" data-i18n="resume">Reprendre DMD</button>
</div>
<div id="msg" class="msg"></div>
<script>
const PAGE_I18N={
fr:{title:'RecalBox DMD - Widgets & Horloge',h1:'Widgets &amp; Horloge',intro:'Le DMD joue une séquence à chaque déclenchement du cycle : un créneau principal (un seul élément parmi ceux réglés « à la place de »), puis les éléments réglés « en plus de ». L\'horloge est un widget comme les autres.',lbl_bg:'Fond',need_place:'Aucun lieu n\'est renseigné : l\'aperçu de la météo et de l\'éphéméride en a besoin. Choisir un lieu maintenant ?',draft_restored:'Sélections non enregistrées restaurées — pensez à enregistrer.',need_widget:'Fond « Widgets seuls » : sélectionnez au moins un widget (ou l\'horloge) avant d\'enregistrer — rien n\'a été enregistré.',rb_restart:'Playlist réactivée : redémarrage pour la charger…',no_pl:'Fond « Playlist de GIFs » activé, mais aucune playlist n\'est sélectionnée : choisissez-en une dans la page Playlist.',bg0:'Playlist de GIFs',bg1:'Widgets seuls (sans playlist)',hint_bg:'Widgets seuls : plus aucun GIF n\'est lu, les widgets s\'enchaînent en continu (le déclencheur est ignoré) et la playlist en cours est désélectionnée — elle est mémorisée et réactivée quand vous repassez à « Playlist de GIFs ». Les jeux, scores et alertes de la Recalbox restent prioritaires.',cont:'enchaînement continu, sans playlist',lbl_trig:'Déclencheur du cycle',tg0:'Nombre de GIFs',tg1:'Temps écoulé',lbl_every_gifs:'Tous les (GIFs)',lbl_every_min:'Toutes les (minutes)',cyc:'Cycle',every_gifs:'tous les {n} GIFs',every_min:'toutes les {n} min',inactive:'aucun élément actif : le cycle est arrêté',seq_main:'Créneau principal',seq_add:'Puis',clock:'Horloge',sec:'s',w0:'Horloge',w0d:'Thème, tirage aléatoire des thèmes, couleur Neon, fuseau horaire.',w1:'Date',w1d:'Jour, mois, numéro de semaine, jours fériés (français).',w2:'Éphéméride',w2d:'Lever et coucher du soleil, durée du jour, phase de la lune. Demande une position (bouton Lieu).',place_btn:'Lieu',w7:'Citations',w7d:'Une citation ou devinette par passage, en défilement vertical, tirée d\'un thème (fichier texte). La durée = nombre de citations affichées d\'affilée (1 par défaut). Thèmes : bouton Citations.',q_all:'Tous les thèmes',q_by:'par',q_ent:'entrées',quotes_btn:'Citations',q_hint:'Aucun thème coché = tous les thèmes. Plusieurs thèmes cochés : tirage au hasard entre eux.',q_n:'{n} thèmes',qn:'cit.',qdur:'Nombre de citations',defdur:'RAZ durées des widgets',defdur_done:'Durées par défaut rétablies (pensez à enregistrer).',w8:'Recalbox : challenge',w8d:'Challenge en cours : jours restants, classement (top 3 et mouvements), votre rang et vos GG. Données envoyées par la Recalbox.',w9:'Recalbox : récompenses',w9d:'Récompenses à gagner dans le challenge en cours (icône, nom, condition).',w10:'Recalbox : santé',w10d:'Voyants température, alimentation, horloge, réseau, disque, mémoire et chiffres clés de la Recalbox.',w11:'Scores en direct',w11d:'Scores des matchs de vos équipes favorites ou de votre sélection nationale (en cours, terminés, à venir).',sp_btn:'Équipes',w6:'Statistiques Recalbox',w6d:'Parties lancées aujourd\'hui et au total, jeu et système les plus joués (comptés par le DMD depuis son installation).',stats_reset:'Remettre à zéro',stats_confirm:'Effacer toutes les statistiques ?',stats_done:'Statistiques effacées',w3:'Compte à rebours',w3d:'Jours restants avant l\'événement le plus proche (bouton Événements).',w4:'Ambiance',w4d:'Animation décorative : plasma, pluie, étoiles, jeu de la vie, liquide ou sable (l\'aperçu utilise le style affiché).',ev_btn:'Événements',amb0:'Aléatoire',amb1:'Plasma',amb2:'Pluie',amb3:'Étoiles',amb4:'Vie',amb5:'Liquide',lq_obj:'Objet flottant',amb6:'Sable',amb7:'Sable 2 (strates)',amb8:'Lava lamp',lv_col:'Couleur',lv_col1:'Couleur 1',lv_col2:'Couleur 2',lv_oil:'Huile',lv_wax:'Cire',lv_auto:'Auto',w5:'Météo',w5d:'Température, mini/maxi et ciel (Open-Meteo, Internet requis). Position et nom : bouton Lieu.',m0:'Désactivé',m1:'À la place de',m2:'En plus de',dur:'Durée (s)',prev:'Aperçu',choose_clock:'Réglages horloge',lbl_main:'Créneau principal',mo0:'Aléatoire',mo1:'Dans l\'ordre (tourniquet)',hint_main:'Un seul élément par apparition du cycle, parmi ceux réglés « à la place de ».',lbl_add:'Éléments « en plus de »',am0:'Tous, dans l\'ordre',am1:'Aléatoire',hint_add:'En mode aléatoire : nombre d\'éléments affichés à chaque apparition, tirés parmi ceux réglés « en plus de ».',rr:'dans l\'ordre',rnd:'{n} au hasard parmi',load_err:'Impossible de charger la config'},
en:{title:'RecalBox DMD - Widgets & Horloge',h1:'Widgets &amp; Horloge',intro:'The DMD plays a sequence each time the cycle fires: a main slot (a single item among those set « instead of »), then the items set « in addition to ». The clock is a widget like the others.',lbl_bg:'Background',need_place:'No place is set: the weather and ephemeris previews need one. Choose a place now?',draft_restored:'Unsaved selections restored — remember to save.',need_widget:'Background “Widgets only”: select at least one widget (or the clock) before saving — nothing was saved.',rb_restart:'Playlist reactivated: restarting to load it…',no_pl:'Background set to “GIF playlist”, but no playlist is selected: pick one on the Playlist page.',bg0:'GIF playlist',bg1:'Widgets only (no playlist)',hint_bg:'Widgets only: no GIF is played any more, widgets run back to back (the trigger is ignored) and the current playlist is deselected — it is remembered and reactivated when you switch back to “GIF playlist”. Recalbox games, scores and alerts still take priority.',cont:'continuous, no playlist',lbl_trig:'Cycle trigger',tg0:'Number of GIFs',tg1:'Elapsed time',lbl_every_gifs:'Every (GIFs)',lbl_every_min:'Every (minutes)',cyc:'Cycle',every_gifs:'every {n} GIFs',every_min:'every {n} min',inactive:'no active item: the cycle is stopped',seq_main:'Main slot',seq_add:'Then',clock:'Clock',sec:'s',w0:'Clock',w0d:'Theme, random theme draw, Neon color, time zone.',w1:'Date',w1d:'Day, month, week number, public holidays (French).',w2:'Ephemeris',w2d:'Sunrise and sunset, day length, moon phase. Needs a position (Place button).',place_btn:'Place',w7:'Quotes',w7d:'One quote or riddle per run, scrolling vertically, drawn from a theme (text file). The duration = number of quotes shown in a row (1 by default). Themes: Quotes button.',q_all:'All themes',q_by:'by',q_ent:'entries',quotes_btn:'Quotes',q_hint:'No theme ticked = all themes. Several ticked: random draw among them.',q_n:'{n} themes',qn:'quotes',qdur:'Number of quotes',defdur:'Reset widget durations',defdur_done:'Default durations restored (remember to save).',w8:'Recalbox: challenge',w8d:'Current challenge: days left, leaderboard (top 3 and moves), your rank and GGs. Data sent by the Recalbox.',w9:'Recalbox: rewards',w9d:'Rewards to win in the current challenge (icon, name, condition).',w10:'Recalbox: health',w10d:'Temperature, power, clock, network, disk and memory lights plus key figures of the Recalbox.',w11:'Live scores',w11d:'Scores of your favorite teams or national team matches (live, finished, upcoming).',sp_btn:'Teams',w6:'Recalbox stats',w6d:'Games started today and in total, most played game and system (counted by the DMD since its installation).',stats_reset:'Reset',stats_confirm:'Erase all statistics?',stats_done:'Statistics erased',w3:'Countdown',w3d:'Days left before the nearest event (Events button).',w4:'Ambience',w4d:'Decorative animation: plasma, rain, stars, game of life, liquid or sand (the preview uses the displayed style).',ev_btn:'Events',amb0:'Random',amb1:'Plasma',amb2:'Rain',amb3:'Stars',amb4:'Life',amb5:'Liquid',lq_obj:'Floating object',amb6:'Sand',amb7:'Sand 2 (layers)',amb8:'Lava lamp',lv_col:'Color',lv_col1:'Color 1',lv_col2:'Color 2',lv_oil:'Oil',lv_wax:'Wax',lv_auto:'Auto',w5:'Weather',w5d:'Temperature, min/max and sky (Open-Meteo, Internet required). Position and name: Place button.',m0:'Disabled',m1:'Instead of',m2:'In addition to',dur:'Duration (s)',prev:'Preview',choose_clock:'Clock settings',lbl_main:'Main slot',mo0:'Random',mo1:'In order (round robin)',hint_main:'One item per cycle appearance, among those set « instead of ».',lbl_add:'« In addition to » items',am0:'All, in order',am1:'Random',hint_add:'In random mode: how many items are shown each time, drawn among those set « in addition to ».',rr:'in order',rnd:'{n} random among',load_err:'Unable to load config'},
es:{title:'RecalBox DMD - Widgets & Horloge',h1:'Widgets &amp; Horloge',intro:'El DMD reproduce una secuencia cada vez que se activa el ciclo: un espacio principal (un solo elemento entre los marcados « en lugar de »), y después los marcados « además de ». El reloj es un widget como los demás.',lbl_bg:'Fondo',need_place:'No hay ningún lugar definido: la vista previa del tiempo y de las efemérides lo necesita. ¿Elegir un lugar ahora?',draft_restored:'Selecciones sin guardar restauradas — recuerde guardar.',need_widget:'Fondo « Solo widgets »: seleccione al menos un widget (o el reloj) antes de guardar — no se guardó nada.',rb_restart:'Lista reactivada: reiniciando para cargarla…',no_pl:'Fondo « Lista de GIFs » activado, pero no hay lista seleccionada: elija una en la página Lista.',bg0:'Lista de GIFs',bg1:'Solo widgets (sin lista)',hint_bg:'Solo widgets: ya no se reproduce ningún GIF, los widgets se encadenan sin parar (el disparador se ignora) y la lista actual se deselecciona — se recuerda y se reactiva al volver a « Lista de GIFs ». Los juegos, puntuaciones y alertas de Recalbox siguen siendo prioritarios.',cont:'continuo, sin lista',lbl_trig:'Disparador del ciclo',tg0:'Número de GIFs',tg1:'Tiempo transcurrido',lbl_every_gifs:'Cada (GIFs)',lbl_every_min:'Cada (minutos)',cyc:'Ciclo',every_gifs:'cada {n} GIFs',every_min:'cada {n} min',inactive:'ningún elemento activo: el ciclo está parado',seq_main:'Espacio principal',seq_add:'Luego',clock:'Reloj',sec:'s',w0:'Reloj',w0d:'Tema, sorteo aleatorio de temas, color Neon, zona horaria.',w1:'Fecha',w1d:'Día, mes, número de semana, festivos (franceses).',w2:'Efemérides',w2d:'Amanecer y atardecer, duración del día, fase de la luna. Requiere una posición (botón Lugar).',place_btn:'Lugar',w7:'Citas',w7d:'Una cita o adivinanza por pasada, con desplazamiento vertical, de un tema (archivo de texto). La duración = número de citas mostradas seguidas (1 por defecto). Temas: botón Citas.',q_all:'Todos los temas',q_by:'por',q_ent:'entradas',quotes_btn:'Citas',q_hint:'Ningún tema marcado = todos. Varios marcados: sorteo al azar entre ellos.',q_n:'{n} temas',qn:'citas',qdur:'Número de citas',defdur:'Restablecer duraciones',defdur_done:'Duraciones por defecto restauradas (no olvide guardar).',w8:'Recalbox: desafío',w8d:'Desafío en curso: días restantes, clasificación (top 3 y movimientos), su puesto y sus GG. Datos enviados por la Recalbox.',w9:'Recalbox: recompensas',w9d:'Recompensas por ganar en el desafío en curso (icono, nombre, condición).',w10:'Recalbox: salud',w10d:'Luces de temperatura, alimentación, reloj, red, disco y memoria, y cifras clave de la Recalbox.',w11:'Marcadores en directo',w11d:'Resultados de los partidos de sus equipos favoritos o de su selección nacional (en juego, terminados, próximos).',sp_btn:'Equipos',w6:'Estadísticas Recalbox',w6d:'Partidas iniciadas hoy y en total, juego y sistema más jugados (contadas por el DMD desde su instalación).',stats_reset:'Poner a cero',stats_confirm:'¿Borrar todas las estadísticas?',stats_done:'Estadísticas borradas',w3:'Cuenta atrás',w3d:'Días que faltan para el evento más próximo (botón Eventos).',w4:'Ambiente',w4d:'Animación decorativa: plasma, lluvia, estrellas, juego de la vida, líquido o arena (la vista previa usa el estilo mostrado).',ev_btn:'Eventos',amb0:'Aleatorio',amb1:'Plasma',amb2:'Lluvia',amb3:'Estrellas',amb4:'Vida',amb5:'Líquido',lq_obj:'Objeto flotante',amb6:'Arena',amb7:'Arena 2 (estratos)',amb8:'Lava lamp',lv_col:'Color',lv_col1:'Color 1',lv_col2:'Color 2',lv_oil:'Aceite',lv_wax:'Cera',lv_auto:'Auto',w5:'Tiempo',w5d:'Temperatura, mín/máx y cielo (Open-Meteo, requiere Internet). Posición y nombre: botón Lugar.',m0:'Desactivado',m1:'En lugar de',m2:'Además de',dur:'Duración (s)',prev:'Vista previa',choose_clock:'Ajustes del reloj',lbl_main:'Espacio principal',mo0:'Aleatorio',mo1:'En orden (rotación)',hint_main:'Un solo elemento por aparición del ciclo, entre los marcados « en lugar de ».',lbl_add:'Elementos « además de »',am0:'Todos, en orden',am1:'Aleatorio',hint_add:'En modo aleatorio: cuántos elementos se muestran cada vez, sorteados entre los marcados « además de ».',rr:'en orden',rnd:'{n} al azar entre',load_err:'No se pudo cargar la configuración'}
};
const WIDGETS=[0,1,2,3,5,11,4,7,8,9,10],DEFD=[60,10,15,10,60,15,8,1,15,30,15,15];
const AMBC={1:['lv_col'],2:['lv_col'],3:['lv_col'],4:['lv_col'],5:['lv_col'],7:['lv_col1','lv_col2'],8:['lv_oil','lv_wax']};
function ambKeys(n){return String(n)==='8'?['deco_lava_oil','deco_lava_wax']:['deco_amb_ca_'+n,'deco_amb_cb_'+n];}
const GK={deco_liqobj:'1',deco_lava_oil:'',deco_lava_wax:'',deco_bg:'0',deco_qtheme:'',deco_amb:'0',deco_trigger:'0',clock_interval:'10',clock_interval_min:'5',deco_main_order:'0',deco_add_mode:'0',deco_add_count:'1'};
for(let n=1;n<8;n++){GK['deco_amb_ca_'+n]='';GK['deco_amb_cb_'+n]='';}
for(let n=1;n<8;n++){GK['deco_amb_ca_'+n]='';GK['deco_amb_cb_'+n]='';}
let currentLang='fr',D=null,V={},QT=[],QTM={};
function showPageLoadingOverlay(){var el=document.getElementById('pageLoadingOverlay');if(el)el.style.display='flex';}
function hidePageLoadingOverlay(){var el=document.getElementById('pageLoadingOverlay');if(el)el.style.display='none';}
function tr(k){return (PAGE_I18N[currentLang]&&PAGE_I18N[currentLang][k])||(window.CFG_I18N&&CFG_I18N[currentLang]&&CFG_I18N[currentLang][k])||PAGE_I18N.fr[k]||(window.CFG_I18N&&CFG_I18N.fr&&CFG_I18N.fr[k])||k;}
function stripAccents(s){return s.normalize('NFD').replace(new RegExp('['+String.fromCharCode(768)+'-'+String.fromCharCode(879)+']','g'),'').replace(/[^ -~]/g,'?');}
function msgLocal(t,ok){const el=document.getElementById('msg');el.textContent=t;el.className='msg '+(ok?'ok':'err');el.style.display='block';clearTimeout(window._mt);window._mt=setTimeout(()=>{el.style.display='none';},4000);}
function msg(t,ok){msgLocal(t,ok);fetch('/dmd-pause',{method:'POST',body:new URLSearchParams({msg:stripAccents(t),color:ok?'1':'2'}),headers:{'Content-Type':'application/x-www-form-urlencoded'}}).catch(()=>{});}
function fillSel(id,pre,n){const s=document.getElementById(id);s.innerHTML='';for(let k=0;k<n;k++){const o=document.createElement('option');o.value=k;o.textContent=tr(pre+k);s.appendChild(o);}s.value=V[id]||'0';s.onchange=function(){V[id]=s.value;glob();sum();};}
function bindNum(id){const e=document.getElementById(id);e.value=V[id]||GK[id];e.oninput=function(){V[id]=e.value;sum();};}
function glob(){
  document.getElementById('deco_add_count').style.display=(V.deco_add_mode==='1')?'':'none';
  const wo=(V.deco_bg==='1');document.getElementById('rowT').style.display=wo?'none':'';
  document.getElementById('rowG').style.display=(wo||V.deco_trigger==='1')?'none':'';
  document.getElementById('rowM').style.display=(!wo&&V.deco_trigger==='1')?'':'none';
}
const AMBD={1:['#ff40a0'],2:['#00c828'],3:['#ffffff'],4:['#00be3c'],5:['#0078ff'],7:['#f5f5f5','#3c3c46'],8:['#081450','#ff6e00']};
function hx(h,s,l){h=((h%360)+360)%360;s/=100;l/=100;const k=function(n){return(n+h/30)%12;},a=s*Math.min(l,1-l),f=function(n){const v=l-a*Math.max(-1,Math.min(k(n)-3,9-k(n),1));return('0'+Math.round(255*v).toString(16)).slice(-2);};return'#'+f(0)+f(8)+f(4);}
function liqObjRow(cd){const l=document.createElement('label');l.className='cl';const c=document.createElement('input');c.type='checkbox';c.checked=(V.deco_liqobj!=='0');c.onchange=function(){V.deco_liqobj=c.checked?'1':'0';};l.appendChild(document.createTextNode(tr('lq_obj')+' '));l.appendChild(c);cd.appendChild(l);}
function colRow(cd){
  cd.innerHTML='';const st=V.deco_amb||'0',spec=AMBC[st];if(!spec){if(st==='0'){cd.style.display='flex';liqObjRow(cd);}else cd.style.display='none';return;}
  cd.style.display='flex';const ks=ambKeys(st),df=AMBD[st]||['#ff6e00','#3c3c46'],cis=[],n=spec.length;
  spec.forEach(function(lbl,i){const key=ks[i];const l=document.createElement('span');l.className='cl';l.appendChild(document.createTextNode(tr(lbl)));
    const ci=document.createElement('input');ci.type='color';ci.value=V[key]||df[i]||df[0];ci.oninput=function(){V[key]=ci.value;};l.appendChild(ci);cd.appendChild(l);cis.push(ci);});
  const bA=document.createElement('button');bA.type='button';bA.className='wb';bA.textContent='AUTO';
  bA.onclick=function(){const h=Math.random()*360;let c;if(n===1)c=[hx(h,88,52)];else if(st==='8')c=[hx(h,80,Math.random()*8+16),hx(h+120+Math.random()*80,92,56)];else{const dk=Math.random()<.5;c=[hx(h,85,dk?85:28),hx(h+120+Math.random()*80,90,dk?28:82)];}
    spec.forEach(function(lbl,i){V[ks[i]]=c[i];cis[i].value=c[i];});};
  const bR=document.createElement('button');bR.type='button';bR.className='wb';bR.textContent='RAZ';
  bR.onclick=function(){spec.forEach(function(lbl,i){V[ks[i]]='';cis[i].value=df[i]||df[0];});};
  cd.appendChild(bA);cd.appendChild(bR);if(st==='5')liqObjRow(cd);
}function fitCols(){
  const cd=document.querySelector('.wcol'),num=document.getElementById('deco_dur_4'),sel=document.getElementById('deco_amb');
  if(!cd||!num||!sel||cd.style.display==='none')return;
  const W=sel.getBoundingClientRect().right-num.getBoundingClientRect().left;cd.style.width=(W>200?W:200)+'px';
}
window.addEventListener('resize',fitCols);
function wBtn(tag,txt,href){const e=document.createElement(tag);e.className='wb';e.textContent=txt;if(tag==='a'){e.href=href;e.onclick=showPageLoadingOverlay;}else e.type='button';return e;}
function buildRows(){
  fillSel('deco_bg','bg',2);fillSel('deco_trigger','tg',2);fillSel('deco_main_order','mo',2);fillSel('deco_add_mode','am',2);
  bindNum('clock_interval');bindNum('clock_interval_min');bindNum('deco_add_count');
  glob();
  const box=document.getElementById('wbox');box.innerHTML='';
  WIDGETS.forEach(function(id){
    const r=document.createElement('div');r.className='row wrow';
    const l=document.createElement('label');l.textContent=tr('w'+id);r.appendChild(l);
    const s=document.createElement('select');s.id='deco_mode_'+id;s.className='wsel';
    [0,1,2].forEach(function(k){const o=document.createElement('option');o.value=k;o.textContent=tr('m'+k);s.appendChild(o);});
    s.value=V['deco_mode_'+id]||'0';s.onchange=function(){V[s.id]=s.value;sum();};r.appendChild(s);
    const n=document.createElement('input');n.type='number';n.id='deco_dur_'+id;n.className='wnum';n.min=1;n.max=(id===7?10:120);n.title=tr(id===7?'qdur':'dur');
    n.value=V['deco_dur_'+id]||DEFD[id];n.oninput=function(){V[n.id]=n.value;sum();};r.appendChild(n);
    const ac=document.createElement('div');ac.className='wact';r.appendChild(ac);
    let cd=null;
    if(id===0)ac.appendChild(wBtn('a',tr('choose_clock'),'/config/clock'));
    else{const p=wBtn('button',tr('prev'));p.onclick=function(){if((id===2||id===5)&&!placeOk()){placeAsk();return;}const ak=ambKeys(V.deco_amb||'0');fetch('/clock-preview',{method:'POST',body:'theme=w'+id+':'+(V.deco_amb||'0')+':'+(V['deco_dur_'+id]||DEFD[id])+':'+(V.deco_qtheme||'')+':'+(V[ak[0]]||'-')+':'+(V[ak[1]]||'-')+'@'+PLL()+(id===4?'~-1,'+(V.deco_liqobj==='0'?'0':'1'):''),headers:{'Content-Type':'application/x-www-form-urlencoded'}}).catch(function(){});};ac.appendChild(p);}
    if(id===3)ac.appendChild(wBtn('a',tr('ev_btn'),'/config/events'));
    if(id===2||id===5)ac.appendChild(wBtn('a',tr('place_btn'),'/config/place'));
    if(id===11)ac.appendChild(wBtn('a',tr('sp_btn'),'/config/sports'));
    if(id===6){const q=wBtn('button',tr('stats_reset'));q.onclick=function(){if(confirm(tr('stats_confirm')))fetch('/stats-reset',{method:'POST'}).then(function(){msgLocal(tr('stats_done'),true);}).catch(function(){msgLocal(tr('save_err'),false);});};ac.appendChild(q);}
    if(id===7){r.classList.add('top');const grp=document.createElement('div');grp.style.cssText='display:inline-flex;flex-direction:column;align-items:stretch;gap:6px';const r1=document.createElement('div');r1.style.cssText='display:flex;gap:6px';const pv=ac.lastChild;if(pv)r1.appendChild(pv);r1.appendChild(wBtn('a',tr('quotes_btn'),'/config/quotes'));grp.appendChild(r1);
      const qb=document.createElement('details');qb.style.cssText='position:relative;width:100%';
      const qs=document.createElement('summary');qs.className='wb';qs.style.cssText='list-style:none;background:#222;font-weight:normal;width:100%;justify-content:space-between';
      const qd=document.createElement('div');qd.style.cssText='position:absolute;z-index:5;top:100%;left:0;margin-top:2px;min-width:100%;display:flex;flex-direction:column;gap:3px;max-height:220px;overflow:auto;background:#222;border:1px solid #555;border-radius:6px;padding:6px 10px;white-space:nowrap';
      const sel=(V.deco_qtheme||'').split(',').filter(Boolean);
      const qsum=function(){const k=qd.querySelectorAll('input:checked');qs.textContent=(k.length===0?tr('q_all'):(k.length===1?k[0].dataset.n:tr('q_n').replace('{n}',k.length)))+'  \u25BE';};
      QT.forEach(function(nm){const lb=document.createElement('label');lb.style.cssText='flex:0 0 auto;display:flex;align-items:center;gap:5px;font-size:11px;line-height:14px;color:#eee;margin:0;padding:0';
        const cb=document.createElement('input');cb.type='checkbox';cb.dataset.n=nm;cb.checked=sel.indexOf(nm)>=0;cb.style.cssText='flex:0 0 12px;width:12px;height:12px;min-width:0;margin:0;padding:0';
        cb.onchange=function(){V.deco_qtheme=Array.from(qd.querySelectorAll('input:checked')).map(function(e){return e.dataset.n;}).join(',');qsum();};
        const qi=QTM[nm]||{};lb.appendChild(cb);lb.appendChild(document.createTextNode(nm+(qi.l?' ('+qi.l+' '+tr('q_ent')+')':'')+(qi.a?' \u00B7 '+tr('q_by')+' '+qi.a:'')));qd.appendChild(lb);});
      qb.appendChild(qs);qb.appendChild(qd);qsum();grp.appendChild(qb);ac.appendChild(grp);}
    if(id===4){const a=document.createElement('select');a.id='deco_amb';a.className='wsel';for(let k=0;k<9;k++){const o=document.createElement('option');o.value=k;o.textContent=tr('amb'+k);a.appendChild(o);}a.value=V.deco_amb||'0';const acol=document.createElement('div');acol.className='acol';acol.appendChild(a);
      cd=document.createElement('div');cd.className='wcol';acol.appendChild(cd);ac.appendChild(acol);r.classList.add('top');ac.style.alignItems='flex-start';a.onchange=function(){V.deco_amb=a.value;colRow(cd);fitCols();};}
    if(cd)colRow(cd);
    const h=document.createElement('div');h.className='hint';h.textContent=tr('w'+id+'d');r.appendChild(h);
    box.appendChild(r);
    if(id===4)fitCols();
    if(id===5||id===4){const g=document.createElement('div');g.className='wgap';box.appendChild(g);}
  });
}function defDur(){WIDGETS.forEach(function(id){V['deco_dur_'+id]=String(DEFD[id]);const e=document.getElementById('deco_dur_'+id);if(e)e.value=DEFD[id];});sum();msgLocal(tr('defdur_done'),true);}
function sum(){
  const main=[],add=[];
  WIDGETS.forEach(function(id){const m=V['deco_mode_'+id],d=V['deco_dur_'+id]||DEFD[id];const e=tr('w'+id)+' ('+d+(id===7?' '+tr('qn'):tr('sec'))+')';if(m==='1')main.push(e);else if(m==='2')add.push(e);});
  const act=main.length||add.length;
  document.getElementById('cyc').textContent=!act?tr('inactive'):(V.deco_bg==='1'?tr('cont'):V.deco_trigger==='1'?tr('every_min').replace('{n}',V.clock_interval_min||'?'):tr('every_gifs').replace('{n}',V.clock_interval||'?'));
  document.getElementById('seq1').textContent=main.length?main.join(' / ')+(V.deco_main_order==='1'?' ('+tr('rr')+')':''):'-';
  document.getElementById('seq2').textContent=add.length?((V.deco_add_mode==='1'?tr('rnd').replace('{n}',Math.min(Number(V.deco_add_count)||1,add.length))+' ':'')+add.join(' + ')):'-';
}
function render(){
  document.documentElement.lang=currentLang;document.title=tr('title');
  document.querySelectorAll('[data-i18n]').forEach(function(el){el.innerHTML=tr(el.dataset.i18n);});
  document.getElementById('langSelect').value=currentLang;
  buildRows();sum();document.getElementById('defDurBt').onclick=defDur;
}
function applyLang(backend){
  const s=localStorage.getItem('dmd_lang');
  if(s&&PAGE_I18N[s])currentLang=s;else if(backend&&PAGE_I18N[backend])currentLang=backend;else{const n=(navigator.language||'').substring(0,2);currentLang=PAGE_I18N[n]?n:'fr';}
  render();
}
function setLang(c){localStorage.setItem('dmd_lang',c);applyLang();fetch('/save-language',{method:'POST',body:'language='+c,headers:{'Content-Type':'application/x-www-form-urlencoded'}}).catch(function(){});}
var _wLoaded=false,Vbase={};
function loadDraftW(){const d=wdGet();return Object.keys(d).length?d:null;}
var Vseen={};
function syncFromDraftW(){const dr=wdGet();Object.keys(V).forEach(function(k){if(V[k]===Vseen[k]){const n=dr[k]!==undefined?dr[k]:Vbase[k];if(V[k]!==n)V[k]=Vseen[k]=n;}});}
function saveDraftW(){if(!_wLoaded)return;const o={},del=[];Object.keys(V).forEach(function(k){if(V[k]===Vseen[k])return;if(V[k]!==Vbase[k])o[k]=V[k];else del.push(k);Vseen[k]=V[k];});wdPatch(o,del);}
['change','input','click'].forEach(function(ev){document.addEventListener(ev,function(){setTimeout(saveDraftW,0);});});
window.addEventListener('storage',function(e){if(e.key==='dmd_draft_widgets'&&_wLoaded){syncFromDraftW();render();}});
function placeOk(){const d=D||{};const la=Number(V.deco_lat!==undefined?V.deco_lat:d.deco_lat)||0,lo=Number(V.deco_lon!==undefined?V.deco_lon:d.deco_lon)||0;return !(la===0&&lo===0);}
function PLL(){const d=D||{};return (V.deco_lat!==undefined?V.deco_lat:d.deco_lat||0)+','+(V.deco_lon!==undefined?V.deco_lon:d.deco_lon||0);}
function placeAsk(){if(confirm(tr('need_place'))){showPageLoadingOverlay();location.href='/config/place';}}
function saveDeco(){
  if(V.deco_bg==='1'&&!WIDGETS.some(function(id){return (V['deco_mode_'+id]||'0')!=='0';})){msgLocal(tr('need_widget'),false);alert(tr('need_widget'));return;}
  syncFromDraftW();
  msg(tr('saving'),true);
  const p=new URLSearchParams();
  WIDGETS.forEach(function(id){p.set('deco_mode_'+id,V['deco_mode_'+id]||'0');p.set('deco_dur_'+id,V['deco_dur_'+id]||'8');});
  Object.keys(GK).forEach(function(k){p.set(k,V[k]||GK[k]);});
  if(!(Number(p.get('clock_interval'))>=1))p.set('clock_interval','10');
  if(!(Number(p.get('clock_interval_min'))>=1))p.set('clock_interval_min','5');
  fetch('/save',{method:'POST',body:wdBodyAll(p),headers:{'Content-Type':'application/x-www-form-urlencoded'}}).then(r=>r.text()).then(x=>{const ok=x.includes('OK');msg(ok?tr('saving'):x,ok);if(ok){wdClearAll();Vbase=Object.assign({},V);Vseen=Object.assign({},V);}if(ok&&x.includes('RESTORED')){msg(tr('rb_restart'),true);setTimeout(function(){fetch('/reboot').catch(function(){});},900);}else if(ok&&x.includes('NOPLAYLIST')){msgLocal(tr('no_pl'),false);}}).catch(()=>msgLocal(tr('save_err'),false));
}
function resumeDmd(){fetch('/dmd-resume',{method:'POST'}).then(()=>msgLocal(tr('resumed'),true)).catch(()=>msgLocal(tr('save_err'),false));}
function loadQT(){fetch('/quotes-list?lang='+currentLang).then(r=>r.json()).then(function(L){QT=L.map(function(x){return x.n;});QTM={};L.forEach(function(x){QTM[x.n]=x;});buildRows();}).catch(function(){});}
function fetchTimeout(u,o,ms){const c=new AbortController();const t=setTimeout(()=>c.abort(),ms);return fetch(u,Object.assign({},o,{signal:c.signal})).finally(()=>clearTimeout(t));}
function loadConfig(){return fetchTimeout('/load',{},45000).catch(()=>fetchTimeout('/load',{},45000)).then(r=>r.json()).then(d=>{D=d;
  WIDGETS.forEach(function(id){V['deco_mode_'+id]=d['deco_mode_'+id]||'0';V['deco_dur_'+id]=d['deco_dur_'+id]||'8';});
  Object.keys(GK).forEach(function(k){let v=d[k];if(v===undefined||v==='')v=GK[k];if((k==='clock_interval'||k==='clock_interval_min')&&!(Number(v)>=1))v=GK[k];V[k]=v;});
  Vbase=Object.assign({},V);const dr=loadDraftW();let drw=false;if(dr){Object.keys(dr).forEach(function(k){if(dr[k]!==undefined&&dr[k]!==null&&dr[k]!==''){if(/^(deco_|clock_interval)/.test(k)&&V[k]!==dr[k])drw=true;V[k]=dr[k];}});}
  Vseen=Object.assign({},V);_wLoaded=true;render();loadQT();if(drw)msgLocal(tr('draft_restored'),true);}).catch(()=>msgLocal(tr('load_err'),false));}
fetchTimeout('/lang',{},45000).then(r=>r.json()).then(d=>{applyLang(d.language);return loadConfig();}).catch(()=>{applyLang();return loadConfig();}).finally(hidePageLoadingOverlay);
</script>
<script src="/native.js"></script>
</body>
</html>
)rawliteral";

static const char WEB_CONFIG_PLACE_HTML[] PROGMEM = R"rawliteral(
<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>RecalBox DMD - Lieu</title>
<link rel="stylesheet" href="/cfg.css?h=@@CFGCSS@@">
<link rel="icon" href="data:,">
<script src="/cfg.js?h=@@CFGJS@@" onerror="try{if(!sessionStorage.cfgR){sessionStorage.cfgR=1;location.reload();}}catch(e){}"></script>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Segoe UI',Tahoma,sans-serif;background:#1a1a2e;color:#eee;padding:16px;max-width:700px;margin:auto}
.btn-row{display:flex;gap:10px;justify-content:center;margin:18px 0;flex-wrap:wrap}
.btn{padding:12px 20px;border:none;border-radius:6px;font-size:13px;font-weight:bold;cursor:pointer}
.btn-resume{background:#2d6a4f;color:#fff}
body{position:relative}
#pageLoadingOverlay{position:fixed;inset:0;background:#1a1a2e;color:#eee;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:16px;font-weight:600;z-index:99999;text-align:center;padding:20px;gap:14px}
#pageLoadingOverlay .pgspin{width:34px;height:34px;border:4px solid #333;border-top-color:#8ab4f8;border-radius:50%;animation:pgspin .8s linear infinite}
@keyframes pgspin{to{transform:rotate(360deg)}}
</style>
</head>
<body>
<div id="pageLoadingOverlay"><div class="pgspin"></div><div data-i18n="loading">Chargement en cours...</div></div>
<select id="langSelect" onchange="setLang(this.value)"><option value="fr">FR</option><option value="en">EN</option><option value="es">ES</option></select>
<div class="topnav">
<a href="/" onclick="showPageLoadingOverlay()" data-i18n="nav_home">&#x1F3E0; Accueil</a>
<a href="/config/settings" onclick="showPageLoadingOverlay()" data-i18n="nav_settings">&#x2699; R&eacute;glages</a>
<a href="/config/basic" onclick="showPageLoadingOverlay()" data-i18n="nav_basic">&#x1F4A1; Affichage</a>
<a href="/config/playlist" onclick="showPageLoadingOverlay()" data-i18n="nav_playlist">&#x1F4BF; Playlist</a>
<a href="/config/network" onclick="showPageLoadingOverlay()" data-i18n="nav_network">&#x1F4F6; Wi-Fi</a>
<a href="/config/widgets" onclick="showPageLoadingOverlay()" data-i18n="nav_deco">&#x2728; Widgets &amp; Horloge</a>
<a href="/config/media" onclick="showPageLoadingOverlay()" data-i18n="nav_media">&#x1F4BF; M&eacute;dias</a>
<a href="/config/button" onclick="showPageLoadingOverlay()" data-i18n="nav_button">&#x1F518; Bouton</a>
</div>
<h1 data-i18n="h1">Lieu</h1>
<div class="section">
<p style="font-size:14px;line-height:1.5" data-i18n="intro"></p>
<div class="row"><input id="q" type="text" style="min-width:160px" onkeydown="if(event.key==='Enter'){event.preventDefault();doSearch();}"><button type="button" class="btn btn-del" style="margin-left:6px;padding:8px 12px" onclick="doSearch()" data-i18n="search">Rechercher</button></div>
<div id="res"></div>
</div>
<div class="section">
<div class="row"><label for="deco_place" data-i18n="lbl_place">Nom</label><input id="deco_place" type="text" maxlength="24"></div>
<div class="row"><label for="deco_lat" data-i18n="lbl_lat">Latitude</label><input id="deco_lat" type="number" step="0.0001" min="-90" max="90"></div>
<div class="row"><label for="deco_lon" data-i18n="lbl_lon">Longitude</label><input id="deco_lon" type="number" step="0.0001" min="-180" max="180"></div>
<div class="row"><label for="clock_tz" data-i18n="lbl_tz">Fuseau horaire</label><select id="clock_tz"></select><div class="hint" data-i18n="hint_tz"></div></div>
</div>
<div class="btn-row">
<button type="button" class="btn btn-save" onclick="savePlace()" data-i18n="save">Enregistrer</button>
<a class="btn btn-del" href="/config/widgets" onclick="showPageLoadingOverlay()" style="text-decoration:none" data-i18n="back">Retour</a>
<button type="button" class="btn btn-resume" onclick="resumeDmd()" data-i18n="resume">Reprendre DMD</button>
</div>
<div id="msg" class="msg"></div>
<script>
const PAGE_I18N={
fr:{title:'RecalBox DMD - Lieu',h1:'Lieu',intro:'Position utilisée par l\'éphéméride (lever et coucher du soleil, lune). Cherchez une ville ou un code postal : la recherche est faite par votre navigateur (Internet requis) ; le DMD ne garde que le nom, la latitude et la longitude.',q_ph:'Ville ou code postal',search:'Rechercher',none:'Aucun résultat',offline:'Recherche impossible (Internet ?)',lbl_place:'Nom affiché',lbl_lat:'Latitude',lbl_lon:'Longitude',lbl_tz:'Fuseau horaire',hint_tz:'Utilisé aussi par l\'horloge et la date.',tz_unknown:'Fuseau non reconnu : vérifiez la liste.',back:'Retour aux widgets',load_err:'Impossible de charger la config'},
en:{title:'RecalBox DMD - Place',h1:'Place',intro:'Position used by the ephemeris (sunrise, sunset, moon). Search a city or postal code: the search is made by your browser (Internet required); the DMD only keeps the name, latitude and longitude.',q_ph:'City or postal code',search:'Search',none:'No result',offline:'Search impossible (Internet?)',lbl_place:'Displayed name',lbl_lat:'Latitude',lbl_lon:'Longitude',lbl_tz:'Time zone',hint_tz:'Also used by the clock and the date.',tz_unknown:'Time zone not recognized: check the list.',back:'Back to widgets',load_err:'Unable to load config'},
es:{title:'RecalBox DMD - Lugar',h1:'Lugar',intro:'Posición usada por las efemérides (amanecer, atardecer, luna). Busque una ciudad o un código postal: la búsqueda la hace su navegador (requiere Internet); el DMD solo guarda el nombre, la latitud y la longitud.',q_ph:'Ciudad o código postal',search:'Buscar',none:'Sin resultados',offline:'Búsqueda imposible (¿Internet?)',lbl_place:'Nombre mostrado',lbl_lat:'Latitud',lbl_lon:'Longitud',lbl_tz:'Zona horaria',hint_tz:'También la usan el reloj y la fecha.',tz_unknown:'Zona horaria no reconocida: compruebe la lista.',back:'Volver a los widgets',load_err:'No se pudo cargar la configuración'}
};
const TZS=[['CET-1CEST,M3.5.0,M10.5.0/3', 'France / Espagne / Allemagne / Italie', 'France / Spain / Germany / Italy', 'Francia / España / Alemania / Italia'], ['GMT0BST,M3.5.0/1,M10.5.0', 'Angleterre (UK) / Portugal', 'England (UK) / Portugal', 'Inglaterra (UK) / Portugal'], ['EET-2EEST,M3.5.0/3,M10.5.0/4', 'Grèce / Roumanie / Finlande', 'Greece / Romania / Finland', 'Grecia / Rumanía / Finlandia'], ['EST5EDT,M3.2.0,M11.1.0', 'USA - Est (New York)', 'USA - East (New York)', 'EE.UU. - Este (Nueva York)'], ['CST6CDT,M3.2.0,M11.1.0', 'USA - Centre (Chicago)', 'USA - Central (Chicago)', 'EE.UU. - Centro (Chicago)'], ['MST7MDT,M3.2.0,M11.1.0', 'USA - Montagnes (Denver)', 'USA - Mountain (Denver)', 'EE.UU. - Montañas (Denver)'], ['PST8PDT,M3.2.0,M11.1.0', 'USA - Pacifique (Los Angeles)', 'USA - Pacific (Los Angeles)', 'EE.UU. - Pacífico (Los Ángeles)'], ['UTC5', 'UTC-5', 'UTC-5', 'UTC-5'], ['UTC4', 'UTC-4', 'UTC-4', 'UTC-4'], ['UTC3', 'UTC-3', 'UTC-3', 'UTC-3'], ['UTC2', 'UTC-2', 'UTC-2', 'UTC-2'], ['UTC1', 'UTC-1', 'UTC-1', 'UTC-1'], ['UTC0', 'UTC+0', 'UTC+0', 'UTC+0'], ['UTC-1', 'UTC+1', 'UTC+1', 'UTC+1'], ['UTC-2', 'UTC+2', 'UTC+2', 'UTC+2'], ['UTC-3', 'UTC+3', 'UTC+3', 'UTC+3'], ['UTC-4', 'UTC+4', 'UTC+4', 'UTC+4'], ['UTC-5', 'UTC+5', 'UTC+5', 'UTC+5']];
const TZMAP={'Europe/Paris':0,'Europe/Berlin':0,'Europe/Madrid':0,'Europe/Rome':0,'Europe/Brussels':0,'Europe/Amsterdam':0,'Europe/Zurich':0,'Europe/Vienna':0,'Europe/Luxembourg':0,'Europe/Monaco':0,'Europe/Prague':0,'Europe/Warsaw':0,'Europe/Stockholm':0,'Europe/Oslo':0,'Europe/Copenhagen':0,'Europe/London':1,'Europe/Lisbon':1,'Europe/Dublin':1,'Europe/Athens':2,'Europe/Bucharest':2,'Europe/Helsinki':2,'America/New_York':3,'America/Toronto':3,'America/Chicago':4,'America/Denver':5,'America/Los_Angeles':6};
let currentLang='fr';
function showPageLoadingOverlay(){var el=document.getElementById('pageLoadingOverlay');if(el)el.style.display='flex';}
function hidePageLoadingOverlay(){var el=document.getElementById('pageLoadingOverlay');if(el)el.style.display='none';}
function tr(k){return (PAGE_I18N[currentLang]&&PAGE_I18N[currentLang][k])||(window.CFG_I18N&&CFG_I18N[currentLang]&&CFG_I18N[currentLang][k])||PAGE_I18N.fr[k]||(window.CFG_I18N&&CFG_I18N.fr&&CFG_I18N.fr[k])||k;}
function $(i){return document.getElementById(i);}
function stripAccents(s){return s.normalize('NFD').replace(new RegExp('['+String.fromCharCode(768)+'-'+String.fromCharCode(879)+']','g'),'').replace(/[^ -~]/g,'?');}
function msgLocal(t,ok){const el=$('msg');el.textContent=t;el.className='msg '+(ok?'ok':'err');el.style.display='block';clearTimeout(window._mt);window._mt=setTimeout(()=>{el.style.display='none';},4000);}
function msg(t,ok){msgLocal(t,ok);fetch('/dmd-pause',{method:'POST',body:new URLSearchParams({msg:stripAccents(t),color:ok?'1':'2'}),headers:{'Content-Type':'application/x-www-form-urlencoded'}}).catch(()=>{});}
function buildTz(){const s=$('clock_tz'),prev=s.value;s.innerHTML='';const li={fr:1,en:2,es:3}[currentLang]||1;TZS.forEach(function(z){const o=document.createElement('option');o.value=z[0];o.textContent=z[li];s.appendChild(o);});if(prev)s.value=prev;}
function render(){
  document.documentElement.lang=currentLang;document.title=tr('title');
  document.querySelectorAll('[data-i18n]').forEach(function(el){el.innerHTML=tr(el.dataset.i18n);});
  $('langSelect').value=currentLang;$('q').placeholder=tr('q_ph');buildTz();
}
function applyLang(backend){
  const s=localStorage.getItem('dmd_lang');
  if(s&&PAGE_I18N[s])currentLang=s;else if(backend&&PAGE_I18N[backend])currentLang=backend;else{const n=(navigator.language||'').substring(0,2);currentLang=PAGE_I18N[n]?n:'fr';}
  render();
}
function setLang(c){localStorage.setItem('dmd_lang',c);applyLang();fetch('/save-language',{method:'POST',body:'language='+c,headers:{'Content-Type':'application/x-www-form-urlencoded'}}).catch(function(){});}
function pick(r){
  $('deco_place').value=stripAccents(r.name).toUpperCase().substring(0,24);
  $('deco_lat').value=Number(r.latitude).toFixed(4);$('deco_lon').value=Number(r.longitude).toFixed(4);
  const k=TZMAP[r.timezone];
  if(k!==undefined)$('clock_tz').value=TZS[k][0];else msgLocal(tr('tz_unknown'),false);
  $('res').innerHTML='';placeDraft();
}
var PK=['deco_place','deco_lat','deco_lon','clock_tz'];
function placeDraft(){const o={};PK.forEach(function(k){o[k]=$(k).value;});wdPatch(o);}   /* v352 : brouillon partage */
['input','change'].forEach(function(ev){document.addEventListener(ev,function(e){if(e.target&&PK.indexOf(e.target.id)>=0)placeDraft();});});
function doSearch(){
  const q=$('q').value.trim();if(!q)return;const res=$('res');res.innerHTML='';
  fetch('https://geocoding-api.open-meteo.com/v1/search?name='+encodeURIComponent(q)+'&count=8&language='+currentLang+'&format=json').then(r=>r.json()).then(function(d){
    const L=d.results||[];if(!L.length){res.textContent=tr('none');return;}
    L.forEach(function(r){const b=document.createElement('button');b.type='button';b.className='btn btn-del';b.style.cssText='display:block;width:100%;text-align:left;margin:4px 0;padding:8px 10px;font-weight:normal';
      b.textContent=r.name+(r.admin1?', '+r.admin1:'')+' ('+(r.country_code||'')+')'+((r.postcodes&&r.postcodes.length)?' '+r.postcodes[0]:'');b.onclick=function(){pick(r);};res.appendChild(b);});
  }).catch(function(){res.textContent=tr('offline');});
}
function savePlace(){
  msg(tr('saving'),true);
  const p=new URLSearchParams({deco_place:$('deco_place').value,deco_lat:$('deco_lat').value,deco_lon:$('deco_lon').value,clock_tz:$('clock_tz').value});
  fetch('/save',{method:'POST',body:wdBodyAll(p),headers:{'Content-Type':'application/x-www-form-urlencoded'}}).then(r=>r.text()).then(x=>{const ok=x.includes('OK');msg(ok?tr('saving'):x,ok);if(ok)wdClearAll();}).catch(()=>msgLocal(tr('save_err'),false));
}
function resumeDmd(){fetch('/dmd-resume',{method:'POST'}).then(()=>msgLocal(tr('resumed'),true)).catch(()=>msgLocal(tr('save_err'),false));}
function fetchTimeout(u,o,ms){const c=new AbortController();const t=setTimeout(()=>c.abort(),ms);return fetch(u,Object.assign({},o,{signal:c.signal})).finally(()=>clearTimeout(t));}
function loadConfig(){return fetchTimeout('/load',{},45000).catch(()=>fetchTimeout('/load',{},45000)).then(r=>r.json()).then(d=>{
  $('deco_place').value=d.deco_place||'';$('deco_lat').value=d.deco_lat||'';$('deco_lon').value=d.deco_lon||'';
  if(d.clock_tz)$('clock_tz').value=d.clock_tz;
  const dr=wdGet();PK.forEach(function(k){if(dr[k]!==undefined&&dr[k]!=='')$(k).value=dr[k];});   /* v352 : saisies non enregistrees restaurees */
}).catch(()=>msgLocal(tr('load_err'),false));}
fetchTimeout('/lang',{},45000).then(r=>r.json()).then(d=>{applyLang(d.language);return loadConfig();}).catch(()=>{applyLang();return loadConfig();}).finally(hidePageLoadingOverlay);
</script>
<script src="/native.js"></script>
</body>
</html>
)rawliteral";

static const char WEB_CONFIG_DIAG_HTML[] PROGMEM = R"rawliteral(
<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>RecalBox DMD - Diagnostic</title>
<link rel="stylesheet" href="/cfg.css?h=@@CFGCSS@@">
<link rel="icon" href="data:,">
<script src="/cfg.js?h=@@CFGJS@@" onerror="try{if(!sessionStorage.cfgR){sessionStorage.cfgR=1;location.reload();}}catch(e){}"></script>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Segoe UI',Tahoma,sans-serif;background:#1a1a2e;color:#eee;padding:16px;max-width:700px;margin:auto;position:relative}
.btn-row{display:flex;gap:10px;justify-content:center;margin:18px 0;flex-wrap:wrap}
.btn{padding:12px 20px;border:none;border-radius:6px;font-size:13px;font-weight:bold;cursor:pointer}
.btn-resume{background:#2d6a4f;color:#fff}
.badge{display:inline-block;padding:4px 10px;border-radius:12px;font-size:12px;font-weight:bold;margin:6px 0 10px}
.b-on{background:#14532d;color:#86efac}.b-off{background:#44403c;color:#d6d3d1}
.grid{display:grid;grid-template-columns:repeat(2,1fr);gap:8px 14px}
.kv{background:#16213e;border-radius:8px;padding:8px 10px}
.kv .k{font-size:11px;color:#9ca3af}.kv .v{font-size:17px;font-weight:600;margin-top:2px;word-break:break-all}
.kv .v small{font-size:12px;font-weight:normal;color:#9ca3af}
.dg{color:#4ade80}.dw{color:#facc15}.db{color:#f87171}
canvas{width:100%;height:70px;background:#16213e;border-radius:8px;margin-top:6px}
h2{color:#8ab4f8;font-size:15px;margin:0 0 10px;border-left:3px solid #8ab4f8;padding-left:8px}
.hlp{font-size:13px;line-height:1.5;color:#d1d5db}.hlp p{margin:8px 0}
details summary{cursor:pointer;color:#8ab4f8;font-weight:600;font-size:14px}
#pageLoadingOverlay{position:fixed;inset:0;background:#1a1a2e;color:#eee;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:16px;font-weight:600;z-index:99999;text-align:center;padding:20px;gap:14px}
#pageLoadingOverlay .pgspin{width:34px;height:34px;border:4px solid #333;border-top-color:#8ab4f8;border-radius:50%;animation:pgspin .8s linear infinite}
@keyframes pgspin{to{transform:rotate(360deg)}}
</style>
</head>
<body>
<div id="pageLoadingOverlay"><div class="pgspin"></div><div data-i18n="loading">Chargement en cours...</div></div>
<select id="langSelect" onchange="setLang(this.value)"><option value="fr">FR</option><option value="en">EN</option><option value="es">ES</option></select>
<div class="topnav">
<a href="/" onclick="showPageLoadingOverlay()" data-i18n="nav_home">&#x1F3E0; Accueil</a>
<a href="/config/settings" onclick="showPageLoadingOverlay()" data-i18n="nav_settings">&#x2699; R&eacute;glages</a>
<a href="/config/network" onclick="showPageLoadingOverlay()" data-i18n="nav_network">&#x1F4F6; Wi-Fi</a>
<a href="/config/button" onclick="showPageLoadingOverlay()" data-i18n="nav_button">&#x1F518; Bouton</a>
</div>
<h1 data-i18n="h1">Diagnostic</h1>
<div class="section">
<p style="font-size:14px;line-height:1.5" data-i18n="intro"></p>
<span id="badge" class="badge b-off" data-i18n="st_off"></span>
</div>
<div class="section">
<h2 data-i18n="h_wifi">Wi-Fi</h2>
<div class="grid">
<div class="kv"><div class="k" data-i18n="k_rssi">Signal</div><div class="v" id="v_rssi">-</div></div>
<div class="kv"><div class="k" data-i18n="k_quality">Qualité</div><div class="v" id="v_q">-</div></div>
<div class="kv"><div class="k" data-i18n="k_ssid">Réseau</div><div class="v" id="v_ssid">-</div></div>
<div class="kv"><div class="k" data-i18n="k_ch">Canal</div><div class="v" id="v_ch">-</div></div>
<div class="kv"><div class="k" data-i18n="k_ap">Point d'accès</div><div class="v" id="v_ap" style="font-size:14px">-</div></div>
<div class="kv"><div class="k" data-i18n="k_ip">IP du DMD / passerelle</div><div class="v" id="v_ip" style="font-size:14px">-</div></div>
</div>
<canvas id="c_rssi" width="640" height="140"></canvas>
<div class="grid" style="margin-top:10px">
<div class="kv"><div class="k" data-i18n="k_disc">Reconnexions (depuis le démarrage)</div><div class="v" id="v_disc">-</div></div>
<div class="kv"><div class="k" data-i18n="k_lastdisc">Dernière déconnexion</div><div class="v" id="v_lastdisc" style="font-size:14px">-</div></div>
</div>
<div class="kv" style="margin-top:8px"><div class="k" data-i18n="k_hist">Historique Wi-Fi (le plus récent en haut)</div><ul id="ev" style="list-style:none;font-size:13px;line-height:1.6;margin-top:4px"></ul></div>
</div>
<div class="section">
<h2 data-i18n="h_rb">Liaison avec la Recalbox</h2>
<div class="grid">
<div class="kv"><div class="k" data-i18n="k_rbip">Recalbox testée</div><div class="v" id="v_rb">-</div></div>
<div class="kv"><div class="k" data-i18n="k_loss">Perte</div><div class="v" id="v_loss">-</div></div>
<div class="kv"><div class="k" data-i18n="k_lat">Latence min / moy / max</div><div class="v" id="v_lat">-</div></div>
<div class="kv"><div class="k" data-i18n="k_jit">Gigue</div><div class="v" id="v_jit">-</div></div>
<div class="kv"><div class="k" data-i18n="k_age">Dernier paquet reçu</div><div class="v" id="v_age">-</div></div>
<div class="kv"><div class="k" data-i18n="k_gaps">Coupures UDP (depuis le démarrage)</div><div class="v" id="v_gaps">-</div></div>
</div>
<canvas id="c_lat" width="640" height="140"></canvas>
</div>
<div class="section">
<h2 data-i18n="h_sys">Système</h2>
<div class="grid">
<div class="kv"><div class="k" data-i18n="k_heap">Mémoire libre (minimum)</div><div class="v" id="v_heap">-</div></div>
<div class="kv"><div class="k" data-i18n="k_up">Fonctionne depuis</div><div class="v" id="v_up">-</div></div>
</div>
</div>
<div class="section">
<h2 data-i18n="h_rep">Rapport</h2>
<p class="hlp" data-i18n="rep_intro"></p>
<div class="btn-row" style="margin:8px 0">
<button type="button" class="btn btn-del" onclick="makeReport()" data-i18n="rep_make">Générer</button>
<button type="button" class="btn btn-del" onclick="copyReport()" data-i18n="rep_copy">Copier</button>
<button type="button" class="btn btn-del" onclick="dlReport()" data-i18n="rep_dl">Télécharger</button>
</div>
<textarea id="rep" readonly rows="10" style="width:100%;display:none;background:#16213e;color:#eee;border:1px solid #2a3558;border-radius:6px;padding:8px;font-family:monospace;font-size:12px"></textarea>
</div>
<div class="section">
<details open><summary data-i18n="h_help">Comment lire ces valeurs</summary>
<div class="hlp" id="help"></div></details>
</div>
<div class="btn-row">
<button type="button" class="btn btn-save" id="btnToggle" onclick="toggleDiag()" data-i18n="stop">Arrêter</button>
<a class="btn btn-del" href="/" onclick="showPageLoadingOverlay()" style="text-decoration:none" data-i18n="back">Retour</a>
<button type="button" class="btn btn-resume" onclick="resumeDmd()" data-i18n="resume">Reprendre DMD</button>
</div>
<div id="msg" class="msg"></div>
<script>
const PAGE_I18N={
fr:{title:'RecalBox DMD - Diagnostic',h1:'Diagnostic Wi-Fi et Recalbox',nav_diag:'Diagnostic',intro:'Le DMD affiche ses mesures sur la dalle (signal, liaison avec la Recalbox) et les envoie ici, une mesure par seconde (fenêtre des 20 dernières). Le mode diagnostic s\'arrête dès que vous quittez la page, changez d\'onglet ou fermez le navigateur ; un appui sur le bouton BOOT du DMD l\'arrête aussi.',st_on:'Mode diagnostic actif sur le DMD',st_off:'Mode diagnostic arrêté (le DMD est en mode configuration)',h_wifi:'Wi-Fi',h_rb:'Liaison avec la Recalbox',h_sys:'Système',k_rssi:'Signal',k_quality:'Qualité',k_ssid:'Réseau',k_ch:'Canal',k_ap:'Point d\'accès',k_ip:'IP du DMD / passerelle',k_rbip:'Recalbox testée',k_loss:'Perte (20 derniers tests)',k_lat:'Latence min / moy / max',k_jit:'Gigue',k_age:'Dernier paquet reçu',k_gaps:'Coupures UDP (depuis le démarrage)',k_heap:'Mémoire libre (minimum)',k_up:'Fonctionne depuis',q_ex:'Excellent',q_good:'Bon',q_mid:'Moyen',q_weak:'Faible',q_vweak:'Très faible',q_none:'Pas de Wi-Fi',none:'aucune réponse',noip:'IP inconnue',ago:'il y a',stop:'Arrêter',start:'Démarrer',back:'Retour',resume:'Reprendre DMD',save_err:'Erreur de communication',lost:'perdu',h_help:'Comment lire ces valeurs',k_disc:'Reconnexions (depuis le démarrage)',k_lastdisc:'Dernière déconnexion',k_hist:'Historique Wi-Fi (le plus récent en haut)',never:'aucune',ev_c:'connecté au point d\'accès',ev_d:'déconnecté — ',ago2:'il y a',r1:'raison non précisée',r2:'authentification expirée',r3:'quitté par le point d\'accès',r4:'association expirée',r8:'déconnexion demandée ou perdue',r15:'échange de clés expiré (signal limite ou mot de passe)',r200:'balises perdues : le point d\'accès n\'est plus entendu',r201:'point d\'accès introuvable',r202:'authentification refusée',r203:'association refusée',r205:'connexion échouée',r_x:'code',h_rep:'Rapport',rep_intro:'Génère un rapport texte (mesures, historique, courbes) à joindre à un message d\'assistance.',rep_make:'Générer',rep_copy:'Copier',rep_dl:'Télécharger',rep_copied:'Rapport copié',
help:'<p><b>Signal (RSSI, en dBm)</b> : plus la valeur est proche de 0, meilleur est le signal. <span class="dg">≥ −55 excellent</span> · <span class="dg">−55 à −67 bon</span> · <span class="dw">−67 à −75 moyen (des pertes peuvent apparaître)</span> · <span class="db">−75 à −82 faible</span> · <span class="db">&lt; −82 très faible, déconnexions probables</span>. Si le signal est faible : rapprochez le DMD de la box ou d\'un répéteur, éloignez-le des métaux et des alimentations.</p><p><b>Canal</b> : en 2,4 GHz, les canaux 1, 6 et 11 ne se chevauchent pas. Un canal encombré (voisins, Bluetooth, micro-ondes) augmente les pertes ; changez le canal de la box si besoin. Le DMD n\'utilise que le 2,4 GHz.</p><p><b>Perte</b> : part des 20 derniers tests (un par seconde) restés sans réponse de la Recalbox. <span class="dg">0 % sain</span> · <span class="dw">1 à 10 % à surveiller</span> · <span class="db">&gt; 10 % liaison dégradée</span>.</p><p><b>Latence</b> (aller-retour DMD ↔ Recalbox) : <span class="dg">&lt; 80 ms bon (&lt; 20 ms : excellent, typique d\'une Recalbox en câble)</span> · <span class="dw">80 à 200 ms moyen</span> · <span class="db">&gt; 200 ms mauvais : logos et scores arrivent en retard</span>.</p><p><b>Gigue</b> : écart moyen de latence d\'un test au suivant. <span class="dg">&lt; 10 ms stable</span> · <span class="dw">10 à 40 ms irrégulier</span> · <span class="db">&gt; 40 ms saccades probables</span> (jeu, mode natif, Pinball).</p><p><b>Dernier paquet reçu</b> : pendant le diagnostic il doit rester sous 2 s ; s\'il augmente, la Recalbox ne répond plus. <b>Coupures UDP</b> : silences de plus de 15 s détectés depuis le démarrage du DMD ; 0 = stable, un chiffre qui monte régulièrement = Wi-Fi instable.</p><p><b>Que conclure ?</b> Signal bon mais pertes élevées : le problème vient de la Recalbox ou du réseau (box, répéteur, CPL), pas du Wi-Fi du DMD. Signal faible avec pertes : rapprochez le DMD ou changez de canal. Aucune réponse : Recalbox éteinte ou en veille, mauvaise IP (page Wi-Fi), ou scripts Recalbox non installés (Mode 9 du toolkit).</p><p><b>Reconnexions</b> : nombre de pertes de Wi-Fi depuis le démarrage (0 = stable). « Balises perdues » ou « point d\'accès introuvable » : signal trop faible ou perturbation radio (haut-parleurs, alimentations, voisins) ; « échange de clés expiré » : signal limite. L\'historique montre aussi les changements de point d\'accès : deux adresses qui alternent signifient que le DMD passe d\'une borne à l\'autre (réseau maillé ou répéteur) ; s\'il se raccroche à la plus éloignée, rapprochez-le de l\'autre.</p>'},
en:{title:'RecalBox DMD - Diagnostics',h1:'Wi-Fi and Recalbox diagnostics',nav_diag:'Diagnostics',intro:'The DMD shows its measurements on the panel (signal, link with the Recalbox) and sends them here, one measurement per second (window of the last 20). Diagnostic mode stops as soon as you leave the page, switch tab or close the browser; pressing the DMD BOOT button also stops it.',st_on:'Diagnostic mode active on the DMD',st_off:'Diagnostic mode stopped (the DMD is in configuration mode)',h_wifi:'Wi-Fi',h_rb:'Link with the Recalbox',h_sys:'System',k_rssi:'Signal',k_quality:'Quality',k_ssid:'Network',k_ch:'Channel',k_ap:'Access point',k_ip:'DMD IP / gateway',k_rbip:'Recalbox tested',k_loss:'Loss (last 20 tests)',k_lat:'Latency min / avg / max',k_jit:'Jitter',k_age:'Last packet received',k_gaps:'UDP gaps (since boot)',k_heap:'Free memory (minimum)',k_up:'Running for',q_ex:'Excellent',q_good:'Good',q_mid:'Fair',q_weak:'Weak',q_vweak:'Very weak',q_none:'No Wi-Fi',none:'no answer',noip:'unknown IP',ago:'',stop:'Stop',start:'Start',back:'Back',resume:'Resume DMD',save_err:'Communication error',lost:'lost',h_help:'How to read these values',k_disc:'Reconnections (since boot)',k_lastdisc:'Last disconnection',k_hist:'Wi-Fi history (most recent first)',never:'none',ev_c:'connected to the access point',ev_d:'disconnected — ',ago2:'',r1:'unspecified reason',r2:'authentication expired',r3:'left by the access point',r4:'association expired',r8:'disconnect requested or lost',r15:'key exchange timed out (marginal signal or password)',r200:'beacons lost: the access point is no longer heard',r201:'access point not found',r202:'authentication refused',r203:'association refused',r205:'connection failed',r_x:'code',h_rep:'Report',rep_intro:'Builds a text report (measurements, history, curves) to attach to a support message.',rep_make:'Generate',rep_copy:'Copy',rep_dl:'Download',rep_copied:'Report copied',
help:'<p><b>Signal (RSSI, in dBm)</b>: the closer to 0, the better. <span class="dg">≥ −55 excellent</span> · <span class="dg">−55 to −67 good</span> · <span class="dw">−67 to −75 fair (losses may appear)</span> · <span class="db">−75 to −82 weak</span> · <span class="db">&lt; −82 very weak, disconnections likely</span>. If weak: move the DMD closer to the router or a repeater, away from metal and power supplies.</p><p><b>Channel</b>: on 2.4 GHz, channels 1, 6 and 11 do not overlap. A crowded channel (neighbours, Bluetooth, microwave) increases losses; change the router channel if needed. The DMD only uses 2.4 GHz.</p><p><b>Loss</b>: share of the last 20 tests (one per second) with no answer from the Recalbox. <span class="dg">0 % healthy</span> · <span class="dw">1 to 10 % keep an eye on it</span> · <span class="db">&gt; 10 % degraded link</span>.</p><p><b>Latency</b> (round trip DMD ↔ Recalbox): <span class="dg">&lt; 80 ms good (&lt; 20 ms: excellent, typical of a wired Recalbox)</span> · <span class="dw">80 to 200 ms fair</span> · <span class="db">&gt; 200 ms poor: logos and scores arrive late</span>.</p><p><b>Jitter</b>: average latency difference from one test to the next. <span class="dg">&lt; 10 ms stable</span> · <span class="dw">10 to 40 ms irregular</span> · <span class="db">&gt; 40 ms stutter likely</span> (games, native mode, Pinball).</p><p><b>Last packet received</b>: during diagnostics it should stay under 2 s; if it keeps growing, the Recalbox no longer answers. <b>UDP gaps</b>: silences longer than 15 s detected since the DMD booted; 0 = stable, a number that keeps rising = unstable Wi-Fi.</p><p><b>What to conclude?</b> Good signal but high loss: the problem is the Recalbox or the network (router, repeater, powerline), not the DMD Wi-Fi. Weak signal with loss: move the DMD or change channel. No answer at all: Recalbox off or asleep, wrong IP (Wi-Fi page), or Recalbox scripts not installed (toolkit Mode 9).</p><p><b>Reconnections</b>: number of Wi-Fi losses since boot (0 = stable). "Beacons lost" or "access point not found": signal too weak or radio interference (speakers, power supplies, neighbours); "key exchange timed out": marginal signal. The history also shows access point changes: two alternating addresses mean the DMD hops between two access points (mesh or repeater); if it latches onto the farther one, move it closer to the other.</p>'},
es:{title:'RecalBox DMD - Diagnóstico',h1:'Diagnóstico Wi-Fi y Recalbox',nav_diag:'Diagnóstico',intro:'El DMD muestra sus mediciones en el panel (señal, enlace con la Recalbox) y las envía aquí, una medición por segundo (ventana de las últimas 20). El modo diagnóstico se detiene en cuanto sale de la página, cambia de pestaña o cierra el navegador; pulsar el botón BOOT del DMD también lo detiene.',st_on:'Modo diagnóstico activo en el DMD',st_off:'Modo diagnóstico detenido (el DMD está en modo configuración)',h_wifi:'Wi-Fi',h_rb:'Enlace con la Recalbox',h_sys:'Sistema',k_rssi:'Señal',k_quality:'Calidad',k_ssid:'Red',k_ch:'Canal',k_ap:'Punto de acceso',k_ip:'IP del DMD / puerta de enlace',k_rbip:'Recalbox probada',k_loss:'Pérdida (últimas 20 pruebas)',k_lat:'Latencia mín / media / máx',k_jit:'Jitter',k_age:'Último paquete recibido',k_gaps:'Cortes UDP (desde el arranque)',k_heap:'Memoria libre (mínimo)',k_up:'Funcionando desde hace',q_ex:'Excelente',q_good:'Buena',q_mid:'Media',q_weak:'Débil',q_vweak:'Muy débil',q_none:'Sin Wi-Fi',none:'sin respuesta',noip:'IP desconocida',ago:'hace',stop:'Detener',start:'Iniciar',back:'Volver',resume:'Reanudar DMD',save_err:'Error de comunicación',lost:'perdido',h_help:'Cómo leer estos valores',k_disc:'Reconexiones (desde el arranque)',k_lastdisc:'Última desconexión',k_hist:'Historial Wi-Fi (el más reciente arriba)',never:'ninguna',ev_c:'conectado al punto de acceso',ev_d:'desconectado — ',ago2:'hace',r1:'motivo no especificado',r2:'autenticación caducada',r3:'abandonado por el punto de acceso',r4:'asociación caducada',r8:'desconexión solicitada o perdida',r15:'intercambio de claves caducado (señal límite o contraseña)',r200:'balizas perdidas: ya no se oye el punto de acceso',r201:'punto de acceso no encontrado',r202:'autenticación rechazada',r203:'asociación rechazada',r205:'conexión fallida',r_x:'código',h_rep:'Informe',rep_intro:'Genera un informe de texto (mediciones, historial, curvas) para adjuntar a un mensaje de asistencia.',rep_make:'Generar',rep_copy:'Copiar',rep_dl:'Descargar',rep_copied:'Informe copiado',
help:'<p><b>Señal (RSSI, en dBm)</b>: cuanto más cerca de 0, mejor. <span class="dg">≥ −55 excelente</span> · <span class="dg">−55 a −67 buena</span> · <span class="dw">−67 a −75 media (pueden aparecer pérdidas)</span> · <span class="db">−75 a −82 débil</span> · <span class="db">&lt; −82 muy débil, desconexiones probables</span>. Si es débil: acerque el DMD al router o a un repetidor, lejos de metales y fuentes de alimentación.</p><p><b>Canal</b>: en 2,4 GHz, los canales 1, 6 y 11 no se solapan. Un canal saturado (vecinos, Bluetooth, microondas) aumenta las pérdidas; cambie el canal del router si hace falta. El DMD solo usa 2,4 GHz.</p><p><b>Pérdida</b>: parte de las últimas 20 pruebas (una por segundo) sin respuesta de la Recalbox. <span class="dg">0 % sano</span> · <span class="dw">1 a 10 % vigilar</span> · <span class="db">&gt; 10 % enlace degradado</span>.</p><p><b>Latencia</b> (ida y vuelta DMD ↔ Recalbox): <span class="dg">&lt; 80 ms buena (&lt; 20 ms: excelente, típico de una Recalbox por cable)</span> · <span class="dw">80 a 200 ms media</span> · <span class="db">&gt; 200 ms mala: logos y puntuaciones llegan tarde</span>.</p><p><b>Jitter</b>: diferencia media de latencia entre una prueba y la siguiente. <span class="dg">&lt; 10 ms estable</span> · <span class="dw">10 a 40 ms irregular</span> · <span class="db">&gt; 40 ms tirones probables</span> (juego, modo nativo, Pinball).</p><p><b>Último paquete recibido</b>: durante el diagnóstico debe quedar por debajo de 2 s; si crece, la Recalbox ya no responde. <b>Cortes UDP</b>: silencios de más de 15 s detectados desde el arranque del DMD; 0 = estable, una cifra que sube con regularidad = Wi-Fi inestable.</p><p><b>¿Qué concluir?</b> Señal buena pero muchas pérdidas: el problema está en la Recalbox o en la red (router, repetidor, PLC), no en el Wi-Fi del DMD. Señal débil con pérdidas: acerque el DMD o cambie de canal. Ninguna respuesta: Recalbox apagada o en reposo, IP incorrecta (página Wi-Fi) o scripts de Recalbox no instalados (Modo 9 del toolkit).</p><p><b>Reconexiones</b>: número de pérdidas de Wi-Fi desde el arranque (0 = estable). «Balizas perdidas» o «punto de acceso no encontrado»: señal demasiado débil o interferencias (altavoces, fuentes, vecinos); «intercambio de claves caducado»: señal límite. El historial muestra también los cambios de punto de acceso: dos direcciones que alternan indican que el DMD salta de uno a otro (malla o repetidor); si se engancha al más lejano, acérquelo al otro.</p>'}
};
let currentLang='fr',running=false,wantRun=true,timer=null,last=null;
function showPageLoadingOverlay(){var el=document.getElementById('pageLoadingOverlay');if(el)el.style.display='flex';}
function hidePageLoadingOverlay(){var el=document.getElementById('pageLoadingOverlay');if(el)el.style.display='none';}
function tr(k){return (PAGE_I18N[currentLang]&&PAGE_I18N[currentLang][k])||(window.CFG_I18N&&CFG_I18N[currentLang]&&CFG_I18N[currentLang][k])||PAGE_I18N.fr[k]||(window.CFG_I18N&&CFG_I18N.fr&&CFG_I18N.fr[k])||k;}
function $(i){return document.getElementById(i);}
function msgLocal(t,ok){const el=$('msg');el.textContent=t;el.className='msg '+(ok?'ok':'err');el.style.display='block';clearTimeout(window._mt);window._mt=setTimeout(()=>{el.style.display='none';},4000);}
function render(){
  document.documentElement.lang=currentLang;document.title=tr('title');
  document.querySelectorAll('[data-i18n]').forEach(function(el){el.innerHTML=tr(el.dataset.i18n);});
  $('langSelect').value=currentLang;$('help').innerHTML=tr('help');setBadge();if(last)draw(last);
}
function applyLang(backend){
  const s=localStorage.getItem('dmd_lang');
  if(s&&PAGE_I18N[s])currentLang=s;else if(backend&&PAGE_I18N[backend])currentLang=backend;else{const n=(navigator.language||'').substring(0,2);currentLang=PAGE_I18N[n]?n:'fr';}
  render();
}
function setLang(c){localStorage.setItem('dmd_lang',c);applyLang();fetch('/save-language',{method:'POST',body:'language='+c,headers:{'Content-Type':'application/x-www-form-urlencoded'}}).catch(function(){});}
function setBadge(){const on=running&&last&&last.on;const b=$('badge');b.className='badge '+(on?'b-on':'b-off');b.textContent=tr(on?'st_on':'st_off');$('btnToggle').textContent=tr(wantRun?'stop':'start');}
function cls(el,c,t){el.className='v '+c;el.innerHTML=t;}
function qual(r){return r>=-55?['dg','q_ex']:r>=-67?['dg','q_good']:r>=-75?['dw','q_mid']:r>=-82?['db','q_weak']:['db','q_vweak'];}
function spark(cv,vals,lo,hi,lostMark){
  const g=cv.getContext('2d'),w=cv.width,h=cv.height;g.clearRect(0,0,w,h);if(!vals.length)return;
  g.strokeStyle='#2a3558';g.lineWidth=1;[0.25,0.5,0.75].forEach(function(f){g.beginPath();g.moveTo(0,h*f);g.lineTo(w,h*f);g.stroke();});
  const n=vals.length,dx=w/Math.max(19,n-1);g.strokeStyle='#8ab4f8';g.lineWidth=3;g.beginPath();let pen=false;
  vals.forEach(function(v,i){const x=i*dx;if(v===null){pen=false;return;}const y=h-6-(Math.min(Math.max(v,lo),hi)-lo)/(hi-lo)*(h-12);if(!pen){g.moveTo(x,y);pen=true;}else g.lineTo(x,y);});g.stroke();
  if(lostMark)vals.forEach(function(v,i){if(v===null){g.fillStyle='#f87171';g.fillRect(i*dx-3,h-14,6,12);}});
}
function draw(d){
  last=d;setBadge();
  if(!d.up){cls($('v_rssi'),'db','-');cls($('v_q'),'db',tr('q_none'));}
  else{const q=qual(d.rssi);cls($('v_rssi'),q[0],d.rssi+' <small>dBm</small>');cls($('v_q'),q[0],tr(q[1]));}
  $('v_ssid').textContent=d.ssid||'-';$('v_ch').textContent=d.up?d.ch:'-';$('v_ap').textContent=d.bssid||'-';$('v_ip').textContent=d.up?(d.ip+' / '+d.gw):'-';
  $('v_rb').textContent=d.rb||tr('noip');
  if(!d.rb||!d.n){['v_loss','v_lat','v_jit'].forEach(function(i){cls($(i),'','-');});}
  else{
    cls($('v_loss'),d.loss==0?'dg':d.loss<=10?'dw':'db',d.loss+' % <small>('+d.got+'/'+d.n+')</small>');
    if(!d.got){cls($('v_lat'),'db',tr('none'));cls($('v_jit'),'','-');}
    else{cls($('v_lat'),d.avg<80?'dg':d.avg<200?'dw':'db',d.min+' / '+d.avg+' / '+d.max+' <small>ms</small>');cls($('v_jit'),d.jit<10?'dg':d.jit<=40?'dw':'db',d.jit+' <small>ms</small>');}
  }
  if(d.age<0)cls($('v_age'),'','-');else cls($('v_age'),d.age<2000?'dg':d.age<15000?'dw':'db',(d.age/1000).toFixed(1)+' <small>s</small>');
  cls($('v_gaps'),d.gaps==0?'dg':'dw',d.gaps);
  cls($('v_disc'),d.disc==0?'dg':d.disc<3?'dw':'db',d.disc);
  $('v_lastdisc').textContent=d.disc?(reasonTxt(d.dr)+' ('+(tr('ago2')+' '+fmtAgo(d.up_s-d.da)).trim()+')'):tr('never');
  var ul=$('ev');ul.innerHTML='';d.ev.forEach(function(e){var li=document.createElement('li');li.textContent=evTxt(e,d.up_s);ul.appendChild(li);});
  $('v_heap').textContent=Math.round(d.heap/1024)+' Ko ('+Math.round(d.minheap/1024)+' Ko)';
  const s=d.up_s,hh=Math.floor(s/3600),mm=Math.floor(s%3600/60);$('v_up').textContent=(hh?hh+' h ':'')+mm+' min';
  spark($('c_rssi'),d.rs.map(function(v){return v<=-127?null:v;}),-95,-30,false);
  spark($('c_lat'),d.lat.map(function(v){return v<0?null:v;}),0,Math.max(100,d.max),true);
}
function poll(){
  if(!running)return;
  fetch('/diag-data',{cache:'no-store'}).then(function(r){return r.json();}).then(function(d){draw(d);timer=setTimeout(poll,2000);}).catch(function(){timer=setTimeout(poll,3000);});
}
function startDiag(){
  if(running)return;running=true;
  fetch('/diag-start',{method:'POST'}).then(function(){setTimeout(poll,500);}).catch(function(){msgLocal(tr('save_err'),false);});
  setBadge();
}
function stopDiag(beacon){
  if(!running)return;running=false;clearTimeout(timer);
  if(beacon){try{navigator.sendBeacon('/diag-stop',new Blob([''],{type:'text/plain'}));}catch(e){}}
  else fetch('/diag-stop',{method:'POST'}).catch(function(){});
  setBadge();
}
function fmtAgo(s){s=Math.max(0,s);var m=Math.floor(s/60);return m?m+' min '+(s%60)+' s':s+' s';}
function reasonTxt(c){var k='r'+c,v=tr(k);return v===k?tr('r_x')+' '+c:v;}
function evTxt(e,up){return (tr('ago2')+' '+fmtAgo(up-e[1])).trim()+' : '+(e[0]==='D'?tr('ev_d')+reasonTxt(e[2]):tr('ev_c')+' ('+e[2]+')');}
function makeReport(){
  const d=last;if(!d)return;const L=[];
  L.push('RecalBox DMD - Wi-Fi / Recalbox diagnostics');L.push(new Date().toLocaleString());L.push('');
  L.push('Wi-Fi: '+d.ssid+' / AP '+d.bssid+' / ch '+d.ch+' / '+d.rssi+' dBm / DMD '+d.ip+' / gw '+d.gw);
  L.push('Recalbox '+d.rb+': loss '+d.loss+'% ('+d.got+'/'+d.n+') / latency min '+d.min+' avg '+d.avg+' max '+d.max+' ms / jitter '+d.jit+' ms / last packet '+d.age+' ms ago');
  L.push('UDP gaps: '+d.gaps+' / Wi-Fi reconnections: '+d.disc+' (last reason '+d.dr+')');
  L.push('Free heap: '+d.heap+' (min '+d.minheap+') / uptime '+d.up_s+' s');
  L.push('');L.push('Wi-Fi events (most recent first):');
  d.ev.forEach(function(e){L.push('  '+fmtAgo(d.up_s-e[1])+' ago : '+(e[0]==='D'?'disconnected, reason '+e[2]:'connected, AP '+e[2]));});
  L.push('');L.push('Latency (ms, -1 = lost, oldest first): '+d.lat.join(','));L.push('RSSI (dBm, oldest first): '+d.rs.join(','));
  const r=$('rep');r.value=L.join('\n');r.style.display='block';
}
function copyReport(){if(!$('rep').value)makeReport();const r=$('rep');r.select();try{document.execCommand('copy');msgLocal(tr('rep_copied'),true);}catch(e){}}
function dlReport(){if(!$('rep').value)makeReport();const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([$('rep').value],{type:'text/plain'}));a.download='diagnostic-dmd.txt';document.body.appendChild(a);a.click();a.remove();}
function toggleDiag(){wantRun=!wantRun;if(wantRun)startDiag();else stopDiag(false);setBadge();}
function resumeDmd(){
  wantRun=false;stopDiag(false);
  setTimeout(function(){fetch('/dmd-resume',{method:'POST'}).then(function(){msgLocal(tr('resumed'),true);}).catch(function(){msgLocal(tr('save_err'),false);});},700);
}
document.addEventListener('visibilitychange',function(){if(document.hidden)stopDiag(true);else if(wantRun)startDiag();});
window.addEventListener('pagehide',function(){stopDiag(true);});
fetch('/lang').then(function(r){return r.json();}).then(function(d){applyLang(d.language);}).catch(function(){applyLang();}).finally(function(){hidePageLoadingOverlay();startDiag();});
</script>
<script src="/native.js"></script>
</body>
</html>
)rawliteral";

static const char WEB_CONFIG_EVENTS_HTML[] PROGMEM = R"rawliteral(
<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>RecalBox DMD - Événements</title>
<link rel="stylesheet" href="/cfg.css?h=@@CFGCSS@@">
<link rel="icon" href="data:,">
<script src="/cfg.js?h=@@CFGJS@@" onerror="try{if(!sessionStorage.cfgR){sessionStorage.cfgR=1;location.reload();}}catch(e){}"></script>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Segoe UI',Tahoma,sans-serif;background:#1a1a2e;color:#eee;padding:16px;max-width:700px;margin:auto}
.btn-row{display:flex;gap:10px;justify-content:center;margin:18px 0;flex-wrap:wrap}
.btn{padding:12px 20px;border:none;border-radius:6px;font-size:13px;font-weight:bold;cursor:pointer}
.btn-resume{background:#2d6a4f;color:#fff}
body{position:relative}
#pageLoadingOverlay{position:fixed;inset:0;background:#1a1a2e;color:#eee;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:16px;font-weight:600;z-index:99999;text-align:center;padding:20px;gap:14px}
#pageLoadingOverlay .pgspin{width:34px;height:34px;border:4px solid #333;border-top-color:#8ab4f8;border-radius:50%;animation:pgspin .8s linear infinite}
@keyframes pgspin{to{transform:rotate(360deg)}}
</style>
</head>
<body>
<div id="pageLoadingOverlay"><div class="pgspin"></div><div data-i18n="loading">Chargement en cours...</div></div>
<select id="langSelect" onchange="setLang(this.value)"><option value="fr">FR</option><option value="en">EN</option><option value="es">ES</option></select>
<div class="topnav">
<a href="/" onclick="showPageLoadingOverlay()" data-i18n="nav_home">&#x1F3E0; Accueil</a>
<a href="/config/settings" onclick="showPageLoadingOverlay()" data-i18n="nav_settings">&#x2699; R&eacute;glages</a>
<a href="/config/basic" onclick="showPageLoadingOverlay()" data-i18n="nav_basic">&#x1F4A1; Affichage</a>
<a href="/config/playlist" onclick="showPageLoadingOverlay()" data-i18n="nav_playlist">&#x1F4BF; Playlist</a>
<a href="/config/network" onclick="showPageLoadingOverlay()" data-i18n="nav_network">&#x1F4F6; Wi-Fi</a>
<a href="/config/widgets" onclick="showPageLoadingOverlay()" data-i18n="nav_deco">&#x2728; Widgets &amp; Horloge</a>
<a href="/config/media" onclick="showPageLoadingOverlay()" data-i18n="nav_media">&#x1F4BF; M&eacute;dias</a>
<a href="/config/button" onclick="showPageLoadingOverlay()" data-i18n="nav_button">&#x1F518; Bouton</a>
</div>
<h1 data-i18n="h1">Événements</h1>
<div class="section"><p style="font-size:14px;line-height:1.5" data-i18n="intro"></p>
<div class="row"><label data-i18n="pre_lbl">Prédéfini</label><select id="pre"></select><button type="button" class="btn btn-del" style="margin-left:6px;padding:8px 12px" onclick="addPre()" data-i18n="pre_add">Ajouter</button></div>
</div>
<div class="section" id="evbox"></div>
<div class="btn-row">
<button type="button" class="btn btn-save" onclick="saveEv()" data-i18n="save">Enregistrer</button>
<a class="btn btn-del" href="/config/widgets" onclick="showPageLoadingOverlay()" style="text-decoration:none" data-i18n="back">Retour</a>
<button type="button" class="btn btn-resume" onclick="resumeDmd()" data-i18n="resume">Reprendre DMD</button>
</div>
<div id="msg" class="msg"></div>
<script>
const PAGE_I18N={
fr:{title:'RecalBox DMD - Événements',h1:'Événements',intro:'Jusqu\'à 10 événements pour le compte à rebours : le DMD affiche celui qui arrive le plus tôt (« J-12 », « DEMAIN », « AUJOURD\'HUI »). « Chaque année » le répète à la même date (anniversaire, Noël…). Décochez « Actif » pour mettre un événement en veille sans l\'effacer. Un nom de plus de 14 caractères défile.',lbl_name:'Nom',lbl_date:'Date',lbl_yearly:'Chaque année',lbl_on:'Actif',ev_bad:'Événement n°{n} incomplet : il faut un nom ET une date complète (année entre 2000 et 2100). Rien n\'a été enregistré.',ph_name:'NOM (14 car. sans défilement)',pre_lbl:'Date prédéfinie',pre_add:'Ajouter',pre_full:'Aucune ligne libre : videz-en une.',grp_fr:'France',grp_en:'Royaume-Uni / États-Unis',grp_es:'Espagne',back:'Retour aux widgets',load_err:'Impossible de charger la config'},
en:{title:'RecalBox DMD - Events',h1:'Events',intro:'Up to 10 events for the countdown: the DMD shows the soonest one (« 12 DAYS », « TOMORROW », « TODAY »). « Every year » repeats it on the same date (birthday, Christmas…). Untick « Active » to pause an event without deleting it. A name longer than 14 characters scrolls.',lbl_name:'Name',lbl_date:'Date',lbl_yearly:'Every year',lbl_on:'Active',ev_bad:'Event no. {n} is incomplete: it needs a name AND a full date (year between 2000 and 2100). Nothing was saved.',ph_name:'NAME (14 chars, no scrolling)',pre_lbl:'Preset date',pre_add:'Add',pre_full:'No free row: clear one.',grp_fr:'France',grp_en:'United Kingdom / USA',grp_es:'Spain',back:'Back to widgets',load_err:'Unable to load config'},
es:{title:'RecalBox DMD - Eventos',h1:'Eventos',intro:'Hasta 10 eventos para la cuenta atrás: el DMD muestra el más próximo (« 12 DIAS », « MANANA », « HOY »). « Cada año » lo repite en la misma fecha (cumpleaños, Navidad…). Desmarque « Activo » para pausar un evento sin borrarlo. Un nombre de más de 14 caracteres se desplaza.',lbl_name:'Nombre',lbl_date:'Fecha',lbl_yearly:'Cada año',lbl_on:'Activo',ev_bad:'El evento n.º {n} está incompleto: necesita un nombre Y una fecha completa (año entre 2000 y 2100). No se guardó nada.',ph_name:'NOMBRE (14 car. sin desplazamiento)',pre_lbl:'Fecha predefinida',pre_add:'Añadir',pre_full:'Ninguna fila libre: vacíe una.',grp_fr:'Francia',grp_en:'Reino Unido / EE.UU.',grp_es:'España',back:'Volver a los widgets',load_err:'No se pudo cargar la configuración'}
};
const N=10;
let currentLang='fr',E=[];
function showPageLoadingOverlay(){var el=document.getElementById('pageLoadingOverlay');if(el)el.style.display='flex';}
function hidePageLoadingOverlay(){var el=document.getElementById('pageLoadingOverlay');if(el)el.style.display='none';}
function tr(k){return (PAGE_I18N[currentLang]&&PAGE_I18N[currentLang][k])||(window.CFG_I18N&&CFG_I18N[currentLang]&&CFG_I18N[currentLang][k])||PAGE_I18N.fr[k]||(window.CFG_I18N&&CFG_I18N.fr&&CFG_I18N.fr[k])||k;}
function $(i){return document.getElementById(i);}
function stripAccents(s){return s.normalize('NFD').replace(new RegExp('['+String.fromCharCode(768)+'-'+String.fromCharCode(879)+']','g'),'').replace(/[^ -~]/g,'?');}
function msgLocal(t,ok){const el=$('msg');el.textContent=t;el.className='msg '+(ok?'ok':'err');el.style.display='block';clearTimeout(window._mt);window._mt=setTimeout(()=>{el.style.display='none';},4000);}
function msg(t,ok){msgLocal(t,ok);fetch('/dmd-pause',{method:'POST',body:new URLSearchParams({msg:stripAccents(t),color:ok?'1':'2'}),headers:{'Content-Type':'application/x-www-form-urlencoded'}}).catch(()=>{});}
function build(){
  const box=$('evbox');box.innerHTML='';
  for(let i=0;i<N;i++){
    const r=document.createElement('div');r.className='row';r.style.flexWrap='wrap';
    const n=document.createElement('input');n.type='text';n.maxLength=40;n.placeholder=tr('ph_name');n.value=E[i].n;n.style.minWidth='140px';n.oninput=n.onchange=function(){E[i].n=n.value;};r.appendChild(n);
    const d=document.createElement('input');d.type='date';d.value=E[i].d;d.style.cssText='margin-left:6px;min-width:140px';d.oninput=d.onchange=function(){E[i].d=d.value;};r.appendChild(d);
    const l=document.createElement('label');l.style.cssText='flex:0 0 auto;margin-left:8px;display:inline-flex;align-items:center;gap:4px;color:#eee';
    const c=document.createElement('input');c.type='checkbox';c.checked=E[i].y;c.style.cssText='flex:0 0 18px;width:18px;height:18px;min-width:0';c.onchange=function(){E[i].y=c.checked;};
    l.appendChild(c);l.appendChild(document.createTextNode(tr('lbl_yearly')));r.appendChild(l);
    const l2=document.createElement('label');l2.style.cssText=l.style.cssText.replace('margin-left:8px','margin-right:8px');   /* « Actif » a GAUCHE du champ nom */
    const c2=document.createElement('input');c2.type='checkbox';c2.checked=E[i].a;c2.style.cssText=c.style.cssText;c2.onchange=function(){E[i].a=c2.checked;};
    l2.appendChild(c2);l2.appendChild(document.createTextNode(tr('lbl_on')));r.insertBefore(l2,r.firstChild);
    box.appendChild(r);
  }
}
const PRESETS={"fr":[["JOUR DE L'AN",1,1],["SAINT-VALENTIN",2,14],["FETE TRAVAIL",5,1],["VICTOIRE 1945",5,8],["FETE MUSIQUE",6,21],["FETE NATIONALE",7,14],["ASSOMPTION",8,15],["HALLOWEEN",10,31],["TOUSSAINT",11,1],["ARMISTICE",11,11],["ST NICOLAS",12,6],["NOEL",12,25],["ST SYLVESTRE",12,31]],"en":[["NEW YEAR",1,1],["VALENTINES",2,14],["ST PATRICKS",3,17],["INDEPENDENCE",7,4],["HALLOWEEN",10,31],["BONFIRE NIGHT",11,5],["CHRISTMAS EVE",12,24],["CHRISTMAS",12,25],["BOXING DAY",12,26],["NEW YEARS EVE",12,31]],"es":[["ANO NUEVO",1,1],["REYES MAGOS",1,6],["SAN VALENTIN",2,14],["DIA TRABAJO",5,1],["ASUNCION",8,15],["HISPANIDAD",10,12],["TODOS SANTOS",11,1],["CONSTITUCION",12,6],["INMACULADA",12,8],["NOCHEBUENA",12,24],["NAVIDAD",12,25],["NOCHEVIEJA",12,31]]};
function buildPre(){
  const s=$('pre');s.innerHTML='';
  [currentLang,'fr','en','es'].filter(function(g,i,a){return a.indexOf(g)===i;}).forEach(function(g){
    const og=document.createElement('optgroup');og.label=tr('grp_'+g);
    PRESETS[g].forEach(function(p,i){const o=document.createElement('option');o.value=g+':'+i;o.textContent=p[0]+' ('+(p[2]<10?'0':'')+p[2]+'/'+(p[1]<10?'0':'')+p[1]+')';og.appendChild(o);});
    s.appendChild(og);
  });
}
function addPre(){
  const v=$('pre').value.split(':'),p=PRESETS[v[0]][Number(v[1])];
  let i=0;while(i<N&&(E[i].n||E[i].d))i++;
  if(i>=N){msgLocal(tr('pre_full'),false);return;}
  const now=new Date(),y0=now.getFullYear();
  let y=y0;const cand=new Date(y,p[1]-1,p[2]);const today=new Date(y0,now.getMonth(),now.getDate());if(cand<today)y=y0+1;
  E[i]={n:p[0],d:y+'-'+(p[1]<10?'0':'')+p[1]+'-'+(p[2]<10?'0':'')+p[2],y:true,a:true};
  build();
}
function render(){document.documentElement.lang=currentLang;document.title=tr('title');document.querySelectorAll('[data-i18n]').forEach(function(el){el.innerHTML=tr(el.dataset.i18n);});$('langSelect').value=currentLang;build();buildPre();}
function applyLang(backend){
  const s=localStorage.getItem('dmd_lang');
  if(s&&PAGE_I18N[s])currentLang=s;else if(backend&&PAGE_I18N[backend])currentLang=backend;else{const n=(navigator.language||'').substring(0,2);currentLang=PAGE_I18N[n]?n:'fr';}
  render();
}
function setLang(c){localStorage.setItem('dmd_lang',c);applyLang();fetch('/save-language',{method:'POST',body:'language='+c,headers:{'Content-Type':'application/x-www-form-urlencoded'}}).catch(function(){});}
function evStr(e){const nm=stripAccents(e.n).toUpperCase().replace(/[|"\\]/g,' ').trim().substring(0,40);return (nm&&e.d)?(nm+'|'+e.d+'|'+(e.y?'1':'0')+'|'+(e.a?'1':'0')):'';}
function evP(s){const p=String(s).split('|');return (p.length>=3)?{n:p[0]||'',d:p[1]||'',y:p[2]==='1',a:p[3]!=='0'}:{n:'',d:'',y:false,a:true};}
var Ebase=[],_evLoaded=false;
function evDraft(){if(!_evLoaded)return;const o={},del=[];E.forEach(function(e,i){const s=evStr(e),k='deco_ev_'+(i+1);if(s!==Ebase[i])o[k]=s;else del.push(k);});wdPatch(o,del);}   /* v352 : brouillon partage */
['input','change','click'].forEach(function(ev){document.addEventListener(ev,function(){setTimeout(evDraft,0);});});
function saveEv(){
  for(let i=0;i<N;i++){const e=E[i],nm=(e.n||'').trim(),y=parseInt((e.d||'').substring(0,4),10);if((nm&&!e.d)||(!nm&&e.d)||(e.d&&!(y>=2000&&y<=2100))){const t=tr('ev_bad').replace('{n}',i+1);msgLocal(t,false);alert(t);return;}}   /* v353 : une ligne incomplete (nom sans date, date sans nom, annee hors 2000-2100) etait ignoree en silence */
  msg(tr('saving'),true);
  const p=new URLSearchParams();
  E.forEach(function(e,i){p.set('deco_ev_'+(i+1),evStr(e));});
  fetch('/save',{method:'POST',body:wdBodyAll(p),headers:{'Content-Type':'application/x-www-form-urlencoded'}}).then(r=>r.text()).then(x=>{const ok=x.includes('OK');msg(ok?tr('saving'):x,ok);if(ok){wdClearAll();Ebase=E.map(evStr);}}).catch(()=>msgLocal(tr('save_err'),false));
}
function resumeDmd(){fetch('/dmd-resume',{method:'POST'}).then(()=>msgLocal(tr('resumed'),true)).catch(()=>msgLocal(tr('save_err'),false));}
function fetchTimeout(u,o,ms){const c=new AbortController();const t=setTimeout(()=>c.abort(),ms);return fetch(u,Object.assign({},o,{signal:c.signal})).finally(()=>clearTimeout(t));}
function loadConfig(){return fetchTimeout('/load',{},45000).catch(()=>fetchTimeout('/load',{},45000)).then(r=>r.json()).then(d=>{
  E=[];for(let i=1;i<=N;i++)E.push(evP(d['deco_ev_'+i]||''));
  Ebase=E.map(evStr);const dr=wdGet();for(let i=1;i<=N;i++){const k='deco_ev_'+i;if(dr[k]!==undefined)E[i-1]=evP(dr[k]);}   /* v352 : saisies non enregistrees restaurees */
  _evLoaded=true;build();
}).catch(()=>msgLocal(tr('load_err'),false));}
for(let i=0;i<N;i++)E.push({n:'',d:'',y:false,a:true});
fetchTimeout('/lang',{},45000).then(r=>r.json()).then(d=>{applyLang(d.language);return loadConfig();}).catch(()=>{applyLang();return loadConfig();}).finally(hidePageLoadingOverlay);
</script>
<script src="/native.js"></script>
</body>
</html>
)rawliteral";

// v119 : page « Horaires » -- plage horaire + jours par widget (champ unique deco_win = « id@HH:MM-HH:MM/jours;... »)
static const char WEB_CONFIG_SCHEDULE_HTML[] PROGMEM = R"rawliteral(
<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>RecalBox DMD - Planification</title>
<link rel="stylesheet" href="/cfg.css?h=@@CFGCSS@@">
<link rel="icon" href="data:,">
<script src="/cfg.js?h=@@CFGJS@@" onerror="try{if(!sessionStorage.cfgR){sessionStorage.cfgR=1;location.reload();}}catch(e){}"></script>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Segoe UI',Tahoma,sans-serif;background:#1a1a2e;color:#eee;padding:16px;max-width:700px;margin:auto;position:relative}
.btn-row{display:flex;gap:10px;justify-content:center;margin:18px 0;flex-wrap:wrap}
.btn{padding:12px 20px;border:none;border-radius:6px;font-size:13px;font-weight:bold;cursor:pointer}
.btn-resume{background:#2d6a4f;color:#fff}
.sw{border-bottom:1px solid #2a3458;padding:10px 0}
.sw label{display:inline-flex;align-items:center;gap:4px;margin-right:10px;font-size:13px}
.sw input{background:#0f3460;color:#eee;border:1px solid #333;border-radius:4px}
.sw input[type=time]{padding:6px 8px;font-size:14px;margin:0 10px 0 4px}
.sw input[type=checkbox]{width:18px;height:18px}
.hd{display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px;margin-bottom:8px}
.off{opacity:.4}
.st{color:#888;font-size:12px;font-weight:normal}
#pageLoadingOverlay{position:fixed;inset:0;background:#1a1a2e;color:#eee;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:16px;font-weight:600;z-index:99999;text-align:center;padding:20px;gap:14px}
#pageLoadingOverlay .pgspin{width:34px;height:34px;border:4px solid #333;border-top-color:#8ab4f8;border-radius:50%;animation:pgspin .8s linear infinite}
@keyframes pgspin{to{transform:rotate(360deg)}}
</style>
</head>
<body>
<div id="pageLoadingOverlay"><div class="pgspin"></div><div data-i18n="loading">Chargement en cours...</div></div>
<select id="langSelect" onchange="setLang(this.value)"><option value="fr">FR</option><option value="en">EN</option><option value="es">ES</option></select>
<div class="topnav">
<a href="/" onclick="showPageLoadingOverlay()" data-i18n="nav_home">&#x1F3E0; Accueil</a>
<a href="/config/settings" onclick="showPageLoadingOverlay()" data-i18n="nav_settings">&#x2699; R&eacute;glages</a>
<a href="/config/basic" onclick="showPageLoadingOverlay()" data-i18n="nav_basic">&#x1F4A1; Affichage</a>
<a href="/config/playlist" onclick="showPageLoadingOverlay()" data-i18n="nav_playlist">&#x1F4BF; Playlist</a>
<a href="/config/network" onclick="showPageLoadingOverlay()" data-i18n="nav_network">&#x1F4F6; Wi-Fi</a>
<a href="/config/widgets" onclick="showPageLoadingOverlay()" data-i18n="nav_deco">&#x2728; Widgets &amp; Horloge</a>
<a href="/config/media" onclick="showPageLoadingOverlay()" data-i18n="nav_media">&#x1F4BF; M&eacute;dias</a>
<a href="/config/button" onclick="showPageLoadingOverlay()" data-i18n="nav_button">&#x1F518; Bouton</a>
</div>
<h1 data-i18n="h1">Planification des widgets</h1>
<div class="section"><p style="font-size:14px;line-height:1.5" data-i18n="intro"></p></div>
<div class="section" id="box"></div>
<div class="btn-row">
<button type="button" class="btn btn-save" id="saveBt" onclick="save()" data-i18n="save" disabled>Enregistrer</button>
<a class="btn btn-del" href="/config/widgets" onclick="showPageLoadingOverlay()" style="text-decoration:none" data-i18n="back">Retour</a>
<button type="button" class="btn btn-resume" onclick="resumeDmd()" data-i18n="resume">Reprendre DMD</button>
</div>
<div id="msg" class="msg"></div>
<script>
const PAGE_I18N={
fr:{title:'RecalBox DMD - Planification',h1:'Planification des widgets',intro:'Cochez « Limiter » pour qu\'un widget ne s\'affiche que pendant une ou plusieurs plages horaires (3 au maximum, jours propres à chacune). Sans la coche, il est toujours actif. Une fin avant le début passe minuit (22:00 à 06:00, le jour coché est celui du début) ; début égal à fin : toute la journée. Si tous les widgets sont hors plage, les GIFs continuent (en « widgets seuls », l\'horloge reste affichée). Le bouton Aperçu et le bouton physique ignorent les plages.',lim:'Limiter',addr:'+ Ajouter une plage',delr:'Supprimer cette plage',from:'de',to:'à',days:'Lu,Ma,Me,Je,Ve,Sa,Di',off:'(désactivé)',bad:'{w} : il faut une heure de début, une heure de fin et au moins un jour. Rien n\'a été enregistré.',names:'Horloge,Date,Éphéméride,Compte à rebours,Ambiance,Météo,,Citations,Challenge Recalbox,Récompenses Recalbox,Santé Recalbox,Scores en direct',back:'Retour',save:'Enregistrer',resume:'Reprendre DMD'},
en:{title:'RecalBox DMD - Scheduling',h1:'Widget scheduling',intro:'Tick « Limit » to show a widget only during one or more time ranges (3 at most, each with its own days). Unticked, it is always active. An end earlier than the start goes past midnight (22:00 to 06:00, the ticked day is the starting one); start equal to end: all day. If every widget is out of its range, the GIFs keep playing (in « widgets only » mode, the clock stays on). The Preview button and the physical button ignore schedules.',lim:'Limit',addr:'+ Add a range',delr:'Delete this range',from:'from',to:'to',days:'Mo,Tu,We,Th,Fr,Sa,Su',off:'(disabled)',bad:'{w}: a start time, an end time and at least one day are needed. Nothing was saved.',names:'Clock,Date,Sun times,Countdown,Ambience,Weather,,Quotes,Recalbox challenge,Recalbox rewards,Recalbox health,Live scores',back:'Back',save:'Save',resume:'Resume DMD'},
es:{title:'RecalBox DMD - Programación',h1:'Programación de widgets',intro:'Marque « Limitar » para que un widget solo aparezca en una o varias franjas horarias (3 como máximo, con días propios). Sin marcar, está siempre activo. Un fin anterior al inicio pasa la medianoche (22:00 a 06:00, el día marcado es el de inicio); inicio igual a fin: todo el día. Si todos los widgets están fuera de su franja, los GIF continúan (en « solo widgets », queda el reloj). El botón Vista previa y el botón físico ignoran los horarios.',lim:'Limitar',addr:'+ Añadir una franja',delr:'Eliminar esta franja',from:'de',to:'a',days:'Lu,Ma,Mi,Ju,Vi,Sá,Do',off:'(desactivado)',bad:'{w}: se necesitan una hora de inicio, una de fin y al menos un día. No se guardó nada.',names:'Reloj,Fecha,Efemérides,Cuenta atrás,Ambiente,Tiempo,,Citas,Reto Recalbox,Logros Recalbox,Salud Recalbox,Marcadores',back:'Volver',save:'Guardar',resume:'Reanudar DMD'}
};
const IDS=[0,1,2,3,5,11,4,7,8,9,10];
let currentLang='fr',W={},M={};
const MAXR=3;
function newR(){return {f:'08:00',t:'18:00',d:'1234567'};}
IDS.forEach(function(id){W[id]={on:false,r:[newR()]};M[id]='0';});
function showPageLoadingOverlay(){var el=document.getElementById('pageLoadingOverlay');if(el)el.style.display='flex';}
function hidePageLoadingOverlay(){var el=document.getElementById('pageLoadingOverlay');if(el)el.style.display='none';}
function tr(k){return (PAGE_I18N[currentLang]&&PAGE_I18N[currentLang][k])||(window.CFG_I18N&&CFG_I18N[currentLang]&&CFG_I18N[currentLang][k])||PAGE_I18N.fr[k]||(window.CFG_I18N&&CFG_I18N.fr&&CFG_I18N.fr[k])||k;}
function $(i){return document.getElementById(i);}
function stripAccents(s){return s.normalize('NFD').replace(new RegExp('['+String.fromCharCode(768)+'-'+String.fromCharCode(879)+']','g'),'').replace(/[^ -~]/g,'?');}
function msgLocal(t,ok){const el=$('msg');el.textContent=t;el.className='msg '+(ok?'ok':'err');el.style.display='block';clearTimeout(window._mt);window._mt=setTimeout(()=>{el.style.display='none';},4000);}
function msg(t,ok){msgLocal(t,ok);fetch('/dmd-pause',{method:'POST',body:new URLSearchParams({msg:stripAccents(t),color:ok?'1':'2'}),headers:{'Content-Type':'application/x-www-form-urlencoded'}}).catch(()=>{});}
function el(tag,txt){const e=document.createElement(tag);if(txt!==undefined)e.textContent=txt;return e;}
function box(txt,checked,fn){const l=el('label'),c=el('input');c.type='checkbox';c.checked=checked;c.onchange=function(){fn(c.checked);};l.appendChild(c);l.appendChild(document.createTextNode(txt));return l;}
function build(){
  const root=$('box');root.innerHTML='';const names=tr('names').split(','),days=tr('days').split(',');
  IDS.forEach(function(id){
    const w=W[id],r=el('div');r.className='sw';
    const h=el('div');h.className='hd';const n=el('b',names[id]);
    if(M[id]==='0'){const s=el('span',' '+tr('off'));s.className='st';n.appendChild(s);}
    h.appendChild(n);h.appendChild(box(tr('lim'),w.on,function(v){w.on=v;build();}));r.appendChild(h);
    if(w.on){
      w.r.forEach(function(g,gi){
        const blk=el('div');blk.style.cssText='margin-top:8px;padding:6px 8px;border-left:3px solid #2a3458';
        const t=el('div');
        [['from','f'],['to','t']].forEach(function(p){t.appendChild(document.createTextNode(tr(p[0])));const i=el('input');i.type='time';i.value=g[p[1]];i.onchange=i.oninput=function(){g[p[1]]=i.value;};t.appendChild(i);});
        if(w.r.length>1){const x=el('button','\u2715');x.type='button';x.title=tr('delr');x.style.cssText='background:none;border:1px solid #555;color:#eee;border-radius:4px;padding:4px 8px;cursor:pointer';x.onclick=function(){w.r.splice(gi,1);build();};t.appendChild(x);}
        blk.appendChild(t);
        const d=el('div');d.style.marginTop='8px';
        days.forEach(function(name,k){const c=String(k+1);d.appendChild(box(name,g.d.indexOf(c)>=0,function(v){g.d=g.d.replace(c,'')+(v?c:'');g.d=g.d.split('').sort().join('');}));});
        blk.appendChild(d);r.appendChild(blk);
      });
      if(w.r.length<MAXR){const a=el('button',tr('addr'));a.type='button';a.style.cssText='margin-top:8px;background:#0f3460;border:1px solid #333;color:#eee;border-radius:4px;padding:6px 12px;cursor:pointer';a.onclick=function(){w.r.push(newR());build();};r.appendChild(a);}
    }
    root.appendChild(r);
  });
}
function render(){document.documentElement.lang=currentLang;document.title=tr('title');document.querySelectorAll('[data-i18n]').forEach(function(e){e.innerHTML=tr(e.dataset.i18n);});$('langSelect').value=currentLang;build();}
function applyLang(backend){
  const s=localStorage.getItem('dmd_lang');
  if(s&&PAGE_I18N[s])currentLang=s;else if(backend&&PAGE_I18N[backend])currentLang=backend;else{const n=(navigator.language||'').substring(0,2);currentLang=PAGE_I18N[n]?n:'fr';}
  render();
}
function setLang(c){localStorage.setItem('dmd_lang',c);applyLang();fetch('/save-language',{method:'POST',body:'language='+c,headers:{'Content-Type':'application/x-www-form-urlencoded'}}).catch(function(){});}
function save(){
  const out=[],names=tr('names').split(',');
  for(const id of IDS){const w=W[id];if(!w.on)continue;for(const g of w.r){if(!g.f||!g.t||!g.d){const t=tr('bad').replace('{w}',names[id]);msgLocal(t,false);alert(t);return;}out.push(id+'@'+g.f.substring(0,5)+'-'+g.t.substring(0,5)+'/'+g.d);}}
  msg(tr('saving'),true);
  const p=new URLSearchParams({deco_win:out.join(';')});
  fetch('/save',{method:'POST',body:wdBodyAll(p),headers:{'Content-Type':'application/x-www-form-urlencoded'}}).then(r=>r.text()).then(x=>{const ok=x.includes('OK');msg(ok?tr('saving'):x,ok);if(ok)wdClearAll();}).catch(()=>msgLocal(tr('save_err'),false));
}
function resumeDmd(){fetch('/dmd-resume',{method:'POST'}).then(()=>msgLocal(tr('resumed'),true)).catch(()=>msgLocal(tr('save_err'),false));}
function fetchTimeout(u,o,ms){const c=new AbortController();const t=setTimeout(()=>c.abort(),ms);return fetch(u,Object.assign({},o,{signal:c.signal})).finally(()=>clearTimeout(t));}
function loadConfig(){return fetchTimeout('/load',{},45000).catch(()=>fetchTimeout('/load',{},45000)).then(r=>r.json()).then(d=>{
  const dr=wdGet();IDS.forEach(function(id){const k='deco_mode_'+id;M[id]=dr[k]!==undefined?dr[k]:(d[k]||'0');});
  String(d.deco_win||'').split(';').forEach(function(s){const m=s.match(/^(\d+)@(\d\d:\d\d)-(\d\d:\d\d)\/([1-7]+)$/);if(m&&W[m[1]]){const w=W[m[1]];if(!w.on){w.on=true;w.r=[];}if(w.r.length<MAXR)w.r.push({f:m[2],t:m[3],d:m[4]});}});
  $('saveBt').disabled=false;build();
}).catch(()=>msgLocal(tr('load_err'),false));}
fetchTimeout('/lang',{},45000).then(r=>r.json()).then(d=>{applyLang(d.language);return loadConfig();}).catch(()=>{applyLang();return loadConfig();}).finally(hidePageLoadingOverlay);
</script>
<script src="/native.js"></script>
</body>
</html>
)rawliteral";

static const char WEB_CONFIG_SPORTS_HTML[] PROGMEM = R"rawliteral(
<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>RecalBox DMD - Scores</title>
<link rel="stylesheet" href="/cfg.css?h=@@CFGCSS@@">
<link rel="icon" href="data:,">
<script src="/cfg.js?h=@@CFGJS@@" onerror="try{if(!sessionStorage.cfgR){sessionStorage.cfgR=1;location.reload();}}catch(e){}"></script>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Segoe UI',Tahoma,sans-serif;background:#1a1a2e;color:#eee;padding:16px;max-width:700px;margin:auto}
.btn-row{display:flex;gap:10px;justify-content:center;margin:18px 0;flex-wrap:wrap}
.btn{padding:12px 20px;border:none;border-radius:6px;font-size:13px;font-weight:bold;cursor:pointer}
.btn-resume{background:#2d6a4f;color:#fff}
body{position:relative}
#pageLoadingOverlay{position:fixed;inset:0;background:#1a1a2e;color:#eee;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:16px;font-weight:600;z-index:99999;text-align:center;padding:20px;gap:14px}
#pageLoadingOverlay .pgspin{width:34px;height:34px;border:4px solid #333;border-top-color:#8ab4f8;border-radius:50%;animation:pgspin .8s linear infinite}
@keyframes pgspin{to{transform:rotate(360deg)}}
.lgl{display:flex;align-items:center;gap:8px;font-size:14px;margin:5px 0;cursor:pointer}
.lgl input{flex:0 0 18px;width:18px;height:18px;min-width:0;margin:0}
.chip{display:inline-block;background:#2a2a4a;border:1px solid #556;border-radius:14px;padding:5px 12px;margin:3px 6px 3px 0;cursor:pointer;font-size:14px}
</style>
</head>
<body>
<div id="pageLoadingOverlay"><div class="pgspin"></div><div data-i18n="loading">Chargement en cours...</div></div>
<select id="langSelect" onchange="setLang(this.value)"><option value="fr">FR</option><option value="en">EN</option><option value="es">ES</option></select>
<div class="topnav">
<a href="/" onclick="showPageLoadingOverlay()" data-i18n="nav_home">&#x1F3E0; Accueil</a>
<a href="/config/settings" onclick="showPageLoadingOverlay()" data-i18n="nav_settings">&#x2699; R&eacute;glages</a>
<a href="/config/basic" onclick="showPageLoadingOverlay()" data-i18n="nav_basic">&#x1F4A1; Affichage</a>
<a href="/config/playlist" onclick="showPageLoadingOverlay()" data-i18n="nav_playlist">&#x1F4BF; Playlist</a>
<a href="/config/network" onclick="showPageLoadingOverlay()" data-i18n="nav_network">&#x1F4F6; Wi-Fi</a>
<a href="/config/widgets" onclick="showPageLoadingOverlay()" data-i18n="nav_deco">&#x2728; Widgets &amp; Horloge</a>
<a href="/config/media" onclick="showPageLoadingOverlay()" data-i18n="nav_media">&#x1F4BF; M&eacute;dias</a>
<a href="/config/button" onclick="showPageLoadingOverlay()" data-i18n="nav_button">&#x1F518; Bouton</a>
</div>
<h1 data-i18n="h1">Scores en direct</h1>
<div class="section"><p style="font-size:14px;line-height:1.5" data-i18n="intro"></p></div>
<div class="section"><div style="font-size:14px;color:#ffd146;margin-bottom:6px" data-i18n="lg_t">Comp&eacute;titions</div><div id="lgbox"></div></div>
<div class="section"><div style="font-size:14px;color:#ffd146;margin-bottom:6px" data-i18n="tm_t">&Eacute;quipes favorites</div>
<div id="tmbox" style="font-size:13px;color:#aaa;margin-bottom:8px"></div>
<div class="row"><input id="tin" list="tl" maxlength="5" autocomplete="off" style="max-width:190px;text-transform:uppercase"><datalist id="tl"></datalist><button type="button" class="btn btn-del" style="margin-left:6px;padding:8px 12px" onclick="addTm()" data-i18n="add">Ajouter</button></div>
<div class="hint" id="thint" data-i18n="tm_h"></div>
<label class="lgl" style="margin-top:12px"><input type="checkbox" id="nx" onchange="S.nx=this.checked"><span data-i18n="nx_l">Afficher aussi les prochains matchs</span></label>
</div>
<div class="btn-row">
<button type="button" class="btn btn-save" onclick="saveSp(false)" data-i18n="save">Enregistrer</button>
<button type="button" class="btn btn-del" onclick="saveSp(true)" data-i18n="prev">Aper&ccedil;u</button>
<a class="btn btn-del" href="/config/widgets" onclick="showPageLoadingOverlay()" style="text-decoration:none" data-i18n="back">Retour</a>
<button type="button" class="btn btn-resume" onclick="resumeDmd()" data-i18n="resume">Reprendre DMD</button>
</div>
<div id="msg" class="msg"></div>
<script>
const PAGE_I18N={
fr:{title:'RecalBox DMD - Scores',h1:'Scores en direct',intro:'Choisissez jusqu\'à 3 compétitions et jusqu\'à 4 équipes favorites (sélection nationale ou clubs). Le DMD affiche leurs matchs en cours, terminés depuis moins d\'un jour et à venir. Sans équipe favorite, tous les matchs des compétitions choisies sont affichés. Les scores viennent d\'ESPN et se rafraîchissent chaque minute pendant un match.',lg_t:'Compétitions (3 max)',tm_t:'Équipes favorites (4 max)',ph:'Abréviation (ex. FRA)',add:'Ajouter',tm_h:'Tapez l\'abréviation de 2 à 5 lettres, ou choisissez dans la liste proposée (chargée depuis Internet pour les compétitions cochées).',tm_none:'Aucune équipe : tous les matchs sont affichés.',nx_l:'Afficher aussi les prochains matchs',save:'Enregistrer',prev:'Aperçu',back:'Retour',resume:'Reprendre DMD',saving:'Enregistrement...',save_err:'Erreur d\'enregistrement',load_err:'Erreur de chargement',resumed:'DMD repris',max_lg:'3 compétitions maximum',max_tm:'4 équipes maximum',t_err:'Liste d\'équipes indisponible : saisissez l\'abréviation à la main.'},
en:{title:'RecalBox DMD - Scores',h1:'Live scores',intro:'Pick up to 3 competitions and up to 4 favorite teams (national team or clubs). The DMD shows their live matches, matches finished less than a day ago and upcoming ones. With no favorite team, every match of the chosen competitions is shown. Scores come from ESPN and refresh every minute during a match.',lg_t:'Competitions (3 max)',tm_t:'Favorite teams (4 max)',ph:'Code (e.g. FRA)',add:'Add',tm_h:'Type the 2 to 5 letter code, or pick one from the suggested list (loaded from the Internet for the ticked competitions).',tm_none:'No team: every match is shown.',nx_l:'Also show upcoming matches',save:'Save',prev:'Preview',back:'Back',resume:'Resume DMD',saving:'Saving...',save_err:'Save error',load_err:'Load error',resumed:'DMD resumed',max_lg:'3 competitions maximum',max_tm:'4 teams maximum',t_err:'Team list unavailable: type the code by hand.'},
es:{title:'RecalBox DMD - Marcadores',h1:'Marcadores en directo',intro:'Elija hasta 3 competiciones y hasta 4 equipos favoritos (selección nacional o clubes). El DMD muestra sus partidos en juego, terminados hace menos de un día y próximos. Sin equipo favorito, se muestran todos los partidos de las competiciones elegidas. Los resultados vienen de ESPN y se actualizan cada minuto durante un partido.',lg_t:'Competiciones (máx. 3)',tm_t:'Equipos favoritos (máx. 4)',ph:'Código (p. ej. FRA)',add:'Añadir',tm_h:'Escriba el código de 2 a 5 letras, o elija uno de la lista propuesta (cargada desde Internet para las competiciones marcadas).',tm_none:'Ningún equipo: se muestran todos los partidos.',nx_l:'Mostrar también los próximos partidos',save:'Guardar',prev:'Vista previa',back:'Volver',resume:'Reanudar DMD',saving:'Guardando...',save_err:'Error al guardar',load_err:'Error de carga',resumed:'DMD reanudado',max_lg:'Máximo 3 competiciones',max_tm:'Máximo 4 equipos',t_err:'Lista de equipos no disponible: escriba el código a mano.'}
};
const LG=[["soccer/fifa.world","FIFA World Cup"],["soccer/fifa.friendly","International friendlies"],["soccer/uefa.nations","UEFA Nations League"],["soccer/uefa.euro","UEFA Euro"],["soccer/fifa.worldq.uefa","World Cup qualifiers (Europe)"],["soccer/uefa.champions","UEFA Champions League"],["soccer/fra.1","Ligue 1"],["soccer/eng.1","Premier League"],["soccer/esp.1","LaLiga"],["soccer/ita.1","Serie A"],["soccer/ger.1","Bundesliga"],["basketball/nba","NBA"],["football/nfl","NFL"],["hockey/nhl","NHL"],["baseball/mlb","MLB"],["rugby/180659","Six Nations"]];
let currentLang='fr',S={lg:[],tm:[],nx:true};
function showPageLoadingOverlay(){var el=document.getElementById('pageLoadingOverlay');if(el)el.style.display='flex';}
function hidePageLoadingOverlay(){var el=document.getElementById('pageLoadingOverlay');if(el)el.style.display='none';}
function tr(k){return (PAGE_I18N[currentLang]&&PAGE_I18N[currentLang][k])||(window.CFG_I18N&&CFG_I18N[currentLang]&&CFG_I18N[currentLang][k])||PAGE_I18N.fr[k]||(window.CFG_I18N&&CFG_I18N.fr&&CFG_I18N.fr[k])||k;}
function $(i){return document.getElementById(i);}
function stripAccents(s){return s.normalize('NFD').replace(new RegExp('['+String.fromCharCode(768)+'-'+String.fromCharCode(879)+']','g'),'').replace(/[^ -~]/g,'?');}
function msgLocal(t,ok){const el=$('msg');el.textContent=t;el.className='msg '+(ok?'ok':'err');el.style.display='block';clearTimeout(window._mt);window._mt=setTimeout(()=>{el.style.display='none';},4000);}
function msg(t,ok){msgLocal(t,ok);fetch('/dmd-pause',{method:'POST',body:new URLSearchParams({msg:stripAccents(t),color:ok?'1':'2'}),headers:{'Content-Type':'application/x-www-form-urlencoded'}}).catch(()=>{});}
function buildLg(){
  const b=$('lgbox');b.innerHTML='';
  const all=LG.slice();S.lg.forEach(function(p){if(!all.some(function(x){return x[0]===p;}))all.push([p,p]);});
  all.forEach(function(x){
    const l=document.createElement('label');l.className='lgl';
    const c=document.createElement('input');c.type='checkbox';c.checked=S.lg.indexOf(x[0])>=0;
    c.onchange=function(){const i=S.lg.indexOf(x[0]);if(c.checked){if(S.lg.length>=3){c.checked=false;msgLocal(tr('max_lg'),false);return;}S.lg.push(x[0]);}else if(i>=0)S.lg.splice(i,1);loadTeams();};
    l.appendChild(c);l.appendChild(document.createTextNode(x[1]));b.appendChild(l);
  });
}
function buildTm(){
  const b=$('tmbox');b.innerHTML='';
  if(!S.tm.length){b.textContent=tr('tm_none');return;}
  S.tm.forEach(function(a,i){const s=document.createElement('span');s.className='chip';s.textContent=a+' ✕';s.onclick=function(){S.tm.splice(i,1);buildTm();};b.appendChild(s);});
}
function addTm(){
  const v=$('tin').value.toUpperCase().replace(/[^A-Z0-9]/g,'').substring(0,5);
  if(v.length<2)return;
  if(S.tm.indexOf(v)>=0){$('tin').value='';return;}
  if(S.tm.length>=4){msgLocal(tr('max_tm'),false);return;}
  S.tm.push(v);$('tin').value='';buildTm();
}
function loadTeams(){
  const dl=$('tl');dl.innerHTML='';$('thint').textContent=tr('tm_h');
  S.lg.forEach(function(p){
    fetch('/sports-teams?l='+encodeURIComponent(p)).then(function(r){if(!r.ok)throw 0;return r.text();}).then(function(x){
      x.split('\n').forEach(function(l){const k=l.indexOf('|');if(k<1)return;const o=document.createElement('option');o.value=l.substring(0,k);o.textContent=l.substring(k+1);dl.appendChild(o);});
    }).catch(function(){$('thint').textContent=tr('t_err');});
  });
}
function render(){document.documentElement.lang=currentLang;document.title=tr('title');document.querySelectorAll('[data-i18n]').forEach(function(el){el.innerHTML=tr(el.dataset.i18n);});$('tin').placeholder=tr('ph');$('langSelect').value=currentLang;buildLg();buildTm();$('nx').checked=S.nx;}
function applyLang(backend){
  const s=localStorage.getItem('dmd_lang');
  if(s&&PAGE_I18N[s])currentLang=s;else if(backend&&PAGE_I18N[backend])currentLang=backend;else{const n=(navigator.language||'').substring(0,2);currentLang=PAGE_I18N[n]?n:'fr';}
  render();
}
function setLang(c){localStorage.setItem('dmd_lang',c);applyLang();fetch('/save-language',{method:'POST',body:'language='+c,headers:{'Content-Type':'application/x-www-form-urlencoded'}}).catch(function(){});}
function saveSp(prev){
  msg(tr('saving'),true);
  const p=new URLSearchParams();
  p.set('sports_leagues',S.lg.join(','));p.set('sports_teams',S.tm.join(','));p.set('sports_next',S.nx?'1':'0');
  fetch('/save',{method:'POST',body:wdBodyAll(p),headers:{'Content-Type':'application/x-www-form-urlencoded'}}).then(r=>r.text()).then(x=>{
    const ok=x.includes('OK');msg(ok?tr('saving'):x,ok);
    if(ok){wdClearAll();if(prev)fetch('/clock-preview',{method:'POST',body:'theme=w11',headers:{'Content-Type':'application/x-www-form-urlencoded'}}).catch(function(){});}
  }).catch(()=>msgLocal(tr('save_err'),false));
}
function resumeDmd(){fetch('/dmd-resume',{method:'POST'}).then(()=>msgLocal(tr('resumed'),true)).catch(()=>msgLocal(tr('save_err'),false));}
function fetchTimeout(u,o,ms){const c=new AbortController();const t=setTimeout(()=>c.abort(),ms);return fetch(u,Object.assign({},o,{signal:c.signal})).finally(()=>clearTimeout(t));}
function loadConfig(){return fetchTimeout('/load',{},45000).catch(()=>fetchTimeout('/load',{},45000)).then(r=>r.json()).then(d=>{
  S.lg=(d.sports_leagues||'').split(',').filter(Boolean);S.tm=(d.sports_teams||'').split(',').filter(Boolean);S.nx=d.sports_next!=='0';
  render();loadTeams();
}).catch(()=>msgLocal(tr('load_err'),false));}
fetchTimeout('/lang',{},45000).then(r=>r.json()).then(d=>{applyLang(d.language);return loadConfig();}).catch(()=>{applyLang();return loadConfig();}).finally(hidePageLoadingOverlay);
window.addEventListener('pagehide',function(){try{navigator.sendBeacon('/clock-preview',new Blob(['theme=stop'],{type:'application/x-www-form-urlencoded'}));}catch(e){}});
</script>
<script src="/native.js"></script>
</body>
</html>
)rawliteral";

static const char WEB_CONFIG_CLOCKCOLORS_HTML[] PROGMEM = R"rawliteral(
<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>RecalBox DMD - Couleurs des horloges</title>
<link rel="stylesheet" href="/cfg.css?h=@@CFGCSS@@">
<link rel="icon" href="data:,">
<script src="/cfg.js?h=@@CFGJS@@" onerror="try{if(!sessionStorage.cfgR){sessionStorage.cfgR=1;location.reload();}}catch(e){}"></script>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Segoe UI',Tahoma,sans-serif;background:#1a1a2e;color:#eee;padding:16px;max-width:700px;margin:auto}
.btn-row{display:flex;gap:10px;justify-content:center;margin:18px 0;flex-wrap:wrap}
.btn{padding:12px 20px;border:none;border-radius:6px;font-size:13px;font-weight:bold;cursor:pointer}
.btn-resume{background:#2d6a4f;color:#fff}
body{position:relative}
#pageLoadingOverlay{position:fixed;inset:0;background:#1a1a2e;color:#eee;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:16px;font-weight:600;z-index:99999;text-align:center;padding:20px;gap:14px}
#pageLoadingOverlay .pgspin{width:34px;height:34px;border:4px solid #333;border-top-color:#8ab4f8;border-radius:50%;animation:pgspin .8s linear infinite}
@keyframes pgspin{to{transform:rotate(360deg)}}
</style>
</head>
<body>
<div id="pageLoadingOverlay"><div class="pgspin"></div><div data-i18n="loading">Chargement en cours...</div></div>
<select id="langSelect" onchange="setLang(this.value)"><option value="fr">FR</option><option value="en">EN</option><option value="es">ES</option></select>
<div class="topnav">
<a href="/" onclick="showPageLoadingOverlay()" data-i18n="nav_home">&#x1F3E0; Accueil</a>
<a href="/config/settings" onclick="showPageLoadingOverlay()" data-i18n="nav_settings">&#x2699; R&eacute;glages</a>
<a href="/config/basic" onclick="showPageLoadingOverlay()" data-i18n="nav_basic">&#x1F4A1; Affichage</a>
<a href="/config/playlist" onclick="showPageLoadingOverlay()" data-i18n="nav_playlist">&#x1F4BF; Playlist</a>
<a href="/config/network" onclick="showPageLoadingOverlay()" data-i18n="nav_network">&#x1F4F6; Wi-Fi</a>
<a href="/config/widgets" onclick="showPageLoadingOverlay()" data-i18n="nav_deco">&#x2728; Widgets &amp; Horloge</a>
<a href="/config/media" onclick="showPageLoadingOverlay()" data-i18n="nav_media">&#x1F4BF; M&eacute;dias</a>
<a href="/config/button" onclick="showPageLoadingOverlay()" data-i18n="nav_button">&#x1F518; Bouton</a>
</div>
<h1 data-i18n="h1">Couleurs des horloges</h1>
<div class="section"><p style="font-size:14px;line-height:1.5" data-i18n="intro"></p></div>
<div class="section" id="rows"></div>
<div class="btn-row">
<button type="button" class="btn btn-save" onclick="saveC()" data-i18n="save">Enregistrer</button>
<a class="btn btn-del" href="/config/clock" onclick="showPageLoadingOverlay()" style="text-decoration:none" data-i18n="back">Retour</a>
<button type="button" class="btn btn-resume" onclick="resumeDmd()" data-i18n="resume">Reprendre DMD</button>
</div>
<div id="msg" class="msg"></div>
<script>
const PAGE_I18N={
fr:{title:'RecalBox DMD - Couleurs des horloges',h1:'Couleurs des horloges',intro:'Pour chaque thème : couleur de l\'animation de fond et couleur des chiffres. « Auto » garde les couleurs d\'origine. Le DMD affiche le thème en direct pendant que vous changez les couleurs ; « Enregistrer » les conserve.',th_theme:'Thème',th_anim:'Animation',th_digit:'Chiffres',auto:'Auto',prev:'Aperçu',na:'-',t4:'Néon (chiffres ; les deux-points prennent la couleur complémentaire)',t5:'Plasma',t6:'Vie',t7:'Étoiles',t8:'Pluie',back:'Retour à l\'horloge',load_err:'Impossible de charger la config'},
en:{title:'RecalBox DMD - Clock colors',h1:'Clock colors',intro:'For each theme: background animation color and digit color. « Auto » keeps the original colors. The DMD shows the theme live while you change colors; « Save » keeps them.',th_theme:'Theme',th_anim:'Animation',th_digit:'Digits',auto:'Auto',prev:'Preview',na:'-',t4:'Neon (digits; the colon takes the complementary color)',t5:'Plasma',t6:'Life',t7:'Stars',t8:'Rain',back:'Back to the clock',load_err:'Unable to load config'},
es:{title:'RecalBox DMD - Colores del reloj',h1:'Colores del reloj',intro:'Para cada tema: color de la animación de fondo y color de los dígitos. « Auto » conserva los colores originales. El DMD muestra el tema en directo mientras cambia los colores; « Guardar » los conserva.',th_theme:'Tema',th_anim:'Animación',th_digit:'Dígitos',auto:'Auto',prev:'Vista previa',na:'-',t4:'Neón (dígitos; los dos puntos toman el color complementario)',t5:'Plasma',t6:'Vida',t7:'Estrellas',t8:'Lluvia',back:'Volver al reloj',load_err:'No se pudo cargar la configuración'}
};
// id du theme, emplacement (slot 0..3 pour les themes ambiants, -1 = Neon), couleurs d'origine proposees dans les selecteurs
const ROWS=[{id:4,slot:-1,a:null,d:'#ff2878'},{id:5,slot:0,a:'#ff40a0',d:'#ffffff'},{id:6,slot:1,a:'#00be3c',d:'#ffffff'},{id:7,slot:2,a:'#ffffff',d:'#ffe678'},{id:8,slot:3,a:'#00c828',d:'#c8ffc8'}];
let currentLang='fr',S=[],loaded=false;
function showPageLoadingOverlay(){var el=document.getElementById('pageLoadingOverlay');if(el)el.style.display='flex';}
function hidePageLoadingOverlay(){var el=document.getElementById('pageLoadingOverlay');if(el)el.style.display='none';}
function tr(k){return (PAGE_I18N[currentLang]&&PAGE_I18N[currentLang][k])||(window.CFG_I18N&&CFG_I18N[currentLang]&&CFG_I18N[currentLang][k])||PAGE_I18N.fr[k]||(window.CFG_I18N&&CFG_I18N.fr&&CFG_I18N.fr[k])||k;}
function $(i){return document.getElementById(i);}
function stripAccents(s){return s.normalize('NFD').replace(new RegExp('['+String.fromCharCode(768)+'-'+String.fromCharCode(879)+']','g'),'').replace(/[^ -~]/g,'?');}
function msgLocal(t,ok){const el=$('msg');el.textContent=t;el.className='msg '+(ok?'ok':'err');el.style.display='block';clearTimeout(window._mt);window._mt=setTimeout(()=>{el.style.display='none';},4000);}
function msg(t,ok){msgLocal(t,ok);fetch('/dmd-pause',{method:'POST',body:new URLSearchParams({msg:stripAccents(t),color:ok?'1':'2'}),headers:{'Content-Type':'application/x-www-form-urlencoded'}}).catch(()=>{});}
function post(u,p){return fetch(u,{method:'POST',body:new URLSearchParams(p),headers:{'Content-Type':'application/x-www-form-urlencoded'}}).catch(function(){});}
function push(i){const r=ROWS[i],s=S[i];
  if(r.slot<0)post('/clock-color',{n:s.dOn?s.d:''});
  else post('/clock-color',{slot:r.slot,a:s.aOn?s.a:'',d:s.dOn?s.d:''});}
function preview(i){post('/clock-preview',{theme:String(ROWS[i].id)});}
function live(i){push(i);if(!S[i].shown){S[i].shown=true;S.forEach(function(x,k){if(k!==i)x.shown=false;});}
  setTimeout(function(){preview(i);},120);}
function build(){
  const box=$('rows');box.innerHTML='';
  ROWS.forEach(function(r,i){
    const s=S[i];
    const row=document.createElement('div');row.className='row';row.style.cssText='flex-wrap:wrap;gap:6px';
    const nm=document.createElement('div');nm.style.cssText='flex:1 1 100%;font-size:14px;color:#ffd146';nm.textContent=tr('t'+r.id);row.appendChild(nm);
    function pick(lbl,on,col,defC,setOn,setCol){
      const wrap=document.createElement('label');wrap.style.cssText='display:inline-flex;align-items:center;gap:6px;flex:0 0 auto;margin-right:12px;color:#eee';
      const t=document.createElement('span');t.textContent=lbl;t.style.cssText='font-size:13px;color:#aaa;min-width:70px';wrap.appendChild(t);
      const cb=document.createElement('input');cb.type='checkbox';cb.checked=!on;cb.style.cssText='flex:0 0 18px;width:18px;height:18px;min-width:0';
      const ci=document.createElement('input');ci.type='color';ci.value=col||defC;ci.style.cssText='flex:0 0 46px;min-width:0;height:30px;padding:2px;opacity:'+(on?'1':'.45');
      cb.onchange=function(){setOn(!cb.checked);ci.style.opacity=cb.checked?'.45':'1';live(i);};
      const autoOff=function(){if(cb.checked){cb.checked=false;setOn(true);ci.style.opacity='1';}};   /* v352 : cliquer sur une couleur desactive le mode « Auto » */
      ci.addEventListener('click',function(){autoOff();live(i);});
      ci.oninput=function(){autoOff();setCol(ci.value);live(i);};
      const au=document.createElement('span');au.textContent=tr('auto');au.style.cssText='font-size:12px;color:#aaa';
      wrap.appendChild(cb);wrap.appendChild(au);wrap.appendChild(ci);return wrap;}
    if(r.a!==null)row.appendChild(pick(tr('th_anim'),s.aOn,s.a,r.a,function(v){s.aOn=v;},function(v){s.a=v;}));
    row.appendChild(pick(tr('th_digit'),s.dOn,s.d,r.d,function(v){s.dOn=v;},function(v){s.d=v;}));
    const pv=document.createElement('button');pv.type='button';pv.className='btn btn-del';pv.style.cssText='padding:6px 12px;margin-left:auto';pv.textContent=tr('prev');pv.onclick=function(){push(i);preview(i);};row.appendChild(pv);
    box.appendChild(row);
  });
}
function render(){document.documentElement.lang=currentLang;document.title=tr('title');document.querySelectorAll('[data-i18n]').forEach(function(el){el.innerHTML=tr(el.dataset.i18n);});$('langSelect').value=currentLang;if(loaded)build();}
function applyLang(backend){
  const s=localStorage.getItem('dmd_lang');
  if(s&&PAGE_I18N[s])currentLang=s;else if(backend&&PAGE_I18N[backend])currentLang=backend;else{const n=(navigator.language||'').substring(0,2);currentLang=PAGE_I18N[n]?n:'fr';}
  render();
}
function setLang(c){localStorage.setItem('dmd_lang',c);applyLang();fetch('/save-language',{method:'POST',body:'language='+c,headers:{'Content-Type':'application/x-www-form-urlencoded'}}).catch(function(){});}
function cMap(){const p=new URLSearchParams();ROWS.forEach(function(r,i){const s=S[i];
    if(r.slot<0){p.set('clock_neon_color_enabled',s.dOn?'1':'0');p.set('clock_neon_color',s.d||r.d);}
    else{p.set('clk_anim_'+r.slot,s.aOn?s.a:'');p.set('clk_digit_'+r.slot,s.dOn?s.d:'');}});return p;}
var Cbase={},_cLoaded=false;
function cDraft(){if(!_cLoaded)return;const o={},del=[];cMap().forEach(function(v,k){if(v!==Cbase[k])o[k]=v;else del.push(k);});wdPatch(o,del);}   /* v352 : brouillon partage */
['input','change','click'].forEach(function(ev){document.addEventListener(ev,function(){setTimeout(cDraft,0);});});
function saveC(){
  msg(tr('saving'),true);
  const p=cMap();
  fetch('/save',{method:'POST',body:wdBodyAll(p),headers:{'Content-Type':'application/x-www-form-urlencoded'}}).then(r=>r.text()).then(x=>{const ok=x.includes('OK');msg(ok?tr('saving'):x,ok);if(ok)wdClearAll();}).catch(()=>msgLocal(tr('save_err'),false));
}
function resumeDmd(){fetch('/dmd-resume',{method:'POST'}).then(()=>msgLocal(tr('resumed'),true)).catch(()=>msgLocal(tr('save_err'),false));}
function stopPrev(){try{navigator.sendBeacon('/clock-preview',new Blob(['theme=stop'],{type:'application/x-www-form-urlencoded'}));}catch(e){}}
window.addEventListener('pagehide',stopPrev);
function fetchTimeout(u,o,ms){const c=new AbortController();const t=setTimeout(()=>c.abort(),ms);return fetch(u,Object.assign({},o,{signal:c.signal})).finally(()=>clearTimeout(t));}
function loadConfig(){return fetchTimeout('/load',{},45000).catch(()=>fetchTimeout('/load',{},45000)).then(r=>r.json()).then(d=>{
  S=ROWS.map(function(r){
    if(r.slot<0)return{aOn:false,a:'',dOn:d.clock_neon_color_enabled==='1',d:(d.clock_neon_color&&d.clock_neon_color[0]==='#')?d.clock_neon_color:r.d};
    const a=d['clk_anim_'+r.slot]||'',g=d['clk_digit_'+r.slot]||'';
    return{aOn:a!=='',a:a||r.a||'#ffffff',dOn:g!=='',d:g||r.d};});
  Cbase={};cMap().forEach(function(v,k){Cbase[k]=v;});const dr=wdGet();   /* v352 : saisies non enregistrees restaurees */
  ROWS.forEach(function(r,i){const s=S[i];if(r.slot<0){if(dr.clock_neon_color_enabled!==undefined)s.dOn=dr.clock_neon_color_enabled==='1';if(dr.clock_neon_color)s.d=dr.clock_neon_color;}else{const a=dr['clk_anim_'+r.slot],g=dr['clk_digit_'+r.slot];if(a!==undefined){s.aOn=a!=='';if(a)s.a=a;}if(g!==undefined){s.dOn=g!=='';if(g)s.d=g;}}});
  _cLoaded=true;loaded=true;build();
}).catch(()=>msgLocal(tr('load_err'),false));}
fetchTimeout('/lang',{},45000).then(r=>r.json()).then(d=>{applyLang(d.language);return loadConfig();}).catch(()=>{applyLang();return loadConfig();}).finally(hidePageLoadingOverlay);
</script>
<script src="/native.js"></script>
</body>
</html>
)rawliteral";


static const char WEB_CONFIG_QUOTES_HTML[] PROGMEM = R"rawliteral(
<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>RecalBox DMD - Citations</title>
<link rel="stylesheet" href="/cfg.css?h=@@CFGCSS@@">
<link rel="icon" href="data:,">
<script src="/cfg.js?h=@@CFGJS@@" onerror="try{if(!sessionStorage.cfgR){sessionStorage.cfgR=1;location.reload();}}catch(e){}"></script>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Segoe UI',Tahoma,sans-serif;background:#1a1a2e;color:#eee;padding:16px;max-width:700px;margin:auto}
.btn-row{display:flex;gap:10px;justify-content:center;margin:18px 0;flex-wrap:wrap}
.btn{padding:12px 20px;border:none;border-radius:6px;font-size:13px;font-weight:bold;cursor:pointer}
.btn-resume{background:#2d6a4f;color:#fff}
body{position:relative}
#pageLoadingOverlay{position:fixed;inset:0;background:#1a1a2e;color:#eee;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:16px;font-weight:600;z-index:99999;text-align:center;padding:20px;gap:14px}
#pageLoadingOverlay .pgspin{width:34px;height:34px;border:4px solid #333;border-top-color:#8ab4f8;border-radius:50%;animation:pgspin .8s linear infinite}
@keyframes pgspin{to{transform:rotate(360deg)}}
</style>
</head>
<body>
<div id="pageLoadingOverlay"><div class="pgspin"></div><div data-i18n="loading">Chargement en cours...</div></div>
<select id="langSelect" onchange="setLang(this.value)"><option value="fr">FR</option><option value="en">EN</option><option value="es">ES</option></select>
<div class="topnav">
<a href="/" onclick="showPageLoadingOverlay()" data-i18n="nav_home">&#x1F3E0; Accueil</a>
<a href="/config/settings" onclick="showPageLoadingOverlay()" data-i18n="nav_settings">&#x2699; R&eacute;glages</a>
<a href="/config/basic" onclick="showPageLoadingOverlay()" data-i18n="nav_basic">&#x1F4A1; Affichage</a>
<a href="/config/playlist" onclick="showPageLoadingOverlay()" data-i18n="nav_playlist">&#x1F4BF; Playlist</a>
<a href="/config/network" onclick="showPageLoadingOverlay()" data-i18n="nav_network">&#x1F4F6; Wi-Fi</a>
<a href="/config/widgets" onclick="showPageLoadingOverlay()" data-i18n="nav_deco">&#x2728; Widgets &amp; Horloge</a>
<a href="/config/media" onclick="showPageLoadingOverlay()" data-i18n="nav_media">&#x1F4BF; M&eacute;dias</a>
<a href="/config/button" onclick="showPageLoadingOverlay()" data-i18n="nav_button">&#x1F518; Bouton</a>
</div>
<h1 data-i18n="h1">Citations</h1>
<div class="section"><p style="font-size:14px;line-height:1.5" data-i18n="intro"></p></div>
<div class="section">
<div style="font-size:13px;color:#8ab4f8;margin-bottom:6px" data-i18n="lbl_themes">Thèmes</div>
<div id="tlist"></div>
<div class="btn-row" style="margin:10px 0 0"><button type="button" class="btn btn-del" onclick="restore()" data-i18n="btn_restore">Restaurer</button></div>
</div>
<div class="section">
<div class="row"><label for="qname" data-i18n="lbl_name">Nom</label><input id="qname" type="text" maxlength="24" oninput="count()"></div>
<div class="row"><label data-i18n="lbl_text">Citations</label><textarea id="qtext" rows="10" style="flex:1;min-width:200px;padding:8px 10px;border:1px solid #333;border-radius:4px;background:#0f3460;color:#eee;font-size:14px;font-family:inherit" oninput="count()"></textarea></div>
<div class="row"><label></label><span id="qcount" style="font-size:12px;color:#aaa"></span><button type="button" class="btn btn-del" style="margin-left:auto;padding:8px 12px" onclick="$('qfile').click()" data-i18n="btn_import">Importer</button><button type="button" class="btn btn-save" style="margin-left:6px;padding:8px 12px" onclick="saveQ()" data-i18n="save">Enregistrer</button><input id="qfile" type="file" accept=".txt,text/plain" style="display:none" onchange="pickFile(event)"></div>
</div>
<div class="btn-row">
<button type="button" class="btn btn-save" onclick="saveQ()" data-i18n="save">Enregistrer</button>
<a class="btn btn-del" href="/config/widgets" onclick="showPageLoadingOverlay()" style="text-decoration:none" data-i18n="back">Retour</a>
<button type="button" class="btn btn-resume" onclick="resumeDmd()" data-i18n="resume">Reprendre DMD</button>
</div>
<div id="msg" class="msg"></div>
<script>
const PAGE_I18N={
fr:{title:'RecalBox DMD - Citations',h1:'Citations',intro:'Chaque thème est un fichier texte : une citation par ligne. « texte | auteur » affiche l\'auteur ; si le texte finit par « ? », la suite est une réponse révélée après une pause (devinette). Les accents sont convertis (la police n\'en a pas). Vous pouvez aussi déposer des fichiers .txt dans /widgets/quotes/<langue>/ sur la carte SD.',lbl_themes:'Thèmes de la langue',q_by:'par',q_ent:'entrées',none:'Aucun thème.',edit:'Modifier',delb:'Supprimer',del_confirm:'Supprimer le thème « {n} » ?',lbl_name:'Nom du thème',ph_name:'ex. blagues',lbl_text:'Citations (une par ligne)',lines:'citation(s)',btn_import:'Importer un fichier .txt',btn_restore:'Restaurer les thèmes d\'origine',restore_confirm:'Réécrire les thèmes d\'origine (les fichiers du même nom seront remplacés) ?',need_name:'Donnez un nom au thème.',too_big:'Texte trop long (64 Ko maximum).',empty:'Aucune citation à enregistrer.',saved_ok:'Thème enregistré',back:'Retour aux widgets',load_err:'Impossible de charger'},
en:{title:'RecalBox DMD - Quotes',h1:'Quotes',intro:'Each theme is a text file: one quote per line. « text | author » shows the author; if the text ends with « ? », the rest is an answer revealed after a pause (riddle). Accents are converted (the font has none). You can also drop .txt files into /widgets/quotes/<language>/ on the SD card.',lbl_themes:'Themes for this language',q_by:'by',q_ent:'entries',none:'No theme.',edit:'Edit',delb:'Delete',del_confirm:'Delete theme « {n} »?',lbl_name:'Theme name',ph_name:'e.g. jokes',lbl_text:'Quotes (one per line)',lines:'quote(s)',btn_import:'Import a .txt file',btn_restore:'Restore the original themes',restore_confirm:'Rewrite the original themes (files with the same name will be replaced)?',need_name:'Give the theme a name.',too_big:'Text too long (64 KB maximum).',empty:'No quote to save.',saved_ok:'Theme saved',back:'Back to widgets',load_err:'Unable to load'},
es:{title:'RecalBox DMD - Citas',h1:'Citas',intro:'Cada tema es un archivo de texto: una cita por línea. « texto | autor » muestra el autor; si el texto termina en « ? », lo que sigue es una respuesta revelada tras una pausa (adivinanza). Los acentos se convierten (la fuente no los tiene). También puede copiar archivos .txt en /widgets/quotes/<idioma>/ de la tarjeta SD.',lbl_themes:'Temas del idioma',q_by:'por',q_ent:'entradas',none:'Ningún tema.',edit:'Editar',delb:'Borrar',del_confirm:'¿Borrar el tema « {n} »?',lbl_name:'Nombre del tema',ph_name:'p. ej. chistes',lbl_text:'Citas (una por línea)',lines:'cita(s)',btn_import:'Importar un archivo .txt',btn_restore:'Restaurar los temas de origen',restore_confirm:'¿Reescribir los temas de origen (se reemplazarán los archivos del mismo nombre)?',need_name:'Dé un nombre al tema.',too_big:'Texto demasiado largo (64 KB máximo).',empty:'Ninguna cita que guardar.',saved_ok:'Tema guardado',back:'Volver a los widgets',load_err:'No se pudo cargar'}
};
let currentLang='fr';
function showPageLoadingOverlay(){var el=document.getElementById('pageLoadingOverlay');if(el)el.style.display='flex';}
function hidePageLoadingOverlay(){var el=document.getElementById('pageLoadingOverlay');if(el)el.style.display='none';}
function tr(k){return (PAGE_I18N[currentLang]&&PAGE_I18N[currentLang][k])||(window.CFG_I18N&&CFG_I18N[currentLang]&&CFG_I18N[currentLang][k])||PAGE_I18N.fr[k]||(window.CFG_I18N&&CFG_I18N.fr&&CFG_I18N.fr[k])||k;}
function $(i){return document.getElementById(i);}
function stripAccents(s){return s.normalize('NFD').replace(new RegExp('['+String.fromCharCode(768)+'-'+String.fromCharCode(879)+']','g'),'').replace(/[^ -~]/g,'?');}
function ascii(s){return stripAccents(s.replace(/[\u2018\u2019]/g,"'").replace(/[\u2013\u2014]/g,'-').replace(/[\u201C\u201D\u00AB\u00BB]/g,'"').replace(/\u0153/g,'oe').replace(/\u0152/g,'OE'));}
function slug(s){return stripAccents(s).toLowerCase().replace(/[^a-z0-9_ -]/g,'').trim().replace(/ +/g,'-').substring(0,24);}
function msgLocal(t,ok){const el=$('msg');el.textContent=t;el.className='msg '+(ok?'ok':'err');el.style.display='block';clearTimeout(window._mt);window._mt=setTimeout(()=>{el.style.display='none';},4000);}
function msg(t,ok){msgLocal(t,ok);fetch('/dmd-pause',{method:'POST',body:new URLSearchParams({msg:stripAccents(t),color:ok?'1':'2'}),headers:{'Content-Type':'application/x-www-form-urlencoded'}}).catch(()=>{});}
function count(){const nm=slug($('qname').value);const n=$('qtext').value.split(/\r?\n/).filter(function(l){const x=l.trim();return x&&x[0]!=='#';}).length;$('qcount').textContent=n+' '+tr('lines')+(nm?' - '+nm:'');}
function refresh(){
  fetch('/quotes-list?lang='+currentLang).then(r=>r.json()).then(function(L){
    const box=$('tlist');box.innerHTML='';
    if(!L.length){box.textContent=tr('none');return;}
    L.forEach(function(x){
      const r=document.createElement('div');r.className='row';
      const s=document.createElement('span');s.style.cssText='flex:1;font-size:14px';s.textContent=x.n+'  ('+(x.l?x.l+' '+tr('q_ent')+', ':'')+Math.max(1,Math.round(x.s/1024))+' Ko)'+(x.a?'  \u00B7 '+tr('q_by')+' '+x.a:'');r.appendChild(s);
      const e=document.createElement('button');e.type='button';e.className='btn btn-del';e.style.cssText='padding:6px 10px;margin-left:6px';e.textContent=tr('edit');e.onclick=function(){edit(x.n);};r.appendChild(e);
      const d=document.createElement('button');d.type='button';d.className='btn btn-reboot';d.style.cssText='padding:6px 10px;margin-left:6px';d.textContent=tr('delb');d.onclick=function(){del(x.n);};r.appendChild(d);
      box.appendChild(r);
    });
  }).catch(function(){$('tlist').textContent=tr('load_err');});
}
function edit(n){fetch('/quotes-get?lang='+currentLang+'&name='+encodeURIComponent(n)).then(r=>r.text()).then(function(t){$('qname').value=n;$('qtext').value=t;count();window.scrollTo(0,document.body.scrollHeight);}).catch(function(){msgLocal(tr('load_err'),false);});}
function del(n){if(!confirm(tr('del_confirm').replace('{n}',n)))return;fetch('/quotes-delete',{method:'POST',body:new URLSearchParams({lang:currentLang,name:n}),headers:{'Content-Type':'application/x-www-form-urlencoded'}}).then(refresh).catch(function(){msgLocal(tr('save_err'),false);});}
function restore(){if(!confirm(tr('restore_confirm')))return;fetch('/quotes-restore',{method:'POST',body:new URLSearchParams({lang:currentLang}),headers:{'Content-Type':'application/x-www-form-urlencoded'}}).then(r=>r.text()).then(function(x){msgLocal(x.indexOf('OK')===0?tr('saved_ok'):x,x.indexOf('OK')===0);refresh();}).catch(function(){msgLocal(tr('save_err'),false);});}
function pickFile(ev){const f=ev.target.files[0];if(!f)return;const r=new FileReader();r.onload=function(){$('qtext').value=r.result;if(!$('qname').value)$('qname').value=slug(f.name.replace(/\.txt$/i,''));count();};r.readAsText(f);ev.target.value='';}
function saveQ(){
  const name=slug($('qname').value);if(!name){msgLocal(tr('need_name'),false);return;}
  const lines=$('qtext').value.split(/\r?\n/).map(function(l){return ascii(l).trim().substring(0,300);}).filter(function(l){return l.length>0;});
  if(!lines.length){msgLocal(tr('empty'),false);return;}
  const body=lines.join('\n')+'\n';if(body.length>65000){msgLocal(tr('too_big'),false);return;}
  msg(tr('saving'),true);
  const fd=new FormData();fd.append('kind','quote');fd.append('lang',currentLang);fd.append('dir',name);fd.append('file',new Blob([body],{type:'text/plain'}),name+'.txt');
  fetch('/upload',{method:'POST',body:fd}).then(r=>r.json()).then(function(j){const ok=j&&j.ok>0;msg(ok?tr('saved_ok'):tr('save_err'),ok);$('qname').value=name;refresh();}).catch(function(){msgLocal(tr('save_err'),false);});
}
function resumeDmd(){fetch('/dmd-resume',{method:'POST'}).then(()=>msgLocal(tr('resumed'),true)).catch(()=>msgLocal(tr('save_err'),false));}
function render(){document.documentElement.lang=currentLang;document.title=tr('title');document.querySelectorAll('[data-i18n]').forEach(function(el){el.innerHTML=tr(el.dataset.i18n);});$('langSelect').value=currentLang;$('qname').placeholder=tr('ph_name');count();refresh();}
function applyLang(backend){
  const s=localStorage.getItem('dmd_lang');
  if(s&&PAGE_I18N[s])currentLang=s;else if(backend&&PAGE_I18N[backend])currentLang=backend;else{const n=(navigator.language||'').substring(0,2);currentLang=PAGE_I18N[n]?n:'fr';}
  render();
}
function setLang(c){localStorage.setItem('dmd_lang',c);$('qname').value='';$('qtext').value='';applyLang();fetch('/save-language',{method:'POST',body:'language='+c,headers:{'Content-Type':'application/x-www-form-urlencoded'}}).catch(function(){});}
function fetchTimeout(u,o,ms){const c=new AbortController();const t=setTimeout(()=>c.abort(),ms);return fetch(u,Object.assign({},o,{signal:c.signal})).finally(()=>clearTimeout(t));}
fetchTimeout('/lang',{},45000).then(r=>r.json()).then(d=>{applyLang(d.language);}).catch(()=>{applyLang();}).finally(hidePageLoadingOverlay);
</script>
<script src="/native.js"></script>
</body>
</html>
)rawliteral";






static const char WEB_CONFIG_MEDIA_HTML[] PROGMEM = R"rawliteral(
<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>RecalBox DMD - Médias</title>
<link rel="stylesheet" href="/cfg.css?h=@@CFGCSS@@">
<link rel="icon" href="data:,">
<script src="/cfg.js?h=@@CFGJS@@" onerror="try{if(!sessionStorage.cfgR){sessionStorage.cfgR=1;location.reload();}}catch(e){}"></script>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Segoe UI',Tahoma,sans-serif;background:#1a1a2e;color:#eee;padding:16px;max-width:700px;margin:auto}
h2{color:#8ab4f8;font-size:15px;margin:0 0 10px;border-left:3px solid #8ab4f8;padding-left:8px}
.desc{font-size:12px;color:#aaa;margin-bottom:8px}
.dirs{margin:8px 0;max-height:220px;overflow-y:auto}
.dirs label{display:flex;align-items:center;gap:8px;font-size:14px;padding:3px 0}
.dirs label span.name{flex:1}
.mini-row{display:flex;gap:8px;margin-bottom:8px}
.mini-btn{padding:4px 10px;border:none;border-radius:4px;background:#1a6b9e;color:#fff;font-size:11px;cursor:pointer}
.upload-row{display:flex;gap:6px;flex-wrap:wrap;margin:10px 0}
.upload-row select,.upload-row input{flex:1;min-width:110px;padding:8px 10px;border:1px solid #333;border-radius:4px;background:#0f3460;color:#eee;font-size:14px}
.btn-row{display:flex;gap:10px;justify-content:center;margin:14px 0;flex-wrap:wrap}
.btn{padding:10px 18px;border:none;border-radius:6px;font-size:13px;font-weight:bold;cursor:pointer}
.btn-upload{background:#1a6b9e;color:#fff}
.btn-resume{background:#0f766e;color:#fff}
.btn-stop{background:#c0392b;color:#fff}
.progress{height:4px;background:#333;border-radius:2px;margin:8px 0;display:none}
.progress-bar{height:4px;background:#52b788;border-radius:2px;width:0%}
body{position:relative}
#pageLoadingOverlay{position:fixed;inset:0;background:#1a1a2e;color:#eee;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:16px;font-weight:600;z-index:99999;text-align:center;padding:20px;gap:14px}
#pageLoadingOverlay .pgspin{width:34px;height:34px;border:4px solid #333;border-top-color:#8ab4f8;border-radius:50%;animation:pgspin .8s linear infinite}
@keyframes pgspin{to{transform:rotate(360deg)}}
</style>
</head>
<body>
<div id="pageLoadingOverlay"><div class="pgspin"></div><div data-i18n="loading_text">Chargement en cours...</div></div>
<select id="langSelect" onchange="setLang(this.value)"><option value="fr">FR</option><option value="en">EN</option><option value="es">ES</option></select>
<span id="helpLink" onclick="showHelpModal()" data-i18n="help_link">Aide</span>
<div id="helpBackdrop" class="help-backdrop" onclick="if(event.target===this)closeHelpModal()">
<div class="help-box">
<button class="help-close" onclick="closeHelpModal()">&times;</button>
<h2 data-i18n="help_title">Bienvenue</h2>
<p data-i18n="help_intro"></p>
<h3 data-i18n="help_checklist_title"></h3>
<ul>
<li data-i18n="help_check_ip"></li>
<li data-i18n="help_check_playlist"></li>
<li data-i18n="help_check_wifi"></li>
</ul>
<p id="helpUrlReminder"></p>
<h3 data-i18n="help_features_title"></h3>
<ul>
<li data-i18n="help_feat_playlists"></li>
<li data-i18n="help_feat_clock"></li>
<li data-i18n="help_feat_display"></li>
<li data-i18n="help_feat_network"></li>
</ul>
</div>
</div>
<div class="topnav">
<a href="/" onclick="showPageLoadingOverlay()" data-i18n="nav_home">&#x1F3E0; Accueil</a>
<a href="/config/settings" onclick="showPageLoadingOverlay()" data-i18n="nav_settings">&#x2699; R&eacute;glages</a>
<a href="/config/basic" onclick="showPageLoadingOverlay()" data-i18n="nav_basic">&#x1F4A1; Affichage</a>
<a href="/config/playlist" onclick="showPageLoadingOverlay()" data-i18n="nav_playlist">&#x1F4BF; Playlist</a>
<a href="/config/network" onclick="showPageLoadingOverlay()" data-i18n="nav_network">&#x1F4F6; Wi-Fi</a>
<a href="/config/widgets" onclick="showPageLoadingOverlay()" data-i18n="nav_deco">&#x2728; Widgets &amp; Horloge</a>
<a href="/config/media" onclick="showPageLoadingOverlay()" class="active" data-i18n="nav_media">&#x1F4BF; M&eacute;dias</a>
<a href="/config/button" onclick="showPageLoadingOverlay()" data-i18n="nav_button">&#x1F518; Bouton</a>
</div>
<h1 data-i18n="h1">M&eacute;dias</h1>
<div class="section">
<h2 data-i18n="sec_dirs">&#x1F4C1; Dossiers (/gifs/)</h2>
<div class="desc" data-i18n="desc_dirs">Cochez des dossiers pour les supprimer.</div>
<div class="mini-row">
<button type="button" class="mini-btn" onclick="selectAllDirs(true)" data-i18n="btn_select_all">Tout s&eacute;lectionner</button>
<button type="button" class="mini-btn" onclick="selectAllDirs(false)" data-i18n="btn_select_none">Rien s&eacute;lectionner</button>
</div>
<div id="dirList" class="dirs"></div>
<div class="btn-row">
<button type="button" class="btn btn-del" onclick="deleteSelected()" data-i18n="btn_delete_sel">&#x1F5D1; Supprimer la s&eacute;lection</button>
</div>
</div>
<div class="section">
<h2 data-i18n="sec_upload">&#x1F4E4; Envoi GIF</h2>
<div class="desc" data-i18n="desc_upload">Ajoutez un fichier .gif directement depuis votre navigateur dans un dossier de /gifs/. Choisissez un dossier existant OU tapez un nouveau nom (cr&eacute;&eacute; automatiquement). &#x26A0;&#xFE0F; Pas fait pour transferer de nombreux fichiers (debit lent, risque d'erreur d'ecriture) -- reserve a l'ajout ponctuel de quelques fichiers. Pour un transfert consequent, passez par l'utilitaire RecalboxDMD_tool sur PC.</div>
<div class="upload-row">
<select id="uploadDir"></select>
<input id="uploadDirCustom" data-i18n-placeholder="placeholder_upload_dir" placeholder="ou nouveau dossier...">
</div>
<div class="row"><label for="uploadFile" data-i18n="lbl_upload_file">Fichiers .gif</label><input id="uploadFile" type="file" accept=".gif" multiple></div>
<div class="progress" id="uploadProgress"><div class="progress-bar" id="uploadProgressBar"></div></div>
<div id="uploadFileList" style="margin:4px 0;font-size:12px;color:#aaa"></div>
<div class="btn-row">
<button type="button" class="btn btn-upload" onclick="uploadGif()" data-i18n="btn_upload">&#x1F4E4; Uploader</button>
<button type="button" class="btn btn-stop" id="uploadStopBtn" onclick="stopUpload()" style="display:none" data-i18n="btn_stop">&#x23F9; Arr&ecirc;ter</button>
</div>
</div>
<div class="btn-row">
<button type="button" class="btn btn-resume" onclick="dmdResume()" data-i18n="btn_resume">&#x25B6; Reprendre DMD</button>
</div>
<div id="msg" class="msg"></div>
<script>
const HELP_I18N=window.CFG_HELP;
const PAGE_I18N={
fr:{title:'RecalBox DMD - Médias',h1:'Médias',sec_dirs:'&#x1F4C1; Dossiers (/gifs/)',desc_dirs:'Cochez des dossiers pour les supprimer.',btn_select_all:'Tout sélectionner',btn_select_none:'Rien sélectionner',btn_delete_sel:'&#x1F5D1; Supprimer la sélection',sec_upload:'&#x1F4E4; Envoi GIF',desc_upload:'Ajoutez un fichier .gif directement depuis votre navigateur dans un dossier de /gifs/. Choisissez un dossier existant OU tapez un nouveau nom (créé automatiquement). &#x26A0;&#xFE0F; Pas fait pour transférer de nombreux fichiers (débit lent, risque d\'erreur d\'écriture) -- réservé à l\'ajout ponctuel de quelques fichiers. Pour un transfert consequent, passez par l\'utilitaire RecalboxDMD_tool sur PC.',placeholder_upload_dir:'ou nouveau dossier...',lbl_upload_file:'Fichiers .gif',btn_upload:'&#x1F4E4; Uploader',btn_stop:'&#x23F9; Arrêter',net_error:'Erreur réseau',msg_deleting:'Suppression...',msg_select_folder:'Choisissez au moins un dossier',msg_confirm_delete_folders:'Supprimer ${0} ?',msg_specify_dir:'Précisez un dossier cible',msg_select_gif:'Choisissez un fichier GIF',msg_select_gif_files:'Choisissez des fichiers .gif',msg_preparing_folder:'Preparation du dossier...',msg_cannot_create_folder:'Impossible de creer le dossier: ${0}',msg_net_error_folder:'Erreur reseau (creation dossier)',msg_uploading:'Upload...',msg_attempt:'tentative ${0}/${1}',msg_stopped_by_user:'Arrete par l\'utilisateur (${0}/${1})',msg_upload_fail:'ECHEC',msg_failures:'Echecs: ${0}',msg_upload_result:'${0}/${1} fichier(s) uploade(s)',msg_upload_result_fail:' -- echecs: ${0}',msg_confirm_reboot:'Redemarrer l\'ESP32 ?',msg_rebooting:'Redemarrage...',msg_updating_playlists:'Mise a jour des playlists...',msg_confirm_reboot_playlists:'Dossiers supprimes, ${0} playlist(s) mise(s) a jour. La suppression d\'un dossier lie a des playlists necessite un redemarrage du DMD pour etre prise en compte. Redemarrer maintenant ?',msg_retrying_failed:'Nouvelle tentative pour ${0} fichier(s) en echec...',msg_final_attempt:'tentative finale ${0}/${1}',msg_preparing_upload:'Preparation de l\'upload...',msg_rebooting_upload:'Redemarrage du DMD pour preparer la copie de fichiers, veuillez patienter...',...HELP_I18N.fr},
en:{title:'RecalBox DMD - Media',h1:'Media',sec_dirs:'&#x1F4C1; Folders (/gifs/)',desc_dirs:'Check folders to delete them.',btn_select_all:'Select all',btn_select_none:'Select none',btn_delete_sel:'&#x1F5D1; Delete selection',sec_upload:'&#x1F4E4; GIF Upload',desc_upload:'Add a .gif file directly from your browser into a folder in /gifs/. Choose an existing folder OR type a new name (created automatically). &#x26A0;&#xFE0F; Not designed for transferring many files (slow throughput, risk of write errors) -- meant for occasionally adding a few files. For a large transfer, use the RecalboxDMD_tool utility on PC instead.',placeholder_upload_dir:'or new folder...',lbl_upload_file:'.gif files',btn_upload:'&#x1F4E4; Upload',btn_stop:'&#x23F9; Stop',net_error:'Network error',msg_deleting:'Deleting...',msg_select_folder:'Select at least one folder',msg_confirm_delete_folders:'Delete ${0}?',msg_specify_dir:'Please specify a target folder',msg_select_gif:'Select a GIF file',msg_select_gif_files:'Select .gif files',msg_preparing_folder:'Preparing folder...',msg_cannot_create_folder:'Unable to create folder: ${0}',msg_net_error_folder:'Network error (folder creation)',msg_uploading:'Uploading...',msg_attempt:'attempt ${0}/${1}',msg_stopped_by_user:'Stopped by user (${0}/${1})',msg_upload_fail:'FAILED',msg_failures:'Failures: ${0}',msg_upload_result:'${0}/${1} file(s) uploaded',msg_upload_result_fail:' -- failures: ${0}',msg_confirm_reboot:'Reboot the ESP32?',msg_rebooting:'Rebooting...',msg_updating_playlists:'Updating playlists...',msg_confirm_reboot_playlists:'Folders deleted, ${0} playlist(s) updated. Deleting a folder linked to playlists requires a DMD reboot to take effect. Reboot now?',msg_retrying_failed:'Retrying ${0} failed file(s)...',msg_final_attempt:'final attempt ${0}/${1}',msg_preparing_upload:'Preparing upload...',msg_rebooting_upload:'Rebooting the DMD to prepare the file copy, please wait...',...HELP_I18N.en},
es:{title:'RecalBox DMD - Medios',h1:'Medios',sec_dirs:'&#x1F4C1; Carpetas (/gifs/)',desc_dirs:'Marque las carpetas para eliminarlas.',btn_select_all:'Seleccionar todo',btn_select_none:'Deseleccionar todo',btn_delete_sel:'&#x1F5D1; Eliminar selección',sec_upload:'&#x1F4E4; Subir GIF',desc_upload:'Añada un archivo .gif desde su navegador a una carpeta en /gifs/. Elija una carpeta existente O escriba un nombre nuevo (se crea automáticamente). &#x26A0;&#xFE0F; No pensado para transferir muchos archivos (velocidad lenta, riesgo de error de escritura) -- reservado para añadir algunos archivos puntualmente. Para una transferencia importante, use la utilidad RecalboxDMD_tool en el PC.',placeholder_upload_dir:'o nueva carpeta...',lbl_upload_file:'Archivos .gif',btn_upload:'&#x1F4E4; Subir',btn_stop:'&#x23F9; Detener',net_error:'Error de red',msg_deleting:'Eliminando...',msg_select_folder:'Elija al menos una carpeta',msg_confirm_delete_folders:'¿Eliminar ${0}?',msg_specify_dir:'Especifique una carpeta destino',msg_select_gif:'Seleccione un archivo GIF',msg_select_gif_files:'Seleccione archivos .gif',msg_preparing_folder:'Preparando carpeta...',msg_cannot_create_folder:'No se pudo crear la carpeta: ${0}',msg_net_error_folder:'Error de red (creación de carpeta)',msg_uploading:'Subiendo...',msg_attempt:'intento ${0}/${1}',msg_stopped_by_user:'Detenido por el usuario (${0}/${1})',msg_upload_fail:'ERROR',msg_failures:'Errores: ${0}',msg_upload_result:'${0}/${1} archivo(s) subido(s)',msg_upload_result_fail:' -- errores: ${0}',msg_confirm_reboot:'¿Reiniciar el ESP32?',msg_rebooting:'Reiniciando...',msg_updating_playlists:'Actualizando listas...',msg_confirm_reboot_playlists:'Carpetas eliminadas, ${0} lista(s) de reproduccion actualizada(s). Eliminar una carpeta vinculada a listas requiere reiniciar el DMD para aplicarse. ¿Reiniciar ahora?',msg_retrying_failed:'Reintentando ${0} archivo(s) fallido(s)...',msg_final_attempt:'intento final ${0}/${1}',msg_preparing_upload:'Preparando la subida...',msg_rebooting_upload:'Reiniciando el DMD para preparar la copia de archivos, por favor espere...',...HELP_I18N.es}
};
let currentLang='fr';
// Overlay "Chargement en cours..." (2026-08-05, demande utilisateur :
// ~3s d'attente sur mobile avant affichage, impression de plantage/envie
// de F5). Present des le tout premier octet du <body> (avant tout script)
// donc visible des que le navigateur commence a peindre la page, meme si
// le reste du transfert (page + donnees /lang, /load) prend encore du
// temps -- masque via hidePageLoadingOverlay(), appelee en toute fin de
// la chaine de bootstrap (succes ET echec, voir .finally() plus bas).
// v69 -- brouillon PARTAGE : tous les reglages modifies sur n'importe quelle page restent en attente (localStorage) et sont envoyes ENSEMBLE par n'importe quel bouton
// Enregistrer / Enreg. & Redemarrer, de n'importe quelle page. Pour QUITTER (Reprendre DMD / Redemarrer) avec des reglages non enregistres, une boite de dialogue le signale et
// propose Enregistrer / Quitter quand meme (confirmLeave). Aucune alerte ailleurs : naviguer entre les pages ou fermer l'onglet reste libre.
const DMD_DRAFT_KEYS=['dmd_draft_home','dmd_draft_basic','dmd_draft_playlist','dmd_draft_network','dmd_draft_clock','dmd_draft_widgets'];
function anyDraft(){try{return DMD_DRAFT_KEYS.some(function(k){return localStorage.getItem(k)!==null;});}catch(e){return false;}}
function allBody(own){const p=new URLSearchParams();DMD_DRAFT_KEYS.forEach(function(k){try{const raw=localStorage.getItem(k);if(!raw)return;const o=JSON.parse(raw);Object.keys(o).forEach(function(id){const v=o[id];if((v===''&&!/^(clk_anim_|clk_digit_|deco_ev_)/.test(id))||v===undefined||v===null)return;if(/^(wifi_|bluetooth_)/.test(id))return;p.set(id,(typeof v==='boolean')?(v?'1':'0'):String(v));});}catch(e){}});if(own)own.forEach(function(v,k){p.set(k,v);});return p;}
function clearAllDrafts(){DMD_DRAFT_KEYS.forEach(function(k){try{localStorage.removeItem(k);}catch(e){}});}
// Boite de dialogue de SORTIE (Reprendre DMD / Redemarrer) : s'il reste des reglages non enregistres, elle l'indique et propose Enregistrer / Quitter quand meme (+ Annuler pour rester). Rien ne s'affiche sinon.
let _leaveBox=null;
function saveAllNow(){if(typeof saveConfig==='function')return Promise.resolve(saveConfig());const f=(typeof queuedFetch==='function')?queuedFetch:fetch;return f('/save',{method:'POST',body:allBody(null),headers:{'Content-Type':'application/x-www-form-urlencoded'}}).then(function(r){return r.text();}).then(function(x){if(x.includes('OK'))clearAllDrafts();}).catch(function(){});}
function confirmLeave(proceed){
  if(!anyDraft()){proceed(false);return;}
  const T={fr:{m:"Des modifications ne sont pas enregistrées.",s:"Enregistrer",q:"Quitter quand même",c:"Annuler"},en:{m:"Some changes are not saved.",s:"Save",q:"Leave anyway",c:"Cancel"},es:{m:"Hay cambios sin guardar.",s:"Guardar",q:"Salir de todos modos",c:"Cancelar"}};
  const L=T[document.documentElement.lang]||T.fr;
  if(_leaveBox){_leaveBox.remove();_leaveBox=null;}
  const ov=document.createElement('div');ov.style.cssText='position:fixed;left:0;top:0;right:0;bottom:0;z-index:100;background:rgba(0,0,0,.65);display:flex;align-items:center;justify-content:center;padding:16px';
  const bx=document.createElement('div');bx.style.cssText='background:#1a1a2e;color:#fff;border:2px solid #ffd146;border-radius:10px;padding:18px 20px;max-width:420px;width:100%;text-align:center;font-size:15px';
  const mt=document.createElement('div');mt.textContent=L.m;mt.style.cssText='margin-bottom:14px;font-weight:bold';bx.appendChild(mt);
  const row=document.createElement('div');row.style.cssText='display:flex;gap:10px;justify-content:center;flex-wrap:wrap';
  const close=function(){ov.remove();_leaveBox=null;};
  const mk=function(txt,css,fn){const x=document.createElement('button');x.type='button';x.textContent=txt;x.style.cssText='cursor:pointer;border-radius:6px;padding:8px 14px;font-size:14px;'+css;x.onclick=fn;row.appendChild(x);return x;};
  mk(L.s,'border:0;background:#ffd146;color:#1a1a2e;font-weight:bold',function(){close();saveAllNow().then(function(){if(!anyDraft())proceed(false);});});
  mk(L.q,'border:1px solid #fff;background:transparent;color:#fff',function(){close();clearAllDrafts();if(typeof _formDirty!=='undefined')_formDirty=false;proceed(true);});
  mk(L.c,'border:0;background:transparent;color:#aaa;text-decoration:underline',close);
  bx.appendChild(row);ov.appendChild(bx);document.body.appendChild(ov);_leaveBox=ov;
}
function showPageLoadingOverlay(){var el=document.getElementById('pageLoadingOverlay');if(el)el.style.display='flex';}
function hidePageLoadingOverlay(){var el=document.getElementById('pageLoadingOverlay');if(el)el.style.display='none';}
function tr(k){return (PAGE_I18N[currentLang]&&PAGE_I18N[currentLang][k])||(window.CFG_I18N&&CFG_I18N[currentLang]&&CFG_I18N[currentLang][k])||PAGE_I18N.fr[k]||(window.CFG_I18N&&CFG_I18N.fr&&CFG_I18N.fr[k])||k;}
function trTpl(k){const args=[].slice.call(arguments,1);let s=tr(k);args.forEach((v,i)=>{s=s.split('${'+i+'}').join(v);});return s;}
function applyLang(backendLang){
  const stored=localStorage.getItem('dmd_lang');
  if(stored&&PAGE_I18N[stored]){currentLang=stored;}
  else if(backendLang&&PAGE_I18N[backendLang]){currentLang=backendLang;}
  else{const nav=(navigator.language||'').substring(0,2);currentLang=PAGE_I18N[nav]?nav:'fr';}
  document.documentElement.lang=currentLang;
  document.title=tr('title');
  document.querySelectorAll('[data-i18n]').forEach(function(el){el.innerHTML=tr(el.dataset.i18n);});
  document.querySelectorAll('[data-i18n-placeholder]').forEach(function(el){el.placeholder=tr(el.dataset.i18nPlaceholder);});
  document.getElementById('langSelect').value=currentLang;
}
function setLang(code){
  localStorage.setItem('dmd_lang',code);
  applyLang();
  fetch('/save-language',{method:'POST',body:'language='+code,headers:{'Content-Type':'application/x-www-form-urlencoded'}}).catch(function(){});
}
function stripAccents(s){return s.normalize('NFD').replace(new RegExp('['+String.fromCharCode(768)+'-'+String.fromCharCode(879)+']','g'),'').replace(/[^ -~]/g,'?');}
// File d'attente globale : l'ESP32 (WebServer mono-requete) ne traite
// qu'une connexion a la fois. Plusieurs fetch() partis en parallele (ex.
// les appels de chargement initial + un clic utilisateur pendant ce temps)
// se faisaient concurrence sur la meme connexion -- confirme en test reel
// comme net::ERR_INVALID_CHUNKED_ENCODING, meme sur des reponses courtes
// servies depuis le cache. TOUS les fetch() de cette page passent
// desormais par queuedFetch(), qui les serialise strictement.
let _reqQueue=Promise.resolve();
function queuedFetch(url,opts){
  const p=_reqQueue.then(()=>fetch(url,opts));
  _reqQueue=p.catch(()=>{});
  return p;
}
function showMsg(txt,ok){const el=document.getElementById('msg');el.textContent=txt;el.className='msg '+(ok?'ok':'err');el.style.display='block';if(window._msgTimer)clearTimeout(window._msgTimer);window._msgTimer=setTimeout(()=>{el.style.display='none';},5000);queuedFetch('/dmd-pause',{method:'POST',body:new URLSearchParams({msg:stripAccents(txt),color:ok?'1':'2'}),headers:{'Content-Type':'application/x-www-form-urlencoded'}}).catch(()=>{});}
function showMsgLocal(txt,ok){const el=document.getElementById('msg');el.textContent=txt;el.className='msg '+(ok?'ok':'err');el.style.display='block';if(window._msgTimer)clearTimeout(window._msgTimer);window._msgTimer=setTimeout(()=>{el.style.display='none';},5000);}
function checkEssentialFields(){return queuedFetch('/load').then(r=>r.json()).then(d=>{const missing=[];if(!d.wifi_ssid)missing.push(tr('essential_wifi'));if(d.deco_bg!=='1'&&!d.playlist)missing.push(tr('essential_playlist'));if(d.deco_bg!=='1'&&!d.recalbox_ip)missing.push(tr('essential_ip'));if(!missing.length)return true;return confirm(tr('msg_essential_missing').replace('{fields}',missing.join(', ')));}).catch(()=>true);}
function doReboot(skipConfirm){checkEssentialFields().then(ok=>{if(!ok)return;if(!skipConfirm&&!confirm(tr('msg_confirm_reboot')))return;confirmLeave(function(){showMsg(tr('msg_rebooting'),true);queuedFetch('/reboot').catch(()=>{});});});}
function dmdResume(){checkEssentialFields().then(ok=>{if(!ok)return;confirmLeave(function(discarded){queuedFetch('/dmd-resume',{method:'POST'}).then(()=>showMsgLocal(tr('msg_dmd_resumed'),true)).catch(()=>showMsg(tr('net_error'),false));});});}
// Reprise auto a la fermeture -- ESSAYEE puis RETIREE (2026-07-29, voir
// page Affichage pour le detail) : aucun moyen fiable de distinguer une
// vraie fermeture d'un simple rafraichissement de page.
function selectAllDirs(v){document.querySelectorAll('#dirList input').forEach(i=>i.checked=v);}
// v85 : plus de navigation dans un dossier (contenu individuel des GIF) ni
// de statut cached/excluded -- decision utilisateur de retirer cette
// fonctionnalite (voir changelog web_config.h). renderDirs() redevient une
// simple liste de dossiers a cocher (creation/suppression/upload
// uniquement).
function renderDirs(dirs){
  const list=document.getElementById('dirList');list.innerHTML='';
  const sel=document.getElementById('uploadDir');sel.innerHTML='';
  const opt=document.createElement('option');opt.value='';opt.textContent='---';sel.appendChild(opt);
  dirs.forEach(d=>{
    const name=(d&&typeof d==='object')?d.name:d;
    const row=document.createElement('label');
    row.innerHTML='<input type="checkbox" value="'+name+'"><span class="name">&#x1F4C1; '+name+'</span>';
    list.appendChild(row);
    const o=document.createElement('option');o.value=name;o.textContent=name;sel.appendChild(o);
  });
}
// loadDirs() et loadUploadDirs() appelaient chacun /lsgifdirs
// independamment (2 scans SD + 2 parsings JSON pour la MEME donnee a
// chaque chargement de page/rafraichissement) -- fusionnes en un seul
// fetch partage pour reduire la pression heap qui contribuait au crash
// abort() observe en test reel apres plusieurs operations consecutives.
// B (plan cache_master_gifs, retour test reel 2026-08-01) -- retry (5
// tentatives, 500ms d'ecart), meme raison et meme pattern que loadGenDirs()
// (page Affichage, deja corrige le 2026-07-29 pour EXACTEMENT ce probleme) :
// un simple fetch().catch(()=>{}) laissait la liste MEDIA vide en silence,
// sans retenter, des qu'une seule requete /lsgifdirs echouait au chargement
// de la page -- necessitait un F5 manuel pour reessayer. Cette fonction
// n'avait jamais recu le meme correctif que loadGenDirs() a l'epoque.
// Cache sessionStorage PARTAGE avec la page Affichage (meme cle,
// 'dmd_gifdirs_cache') -- demande utilisateur 2026-08-02 : le va-et-vient
// frequent entre Affichage et MEDIA redemandait /lsgifdirs a chaque fois,
// avec le risque d'echec reseau observe en test reel. Affiche IMMEDIATEMENT
// le contenu en cache si present (aucune attente reseau), PUIS rafraichit
// en arriere-plan et met a jour le cache -- la liste se corrige donc
// silencieusement si elle avait change entre-temps (creation/suppression de
// dossier), sans jamais bloquer l'affichage initial sur le reseau.
function readDirsCache(){
  try{
    const raw=sessionStorage.getItem('dmd_gifdirs_cache');
    return raw?JSON.parse(raw):null;
  }catch(e){return null;}
}
function writeDirsCache(dirs){
  try{sessionStorage.setItem('dmd_gifdirs_cache',JSON.stringify(dirs));}catch(e){}
}
async function loadDirs(){
  const cached=readDirsCache();
  if(cached&&cached.length)renderDirs(cached);
  for(let attempt=0;attempt<5;attempt++){
    if(attempt>0)await new Promise(r=>setTimeout(r,500));
    try{
      const dirs=await(await queuedFetch('/lsgifdirs')).json();
      if(!dirs.length&&attempt<4)continue;
      renderDirs(dirs);
      writeDirsCache(dirs);
      return;
    }catch(e){}
  }
}
function loadUploadDirs(){return Promise.resolve();} // conserve pour compatibilite des appels existants -- loadDirs() peuple desormais aussi #uploadDir
function deleteSelected(){
  const dirs=[].slice.call(document.querySelectorAll('#dirList input:checked')).map(i=>i.value);
  if(!dirs.length){showMsg(tr('msg_select_folder'),false);return;}
  if(!confirm(trTpl('msg_confirm_delete_folders',dirs.join(', '))))return;
  showMsg(tr('msg_deleting'),true);
  queuedFetch('/delete-folders',{method:'POST',body:new URLSearchParams({dirs:dirs.join(',')}),headers:{'Content-Type':'application/x-www-form-urlencoded'}})
    .then(r=>r.text()).then(t=>{
      // A.3 (plan cache_master_gifs) -- si la reponse indique qu'au moins une
      // playlist a ete mise a jour (lignes mortes retirees), un redemarrage
      // est necessaire pour que la session de lecture EN COURS (deja son
      // cache playlist .idx charge en RAM) soit corrigee -- mais laisse a
      // l'utilisateur le choix du moment (demande utilisateur 2026-08-02,
      // popup oui/non plutot qu'un redemarrage automatique impose). confirm()
      // est bloquant : empeche aussi toute autre action pendant que cette
      // decision est en attente (demande utilisateur : "info web... pour
      // eviter une action utilisateur inappropriee").
      const m=t.match(/(\d+) playlist/);
      if(m){
        if(confirm(trTpl('msg_confirm_reboot_playlists',m[1]))){
          doReboot(true);
        } else {
          showMsg(t,true);loadDirs();loadUploadDirs();
        }
      } else {
        showMsg(t,t.includes('OK'));loadDirs();loadUploadDirs();
      }
    })
    .catch(()=>showMsg(tr('net_error'),false));
}
async function uploadGif(){
  const sel=document.getElementById('uploadDir');
  const custom=document.getElementById('uploadDirCustom').value.trim();
  const dir=custom||sel.value;
  if(!dir){showMsg(tr('msg_specify_dir'),false);return;}
  const fileInput=document.getElementById('uploadFile');
  if(!fileInput.files.length){showMsg(tr('msg_select_gif'),false);return;}
  const files=Array.from(fileInput.files).filter(f=>f.name.toLowerCase().endsWith('.gif'));
  if(!files.length){showMsg(tr('msg_select_gif_files'),false);return;}
  const msgEl=document.getElementById('msg');
  // Pre-vol reboot cible (v44, demande explicite utilisateur) : declenche
  // UNIQUEMENT au clic sur Uploader (pas a l'ouverture de la page MEDIA) --
  // si la playlist tourne depuis un moment, le heap est plafonne par la
  // fragmentation setvbuf(4096) accumulee au fil des GIFs ouverts (cf.
  // memoire projet) et un reboot cible (playlist sautee au prochain boot)
  // redonne le maximum de heap disponible AVANT le premier octet d'upload,
  // plutot que d'echouer en cours de route. Reponse JSON {"reboot":bool} :
  // si true, la reponse HTTP a deja ete envoyee cote serveur et le reboot
  // reel survient dans l'instant qui suit (requestReboot, RecalBox_DMD.ino).
  // IMPORTANT (bug corrige 2026-08-03, retour test reel "DMD bloque, aucun
  // affichage") : ne JAMAIS faire location.reload() ici -- les fichiers
  // selectionnes par l'utilisateur (variable `files` ci-dessus, objets File
  // du navigateur) ne survivent PAS a une navigation/rechargement de page,
  // l'upload etait donc silencieusement abandonne sans aucune indication.
  // On attend juste (poll sur /lang, endpoint leger qui ne re-arme pas le
  // mode config) que le serveur reponde de nouveau, PUIS on continue cette
  // meme fonction avec les memes fichiers deja en memoire -- aucune perte de
  // selection, aucun reclic necessaire.
  msgEl.className='msg ok';msgEl.style.display='block';msgEl.textContent=tr('msg_preparing_upload');
  try{
    const pr=await queuedFetch('/prepare-upload',{method:'POST'});
    const pd=await pr.json();
    if(pd.reboot){
      msgEl.textContent=tr('msg_rebooting_upload');
      await new Promise(resolve=>{
        function poll(){
          fetch('/lang',{cache:'no-store'}).then(function(r){
            if(r.ok) resolve(); else setTimeout(poll,1500);
          }).catch(function(){setTimeout(poll,1500);});
        }
        setTimeout(poll,1500);
      });
      msgEl.textContent=tr('msg_preparing_upload');
    }
  }catch(e){/* pas de reponse ou probleme reseau ponctuel -- poursuivre normalement, le garde heap d'UPLOAD_FILE_START reste la derniere protection */}
  _uploadStopRequested=false;
  const stopBtn=document.getElementById('uploadStopBtn');stopBtn.style.display='inline-block';
  const bar=document.getElementById('uploadProgress');bar.style.display='block';
  const barInner=document.getElementById('uploadProgressBar');
  const fileList=document.getElementById('uploadFileList');
  msgEl.textContent=tr('msg_preparing_folder');
  try{
    const cr=await queuedFetch('/create-folder',{method:'POST',body:new URLSearchParams({dir:dir}),headers:{'Content-Type':'application/x-www-form-urlencoded'}});
    const ct=await cr.text();
    if(!ct.includes('OK')){stopBtn.style.display='none';showMsg(trTpl('msg_cannot_create_folder',ct),false);return;}
    // v92 -- ne rafraichir la liste des dossiers que si /create-folder en a
    // reellement cree un NOUVEAU ("OK: cree") : pour un dossier deja
    // existant ("OK: existant", cas le plus courant), la liste affichee
    // depuis le chargement de la page est deja a jour -- ce fetch /lsgifdirs
    // supplementaire n'apportait rien et ajoutait un cout heap par requete
    // mesure en test reel (diagnostic v90).
    if(ct.indexOf('cree')>=0){await loadDirs();await loadUploadDirs();}
  }catch(e){stopBtn.style.display='none';showMsg(tr('msg_net_error_folder'),false);return;}
  msgEl.textContent=tr('msg_uploading');
  let okCount=0;const failed=[];const uploaded=[];
  // B (plan fiabilisation upload, 2026-08-02) -- regroupement par paquets de
  // 4 fichiers ESSAYE puis ABANDONNE (retour test reel) : ne reduisait pas
  // la frequence du crash out-of-memory dans WebServer::_parseForm() (celui-
  // ci se produit a CHAQUE fichier rencontre dans le corps multipart,
  // regroupes ou non -- voir HTTP_UPLOAD_BUFLEN en tete de fichier pour la
  // cause racine reelle et le correctif applique), pour une complexite/risque
  // de regression superieurs (paquet plus gros = pression heap potentiellement
  // accrue). Retour a l'envoi simple fichier par fichier -- reponse JSON du
  // serveur ({ok,files:[{name,ok,err}]}) deja compatible avec un seul fichier
  // par requete, aucun changement cote handleWebConfigUploadFile() necessaire.
  // Detection d'echec plus rapide (2026-08-02, analyse .har navigateur) --
  // sans ceci, un hoquet reseau/heap au milieu d'un transfert laisse le
  // navigateur attendre le timeout TCP par defaut du systeme (15-70s+
  // mesures dans le .har) avant meme de lancer une nouvelle tentative.
  // AbortController a 12s ESSAYE PUIS REMONTE A 25s (retour test reel :
  // 12s coupait des transferts LENTS MAIS QUI AURAIENT REUSSI -- observe
  // jusqu'a ~11s pour un succes reel sous heap tendu, tres proche de
  // l'ancienne limite -- plus court que le propre timeout serveur
  // (webServer->client().setTimeout(15000) pendant l'upload), cette
  // coupure prematuree cote client augmentait le nombre d'echecs par
  // rapport au comportement d'origine (aucun timeout client du tout).
  // 25s : marge confortable au-dessus des 15s serveur et des transferts
  // lents deja observes, tout en restant nettement plus rapide que le
  // pire cas mesure (72s) pour detecter un VRAI blocage. Factorisee
  // (2026-08-02) pour etre reutilisee aussi par la passe de re-tentative
  // finale ci-dessous.
  async function uploadOneFile(file,label){
    let ok=false;
    for(let attempt=0;attempt<3&&!ok;attempt++){
      if(attempt>0){
        const attemptTxt=label+' - '+trTpl('msg_attempt',attempt+1,3);
        fileList.textContent=attemptTxt;
        try{await queuedFetch('/dmd-pause',{method:'POST',body:new URLSearchParams({msg:attemptTxt,color:'1'}),headers:{'Content-Type':'application/x-www-form-urlencoded'}});}catch(e){}
        await new Promise(r=>setTimeout(r,500));
      }
      const form=new FormData();form.append('dir',dir);form.append('file',file);
      const ctrl=new AbortController();
      const abortTimer=setTimeout(()=>ctrl.abort(),25000);
      try{
        const r=await queuedFetch('/upload',{method:'POST',body:form,signal:ctrl.signal});
        const j=await r.json();
        if(j&&j.files&&j.files[0]&&j.files[0].ok)ok=true;
      }catch(e){}
      clearTimeout(abortTimer);
    }
    return ok;
  }
  for(let i=0;i<files.length;i++){
    if(_uploadStopRequested){fileList.textContent=trTpl('msg_stopped_by_user',i,files.length);break;}
    const file=files[i];
    const label=file.name+' ('+(i+1)+'/'+files.length+')';
    barInner.style.width=Math.max(Math.round(((i+1)/files.length)*100),5)+'%';
    fileList.textContent=label;
    msgEl.textContent=tr('msg_uploading')+' '+file.name;
    try{await queuedFetch('/dmd-pause',{method:'POST',body:new URLSearchParams({msg:label,color:'1'}),headers:{'Content-Type':'application/x-www-form-urlencoded'}});}catch(e){}
    const ok=await uploadOneFile(file,label);
    if(ok){okCount++;uploaded.push(file.name);fileList.textContent=file.name+' OK ('+okCount+'/'+files.length+')';}
    else {failed.push(file.name);fileList.textContent=file.name+' '+tr('msg_upload_fail');}
  }
  // Passe de re-tentative finale (demande utilisateur 2026-08-02, retour
  // test reel sur un lot de 34 fichiers -- 13 echecs, concentres plutot en
  // milieu/fin de lot, coherent avec une degradation progressive du tas au
  // fil d'un long upload). Une pause de 1.5s puis une derniere serie de
  // tentatives APRES la fin du lot principal laisse une chance au tas de se
  // stabiliser un peu (plus de contention SD simultanee avec le reste du
  // lot) avant de retenter uniquement les fichiers deja identifies en
  // echec -- jamais un nouveau scan de /gifs/.
  if (!_uploadStopRequested && failed.length) {
    const retryList = failed.splice(0, failed.length);
    msgEl.textContent = trTpl('msg_retrying_failed', retryList.length);
    await new Promise(r=>setTimeout(r,1500));
    for (let i = 0; i < retryList.length; i++) {
      if (_uploadStopRequested) { failed.push(...retryList.slice(i)); break; }
      const name = retryList[i];
      const file = files.find(f=>f.name===name);
      if (!file) { failed.push(name); continue; }
      const label = name + ' (' + trTpl('msg_final_attempt', i+1, retryList.length) + ')';
      fileList.textContent = label;
      try{await queuedFetch('/dmd-pause',{method:'POST',body:new URLSearchParams({msg:label,color:'1'}),headers:{'Content-Type':'application/x-www-form-urlencoded'}});}catch(e){}
      const ok = await uploadOneFile(file, label);
      if (ok) { okCount++; uploaded.push(file.name); } else { failed.push(name); }
    }
  }
  stopBtn.style.display='none';
  if(uploaded.length){
    msgEl.textContent=tr('msg_updating_playlists');
    try{await queuedFetch('/dmd-pause',{method:'POST',body:new URLSearchParams({msg:stripAccents(tr('msg_updating_playlists')),color:'1'}),headers:{'Content-Type':'application/x-www-form-urlencoded'}});}catch(e){}
    try{await queuedFetch('/add-to-playlists-batch',{method:'POST',body:new URLSearchParams({dir:dir,files:uploaded.join(',')}),headers:{'Content-Type':'application/x-www-form-urlencoded'}});}catch(e){}
  }
  fileList.textContent=failed.length?trTpl('msg_failures',failed.join(', ')):'';
  document.getElementById('uploadDirCustom').value='';
  // v92 -- retire le rafraichissement /lsgifdirs de fin d'upload : uploader
  // des FICHIERS dans un dossier ne change jamais l'ENSEMBLE des noms de
  // dossiers affiches (#dirList/#uploadDir) -- un dossier nouvellement cree
  // est deja reflete par le rafraichissement conditionnel juste apres
  // /create-folder ci-dessus. Ce fetch etait systematiquement inutile et
  // ajoutait un cout heap par requete (diagnostic v90) -- c'est lui qui
  // echouait "heap critique, liste vide" apres plusieurs tentatives d'upload
  // ratees en test reel, faisant croire a une disparition de la liste.
  const result=trTpl('msg_upload_result',okCount,files.length)+(failed.length?trTpl('msg_upload_result_fail',failed.join(', ')):'');
  showMsg(result,failed.length===0);
}
function stopUpload(){_uploadStopRequested=true;}
let _uploadStopRequested=false;
// Sequence de chargement initial serialisee via queuedFetch() -- avant
// v45, /lang + loadDirs() + loadPlaylists() + loadUploadDirs() partaient
// TOUS en parallele au chargement de la page (4 requetes concurrentes sur
// un serveur qui n'en traite qu'une a la fois), confirme en test reel
// comme la cause de net::ERR_INVALID_CHUNKED_ENCODING des le premier clic
// sur un dossier si l'utilisateur cliquait pendant que ce lot initial
// etait encore en cours.
queuedFetch('/lang').then(r=>r.json()).then(d=>{applyLang(d.language);if(d.first_boot==='1'&&!sessionStorage.getItem('dmd_help_seen')){sessionStorage.setItem('dmd_help_seen','1');showHelpModal();}}).catch(()=>{applyLang();}).finally(hidePageLoadingOverlay);
loadDirs();loadUploadDirs();
</script>
<script src="/native.js"></script>
</body>
</html>
)rawliteral";

static const char WEB_CONFIG_AP_HTML[] PROGMEM = R"rawliteral(
<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>RecalBox DMD</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Segoe UI',Tahoma,sans-serif;background:#1a1a2e;color:#eee;padding:16px;max-width:500px;margin:auto;display:flex;flex-direction:column;min-height:100vh;justify-content:center;position:relative}
h1{color:#ffd146;text-align:center;margin:16px 0;font-size:22px}
.section{background:#16213e;border-radius:8px;padding:24px;margin:12px 0}
.row{display:flex;flex-direction:column;margin:12px 0}
.row label{font-size:14px;color:#aaa;margin-bottom:4px}
.row input,.row select{padding:10px 12px;border:1px solid #555;border-radius:6px;background:#0f3460;color:#eee;font-size:16px}
.row input:focus,.row select:focus{outline:2px solid #ffd146}
.row select{width:100%}
.pwd-row{display:flex;gap:8px;align-items:center}
.pwd-row input{flex:1}
.pwd-toggle{background:none;border:none;color:#888;font-size:20px;cursor:pointer;padding:4px 8px}
.pwd-toggle:hover{color:#ffd146}
.btn-row{text-align:center;margin:20px 0}
.btn{padding:14px 40px;border:none;border-radius:6px;font-size:18px;font-weight:bold;cursor:pointer;background:#ffd146;color:#1a1a2e;width:100%}
.btn:hover{background:#ffe070}
.btn-scan{background:#1a6b9e;color:#fff;font-size:14px;padding:8px 16px;border:none;border-radius:4px;cursor:pointer;margin-top:4px;width:100%}
.btn-scan:hover{background:#2880b8}
.hint{font-size:13px;color:#888;text-align:center;margin:8px 0 4px;line-height:1.5}
.msg{position:fixed;top:20px;left:50%;transform:translateX(-50%);z-index:999;padding:14px 24px;border-radius:8px;display:none;font-weight:bold;text-align:center;font-size:16px;box-shadow:0 4px 16px rgba(0,0,0,.6);max-width:90%}
.msg-ok{background:#2d6a4f;color:#d8f3dc;border:2px solid #52b788}
.msg-err{background:#6b0f0f;color:#ffcccc;border:2px solid #e63946}
#langSelect{position:absolute;top:10px;right:10px;width:auto;padding:6px 8px;font-size:13px}
#pageLoadingOverlay{position:fixed;inset:0;background:#1a1a2e;color:#eee;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:16px;font-weight:600;z-index:99999;text-align:center;padding:20px;gap:14px}
#pageLoadingOverlay .pgspin{width:34px;height:34px;border:4px solid #333;border-top-color:#8ab4f8;border-radius:50%;animation:pgspin .8s linear infinite}
@keyframes pgspin{to{transform:rotate(360deg)}}
</style>
</head>
<body>
<div id="pageLoadingOverlay"><div class="pgspin"></div><div data-i18n="loading_text">Chargement en cours...</div></div>
<select id="langSelect" onchange="setLang(this.value)"><option value="fr">FR</option><option value="en">EN</option><option value="es">ES</option></select>
<h1 data-i18n="h1">&#x1F4E1; Configuration WiFi</h1>
<div class="hint" data-i18n="hint">Connectez-vous au r&eacute;seau <b>RecalBox-DMD-Config</b> puis s&eacute;lectionnez votre WiFi.</div>
<div id="msg" class="msg"></div>
<div class="section">
<div class="row"><label data-i18n="lbl_wifi">R&eacute;seau WiFi</label>
<select id="wifi_ssid" style="width:100%"><option value="" data-i18n="scan_wait">-- Scan en cours... --</option></select>
<button class="btn-scan" onclick="scanWiFi()" data-i18n="btn_scan">&#x1F50D; Scanner les r&eacute;seaux</button>
<input type="text" id="wifi_ssid_text" data-i18n-placeholder="ph_manual" placeholder="Ou saisir le nom manuellement" style="width:100%;margin-top:4px;padding:8px 10px;border:1px solid #555;border-radius:4px;background:#0f3460;color:#eee;font-size:14px">
</div>
<div class="row"><label data-i18n="lbl_pwd">Mot de passe</label>
<div class="pwd-row"><input type="password" id="wifi_password" data-i18n-placeholder="ph_pwd" placeholder="Mot de passe WiFi"><button class="pwd-toggle" id="pwdToggle" onclick="togglePwd()">&#x1F441;</button></div>
</div>
<div class="row"><label data-i18n="lbl_static_ip">IP statique (optionnel)</label><input type="text" id="wifi_static_ip" data-i18n-placeholder="ph_static_ip" placeholder="Laisser vide pour DHCP"></div>
<div class="btn-row"><button class="btn" onclick="saveWiFi()" data-i18n="btn_save">&#x1F504; Sauvegarder &amp; Red&eacute;marrer</button></div>
</div>
<script>
// ============= I18N (page AP -- premier boot / mode secours WiFi) =============
const AP_I18N={
fr:{title:'RecalBox DMD',h1:'&#x1F4E1; Configuration WiFi',hint:'Connectez-vous au réseau <b>RecalBox-DMD-Config</b> puis sélectionnez votre WiFi.',lbl_wifi:'Réseau WiFi',scan_wait:'-- Scan en cours... --',btn_scan:'&#x1F50D; Scanner les réseaux',ph_manual:'Ou saisir le nom manuellement',lbl_pwd:'Mot de passe',ph_pwd:'Mot de passe WiFi',lbl_static_ip:'IP statique (optionnel)',ph_static_ip:'Laisser vide pour DHCP',btn_save:'&#x1F504; Sauvegarder &amp; Redémarrer',sel_placeholder:'-- Sélectionnez --',no_networks:'Aucun réseau trouvé',scan_error:'Erreur scan',need_ssid:'Veuillez sélectionner ou saisir un réseau WiFi',saving:'Enregistrement...',restarting:'Redémarrage...',net_error:'Erreur réseau'},
en:{title:'RecalBox DMD',h1:'&#x1F4E1; WiFi Setup',hint:'Connect to the <b>RecalBox-DMD-Config</b> network then select your WiFi.',lbl_wifi:'WiFi network',scan_wait:'-- Scanning... --',btn_scan:'&#x1F50D; Scan networks',ph_manual:'Or type the name manually',lbl_pwd:'Password',ph_pwd:'WiFi password',lbl_static_ip:'Static IP (optional)',ph_static_ip:'Leave empty for DHCP',btn_save:'&#x1F504; Save &amp; Restart',sel_placeholder:'-- Select --',no_networks:'No network found',scan_error:'Scan error',need_ssid:'Please select or type a WiFi network',saving:'Saving...',restarting:'Restarting...',net_error:'Network error'},
es:{title:'RecalBox DMD',h1:'&#x1F4E1; Configuración WiFi',hint:'Conéctese a la red <b>RecalBox-DMD-Config</b> y luego seleccione su WiFi.',lbl_wifi:'Red WiFi',scan_wait:'-- Escaneando... --',btn_scan:'&#x1F50D; Escanear redes',ph_manual:'O escriba el nombre manualmente',lbl_pwd:'Contraseña',ph_pwd:'Contraseña WiFi',lbl_static_ip:'IP estática (opcional)',ph_static_ip:'Dejar vacío para DHCP',btn_save:'&#x1F504; Guardar y reiniciar',sel_placeholder:'-- Seleccione --',no_networks:'No se encontraron redes',scan_error:'Error de escaneo',need_ssid:'Seleccione o escriba una red WiFi',saving:'Guardando...',restarting:'Reiniciando...',net_error:'Error de red'}
};
let currentLang='fr';
// Overlay "Chargement en cours..." (2026-08-05, demande utilisateur :
// ~3s d'attente sur mobile avant affichage, impression de plantage/envie
// de F5). Present des le tout premier octet du <body> (avant tout script)
// donc visible des que le navigateur commence a peindre la page, meme si
// le reste du transfert (page + donnees /lang, /load) prend encore du
// temps -- masque via hidePageLoadingOverlay(), appelee en toute fin de
// la chaine de bootstrap (succes ET echec, voir .finally() plus bas).
function showPageLoadingOverlay(){var el=document.getElementById('pageLoadingOverlay');if(el)el.style.display='flex';}
function hidePageLoadingOverlay(){var el=document.getElementById('pageLoadingOverlay');if(el)el.style.display='none';}
function tr(k){return (AP_I18N[currentLang]&&AP_I18N[currentLang][k])||AP_I18N.fr[k]||k;}
function applyLang(backendLang){
  const stored=localStorage.getItem('dmd_lang');
  if(stored&&AP_I18N[stored]){currentLang=stored;}
  else if(backendLang&&AP_I18N[backendLang]){currentLang=backendLang;}
  else{const nav=(navigator.language||'').substring(0,2);currentLang=AP_I18N[nav]?nav:'fr';}
  document.documentElement.lang=currentLang;
  document.title=tr('title');
  document.querySelectorAll('[data-i18n]').forEach(function(el){el.innerHTML=tr(el.dataset.i18n);});
  document.querySelectorAll('[data-i18n-placeholder]').forEach(function(el){el.placeholder=tr(el.dataset.i18nPlaceholder);});
  document.getElementById('langSelect').value=currentLang;
}
function setLang(code){
  localStorage.setItem('dmd_lang',code);
  applyLang();
  fetch('/save-language',{method:'POST',body:'language='+code,headers:{'Content-Type':'application/x-www-form-urlencoded'}}).catch(function(){});
}
// ============= END I18N =============
function stripAccents(s){return s.normalize('NFD').replace(new RegExp('['+String.fromCharCode(768)+'-'+String.fromCharCode(879)+']','g'),'').replace(/[^ -~]/g,'?');}
function showMsg(t,ok){var e=document.getElementById('msg');e.textContent=t;e.className='msg '+(ok?'msg-ok':'msg-err');e.style.display='block';if(window._msgTimer)clearTimeout(window._msgTimer);window._msgTimer=setTimeout(function(){e.style.display='none';},5000);fetch('/dmd-pause',{method:'POST',body:new URLSearchParams({msg:stripAccents(t),color:ok?'1':'2'}),headers:{'Content-Type':'application/x-www-form-urlencoded'}}).catch(function(){});}
function togglePwd(){var p=document.getElementById('wifi_password');p.type=(p.type=='password'?'text':'password');}
function scanWiFi(tries){
  tries=tries||0;
  var sel=document.getElementById('wifi_ssid');if(!tries)sel.innerHTML='<option value="">'+tr('scan_wait')+'</option>';
  fetch('/scan-wifi').then(function(r){return r.json();}).then(function(nets){
    if((!nets||!nets.length)&&tries<8){setTimeout(function(){scanWiFi(tries+1);},2500);return;} /* v351 : le scan asynchrone demarre a la 1re requete (liste vide) : on redemande */
    sel.innerHTML='<option value="">'+tr('sel_placeholder')+'</option>';
    if(nets&&nets.length) nets.forEach(function(n){sel.innerHTML+='<option value="'+n+'">'+n+'</option>';});
    else sel.innerHTML='<option value="">'+tr('no_networks')+'</option>';
  }).catch(function(){sel.innerHTML='<option value="">'+tr('scan_error')+'</option>';});
}
function saveWiFi(){
  var sel=document.getElementById('wifi_ssid');
  var txt=document.getElementById('wifi_ssid_text');
  var ssid=sel.value||txt.value.trim();
  if(!ssid){showMsg(tr('need_ssid'),false);return;}
  var pwd=document.getElementById('wifi_password').value.trim();
  var ip=document.getElementById('wifi_static_ip').value.trim();
  var body='wifi_enabled=1&wifi_ssid='+encodeURIComponent(ssid)+'&wifi_password='+encodeURIComponent(pwd);
  body+='&wifi_static_enabled='+(ip?1:0)+'&wifi_static_ip='+encodeURIComponent(ip);
  showMsg(tr('saving'),true);
  fetch('/save-ap',{method:'POST',body:body,headers:{'Content-Type':'application/x-www-form-urlencoded'}})
    .then(function(r){return r.text();})
    .then(function(t){if(t.includes('OK'))showMsg(tr('restarting'),true);else{showMsg(t,false);if(window._msgTimer)clearTimeout(window._msgTimer);}})
    .catch(function(){showMsg(tr('net_error'),false);});
}
fetch('/lang').then(function(r){return r.json();}).then(function(d){applyLang(d.language);scanWiFi();}).catch(function(){applyLang();scanWiFi();}).finally(hidePageLoadingOverlay);
</script>
</body>
</html>
)rawliteral";

// ================================================
// Handler helpers
// ================================================
static String jsonEscape(const String &s)
{
  String out;
  out.reserve(s.length() + 4);
  for (unsigned int i = 0; i < s.length(); i++) {
    char c = s.charAt(i);
    if (c == '"') out += "\\\"";
    else if (c == '\\') out += "\\\\";
    else if (c == '\r') out += "\\r";
    else if (c == '\n') out += "\\n";
    else if (c == '\t') out += "\\t";
    else out += c;
  }
  return out;
}

static void handleWebConfigLoad()
{
  unsigned long t0 = millis(); // DIAGNOSTIC TEMPORAIRE (2026-07-30) -- lenteur page rapportee hors generation
  netStep("load debut");   // NETSTEP 04/12 : ou part la memoire pendant /load (15,8 -> 3,5 Ko libres, plus gros bloc 1,3 Ko)
  int b = (screenBrightness * 100 + 127) / 255;
  String json = "{";
  json += "\"brightness\":\"" + String(b) + "\"";
  json += ",\"info\":\"" + String(showInfo ? '1' : '0') + "\"";
  json += ",\"playlist\":\"" + jsonEscape(playlistName) + "\"";
  json += ",\"random\":\"" + String(playlistRandom ? '1' : '0') + "\"";
  json += ",\"feat_vpinball_dmd\":\"" + String(featVpinballDmd ? '1' : '0') + "\""; // v75 -- valeur reelle (griser cote page, ne plus afficher decoche : sinon la sauvegarde l'efface)
  json += ",\"recalbox_native_mode\":\"" + String(recalboxNativeMode ? '1' : '0') + "\""; // v66
  json += ",\"feat_ra_window\":\"" + String(featRaWindow ? '1' : '0') + "\""; // v72
  json += ",\"es_dmd_seen\":\"" + String(esDmdSeen() ? '1' : '0') + "\"";
  json += ",\"feat_hiscore_ingame\":\"" + String(featHiscoreIngame ? '1' : '0') + "\"";
  json += ",\"feat_game_gifs\":\"" + String(featGameGifs ? '1' : '0') + "\",\"feat_game_gifs_mixed\":\"" + String(featGameGifsMixed ? '1' : '0') + "\",\"game_gif_count\":\"" + String(gameGifCount) + "\",\"feat_demo_gifs\":\"" + String(featDemoGifs ? '1' : '0') + "\"";   // v421
  json += ",\"feat_hiscore_browse\":\"" + String(featHiscoreBrowse ? '1' : '0') + "\"";
  json += ",\"feat_info_ingame\":\"" + String(featInfoIngame ? '1' : '0') + "\"";
  json += ",\"feat_info_browse\":\"" + String(featInfoBrowse ? '1' : '0') + "\"";
  json += ",\"feat_description_ingame\":\"" + String(featDescriptionIngame ? '1' : '0') + "\"";
  json += ",\"feat_description_browse\":\"" + String(featDescriptionBrowse ? '1' : '0') + "\"";
  json += ",\"feat_ra_ingame\":\"" + String(featRaIngame ? '1' : '0') + "\"";
  json += ",\"feat_ra_browse\":\"" + String(featRaBrowse ? '1' : '0') + "\"";
  json += ",\"feat_repeat_cycles\":\"" + String(featRepeatCycles) + "\"";
  json += ",\"feat_repeat_browse_cycles\":\"" + String(featRepeatBrowseCycles) + "\"";
  json += ",\"feat_dwell_seconds\":\"" + String(featDwellSeconds) + "\"";
  json += ",\"feat_demo_follow\":\"" + String(featDemoFollow ? '1' : '0') + "\"";
  json += ",\"feat_clip_follow\":\"" + String(featClipFollow ? '1' : '0') + "\"";
  json += ",\"feat_theme_follow\":\"" + String(featThemeFollow ? '1' : '0') + "\"";
  json += ",\"feat_lang_priority\":\"" + String(featLangPriority ? '1' : '0') + "\"";   // v73
  json += ",\"feat_reels_mode\":\"" + String(g_reelsMode) + "\"";   // v398 : logos reels (0 / 1 / 2)
  json += ",\"reels_auto_new\":\"" + String(g_reelsAutoNew ? '1' : '0') + "\"";
  json += ",\"reels_themes\":\"" + g_reelsChecked + "\"";   // noms assainis [A-Za-z0-9._-] : pas d'echappement JSON necessaire
  json += ",\"reels_seen\":\"" + g_reelsSeen + "\"";
  json += ",\"fw_version\":\"" + String(FW_VERSION_MARKER).substring(12, 16) + "\"";
  json += ",\"panel\":\"" + panelProfileName() + "\"";   // v446 : profil de dalle en cours
  json += ",\"rgb_order\":\"" + String(kRgbOrders[g_rgbOrder]) + "\"";   // v429 : ordre des couleurs de la dalle (RGB | RBG | GRB | GBR | BRG | BGR)
  // v428 : canal du build (stable | alpha), verrouille a la compilation ; adresses du canal pour la page (manifeste, installateur USB, releases)
  json += ",\"fw_channel\":\"" FW_CHANNEL "\",\"fw_mu\":\"" FW_MANIFEST_URL "\",\"fw_iu\":\"" FW_INSTALL_URL "\",\"fw_ru\":\"" FW_RELEASES_URL "\"";
  json += anonStats ? ",\"census\":\"1\"" : ",\"census\":\"0\"";   // v441 : capacite pour le toolkit (le DMD envoie lui-meme son recensement ; 0 = coupe)
  json += ",\"platform\":\"esp32\"";   // v3.97 : materiel annonce au toolkit (le Pi annonce "rpi") : compare la bonne version publiee (cle version / pi du manifeste)
  json += ",\"scripts_bundle\":\"" + g_scriptBundle + "\"";
  json += ",\"ota_last\":\"" + jsonEscape(g_otaLast) + "\"";
  json += ",\"rb_age\":\"" + String(g_firstUdpSeenMs ? (unsigned long)((millis() - g_firstUdpSeenMs) / 1000UL) : 0UL) + "\"";
  json += ",\"wifi_enabled\":\"" + String(wifiEnabled ? '1' : '0') + "\"";
  json += ",\"wifi_ssid\":\"" + jsonEscape(wifiSSID) + "\"";
  json += ",\"wifi_password\":\"" + jsonEscape(wifiPassword) + "\"";
  json += ",\"wifi_static_enabled\":\"" + String(wifiStaticEnabled ? '1' : '0') + "\"";
  json += ",\"wifi_static_ip\":\"" + jsonEscape(wifiStaticIP) + "\"";
  json += ",\"wifi_gateway\":\"" + jsonEscape(wifiGateway) + "\"";
  // v77 -- parametres de la connexion ACTUELLE (detection) : la page Wi-Fi s'en sert pour pre-remplir l'IP statique (IP, passerelle, masque, DNS)
  if (WiFi.status() == WL_CONNECTED)
  {
    json += ",\"wifi_cur_ip\":\"" + WiFi.localIP().toString() + "\"";
    json += ",\"wifi_cur_gw\":\"" + WiFi.gatewayIP().toString() + "\"";
    json += ",\"wifi_cur_mask\":\"" + WiFi.subnetMask().toString() + "\"";
    json += ",\"wifi_cur_dns\":\"" + WiFi.dnsIP(0).toString() + "\"";
  }
  json += ",\"wifi_subnet\":\"" + jsonEscape(wifiSubnet) + "\"";
  json += ",\"wifi_dns1\":\"" + jsonEscape(wifiDNS1) + "\"";
  json += ",\"wifi_dns2\":\"" + jsonEscape(wifiDNS2) + "\"";
  json += ",\"bluetooth_enabled\":\"" + String(bluetoothEnabled ? '1' : '0') + "\"";
  json += ",\"bluetooth_name\":\"" + jsonEscape(bluetoothName) + "\"";
  json += ",\"recalbox_ip\":\"" + jsonEscape(rbListCsv()) + "\""; json += ",\"recalbox_active\":\"" + jsonEscape(recalboxIP) + "\""; json += ",\"btn_level\":\"" + String(g_btnLevel) + "\",\"btn_low_ms\":\"" + String((unsigned long)g_btnLowMs) + "\",\"btn_armed\":\"" + String(g_btnArmed ? 1 : 0) + "\""; json += ",\"boot_reason\":\"" + jsonEscape(g_bootReason) + "\",\"uptime_s\":\"" + String((unsigned long)(millis() / 1000UL)) + "\""; json += ",\"recalbox_target\":\"" + String(recalboxTarget) + "\"";
  json += ",\"clock_enabled\":\"" + String(clockEnabled ? '1' : '0') + "\"";
  json += ",\"clock_theme\":\"" + String(clockTheme) + "\"";
  json += ",\"clock_themes_mask\":\"" + String(clockThemeMask) + "\"";
  json += ",\"clock_neon_style\":\"" + String(clockNeonStyle) + "\"";   // v404
  {
    char neonColorBuf[8];
    snprintf(neonColorBuf, sizeof(neonColorBuf), "#%02X%02X%02X", clockNeonR, clockNeonG, clockNeonB);
    json += ",\"clock_neon_color\":\"" + String(neonColorBuf) + "\"";
  }
  json += ",\"clock_neon_color_enabled\":\"" + String(clockNeonCustomColor ? '1' : '0') + "\"";
  json += ",\"clock_interval\":\"" + String(clockIntervalGifs) + "\"";
  json += ",\"clock_interval_min\":\"" + String(clockIntervalMin) + "\"";
  json += ",\"clock_duration\":\"" + String(clockDuration) + "\"";
  json += ",\"clock_tz\":\"" + jsonEscape(clockTimeZone) + "\"";
  for (int i = 0; i < 4; i++) { json += ",\"clk_anim_" + String(i) + "\":\"" + colorHex(clockAnimCol[i]) + "\""; json += ",\"clk_digit_" + String(i) + "\":\"" + colorHex(clockDigitCol[i]) + "\""; }   // v103
  json += ",\"btn_enabled\":\"" + String(btnEnabled ? "1" : "0") + "\"";   // v82 -- bouton physique
  json += ",\"btn_pin\":\"" + String(btnPin) + "\"";
  json += ",\"btn_act_short\":\"" + String(btnActShort) + "\"";
  json += ",\"btn_act_double\":\"" + String(btnActDouble) + "\"";
  json += ",\"btn_act_long\":\"" + String(btnActLong) + "\"";
  json += ",\"btn_act_vlong\":\"" + String(btnActVLong) + "\"";
  json += ",\"btn_long_ms\":\"" + String(btnLongMs) + "\"";
  json += ",\"bright_sched_on\":\"" + String(brightSchedOn ? "1" : "0") + "\"";   // v357
  json += ",\"bright_sched\":\"" + brightSchedStr + "\"";
  json += ",\"btn_vlong_ms\":\"" + String(btnVLongMs) + "\"";
  json += ",\"deco_qtheme\":\"" + jsonEscape(decoQuoteTheme) + "\"";   // v100
  json += ",\"sports_leagues\":\"" + jsonEscape(sportsLeagues) + "\",\"sports_teams\":\"" + jsonEscape(sportsTeams) + "\",\"sports_next\":\"" + String(sportsNext ? 1 : 0) + "\"";   // v405
  json += ",\"deco_amb\":\"" + String(decoAmbStyle) + "\"";
  json += ",\"deco_liqobj\":\"" + String(decoLiqObj) + "\"";   // v114 : avec / sans objet flottant (widget Liquide)
  json += ",\"deco_lava_oil\":\"" + colorHex(decoAmbCol[8][0]) + "\"" + ",\"deco_lava_wax\":\"" + colorHex(decoAmbCol[8][1]) + "\"";   // v107
  for (int n = 1; n <= 7; n++) { json += ",\"deco_amb_ca_" + String(n) + "\":\"" + colorHex(decoAmbCol[n][0]) + "\",\"deco_amb_cb_" + String(n) + "\":\"" + colorHex(decoAmbCol[n][1]) + "\""; }   // v311   // v92
  for (int i = 0; i < DECO_EV_COUNT; i++) {
    String v = "";
    if (decoEvDate[i] && decoEvName[i].length()) { char d8[12]; snprintf(d8, sizeof(d8), "%04lu-%02lu-%02lu", (unsigned long)(decoEvDate[i] / 10000), (unsigned long)((decoEvDate[i] / 100) % 100), (unsigned long)(decoEvDate[i] % 100)); v = decoEvName[i] + "|" + String(d8) + "|" + String(decoEvYearly[i] ? 1 : 0) + "|" + String(decoEvOn[i] ? 1 : 0); }   // v353 : 4e champ = actif
    json += ",\"deco_ev_" + String(i + 1) + "\":\"" + jsonEscape(v) + "\"";
  }
  json += ",\"deco_lat\":\"" + String(decoLat, 4) + "\""; json += ",\"deco_lon\":\"" + String(decoLon, 4) + "\""; json += ",\"deco_place\":\"" + jsonEscape(decoPlace) + "\"";   // v91
  json += ",\"deco_bg\":\"" + String(decoWidgetsOnly ? 1 : 0) + "\""; json += ",\"deco_trigger\":\"" + String(decoTrigMode) + "\""; json += ",\"deco_main_order\":\"" + String(decoMainOrder) + "\""; json += ",\"deco_add_mode\":\"" + String(decoAddMode) + "\""; json += ",\"deco_add_count\":\"" + String(decoAddCount) + "\"";   // v86
  for (int i = 0; i < DECO_ITEM_COUNT; i++) { json += ",\"deco_mode_" + String(i) + "\":\"" + String(decoMode[i]) + "\""; json += ",\"deco_dur_" + String(i) + "\":\"" + String(decoDur[i]) + "\""; }   // v85
  json += ",\"deco_win\":\"";   // v119 : « id@HH:MM-HH:MM/jours;... », widgets regles seulement
  { bool first = true; for (int i = 0; i < DECO_ITEM_COUNT; i++) for (int k = 0; k < DECO_WIN_SLOTS && decoWin[i][k]; k++) { char b[24]; decoWinFormat(decoWin[i][k], b, sizeof(b)); if (!first) json += ';'; first = false; json += String(i) + "@" + b; } }   // v122 : une entree par plage (id repete)
  json += "\"";
  json += "}";
  Serial.println("[WEB] load: " + String(millis() - t0) + "ms"); // DIAGNOSTIC TEMPORAIRE
  netStep("load JSON construit");
  sendJsonBounded(json);
  netStep("load envoye");
}

// Lecture de l'etat "generation de playlist active ?" -- utilisee pour
// garder les handlers listes ci-dessous en dehors de toute generation en
// cours, meme regle que les autres handlers SD deja gardes (upload/
// creation-suppression de dossier/suppression de playlist) : une
// ecriture/lecture SD concurrente avec playlistGenStep() (meme contexte
// d'execution que ces handlers, mais au milieu d'un lot de fichiers en
// cours) serait a risque.
static bool plGenIsActive()
{
  // plGenStatusMutex retire (2026-08-10) : plus d'acces concurrent
  // possible, tout tourne desormais dans loop() (voir playlistGenStep()).
  return g_plGenStatus.active;
}

// v343 -- liste des NOMS d'un repertoire par opendir/readdir (VFS, point de montage /sd) : SD.openNextFile() OUVRE chaque entree (~70 ms par entree sur cette carte : /lsgifdirs 1,1 s, /lsplaylists 0,5 s, boucle web bloquee d'autant).
// dirsOnly : true = sous-repertoires seulement, false = fichiers seulement ; suffix : filtre sur la fin du nom (nullptr = aucun). Retourne le nombre de noms ajoutes a json (virgules incluses), -1 si le repertoire ne s'ouvre pas (l'appelant retombe sur l'ancienne methode).
static int vfsListNames(const char *dirPath, bool dirsOnly, const char *suffix, String &json)
{
  DIR *d = opendir((String("/sd") + dirPath).c_str());
  if (!d) return -1;
  int n = 0; const size_t sl = suffix ? strlen(suffix) : 0;
  while (struct dirent *e = readdir(d)) {
    const char *nm = e->d_name;
    if (nm[0] == '.' && (nm[1] == 0 || (nm[1] == '.' && nm[2] == 0))) continue;
    if ((e->d_type == DT_DIR) != dirsOnly) continue;
    if (strncmp(nm, "_saison_", 8) == 0) continue;   // v401 -- playlist mixee GENEREE (_saison_mix.txt) : jamais proposee
    if (sl) { const size_t l = strlen(nm); if (l < sl || strcmp(nm + l - sl, suffix) != 0) continue; }
    if (n) json += ",";
    json += "\""; json += nm; json += "\""; n++;
  }
  closedir(d);
  return n;
}
static void handleWebConfigListPlaylists()
{
  unsigned long t0 = millis(); // DIAGNOSTIC TEMPORAIRE (2026-07-30) -- lenteur page rapportee hors generation, y compris hors upload
  // Rafraichissement silencieux (pas une action utilisateur explicite) --
  // renvoie une liste vide plutot qu'une erreur 409 pendant une generation.
  if (plGenIsActive()) {
    Serial.println("[WEB] lsplaylists: generation active, liste vide (" + String(millis() - t0) + "ms)"); // DIAGNOSTIC TEMPORAIRE
    webServer->send(200, "application/json", "[]");
    return;
  }
  String json = "[";
  int n = vfsListNames("/playlists", false, ".txt", json);   // v343
  File dir; if (n < 0) { n = 0; json = "["; dir = SD.open("/playlists"); }   // repli : ancienne methode
  if (dir && dir.isDirectory()) {
    bool first = true;
    File entry = dir.openNextFile();
    while (entry) {
      String name = String(entry.name());
      int slash = name.lastIndexOf('/');
      if (slash >= 0) name = name.substring(slash + 1);
      if (!entry.isDirectory() && name.endsWith(".txt") && !name.startsWith("_saison_")) {   // v401 : sans la playlist mixee generee
        if (!first) json += ",";
        json += "\"" + name + "\""; first = false; n++;
      }
      entry.close(); entry = dir.openNextFile();
      delay(1);
    }
    dir.close();
  }
  json += "]";
  Serial.println("[WEB] lsplaylists: " + String(n) + " playlist(s) en " + String(millis() - t0) + "ms, maxalloc=" + String(ESP.getMaxAllocHeap())); // DIAGNOSTIC TEMPORAIRE
  sendJsonBounded(json);
}

// Chemin du fichier maitre interne (plan cache_master_gifs, simplification
// 2026-08-01 -- voir commentaire de filterMasterIntoFile() plus bas pour
// l'historique complet). Extension ".dat" (distincte de toute playlist
// ".txt") : jamais confondu avec une playlist nulle part, MAIS desormais
// tenu a jour AUTOMATIQUEMENT par deux mecanismes independants (plus de
// bouton "Resynchroniser" manuel, retire avec tousSyncTask()) : (1) tout
// upload web vers un dossier deja connu OU nouveau via
// handleWebConfigAddToPlaylistsBatch() (cache_master_gifs.dat est toujours
// une cible d'ajout inconditionnelle), (2) l'embarquement automatique d'un
// dossier a sa premiere apparition dans une generation de playlist (voir
// playlistGenTask() plus bas). Defini ici (avant sa premiere utilisation
// dans ce fichier, handleWebConfigListGifDirs() juste en dessous).
#define TOUS_MASTER_PATH "/playlists/cache_master_gifs.dat"

// B (plan cache_master_gifs) -- RETIRE (2026-08-02, retour test reel) : le
// compte de fichiers par dossier (scan de TOUS_MASTER_PATH ici +
// /lsgifdircount a la coche) a ete retire a titre de test pour isoler sa
// contribution eventuelle a la pression heap observee pendant cette session
// (crash reel out-of-memory dans WebServer::_parseForm() pendant un upload,
// voir changelog). Retour a la version simple (liste de noms uniquement),
// tri alphabetique cote JS conserve (pur JS, sans cout heap firmware).
// v383 -- /gifs/_boot/ (animations de demarrage) : dossier PROTEGE. Masque dans la liste des dossiers (v361), suppression REFUSEE, et seuls les 6 fichiers d'animation connus peuvent y etre
// envoyes (Mode 19 de la boite a outils) : la page web ne peut ni le vider ni y deposer autre chose.
static bool bootAnimProtectedDir(const String &d) { String x = d; x.trim(); x.toLowerCase(); return x == "_boot"; }
static bool bootAnimNameOk(const String &n)
{
  static const char *ok[] = {"boot_anim.raw565pack", "boot_halloween.raw565pack", "boot_noel.raw565pack", "boot_nouvelan.raw565pack", "boot_valentin.raw565pack", "boot_paques.raw565pack"};
  for (size_t i = 0; i < sizeof(ok) / sizeof(ok[0]); i++) if (n.equalsIgnoreCase(ok[i])) return true;
  return false;
}

static void handleWebConfigListGifDirs()
{
  unsigned long t0 = millis(); // DIAGNOSTIC TEMPORAIRE (2026-07-30)
  if (plGenIsActive()) {
    Serial.println("[WEB] lsgifdirs: generation active, liste vide (" + String(millis() - t0) + "ms)"); // DIAGNOSTIC TEMPORAIRE
    webServer->send(200, "application/json", "[]");
    return;
  }
  String json = "[";
  int n = vfsListNames("/gifs", true, nullptr, json);   // v343
  File dir; if (n < 0) { n = 0; json = "["; dir = SD.open("/gifs"); }   // repli : ancienne methode
  if (dir && dir.isDirectory()) {
    bool first = true;
    File entry = dir.openNextFile();
    while (entry) {
      if (entry.isDirectory()) {
        String name = String(entry.name());
        int slash = name.lastIndexOf('/');
        if (slash >= 0) name = name.substring(slash + 1);
        if (!first) json += ",";
        json += "\"" + name + "\"";
        first = false; n++;
      }
      entry.close(); entry = dir.openNextFile();
      delay(1);
    }
    dir.close();
  }
  json += "]";
  // v361 -- /gifs/_boot/ (animation de demarrage) n'est pas un dossier de GIF : masque dans la liste
  json.replace("\"_boot\",", ""); json.replace(",\"_boot\"", ""); if (json == "[\"_boot\"]") json = "[]";
  Serial.println("[WEB] lsgifdirs: " + String(n) + " dossier(s) en " + String(millis() - t0) + "ms, maxalloc=" + String(ESP.getMaxAllocHeap())); // DIAGNOSTIC TEMPORAIRE
  sendJsonBounded(json);
}

// v92 -- handleWebConfigListGifFiles()/handleWebConfigGifCount() (listing du
// CONTENU d'un dossier, compteur de fichiers) retires : aucune page reelle
// ne les appelle plus, la navigation/suppression fichier par fichier ayant
// ete abandonnee (decision produit anterieure) -- voir plan de
// reconstruction.

// Forward declaration -- definie plus bas avec le cache g_plRefCache*, mais
// invalidee ici (creation/suppression de playlist) et dans
// handleWebConfigDeletePlaylist().
static void invalidatePlaylistRefCache();

// Machine a etats non-bloquante de generation de playlist, appelee depuis
// loop() par petits pas bornes (PLGEN_MAX_FILES_PER_STEP=20, voir
// playlistGenStep()) -- ARCHITECTURE ACTUELLE depuis le 2026-08-10.
//
// Historique (pour comprendre pourquoi ce n'est PAS une tache FreeRTOS
// dediee, contrairement a ce qu'on pourrait attendre d'un scan potentiellement
// long) : entre le 2026-07-30 et le 2026-08-10, cette generation tournait sur
// sa propre tache FreeRTOS (playlistGenTask()), protegee par 2 mutex
// (sdAccessMutex partage avec gifPlayFrameCompat()/openNextGif(), pris a
// CHAQUE frame affichee ; plGenStatusMutex pour ce statut). Cette architecture
// a ete identifiee par bissection sur materiel reel (voir memoire projet)
// comme le point de bascule d'un deadlock mqttTask/LWIP touchant le
// fonctionnement NORMAL du DMD (MQTT + affichage GIF continu, pas seulement
// pendant une generation) -- mecanisme exact non elucide malgre une
// investigation poussee (aucune fonction de cette zone ne s'executait
// pourtant pendant les scenarios qui plantaient). Priorite utilisateur
// explicite : fiabilite MQTT/affichage (coeur du projet) avant confort de
// generation de playlist (bonus) -- retour a une machine a etats dans
// loop(), plus aucun mutex, plus aucune tache dediee.
//
// Compromis assume : pendant une generation ACTIVE (action rare, declenchee
// manuellement), l'affichage GIF/le serveur web peuvent etre legerement
// moins fluides qu'avec la tache dediee (chaque appel de playlistGenStep()
// traite jusqu'a PLGEN_MAX_FILES_PER_STEP fichiers avant de rendre la main a
// loop(), donc un cout borne mais non nul par iteration -- contrairement au
// fonctionnement normal hors generation, ou le cout est litteralement nul,
// un seul if).
//
// POST /generate-playlist initialise g_plGenScan/g_plGenStatus et repond
// immediatement ("STARTED") ; playlistGenStep() (appelee depuis loop() a
// chaque iteration) prend le relais des le prochain tour. GET
// /generate-playlist-status lit g_plGenStatus (struct definie dans
// RecalBox_DMD.ino avant #include "web_config.h", meme raison que
// MqttCommand : web_config.h l'utilise avant sa "vraie" position dans le
// fichier) -- lecture directe, aucun mutex necessaire (playlistGenStep()
// tourne dans le meme contexte d'execution, loop(), que ce handler HTTP).
// POST /generate-playlist-stop pose juste stopRequested, playlistGenStep()
// se termine proprement a son prochain appel.
//
// playlistGenStep() ne touche JAMAIS gif/display/currentMode directement
// (proprietes de loop()) -- seulement g_plGenStatus. C'est loop() qui,
// periodiquement, lit cet instantane et met a jour l'ecran DMD si le mode
// config est actif (voir webDmdOverlayLine2()/RecalBox_DMD.ino, loop()).

// Texte DMD compact -- fonction pure (pas de lecture de globals), utilisable
// a la fois depuis playlistGenTask() et depuis loop() (overlay progression).
// "Scan: <nom> (i/total) X/Y" pouvait depasser 30 caracteres, largement
// au-dessus de ce qu'un panneau 128px affiche sans defilement, et les mises
// a jour frequentes interrompaient le defilement avant un tour complet
// (illisible en pratique, retour utilisateur 2026-07-28) -- nom tronque a 10
// caracteres, pas de prefixe/index (deja visibles sur la page web). Comptage
// du total cible par dossier retire (meme date, demande explicite) : un 2e
// listing complet doublait l'exposition aux lenteurs SD deja documentees
// pour un gain d'affichage juge trop couteux.
String plGenDmdText(const String &dirName, int count)
{
  String n = dirName;
  if (n.length() > 10) n = n.substring(0, 10) + "..";
  return n + " " + String(count);
}

// Forward declaration -- definie plus bas avec deleteFolderRecursive() (meme
// fonction de suppression tolerante FAT32 lecture-seule), utilisee par
// playlistGenTask() pour supprimer la playlist partielle en cas d'arret
// demande par l'utilisateur.
static bool forceDeleteFile(const String &path);

// Ecrit buf dans f en verifiant le nombre reel d'octets ecrits (2026-07-30) :
// File::print() peut ecrire MOINS que demande sans lever d'erreur -- valeur
// de retour jamais verifiee jusqu'ici dans tout ce fichier, a chaque flush
// intermediaire de buffer (toutes les fonctions de scan/filtrage). Perte de
// donnees SILENCIEUSE confirmee en test reel (2026-07-30) : 15 fichiers
// consecutifs (meme prefixe, meme dossier) manquants dans _master_gifs.txt
// apres un scan complet reussi sans aucune erreur signalee -- un seul flush
// partiel explique exactement ce genre de trou contigu. Reessaie jusqu'a 3
// fois la partie non ecrite (delay(2) entre tentatives, laisse une chance a
// un hoquet SPI/SD transitoire de se resorber) avant d'abandonner avec un
// avertissement explicite (perte de donnees rarissime mais au moins visible
// au lieu de silencieuse).
// Retourne false si une partie du buffer n'a pas pu etre ecrite meme apres
// retries (2026-07-30) : permet a l'appelant de signaler le resultat comme
// suspect (voir hadWriteLoss dans playlistGenTask()/filterMasterIntoFile())
// plutot que de faire confiance a un fichier potentiellement troue en
// silence.
static bool writeBufChecked(File &f, const String &buf)
{
  size_t total = buf.length();
  size_t offset = 0;
  int attempts = 0;
  while (offset < total && attempts < 3) {
    // buf.substring(offset) SEULEMENT si necessaire (offset>0, cas de retry
    // rarissime) -- BUG CORRIGE (2026-07-30) : appeler substring(0) sur
    // CHAQUE tentative dupliquait inutilement tout le buffer (encore ~1000
    // octets a allouer) juste pour appeler print(), en plus de buf lui-meme
    // -- sous heap deja critique (confirme en test reel : maxalloc=8692 au
    // demarrage de la tache, degrade ensuite), cette allocation supplementaire
    // echouait silencieusement (String::substring() sur allocation ratee
    // renvoie une chaine VIDE, pas une erreur) -- print("") renvoie alors 0,
    // faussement interprete comme un echec d'ecriture SD alors que c'etait
    // uniquement ce correctif lui-meme qui aggravait la pression heap.
    size_t w = (offset == 0) ? f.print(buf) : f.print(buf.substring(offset));
    if (w == 0) { attempts++; delay(2); continue; }
    offset += w;
  }
  if (offset < total) {
    Serial.println("[WEB] writeBufChecked: PERTE DE DONNEES -- " + String(total - offset) + "/" + String(total) + " octets non ecrits apres retries");
    return false;
  }
  return true;
}

// Forward declarations -- definies plus bas dans ce fichier, mais utilisees
// par playlistGenTask()/handleWebConfigGeneratePlaylist() ci-dessous.
static bool fileContainsNeedle(File &f, const String &needle);
static bool filterMasterIntoFile(const String &dirsCsv, File &outFile, int &linesWrittenOut, bool &hadWriteLossOut, String &errOut);
static bool appendMatchingLines(const String &srcPath, const String &wantedCsv, const String &destPath, bool &hadWriteLossOut);

// ETAT PERSISTANT (2026-08-10, retour a l'architecture non-tache -- voir
// changelog v54) : porte la generation "hybride" (cache+scan) d'un appel de
// playlistGenStep() a l'autre puisqu'il n'y a plus de pile de tache dediee
// pour le faire. Remplace l'ancien PlaylistGenRequest (retire) + les
// variables locales de l'ancienne playlistGenTask()/scanFoldersToPlaylistFile().
// name/cachedDirsCsv/uncachedDirsCsv/fullMarker : meme sens qu'avant (voir
// handleWebConfigGeneratePlaylist() -- repartition decidee selon la
// presence de chaque dossier dans TOUS_MASTER_PATH ; fullMarker ecrit tel
// quel en tete du fichier de sortie, marqueur "# FULL:"). Un seul champ
// "phase" pilote la progression -- pas de mutex necessaire : playlistGenStep()
// tourne exclusivement dans loop() (meme contexte d'execution que
// gifPlayFrameCompat()/openNextGif()), donc plus aucun acces SD concurrent
// entre 2 threads (voir aussi sdAccessMutex, retire -- RecalBox_DMD.ino).
enum PlGenPhase { PLGEN_PHASE_IDLE, PLGEN_PHASE_CACHE, PLGEN_PHASE_SCAN };
struct PlGenScanState
{
  PlGenPhase phase = PLGEN_PHASE_IDLE;
  String name;
  String cachedDirsCsv;
  String uncachedDirsCsv;
  String fullMarker;
  File   outFile;
  bool   hadWriteLoss = false;
  int    totalGifsFromCache = 0;
  int    totalGifsScanned = 0;
  // Position courante dans la phase scan
  int    parseIdx = 0;
  int    dirIdx = 0;
  String curDirName;
  File   curDir;
  bool   dirOpen = false;
  String buf;
  int    curDirGifs = 0;
};
static PlGenScanState g_plGenScan;

// Meme ordre de grandeur que l'ancienne playlistGenStep() (v94, avant la
// tache dediee) -- borne le cout d'un appel pour ne jamais bloquer loop()
// (donc l'affichage GIF/MQTT) plus de quelques millisecondes d'affilee.
static const int PLGEN_MAX_FILES_PER_STEP = 20;

// Finalise une generation arretee (bouton Arreter ou heap critique) --
// meme comportement qu'avant (fichier partiel supprime si le heap le
// permet, sinon laisse sur la SD).
static void plGenFinalizeStopped(bool lowHeapAbort)
{
  if (g_plGenScan.dirOpen) { g_plGenScan.curDir.close(); g_plGenScan.dirOpen = false; }
  if (g_plGenScan.outFile) g_plGenScan.outFile.close();
  String outputPath = "/playlists/" + g_plGenScan.name + ".txt";
  if (ESP.getMaxAllocHeap() >= 4096) {
    forceDeleteFile(outputPath);
  } else {
    Serial.println("[WEB] playlistGenStep: heap trop bas pour nettoyer " + g_plGenScan.name + ".txt (fichier partiel laisse sur SD, maxalloc=" + String(ESP.getMaxAllocHeap()) + ")");
  }
  if (lowHeapAbort) {
    Serial.println("[WEB] playlistGenStep: heap insuffisant, " + g_plGenScan.name + ".txt annulee/supprimee");
  } else {
    Serial.println("[WEB] playlistGenStep: arret demande, " + g_plGenScan.name + ".txt annulee/supprimee");
  }
  g_plGenStatus.resultMsg = lowHeapAbort
    ? "Memoire insuffisante, playlist supprimee. Redemarrez le DMD puis reessayez"
    : "Generation annulee, playlist supprimee";
  g_plGenStatus.active = false;
  g_plGenStatus.done = true;
  g_plGenScan.phase = PLGEN_PHASE_IDLE;
}

// Finalise une generation reussie -- meme logique qu'avant (embarquement
// automatique dans le fichier maitre, message hybride/simple).
static void plGenFinalizeOk()
{
  // Flush final du reliquat (dernier bloc accumule sous le seuil de 1000
  // caracteres) -- meme comportement que l'ancien "flush final" en fin de
  // scanFoldersToPlaylistFile().
  if (g_plGenScan.buf.length() > 0) {
    if (!writeBufChecked(g_plGenScan.outFile, g_plGenScan.buf)) g_plGenScan.hadWriteLoss = true;
    g_plGenScan.buf = "";
  }
  if (g_plGenScan.outFile) g_plGenScan.outFile.close();
  // Pure RAM, pas de SD -- doit imperativement s'executer AVANT le flip
  // active=false ci-dessous : cet ordre garantit qu'un handler HTTP voyant
  // active=false ne peut lire ce cache qu'apres qu'il ait ete invalide.
  invalidatePlaylistRefCache();

  String outputPath = "/playlists/" + g_plGenScan.name + ".txt";
  int adoptedDirCount = 0;
  if (g_plGenScan.uncachedDirsCsv.length() > 1) {
    int cp = 1;
    while (cp < (int)g_plGenScan.uncachedDirsCsv.length()) { int cc = g_plGenScan.uncachedDirsCsv.indexOf(',', cp); if (cc < 0) break; adoptedDirCount++; cp = cc + 1; }
    bool adoptWriteLoss = false;
    bool adoptOk = appendMatchingLines(outputPath, g_plGenScan.uncachedDirsCsv, TOUS_MASTER_PATH, adoptWriteLoss);
    size_t masterSizeAfter = 0;
    File chk = SD.open(TOUS_MASTER_PATH, FILE_READ);
    if (chk) { masterSizeAfter = chk.size(); chk.close(); }
    Serial.println("[WEB] playlistGenStep: embarquement cache -- adoptOk=" + String(adoptOk ? "1" : "0") + " writeLoss=" + String(adoptWriteLoss ? "1" : "0") + " tailleCacheApres=" + String((unsigned long)masterSizeAfter) + " octets");
    if (adoptWriteLoss) g_plGenScan.hadWriteLoss = true;
  }

  int totalGifs = g_plGenScan.totalGifsFromCache + g_plGenScan.totalGifsScanned;
  bool hybrid = (g_plGenScan.cachedDirsCsv.length() > 1 && g_plGenScan.uncachedDirsCsv.length() > 1);
  String resultMsg;
  if (hybrid) {
    resultMsg = "OK: " + String(totalGifs) + " GIFs (" + String(g_plGenScan.totalGifsFromCache) + " depuis le cache + " + String(g_plGenScan.totalGifsScanned) + " nouvellement scannes";
    if (adoptedDirCount > 0) resultMsg += ", " + String(adoptedDirCount) + " dossier(s) ajoute(s) au cache";
    resultMsg += ") dans la playlist " + g_plGenScan.name + ".txt";
  } else {
    resultMsg = "OK: " + String(totalGifs) + " GIFs ajoutes dans la playlist " + g_plGenScan.name + ".txt";
    if (adoptedDirCount > 0) resultMsg += " (" + String(adoptedDirCount) + " dossier(s) ajoute(s) au cache)";
  }
  if (g_plGenScan.hadWriteLoss) resultMsg += " (ATTENTION: ecriture incomplete detectee, regenerez cette playlist pour verifier)";
  Serial.println("[WEB] " + resultMsg);
  g_plGenStatus.resultMsg = resultMsg;
  g_plGenStatus.active = false;
  g_plGenStatus.done = true;
  g_plGenScan.phase = PLGEN_PHASE_IDLE;
}

// Avance la generation d'un pas borne, appelee depuis loop() a CHAQUE
// iteration -- cout quasi nul quand aucune generation n'est active (un seul
// if). Remplace playlistGenTask() (tache FreeRTOS dediee, 2026-07-30 ->
// 2026-08-10) : la tache (et sdAccessMutex, le mutex qu'elle partageait avec
// gifPlayFrameCompat()/openNextGif()) a ete identifiee par bissection sur
// materiel reel comme le point de bascule d'un deadlock mqttTask/LWIP qui
// touchait le fonctionnement normal (MQTT + affichage GIF continu) --
// mecanisme exact non elucide malgre une investigation poussee, mais la
// disparition du crash a la revert de cette architecture est reproductible.
// Priorite utilisateur explicite : fiabilite MQTT/affichage > generation de
// playlist non-bloquante -- voir memoire projet. Toute la logique metier
// (generation hybride cache+scan, marqueur FULL, embarquement automatique,
// garde-fous heap, detection perte d'ecriture) est preservee a l'identique,
// seul le mecanisme d'execution change (etapes bornees depuis loop() au lieu
// d'une tache separee).
void playlistGenStep()
{
  if (!g_plGenStatus.active) return;

  if (g_plGenStatus.stopRequested)
  {
    plGenFinalizeStopped(false);
    return;
  }
  // Garde-fou heap critique (2026-07-29, crash reel : abort() par allocation
  // heap echouee) -- conserve a l'identique, verifie une fois par appel
  // (au lieu d'une fois par fichier dans l'ancienne version tache) puisque
  // chaque appel est deja borne a PLGEN_MAX_FILES_PER_STEP fichiers.
  if (ESP.getMaxAllocHeap() < 4096)
  {
    Serial.println("[WEB] playlistGenStep: heap critique (maxalloc=" + String(ESP.getMaxAllocHeap()) + "), arret propre du scan");
    plGenFinalizeStopped(true);
    return;
  }

  if (g_plGenScan.phase == PLGEN_PHASE_CACHE)
  {
    // Portion "deja en cache" (generation hybride, plan cache_master_gifs) --
    // quasi instantanee (filtrage texte, ne touche jamais /gifs/), traitee
    // en un seul appel comme avant.
    String marker = "# FULL:" + g_plGenScan.fullMarker + "\n";
    if (!writeBufChecked(g_plGenScan.outFile, marker)) g_plGenScan.hadWriteLoss = true;
    if (g_plGenScan.cachedDirsCsv.length() > 1) {
      int linesWritten = 0;
      bool cacheWriteLoss = false;
      String err;
      filterMasterIntoFile(g_plGenScan.cachedDirsCsv, g_plGenScan.outFile, linesWritten, cacheWriteLoss, err);
      if (cacheWriteLoss) g_plGenScan.hadWriteLoss = true;
      g_plGenScan.totalGifsFromCache = linesWritten;
    }
    if (g_plGenScan.uncachedDirsCsv.length() <= 1) { plGenFinalizeOk(); return; }
    g_plGenScan.phase = PLGEN_PHASE_SCAN;
    return; // laisse le scan commencer au prochain appel
  }

  // Phase scan -- SEULEMENT sur les dossiers pas encore couverts par le
  // fichier maitre, par blocs bornes a PLGEN_MAX_FILES_PER_STEP fichiers.
  int processed = 0;
  while (processed < PLGEN_MAX_FILES_PER_STEP)
  {
    if (!g_plGenScan.dirOpen)
    {
      if (g_plGenScan.parseIdx > (int)g_plGenScan.uncachedDirsCsv.length()) { plGenFinalizeOk(); return; }
      int comma = g_plGenScan.uncachedDirsCsv.indexOf(',', g_plGenScan.parseIdx);
      String dirName = (comma < 0) ? g_plGenScan.uncachedDirsCsv.substring(g_plGenScan.parseIdx) : g_plGenScan.uncachedDirsCsv.substring(g_plGenScan.parseIdx, comma);
      dirName.trim();
      g_plGenScan.parseIdx = (comma < 0) ? (int)(g_plGenScan.uncachedDirsCsv.length() + 1) : (comma + 1);
      if (dirName.length() == 0) continue; // segment vide (virgules successives)

      g_plGenScan.dirIdx++;
      g_plGenScan.curDirName = dirName;
      g_plGenScan.curDirGifs = 0;
      g_plGenStatus.curDirName = dirName;
      g_plGenStatus.dirIdx = g_plGenScan.dirIdx;
      g_plGenStatus.curDirGifs = 0;

      g_plGenScan.curDir = SD.open(("/gifs/" + dirName).c_str());
      g_plGenScan.dirOpen = g_plGenScan.curDir && g_plGenScan.curDir.isDirectory();
      if (!g_plGenScan.dirOpen && g_plGenScan.curDir) g_plGenScan.curDir.close();
      continue; // reprend la boucle -- ouvre le fichier ou passe au dossier suivant au prochain tour
    }

    File f = g_plGenScan.curDir.openNextFile();
    if (!f) { g_plGenScan.curDir.close(); g_plGenScan.dirOpen = false; continue; }
    if (!f.isDirectory()) {
      String fname = String(f.name());
      if (fname.endsWith(".gif")) {
        g_plGenScan.buf += "/gifs/" + g_plGenScan.curDirName + "/" + fname + "\n";
        g_plGenScan.totalGifsScanned++;
        g_plGenScan.curDirGifs++;
        if (g_plGenScan.buf.length() > 1000) {
          if (!writeBufChecked(g_plGenScan.outFile, g_plGenScan.buf)) g_plGenScan.hadWriteLoss = true;
          g_plGenScan.buf = "";
        }
      }
    }
    f.close();
    g_plGenStatus.curDirGifs = g_plGenScan.curDirGifs;
    g_plGenStatus.totalGifs = g_plGenScan.totalGifsFromCache + g_plGenScan.totalGifsScanned;
    processed++;
  }
  // Fin du lot borne -- laisse loop() continuer (MQTT/affichage GIF),
  // playlistGenStep() sera rappelee au prochain tour pour continuer
  // exactement ou elle s'est arretee (curDir reste ouvert entre 2 appels).
}

// Coeur du filtrage de TOUS_MASTER_PATH, ECRIT DIRECTEMENT dans un File
// deja ouvert (outFile) -- partage par filterPlaylistFromMaster()
// (playlist entierement en cache, chemin synchrone avec son propre
// temp+rename) et playlistGenTask() (portion "deja en cache" d'une
// generation hybride, ecrite directement dans le fichier de sortie deja
// proprietaire de la tache). Meme algorithme de lecture par blocs de 512
// octets que handleWebConfigPlaylistDirs() (pending += buf, decoupage sur
// '\n', report du reliquat, PLUS traitement de la derniere ligne sans '\n'
// final -- piege facile a oublier en adaptant ce motif). Ne touche JAMAIS
// /gifs/.
static bool filterMasterIntoFile(const String &dirsCsv, File &outFile, int &linesWrittenOut, bool &hadWriteLossOut, String &errOut)
{
  linesWrittenOut = 0;
  hadWriteLossOut = false;
  File src = SD.open(TOUS_MASTER_PATH, FILE_READ);
  if (!src) { errOut = "fichier maitre introuvable"; return false; }

  // ",dir1,dir2," -- meme convention que "seen" dans handleWebConfigPlaylistDirs().
  // reserve() : bug reel confirme en test materiel -- sans reservation
  // prealable, String::operator+=() peut echouer SILENCIEUSEMENT sous heap
  // critique (maxalloc=4596 observe) en pleine boucle de concatenation,
  // faisant purement et simplement disparaitre un ou plusieurs dossiers de
  // "wanted" SANS AUCUNE ERREUR VISIBLE -- 5 GIFs obtenus au lieu de ~11000
  // attendus (tous les dossiers coches) sur ce test precis. Une seule
  // grosse allocation en amont (au lieu de N petites reallocations
  // incrementales, chacune un point de defaillance silencieux distinct) et
  // une verification explicite de son succes transforment ce risque en
  // echec net et immediat plutot qu'un resultat faux et muet.
  String wanted = ",";
  if (!wanted.reserve(dirsCsv.length() + 4)) {
    src.close();
    errOut = "memoire insuffisante (liste de dossiers)";
    return false;
  }
  {
    int start = 0;
    while (true) {
      int comma = dirsCsv.indexOf(',', start);
      String d = (comma < 0) ? dirsCsv.substring(start) : dirsCsv.substring(start, comma);
      d.trim();
      if (d.length() > 0) wanted += d + ",";
      if (comma < 0) break;
      start = comma + 1;
    }
  }

  int written = 0;
  bool hadWriteLoss = false;
  String outBuf;
  const size_t BUFSZ = 512;
  char buf[BUFSZ + 1];
  String pending;
  // reserve() (meme classe de bug que "wanted" plus haut) : pending ne
  // depasse jamais vraiment BUFSZ + une ligne (il est retaille a son
  // reliquat apres chaque bloc), donc une seule petite reservation en amont
  // evite les N reallocations incrementales repetees (une par bloc lu,
  // potentiellement des centaines sur un gros fichier maitre) qui sont
  // sinon autant de points de defaillance silencieuse individuels sous heap
  // critique -- une desynchronisation de pending corrompt le decoupage en
  // lignes pour TOUT le reste du fichier, pas seulement la ligne courante.
  pending.reserve(BUFSZ + 256);
  int chunkCount = 0;
  while (true) {
    int n = src.read((uint8_t *)buf, BUFSZ);
    if (n <= 0) break;
    buf[n] = 0;
    pending += buf;
    int lineStart = 0;
    while (true) {
      int nl = pending.indexOf('\n', lineStart);
      if (nl < 0) break;
      String line = pending.substring(lineStart, nl);
      line.trim();
      // Segment dossier = meme extraction que handleWebConfigPlaylistDirs()
      // (indexOf('/', 6) sur le chemin entier) -- jamais un test de
      // sous-chaine naif : "Arcade" ne doit pas matcher dans "Arcade2".
      if (line.startsWith("/gifs/")) {
        int s2 = line.indexOf('/', 6);
        if (s2 > 6) {
          String dir = line.substring(6, s2);
          if (wanted.indexOf("," + dir + ",") >= 0) {
            outBuf += line + "\n";
            written++;
            if (outBuf.length() > 1000) { if (!writeBufChecked(outFile, outBuf)) hadWriteLoss = true; outBuf = ""; }
          }
        }
      }
      lineStart = nl + 1;
    }
    pending = pending.substring(lineStart); // reliquat (ligne a cheval sur 2 blocs) pour le prochain tour
    if ((size_t)n < BUFSZ) break;
    ++chunkCount; delay(1); // DELFIX : yield() ne laisse PAS tourner IDLE0 (priorite 0) -> chien de garde ; delay(1) a chaque bloc
  }
  pending.trim();
  if (pending.startsWith("/gifs/")) { // derniere ligne sans retour a la ligne final
    int s2 = pending.indexOf('/', 6);
    if (s2 > 6) {
      String dir = pending.substring(6, s2);
      if (wanted.indexOf("," + dir + ",") >= 0) { outBuf += pending + "\n"; written++; }
    }
  }
  if (outBuf.length() > 0) { if (!writeBufChecked(outFile, outBuf)) hadWriteLoss = true; }
  src.close();

  linesWrittenOut = written;
  hadWriteLossOut = hadWriteLoss;
  return true;
}

// Filtre le fichier maitre interne (TOUS_MASTER_PATH) vers outputPath (via
// filterMasterIntoFile() ci-dessus), en ecrivant d'abord le marqueur
// "# FULL:" (voir handleWebConfigAddToPlaylistsBatch()) -- toute selection
// DMD porte toujours sur des dossiers entiers. Chemin RAPIDE : dirsCsv est
// entierement couvert par le cache -- tourne directement dans le thread
// loop() (meme raison que handleWebConfigPlaylistDirs()/
// handleWebConfigAddToPlaylistsBatch() qui font deja ca sans tache ni mutex
// : aucune lenteur SD localisee possible sur un fichier texte). Ecrit
// d'abord dans outputPath+".flt" puis remplace atomiquement
// (forceDeleteFile + rename), jamais d'ecriture directe sur outputPath.
static bool filterPlaylistFromMaster(const String &dirsCsv, const String &outputPath, const String &fullMarker,
                                      int &linesWrittenOut, bool &hadWriteLossOut, String &errOut)
{
  String tmpPath = outputPath + ".flt";
  if (SD.exists(tmpPath.c_str())) SD.remove(tmpPath.c_str());
  File out = SD.open(tmpPath.c_str(), FILE_WRITE);
  if (!out) { errOut = "ecriture impossible"; return false; }

  bool hadWriteLoss = false;
  String marker = "# FULL:" + fullMarker + "\n";
  if (!writeBufChecked(out, marker)) hadWriteLoss = true;

  int written = 0;
  bool innerWriteLoss = false;
  bool ok = filterMasterIntoFile(dirsCsv, out, written, innerWriteLoss, errOut);
  if (innerWriteLoss) hadWriteLoss = true;
  out.close();
  if (!ok) { forceDeleteFile(tmpPath); return false; }

  if (SD.exists(outputPath.c_str())) forceDeleteFile(outputPath);
  SD.rename(tmpPath.c_str(), outputPath.c_str());

  // Nettoyage des compagnons perimes -- meme pattern que handleWebConfigDeletePlaylist().
  {
    String base = outputPath.substring(outputPath.lastIndexOf('/') + 1);
    int dot = base.lastIndexOf('.');
    if (dot > 0) base = base.substring(0, dot);
    const char *exts[] = {".cache", ".sig", ".idx"};
    for (int i = 0; i < 3; i++) {
      String p = "/playlists/" + base + exts[i];
      if (SD.exists(p.c_str())) SD.remove(p.c_str());
    }
  }
  invalidatePlaylistRefCache();

  linesWrittenOut = written;
  hadWriteLossOut = hadWriteLoss;
  return true;
}

// B.2.c (plan cache_master_gifs) -- transfere (par ajout, FILE_APPEND) les
// lignes de srcPath dont le dossier appartient a wantedCsv (",dir1,dir2,")
// vers destPath. Utilise pour "adopter" dans TOUS_MASTER_PATH les dossiers
// venant d'etre scannes pour la premiere fois (playlistGenTask()) -- evite
// un second scan de /gifs/, il suffit de relire la playlist qui vient
// elle-meme d'etre ecrite. Cree destPath s'il n'existe pas encore
// (bootstrap organique du fichier maitre, premiere generation de playlist
// jamais lancee sur cette carte). Ignore silencieusement toute ligne qui ne
// commence pas par "/gifs/" (dont le marqueur "# FULL:" en tete de
// srcPath).
static bool appendMatchingLines(const String &srcPath, const String &wantedCsv, const String &destPath, bool &hadWriteLossOut)
{
  hadWriteLossOut = false;
  File src = SD.open(srcPath.c_str(), FILE_READ);
  if (!src) return false;
  File dest = SD.open(destPath.c_str(), FILE_APPEND);
  if (!dest) { src.close(); return false; }

  bool hadWriteLoss = false;
  String outBuf; outBuf.reserve(1200);
  const size_t BUFSZ = 512;
  char buf[BUFSZ + 1];
  String pending; pending.reserve(BUFSZ + 256);
  int chunkCount = 0;
  while (true) {
    int n = src.read((uint8_t *)buf, BUFSZ);
    if (n <= 0) break;
    buf[n] = 0;
    pending += buf;
    int lineStart = 0;
    while (true) {
      int nl = pending.indexOf('\n', lineStart);
      if (nl < 0) break;
      String line = pending.substring(lineStart, nl);
      line.trim();
      if (line.startsWith("/gifs/")) {
        int s2 = line.indexOf('/', 6);
        if (s2 > 6) {
          String dir = line.substring(6, s2);
          if (wantedCsv.indexOf("," + dir + ",") >= 0) { outBuf += line; outBuf += "\n"; }
        }
      }
      lineStart = nl + 1;
    }
    pending = pending.substring(lineStart);
    if (outBuf.length() > 1000) { if (!writeBufChecked(dest, outBuf)) hadWriteLoss = true; outBuf = ""; }
    if ((size_t)n < BUFSZ) break;
    ++chunkCount; delay(1); // DELFIX : yield() ne laisse pas tourner IDLE0
  }
  pending.trim();
  if (pending.startsWith("/gifs/")) {
    int s2 = pending.indexOf('/', 6);
    if (s2 > 6) {
      String dir = pending.substring(6, s2);
      if (wantedCsv.indexOf("," + dir + ",") >= 0) { outBuf += pending; outBuf += "\n"; }
    }
  }
  if (outBuf.length() > 0) { if (!writeBufChecked(dest, outBuf)) hadWriteLoss = true; }
  dest.close();
  src.close();
  hadWriteLossOut = hadWriteLoss;
  return true;
}

static void handleWebConfigGeneratePlaylist()
{
  // plGenStatusMutex retire (2026-08-10) : plus d'acces concurrent
  // possible, tout tourne desormais dans loop() (voir playlistGenStep()).
  bool alreadyActive = g_plGenStatus.active;
  if (alreadyActive) { webServer->send(409, "text/plain", "ERR: generation deja en cours"); return; }
  if (!webServer->hasArg("name") || !webServer->hasArg("dirs")) {
    webServer->send(400, "text/plain", "ERR: manque nom ou dirs"); return;
  }
  String name = webServer->arg("name");
  String dirsRaw = webServer->arg("dirs");
  String outputPath = "/playlists/" + name + ".txt";

  // B.1 (plan cache_master_gifs) -- verification PAR DOSSIER (pas globale)
  // de la presence dans le fichier maitre : cocher un dossier jamais mis en
  // cache aux cotes de dossiers deja en cache produisait auparavant une
  // playlist silencieusement incomplete (l'ancien test global -- "le
  // fichier maitre existe-t-il ?" -- prenait le chemin rapide pour TOUT des
  // qu'il existait, sans verifier que chaque dossier demande y etait
  // reellement represente). cachedDirsCsv/uncachedDirsCsv au format
  // ",dir1,dir2,". allDirsClean : tous les dossiers demandes, "dir1,dir2"
  // sans virgule d'encadrement -- marqueur "# FULL:" ecrit tel quel.
  String cachedDirsCsv = ",", uncachedDirsCsv = ",";
  String allDirsClean;
  {
    File master = SD.exists(TOUS_MASTER_PATH) ? SD.open(TOUS_MASTER_PATH, FILE_READ) : File();
    int start = 0;
    while (true) {
      int comma = dirsRaw.indexOf(',', start);
      String d = (comma < 0) ? dirsRaw.substring(start) : dirsRaw.substring(start, comma);
      d.trim();
      if (d.length() > 0) {
        if (allDirsClean.length() > 0) allDirsClean += ",";
        allDirsClean += d;
        bool inMaster = false;
        if (master) { master.seek(0); inMaster = fileContainsNeedle(master, "/gifs/" + d + "/"); }
        if (inMaster) cachedDirsCsv += d + ","; else uncachedDirsCsv += d + ",";
      }
      if (comma < 0) break;
      start = comma + 1;
    }
    if (master) master.close();
  }

  // Chemin RAPIDE : tous les dossiers demandes sont deja couverts par le
  // fichier maitre -- filtrage texte synchrone (tourne dans loop(), pas de
  // tache), ne touche jamais /gifs/.
  if (uncachedDirsCsv.length() <= 1) {
    int linesWritten = 0;
    bool hadWriteLoss = false;
    String err;
    bool ok = filterPlaylistFromMaster(cachedDirsCsv, outputPath, allDirsClean, linesWritten, hadWriteLoss, err);
    if (ok) {
      String msg = "OK: " + String(linesWritten) + " GIFs (generation rapide)";
      if (hadWriteLoss) msg += " (ATTENTION: ecriture incomplete detectee, regenerez cette playlist pour verifier)";
      Serial.println("[WEB] generate-playlist: " + msg + " -> " + name + ".txt");
      webServer->send(200, "text/plain", msg);
    } else {
      Serial.println("[WEB] generate-playlist: ECHEC filtrage (" + err + ")");
      webServer->send(500, "text/plain", "ERR: " + err);
    }
    return;
  }

  // Chemin hybride/complet (generation en tache de fond, avec progression) :
  // au moins un dossier demande n'est pas encore dans le fichier maitre
  // (soit il n'existe pas du tout -- bootstrap -- soit certains dossiers
  // sont neufs). playlistGenTask() ecrit d'abord la portion cachedDirsCsv
  // (quasi instantanee) puis scanne uniquement uncachedDirsCsv, avant
  // d'adopter automatiquement ces derniers dans le fichier maitre.
  if (!SD.exists("/playlists")) SD.mkdir("/playlists");
  if (SD.exists(outputPath.c_str())) SD.remove(outputPath.c_str());
  File outf = SD.open(outputPath.c_str(), FILE_WRITE);
  if (!outf) { webServer->send(500, "text/plain", "ERR: ecriture impossible"); return; }
  // Reste ouvert -- porte par g_plGenScan.outFile, playlistGenStep() ecrit
  // le marqueur "# FULL:" au tout premier pas (2026-08-10) : plus de
  // fermeture/reouverture, meme handle garde jusqu'a la fin de la
  // generation (ancien commentaire "playlistGenTask() rouvre le fichier"
  // obsolete depuis le retrait de la tache dediee).

  int totalDirsToScan = 0;
  { int cp = 1; while (cp < (int)uncachedDirsCsv.length()) { int cc = uncachedDirsCsv.indexOf(',', cp); if (cc < 0) break; totalDirsToScan++; cp = cc + 1; } }

  // Initialise l'etat persistant -- playlistGenStep() (appelee depuis
  // loop() a chaque iteration) prend le relais au prochain tour, plus de
  // tache FreeRTOS a creer ni de mutex a prendre (2026-08-10, voir
  // changelog v54 : la tache dediee et sdAccessMutex ont ete identifies par
  // bissection materielle comme le point de bascule d'un deadlock
  // mqttTask/LWIP touchant le fonctionnement normal MQTT/affichage GIF --
  // priorite utilisateur explicite : fiabilite avant confort de generation).
  g_plGenStatus = PlaylistGenStatus();
  g_plGenStatus.active = true;
  g_plGenStatus.totalDirs = totalDirsToScan;

  g_plGenScan = PlGenScanState();
  g_plGenScan.name = name;
  g_plGenScan.cachedDirsCsv = cachedDirsCsv;
  g_plGenScan.uncachedDirsCsv = uncachedDirsCsv;
  g_plGenScan.fullMarker = allDirsClean;
  g_plGenScan.outFile = outf;
  g_plGenScan.phase = PLGEN_PHASE_CACHE;

  Serial.println("[WEB] generate-playlist: demarrage " + name + ".txt, dirs=" + dirsRaw + ", heap libre=" + String(ESP.getFreeHeap()) + " maxalloc=" + String(ESP.getMaxAllocHeap()));
  webServer->send(200, "text/plain", "STARTED");
}

static void handleWebConfigGeneratePlaylistStatus()
{
  // plGenStatusMutex retire (2026-08-10) : plus d'acces concurrent possible,
  // playlistGenStep() tourne exclusivement dans loop(), meme contexte que
  // ce handler HTTP (lui-meme appele depuis loop() via handleWebConfig()).
  PlaylistGenStatus snap = g_plGenStatus;
  String json = "{\"active\":" + String(snap.active ? "true" : "false");
  json += ",\"done\":" + String(snap.done ? "true" : "false");
  json += ",\"dir\":\"" + jsonEscape(snap.curDirName) + "\"";
  json += ",\"dirIdx\":" + String(snap.dirIdx);
  json += ",\"totalDirs\":" + String(snap.totalDirs);
  json += ",\"gifs\":" + String(snap.totalGifs);
  json += ",\"curDirGifs\":" + String(snap.curDirGifs);
  json += ",\"result\":\"" + jsonEscape(snap.resultMsg) + "\"}";
  sendJsonBounded(json);
}

// Arret demande par l'utilisateur (bouton "Arreter") : pose juste le drapeau,
// ne touche plus AUCUN File -- playlistGenStep() (2026-08-10, plus de tache
// dediee) reste la SEULE proprietaire de g_plGenScan.outFile/du dossier en
// cours, meme contexte d'execution (loop()) que ce handler HTTP -- elimine
// par construction tout risque de double-fermeture/concurrence. Le nettoyage
// se fait au prochain appel de playlistGenStep() ; le polling web deja en
// place detecte la fin via son chemin normal (!active), sans changement JS
// necessaire.
static void handleWebConfigGeneratePlaylistStop()
{
  bool wasActive = g_plGenStatus.active;
  if (wasActive) g_plGenStatus.stopRequested = true;
  Serial.println(String("[WEB] generate-playlist-stop: ") + (wasActive ? "arret demande" : "rien a arreter"));
  webServer->send(200, "text/plain", wasActive ? "OK: arret demande" : "OK: rien a arreter");
}


// Renvoie la liste (JSON) des dossiers distincts references par une playlist
// existante -- utilise par la page web pour pre-cocher les cases du dossier
// correspondant quand l'utilisateur choisit de modifier une playlist deja
// generee, plutot que de devoir tout re-cocher a la main.
static void handleWebConfigPlaylistDirs()
{
  if (plGenIsActive()) { webServer->send(200, "application/json", "[]"); return; }
  if (!webServer->hasArg("name")) { webServer->send(400, "text/plain", "ERR: manque nom"); return; }
  String name = webServer->arg("name");
  int dotExt = name.lastIndexOf('.');
  if (dotExt > 0) name = name.substring(0, dotExt); // defensif : accepte "nom" ou "nom.txt"
  File f = SD.open(("/playlists/" + name + ".txt").c_str());
  if (!f) { webServer->send(200, "application/json", "[]"); return; }

  // Lecture par blocs fixes + extraction ligne par ligne -- jamais tout le
  // fichier en une seule String (meme raison que fileContainsNeedle : une
  // grosse playlist comme "tous", ~400 Ko, a montre en test reel des
  // blocages de plusieurs dizaines de secondes avec un simple readString()).
  String json = "[";
  String seen = ",";
  bool first = true;
  const size_t BUFSZ = 512;
  char buf[BUFSZ + 1];
  String pending;
  // reserve() (2026-07-30) : bug reel confirme en test materiel -- sur une
  // grosse playlist (ALL2.txt, ~11000 lignes/18 dossiers), reouverte pour
  // modification, un SEUL dossier se retrouvait precoche au lieu de tous.
  // Meme cause que "wanted" dans filterPlaylistFromMaster() : pending +=
  // buf peut echouer silencieusement sous heap critique a l'un des
  // (potentiellement) centaines de blocs lus -- une seule desynchronisation
  // corrompt le decoupage en lignes pour TOUT le reste du fichier, faisant
  // disparaitre la quasi-totalite des dossiers reconnus d'un coup. pending
  // ne depasse jamais vraiment BUFSZ + une ligne (retaille a son reliquat
  // apres chaque bloc) -- une seule petite reservation en amont evite les
  // N reallocations incrementales, chacune un point de defaillance distinct.
  pending.reserve(BUFSZ + 256);
  while (true) {
    int n = f.read((uint8_t *)buf, BUFSZ);
    if (n <= 0) break;
    buf[n] = 0;
    pending += buf;
    int lineStart = 0;
    while (true) {
      int nl = pending.indexOf('\n', lineStart);
      if (nl < 0) break;
      String line = pending.substring(lineStart, nl);
      line.trim();
      if (line.startsWith("/gifs/")) {
        int s2 = line.indexOf('/', 6);
        if (s2 > 6) {
          String dir = line.substring(6, s2);
          if (seen.indexOf("," + dir + ",") < 0) {
            seen += dir + ",";
            if (!first) json += ",";
            json += "\"" + jsonEscape(dir) + "\"";
            first = false;
          }
        }
      }
      lineStart = nl + 1;
    }
    pending = pending.substring(lineStart); // garde le reste incomplet (ligne a cheval sur 2 blocs) pour le prochain tour
    if ((size_t)n < BUFSZ) break;
    delay(1); // DELFIX : rend la main (IDLE0) sur une grosse playlist
  }
  f.close();
  pending.trim();
  if (pending.startsWith("/gifs/")) { // derniere ligne sans retour a la ligne final
    int s2 = pending.indexOf('/', 6);
    if (s2 > 6) {
      String dir = pending.substring(6, s2);
      if (seen.indexOf("," + dir + ",") < 0) {
        if (!first) json += ",";
        json += "\"" + jsonEscape(dir) + "\"";
      }
    }
  }
  json += "]";
  sendJsonBounded(json);
}

static void handleWebConfigDeletePlaylist()
{
  if (plGenIsActive()) { webServer->send(409, "text/plain", "ERR: generation en cours"); return; }
  if (!webServer->hasArg("name")) { webServer->send(400, "text/plain", "ERR: manque nom"); return; }
  String name = webServer->arg("name");
  String base = name;
  int dot = base.lastIndexOf('.');
  if (dot > 0) base = base.substring(0, dot);
  const char *exts[] = {".txt", ".cache", ".sig", ".idx"};
  int deleted = 0;
  for (int i = 0; i < 4; i++) {
    String path = "/playlists/" + base + exts[i];
    if (SD.exists(path.c_str())) { SD.remove(path.c_str()); deleted++; }
  }
  invalidatePlaylistRefCache();
  String msg = "OK: " + String(deleted) + " fichiers supprimes pour " + name;
  Serial.println("[WEB] " + msg);
  webServer->send(200, "text/plain", msg);
}

// v92 -- addFileToPlaylists() (mise a jour PAR FICHIER, relisait chaque
// playlist ligne par ligne a chaque appel) remplacee par le cache RAM
// g_plRefCache*/handleWebConfigAddToPlaylistsBatch() ci-dessous : c'est le
// fix exact du probleme "mise a jour playlist lente, sans buffer" -- un
// seul passage par LOT d'upload (pas par fichier), lecture bufferisee
// File::readString() au lieu de readStringUntil('\n') ligne par ligne.

// Cache RAM : pour g_plRefCacheFolder, liste (CSV) des playlists .txt qui
// referencent deja ce dossier. Invalide (chaine vide) a la creation ou
// suppression d'une playlist -- voir invalidatePlaylistRefCache().
static String g_plRefCacheFolder = "";
static String g_plRefCachePlaylists = "";

static void invalidatePlaylistRefCache() { g_plRefCacheFolder = ""; g_plRefCachePlaylists = ""; }

// Cherche needle dans f SANS charger tout le fichier en memoire (contrairement
// a f.readString(), qui a montre en test reel (2026-07-28) des blocages de
// 40-44s ET un resultat FAUX -- "found=0" pour une playlist "Tous"/~400 Ko
// qui referencait pourtant bien le dossier -- des qu'un fichier depasse
// quelques centaines de Ko avec un heap deja fragmente (maxalloc mesure a
// ~9-10 Ko a ce moment du boot) : la reallocation progressive d'une String
// Arduino jusqu'a des centaines de Ko dans un tas aussi fragmente est soit
// catastrophiquement lente, soit echoue silencieusement en cours de route.
// Lecture par blocs fixes (BUFSZ), avec chevauchement pour ne pas rater une
// correspondance a cheval sur 2 blocs -- cout memoire constant, quelle que
// soit la taille du fichier.
static bool fileContainsNeedle(File &f, const String &needle)
{
  const size_t BUFSZ = 512;
  size_t nlen = needle.length();
  if (nlen == 0 || nlen > 64) return false; // needle attendu court ("/gifs/<dossier>/")
  char buf[BUFSZ + 64];
  size_t carried = 0;
  while (true) {
    int n = f.read((uint8_t *)(buf + carried), BUFSZ);
    if (n <= 0) break;
    size_t total = carried + (size_t)n;
    if (total >= nlen) {
      for (size_t i = 0; i + nlen <= total; i++) {
        if (memcmp(buf + i, needle.c_str(), nlen) == 0) return true;
      }
    }
    size_t keep = (nlen > 1) ? (nlen - 1) : 0;
    if (keep > total) keep = total;
    if (keep > 0) memmove(buf, buf + (total - keep), keep);
    carried = keep;
    if ((size_t)n < BUFSZ) break; // fin de fichier
    delay(1); // DELFIX : rend la main (IDLE0) -- fichier maitre de plusieurs centaines de Ko
  }
  return false;
}

// Meme principe que fileContainsNeedle() ci-dessus, mais pour plusieurs
// chemins candidats en un seul passage streaming sur le fichier (utilise par
// la boucle d'ajout : verifie lesquels des fichiers d'un lot d'upload sont
// deja presents dans une playlist, sans jamais charger tout son contenu en
// memoire). candidates[]/found[] : memes indices, meme taille nCandidates.
static void fileFindExistingPaths(File &f, int nCandidates, const String candidates[], bool found[])
{
  for (int i = 0; i < nCandidates; i++) found[i] = false;
  const size_t BUFSZ = 512;
  char buf[BUFSZ + 300]; // marge pour l'overlap (chemins de fichiers potentiellement longs)
  buf[0] = '\n'; // emule le prefixe "\n"+contenu de l'ancienne version (detecte une correspondance des le tout debut du fichier)
  size_t carried = 1;
  while (true) {
    int n = f.read((uint8_t *)(buf + carried), BUFSZ);
    if (n <= 0) break;
    size_t total = carried + (size_t)n;
    size_t maxOverlap = 0;
    for (int i = 0; i < nCandidates; i++) {
      if (found[i]) continue;
      String withNl = candidates[i] + "\n";
      size_t nlen = withNl.length();
      if (nlen == 0 || nlen > 260) continue;
      if (nlen - 1 > maxOverlap) maxOverlap = nlen - 1;
      if (total >= nlen) {
        const char *needle = withNl.c_str();
        for (size_t p = 0; p + nlen <= total; p++) {
          if (memcmp(buf + p, needle, nlen) == 0) { found[i] = true; break; }
        }
      }
    }
    size_t keep = (maxOverlap > total) ? total : maxOverlap;
    if (keep > 0) memmove(buf, buf + (total - keep), keep);
    carried = keep;
    if ((size_t)n < BUFSZ) break;
    delay(1); // DELFIX : rend la main (IDLE0)
  }
}

// Version "lot" : traite plusieurs fichiers du MEME dossier en un seul
// appel. Meme dossier => memes playlists concernees (via g_plRefCache*), et
// surtout chaque playlist candidate n'est lue qu'UNE FOIS (au lieu d'une
// fois par fichier du lot) pour verifier quels fichiers y sont deja
// presents, puis tous les fichiers manquants sont ajoutes en un seul
// SD.open(FILE_APPEND). Appelee par le JS (uploadGif()) une seule fois a la
// fin de tout un lot d'upload.
static void handleWebConfigAddToPlaylistsBatch()
{
  if (plGenIsActive()) { webServer->send(409, "text/plain", "ERR: generation de playlist en cours"); return; }
  unsigned long tFn0 = millis(); // DIAGNOSTIC TEMPORAIRE (68s constates en test reel 2026-07-28) -- a retirer une fois la cause trouvee
  if (!webServer->hasArg("dir") || !webServer->hasArg("files")) { webServer->send(200, "text/plain", "OK:0"); return; }
  String folder = webServer->arg("dir"); folder.trim();
  String filesArg = webServer->arg("files");
  if (folder.length() == 0 || filesArg.length() == 0) { webServer->send(200, "text/plain", "OK:0"); return; }

  if (g_plRefCacheFolder != folder) {
    g_plRefCacheFolder = folder;
    g_plRefCachePlaylists = "";
    // Detection "quelle playlist reference ce dossier" : lecture bufferisee
    // complete (readString(), reutilisee plus bas dans cette meme fonction
    // pour la verification de doublons) + un seul indexOf(), au lieu d'une
    // relecture ligne par ligne (readStringUntil('\n') + delay(1) PAR
    // LIGNE) -- tres lent des qu'une playlist contient beaucoup d'entrees.
    unsigned long tScan0 = millis(); // DIAGNOSTIC TEMPORAIRE
    int plCount = 0;
    String needle = "/gifs/" + folder + "/";
    // Fichier maitre interne (cache_master_gifs.dat, TOUS_MASTER_PATH) --
    // reintroduit ici explicitement PAR NOM : son extension .dat (changee
    // volontairement pour ne plus jamais etre confondu avec une playlist
    // ailleurs, cf listing) le fait sortir du filtre ".txt" ci-dessous, qui
    // l'aurait sinon exclu de ce scan et donc de la mise a jour automatique
    // lors d'un upload.
    String masterBase = String(TOUS_MASTER_PATH);
    masterBase = masterBase.substring(masterBase.lastIndexOf('/') + 1);
    File plDir = SD.open("/playlists");
    if (plDir && plDir.isDirectory()) {
      File entry = plDir.openNextFile();
      while (entry) {
        String name = String(entry.name());
        int slash = name.lastIndexOf('/');
        String base = (slash >= 0) ? name.substring(slash + 1) : name;
        bool isMaster = (base == masterBase);
        if (!entry.isDirectory() && (base.endsWith(".txt") || isMaster)) {
          plCount++;
          unsigned long tEntry0 = millis(); // DIAGNOSTIC TEMPORAIRE
          bool found;
          if (isMaster) {
            // B (plan cache_master_gifs) -- cache_master_gifs.dat est cense
            // contenir TOUT /gifs/ par construction : il doit toujours etre
            // une cible d'ajout, meme pour un dossier flambant neuf qu'il ne
            // referencait pas encore (contrairement a une playlist
            // utilisateur, ou "n'ajouter que si elle reference deja ce
            // dossier" respecte une selection volontaire).
            found = true;
          } else {
            // Marqueur "# FULL:dossier1,dossier2" (plan cache_master_gifs) --
            // playlist "hybride" (dossiers entiers + selection personnalisee
            // de fichiers dans d'autres dossiers, voir outil PC) : sans ce
            // marqueur, fileContainsNeedle() (juste "cette playlist
            // reference-t-elle AU MOINS UNE ligne de ce dossier ?") ajouterait
            // a tort un nouveau fichier a une playlist qui n'a jamais demande
            // la totalite de ce dossier. Ne lit que la premiere ligne (peu
            // couteux) ; playlist "ancien style" sans marqueur -> comportement
            // inchange (fileContainsNeedle() sur tout le fichier).
            String firstLine;
            entry.seek(0);
            char peekBuf[513];
            int pn = entry.read((uint8_t *)peekBuf, sizeof(peekBuf) - 1);
            if (pn > 0) {
              peekBuf[pn] = 0;
              String chunk = String(peekBuf);
              int nl = chunk.indexOf('\n');
              firstLine = (nl >= 0) ? chunk.substring(0, nl) : chunk;
              firstLine.trim();
            }
            if (firstLine.startsWith("# FULL:")) {
              String listCsv = "," + firstLine.substring(7) + ",";
              found = listCsv.indexOf("," + folder + ",") >= 0;
            } else {
              entry.seek(0);
              // entry est deja un handle ouvert sur ce fichier precis (obtenu
              // par iteration via openNextFile(), pas par nom) -- pas besoin
              // de le rouvrir. fileContainsNeedle() lit par blocs fixes (voir
              // plus haut) : evite de charger tout le fichier en memoire,
              // cause reelle des blocages 40-44s mesures en test reel sur
              // "Tous"/"gaming" (l'ancienne hypothese "recherche par nom" a
              // ete infirmee par un test dedie).
              found = fileContainsNeedle(entry, needle);
            }
          }
          Serial.println("[WEB] plscan " + base + " " + String(millis() - tEntry0) + "ms found=" + String(found ? "1" : "0")); // DIAGNOSTIC TEMPORAIRE
          if (found) {
            if (g_plRefCachePlaylists.length() > 0) g_plRefCachePlaylists += ",";
            g_plRefCachePlaylists += base;
          }
        }
        entry.close(); entry = plDir.openNextFile();
        delay(1);
      }
      plDir.close();
    }
    Serial.println("[WEB] add-to-playlists-batch: scan " + String(plCount) + " playlist(s) en " + String(millis() - tScan0) + "ms, maxalloc=" + String(ESP.getMaxAllocHeap())); // DIAGNOSTIC TEMPORAIRE
  }

  unsigned long tAppend0 = millis(); // DIAGNOSTIC TEMPORAIRE
  int totalAppended = 0;

  // Chemins candidats du lot, calcules une seule fois (identiques pour
  // toutes les playlists candidates ci-dessous) -- bornes a MAX_BATCH_FILES,
  // largement au-dessus des lots observes en usage reel (jusqu'a ~15).
  const int MAX_BATCH_FILES = 64;
  String candidates[MAX_BATCH_FILES];
  int nCand = 0;
  {
    int fstart = 0;
    while (fstart <= (int)filesArg.length() && nCand < MAX_BATCH_FILES) {
      int fcomma = filesArg.indexOf(',', fstart);
      String fname = (fcomma < 0) ? filesArg.substring(fstart) : filesArg.substring(fstart, fcomma);
      fname.trim();
      if (fname.length() > 0) candidates[nCand++] = "/gifs/" + folder + "/" + fname;
      if (fcomma < 0) break;
      fstart = fcomma + 1;
    }
  }

  int pstart = 0;
  while (pstart <= (int)g_plRefCachePlaylists.length()) {
    int pcomma = g_plRefCachePlaylists.indexOf(',', pstart);
    String base = (pcomma < 0) ? g_plRefCachePlaylists.substring(pstart) : g_plRefCachePlaylists.substring(pstart, pcomma);
    if (base.length() > 0) {
      String plPath = "/playlists/" + base;
      // fileFindExistingPaths() lit par blocs fixes (voir fileContainsNeedle
      // plus haut) -- evite de charger toute la playlist en memoire
      // (pl.readString() sur une grosse playlist a montre en test reel des
      // blocages de plusieurs dizaines de secondes, meme cause que le scan
      // de detection ci-dessus).
      bool already[MAX_BATCH_FILES];
      File pl = SD.open(plPath.c_str());
      if (pl) { fileFindExistingPaths(pl, nCand, candidates, already); pl.close(); }
      else { for (int i = 0; i < nCand; i++) already[i] = false; }
      String toAppend;
      for (int i = 0; i < nCand; i++) {
        if (!already[i]) { toAppend += candidates[i] + "\n"; totalAppended++; }
      }
      if (toAppend.length() > 0) {
        File plApp = SD.open(plPath.c_str(), FILE_APPEND);
        if (plApp) { plApp.print(toAppend); plApp.close(); }
      }
    }
    if (pcomma < 0) break;
    pstart = pcomma + 1;
  }
  Serial.println("[WEB] add-to-playlists-batch: dir=" + folder + " -> " + String(totalAppended) + " ajout(s), append=" + String(millis() - tAppend0) + "ms, total=" + String(millis() - tFn0) + "ms"); // DIAGNOSTIC TEMPORAIRE : timings ajoutes
  webServer->send(200, "text/plain", "OK:" + String(totalAppended));
}

// Cree /gifs/<dir> si absent, en route dediee (idempotente, appelee par le
// JS AVANT le premier fichier d'un upload). Decouple la creation de dossier
// du chemin critique de l'upload multipart : le workaround (mkdir + creer/
// supprimer un fichier temoin, necessaire pour eviter un attribut lecture
// seule sur certaines cartes SD) restait auparavant dans UPLOAD_FILE_START,
// ou meme un timeout client elargi ne suffisait pas toujours (requete
// concurrente du flux de donnees fichier en cours de reception). En le
// sortant du multipart, cette requete a son propre budget de temps et le
// dossier existe deja quand l'upload demarre vraiment.
static void handleWebConfigCreateFolder()
{
  if (plGenIsActive()) { webServer->send(409, "text/plain", "ERR: generation de playlist en cours"); return; }
  if (!webServer->hasArg("dir")) { webServer->send(400, "text/plain", "ERR: dossier manquant"); return; }
  String dirName = webServer->arg("dir"); dirName.trim();
  if (dirName.length() == 0) { webServer->send(400, "text/plain", "ERR: dossier manquant"); return; }
  String dirPath = "/gifs/" + dirName;
  webServer->client().setTimeout(15000);
  if (SD.exists(dirPath.c_str())) {
    webServer->client().setTimeout(3000);
    webServer->send(200, "text/plain", "OK: existant");
    return;
  }
  unsigned long t0 = millis();
  bool mkOk = SD.mkdir(dirPath.c_str());
  Serial.println("[WEB] create-folder: mkdir " + dirPath + " -> " + (mkOk ? "OK" : "FAIL") + " (" + String(millis() - t0) + "ms)");
  unsigned long t1 = millis();
  File tmp = SD.open(dirPath + "/.tmp", FILE_WRITE);
  if (tmp) { tmp.close(); SD.remove(dirPath + "/.tmp"); }
  Serial.println("[WEB] create-folder: fichier temoin " + dirPath + " -> " + (tmp ? "OK" : "FAIL") + " (" + String(millis() - t1) + "ms)");
  webServer->client().setTimeout(3000);
  bool ok = SD.exists(dirPath.c_str());
  webServer->send(ok ? 200 : 500, "text/plain", ok ? "OK: cree" : "ERR: creation echouee");
}

static void handleWebConfigUpload()
{
  if (uploadFile) { uploadFile.close(); uploadFile = File(); } // filet de securite -- deja ferme normalement a UPLOAD_FILE_END
  String results = uploadBatchResults;
  int okCount = uploadBatchOkCount;
  // Remis a zero ICI (pas au prochain UPLOAD_FILE_START) : cette requete
  // /upload est entierement terminee, la PROCHAINE sera une requete HTTP
  // independante (nouvelle poignee de main TCP, cf. commentaire pres des
  // variables globales) qui doit repartir d'un accumulateur vide.
  uploadBatchResults = "";
  uploadBatchOkCount = 0;
  if (results.length() == 0) {
    // Ne JAMAIS appeler webServer->send() depuis handleWebConfigUploadFile()
    // (callback UPLOAD_FILE_*) : le client est encore en train d'envoyer le
    // corps multipart a ce moment-la, et une reponse prematuree casse la
    // connexion HTTP en cours (vu cote navigateur comme une erreur reseau).
    // Seul ce handler, appele une fois le corps entierement consomme, a le
    // droit d'envoyer une reponse. Ici : aucun fichier n'a meme atteint
    // UPLOAD_FILE_END (ex. heap critique des le tout debut de la requete).
    String msg = uploadErrorMsg.length() ? uploadErrorMsg : "ERR: aucun fichier recu";
    uploadErrorMsg = "";
    webServer->send(400, "text/plain", msg);
    return;
  }
  String json = "{\"ok\":" + String(okCount) + ",\"files\":[" + results + "]}";
  Serial.println("[WEB] upload batch: " + String(okCount) + " fichier(s) reussi(s) sur cette requete");
  sendJsonBounded(json);
}

static void handleWebConfigUploadFile()
{
  HTTPUpload &upload = webServer->upload();
  if (upload.status == UPLOAD_FILE_START) {
    // Reengage le mode config si necessaire (demande utilisateur 2026-08-02,
    // retour test reel) : apres un crash+reboot en pleine copie, le
    // navigateur relance l'upload tout seul (retry cote JS) SANS recharger
    // de page au prealable -- sur ce boot frais, g_sdOpInProgress est encore
    // false, donc la lecture GIF continue en fond ET MQTT tente de se
    // connecter (bloque uniquement par g_sdOpInProgress, voir mqttTask()
    // dans RecalBox_DMD.ino) pendant l'upload, aggravant la pression heap
    // deja critique. Le forcer ICI, avant meme le premier octet ecrit,
    // garantit le meme etat "config" qu'un upload demarre normalement
    // depuis la page MEDIA deja chargee.
    // Pause inline (PAS triggerWebConfigMode()) : ce dernier peut desormais
    // declencher un reboot cible (v42, voir plus bas) qui envoie sa propre
    // reponse HTTP -- inacceptable ici, le client est encore en train
    // d'envoyer le corps multipart (meme regle que le reste de ce handler,
    // cf. commentaire de handleWebConfigUpload() : jamais de send()
    // premature depuis un callback UPLOAD_FILE_*). En pratique le reboot
    // aurait de toute facon deja eu lieu au chargement de la page MEDIA
    // elle-meme si le heap etait plafonne -- ce chemin ne sert que le cas
    // de reprise auto post-crash sur un boot frais, ou le heap est encore
    // largement suffisant.
    if (!g_sdOpInProgress) {
      // Repli 0.0.0.0 + clearFirstBoot() retire : memes corrections que
      // triggerWebConfigModeSoft() (bug corrige 2026-08-05) -- duplicata
      // volontaire (voir commentaire au-dessus, PAS triggerWebConfigMode()
      // ici a cause du reboot cible qu'il peut declencher).
      String ip = WiFi.localIP().toString();
      if (ip == "0.0.0.0") ip = WiFi.softAPIP().toString();
      if (ip == "0.0.0.0") ip = "192.168.4.1";
      String url = "http://" + ip;
      webDmdSetMainMsg("WEB DMD CONFIG");
      webDmdPause(url, 0xFFE0); g_sdOpPersistentSubMsg = url; g_sdOpPersistentSubMsgColor = 0xFFE0;   // v399 : sans cela le message de fond restait vide et « Enregistrement... » laissait la ligne 2 vide apres 5 s
    }
    uploadCurName = upload.filename;
    { int p = uploadCurName.lastIndexOf('/'); if (p >= 0) uploadCurName = uploadCurName.substring(p + 1); }
    { int p = uploadCurName.lastIndexOf('\\'); if (p >= 0) uploadCurName = uploadCurName.substring(p + 1); }
    if (plGenIsActive()) { uploadErrorMsg = "ERR: generation de playlist en cours"; return; }
    // Timeout client elargi (defaut lib WebServer ~3s) le temps de l'upload :
    // les ecritures SD sous charge peuvent le depasser facilement -> la lib
    // coupe alors la connexion, vu cote navigateur comme ERR_CONNECTION_
    // RESET/TIMED_OUT. Remis a une valeur courte des la fin/l'abandon de
    // chaque fichier (plusieurs fichiers possibles dans la meme requete,
    // voir commentaire pres des variables globales).
    webServer->client().setTimeout(15000);
    uploadErrorMsg = "";
    uploadDir = webServer->arg("dir");
    uploadDir.trim();
    if (uploadDir.length() == 0) {
      uploadErrorMsg = "ERR: dossier cible manquant";
      return;
    }
    if (uploadCurName.length() == 0) { uploadErrorMsg = "ERR: nom fichier invalide"; return; }
    if (bootAnimProtectedDir(uploadDir) && !bootAnimNameOk(uploadCurName)) { uploadErrorMsg = "ERR: dossier reserve aux animations de demarrage"; return; }   // v383
    uploadIsQuote = (webServer->arg("kind") == "quote");   // v100
    uploadIsBg = (webServer->arg("kind") == "qbg");        // v107
    if (uploadIsBg) { const String th = quoteSlug(uploadDir); if (th.length() == 0) { uploadErrorMsg = "ERR: nom de fond invalide"; uploadIsBg = false; return; } uploadDir = th; uploadCurName = th + (webServer->arg("ext") == "col" ? ".col" : ".raw565"); }   // v107 : ext=col = fichier de couleurs du fond
    uploadIsDef = (webServer->arg("kind") == "defimg"); uploadDefOk = false;   // image de secours envoyee par le toolkit (Wi-Fi) : le nom est impose, jamais celui du client
    if (uploadIsDef) uploadCurName = "default.raw565";
    uploadIsSpr = (webServer->arg("kind") == "lqspr");   // v418 : le nom du fichier est celui de `dir` nettoye (slug), jamais celui du client
    if (uploadIsSpr) { const String th = quoteSlug(uploadDir); if (th.length() == 0) { uploadErrorMsg = "ERR: nom de sprite invalide"; uploadIsSpr = false; return; } uploadDir = th; uploadCurName = th + ".spr"; }
    uploadIsWp = (webServer->arg("kind") == "webpack");   // v418 : le nom DOIT etre pack_<8 caracteres hexa minuscules>.bin (rien d'autre n'est ecrit dans /web)
    if (uploadIsWp) {
      bool okn = uploadCurName.length() == 17 && uploadCurName.startsWith("pack_") && uploadCurName.endsWith(".bin");
      for (int i = 5; okn && i < 13; i++) { const char c = uploadCurName[i]; if (!((c >= '0' && c <= '9') || (c >= 'a' && c <= 'f'))) okn = false; }
      if (!okn) { uploadErrorMsg = "ERR: nom de paquet invalide"; uploadIsWp = false; return; }
    }
    if (uploadIsQuote) {
      const String lg = webServer->arg("lang"); const String th = quoteSlug(uploadDir);
      if (!(lg == "fr" || lg == "en" || lg == "es") || th.length() == 0) { uploadErrorMsg = "ERR: theme invalide"; uploadIsQuote = false; return; }
      uploadDir = th; uploadCurName = th + ".txt";
    }
    // Garde heap critique (reintroduite v42 -- perdue lors de la refonte
    // multi-fichiers, voir v91 historique + crash reel v41) : sans ce garde,
    // un heap deja au plus bas au moment du SD.open() plus bas peut faire
    // echouer l'allocation interne du mutex de flux FILE* (newlib) et
    // declencher un abort() direct -- PAS une exception C++, donc jamais
    // rattrapable par le try/catch de handleWebConfig(). Retry-apres-delai
    // pour ne pas refuser un creux transitoire (cf. v91).
    if (ESP.getMaxAllocHeap() < 6000) {
      unsigned long maBefore = ESP.getMaxAllocHeap();
      delay(10);
      unsigned long maAfter = ESP.getMaxAllocHeap();
      Serial.println("[WEB] Upload heap critique initial maxalloc=" + String(maBefore) + ", apres delay(10) maxalloc=" + String(maAfter));
      if (maAfter < 6000) {
        uploadErrorMsg = "ERR: heap critique, reessayez";
        Serial.println("[WEB] Upload refuse (heap critique, maxalloc=" + String(maAfter) + ")");
        return;
      }
      Serial.println("[WEB] Upload : creux transitoire resorbe, poursuite normale");
    }
    String path = "/gifs/" + uploadDir + "/" + uploadCurName;
    String dirPath = "/gifs/" + uploadDir;
    if (uploadIsQuote) {   // v100
      const String lg = webServer->arg("lang");
      path = "/widgets/quotes/" + lg + "/" + uploadCurName; dirPath = "/widgets/quotes/" + lg;
      if (!SD.exists("/widgets")) SD.mkdir("/widgets");
      if (!SD.exists("/widgets/quotes")) SD.mkdir("/widgets/quotes");
    }
    if (uploadIsBg) {   // v107
      path = "/widgets/quotes/bg/" + uploadCurName; dirPath = "/widgets/quotes/bg";
      if (!SD.exists("/widgets")) SD.mkdir("/widgets");
      if (!SD.exists("/widgets/quotes")) SD.mkdir("/widgets/quotes");
    }
    if (uploadIsSpr) {   // v418
      path = "/widgets/liquid/" + uploadCurName; dirPath = "/widgets/liquid";
      if (!SD.exists("/widgets")) SD.mkdir("/widgets");
    }
    if (uploadIsWp) { path = "/web/" + uploadCurName; dirPath = "/web"; }   // v418 : paquet de pages
    if (uploadIsDef) {   // ecrit dans un fichier temporaire : un envoi interrompu ne doit jamais laisser une image de secours tronquee
      path = "/systems/_defaults/default.raw565.tmp"; dirPath = "/systems/_defaults";
      if (!SD.exists("/systems")) SD.mkdir("/systems");
    }
    if (!SD.exists(dirPath.c_str())) {
      // Le JS appelle /create-folder avant le premier fichier -- ce cas ne
      // devrait normalement plus se produire. Filet de securite minimal
      // (pas de workaround fichier-temoin ici : trop lent pour le chemin
      // critique de l'upload, cf. handleWebConfigCreateFolder()).
      SD.mkdir(dirPath.c_str());
      Serial.println("[WEB] Upload: dossier absent au demarrage, mkdir de secours " + dirPath);
    }
    if (SD.exists(path.c_str())) SD.remove(path.c_str());
    uploadFile = SD.open(path.c_str(), FILE_WRITE);
    if (!uploadFile) {
      // Un dossier tout juste cree peut ne pas etre immediatement pret en
      // ecriture sur certaines cartes SD -- une nouvelle tentative apres un
      // court delai resout ce cas sans risquer de casser la connexion HTTP.
      delay(50);
      uploadFile = SD.open(path.c_str(), FILE_WRITE);
      Serial.println("[WEB] Upload: 2e tentative ouverture " + path + " -> " + (uploadFile ? "OK" : "FAIL"));
    }
    uploadStartMs = millis();
    uploadTotalBytes = 0;
    if (!uploadFile) {
      uploadErrorMsg = "ERR: ecriture SD impossible";
      Serial.println("[WEB] Upload start FAIL: " + path);
      return;
    }
    Serial.println("[WEB] Upload start: " + path);
  } else if (upload.status == UPLOAD_FILE_WRITE) {
    webDmdTouch();   // v388 : un televersement long est une activite (pas de reprise automatique)
    if (uploadFile) {
      if (uploadIsDef && uploadTotalBytes >= 8192U) { /* image de secours : exactement 8 192 octets, le reste est ignore (et refuse a la fin si le total n'etait pas 8 192) */ uploadTotalBytes += upload.currentSize; }
      else if (uploadIsBg && uploadTotalBytes >= (uploadCurName.endsWith(".col") ? 32U : 8192U)) { /* v107 : un fond fait exactement 8 192 octets */ }
      else if (uploadIsWp && uploadTotalBytes >= 262144U) { uploadTotalBytes += upload.currentSize; /* v418 : un paquet de pages fait 256 Ko au plus, le reste est ignore (et refuse a la fin) */ }
      else if (uploadIsSpr && uploadTotalBytes >= 131072U) { /* v418 : un sprite fait 128 Ko au plus (serie de vues du plateau tournant), le reste est ignore (et refuse a la fin) */ uploadTotalBytes += upload.currentSize; }
      else if (uploadIsQuote && uploadTotalBytes >= 65536) { /* v100 : theme de citations limite a 64 Ko, le reste est ignore */ }
      else {
        size_t wr = uploadFile.write(upload.buf, upload.currentSize);
        if (wr != upload.currentSize) {   // v361 -- ecriture SD tronquee (carte pleine / erreur) : jusqu'ici silencieux, le fichier restait incomplet et l'envoi etait declare reussi
          Serial.println("[WEB] Upload ECRITURE TRONQUEE " + uploadCurName + " : " + String((unsigned)wr) + "/" + String((unsigned)upload.currentSize) + " o a l'offset " + String((unsigned)uploadTotalBytes));
          uploadErrorMsg = "ERR: ecriture SD incomplete (carte pleine ?)";
          uploadFile.close(); uploadFile = File();
        } else uploadTotalBytes += upload.currentSize;
      }
      delay(1);
    }
  } else if (upload.status == UPLOAD_FILE_END) {
    webServer->client().setTimeout(3000);
    // Accumule le resultat de CETTE part (fichier) dans uploadBatchResults --
    // handleWebConfigUpload() (une seule fois, apres la DERNIERE part de la
    // requete) construit la reponse JSON finale a partir de cet accumulateur.
    if (uploadBatchResults.length() > 0) uploadBatchResults += ",";
    if (uploadFile && uploadIsBg && !uploadCurName.endsWith(".col") && uploadTotalBytes != 8192) {   // v107 : fond de taille incorrecte = supprime et refuse
      uploadFile.close(); uploadFile = File(); SD.remove((String("/widgets/quotes/bg/") + uploadCurName).c_str());
      uploadErrorMsg = "ERR: un fond doit faire 8192 octets (128x32 raw565)";
    }
    if (uploadFile && uploadIsWp && (uploadTotalBytes < 1024 || uploadTotalBytes > 262144U)) {   // v418 : paquet de taille incorrecte = supprime et refuse
      uploadFile.close(); uploadFile = File(); SD.remove((String("/web/") + uploadCurName).c_str());
      uploadErrorMsg = "ERR: un paquet de pages fait entre 1024 et 262144 octets";
    }
    if (uploadFile && uploadIsSpr && (uploadTotalBytes < 12 || uploadTotalBytes > 131072U)) {   // v418 : sprite de taille incorrecte = supprime et refuse
      uploadFile.close(); uploadFile = File(); SD.remove((String("/widgets/liquid/") + uploadCurName).c_str());
      uploadErrorMsg = "ERR: un sprite fait entre 12 et 131072 octets";
    }
    if (uploadFile && uploadIsDef) {   // image de secours : valide la taille, remplace default.raw565 par le temporaire, recharge le cache RAM
      const bool whole = (uploadTotalBytes == 8192);
      uploadFile.close(); uploadFile = File();
      if (!whole) {
        SD.remove("/systems/_defaults/default.raw565.tmp");
        uploadErrorMsg = "ERR: l'image de secours doit faire 8192 octets (128x32 raw565)";
      } else {
        if (SD.exists("/systems/_defaults/default.raw565")) SD.remove("/systems/_defaults/default.raw565");
        if (SD.rename("/systems/_defaults/default.raw565.tmp", "/systems/_defaults/default.raw565")) {
          defaultRaw565Invalidate(); uploadDefOk = true;
          Serial.println("[WEB] Image de secours remplacee (default.raw565, 8192 octets)");
        } else {
          SD.remove("/systems/_defaults/default.raw565.tmp");
          uploadErrorMsg = "ERR: remplacement de l'image de secours impossible";
        }
      }
    }
    if (uploadDefOk) {
      uploadDefOk = false; uploadIsDef = false;
      uploadBatchResults += "{\"name\":\"default.raw565\",\"ok\":true}";
      uploadBatchOkCount++;
    } else if (uploadFile) {
      uploadFile.close();
      uploadFile = File();
      unsigned long dt = millis() - uploadStartMs;
      Serial.println("[WEB] Upload done: " + uploadCurName + " " + String(uploadTotalBytes) + " bytes in " + String(dt) + "ms");
      uploadBatchResults += "{\"name\":\"" + jsonEscape(uploadCurName) + "\",\"ok\":true}";
      uploadBatchOkCount++;
    } else {
      String reason = uploadErrorMsg.length() ? uploadErrorMsg : "ERR: echec";
      Serial.println("[WEB] Upload FAIL: " + uploadCurName + " (" + reason + ")");
      uploadBatchResults += "{\"name\":\"" + jsonEscape(uploadCurName) + "\",\"ok\":false,\"err\":\"" + jsonEscape(reason) + "\"}";
    }
    uploadErrorMsg = "";
    uploadIsDef = false; uploadIsSpr = false; uploadIsWp = false;
  } else if (upload.status == UPLOAD_FILE_ABORTED) {
    webServer->client().setTimeout(3000);
    uploadIsSpr = false; uploadIsWp = false;   // v418
    if (uploadFile) { uploadFile.close(); uploadFile = File(); }
    if (uploadIsDef) { SD.remove("/systems/_defaults/default.raw565.tmp"); uploadIsDef = false; }   // envoi interrompu : le temporaire est jete, default.raw565 reste intact
    Serial.println("[WEB] Upload aborted: " + uploadCurName);
  }
}

// v362 -- GET /boot-anim : taille + empreinte FNV-1a (memes octets que le log [BOOTANIM] du boot : les images entieres du fichier) de /gifs/_boot/boot_anim.raw565pack.
// Sert au toolkit a VERIFIER la copie apres l'envoi (un envoi a deja ete tronque en repondant OK). {"size":0} = fichier absent.
static void handleWebConfigBootAnim()
{
  // v367 -- ?s=<fete> : verifie le fichier de cette fete (halloween, noel, nouvelan, valentin, paques) au lieu de l'animation par defaut ; nom hors liste = refuse
  String path = "/gifs/_boot/boot_anim.raw565pack";
  if (webServer->hasArg("s")) {
    const String s = webServer->arg("s"); bool known = false;
    for (int i = 0; i < BOOT_SEASON_COUNT; i++) if (s == kBootSeasons[i].name) known = true;
    if (!known) { webServer->send(400, "text/plain", "ERR: fete inconnue"); return; }
    path = "/gifs/_boot/boot_" + s + ".raw565pack";
  }
  File f = SD.open(path.c_str(), FILE_READ);
  if (!f) { webServer->send(200, "application/json", "{\"size\":0}"); return; }
  const uint32_t FB = 128 * 32 * 2;
  const uint32_t size = f.size(), whole = (size / FB) * FB;
  uint32_t h = 2166136261u, left = whole;
  uint8_t buf[1024];
  while (left) {
    size_t n = f.read(buf, left < sizeof(buf) ? left : sizeof(buf));
    if (n == 0) break;
    for (size_t i = 0; i < n; i++) { h ^= buf[i]; h *= 16777619u; }
    left -= (uint32_t)n;
    delay(1);
  }
  f.close();
  char out[112];
  snprintf(out, sizeof(out), "{\"size\":%u,\"frames\":%u,\"fnv\":\"%08x\"%s}", (unsigned)size, (unsigned)(size / FB), (unsigned)h, left ? ",\"error\":1" : "");
  webServer->send(200, "application/json", out);
}

// v367 -- GET /boot-season?d=AAAAMMJJ : quelle animation de demarrage serait jouee a cette date, et quels fichiers saisonniers seraient telecharges ? (fonction pure : sert aux essais des fenetres de fetes)
static void handleWebConfigBootSeason()
{
  const uint32_t d = (uint32_t)webServer->arg("d").toInt();
  const int si = bsSeasonAt(d);
  const uint8_t want = bsWantedMask(d);
  String out = "{\"d\":" + String(d) + ",\"fete\":\"" + (si >= 0 ? String(kBootSeasons[si].name) : String("")) + "\",\"telecharger\":[";
  bool first = true;
  for (int i = 0; i < BOOT_SEASON_COUNT; i++) if (want & (1u << i)) { if (!first) out += ","; out += "\"" + String(kBootSeasons[i].name) + "\""; first = false; }
  out += "]}";
  webServer->send(200, "application/json", out);
}

// v401 -- PLAYLISTS SAISONNIERES : GET /season-rules = regles de /playlists/seasons.ini + gravite des chevauchements ; POST /season-rules (corps texte brut, une regle par ligne, ou champ "rules") = remplace tout le fichier.
// Un corps vide supprime les regles. Refus 400 (ligne invalide, plus de PS_MAX_RULES regles) ou 409 (deux regles EXCLUSIVES qui se recouvrent : BLOQUANT ; un chevauchement avec une regle mixee n'est qu'un avertissement, enregistre).
// Pris en compte au prochain demarrage du DMD.
extern int seasonLoadRules(SeasonRule *rules, int maxN);
extern uint32_t g_lastDateYmd;   // RecalBox_DMD.ino (v367)
static int seasonYearNow()
{
  const time_t now = time(nullptr);
  if (now < 1700000000L) return 2026;
  struct tm ti; localtime_r(&now, &ti);
  return ti.tm_year + 1900;
}
static void handleSeasonRulesGet()
{
  SeasonRule rules[PS_MAX_RULES];
  const int n = seasonLoadRules(rules, PS_MAX_RULES);
  const int y = seasonYearNow();
  String out = "{\"n\":" + String(n) + ",\"max\":" + String(PS_MAX_RULES) + ",\"blocking\":" + String(psBlockingPairs(rules, n, y)) + ",\"rules\":[";
  for (int i = 0; i < n; i++) {
    int other; const int worst = psWorstConflict(rules, n, i, y, other);
    if (i) out += ",";
    out += "{\"fete\":\"" + String(rules[i].fete >= 0 ? kBootSeasons[rules[i].fete].name : "") + "\",\"start\":" + String(rules[i].startMD) + ",\"end\":" + String(rules[i].endMD)
         + ",\"playlist\":\"" + jsonEscape(String(rules[i].playlist)) + "\",\"mode\":\"" + (rules[i].mix ? "mix" : "excl") + "\",\"conflict\":" + String(worst) + ",\"with\":" + String(other) + "}";
  }
  out += "]}";
  webServer->send(200, "application/json", out);
}
static void handleSeasonRulesPost()
{
  const String body = webServer->hasArg("rules") ? webServer->arg("rules") : webServer->arg("plain");
  SeasonRule rules[PS_MAX_RULES]; int n = 0, lineNo = 0; int start = 0;
  while (start <= (int)body.length()) {
    int e = body.indexOf('\n', start); if (e < 0) e = body.length();
    String ln = body.substring(start, e); ln.trim(); lineNo++;
    start = e + 1;
    if (!ln.length() || ln[0] == '#' || ln[0] == ';') continue;
    if (n >= PS_MAX_RULES) { webServer->send(400, "application/json", "{\"error\":\"too_many\",\"max\":" + String(PS_MAX_RULES) + "}"); return; }
    if (!psParseLine(ln.c_str(), rules[n]) || !psRuleValid(rules[n])) { webServer->send(400, "application/json", "{\"error\":\"bad_line\",\"line\":" + String(lineNo) + "}"); return; }
    n++;
  }
  const int y = seasonYearNow();
  String pairs = "";
  for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) if (psConflict(rules[i], rules[j], y) == 2) { if (pairs.length()) pairs += ","; pairs += "[" + String(i) + "," + String(j) + "]"; }
  if (pairs.length()) { webServer->send(409, "application/json", "{\"error\":\"overlap\",\"pairs\":[" + pairs + "]}"); return; }
  int warn = 0;
  for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) if (psConflict(rules[i], rules[j], y) == 1) warn++;
  if (!SD.exists("/playlists")) SD.mkdir("/playlists");
  if (SD.exists("/playlists/seasons.ini")) SD.remove("/playlists/seasons.ini");
  if (n > 0) {
    File f = SD.open("/playlists/seasons.ini", FILE_WRITE);
    if (!f) { webServer->send(500, "application/json", "{\"error\":\"sd_write\"}"); return; }
    f.println("# Playlists saisonnieres (une regle par ligne) : fete=<noel|halloween|nouvelan|valentin|paques ou vide>|start=MMJJ|end=MMJJ|playlist=<fichier.txt>|mode=<excl|mix>");
    char buf[200];
    for (int i = 0; i < n; i++) { if (psFormatLine(rules[i], buf, sizeof(buf))) f.println(buf); }
    f.close();
  }
  Serial.println("[SEASON] /season-rules enregistre : " + String(n) + " regle(s), " + String(warn) + " avertissement(s)");
  webServer->send(200, "application/json", "{\"ok\":1,\"n\":" + String(n) + ",\"warn\":" + String(warn) + "}");
}

// v423 -- EXCLUSIONS DE GIFS : GET /game-gifs-exclude = /playlists/game_gifs_exclude.txt tel quel ; POST (corps texte brut ou champ « rules », 8 000 octets au plus) remplace tout le fichier
// (ecrit en .tmp puis renomme : un envoi interrompu ne laisse jamais un fichier tronque ; corps vide = fichier supprime). Le fichier est cree et gere par le toolkit (Mode 21) ; lu par le
// firmware a chaque recherche de GIF (voir ggLoadExcl()). Prise en compte immediate, sans redemarrage.
#define GGX_PATH "/playlists/game_gifs_exclude.txt"
#define GGX_TMP  "/playlists/game_gifs_exclude.tmp"
static void handleGameGifsExcludeGet()
{
  if (plGenIsActive()) { webServer->send(409, "text/plain", "busy"); return; }
  File f = SD.exists(GGX_PATH) ? SD.open(GGX_PATH, FILE_READ) : File();
  if (!f) { webServer->send(200, "text/plain; charset=utf-8", ""); return; }
  webServer->streamFile(f, "text/plain; charset=utf-8");
  f.close();
}
static void handleGameGifsExcludePost()
{
  if (plGenIsActive()) { webServer->send(409, "application/json", "{\"error\":\"busy\"}"); return; }
  const String body = webServer->hasArg("rules") ? webServer->arg("rules") : webServer->arg("plain");
  if (body.length() > 8000) { webServer->send(413, "application/json", "{\"error\":\"too_big\",\"max\":8000}"); return; }
  if (!SD.exists("/playlists")) SD.mkdir("/playlists");
  if (body.length() == 0)
  {
    if (SD.exists(GGX_PATH)) SD.remove(GGX_PATH);
    webServer->send(200, "application/json", "{\"ok\":1,\"n\":0}");
    return;
  }
  if (SD.exists(GGX_TMP)) SD.remove(GGX_TMP);
  File out = SD.open(GGX_TMP, FILE_WRITE);
  if (!out) { webServer->send(500, "application/json", "{\"error\":\"sd_write\"}"); return; }
  const size_t w = out.write((const uint8_t *)body.c_str(), body.length());
  out.close();
  if (w != body.length()) { SD.remove(GGX_TMP); webServer->send(500, "application/json", "{\"error\":\"sd_write\"}"); return; }
  if (SD.exists(GGX_PATH)) SD.remove(GGX_PATH);
  if (!SD.rename(GGX_TMP, GGX_PATH)) { webServer->send(500, "application/json", "{\"error\":\"sd_rename\"}"); return; }
  int n = 0; for (size_t i = 0; i < body.length(); i++) if (body[i] == '\n') n++;
  Serial.println("[GAMEGIF] /game-gifs-exclude enregistre : " + String(body.length()) + " octets, ~" + String(n) + " ligne(s)");
  webServer->send(200, "application/json", "{\"ok\":1,\"bytes\":" + String(body.length()) + "}");
}
static String g_saveNote = "";   // v352 -- complement de la reponse /save (RESTORED / NOPLAYLIST)
// v439 -- etat de l'animation de demarrage (defini dans RecalBox_DMD.ino) : DOIT etre re-ecrit par la sauvegarde web, sinon perdu a chaque sauvegarde (boot_anim_ver perdu = animation jugee absente, nouveau telechargement)
extern int g_bootAnimVer, g_bootAnimTryFw;
extern uint32_t g_bootAnimTryDay;
extern int g_bootSeasonVer[];
static void handleWebConfigSave()
{
  if (g_brightPrevShown) g_clockPreviewAbort = true;   // v118 -- « Enregistrer » arrete l'apercu de luminosite (retour a l'ecran de config)
  // v317 -- GARDE-FOU « page non chargee » : une page dont le chargement (/load) a echoue renvoie TOUS ses champs vides ; l'enregistrer effacait le WiFi (wifi_enabled=0, SSID vide)
  // et le DMD ne rejoignait plus le reseau ni ne montait l'AP (incident du 13/10). Un SSID ou une playlist VIDES envoyes alors qu'une valeur est configuree = signature d'une page vide : refus,
  // rien n'est modifie. Pour vraiment effacer le SSID, envoyer wifi_clear=1.
  if ((webServer->hasArg("wifi_ssid") && webServer->arg("wifi_ssid").length() == 0 && wifiSSID.length() > 0 && !webServer->hasArg("wifi_clear"))
      || (webServer->hasArg("playlist") && webServer->arg("playlist").length() == 0 && playlistName.length() > 0)) {
    Serial.println("[WEB] /save refuse : champs WiFi / playlist vides alors qu'une valeur est configuree (page non chargee ?)");
    webServer->send(409, "text/plain", "ERR: la page n'a pas charge la configuration (champs vides) - rien enregistre, rechargez la page");
    return;
  }
  if (webServer->hasArg("deco_bg") && webServer->arg("deco_bg").toInt() == 1) {   // v352 -- widgets seuls exige au moins un widget actif (horloge comprise) : refus AVANT toute modification
    bool any = false;
    for (int i = 0; i < DECO_ITEM_COUNT; i++) { if (i == 6) continue; String km = "deco_mode_" + String(i); const int m = webServer->hasArg(km) ? webServer->arg(km).toInt() : (int)decoMode[i]; if (m != 0) any = true; }
    if (!any) {
      Serial.println("[WEB] /save refuse : fond widgets seuls sans aucun widget actif");
      webServer->send(409, "text/plain", (uiLanguage == "en") ? "ERROR: Widgets-only background needs at least one widget (or the clock) - nothing saved."
                                       : (uiLanguage == "es") ? "ERROR: el fondo Solo widgets necesita al menos un widget (o el reloj) - no se guardo nada."
                                       : "ERREUR : le fond Widgets seuls demande au moins un widget (ou l'horloge) - rien n'a ete enregistre.");
      return;
    }
  }
  // "brightness" n'est plus obligatoire : chaque page (BASIC/NETWORK/CLOCK/
  // MEDIA) n'envoie que SES propres champs a /save -- l'exiger fait echouer
  // la sauvegarde depuis toutes les pages sauf BASIC.
  if (webServer->hasArg("brightness")) {
    int b = webServer->arg("brightness").toInt();
    if (b >= 0 && b <= 100) {
      screenBrightness = map(b, 0, 100, 0, 255);
      // v55 -- effet immediat sur le DMD des la sauvegarde, sans attendre
      // le prochain reboot (setBrightness8() est sans risque a tout
      // moment, voir commentaire d'en-tete de fichier).
      if (display) display->setBrightness8(screenBrightness);
    }
  }
  g_saveNote = "";   // v352
  if (webServer->hasArg("playlist")) {   // v352 -- choisir une playlist active automatiquement le fond « Playlist de GIFs »
    String np = webServer->arg("playlist");
    if (np.length() > 0) { playlistLast = np; if (np != playlistName) decoWidgetsOnly = false; }
    playlistName = np;
  }
  if (webServer->hasArg("random"))          playlistRandom = webServer->arg("random") == "1";
  if (webServer->hasArg("info"))            showInfo = webServer->arg("info") == "1";
  // v110 -- reglages hi-score/info/description/RA (voir declaration).
  if (webServer->hasArg("feat_hiscore_ingame"))     featHiscoreIngame     = webServer->arg("feat_hiscore_ingame") == "1";
  if (webServer->hasArg("feat_game_gifs"))          featGameGifs          = webServer->arg("feat_game_gifs") == "1";   // v421
  if (webServer->hasArg("feat_game_gifs_mixed"))    featGameGifsMixed     = webServer->arg("feat_game_gifs_mixed") == "1";   // v426
  if (webServer->hasArg("feat_demo_gifs"))          featDemoGifs          = webServer->arg("feat_demo_gifs") == "1";   // v421 : veille demo de jeux
  if (webServer->hasArg("game_gif_count"))          { int v = webServer->arg("game_gif_count").toInt(); gameGifCount = (v < 1) ? 1 : ((v > 5) ? 5 : v); }   // v421
  if (webServer->hasArg("feat_hiscore_browse"))     featHiscoreBrowse     = webServer->arg("feat_hiscore_browse") == "1";
  if (webServer->hasArg("feat_info_ingame"))        featInfoIngame        = webServer->arg("feat_info_ingame") == "1";
  if (webServer->hasArg("feat_info_browse"))        featInfoBrowse        = webServer->arg("feat_info_browse") == "1";
  if (webServer->hasArg("feat_description_ingame")) featDescriptionIngame = webServer->arg("feat_description_ingame") == "1";
  if (webServer->hasArg("feat_description_browse")) featDescriptionBrowse = webServer->arg("feat_description_browse") == "1";
  if (webServer->hasArg("feat_ra_ingame"))          featRaIngame          = webServer->arg("feat_ra_ingame") == "1";
  if (webServer->hasArg("feat_ra_browse"))          featRaBrowse          = webServer->arg("feat_ra_browse") == "1";
  // v1 - 2026-09-17 - safe-modify - BUG REEL trouve en test materiel (Phase 3,
  // RB2) : featVpinballDmd n'avait AUCUN moyen de persistance via le web
  // config -- seule sa lecture au boot depuis config.ini existait
  // (RecalBox_DMD.ino, parsing feat_vpinball_dmd), jamais son ecriture ici.
  // Le flag est retombe silencieusement a false entre 2 sessions de test
  // (cause exacte non confirmee -- probablement un config.ini regenere sans
  // cette cle, absente du formulaire web jusqu'a ce jour) : diagnostique en
  // observant `GET /handshake` repasser de la reponse normale a `404
  // disabled`, sans aucune action delibérée de reactivation possible cote
  // web. Fix : meme convention que les feat_* existants juste au-dessus.
  if (webServer->hasArg("feat_vpinball_dmd"))       featVpinballDmd       = webServer->arg("feat_vpinball_dmd") == "1";
  if (webServer->hasArg("recalbox_native_mode"))    recalboxNativeMode    = webServer->arg("recalbox_native_mode") == "1"; // v66 -- redemarrage requis
  if (webServer->hasArg("feat_ra_window"))          featRaWindow          = webServer->arg("feat_ra_window") == "1";          // v72 -- redemarrage requis
  if (webServer->hasArg("feat_repeat_cycles"))      featRepeatCycles      = constrain(webServer->arg("feat_repeat_cycles").toInt(), 0, 20);
  // v111 -- voir declaration (featRepeatBrowseCycles/featDwellSeconds,
  // RecalBox_DMD.ino). Plancher de securite 3s impose ICI aussi (pas
  // seulement au chargement config.ini) -- demande utilisateur explicite.
  if (webServer->hasArg("feat_repeat_browse_cycles")) featRepeatBrowseCycles = constrain(webServer->arg("feat_repeat_browse_cycles").toInt(), 0, 20);
  if (webServer->hasArg("feat_dwell_seconds"))      featDwellSeconds      = constrain(webServer->arg("feat_dwell_seconds").toInt(), 3, 30);
  if (webServer->hasArg("feat_demo_follow"))        featDemoFollow        = webServer->arg("feat_demo_follow") == "1";
  if (webServer->hasArg("feat_clip_follow"))        featClipFollow        = webServer->arg("feat_clip_follow") == "1";
  if (webServer->hasArg("feat_theme_follow"))
  {
    const bool tf = webServer->arg("feat_theme_follow") == "1";
    if (tf != featThemeFollow) { featThemeFollow = tf; themeApplyWanted(); }   // v234 : effet immediat (theme voulu memorise par CMD=theme)
  }
  if (webServer->hasArg("feat_lang_priority"))      featLangPriority      = webServer->arg("feat_lang_priority") == "1";   // v73 : prend effet au prochain changement de systeme
  {
    // v398 -- logos reels : mode, coche automatique, liste des themes coches ; effet immediat (themeApplyWanted() recharge les index si la selection change)
    bool reelsTouched = false;
    if (webServer->hasArg("feat_reels_mode")) { g_reelsMode = constrain(webServer->arg("feat_reels_mode").toInt(), 0, 2); reelsTouched = true; }
    if (webServer->hasArg("reels_auto_new"))  { g_reelsAutoNew = webServer->arg("reels_auto_new") == "1"; }
    if (webServer->hasArg("reels_themes"))    { g_reelsChecked = reelsSanitizeList(webServer->arg("reels_themes")); reelsTouched = true; }
    if (reelsTouched) themeApplyWanted();
  }
  // v322 -- CAUSE RACINE DES PERTES DE WIFI (13/10) : toute page fusionne les BROUILLONS (localStorage) de TOUTES les pages dans son /save (allBody) ; un brouillon Reseau perime
  // (page chargee a vide) renvoyait wifi_enabled=0 / wifi_static_enabled=0 (les champs vides sont omis, donc le SSID vide n'etait pas vu par le garde-fou) a CHAQUE enregistrement d'une autre
  // page (ex. Widgets). Les reglages WiFi / IP fixe / Bluetooth ne sont donc appliques QUE si la requete porte un SSID non vide (= vraie page Reseau chargee).
  const bool netOk = webServer->hasArg("wifi_ssid") && webServer->arg("wifi_ssid").length() > 0;
  if (!netOk && (webServer->hasArg("wifi_enabled") || webServer->hasArg("wifi_static_enabled") || webServer->hasArg("wifi_static_ip") || webServer->hasArg("bluetooth_enabled"))) Serial.println("[WEB] /save : reglages WiFi / Bluetooth ignores (pas de SSID dans la requete : brouillon d'une autre page)");
  if (netOk && webServer->hasArg("wifi_enabled"))    wifiEnabled = webServer->arg("wifi_enabled") == "1";
  if (webServer->hasArg("wifi_ssid"))       wifiSSID = webServer->arg("wifi_ssid");
  if (webServer->hasArg("wifi_password"))   wifiPassword = webServer->arg("wifi_password");
  if (netOk && webServer->hasArg("wifi_static_enabled")) wifiStaticEnabled = webServer->arg("wifi_static_enabled") == "1";
  if (netOk && webServer->hasArg("wifi_static_ip"))  wifiStaticIP = webServer->arg("wifi_static_ip");
  if (netOk && webServer->hasArg("wifi_gateway"))    wifiGateway = webServer->arg("wifi_gateway");
  if (netOk && webServer->hasArg("wifi_subnet"))     wifiSubnet = webServer->arg("wifi_subnet");
  if (netOk && webServer->hasArg("wifi_dns1"))       wifiDNS1 = webServer->arg("wifi_dns1");
  if (netOk && webServer->hasArg("wifi_dns2"))       wifiDNS2 = webServer->arg("wifi_dns2");
  // v77 -- une IP statique incomplete (IP, passerelle ou masque vide) n'est JAMAIS enregistree comme active : au demarrage le DMD affichait « IP CFG ERR » et retombait en DHCP
  if (wifiStaticEnabled && (wifiStaticIP.length() == 0 || wifiGateway.length() == 0 || wifiSubnet.length() == 0)) { wifiStaticEnabled = false; Serial.println("[WEB] IP statique incomplete : desactivee a l'enregistrement"); }
  if (netOk && webServer->hasArg("bluetooth_enabled")) bluetoothEnabled = webServer->arg("bluetooth_enabled") == "1";
  if (netOk) { g_bootAnimTry = 0; writeConfigFlag("boot_anim_try", "0"); }   // v433 : nouveau reglage Wi-Fi = les 2 essais par jour de telechargement des pages repartent de zero
  if (webServer->hasArg("bluetooth_name"))  bluetoothName = webServer->arg("bluetooth_name");
  if (webServer->hasArg("recalbox_ip"))     rbApplyFromWeb(webServer->arg("recalbox_ip"), webServer->hasArg("recalbox_target") ? webServer->arg("recalbox_target").toInt() : (int)recalboxTarget);   // v316 : liste d'IP (separees par des virgules) + cible
  if (webServer->hasArg("clock_theme"))   { int th = webServer->arg("clock_theme").toInt(); if (th >= -1 && th <= 8) clockTheme = th; }   // v404 : 9 themes (0..8) ; un brouillon navigateur a l'ancienne numerotation est ignore
  if (webServer->hasArg("clock_themes_mask")) { int m = webServer->arg("clock_themes_mask").toInt(); clockThemeMask = (m > 0 && m <= 0x1FF) ? m : 0x1FF; }   // v80 / v404 : 9 themes
  if (webServer->hasArg("clock_neon_style")) { int ns = webServer->arg("clock_neon_style").toInt(); if (ns >= 0 && ns <= 3) clockNeonStyle = ns; }   // v404
  if (webServer->hasArg("clock_neon_color_enabled")) clockNeonCustomColor = webServer->arg("clock_neon_color_enabled") == "1";
  if (webServer->hasArg("clock_neon_color")) {
    String v = webServer->arg("clock_neon_color");
    if (v.startsWith("#") && v.length() == 7) {
      unsigned long cv = strtoul(v.substring(1).c_str(), NULL, 16);
      clockNeonR = (cv >> 16) & 0xFF; clockNeonG = (cv >> 8) & 0xFF; clockNeonB = cv & 0xFF;
    }
  }
  if (webServer->hasArg("clock_interval"))  clockIntervalGifs = webServer->arg("clock_interval").toInt();
  if (webServer->hasArg("clock_interval_min")) clockIntervalMin = webServer->arg("clock_interval_min").toInt();
  for (int i = 0; i < 5; i++) {   // v103 -- couleurs des themes d'horloge ambiants (vide = auto)
    const String ka = "clk_anim_" + String(i), kd = "clk_digit_" + String(i);
    if (webServer->hasArg(ka)) clockAnimCol[i] = hexColor(webServer->arg(ka));
    if (webServer->hasArg(kd)) clockDigitCol[i] = hexColor(webServer->arg(kd));
  }
  if (webServer->hasArg("clock_tz"))        { String tzNew = webServer->arg("clock_tz"); if (tzNew.length() > 0 && tzNew != clockTimeZone) { clockTimeZone = tzNew; setenv("TZ", clockTimeZone.c_str(), 1); tzset(); } }   // v91 : applique tout de suite (avant : seulement au redemarrage)
  // v82 -- bouton physique (page /config/button) : valeurs bornees comme au chargement du boot
  if (webServer->hasArg("btn_enabled"))     btnEnabled = (webServer->arg("btn_enabled").toInt() != 0);
  if (webServer->hasArg("btn_pin"))         { int v = webServer->arg("btn_pin").toInt(); if (v == 0 || v == 21 || v == 2 || (v >= 34 && v <= 39)) btnPin = v; }
  if (webServer->hasArg("btn_act_short"))   { int v = webServer->arg("btn_act_short").toInt();  if (v >= 0 && v <= BTN_ACT_MAX) btnActShort = v; }
  if (webServer->hasArg("btn_act_double"))  { int v = webServer->arg("btn_act_double").toInt(); if (v >= 0 && v <= BTN_ACT_MAX) btnActDouble = v; }
  if (webServer->hasArg("btn_act_long"))    { int v = webServer->arg("btn_act_long").toInt();   if (v >= 0 && v <= BTN_ACT_MAX) btnActLong = v; }
  if (webServer->hasArg("btn_act_vlong"))   { int v = webServer->arg("btn_act_vlong").toInt();  if (v >= 0 && v <= BTN_ACT_MAX) btnActVLong = v; }
  if (webServer->hasArg("btn_long_ms"))     { int v = webServer->arg("btn_long_ms").toInt();    if (v >= 500 && v <= 5000) btnLongMs = v; }
  {   // v357 -- planificateur de luminosite (page Reglages : case ; page /config/brightness : plages)
    bool bsChanged = false;
    if (webServer->hasArg("bright_sched_on")) { const bool v = webServer->arg("bright_sched_on").toInt() != 0; if (v != brightSchedOn) { brightSchedOn = v; bsChanged = true; } }
    if (webServer->hasArg("bright_sched")) { const String before = brightSchedStr; brightSchedSet(webServer->arg("bright_sched")); if (brightSchedStr != before) bsChanged = true; }
    if (bsChanged) brightSchedReapply();
  }
  if (webServer->hasArg("btn_vlong_ms"))    { int v = webServer->arg("btn_vlong_ms").toInt();   if (v >= 3000 && v <= 30000) btnVLongMs = v; }
  // v85 -- decor (page /config/widgets)
  if (webServer->hasArg("deco_qtheme"))      decoQuoteTheme = quoteSlugList(webServer->arg("deco_qtheme"));   // v100/v104 : liste de themes coches
  if (webServer->hasArg("sports_leagues")) { sportsLeagues = sportsCleanList(webServer->arg("sports_leagues"), 3, false); g_sportsDirty = true; }   // v405
  if (webServer->hasArg("sports_teams"))   { sportsTeams = sportsCleanList(webServer->arg("sports_teams"), 4, true); g_sportsDirty = true; }   // v405
  if (webServer->hasArg("sports_next"))    { sportsNext = (webServer->arg("sports_next") == "1"); g_sportsDirty = true; }   // v405
  if (webServer->hasArg("deco_amb"))         { int v = webServer->arg("deco_amb").toInt(); if (v >= 0 && v <= 8) decoAmbStyle = (uint8_t)v; }   // v92
  if (webServer->hasArg("deco_liqobj"))      decoLiqObj = (webServer->arg("deco_liqobj") == "0") ? 0 : 1;   // v114 : avec / sans objet flottant (widget Liquide)
  if (webServer->hasArg("deco_lava_oil")) decoAmbCol[8][0] = hexColor(webServer->arg("deco_lava_oil"));   // v107 : vide = hasard
  if (webServer->hasArg("deco_lava_wax")) decoAmbCol[8][1] = hexColor(webServer->arg("deco_lava_wax"));
  for (int n = 1; n <= 7; n++) { const String ka = "deco_amb_ca_" + String(n), kb = "deco_amb_cb_" + String(n); if (webServer->hasArg(ka)) decoAmbCol[n][0] = hexColor(webServer->arg(ka)); if (webServer->hasArg(kb)) decoAmbCol[n][1] = hexColor(webServer->arg(kb)); }   // v311
  for (int i = 0; i < DECO_EV_COUNT; i++) {
    String k = "deco_ev_" + String(i + 1);
    if (!webServer->hasArg(k)) continue;
    String v = webServer->arg(k); v.trim();
    int a = v.indexOf('|'), b = v.indexOf('|', a + 1);
    decoEvName[i] = ""; decoEvDate[i] = 0; decoEvYearly[i] = 0; decoEvOn[i] = 1;
    if (a > 0 && b > a) {
      String nm = v.substring(0, a), dt = v.substring(a + 1, b); String o;
      const int c4 = v.indexOf('|', b + 1); if (c4 > 0) decoEvOn[i] = (v.substring(c4 + 1).toInt() != 0) ? 1 : 0;   // v353 : 4e champ = actif (absent = actif)
      for (unsigned q = 0; q < nm.length() && o.length() < 40; q++) { char ch = nm[q]; o += (ch < 32 || ch > 126 || ch == '"' || ch == '\\' || ch == '|') ? '?' : ch; }
      int y = dt.substring(0, 4).toInt(), mo = dt.substring(5, 7).toInt(), dd = dt.substring(8, 10).toInt();
      if (o.length() && y >= 2000 && y <= 2100 && mo >= 1 && mo <= 12 && dd >= 1 && dd <= 31) { decoEvName[i] = o; decoEvDate[i] = (uint32_t)y * 10000UL + (uint32_t)mo * 100UL + (uint32_t)dd; decoEvYearly[i] = (v.substring(b + 1).toInt() != 0) ? 1 : 0; }
    }
  }
  if (webServer->hasArg("deco_lat"))         { float v = webServer->arg("deco_lat").toFloat(); if (v >= -90.0f && v <= 90.0f) decoLat = v; }   // v91
  if (webServer->hasArg("deco_lon"))         { float v = webServer->arg("deco_lon").toFloat(); if (v >= -180.0f && v <= 180.0f) decoLon = v; }
  if (webServer->hasArg("deco_place"))       { String s = webServer->arg("deco_place"); s.trim(); String o; for (unsigned k = 0; k < s.length() && o.length() < 24; k++) { char ch = s[k]; o += (ch < 32 || ch > 126 || ch == '"' || ch == '\\') ? '?' : ch; } decoPlace = o; }
  if (webServer->hasArg("deco_bg")) {   // v107 ; v352 : couplage avec la playlist
    const bool nb = (webServer->arg("deco_bg").toInt() == 1);
    if (nb && !decoWidgetsOnly) {   // -> widgets seuls : la playlist en cours est deselectionnee (memorisee)
      if (playlistName.length() > 0) { playlistLast = playlistName; playlistName = ""; }
    } else if (!nb && decoWidgetsOnly) {   // -> playlist de GIFs : on reactive la derniere playlist
      if (playlistName.length() == 0 && playlistLast.length() > 0) { playlistName = playlistLast; g_saveNote = " RESTORED"; }
      else if (playlistName.length() == 0) g_saveNote = " NOPLAYLIST";
    }
    decoWidgetsOnly = nb;
  }
  if (webServer->hasArg("deco_trigger"))     { int v = webServer->arg("deco_trigger").toInt();     decoTrigMode = (v == 1) ? 1 : 0; }   // v87
  if (webServer->hasArg("deco_main_order"))  { int v = webServer->arg("deco_main_order").toInt();  decoMainOrder = (v == 1) ? 1 : 0; }
  if (webServer->hasArg("deco_add_mode"))    { int v = webServer->arg("deco_add_mode").toInt();    decoAddMode = (v == 1) ? 1 : 0; }
  if (webServer->hasArg("deco_add_count"))   { int v = webServer->arg("deco_add_count").toInt();   if (v >= 1 && v <= 10) decoAddCount = (uint8_t)v; }
  if (webServer->hasArg("deco_win")) {   // v119 : la liste remplace TOUTES les plages (vide = aucune)
    const String s = webServer->arg("deco_win");
    uint16_t alwaysMask = 0;
    for (int i = 0; i < DECO_ITEM_COUNT; i++) for (int k = 0; k < DECO_WIN_SLOTS; k++) decoWin[i][k] = 0;
    for (int pos = 0; pos < (int)s.length(); ) {
      const int semi = s.indexOf(';', pos), at = s.indexOf('@', pos), end = semi < 0 ? (int)s.length() : semi;
      const int id = s.substring(pos, end).toInt();
      if (at > pos && at < end && id >= 0 && id < DECO_ITEM_COUNT) {   // v122 : id repete = plages supplementaires (3 max, les suivantes ignorees)
        const char *seg = s.c_str() + at + 1;
        const uint32_t w = decoWinParse(seg);
        for (int k = 0; w && k < DECO_WIN_SLOTS; k++) if (!decoWin[id][k]) { decoWin[id][k] = w; break; }
        if (!w && strlen(seg) >= 19 && !strncmp(seg, seg + 6, 5) && !strncmp(seg + 12, "1234567", 7)) alwaysMask |= (1u << id);   // « toute la journee, 7 jours » = toujours actif : efface les autres plages du widget
      }
      pos = end + 1;
    }
    for (int i = 0; i < DECO_ITEM_COUNT; i++) if (alwaysMask & (1u << i)) for (int k = 0; k < DECO_WIN_SLOTS; k++) decoWin[i][k] = 0;
  }
  for (int i = 0; i < DECO_ITEM_COUNT; i++) {
    String km = "deco_mode_" + String(i), kd = "deco_dur_" + String(i);
    if (webServer->hasArg(km)) { int v = webServer->arg(km).toInt(); if (v >= 0 && v <= 2) decoMode[i] = (uint8_t)v; }
    if (webServer->hasArg(kd)) { int v = webServer->arg(kd).toInt(); if (v >= 1 && v <= 120) decoDur[i] = (uint8_t)v; }
  }
  clockEnabled = (decoMode[0] != 0); clockDuration = decoDur[0];   // v87 -- l'horloge est l'element 0 du decor

  int b = (screenBrightness * 100 + 127) / 255;

  File f = SD.open("/config.tmp", FILE_WRITE);   // v319 : ecriture atomique (voir cfgCommitTmp)
  if (!f) { webServer->send(500, "text/plain", "ERR: SD write failed"); return; }
  // v439 - 2026-12-07 - safe-modify - config.ini LISIBLE A LA MAIN (demande utilisateur) : lignes de commentaire (# en debut de ligne) ajoutees devant chaque groupe de reglages. REGLES (le fichier est relu par plusieurs lecteurs et patche par indexOf(cle + "=") NON ancre en debut de ligne) : (1) jamais de signe egal ni de nom de cle suivi d'un egal dans un commentaire, sinon writeConfigFlags()/cfgBackupOnce() le prendraient pour la vraie ligne ; (2) first_boot= reste la DERNIERE ligne (verification de fin de fichier v328 : 64 derniers octets) ; (3) commentaires sur ligne entiere uniquement, jamais en fin de ligne de valeur (loadConfig() coupe a # et ;). Aucun changement de cle, d'ordre ni de valeur.
  f.println("# ------------------------------------------------------------");
  f.println("# RecalBox DMD - fichier de configuration (config.ini)");
  f.println("# Une ligne qui commence par # est un commentaire.");
  f.println("# Ce fichier est reecrit a chaque sauvegarde depuis la page web : vos");
  f.println("# commentaires sont remplaces par ceux-ci, et toute ligne que la page");
  f.println("# web ne connait pas est supprimee. Les valeurs, elles, sont conservees.");
  f.println("# Apres une modification a la main, redemarrer le DMD.");
  f.println("# N'utilisez ni # ni ; dans une valeur (mot de passe Wi-Fi compris) :");
  f.println("# tout ce qui suit serait ignore.");
  f.println("# 1 signifie active, 0 signifie desactive.");
  f.println("# ------------------------------------------------------------");
  f.println(); f.println("# Info"); f.println("# Afficher les informations du jeu a l'ecran"); f.println("info=" + String(showInfo ? "1" : "0"));
  // language= re-ecrit ici avec la valeur RAM courante (uiLanguage, chargee
  // au boot depuis config.ini puis mise a jour immediatement par
  // handleWebConfigSaveLanguage() a chaque changement de langue) -- bug
  // corrige 2026-08-05, signale par l'utilisateur : cette cle n'etait
  // JAMAIS re-emise par cette reecriture complete de config.ini (utilisee
  // par les pages BASIC/NETWORK/CLOCK/MEDIA), donc silencieusement perdue
  // des la 1ere sauvegarde depuis l'une de ces pages, meme si elle avait ete
  // correctement ecrite par l'outil PC juste avant. handleWebConfigSaveAP()
  // (page AP) n'est PAS concernee : elle patche cle par cle via
  // writeConfigFlag(), qui preserve deja les cles non touchees.
  f.println("# Langue de l'interface : fr, en ou es");
  f.println("language=" + uiLanguage);
  f.println(); f.println("# Affichage"); f.println("# Luminosite de 0 a 100 (pourcent)"); f.println("brightness=" + String(b));
  // v110 -- reglages hi-score/info/description/RA (voir declaration) --
  // remplace la reecriture SCORE_ENABLED/... retiree en v104.
  f.println(); f.println("# Fonctions Recalbox : meilleurs scores, infos, descriptions, RetroAchievements");
  f.println("# Suffixe ingame : pendant une partie. Suffixe browse : en parcourant la liste des jeux.");
  f.println("feat_hiscore_ingame=" + String(featHiscoreIngame ? "1" : "0"));
  f.println("feat_hiscore_browse=" + String(featHiscoreBrowse ? "1" : "0"));
  f.println("feat_info_ingame=" + String(featInfoIngame ? "1" : "0"));
  f.println("feat_info_browse=" + String(featInfoBrowse ? "1" : "0"));
  f.println("feat_description_ingame=" + String(featDescriptionIngame ? "1" : "0"));
  f.println("feat_description_browse=" + String(featDescriptionBrowse ? "1" : "0"));
  f.println("feat_ra_ingame=" + String(featRaIngame ? "1" : "0"));
  f.println("feat_ra_browse=" + String(featRaBrowse ? "1" : "0"));
  f.println(); f.println("# Repetitions (0 a 20) en partie et en navigation, duree d'affichage en secondes (3 a 30)");
  f.println("feat_repeat_cycles=" + String(featRepeatCycles));
  f.println("feat_repeat_browse_cycles=" + String(featRepeatBrowseCycles));
  f.println("feat_dwell_seconds=" + String(featDwellSeconds));
  // v439 : bloc deplace ici depuis le milieu du groupe hi-score (lisibilite) ; l'ordre des cles n'a aucun effet sur la relecture
  f.println(); f.println("# GIFs du jeu : pendant la partie, en veille demo, melanges aux autres, nombre de GIFs");
  f.println("feat_game_gifs=" + String(featGameGifs ? "1" : "0"));          // v421 : sinon perdu a la prochaine sauvegarde (reecriture complete)
  f.println("feat_demo_gifs=" + String(featDemoGifs ? "1" : "0"));          // v421 : GIFs du jeu en veille demo de jeux
  f.println("feat_game_gifs_mixed=" + String(featGameGifsMixed ? "1" : "0"));   // v426 : DOIT figurer ici sinon perdu a la prochaine sauvegarde
  f.println("game_gif_count=" + String(gameGifCount));                    // v421
  f.println(); f.println("# Recensement anonyme (nombre de DMD, version, branche ; aucune donnee personnelle) : 0 pour ne rien envoyer");
  f.println("anon_stats=" + String(anonStats ? "1" : "0"));                // v441 : sinon perdu a la prochaine sauvegarde (reecriture complete)
  f.println(); f.println("# Suivre la Recalbox : veille demo, clips, theme, priorite de la langue");
  f.println("feat_demo_follow=" + String(featDemoFollow ? "1" : "0"));
  f.println("feat_clip_follow=" + String(featClipFollow ? "1" : "0"));
  f.println("feat_theme_follow=" + String(featThemeFollow ? "1" : "0"));
  f.println("feat_lang_priority=" + String(featLangPriority ? "1" : "0"));
  // v398 -- logos reels : DOIVENT figurer ici, sinon perdus a chaque sauvegarde web (meme piege que theme_last).
  f.println(); f.println("# Logos : mode, nouveaux themes automatiques, themes coches et themes deja vus");
  f.println("feat_reels_mode=" + String(g_reelsMode));
  f.println("reels_auto_new=" + String(g_reelsAutoNew ? "1" : "0"));
  f.println("reels_themes=" + g_reelsChecked);
  f.println("reels_seen=" + g_reelsSeen);
  // v239 -- dernier theme / langue / region recus de la Recalbox (reappliques au demarrage) : DOIVENT figurer ici, sinon perdus a chaque sauvegarde web.
  f.println(); f.println("# Memoire ecrite automatiquement (ne pas modifier) : dernier theme, langue et region recus de la Recalbox, derniere date");
  f.println("theme_last=" + g_themeWanted);
  f.println("lang_last=" + g_themeLangWanted);
  f.println("region_last=" + g_themeRegionWanted);
  if (g_lastDateYmd) f.println("last_date=" + String(g_lastDateYmd));   // v401 -- DOIT figurer ici sinon perdu a chaque sauvegarde web : le demarrage SUIVANT (« Enreg. & Redemarrer ») n'aurait aucune date avant la synchro NTP (animation de boot saisonniere et playlist saisonniere ignorees)
  // v1 - 2026-09-17 - safe-modify - meme bug que le commentaire pres du
  // handler /save juste au-dessus (webServer->arg) : cette liste EXPLICITE
  // est TOUT ce qui survit a une sauvegarde depuis BASIC/NETWORK/CLOCK/MEDIA
  // -- feat_vpinball_dmd, absent d'ici jusqu'a ce jour, etait silencieusement
  // remis a false (defaut compile) au boot suivant TOUTE sauvegarde web,
  // meme totalement sans rapport avec vpinball. Cause racine du flag
  // "reinitialise tout seul" observe en Phase 3 (RB2/DMD2).
  f.println(); f.println("# Divers : DMD du Pinball VPX, derniere mise a jour OTA (automatique), fenetre RetroAchievements, mode Recalbox natif");
  f.println("feat_vpinball_dmd=" + String(featVpinballDmd ? "1" : "0"));
  f.println("ota_last=" + g_otaLast);   // v71 -- DOIT figurer ici sinon perdu a chaque sauvegarde web
  f.println("feat_ra_window=" + String(featRaWindow ? "1" : "0")); // v72 -- DOIT figurer ici sinon remis a 0 a chaque sauvegarde web
  f.println("recalbox_native_mode=" + String(recalboxNativeMode ? "1" : "0")); // v66 -- DOIT figurer ici sinon remis a 0 a chaque sauvegarde web (voir commentaire ci-dessus)
  // v439 -- cles ecrites ailleurs par writeConfigFlag() mais OUBLIEES par cette reecriture complete (donc perdues a chaque sauvegarde web depuis leur creation) : copie de l'ordre des couleurs (v429), versions des animations de demarrage (v363/v367), essais de telechargement du jour. Valeurs nulles non ecrites (absent vaut 0). Ces variables sont relues depuis config.ini a chaque demarrage (RecalBox_DMD.ino, setup) ; seule exception, boot_anim_try ecrit juste avant le redemarrage de telechargement (RAM perdue, relue ensuite).
  f.println(); f.println("# Memoire automatique (ne pas modifier) : ordre des couleurs de la dalle, animations de demarrage deja installees, essais de telechargement du jour");
  f.println("rgb_order=" + String(kRgbOrders[g_rgbOrder]));
  { const String pl = panelIniLines(); if (pl.length()) f.println(pl); }   // v446 -- profil de dalle non standard : DOIT figurer ici sinon perdu a chaque sauvegarde web (rien d'ecrit pour le profil standard)
  if (g_bootAnimVer > 0) f.println("boot_anim_ver=" + String(g_bootAnimVer));
  for (int si = 0; si < BOOT_SEASON_COUNT; si++) if (g_bootSeasonVer[si] > 0) f.println(String("boot_ver_") + kBootSeasons[si].name + "=" + String(g_bootSeasonVer[si]));
  if (g_bootAnimTry > 0) f.println("boot_anim_try=" + String(g_bootAnimTry));
  if (g_bootAnimTryFw > 0) f.println("boot_anim_tryfw=" + String(g_bootAnimTryFw));
  if (g_bootAnimTryDay > 0) f.println("boot_anim_tryday=" + String((unsigned long)g_bootAnimTryDay));
  f.println(); f.println("# Playlist"); f.println("# Nom du fichier de playlist, derniere playlist utilisee, ordre aleatoire");
  f.println("playlist=" + playlistName); f.println("playlist_last=" + playlistLast); f.println("random=" + String(playlistRandom ? "1" : "0"));   // v352 : playlist_last
  f.println(); f.println("# Wi-Fi : activation, nom du reseau, mot de passe (sans # ni ;)");
  f.println("wifi_enabled=" + String(wifiEnabled ? "1" : "0")); f.println("wifi_ssid=" + wifiSSID); f.println("wifi_password=" + wifiPassword);
  f.println(); f.println("# Bluetooth : activation et nom");
  f.println("bluetooth_enabled=" + String(bluetoothEnabled ? "1" : "0")); f.println("bluetooth_name=" + bluetoothName);
  f.println(); f.println("# IP fixe : 1 pour l'activer, sinon DHCP. Adresse, passerelle, masque, DNS 1 et 2");
  f.println("wifi_static_enabled=" + String(wifiStaticEnabled ? "1" : "0")); f.println("wifi_static_ip=" + wifiStaticIP);
  f.println("wifi_gateway=" + wifiGateway); f.println("wifi_subnet=" + wifiSubnet);
  f.println("wifi_dns1=" + wifiDNS1); f.println("wifi_dns2=" + wifiDNS2);
  // v2 - 2026-09-17 - safe-modify - meme classe de bug que feat_vpinball_dmd
  // ci-dessus (cle lue au boot -- RecalBox_DMD.ino, "key==mqtt_event_topic"
  // -- mais jamais reecrite ici) : trouvee en auditant systematiquement
  // toutes les cles lues vs toutes les cles reecrites par ce handler, suite
  // au bug reel first_boot/wifi_ssid/playlist/recalbox_ip vides constate en
  // Phase 3 (voir DECISIONS.md). Portee plus faible (mqtt_event_topic n'a
  // aucun champ de formulaire web, seulement modifiable en editant
  // config.ini a la main) mais meme risque de perte silencieuse au 1er
  // /save venu.
  f.println(); f.println("# MQTT"); f.println("# Adresse de la Recalbox, liste des Recalbox connues, numero de celle visee, sujet des evenements");
  f.println("recalbox_ip=" + recalboxIP); f.println("recalbox_ips=" + rbListCsv()); f.println("recalbox_target=" + String(recalboxTarget));
  f.println("mqtt_event_topic=" + mqttEventTopic);
  f.println(); f.println("# Clock (horloge retro themes)");
  f.println("# Activation : 1 pour l'horloge, 0 sans. Theme : -1 pour un theme au hasard, sinon 0 Tetris, 1 Pac-Man, 2 Space Invaders, 3 Pong, 4 Neon, 5 Plasma, 6 Life, 7 Stars, 8 Rain");
  f.println("# Style du theme Neon : 0 Neon, 1 Matrix, 2 Fire, 3 Rainbow. Le numero de schema ne se modifie pas");
  f.println("# Themes autorises au hasard : un bit par theme (0 a 8), 511 les autorise tous");
  f.println("# Intervalle entre deux affichages de l'horloge : en nombre de GIFs, puis en minutes. Duree en secondes");
  f.println("# Couleur du theme Neon : # suivi de 6 chiffres hexadecimaux, vide pour la couleur par defaut");
  f.println("# Couleurs d'animation et de chiffres des themes ambiants : meme format, vide pour automatique");
  f.println("# Fuseau horaire : format POSIX");
  f.println("[CLOCK]"); f.println("CLOCK_ENABLED=" + String(clockEnabled ? "1" : "0"));
  f.println("CLOCK_SCHEMA=2"); f.println("CLOCK_NEON_STYLE=" + String(clockNeonStyle)); f.println("CLOCK_THEME=" + String(clockTheme)); f.println("CLOCK_THEMES_MASK=" + String(clockThemeMask)); f.println("CLOCK_INTERVAL=" + String(clockIntervalGifs));
  f.println("CLOCK_INTERVAL_MIN=" + String(clockIntervalMin)); f.println("CLOCK_DURATION=" + String(clockDuration));
  if (clockNeonCustomColor) {
    char neonColorBuf[8];
    snprintf(neonColorBuf, sizeof(neonColorBuf), "#%02X%02X%02X", clockNeonR, clockNeonG, clockNeonB);
    f.println("CLOCK_COLOR=" + String(neonColorBuf));
  } else {
    f.println("CLOCK_COLOR=");
  }
  for (int i = 0; i < 5; i++) { f.println("CLOCK_ANIM_" + String(i) + "=" + colorHex(clockAnimCol[i])); f.println("CLOCK_DIGIT_" + String(i) + "=" + colorHex(clockDigitCol[i])); }   // v103
  f.println("TZ=" + clockTimeZone);
  f.println(); f.println("# Bouton physique (page /config/button)");
  f.println("# Broche, action de chaque geste (court, double, long, tres long), durees des appuis longs en millisecondes");
  f.println("[BUTTON]"); f.println("BTN_ENABLED=" + String(btnEnabled ? "1" : "0")); f.println("BTN_PIN=" + String(btnPin));
  f.println("BTN_ACT_SHORT=" + String(btnActShort)); f.println("BTN_ACT_DOUBLE=" + String(btnActDouble));
  f.println("BTN_ACT_LONG=" + String(btnActLong)); f.println("BTN_ACT_VLONG=" + String(btnActVLong));
  f.println("BTN_LONG_MS=" + String(btnLongMs)); f.println("BTN_VLONG_MS=" + String(btnVLongMs));
  f.println(); f.println("# Planificateur de luminosite (page /config/brightness) : activation et plages horaires, a regler depuis la page web");   // v357
  f.println("BRIGHT_SCHED_ON=" + String(brightSchedOn ? "1" : "0")); f.println("BRIGHT_SCHED=" + brightSchedStr);
  f.println(); f.println("# Decor (page /config/widgets) : pour chaque numero, MODE 0 desactive, 1 a la place de l'horloge, 2 en plus de l'horloge ; DUR en secondes");
  f.println("# Numeros : 0 horloge, 1 date, 2 ephemeride, 3 compte a rebours, 4 ambiance, 5 meteo, 6 reserve et inutilise, 7 citations (DUR : nombre de citations), 8 challenge Recalbox, 9 recompenses Recalbox, 10 sante Recalbox, 11 scores en direct");
  f.println("# Les lignes qui suivent regroupent les reglages propres a chaque widget, puis la sequence, puis les MODE et DUR de chaque numero");
  f.println("[WIDGETS]");
  f.println("# Citations (7) : themes choisis");
  f.println("WIDGET_QTHEME=" + decoQuoteTheme);   // v100
  f.println("# Scores en direct (11) : competitions sport/ligue (3 au plus), equipes favorites (4 au plus, vide pour tous les matchs), prochains matchs : 1 oui");
  f.println("WIDGET_SPORTS_LEAGUES=" + sportsLeagues); f.println("WIDGET_SPORTS_TEAMS=" + sportsTeams); f.println("WIDGET_SPORTS_NEXT=" + String(sportsNext ? 1 : 0));   // v405
  f.println("# Ambiance (4) : style de 0 a 8. Objets flottants du widget Liquide : 1 oui, 0 non");
  f.println("WIDGET_AMB=" + String(decoAmbStyle));   // v92
  f.println("WIDGET_LIQ_OBJ=" + String(decoLiqObj));   // v114 : relu comme DECO_LIQ_OBJ (les cles WIDGET_* sont normalisees en DECO_* au chargement)
  f.println("# Compte a rebours (3) : une ligne par evenement, au format nom, date, annuel (1 oui), actif (1 oui), separes par le signe barre verticale ; a regler depuis la page web");
  for (int i = 0; i < DECO_EV_COUNT; i++) if (decoEvDate[i] && decoEvName[i].length()) f.println("WIDGET_EV_" + String(i + 1) + "=" + decoEvName[i] + "|" + String((unsigned long)decoEvDate[i]) + "|" + String(decoEvYearly[i] ? 1 : 0) + "|" + String(decoEvOn[i] ? 1 : 0));
  f.println("# Lieu de la meteo (5) et de l'ephemeride (2) : latitude, longitude, nom ; a regler depuis la page Lieu");
  f.println("WIDGET_LAT=" + String(decoLat, 4)); f.println("WIDGET_LON=" + String(decoLon, 4)); f.println("WIDGET_PLACE=" + decoPlace);   // v91
  if (decoAmbCol[8][0] >= 0) f.println("WIDGET_LAVA_OIL=" + colorHex(decoAmbCol[8][0])); if (decoAmbCol[8][1] >= 0) f.println("WIDGET_LAVA_WAX=" + colorHex(decoAmbCol[8][1]));   for (int n = 1; n <= 7; n++) { if (decoAmbCol[n][0] >= 0) f.println("WIDGET_AMBC_" + String(n) + "_a=" + colorHex(decoAmbCol[n][0])); if (decoAmbCol[n][1] >= 0) f.println("WIDGET_AMBC_" + String(n) + "_b=" + colorHex(decoAmbCol[n][1])); }   // v311
  f.println("# Sequence : fond (0 playlist de GIFs, 1 widgets seuls sans playlist), declencheur, ordre, widgets supplementaires ; a regler depuis la page web");
  f.println("WIDGET_BG=" + String(decoWidgetsOnly ? 1 : 0)); f.println("WIDGET_TRIGGER=" + String(decoTrigMode)); f.println("WIDGET_MAIN_ORDER=" + String(decoMainOrder)); f.println("WIDGET_ADD_MODE=" + String(decoAddMode)); f.println("WIDGET_ADD_COUNT=" + String(decoAddCount));   // v86 -- v328 : ces 5 lignes etaient AVALEES par le commentaire « // v311 » (jamais ecrites : widgets seuls, declencheur, ordre, nombre d'extras perdus au redemarrage)
  for (int i = 0; i < DECO_ITEM_COUNT; i++) { f.println("WIDGET_MODE_" + String(i) + "=" + String(decoMode[i])); f.println("WIDGET_DUR_" + String(i) + "=" + String(decoDur[i])); }
  { bool hdr = false; for (int i = 0; i < DECO_ITEM_COUNT; i++) if (decoWin[i][0]) {   // v119 : widgets regles seulement
      if (!hdr) { hdr = true; f.println("# Periodes d'activation d'un widget : heure de debut, heure de fin, jours (1 lundi a 7 dimanche) ; 3 plages max separees par des virgules ; a regler depuis la page Horaires"); }
      char b[64]; decoWinFormatList(i, b, sizeof(b)); f.println("WIDGET_WIN_" + String(i) + "=" + b); } }
  f.println();
  // first_boot ne passe a 0 QUE si la config est reellement complete
  // (playlist par defaut ET IP Recalbox renseignees) -- bug corrige
  // 2026-08-05, demande utilisateur (etape 3 de la logique cible) :
  // auparavant ecrit inconditionnellement ici, meme depuis une simple
  // sauvegarde de la page CLOCK sans jamais avoir renseigne playlist/IP.
  // Si la config reste incomplete, g_firstBoot garde sa valeur courante
  // (jamais remis a true ici : une fois la config complete atteinte au
  // moins une fois, elle ne "redevient" pas premier demarrage si un
  // champ est efface plus tard -- needWebConfigMode, setup(), continue
  // de toute facon a re-proposer le mode config tant que playlist/IP
  // sont vides, independamment de first_boot).
  {   // v352 -- first_boot passe a 0 des que la configuration est VALIDE : widgets seuls + au moins un widget, OU une playlist de GIFs choisie (l'IP Recalbox n'est plus exigee)
    bool anyW = false; for (int i = 0; i < DECO_ITEM_COUNT; i++) if (i != 6 && decoMode[i] != 0) anyW = true;
    if (decoWidgetsOnly ? anyW : (playlistName.length() > 0)) g_firstBoot = false;
  }
  f.println("# Premier demarrage : 1 tant que la configuration n'est pas complete (ecrit automatiquement). Le firmware peut ajouter d'autres lignes apres celle-ci.");
  f.println("first_boot=" + String(g_firstBoot ? "1" : "0"));   // v439 : DOIT rester la derniere ligne (verification de fin de fichier v328)
  f.close();
  if (!cfgCommitTmp()) { webServer->send(500, "text/plain", "ERR: SD write failed (config.ini conserve)"); return; }
  {   // v328 -- verification : la fin du fichier relu doit contenir « first_boot= » (ecriture complete) ; sinon on ne repond PAS OK
    File vf = SD.open("/config.ini", FILE_READ); bool tailOk = false;
    if (vf) { const size_t sz = vf.size(); if (sz > 64) { vf.seek(sz - 64); char tb[65]; const int n = vf.read((uint8_t *)tb, 64); tb[n > 0 ? n : 0] = 0; tailOk = strstr(tb, "first_boot=") != nullptr; } vf.close(); }
    if (!tailOk) { Serial.println("[WEB] config.ini : verification de fin de fichier ECHOUEE"); webServer->send(500, "text/plain", "ERR: verification de la sauvegarde echouee - reessayez"); return; }
  }
  Serial.println("[WEB] config.ini saved (brightness=" + String(b) + "%)");
  broadcastFeatureStatus(); // v110 -- diffuse le nouveau reglage aux scripts RB (voir sa declaration)
  webServer->send(200, "text/plain", String("OK") + g_saveNote);   // v352
}

static bool forceDeleteFile(const String &path)
{
  if (SD.remove(path.c_str())) return true;
  // Lecture seule FAT32 : rename fonctionne (f_rename ignore AM_RDO),
  // puis on supprime le fichier renomme
  String tmpPath = path + ".del";
  int tries = 0;
  while (SD.exists(tmpPath.c_str()) && tries < 20) { tmpPath += "_"; tries++; }
  if (!SD.exists(tmpPath.c_str()) && SD.rename(path.c_str(), tmpPath.c_str())) {
    bool ok = SD.remove(tmpPath.c_str());
    if (ok) return true;
    SD.rename(tmpPath.c_str(), path.c_str()); // restaurer si echec
  }
  Serial.println("[WEB] forceDeleteFile FAIL: " + path);
  return false;
}

static bool deleteFolderRecursive(const String &path)
{
  File dir = SD.open(path.c_str());
  if (!dir) { Serial.println("[WEB] deleteFolder: impossible d'ouvrir " + path); return false; }
  if (!dir.isDirectory()) { dir.close(); bool ok = forceDeleteFile(path); Serial.println("[WEB] deleteFile: " + path + " -> " + (ok?"OK":"FAIL")); return ok; }
  bool allOk = true;
  File f = dir.openNextFile();
  while (f) {
    String fn = String(f.name());
    String fullPath = path + "/" + fn;
    if (f.isDirectory()) {
      f.close();
      if (fn == "." || fn == "..") { f = dir.openNextFile(); delay(1); continue; }
      if (!deleteFolderRecursive(fullPath)) allOk = false;
    } else {
      f.close();
      if (!forceDeleteFile(fullPath)) allOk = false;
    }
    f = dir.openNextFile();
    delay(1);
  }
  dir.close();
  bool ok = SD.rmdir(path.c_str());
  if (!ok) {
    // FAT32 lecture seule : rename le dossier puis rmdir le renomme
    String tmpPath = path + ".del";
    int tries = 0;
    while (SD.exists(tmpPath.c_str()) && tries < 20) { tmpPath += "_"; tries++; }
    if (!SD.exists(tmpPath.c_str()) && SD.rename(path.c_str(), tmpPath.c_str())) {
      if (SD.rmdir(tmpPath.c_str())) {
        ok = true;
      } else {
        SD.rename(tmpPath.c_str(), path.c_str()); // restaurer
      }
    }
    if (!ok) {
      Serial.println("[WEB] rmdir FAIL (readonly?) : " + path);
      allOk = false;
    }
  }
  return allOk;
}

// A.1 (plan cache_master_gifs, portee ici depuis master 2026-08-02 pour
// tester Parties A/B/C ensemble) -- Nettoie une playlist des lignes qui
// referencent un dossier venant d'etre supprime. Sans cela, rien ne met a
// jour les playlists existantes quand un dossier qu'elles referencent
// disparait : openNextGif() (RecalBox_DMD.ino) n'a aucune tolerance aux
// fichiers manquants -- ecran noir fige a cet index. deletedNamesCsv au
// format ",nom1,nom2," (test d'appartenance par indexOf("," + dir + ",")).
// Lecture par blocs fixes de 512 octets avec report de ligne incomplete
// (meme algorithme que handleWebConfigPlaylistDirs()) -- jamais
// f.readString() (blocage 40-44s mesure sur une grosse playlist en test
// reel). Fichier temporaire + echange atomique (forceDeleteFile() +
// SD.rename(), jamais de rename par-dessus un fichier existant). Retourne
// false si aucune ligne n'a ete retiree (rien a faire).
// DELFIX -- vrai si la ligne [p, p+len) designe /gifs/<nom>/... avec <nom>
// present dans csv (",nom1,nom2,"). Aucune allocation. Memes regles que
// l'ancien test : espaces de tete ignores, "/gifs/<nom>" sans second '/'
// jamais retire.
static bool plLineInDeletedDir(const char *p, size_t len, const char *csv)
{
  while (len && (*p == ' ' || *p == '\t' || *p == '\r')) { p++; len--; }
  if (len < 7 || memcmp(p, "/gifs/", 6) != 0) return false;
  const char *name = p + 6;
  const char *end = (const char *)memchr(name, '/', len - 6);
  if (!end || end == name) return false;
  size_t nlen = end - name;
  for (const char *c = strchr(csv, ','); c && c[1]; c = strchr(c + 1, ',')) {
    if (strncmp(c + 1, name, nlen) == 0 && c[1 + nlen] == ',') return true;
  }
  return false;
}

// DELFIX -- une passe de filtrage. out == nullptr : simple lecture, retourne
// 1 des la premiere ligne a retirer (0 sinon). out != nullptr : recopie
// dans out toutes les lignes gardees et retourne le nombre de lignes
// retirees. failed = echec memoire/ecriture (resultat inutilisable).
static int plFilterPass(File &f, File *out, const char *csv, bool &failed)
{
  const size_t BUFSZ = 512;
  char buf[BUFSZ];
  String pending; pending.reserve(BUFSZ + 300);
  String outBuf; if (out) outBuf.reserve(1200);
  int removed = 0;
  failed = false;
  while (true) {
    int n = f.read((uint8_t *)buf, BUFSZ);
    if (n <= 0) break;
    if (!pending.concat(buf, n)) { failed = true; return 0; }
    const char *base = pending.c_str();
    size_t plen = pending.length(), ls = 0;
    while (ls < plen) {
      const char *nl = (const char *)memchr(base + ls, '\n', plen - ls);
      if (!nl) break;
      size_t ll = nl - (base + ls);
      if (plLineInDeletedDir(base + ls, ll, csv)) { removed++; if (!out) return 1; }
      else if (out && !outBuf.concat(base + ls, ll + 1)) { failed = true; return 0; } // ligne + '\n'
      ls += ll + 1;
    }
    pending.remove(0, ls); // garde le reste incomplet pour le prochain tour
    if (out && outBuf.length() > 1000) { if (!writeBufChecked(*out, outBuf)) { failed = true; return 0; } outBuf = ""; }
    delay(1); // rend la main (IDLE0 / reseau)
    if ((size_t)n < BUFSZ) break;
  }
  pending.trim();
  if (pending.length() > 0) { // derniere ligne sans retour a la ligne final
    if (plLineInDeletedDir(pending.c_str(), pending.length(), csv)) { removed++; if (!out) return 1; }
    else if (out && !(outBuf.concat(pending) && outBuf.concat('\n'))) { failed = true; return 0; }
  }
  if (out && outBuf.length() > 0 && !writeBufChecked(*out, outBuf)) { failed = true; return 0; }
  return removed;
}

// DELFIX -- coeur commun : retire de path (playlist .txt OU fichier maitre
// cache_master_gifs.dat, meme format "/gifs/<dossier>/<fichier>" par ligne)
// les lignes des dossiers de deletedNamesCsv. Retourne true si au moins une
// ligne a ete retiree et le fichier remplace.
static bool stripDeletedFoldersFromFile(const String &path, const String &deletedNamesCsv, int &linesRemovedOut)
{
  linesRemovedOut = 0;
  const char *csv = deletedNamesCsv.c_str();
  bool failed = false;

  // DELFIX (2026-12-04) -- BUG REEL corrige : sur une grosse playlist (ALL.txt)
  // l'ancienne boucle tournait plusieurs secondes sans rendre la main (4-5
  // String alloues PAR LIGNE) -> chien de garde IDLE0 -> redemarrage 5 s
  // apres "deleteFolder OK" (alpha), ou boucle bloquee ~18 s (stable), et
  // CHAQUE playlist etait recopiee dans un .new meme sans ligne a retirer.
  // Desormais : 1) lecture seule, arret a la premiere ligne concernee ;
  // 2) recopie uniquement si besoin. Analyse sans allocation, delay(1) par
  // bloc de 512 o, et tout echec memoire/ecriture ABANDONNE (avant : ligne
  // perdue en silence = playlist tronquee, meme famille que le bug
  // config.ini 15 octets).
  {
    File f = SD.open(path.c_str());
    if (!f) return false;
    int hit = plFilterPass(f, nullptr, csv, failed);
    f.close();
    if (failed) { Serial.println("[WEB] stripDeletedFoldersFromPlaylist: ABANDON (memoire) lecture " + path + " -- playlist inchangee"); return false; }
    if (hit == 0) return false; // rien a retirer : aucune ecriture
  }

  File f = SD.open(path.c_str());
  if (!f) return false;
  String tmpPath = path + ".new";
  int tries = 0;
  while (SD.exists(tmpPath.c_str()) && tries < 20) { tmpPath += "_"; tries++; }
  File out = SD.open(tmpPath.c_str(), FILE_WRITE);
  if (!out) {
    f.close();
    Serial.println("[WEB] stripDeletedFoldersFromPlaylist: impossible de creer " + tmpPath);
    return false;
  }
  int removed = plFilterPass(f, &out, csv, failed);
  f.close();
  out.close();

  if (failed) {
    forceDeleteFile(tmpPath); // playlist d'origine intacte
    Serial.println("[WEB] stripDeletedFoldersFromPlaylist: ABANDON (memoire/ecriture) " + path + " -- playlist inchangee");
    return false;
  }

  if (removed == 0) {
    forceDeleteFile(tmpPath); // rien a faire, jeter le brouillon
    return false;
  }

  if (!forceDeleteFile(path) || !SD.rename(tmpPath.c_str(), path.c_str())) {
    Serial.println("[WEB] stripDeletedFoldersFromPlaylist: echec remplacement " + path);
    forceDeleteFile(tmpPath);
    return false;
  }
  linesRemovedOut = removed;
  return true;
}

static bool stripDeletedFoldersFromPlaylist(const String &plBaseName, const String &deletedNamesCsv, int &linesRemovedOut)
{
  int removed = 0;
  linesRemovedOut = 0;
  if (!stripDeletedFoldersFromFile("/playlists/" + plBaseName + ".txt", deletedNamesCsv, removed)) return false;

  const char *companionExts[] = {".cache", ".sig", ".idx"};
  for (int i = 0; i < 3; i++) {
    String companion = "/playlists/" + plBaseName + companionExts[i];
    if (SD.exists(companion.c_str())) SD.remove(companion.c_str());
  }
  invalidatePlaylistRefCache();
  linesRemovedOut = removed;
  Serial.println("[WEB] stripDeletedFoldersFromPlaylist: " + plBaseName + ".txt -- " + String(removed) + " ligne(s) retiree(s)");
  return true;
}

static void handleWebConfigDeleteFolders()
{
  if (plGenIsActive()) { webServer->send(409, "text/plain", "ERR: generation de playlist en cours"); return; }
  if (!webServer->hasArg("dirs")) { webServer->send(400, "text/plain", "ERR: missing dirs"); return; }
  String dirs = webServer->arg("dirs");
  int count = 0, fail = 0, start = 0;
  // A.2 (plan cache_master_gifs) -- accumule uniquement les dossiers
  // REELLEMENT supprimes (deleteFolderRecursive() == true), au format
  // ",nom1,nom2," attendu par stripDeletedFoldersFromPlaylist().
  String deletedNamesCsv = ",";
  while (true) {
    int comma = dirs.indexOf(',', start);
    String d = (comma < 0) ? dirs.substring(start) : dirs.substring(start, comma);
    d.trim();
    if (d.length() > 0 && bootAnimProtectedDir(d)) { fail++; Serial.println("[WEB] deleteFolder REFUSE (dossier protege) : " + d); d = ""; }   // v383
    if (d.length() > 0) {
      String path = "/gifs/" + d;
      if (SD.exists(path.c_str())) {
        Serial.println("[WEB] deleteFolder start: " + path);
        if (deleteFolderRecursive(path)) { count++; deletedNamesCsv += d + ","; Serial.println("[WEB] deleteFolder OK: " + path); }
        else { fail++; Serial.println("[WEB] deleteFolder FAIL: " + path); }
      } else {
        Serial.println("[WEB] deleteFolder introuvable: " + path);
      }
    }
    if (comma < 0) break;
    start = comma + 1;
  }

  // A.2 -- nettoie toutes les playlists existantes des lignes qui
  // referencaient un des dossiers effectivement supprimes ci-dessus.
  // cache_master_gifs.dat (TOUS_MASTER_PATH) est traite a part juste apres
  // (DELFIX 2026-12-04, demande du developpeur) : avant, il gardait les
  // lignes du dossier supprime -> la generation RAPIDE d'un dossier recree
  // sous le meme nom reprenait les anciennes lignes (fichiers inexistants),
  // et la recherche auto des GIFs de jeu (ggScanMaster) pouvait les choisir.
  int plModified = 0, totalLinesRemoved = 0;
  if (deletedNamesCsv.length() > 1) {
    String masterBase = String(TOUS_MASTER_PATH);
    masterBase = masterBase.substring(masterBase.lastIndexOf('/') + 1);
    File plDir = SD.open("/playlists");
    if (plDir && plDir.isDirectory()) {
      File entry = plDir.openNextFile();
      while (entry) {
        String name = String(entry.name());
        bool isDirEntry = entry.isDirectory();
        entry.close();
        int slash = name.lastIndexOf('/');
        String base = (slash >= 0) ? name.substring(slash + 1) : name;
        if (!isDirEntry && base.endsWith(".txt") && base != masterBase) {
          String plBaseName = base.substring(0, base.length() - 4);
          int linesRemoved = 0;
          if (stripDeletedFoldersFromPlaylist(plBaseName, deletedNamesCsv, linesRemoved)) {
            plModified++;
            totalLinesRemoved += linesRemoved;
            Serial.println("[WEB] playlist mise a jour: " + plBaseName + ".txt (" + String(linesRemoved) + " ligne(s) retiree(s))");
          }
        }
        entry = plDir.openNextFile();
        delay(1);
      }
      plDir.close();
    }
    // DELFIX -- fichier maitre : memes lignes retirees (pas de compagnons
    // .cache/.sig/.idx, pas compte comme playlist dans le message).
    if (SD.exists(TOUS_MASTER_PATH)) {
      int masterRemoved = 0;
      if (stripDeletedFoldersFromFile(TOUS_MASTER_PATH, deletedNamesCsv, masterRemoved)) {
        invalidatePlaylistRefCache();
        Serial.println("[WEB] cache maitre mis a jour: " + String(masterRemoved) + " ligne(s) retiree(s)");
      }
    }
  }

  String msg = "OK: " + String(count) + " supprime(s)" + (fail>0?", " + String(fail) + " echec(s)":"");
  if (plModified > 0) msg += ", " + String(plModified) + " playlist(s) mise(s) a jour (" + String(totalLinesRemoved) + " ligne(s) retiree(s)), redemarrage necessaire";
  webServer->send(200, "text/plain", msg);
}

// v92 -- handleWebConfigDeleteFiles() (suppression de fichiers individuels
// dans un dossier) retiree : plus aucune page ne l'appelle -- voir plan de
// reconstruction.

// v92 -- handleWebConfigAddToPlaylists() (mise a jour PAR FICHIER, route
// /add-to-playlists singulier) retiree : remplacee par
// handleWebConfigAddToPlaylistsBatch()//add-to-playlists-batch (cache
// g_plRefCache* + lecture bufferisee, voir plus haut).

// Forward declaration : definie plus bas, mais appelee ici par
// handleDmdOpen() -- sans cette declaration, erreur de compilation "not
// declared in this scope".
static void triggerWebConfigModeSoft(const String &msg);

static void handleDmdPause()
{
  if (!webServer->hasArg("msg")) { webServer->send(400, "text/plain", "ERR: missing msg"); return; }
  String msg = webServer->arg("msg");
  String colorStr = webServer->arg("color");
  uint16_t color = 0xFFFF;
  if (colorStr == "1") color = 0x07E0;
  else if (colorStr == "2") color = 0xF800;
  webDmdPause(msg, color);
  webServer->send(200, "text/plain", "OK");
}

// v71 -- POST /ota/start : mise a jour du firmware depuis GitHub (le DMD redemarre en mode mise a jour). force=1 reinstalle la version publiee meme si elle n'est pas plus recente ; v399 : lang=fr|en|es (langue de la page) est memorisee dans config.ini (language=) pour que les messages du boot de mise a jour, affiches avant toute lecture complete de la config, soient dans la langue de l'utilisateur meme si la boite a outils ne l'a jamais ecrite.
// v429 -- POST /rgb-order?v=RGB|RBG|GRB|GBR|BRG|BGR : ordre des couleurs de la dalle (NVS + copie config.ini), puis redemarrage (la dalle est creee au demarrage). Valeur inconnue = 400.
static void handleRgbOrder()
{
  const int idx = rgbOrderIndex(webServer->arg("v"));
  if (idx < 0) { webServer->send(400, "text/plain", "ERR: ordre invalide"); return; }
  if (idx == (int)g_rgbOrder) { webServer->send(200, "text/plain", "OK"); return; }   // deja applique : rien a redemarrer
  if (!rgbOrderNvsWrite((uint8_t)idx)) { webServer->send(500, "text/plain", "ERR: NVS"); return; }
  writeConfigFlag("rgb_order", kRgbOrders[idx]);
  webServer->send(200, "text/plain", "OK");
  delay(250);
  rbRestart("rgb_order:web");
}
// v446 -- POST /panel?scan=1_16|1_8|1_8_alt&driver=shiftreg|fm6124|fm6126a|icn2038s|mbi5124|dp3246&dec=138|595|sm5266p&clk=0|1&mhz=10|8|16|20[&test=1] : profil de dalle (NVS + copie config.ini), puis redemarrage
// (la dalle est creee au demarrage). Parametre absent = valeur par defaut (le profil est toujours complet). test=1 : motif de test de 12 s au demarrage suivant. Valeur inconnue = 400, rien n'est ecrit.
// GET /panel : profil en cours (texte), sans rien modifier.
static void handlePanel()
{
  if (webServer->method() == HTTP_GET) { webServer->send(200, "text/plain", panelProfileName()); return; }
  const int rc = panelProfileApply(webServer->arg("scan"), webServer->arg("driver"), webServer->arg("dec"), webServer->arg("clk"), webServer->arg("mhz"), webServer->arg("test") == "1");
  if (rc == 1) { webServer->send(400, "text/plain", "ERR: valeur invalide"); return; }
  if (rc == 2) { webServer->send(500, "text/plain", "ERR: NVS"); return; }
  webServer->send(200, "text/plain", "OK");
  delay(250);
  rbRestart("panel:web");
}
static void handleOtaStart()
{
  if (webServer->hasArg("lang")) { String lg = webServer->arg("lang"); if ((lg == "fr" || lg == "en" || lg == "es") && lg != uiLanguage) { uiLanguage = lg; writeConfigFlag("language", lg); } }
  webServer->send(200, "text/plain", "OK");
  delay(250);
  otaRequestFromWeb(webServer->hasArg("force"), webServer->arg("chan"));   // v428 : chan=alpha|stable = changement de canal (jeux d'adresses fixes, voir ota_update.h)
}

// v388 -- battement des pages ouvertes (20 s) et annonce de depart (pagehide : croix, fermeture du navigateur) : voir webDmdWatchdog() dans RecalBox_DMD.ino
static void handleDmdHb() { webDmdTouch(); webServer->send(200, "text/plain", "OK"); }
// v398 -- liste des themes installes sur la SD (sous-dossiers de /systems/_defaults/_themes, hors logos-reels et dossiers « _ ») pour la liste a cocher des logos reels.
static void handleReelsInstalled()
{
  String j = "[";
  File d = SD.open("/systems/_defaults/_themes");
  if (d && d.isDirectory())
  {
    File e = d.openNextFile();
    bool first = true;
    while (e)
    {
      if (e.isDirectory())
      {
        String n = String(e.name());
        const int slash = n.lastIndexOf('/');
        if (slash >= 0) n = n.substring(slash + 1);
        bool ok = n.length() > 0 && n.length() <= 31 && n != "logos-reels" && n[0] != '_';
        for (unsigned i = 0; ok && i < n.length(); i++) { const char c = n[i]; ok = (c >= 'a' && c <= 'z') || (c >= 'A' && c <= 'Z') || (c >= '0' && c <= '9') || c == '.' || c == '_' || c == '-'; }
        if (ok) { if (!first) j += ","; j += "\"" + n + "\""; first = false; }
      }
      e.close();
      e = d.openNextFile();
    }
  }
  if (d) d.close();
  j += "]";
  webServer->send(200, "application/json", j);
}
// v398 -- liste de themes recue de la page : ",a,b," (noms [A-Za-z0-9._-] de 31 car. max, 24 noms max) ; tout le reste est ignore.
static String reelsSanitizeList(const String &raw)
{
  String out = "", cur = "";
  int n = 0;
  for (unsigned i = 0; i <= raw.length(); i++)
  {
    const char c = (i < raw.length()) ? raw[i] : ',';
    if (c == ',')
    {
      if (cur.length() > 0 && cur != "." && cur != ".." && n < 24 && out.indexOf("," + cur + ",") < 0) { out += (out.length() ? "" : ",") + cur + ","; n++; }
      cur = "";
    }
    else if (((c >= 'a' && c <= 'z') || (c >= 'A' && c <= 'Z') || (c >= '0' && c <= '9') || c == '.' || c == '_' || c == '-') && cur.length() < 31) cur += c;
  }
  return out;
}
static void handleDmdLeave() { webDmdLeaveSoon(10000UL); webServer->send(200, "text/plain", "OK"); }
// v391 -- mode diagnostic (page /config/diag) : /diag-data = mesures (sert aussi de signe de vie : 8 s sans appel = le DMD quitte le mode), /diag-start et /diag-stop = demande consommee dans loop().
static void handleDiagData() { webDmdTouch(); g_diagWebSeenMs = millis(); webServer->sendHeader("Cache-Control", "no-store"); webServer->send(200, "application/json", diagJson()); }
static void handleDiagStart() { webDmdTouch(); g_diagWebSeenMs = millis(); if (!g_diagActive) g_diagWebReq = 1; webServer->send(200, "text/plain", "OK"); }
static void handleDiagStop() { if (g_diagActive) g_diagWebReq = 2; else g_diagWebReq = 0; webServer->send(200, "text/plain", "OK"); }

static void handleDmdResume()
{
  webServer->send(200, "text/plain", "OK REBOOT");
  delay(100);
  webDmdResume();
}

static void handleDmdOpen()
{
  if (!webServer->hasArg("msg")) { webServer->send(400, "text/plain", "ERR: missing msg"); return; }
  String msg = webServer->arg("msg");
  String full = msg + " " + WiFi.localIP().toString();
  triggerWebConfigModeSoft(msg);
  webServer->send(200, "text/plain", "OK " + full);
}

// v55 -- apercu live pendant le drag du curseur de luminosite (page
// BASIC). Volontairement distinct de /save : RAM uniquement, AUCUNE
// ecriture sur /config.ini ici (ca reste le role explicite du bouton
// "Sauvegarder") -- evite aussi de spammer la carte SD pendant un drag
// rapide. setBrightness8() est sans risque a tout moment (voir en-tete de
// fichier).
static void handleWebConfigSetBrightness()
{
  if (!webServer->hasArg("value")) { webServer->send(400, "text/plain", "ERR: missing value"); return; }
  int b = webServer->arg("value").toInt();
  if (b < 0 || b > 100) { webServer->send(400, "text/plain", "ERR: out of range"); return; }
  // v352 -- l'apercu ne modifie PLUS le reglage : seule la matrice est regleee (la valeur de screenBrightness, ecrite par toute sauvegarde, reste celle de config.ini) ;
  // webDmdResume() remet la luminosite reelle. L'enregistrement se fait par /save (brightness).
  if (display) display->setBrightness8(map(b, 0, 100, 0, 255));
  // v118 -- apercu de luminosite : le 1er mouvement du curseur (mode config) lance l'animation de demarrage (CMD_CLOCK_PREVIEW « b », voir brightPreview() dans RecalBox_DMD.ino) ;
  // les suivants ne font que repousser sa fin (30 s apres le dernier). Pas de nouvelle demande pendant 1 s : un drag envoie ~8 requetes/s, avant meme que loop() ait lance l'apercu.
  g_brightPrevLastMs = millis();
  static unsigned long s_lastReq = 0;
  if (!g_brightPrevShown && g_sdOpInProgress && (s_lastReq == 0 || millis() - s_lastReq > 1000UL)) { s_lastReq = millis(); requestClockPreview("b"); }
  webServer->send(200, "text/plain", "OK");
}

// v72 -- apercu en direct d'un theme horloge (page Horloge). "theme" =
// "-1".."9" (cf. <select id="clock_theme">) ou "stop" (arret, envoye via
// sendBeacon au moment de quitter la page). Se contente de poser la
// commande interne CMD_CLOCK_PREVIEW (voir requestClockPreview() dans
// RecalBox_DMD.ino) -- ne bloque jamais ce handler, l'affichage reel est
// gere par processPendingMqttCommand() au prochain tour de loop(). N'ecrit
// jamais /config.ini (independant du bouton "Sauvegarder").
extern volatile bool g_clockPreviewAbort;
static void handleWebConfigClockPreview()
{
  if (!webServer->hasArg("theme")) { webServer->send(400, "text/plain", "ERR: missing theme"); return; }
  requestClockPreview(webServer->arg("theme"));
  if (webServer->arg("theme") != "stop") g_clockPreviewAbort = true;   // v107 : un nouvel apercu INTERROMPT immediatement celui en cours (meme duree non ecoulee) ; le drapeau est rebaisse au demarrage du suivant
  webServer->send(200, "text/plain", "OK");
}

static void handleWebConfigReboot() { webServer->send(200, "text/plain", "REBOOT"); delay(500); rbRestart("web_co:6565"); }

// v152 -- endpoint HTTP leger de visibilite a distance (demande utilisateur,
// 2026-09-03 nuit : DMD debranche de l'USB, plus de Serial visible, besoin
// d'un mini suivi via WiFi -- juste stabilite/pertes de connexion, pas de
// diagnostic complet, ca reste le role de l'USB). Alternative volontairement
// v155 -- endpoint /log (v153/v154) retire : voir commentaire pres de
// mqttLogAdd() dans RecalBox_DMD.ino pour le detail (meme classe de
// blocage reseau que celle deja corrigee sur les pages web_config, mais
// non protegee ici, et donc capable d'aggraver le probleme qu'il servait
// a surveiller).

// v2 (2026-09-13, rapporte par l'utilisateur : son reseau 2,4GHz apparait
// 3 fois dans la liste) -- WiFi.scanNetworks() sur ESP32 retourne UNE
// ENTREE PAR BSSID (par radio physique), pas par SSID : un routeur mesh/
// repeteur qui diffuse le meme nom sur plusieurs points d'acces produit
// autant d'entrees identiques dans le JSON. Deduplique desormais par SSID
// en ne gardant que le meilleur RSSI (evite aussi de laisser l'utilisateur
// choisir "au hasard" une des copies -- WiFi.begin() par SSID seul
// laisse de toute facon le driver choisir, mais une liste propre evite la
// confusion signalee).
static void handleWebConfigScanWiFi()
{
  int n = WiFi.scanComplete();
  if (n == WIFI_SCAN_FAILED) { WiFi.scanNetworks(true); webServer->send(200, "application/json", "[]"); return; }
  if (n == WIFI_SCAN_RUNNING) { webServer->send(200, "application/json", "[]"); return; }
  std::vector<String> uniqueSsids;
  std::vector<int32_t> bestRssi;
  for (int i = 0; i < n; i++) {
    String ssid = WiFi.SSID(i);
    if (ssid.length() == 0) continue; // reseau cache, rien a proposer
    int32_t rssi = WiFi.RSSI(i);
    bool found = false;
    for (size_t j = 0; j < uniqueSsids.size(); j++) {
      if (uniqueSsids[j] == ssid) {
        found = true;
        if (rssi > bestRssi[j]) bestRssi[j] = rssi;
        break;
      }
    }
    if (!found) { uniqueSsids.push_back(ssid); bestRssi.push_back(rssi); }
  }
  // Tri par signal decroissant (le plus proche/fort en premier)
  for (size_t i = 0; i < uniqueSsids.size(); i++) {
    for (size_t j = i + 1; j < uniqueSsids.size(); j++) {
      if (bestRssi[j] > bestRssi[i]) {
        std::swap(uniqueSsids[i], uniqueSsids[j]);
        std::swap(bestRssi[i], bestRssi[j]);
      }
    }
  }
  String json = "[";
  for (size_t i = 0; i < uniqueSsids.size(); i++) {
    if (i > 0) json += ",";
    String ssid = uniqueSsids[i];
    ssid.replace("\"", "\\\"");
    json += "\"" + ssid + "\"";
  }
  json += "]";
  WiFi.scanDelete();
  sendJsonBounded(json);
}

static void handleWebConfigLang()
{
  // "first_boot" ajoute (2026-08-05, demande utilisateur) : deja
  // l'endpoint appele au bootstrap de CHAQUE page (fetch('/lang'), meme
  // script sur les 5 pages) -- reutilise pour exposer cet etat au JS sans
  // aller-retour reseau supplementaire (declenche la modale d'accueil
  // premier demarrage, voir showHelpModal() cote JS de chaque page).
  webServer->send(200, "application/json", "{\"language\":\"" + uiLanguage + "\",\"first_boot\":\"" + String(g_firstBoot ? "1" : "0") + "\"}");
}

static void handleWebConfigSaveLanguage()
{
  if (!webServer->hasArg("language")) { webServer->send(400, "text/plain", "ERR: missing language"); return; }
  String lang = webServer->arg("language");
  if (lang != "fr" && lang != "en" && lang != "es") { webServer->send(400, "text/plain", "ERR: invalid language"); return; }
  writeConfigFlag("language", lang);
  uiLanguage = lang;
  webServer->send(200, "text/plain", "OK");
}

static void handleWebConfigSaveAP()
{
  if (!webServer->hasArg("wifi_ssid")) { webServer->send(400, "text/plain", "ERR: missing SSID"); return; }
  wifiEnabled = true;
  wifiSSID = webServer->arg("wifi_ssid"); wifiSSID.trim();
  wifiPassword = webServer->arg("wifi_password"); wifiPassword.trim();
  bool hasStatic = webServer->hasArg("wifi_static_ip");
  if (hasStatic) { String sip = webServer->arg("wifi_static_ip"); sip.trim(); hasStatic = (sip.length() > 0); }
  if (hasStatic) {
    wifiStaticEnabled = true;
    wifiStaticIP = webServer->arg("wifi_static_ip"); wifiStaticIP.trim();
  } else {
    wifiStaticEnabled = false;
    wifiStaticIP = "";
  }
  // Ecrire config.ini -- patch cle par cle, JAMAIS un SD.remove()+rewrite
  // complet : ecraserait silencieusement toutes les autres cles deja
  // presentes (recalbox_ip, playlist, brightness, clock_*, language...).
  // Meme bug/fix que le 2026-07-21 (voir memoire projet), reintroduit par
  // la refonte multi-pages -- confirme responsable de la disparition de
  // recalbox_ip signalee par l'utilisateur.
  //
  // v2 (2026-09-13, bug rapporte "boucle sur l'AP au premier demarrage" --
  // wifi_ssid absent de config.ini malgre une sauvegarde qui semblait
  // aboutir normalement, reboot au timing attendu donc pas un crash
  // manifeste) : les 5 cles sont desormais ecrites en UNE SEULE passe
  // (writeConfigFlags(), voir son commentaire complet dans
  // RecalBox_DMD.ino -- 2 SD.open() au lieu de 10) au lieu de 5 appels
  // writeConfigFlag() separes, ET la relecture est verifiee avant de
  // rebooter (retry une fois si l'ecriture n'a visiblement pas pris,
  // meme esprit que le retry openGifImpl() v201) -- cause exacte non
  // confirmee formellement (pas d'acces serie sur l'unite en cause, deja
  // installee sur la borne), ce correctif reduit l'exposition SD et
  // rattrape un echec silencieux quelle que soit sa cause precise.
  Serial.println("[WEB] AP save: ecriture config.ini (SSID=" + wifiSSID + ")");
  String keys[6]   = { "wifi_enabled", "wifi_ssid", "wifi_password", "wifi_static_enabled", "wifi_static_ip", "boot_anim_try" };   // v433 : + remise a zero du compteur d'essais de telechargement des pages
  String values[6] = { "1", wifiSSID, wifiPassword, wifiStaticEnabled ? "1" : "0", wifiStaticIP, "0" };
  g_bootAnimTry = 0;
  writeConfigFlags(keys, values, 6);
  bool verified = false;
  for (int attempt = 0; attempt < 2 && !verified; attempt++) {
    File check = SD.open("/config.ini", FILE_READ);
    if (check) {
      String content;
      while (check.available()) content += (char)check.read();
      check.close();
      verified = content.indexOf("wifi_ssid=" + wifiSSID) >= 0;
    }
    if (!verified) {
      Serial.println("[WEB] AP save: verification echouee, nouvel essai (" + String(attempt + 1) + "/2)");
      writeConfigFlags(keys, values, 6);
    }
  }
  // NE PAS ecrire first_boot ici (bug corrige 2026-08-05) : cette page
  // ne couvre que la 1ere des 2 phases du premier demarrage (WiFi).
  // first_boot ne passe a 0 QUE dans handleWebConfigSave() (page BASIC/
  // NETWORK/CLOCK/MEDIA), et seulement si la sauvegarde laisse playlist
  // ET recalbox_ip non vides -- jamais ici, jamais par le simple fait
  // d'ouvrir une page (voir triggerWebConfigModeSoft()). L'ecrire ici
  // desactivait a tort tout le parcours "premier demarrage" des la 1ere
  // phase -- au reboot suivant (WiFi maintenant connecte), l'ecran
  // d'invitation a terminer la config (voir needWebConfigMode dans
  // setup()) etait silencieusement saute.
  Serial.println(verified
    ? "[WEB] AP save: fichier verifie avec SSID=" + wifiSSID + " -> reboot"
    : "[WEB] AP save: ECHEC verification apres 2 essais (SSID=" + wifiSSID + ") -> reboot quand meme");
  // v351 -- ECHEC NON SILENCIEUX (retour utilisateur : carte SD retiree du DMD pendant la configuration, la page annoncait « OK, redemarrage » et le DMD
  // redemarrait sans rien avoir ecrit, 4 fois de suite) : si config.ini n'a pas pu etre ecrit / relu, on ne redemarre PAS et on le dit (la page l'affiche, et la
  // pause /dmd-pause l'affiche aussi sur le panneau).
  if (!verified) {
    String m = (uiLanguage == "en") ? "ERROR: the Wi-Fi settings could not be written to the SD card (card missing, not seated or read-only). Insert the card and try again."
             : (uiLanguage == "es") ? "ERROR: no se pudo guardar la configuracion Wi-Fi en la tarjeta SD (ausente, mal insertada o protegida). Inserte la tarjeta y reintente."
             : "ERREUR : la configuration Wi-Fi n'a pas pu etre ecrite sur la carte SD (carte absente, mal enfoncee ou protegee en ecriture). Inserez la carte puis recommencez.";
    webServer->send(500, "text/plain", m);
    return;
  }
  webServer->send(200, "text/plain", "OK");
  delay(1000);
  rbRestart("web_co:6715");
}

// Pause simple, SANS jamais rebooter -- utilisee par TOUTES les pages de
// config (Root/BASIC/NETWORK/CLOCK/MEDIA/handleDmdOpen) et par
// UPLOAD_FILE_START. Le reboot cible (v42/v43) a ete restreint (v44,
// demande explicite utilisateur) au seul point ou il est reellement prouve
// necessaire : le clic sur "Uploader" (voir handleWebConfigPrepareUpload()
// plus bas), pas l'ouverture de n'importe quelle page. Aucune preuve que
// l'ecriture de playlists (generation BASIC, ou l'ajout aux playlists en
// fin d'upload, /add-to-playlists-batch -- confirme sans souci meme en fin
// de lot d'upload par l'utilisateur) souffre du meme plafond heap que
// l'ecriture GIF volumineuse de l'upload -- perimetre volontairement
// restreint, a elargir seulement si un echec reel est constate ailleurs.
// v78 -- requete SPECULATIVE du navigateur (Chrome / Edge : prefetch ou prerender de l'URL auto-completee des les premiers caracteres tapes, p. ex. « 192. » -> 192.168.0.52 ;
// Firefox : « X-moz: prefetch ») : elle ne doit PAS faire entrer le DMD en mode config (retour utilisateur 2026-10-11). Le mode config n'est declenche que par la vraie demande :
// requete de navigation normale, ou appel /dmd-open emis par native.js quand la page prerendue est activee / servie depuis le cache.
static bool isSpeculativeRequest()
{
  if (!webServer) return false;
  String purpose = webServer->header("Purpose");  purpose.toLowerCase();
  String secPurpose = webServer->header("Sec-Purpose");  secPurpose.toLowerCase();
  String xmoz = webServer->header("X-moz");  xmoz.toLowerCase();
  return purpose.indexOf("prefetch") >= 0 || purpose.indexOf("preview") >= 0
      || secPurpose.indexOf("prefetch") >= 0 || secPurpose.indexOf("prerender") >= 0
      || xmoz.indexOf("prefetch") >= 0;
}

static void triggerWebConfigModeSoft(const String &msg)
{
  if (isSpeculativeRequest()) { Serial.println("[WEB] requete speculative du navigateur (prefetch/prerender) : DMD laisse en l'etat"); return; }
  if (g_brightPrevShown) g_clockPreviewAbort = true;   // v118 -- changement de page : fin de l'apercu de luminosite
  // "http://" explicite (2026-07-30, demande utilisateur) : certains
  // navigateurs (Firefox "HTTPS-First", Edge) tentent une connexion HTTPS
  // avant HTTP des qu'une adresse est tapee SANS schema, avec un delai
  // d'attente de plusieurs dizaines de secondes avant le repli sur HTTP (le
  // DMD n'ecoute qu'en HTTP, aucun moyen cote firmware d'empecher cette
  // tentative HTTPS qui se joue entierement avant l'envoi de la moindre
  // requete). En affichant l'URL complete avec schema, un utilisateur qui
  // COPIE/RETAPE exactement ce qui est affiche evite le declenchement de ce
  // mecanisme, sans reglage navigateur particulier.
  //
  // Repli 0.0.0.0 (bug corrige 2026-08-05) : WiFi.localIP() est vide en
  // mode AP pur -- cette fonction est appelee par TOUS les handlers de
  // page, y compris la racine "/" servie par la page AP elle-meme, donc
  // s'execute aussi a ce moment-la. Meme repli que partout ailleurs dans
  // ce fichier.
  String ip = WiFi.localIP().toString();
  if (ip == "0.0.0.0") ip = WiFi.softAPIP().toString();
  if (ip == "0.0.0.0") ip = "192.168.4.1";
  String url = "http://" + ip;
  // clearFirstBoot() retire d'ici (bug corrige 2026-08-05, demande
  // utilisateur -- etape 3 de la logique cible) : le simple AFFICHAGE
  // d'une page ne doit plus jamais effacer first_boot, seule une
  // sauvegarde reellement complete (handleWebConfigSave()) le fait
  // desormais.
  webDmdSetMainMsg(msg);
  webDmdPause(url, 0xFFE0); g_sdOpPersistentSubMsg = url; g_sdOpPersistentSubMsgColor = 0xFFE0;   // v399 : sans cela le message de fond restait vide et « Enregistrement... » laissait la ligne 2 vide apres 5 s
}

// Pre-vol AJAX (v44) appele par le JS de la page MEDIA juste avant de
// demarrer la boucle d'upload (clic sur "Uploader", avant le 1er fichier).
// Remplace l'ancien reboot systematique a l'ouverture de la page MEDIA
// (v42/v43) -- demande explicite utilisateur : ouvrir MEDIA pour juste
// supprimer un dossier ne justifie pas un reboot, seul le fait de
// reellement lancer un upload le justifie (ecriture SD volumineuse, buffer
// setvbuf(4096) alloue par SD.open() jamais recycle proprement, cf. v42/v43
// pour le detail complet). Reponse JSON (pas de page HTML complete, cet
// appel part d'une page deja chargee) : {"reboot":true} si un reboot cible
// vient d'etre declenche (le JS doit alors afficher un message d'attente et
// recharger la page une fois l'ESP32 revenu, cf. uploadGif() page MEDIA),
// {"reboot":false} sinon (le JS peut demarrer l'upload immediatement).
static void handleWebConfigPrepareUpload()
{
  if (g_playlistStartedThisBoot) {
    Serial.println("[WEB] prepare-upload: playlist deja active -> reboot cible mode config");
    writeConfigFlag("force_config_boot", "1");
    webServer->send(200, "application/json", "{\"reboot\":true}");
    requestReboot = true;
    return;
  }
  webServer->send(200, "application/json", "{\"reboot\":false}");
}

// v323 -- envoi TCP a delai d'absence de progres BORNE (2 s) : NetworkClient::write() reessaie 10 x select(1 s) PAR appel (10 a 19 s mesures le 14/10 : « bloc bloque a 0/16205 octets, abandon en 18554 ms »),
// ce qui GELE loop() entiere (pongs UDP en retard de 19 s, alerte « hors ligne », apercus et pages web qui ne repondent plus, serie muet). send(MSG_DONTWAIT) + notre propre attente : pas de progres pendant
// stallMs => abandon immediat de la connexion par RST (SO_LINGER 0 : le PCB et ses segments lwIP sont liberes tout de suite, au lieu de rester en retransmission et d'affamer la page suivante).
// NETMEM -- releve lecture seule de la pile reseau : memoire interne / DMA (tampons Wi-Fi) + chaque connexion TCP active de lwIP.
// Aucune variable globale (seuil de memoire statique ~90 Ko), aucune allocation, ~70 o de pile ; verrou lwIP tenu le temps de copier
// au plus 8 PCB (quelques us), l'affichage se fait APRES le deverrouillage. Appele toutes les 10 s (LOOPDIAG) et a chaque blocage d'envoi.
// Champs par PCB : etat lwIP (4=ESTABLISHED 5=FIN_WAIT_1 6=FIN_WAIT_2 7=CLOSE_WAIT 8=CLOSING 9=LAST_ACK) : port local > port distant,
// snd_buf (place d'envoi libre), snd_queuelen (pbufs en file), unsent / unacked (segments en attente), nrtx (retransmissions), persist (fenetre nulle cote client).
static uint16_t s_webCloseByPeer = 0, s_webCloseGone = 0, s_webCloseRst = 0, s_webCloseLegacy = 0;   // piste 1 : modes de fermeture web (8 o)
void netmemLog(const char *why)
{
  struct Pc { uint8_t st, nrtx, pers, us, ua; uint16_t lp, rp, buf, ql; };
  Pc pc[8]; int na = 0, nshow = 0, ntw = 0, nlisten = 0, nudp = 0, unsentTot = 0, unackedTot = 0, qlTot = 0;
  LOCK_TCPIP_CORE();
  for (struct tcp_pcb *p = tcp_active_pcbs; p; p = p->next) {
    na++; qlTot += p->snd_queuelen; if (p->unsent) unsentTot++; if (p->unacked) unackedTot++;
    if (nshow < 8) { Pc &c = pc[nshow++]; c.st = (uint8_t)p->state; c.nrtx = p->nrtx; c.pers = p->persist_backoff; c.us = p->unsent ? 1 : 0; c.ua = p->unacked ? 1 : 0;
                     c.lp = p->local_port; c.rp = p->remote_port; c.buf = (uint16_t)p->snd_buf; c.ql = p->snd_queuelen; }
  }
  for (struct tcp_pcb *p = tcp_tw_pcbs; p; p = p->next) ntw++;
  for (struct tcp_pcb_listen *p = tcp_listen_pcbs.listen_pcbs; p; p = p->next) nlisten++;
  for (struct udp_pcb *p = udp_pcbs; p; p = p->next) nudp++;
  UNLOCK_TCPIP_CORE();
  int socks = 0;
  for (int fd = LWIP_SOCKET_OFFSET; fd < LWIP_SOCKET_OFFSET + CONFIG_LWIP_MAX_SOCKETS; fd++) if (lwip_fcntl(fd, F_GETFL, 0) >= 0) socks++;
  Serial.print("[NETMEM] "); Serial.print(why);
  Serial.print(" int="); Serial.print((unsigned long)heap_caps_get_free_size(MALLOC_CAP_INTERNAL | MALLOC_CAP_8BIT));
  Serial.print(" intMax="); Serial.print((unsigned long)heap_caps_get_largest_free_block(MALLOC_CAP_INTERNAL | MALLOC_CAP_8BIT));
  Serial.print(" dma="); Serial.print((unsigned long)heap_caps_get_free_size(MALLOC_CAP_DMA));
  Serial.print(" dmaMax="); Serial.print((unsigned long)heap_caps_get_largest_free_block(MALLOC_CAP_DMA));
  Serial.print(" intMin="); Serial.print((unsigned long)heap_caps_get_minimum_free_size(MALLOC_CAP_INTERNAL | MALLOC_CAP_8BIT));
  Serial.print(" sock="); Serial.print(socks);
  Serial.print(" tcp="); Serial.print(na); Serial.print(" tw="); Serial.print(ntw); Serial.print(" lst="); Serial.print(nlisten); Serial.print(" udp="); Serial.print(nudp);
  Serial.print(" unsent="); Serial.print(unsentTot); Serial.print(" unacked="); Serial.print(unackedTot); Serial.print(" qlen="); Serial.print(qlTot);
  Serial.print(" fin="); Serial.print(s_webCloseByPeer); Serial.print('/'); Serial.print(s_webCloseGone); Serial.print('/'); Serial.print(s_webCloseRst); Serial.print('/'); Serial.print(s_webCloseLegacy);
  Serial.print(" pcb:");
  for (int i = 0; i < nshow; i++) {
    Serial.print(' '); Serial.print(pc[i].st); Serial.print(':'); Serial.print(pc[i].lp); Serial.print('>'); Serial.print(pc[i].rp);
    Serial.print('/'); Serial.print(pc[i].buf); Serial.print('/'); Serial.print(pc[i].ql); Serial.print('/'); Serial.print(pc[i].us); Serial.print(pc[i].ua);
    Serial.print("/r"); Serial.print(pc[i].nrtx); if (pc[i].pers) { Serial.print("/p"); Serial.print(pc[i].pers); }
  }
  Serial.println();
}

// FERMETURE DES CONNEXIONS WEB (piste 1, build de diagnostic) -- mesure NETMEM du 04/12 : la bibliotheque WebServer detruit la connexion
// juste apres la reponse, donc le DMD ferme EN PREMIER et garde chaque connexion 2 min en TIME_WAIT (14-16 en permanence avec Chrome), plus
// des connexions « zombies » (CLOSING, donnees retransmises > 9 min) : ~3-6 Ko de la memoire 8 bits du reseau (18 Ko en tout au repos).
// Ici (middleware, apres la reponse complete) : on attend que le NAVIGATEUR ferme (FIN recu = CLOSE_WAIT ; il le fait des la page recue
// grace a « Connection: close »), au plus 1,5 s -> c'est lui qui garde le TIME_WAIT, aucune donnee perdue. A defaut : RST si tout est
// acquitte, et RST aussi si des donnees restent en vol (voir plus bas). Pas d'allocation ; boucle de 5 ms au plus 1,5 s (en pratique quelques ms).
static int webPcbState(uint32_t rip, uint16_t rport, bool *drained, uint32_t *sndBuf)
{
  int st = -1; *drained = true; *sndBuf = 0;
  LOCK_TCPIP_CORE();
  for (struct tcp_pcb *p = tcp_active_pcbs; p; p = p->next) {
    if (p->local_port != 80 || p->remote_port != rport || ip4_addr_get_u32(ip_2_ip4(&p->remote_ip)) != rip) continue;
    st = (int)p->state; *drained = (p->unsent == NULL && p->unacked == NULL); *sndBuf = p->snd_buf; break;
  }
  UNLOCK_TCPIP_CORE();
  return st;   // -1 = plus de PCB actif (deja ferme)
}
// VRAI RST (mesure du 04/12 01h33) : SO_LINGER 0 ne coupe en RST dans lwIP QUE s'il reste des donnees non acquittees ; sinon fermeture
// normale -> TIME_WAIT 2 min cote DMD (tw 0 -> 15 pendant la panne, un par abandon). tcp_abort() sous verrou = meme chemin qu'un RST
// recu : le rappel d'erreur de la couche netconn detache le PCB, la fermeture du socket qui suit ne fait plus que liberer le descripteur.
static bool webAbortPcb(uint32_t rip, uint16_t rport)
{
  bool done = false;
  LOCK_TCPIP_CORE();
  for (struct tcp_pcb *p = tcp_active_pcbs; p; p = p->next) {
    if (p->local_port != 80 || p->remote_port != rport || ip4_addr_get_u32(ip_2_ip4(&p->remote_ip)) != rip) continue;
    tcp_abort(p); done = true; break;   // p n'est plus utilisable : sortie immediate
  }
  UNLOCK_TCPIP_CORE();
  return done;
}
// Connexions fermees normalement avec des donnees encore en vol : coupure forcee si elles existent encore apres 10 s (4 places, 48 o).
struct WebLinger { uint32_t ip; uint16_t port; uint32_t t; };
static WebLinger s_webLinger[4] = {};
static uint16_t s_webLingerAborts = 0;
static void webLingerAdd(uint32_t ip, uint16_t port)
{
  int slot = 0;
  for (int i = 0; i < 4; i++) { if (s_webLinger[i].port == 0) { slot = i; break; } if (s_webLinger[i].t < s_webLinger[slot].t) slot = i; }
  s_webLinger[slot].ip = ip; s_webLinger[slot].port = port; s_webLinger[slot].t = millis() | 1;
}
static void webReapLingering()
{
  const uint32_t now = millis();
  // PISTE 1b (04/12 05h40) : stalls de fix2e = une reponse precedente fermee avec donnees en vol (FIN_WAIT_1, 4 pbufs, retransmission)
  // garde ~4 Ko pendant que la reponse en cours attend de la memoire -> memoire basse : coupure a 2 s au lieu de 10 s.
  const uint32_t lim = (heap_caps_get_largest_free_block(MALLOC_CAP_INTERNAL | MALLOC_CAP_8BIT) < 6144) ? 2000 : 10000;
  for (int i = 0; i < 4; i++) {
    WebLinger &w = s_webLinger[i];
    if (w.port == 0 || now - w.t < lim) continue;
    bool aborted = false;
    LOCK_TCPIP_CORE();
    for (struct tcp_pcb *p = tcp_active_pcbs; p; p = p->next) {
      if (p->local_port != 80 || p->remote_port != w.port || ip4_addr_get_u32(ip_2_ip4(&p->remote_ip)) != w.ip) continue;
      tcp_abort(p); aborted = true; break;   // PCB deja detache du socket (fermeture faite) : aucun rappel a declencher
    }
    UNLOCK_TCPIP_CORE();
    if (aborted) { s_webLingerAborts++; Serial.print("[NETMEM] coupure differee port="); Serial.print(w.port); Serial.print(" total="); Serial.println(s_webLingerAborts); }
    w.port = 0;
  }
}
static void webRstClient(NetworkClient &c)
{
  if (c.fd() >= 0) webAbortPcb((uint32_t)c.remoteIP(), c.remotePort());
  c.stop();
}
static void webCloseAfterResponse()
{
  NetworkClient &c = webServer->client();
  const int fd = c.fd();
  if (fd < 0) return;   // deja fermee (abandon par RST dans tcpSendAll, etc.)
  const uint16_t rport = c.remotePort();
  const uint32_t rip = (uint32_t)c.remoteIP();
  const unsigned long t0 = millis();
  unsigned long tProg = t0;
  bool drained = true; uint32_t buf = 0, lastBuf = 0;
  for (;;) {
    const int st = webPcbState(rip, rport, &drained, &buf);
    if (st < 0) { s_webCloseGone++; c.stop(); return; }                            // PCB introuvable : fermeture habituelle
    if (st == CLOSE_WAIT) { s_webCloseByPeer++; c.stop(); return; }   // le navigateur a ferme : fermeture normale, pas de TIME_WAIT cote DMD
    const unsigned long now = millis();
    if (buf > lastBuf) { lastBuf = buf; tProg = now; }   // 04/12 01h48 : 3 reponses coupees (ERR_CONNECTION_RESET) a 1,5 s fixe avec 3 onglets ;
    if (now - tProg > 1500 || now - t0 > 3000) break;    // on attend tant que le navigateur acquitte encore (au plus 3 s : chien de garde 5 s), 1,5 s sans progres sinon
    delay(5);
  }
  // RST aussi quand des donnees restent non acquittees apres 1,5 s : la surveillance du 04/12 montre qu'une telle connexion (client parti)
  // devient un zombie qui retransmet ~23 min en gardant ~6 Ko (liberes d'un coup a 01:12:57, /load revenu aussitot). Risque accepte :
  // fin de page tronquee sur un lien tres lent (rechargement), compte a part (4e compteur) pour le mesurer.
  if (drained) { s_webCloseRst++; webRstClient(c); return; }
  // 04/12 03h12 : le RST immediat avec donnees en vol tronquait des reponses (ERR_CONNECTION_RESET, 5 par banc Chrome). Desormais :
  // fermeture NORMALE (les donnees restantes partent, lwIP retransmet) + coupure differee si la connexion vit encore 10 s plus tard
  // (anti-zombie : celle du 04/12 retransmettait 23 min). Surveillance dans webReapLingering(), sans bloquer la boucle.
  s_webCloseLegacy++;
  webLingerAdd(rip, rport);
  c.stop();
}

// v437 -- COMPTEURS D'ECHECS D'ENVOI WEB (diagnostic, demande : un utilisateur dont les pages restent bleues / « chargement » alors que la liaison est saine -- le toolkit n'avait aucun moyen de voir ces echecs, les lignes
// « tcpSendAll stall » n'existant que sur la liaison serie). Tout est dans les chemins d'ECHEC (jamais dans l'envoi normal) : 3 compteurs + les 3 derniers abandons (age, page, octets envoyes / total, errno, RSSI, type), ~100 o de RAM statique.
// Type : 1 = stall (aucun progres en 2 s, errno 11 = tampon d'emission TCP plein, pas d'ACK du navigateur), 2 = erreur TCP (connexion perdue), 3 = lecture SD ; +4 = DMD en mode point d'acces. Exposes par /diag-data (cles "wf" et "wfl").
struct WebSendFail { uint32_t atS; uint32_t sent; uint32_t total; int16_t err; int8_t rssi; uint8_t kind; char what[12]; };
static const uint8_t WSF_N = 3;
static WebSendFail g_wsf[WSF_N];
static uint8_t  g_wsfHead = 0, g_wsfCount = 0;
static uint16_t g_webFailStall = 0, g_webFailErr = 0, g_webFailSd = 0;
static uint8_t  g_wsfKind = 0;    // pose par tcpSendAll() (ou la lecture SD) juste avant l'abandon, consommee par webSendFailNote()
static int16_t  g_wsfErr  = 0;
static void webSendFailNote(const char *what, size_t sent, size_t total)
{
  const uint8_t k = g_wsfKind ? g_wsfKind : 3;
  if (k == 1) g_webFailStall++; else if (k == 2) g_webFailErr++; else g_webFailSd++;
  WebSendFail &w = g_wsf[g_wsfHead];
  w.atS = millis() / 1000UL; w.sent = (uint32_t)sent; w.total = (uint32_t)total; w.err = g_wsfErr;
  w.rssi = (WiFi.status() == WL_CONNECTED) ? (int8_t)WiFi.RSSI() : (int8_t)0;
  w.kind = k | ((WiFi.getMode() == WIFI_AP) ? 4 : 0);
  strncpy(w.what, what ? what : "?", sizeof(w.what) - 1); w.what[sizeof(w.what) - 1] = 0;
  g_wsfHead = (g_wsfHead + 1) % WSF_N; if (g_wsfCount < WSF_N) g_wsfCount++;
  g_wsfKind = 0; g_wsfErr = 0;
}
// Ajoute ,"wf":[stalls,erreurs,sd],"wfl":[[age_s,"page",envoye,total,errno,rssi,type],...] (du plus recent au plus ancien) a la reponse /diag-data
void webSendFailJson(String &o)
{
  o += ",\"wf\":["; o += (unsigned)g_webFailStall; o += ','; o += (unsigned)g_webFailErr; o += ','; o += (unsigned)g_webFailSd; o += "],\"wfl\":[";
  const uint32_t nowS = millis() / 1000UL;
  for (uint8_t i = 0; i < g_wsfCount; i++) {
    const WebSendFail &w = g_wsf[(g_wsfHead + WSF_N - 1 - i) % WSF_N];
    if (i) o += ',';
    o += "[" + String((unsigned long)(nowS - w.atS)) + ",\"" + w.what + "\"," + String((unsigned long)w.sent) + "," + String((unsigned long)w.total) + "," + String((int)w.err) + "," + String((int)w.rssi) + "," + String((int)w.kind) + "]";
  }
  o += "]";
}
static bool tcpSendAll(const uint8_t *p, size_t n, unsigned long stallMs)
{
  const int fd = webServer->client().fd();
  if (fd < 0) { g_wsfKind = 2; g_wsfErr = -1; return false; }
  size_t done = 0; unsigned long lastProgress = millis();
  // PISTE 2B (04/12 02h34, NETSTEP) : en playlist, chaque bloc de 1 Ko coute ~2,9 Ko de memoire 8 bits (copie lwIP + tampon d'emission
  // Wi-Fi) tant qu'il n'est pas acquitte ; apres 2 blocs, plus gros bloc libre ~1,1-1,4 Ko -> le Wi-Fi ne peut plus EMETTRE (ping perdu aussi),
  // l'acquittement n'arrive jamais, interblocage jusqu'a l'abandon. Memoire basse => on attend que les donnees deja envoyees soient
  // acquittees avant d'en ajouter (un bloc en vol au plus). Chemin rapide inchange quand la memoire est saine.
  const uint32_t rip = (uint32_t)webServer->client().remoteIP(); const uint16_t rport = webServer->client().remotePort();
  while (done < n) {
    if (heap_caps_get_largest_free_block(MALLOC_CAP_INTERNAL | MALLOC_CAP_8BIT) < 6144) {
      bool drained = true; uint32_t sb = 0;
      while (webPcbState(rip, rport, &drained, &sb) >= 0 && !drained) {
        if (millis() - lastProgress > stallMs) break;   // le controle de blocage ci-dessous tranchera
        webReapLingering();   // piste 1b : libere une ancienne reponse qui retransmet encore (memoire basse => 2 s)
        delay(2);
      }
    }
    const int r = send(fd, p + done, n - done, MSG_DONTWAIT);
    if (r > 0) { done += (size_t)r; lastProgress = millis(); continue; }
    if (r < 0 && errno != EAGAIN && errno != EWOULDBLOCK && errno != ENOMEM && errno != ENOBUFS) { g_wsfKind = 2; g_wsfErr = (int16_t)errno; Serial.println("[WEB] tcpSendAll erreur: errno=" + String(errno) + " envoye=" + String((unsigned)done) + "/" + String((unsigned)n)); netmemLog("erreur"); return false; }   // vraie erreur : connexion perdue
    if (millis() - lastProgress > stallMs) { g_wsfKind = 1; g_wsfErr = (int16_t)errno; Serial.println("[WEB] tcpSendAll stall: errno=" + String(errno) + " envoye=" + String((unsigned)done) + "/" + String((unsigned)n) + " fd=" + String(fd) + " connecte=" + String(webServer->client().connected() ? 1 : 0)); netmemLog("stall"); return false; }
    delay(3);
  }
  return true;
}
static void tcpAbortClient()
{
  webRstClient(webServer->client());   // 04/12 : vrai RST (tcp_abort), SO_LINGER 0 laissait un TIME_WAIT par abandon
}
// v334 -- les reponses JSON (/load, etc.) passaient par webServer->send() : write() de la lib = 10 x select(1 s) par appel, donc loop() GELEE ~19 s des qu'un segment est perdu (releve serie 14/10 12:40-12:41 :
// « load: 17ms » puis 19 s sans aucune ligne LOOPDIAG, a chaque /load, sur DMD1 ET DMD2 -> « impossible de charger la config »). Meme envoi borne que les pages : blocs de 1 Ko, abandon par RST apres 2 s sans progres.
static void sendJsonBounded(const String &json)
{
  webServer->client().setNoDelay(true);
  const unsigned long t0 = millis();
  String header = webServer->version() + " 200 " + WebServer::responseCodeToString(200) + "\r\n";
  header += "Content-Type: application/json\r\nContent-Length: " + String(json.length()) + "\r\nCache-Control: no-store\r\nConnection: close\r\n\r\n";
  bool ok = tcpSendAll((const uint8_t *)header.c_str(), header.length(), 2000);
  netStep("json en-tete envoye");
  const uint8_t *p = (const uint8_t *)json.c_str(); const size_t len = json.length(); size_t sent = 0;
  while (ok && sent < len) { size_t n = (len - sent < 1024) ? (len - sent) : 1024; ok = tcpSendAll(p + sent, n, 2000); if (ok) { sent += n; netStep("json bloc envoye"); } }
  if (!ok) { Serial.println("[WEB] sendJsonBounded: abandon a " + String(sent) + "/" + String(len) + " octets apres " + String(millis() - t0) + "ms (RST)"); webSendFailNote("json", sent, len); tcpAbortClient(); }
}
// v336 -- generalise : type MIME + en-tete de cache (pages = no-store ; fichiers partages /cfg.css = cache longue duree, URL versionnee par hash)
static void sendGzipAsset(const uint8_t *content, size_t len, const char *ctype, const char *cache)
{
  // TCP_NODELAY (2026-08-03, test reel iOS Safari : "connexion reseau
  // perdue" a repetition sur TOUTES les pages, meme la plus legere -- MENU,
  // 6.7 Ko gzip -- alors que le log serie confirme que la requete atteint
  // bien le serveur a chaque fois (triggerWebConfigModeSoft() s'execute) et
  // que le garde heap juste en dessous ne se declenche pas (maxalloc>4096)
  // -- la coupure n'est donc pas expliquee par le garde-fou existant).
  // Hypothese testee : l'algorithme de Nagle (actif par defaut sur les
  // sockets ESP32) retarde l'envoi de petits paquets en attendant soit un
  // ACK, soit assez de donnees a grouper -- combine au mode economie
  // d'energie WiFi des telephones (radio en veille entre paquets,
  // contrairement a un PC), l'attente peut depasser le delai de patience de
  // Safari mobile (plus impatient qu'un navigateur desktop), qui abandonne
  // la connexion en cours de transfert. setNoDelay(true) desactive Nagle --
  // fix standard, faible risque, deja largement documente pour cette classe
  // de probleme "ESP32 WebServer marche en desktop, coupe sur mobile".
  webServer->client().setNoDelay(true);
  // v50 (2026-08-03) -- webServer->client().setTimeout(3000) ESSAYE puis
  // ABANDONNE : verifie sans effet par lecture du code source de la lib
  // reseau (NetworkClient.cpp) -- write() envoie via send(..., MSG_DONTWAIT),
  // qui ignore purement et simplement SO_SNDTIMEO/notre setTimeout(). Le vrai
  // blocage observe (10-25s, escalade) vient d'une boucle de retry codee en
  // dur dans la bibliotheque (10 tentatives x select() 1s, compteur RESET a
  // 10 des qu'un seul octet passe) -- non configurable depuis ce sketch. Fix
  // retenu a la place, plus bas : decoupage manuel de l'envoi (voir
  // commentaire avant la boucle).
  // Garde-fou heap (2026-07-29, ERR_EMPTY_RESPONSE reel en test materiel) :
  // envoyer une page complete (plusieurs Ko gzip) peut echouer si le heap
  // est deja tres sollicite par un long scan playlistGenTask() en cours --
  // la connexion se fermait alors sans aucune donnee envoyee (vu cote
  // navigateur comme une page vide, ERR_EMPTY_RESPONSE, sur plusieurs
  // navigateurs differents -- pas un souci cote client). Repli sur une
  // reponse texte minimaliste (bien moins gourmande a envoyer, donc bien
  // plus susceptible de reussir meme sous pression heap) plutot que de
  // risquer le meme echec silencieux.
  // Seuil corrige de 8192 a 4096 (2026-07-29, meme erreur que pour le
  // garde-fou du scan) : maxalloc se situe couramment entre 4500 et 9000 en
  // fonctionnement tout a fait normal (meme sans generation active) --
  // 8192 declenchait ce message quasi en permanence, meme entre 2 pages ou
  // sur le simple menu. 4096 correspond a la valeur deja validee sans souci
  // par le garde-fou du scan lui-meme.
  if (ESP.getMaxAllocHeap() < 4096) {
    // Message volontairement generique (2026-07-29) : la cause reelle du
    // heap bas n'est pas forcement une generation de playlist en cours
    // (retour utilisateur : message trompeur affiche hors de tout scan) --
    // ne pas presumer d'une cause precise qui peut etre fausse.
    Serial.println("[WEB] sendGzipHtml: repli memoire faible, maxalloc=" + String(ESP.getMaxAllocHeap()) + " libre=" + String(ESP.getFreeHeap())); // DIAGNOSTIC TEMPORAIRE (2026-07-30) -- lenteur page rapportee hors generation
    webServer->send(200, "text/plain", "Memoire faible, reessayez dans quelques secondes");
    return;
  }
  // Envoi manuel par petits blocs avec abandon rapide (v50, 2026-08-03) --
  // cause racine confirmee par l'instrumentation v48/v49 (test reel iOS) +
  // lecture du code source de la lib reseau : send_P() remet toute la page
  // en UN SEUL appel write() a la bibliotheque -- si la connexion delivre au
  // compte-goutte, le compteur de retry interne (10 tentatives x 1s) se
  // RESET a chaque octet qui passe, pouvant etirer un seul appel a 18-25s+
  // (mesure en test reel) avant que Safari, bien moins patient, n'ait deja
  // abandonne de son cote. En decoupant nous-memes l'envoi et en verifiant
  // le retour de CHAQUE write(), un bloc qui echoue COMPLETEMENT (write()
  // renvoie moins que demande -- ses 10 tentatives internes deja epuisees
  // SANS le moindre progres sur ce bloc precis) est detecte des ce premier
  // bloc perdu : la connexion est alors coupee proprement plutot que de
  // laisser la bibliotheque s'acharner sur le reste de la page. Plafonne le
  // pire cas a ~10s (un seul bloc bloque) au lieu de 18-25s (tout le buffer).
  // En-tete HTTP construit a la main (sendHeader()/_prepareHeader() internes
  // a la lib ne sont pas accessibles hors de send()/send_P()) -- volontairement
  // minimal (Content-Type/Content-Encoding/Content-Length/Connection: close),
  // rien d'autre n'est utilise par ce firmware (pas de CORS, pas d'en-tete
  // additionnel a ce stade).
  unsigned long tSendStart = millis();
  Serial.println("[WEB] sendGzipHtml: envoi " + String(len) + " octets par blocs, maxalloc=" + String(ESP.getMaxAllocHeap()) + " libre=" + String(ESP.getFreeHeap()));
  {
    String header = webServer->version() + " 200 " + WebServer::responseCodeToString(200) + "\r\n";
    header += String("Content-Type: ") + ctype + "\r\n";
    header += "Content-Encoding: gzip\r\n";
    header += "Content-Length: " + String(len) + "\r\n";
    // v112 -- Cache-Control: no-store (2026-08-20, demande utilisateur :
    // "impossible de charger la config" a l'ouverture, listes non peuplees)
    // -- AUCUN en-tete de cache n'etait envoye jusqu'ici. Sans directive
    // explicite, un navigateur peut appliquer un cache heuristique sur une
    // reponse GET -- sur ce projet en developpement actif, les pages HTML
    // (et donc leur JS embarque) sont reflashees tres frequemment, avec des
    // versions qui ne sont PAS toujours compatibles entre elles (ex. un
    // ancien JS cache qui reference un champ /load qui a change de forme) --
    // symptome observe : la page continue de charger normalement (cache),
    // mais son JS periime echoue silencieusement sur des elements/champs
    // qui n'existent plus, tombant dans le .catch() de loadConfig().
    // no-store (pas juste no-cache) : interdit toute reutilisation, meme
    // apres validation -- le plus strict, le plus sur pendant cette phase.
    header += String("Cache-Control: ") + cache + "\r\n";
    header += "Connection: close\r\n\r\n";
    if (!tcpSendAll((const uint8_t *)header.c_str(), header.length(), 2000)) {
      Serial.println("[WEB] sendGzipHtml: en-tete non envoye (aucun progres en 2 s) -- connexion abandonnee en " + String(millis() - tSendStart) + "ms");
      webSendFailNote("gz-header", 0, len);
      tcpAbortClient();
      return;
    }
  }
  const size_t CHUNK_SIZE = 1024;
  size_t sentTotal = 0;
  bool stalled = false;
  while (sentTotal < len)
  {
    size_t toSend = (len - sentTotal < CHUNK_SIZE) ? (len - sentTotal) : CHUNK_SIZE;
    if (!tcpSendAll(content + sentTotal, toSend, 2000))
    {
      Serial.println("[WEB] sendGzipHtml: bloc bloque a " + String(sentTotal) + "/" + String(len) + " octets -- connexion coupee (RST)");
      webSendFailNote("gz-page", sentTotal, len);
      tcpAbortClient();
      stalled = true;
      break;
    }
    sentTotal += toSend;
  }
  Serial.println("[WEB] sendGzipHtml: " + String(stalled ? "abandon" : "termine") + " en " + String(millis() - tSendStart) + "ms (" + String(sentTotal) + "/" + String(len) + " octets)");
}

static void sendGzipHtml(const uint8_t *content, size_t len) { sendGzipAsset(content, len, "text/html", "no-store"); }
// v336 -- fichier partage : ne declenche PAS le mode config (ce n'est pas une page), cache navigateur 1 an (l'URL change avec le hash du contenu)
// v405 -- PAQUET DE PAGES SUR LA SD (voir tools/gen_web_config_gz.py) : /web/pack_<hash>.bin = pages gzip concatenees ; annuaire (nom, decalage, longueur) compile dans le firmware. Envoi par blocs de 1 Ko
// (meme garde-fous que sendGzipAsset : TCP_NODELAY, tcpSendAll, abandon propre). Paquet absent / taille differente = page de secours qui propose de relancer le telechargement (/webpack-retry).
// v406 -- full = true : relit TOUT le paquet (~170 Ko, ~0,3 s) et compare le sha256 compile dans le firmware (WEB_PACK_SHA256) : une alteration de MEME taille (secteur defectueux, copie interrompue,
// edition) est detectee, le paquet est alors retelecharge. Appelee UNE fois au demarrage (setup) ; le service des pages ne verifie que la taille (sendWebPackEntry).
static bool webPackOk(bool full = false)
{
  char p[40]; snprintf(p, sizeof(p), "/web/pack_%s.bin", WEB_PACK_HASH);
  File f = SD.open(p, FILE_READ); if (!f) return false;
  bool ok = (f.size() == WEB_PACK_SIZE);
  if (ok && full) {
    uint8_t *buf = (uint8_t *)malloc(1024);
    if (!buf) { f.close(); return true; }   // pas de tampon : on se contente de la taille plutot que de relancer un telechargement inutile
    mbedtls_sha256_context sha; mbedtls_sha256_init(&sha); mbedtls_sha256_starts(&sha, 0);
    size_t left = WEB_PACK_SIZE;
    while (left > 0) { const size_t n = left < 1024 ? left : 1024; if (f.read(buf, n) != n) { ok = false; break; } mbedtls_sha256_update(&sha, buf, n); left -= n; }
    uint8_t dg[32]; mbedtls_sha256_finish(&sha, dg); mbedtls_sha256_free(&sha); free(buf);
    if (ok) { char hx[65]; for (int i = 0; i < 32; i++) snprintf(hx + 2 * i, 3, "%02x", dg[i]); ok = (strcmp(hx, WEB_PACK_SHA256) == 0); }
    Serial.println(String("[WEB] paquet de pages : sha256 ") + (ok ? "OK" : "DIFFERENT -> sera retelecharge"));
  }
  f.close(); return ok;
}
static const char WEB_FALLBACK_HTML[] PROGMEM = R"rawliteral(<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>DMD</title>
<style>body{font-family:sans-serif;background:#111;color:#eee;padding:1.2em;max-width:42em;margin:auto}h2{color:#fc0}a,button{font-size:1em}button{background:#fc0;border:0;border-radius:6px;padding:.6em 1.2em;cursor:pointer}button:disabled{opacity:.5;cursor:default}#c{background:#2a1a1a;border-left:4px solid #e55;padding:.6em .9em;margin:1em 0}#w{background:#1a2a3a;border-left:4px solid #5af;padding:.6em .9em;margin:1em 0}small{color:#9ab}</style></head><body>
<h2 id="t"></h2><p id="i"></p><div id="c" style="display:none"></div><div id="w" style="display:none"></div><p><button id="b"></button></p><p id="m"></p><p><small id="f"></small></p>
<script>
var D={fr:{t:"Pages de l'interface absentes de la carte SD",i:"Le DMD t&eacute;l&eacute;charge ces pages au d&eacute;marrage (Wi-Fi et carte SD n&eacute;cessaires).",b:"R&eacute;essayer le t&eacute;l&eacute;chargement",c:"Cause du dernier &eacute;chec : ",n404:"le paquet de pages de cette version n'est pas (encore) publi&eacute; sur GitHub.",nwifi:"pas de Wi-Fi au moment du t&eacute;l&eacute;chargement.",ntime:"heure r&eacute;seau indisponible (certificats).",nmem:"m&eacute;moire insuffisante.",w:"Le DMD red&eacute;marre et t&eacute;l&eacute;charge les pages : jusqu'&agrave; 3 red&eacute;marrages, 1 &agrave; 2 minutes. Cette page se met &agrave; jour toute seule, ne la fermez pas. Temps &eacute;coul&eacute; : ",to:"Le DMD ne r&eacute;pond plus : v&eacute;rifiez son alimentation et le Wi-Fi, puis rechargez cette page.",fail:"Le t&eacute;l&eacute;chargement a &eacute;chou&eacute;.",m:"Sinon : avec la Bo&icirc;te &agrave; outils PC, ou en copiant le fichier ",m2:" dans le dossier /web de la carte SD."},
en:{t:"Interface pages missing from the SD card",i:"The DMD downloads these pages at boot (Wi-Fi and SD card needed).",b:"Retry the download",c:"Cause of the last failure: ",n404:"the page package for this version is not (yet) published on GitHub.",nwifi:"no Wi-Fi during the download.",ntime:"network time unavailable (certificates).",nmem:"not enough memory.",w:"The DMD is restarting and downloading the pages: up to 3 restarts, 1 to 2 minutes. This page updates by itself, do not close it. Elapsed: ",to:"The DMD no longer answers: check its power and Wi-Fi, then reload this page.",fail:"The download failed.",m:"Otherwise: with the PC Toolkit, or by copying the file ",m2:" into the /web folder of the SD card."},
es:{t:"Faltan las p&aacute;ginas de la interfaz en la tarjeta SD",i:"El DMD descarga estas p&aacute;ginas al arrancar (Wi-Fi y tarjeta SD necesarios).",b:"Reintentar la descarga",c:"Causa del &uacute;ltimo fallo: ",n404:"el paquete de p&aacute;ginas de esta versi&oacute;n a&uacute;n no est&aacute; publicado en GitHub.",nwifi:"sin Wi-Fi durante la descarga.",ntime:"hora de red no disponible (certificados).",nmem:"memoria insuficiente.",w:"El DMD se reinicia y descarga las p&aacute;ginas: hasta 3 reinicios, 1 a 2 minutos. Esta p&aacute;gina se actualiza sola, no la cierre. Tiempo: ",to:"El DMD ya no responde: compruebe la alimentaci&oacute;n y el Wi-Fi y recargue esta p&aacute;gina.",fail:"La descarga ha fallado.",m:"Si no: con la Caja de herramientas del PC, o copiando el archivo ",m2:" en la carpeta /web de la tarjeta SD."}};
var t=D[(navigator.language||"fr").slice(0,2)]||D.fr,$=function(x){return document.getElementById(x)},st=null,waiting=false,t0=0,off=false;
function why(l){if(!l)return"";if(/404/.test(l))return t.n404;if(/wifi/i.test(l))return t.nwifi;if(/heure/i.test(l))return t.ntime;if(/memoire/i.test(l))return t.nmem;return l.replace(/&/g,"&amp;").replace(/</g,"&lt;")}
function draw(){$("t").innerHTML=t.t;$("i").innerHTML=t.i;$("b").innerHTML=t.b;$("b").disabled=waiting;var c=$("c");if(!waiting&&st&&st.last){c.style.display="block";c.innerHTML="<b>"+t.fail+"</b><br>"+t.c+why(st.last)}else if(!waiting&&c.getAttribute("data-to")!=="1")c.style.display="none";
var w=$("w");if(waiting){w.style.display="block";w.innerHTML=t.w+Math.round((Date.now()-t0)/1000)+" s"}else w.style.display="none";
$("m").innerHTML=st?t.m+"<b>pack_"+st.hash+".bin</b>"+t.m2:"";$("f").innerHTML=st?"firmware "+st.fw:""}
function poll(){var a=new AbortController(),k=setTimeout(function(){a.abort()},2500);fetch("/webpack-status",{signal:a.signal,cache:"no-store"}).then(function(r){return r.json()}).then(function(s){clearTimeout(k);st=s;
 if(s.ok){location.replace("/");return}
 if(waiting&&off&&s["try"]>=2){waiting=false}
 draw()}).catch(function(){off=true;draw()})}
function tick(){if(waiting&&Date.now()-t0>240000){waiting=false;$("c").setAttribute("data-to","1");$("c").style.display="block";$("c").innerHTML=t.to}poll()}
$("b").onclick=function(){waiting=true;off=false;t0=Date.now();$("c").setAttribute("data-to","0");draw();fetch("/webpack-retry",{method:"POST"}).catch(function(){})};
poll();setInterval(tick,3000);setInterval(function(){if(waiting)draw()},1000);draw();
</script></body></html>)rawliteral";
static void sendWebFallback()
{
  webServer->send_P(200, "text/html; charset=utf-8", WEB_FALLBACK_HTML);
}
// v116 -- GET /webpack-status : etat du paquet de pages, SANS dependre de lui (la page de secours l'interroge toutes les 3 s pendant les redemarrages) : {"ok":0|1,"last":"<cause>","try":0..2,"hash":"...","fw":"..."}
static void handleWebPackStatus()
{
  String last = webPackLastErr(); last.replace("\\", "/"); last.replace("\"", "'");
  String j = String("{\"ok\":") + (webPackOk() ? "1" : "0") + ",\"last\":\"" + last + "\",\"try\":" + String(g_bootAnimTry) + ",\"hash\":\"" + WEB_PACK_HASH + "\",\"fw\":\"" + String(FW_VERSION_MARKER).substring(12, 16) + "\"}";   // meme source que fw_version de /load (FW_VERSION_NUM n'est defini qu'apres l'inclusion de ce fichier)
  webServer->sendHeader("Cache-Control", "no-store");
  webServer->send(200, "application/json", j);
}
static void handleWebPackRetry()
{
  // v421 -- BOUCLE DE REDEMARRAGE constatee : un onglet de navigateur reste sur /webpack-retry et le recharge tout seul des que le DMD revient (Chrome relance une page en erreur) ;
  // chaque requete redemarrait le DMD, indefiniment. Pages presentes et valides (taille) : rien a retelecharger, on repond sans redemarrer.
  // v116 -- le redemarrage n'est declenche QUE par un POST (le bouton de la page de secours) : un simple GET (lien, favori, onglet recharge) affiche la page de secours au lieu de redemarrer le DMD,
  // et l'URL reste celle de la page (plus de texte brut « REBOOT » a /webpack-retry).
  if (webServer->method() != HTTP_POST) { sendWebFallback(); return; }
  if (webPackOk()) { webServer->send(200, "application/json", "{\"ok\":1,\"reboot\":0}"); return; }
  writeConfigFlag("boot_anim_try", "0");
  webServer->send(200, "application/json", "{\"ok\":1,\"reboot\":1}");
  delay(500); rbRestart("webpack_retry");
}
static void sendWebPackEntry(const char *name, const char *ctype, const char *cache)
{
  const WebPackEnt *e = nullptr;
  for (unsigned i = 0; i < WEB_PACK_COUNT; i++) if (strcmp(WEB_PACK_DIR[i].name, name) == 0) { e = &WEB_PACK_DIR[i]; break; }
  webServer->client().setNoDelay(true);
  if (ESP.getMaxAllocHeap() < 4096) { webServer->send(200, "text/plain", "Memoire faible, reessayez dans quelques secondes"); return; }
  char p[40]; snprintf(p, sizeof(p), "/web/pack_%s.bin", WEB_PACK_HASH);
  File f = e ? SD.open(p, FILE_READ) : File();
  if (!f || f.size() != WEB_PACK_SIZE || !f.seek(e->off)) { if (f) f.close(); Serial.println(String("[WEB] paquet de pages absent ou invalide (") + name + ")"); sendWebFallback(); return; }
  uint8_t *buf = (uint8_t *)malloc(1024);
  if (!buf) { f.close(); webServer->send(200, "text/plain", "Memoire faible, reessayez dans quelques secondes"); return; }
  const unsigned long t0 = millis();
  String header = webServer->version() + " 200 " + WebServer::responseCodeToString(200) + "\r\n";
  header += String("Content-Type: ") + ctype + "\r\nContent-Encoding: gzip\r\nContent-Length: " + String(e->len) + "\r\nCache-Control: " + cache + "\r\nConnection: close\r\n\r\n";
  bool ok = tcpSendAll((const uint8_t *)header.c_str(), header.length(), 2000);
  size_t sent = 0;
  while (ok && sent < e->len) {
    const size_t n = (e->len - sent < 1024) ? (e->len - sent) : 1024;
    if (f.read(buf, n) != n) { g_wsfKind = 3; ok = false; break; }
    ok = tcpSendAll(buf, n, 2000); if (ok) sent += n;
  }
  free(buf); f.close();
  if (!ok) { Serial.println(String("[WEB] sendWebPackEntry ") + name + ": abandon a " + String(sent) + "/" + String(e->len) + " octets"); webSendFailNote(name, sent, e->len); tcpAbortClient(); }
  else Serial.println(String("[WEB] page ") + name + " (SD) " + String(e->len) + " octets en " + String(millis() - t0) + "ms");
}
static void sendWebPage(const char *name) { sendWebPackEntry(name, "text/html", "no-store"); }
static void handleCfgJs() { sendWebPackEntry("cfgjs", "application/javascript", "public, max-age=31536000, immutable"); }
static void handleCfgCss() { sendGzipAsset(WEB_CFG_CSS_GZ, WEB_CFG_CSS_GZ_LEN, "text/css", "public, max-age=31536000, immutable"); }

static void handleWebConfigRoot()
{
  triggerWebConfigModeSoft("WEB DMD CONFIG");
  if (WiFi.getMode() == WIFI_AP || WiFi.getMode() == WIFI_AP_STA) {
    sendGzipHtml(WEB_CONFIG_AP_HTML_GZ, WEB_CONFIG_AP_HTML_GZ_LEN);
  } else {
    sendWebPage("menu");
  }
}

// v347 -- page REGLAGES : ex-contenu de l'accueil (luminosite, mode natif, firmware / mise a jour OTA)
static void handleWebConfigSettingsPage()
{
  triggerWebConfigModeSoft("WEB DMD CONFIG");
  sendWebPage("settings");
}

static void handleWebConfigBasicPage()
{
  triggerWebConfigModeSoft("WEB DMD CONFIG");
  sendWebPage("basic");
}

// v112 -- page Playlist scindee depuis Basic (voir entete changelog pres de
// WEB_CONFIG_PLAYLIST_HTML).
static void handleWebConfigPlaylistPage()
{
  triggerWebConfigModeSoft("WEB DMD CONFIG");
  sendWebPage("playlist");
}

static void handleWebConfigNetworkPage()
{
  triggerWebConfigModeSoft("WEB DMD CONFIG");
  sendWebPage("network");
}

// v100 -- citations : liste / lecture / suppression / restauration des themes (/widgets/quotes/<langue>/<theme>.txt)
static bool quoteLangOk(const String &l) { return l == "fr" || l == "en" || l == "es"; }
// nombre d'entrees (lignes ni vides ni « # ») et auteur d'un theme communautaire (1re ligne non vide « # auteur: X » / « # author: » / « # autor: »), lus en flux
static void quoteScan(File &f, int &entries, String &author)
{
  entries = 0; author = "";
  uint8_t buf[128]; char hd[56]; int hn = 0, pos = 0;
  bool seen = false, com = false, firstLine = true;
  for (;;) {
    const int n = f.read(buf, sizeof(buf));
    const bool eof = (n <= 0);
    for (int i = 0; eof || i < n; i++) {
      const int c = eof ? '\n' : buf[i];
      if (!eof && pos < 3 && (c == 0xEF || c == 0xBB || c == 0xBF)) { pos++; continue; }   // BOM UTF-8
      pos = 3;
      if (c == '\n') {
        if (seen) {
          if (!com) entries++;
          else if (firstLine && hn > 0) {
            hd[hn] = 0;
            const char *k[3] = {"# auteur:", "# author:", "# autor:"};
            for (int q = 0; q < 3; q++) { const int kl = strlen(k[q]); if (strncmp(hd, k[q], kl) == 0) { author = String(hd + kl); author.trim(); break; } }
          }
          firstLine = false;
        }
        seen = false; com = false; hn = 0;
        if (eof) return;
      } else if (c != '\r') {
        if (!seen) { if (c == ' ') continue; seen = true; com = (c == '#'); }
        if (com && firstLine && hn < (int)sizeof(hd) - 1) hd[hn++] = (char)c;
      }
      if (eof) return;
    }
  }
}
static void handleQuotesList()
{
  const String lg = webServer->arg("lang");
  if (!quoteLangOk(lg)) { webServer->send(400, "text/plain", "ERR: langue"); return; }
  String json = "[";
  const String d = "/widgets/quotes/" + lg;
  File dir = SD.open(d.c_str());
  if (dir && dir.isDirectory()) {
    int n = 0;
    for (File e = dir.openNextFile(); e && n < 24; e = dir.openNextFile()) {
      if (!e.isDirectory()) {
        String nm = e.name(); const int sl = nm.lastIndexOf('/'); if (sl >= 0) nm = nm.substring(sl + 1);
        if (nm.endsWith(".txt") && nm.length() > 4) {
          if (n++) json += ",";
          int qEntries = 0; String qAuthor; quoteScan(e, qEntries, qAuthor);   // v-auteur : « l » = entrees, « a » = auteur (communaute)
          json += "{\"n\":\"" + jsonEscape(nm.substring(0, nm.length() - 4)) + "\",\"s\":" + String((unsigned long)e.size()) + ",\"l\":" + String(qEntries) + (qAuthor.length() ? ",\"a\":\"" + jsonEscape(qAuthor) + "\"" : "") + "}";
        }
      }
      e.close();
    }
  }
  if (dir) dir.close();
  json += "]";
  sendJsonBounded(json);
}
static void handleQuotesGet()
{
  const String lg = webServer->arg("lang"); const String nm = quoteSlug(webServer->arg("name"));
  if (!quoteLangOk(lg) || nm.length() == 0) { webServer->send(400, "text/plain", "ERR"); return; }
  if (ESP.getMaxAllocHeap() < 6000) { webServer->send(503, "text/plain", "ERR: memoire"); return; }
  File f = SD.open(("/widgets/quotes/" + lg + "/" + nm + ".txt").c_str());
  if (!f) { webServer->send(404, "text/plain", "ERR: introuvable"); return; }
  webServer->streamFile(f, "text/plain; charset=utf-8");
  f.close();
}
static void handleQuotesDelete()
{
  const String lg = webServer->arg("lang"); const String nm = quoteSlug(webServer->arg("name"));
  if (!quoteLangOk(lg) || nm.length() == 0) { webServer->send(400, "text/plain", "ERR"); return; }
  const bool ok = SD.remove(("/widgets/quotes/" + lg + "/" + nm + ".txt").c_str());
  webServer->send(ok ? 200 : 404, "text/plain", ok ? "OK" : "ERR: introuvable");
}
static void handleQuotesRestore()
{
  const String lg = webServer->arg("lang");
  if (!quoteLangOk(lg)) { webServer->send(400, "text/plain", "ERR: langue"); return; }
  const int n = decoQuotesRestore(lg);
  webServer->send(n >= 0 ? 200 : 503, "text/plain", n >= 0 ? ("OK " + String(n)) : String("ERR"));
}
static void handleWebConfigQuotesPage()
{
  triggerWebConfigModeSoft("WEB DMD CONFIG");
  sendWebPage("quotes");
}

// v103 -- couleur en direct (themes d'horloge ambiants + Neon), sans ecriture sur la SD : slot 0..3 (themes 10..13), a / d = couleur d'animation / de chiffres (#RRGGBB ou vide = auto) ; n = couleur Neon (#RRGGBB ou vide)
static void handleClockColor()
{
  if (webServer->hasArg("slot")) {
    const int s = webServer->arg("slot").toInt();
    if (s >= 0 && s < 5) {
      if (webServer->hasArg("a")) clockAnimCol[s] = hexColor(webServer->arg("a"));
      if (webServer->hasArg("d")) clockDigitCol[s] = hexColor(webServer->arg("d"));
    }
  }
  if (webServer->hasArg("n")) {
    const int32_t c = hexColor(webServer->arg("n"));
    if (c >= 0) { clockNeonCustomColor = true; clockNeonR = (c >> 16) & 0xFF; clockNeonG = (c >> 8) & 0xFF; clockNeonB = c & 0xFF; } else clockNeonCustomColor = false;
  }
  g_clkColorVer++;
  webServer->send(200, "text/plain", "OK");
}
static void handleWebConfigClockColorsPage()
{
  triggerWebConfigModeSoft("WEB DMD CONFIG");
  sendWebPage("clockcolors");
}

static void handleStatsReset()   // v98
{
  decoStatsReset();
  webServer->send(200, "text/plain", "OK");
}

static void handleWebConfigSportsPage()   // v112 -- widget Scores
{
  triggerWebConfigModeSoft("WEB DMD CONFIG");
  sendWebPage("sports");
}
// v406 -- liste des equipes d'une competition : ESPN n'envoie PAS d'en-tete CORS, le navigateur ne peut pas la lire lui-meme ; le DMD la lit (HTTP) et renvoie « ABR|Nom » par ligne
static void handleSportsTeams()
{
  const String p = webServer->arg("l");
  bool okp = p.length() > 2 && p.length() < 48 && p.indexOf('/') > 0;
  for (size_t i = 0; okp && i < p.length(); i++) { const char ch = p[i]; if (!(isalnum((unsigned char)ch) || ch == '/' || ch == '.' || ch == '_' || ch == '-')) okp = false; }
  if (!okp) { webServer->send(400, "text/plain", "BAD"); return; }
  String out; out.reserve(2048);
  if (!sportsTeamsFetch(p.c_str(), out)) { webServer->send(502, "text/plain", "ERR"); return; }
  webServer->send(200, "text/plain; charset=utf-8", out);
}
static void handleWebConfigEventsPage()   // v92
{
  triggerWebConfigModeSoft("WEB DMD CONFIG");
  sendWebPage("events");
}

static void handleWebConfigSchedulePage()   // v119
{
  triggerWebConfigModeSoft("WEB DMD CONFIG");
  sendWebPage("schedule");
}

static void handleWebConfigDiagPage()    // v391
{
  triggerWebConfigModeSoft("WEB DMD CONFIG");
  sendWebPage("diag");
}

static void handleWebConfigPlacePage()   // v91
{
  triggerWebConfigModeSoft("WEB DMD CONFIG");
  sendWebPage("place");
}

static void handleWebConfigDecoPage()   // v84
{
  triggerWebConfigModeSoft("WEB DMD CONFIG");
  sendWebPage("deco");
}

static void handleWebConfigBrightPage()   // v357
{
  triggerWebConfigModeSoft("WEB DMD CONFIG");
  sendWebPage("bright");
}

static void handleWebConfigButtonPage()   // v82
{
  triggerWebConfigModeSoft("WEB DMD CONFIG");
  sendWebPage("button");
}

static void handleWebConfigClockPage()
{
  triggerWebConfigModeSoft("WEB DMD CONFIG");
  sendWebPage("clock");
}

static void handleWebConfigMediaPage()
{
  triggerWebConfigModeSoft("WEB DMD CONFIG");
  sendWebPage("media");
}

// v67 -- script commun inclus dans les pages de config (route /native.js) : grise/desactive
// ce qui ne fonctionne pas en mode Recalbox natif. Etat lu via /load ; en direct sur la page
// d'accueil quand on coche/decoche la case. Pas de guillemets doubles echappes necessaires.
static const char NATIVE_JS[] PROGMEM = R"nativejs(
(function(){
/* v78 : une page prerendue (ou servie depuis le cache) n'a PAS fait entrer le DMD en mode config : on l'annonce au DMD quand l'utilisateur l'ouvre vraiment. */
(function(){var open=function(){fetch('/dmd-open?msg='+encodeURIComponent('WEB DMD CONFIG'),{method:'POST'}).catch(function(){});};   /* v353 : la route /dmd-open n'accepte que POST (le GET d'avant n'atteignait jamais le DMD : l'accueil tape a la main ne le mettait pas en mode config) */
 if(document.prerendering){document.addEventListener('prerenderingchange',open,{once:true});}
 else{try{var nv=performance.getEntriesByType('navigation')[0];if(nv&&nv.transferSize===0&&nv.type==='navigate')open();}catch(e){}}})();
var P=location.pathname,L='fr';
var M={fr:{ban:'Mode Recalbox natif actif : les fonctions de cette page sont desactivees (l\'ecran est pilote par la Recalbox).',tip:'Inactif en mode Recalbox natif',hint:'Dans la Recalbox, renseignez l\'adresse de ce DMD : dmd.zedmd.wifi={ip} (reglage DMD « ZeDMD WiFi »). Cette adresse ne doit pas changer : donnez une IP fixe a ce DMD (page Wi-Fi, ou reservation DHCP dans votre box).'},
en:{ban:'Native Recalbox mode is on: the features of this page are disabled (the screen is driven by Recalbox).',tip:'Disabled in native Recalbox mode',hint:'In Recalbox, enter this DMD\'s address: dmd.zedmd.wifi={ip} (DMD setting "ZeDMD WiFi"). The address must not change: give this DMD a fixed IP (Wi-Fi page, or a DHCP reservation in your router).'},
es:{ban:'Modo Recalbox nativo activo: las funciones de esta pagina estan desactivadas (la pantalla la controla Recalbox).',tip:'Inactivo en modo Recalbox nativo',hint:'En Recalbox, indica la direccion de este DMD: dmd.zedmd.wifi={ip} (ajuste DMD "ZeDMD WiFi"). La direccion no debe cambiar: asigna una IP fija a este DMD (pagina Wi-Fi, o una reserva DHCP en tu router).'}};
function m(){return M[L]||M.fr;}
function off(el,on){
 if(!el)return;
 if(on){ if(!el.hasAttribute('data-nat'))el.setAttribute('data-nat',el.disabled?'d':'e');
  if('disabled' in el)el.disabled=true; el.style.opacity='.4'; el.style.pointerEvents='none'; el.title=m().tip; }
 else if(el.hasAttribute('data-nat')){ if(el.getAttribute('data-nat')==='e'&&'disabled' in el)el.disabled=false;
  el.style.opacity=''; el.style.pointerEvents=''; el.removeAttribute('data-nat'); el.removeAttribute('title'); }
}
function row(id){var e=document.getElementById(id);return e?(e.closest('.row')||e):null;}
function apply(on){
 var q=document.querySelectorAll('a[href="/config/basic"],a[href="/config/playlist"],a[href="/config/clock"],a[href="/config/media"]');
 for(var i=0;i<q.length;i++)off(q[i],on);
 var nat=document.getElementById('recalbox_native_mode');
 if(nat){ /* page d'accueil (Affichage) */
  /* v75 : les cases sont GRISEES mais gardent leur valeur (plus de decochage force : decocher le mode natif retrouve les reglages d'avant) */
  off(document.getElementById('feat_vpinball_dmd'),on); off(row('feat_vpinball_dmd'),on);
  off(document.getElementById('feat_ra_window'),on); off(row('feat_ra_window'),on);
  var hint=document.getElementById('natHint'), nr=row('recalbox_native_mode');
  if(on&&!hint&&nr){hint=document.createElement('div');hint.id='natHint';hint.style.cssText='font-size:12px;color:#ffedd5;background:#3a2410;border:1px solid #7a4a12;border-radius:6px;padding:8px 10px;margin:6px 0';hint.textContent=m().hint.replace('{ip}',location.hostname);nr.parentNode.insertBefore(hint,nr.nextSibling);}
  if(!on&&hint)hint.parentNode.removeChild(hint);
 }
 if(/^\/config\/(basic|playlist|clock|media)/.test(P)){
  var b=document.getElementById('nativeBanner');
  if(on&&!b){b=document.createElement('div');b.id='nativeBanner';b.style.cssText='background:#7c2d12;color:#ffedd5;padding:10px 12px;border-radius:8px;margin:10px 0;font-size:13px;font-weight:600;text-align:center';b.textContent=m().ban;document.body.insertBefore(b,document.body.firstChild);}
  if(!on&&b)b.parentNode.removeChild(b);
  var c=document.querySelectorAll('input,select,textarea,button');
  for(var j=0;j<c.length;j++)off(c[j],on);
  var s=document.querySelectorAll('.section');
  for(var k=0;k<s.length;k++){s[k].style.opacity=on?'.45':'';}
 }
}
function init(){
 var nat=document.getElementById('recalbox_native_mode');
 if(nat)nat.addEventListener('change',function(){apply(nat.checked);});
 fetch('/lang').then(function(r){return r.json();}).then(function(d){if(d&&d.language)L=String(d.language).slice(0,2);}).catch(function(){})
 .then(function(){return fetch('/load');}).then(function(r){return r.json();})
 .then(function(d){ setTimeout(function(){apply(d.recalbox_native_mode==='1');},300); }).catch(function(){});
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();
)nativejs";

static void handleNativeJs()
{
  webServer->sendHeader("Cache-Control", "no-cache");
  webServer->send_P(200, "application/javascript", NATIVE_JS);
}

// v1 - 2026-09-16 - safe-modify - Phase 1 integration vpinball/libdmdutil
// (voir DECISIONS.md "Nouveau chantier -- integration vpinball", worktree
// dev/vpinball-integration). Repond au protocole de decouverte HTTP
// ZeDMD-WiFi (GET /handshake, chaine texte a separateurs "|") -- format et
// ordre des 20 premiers champs verifies directement dans 2 sources reelles :
// generateur cote ZeDMD (wifi_transport.cpp::startServer(), PPUC/ZeDMD) ET
// parseur cote client (ZeDMDWiFi.cpp::DoConnect(), PPUC/libzedmd, utilise
// par libdmdutil donc par Visual Pinball Standalone). Le parseur client ne
// lit QUE les positions 0 a 19 (boucle "pos <= 19") -- les champs au-dela
// (type de carte, decodeur de lignes) ne sont jamais lus, omis ici sans
// risque. Le parseur tolere aussi un nombre de champs INFERIEUR a 20 (un
// getline() qui echoue laisse simplement la valeur par defaut du client
// inchangee) -- ne bloque donc pas si un champ est approximatif, mais les
// positions 0/1 (largeur/hauteur) sont VALIDEES STRICTEMENT cote client
// (doit valoir exactement 128x32 ou 256x64) : notre panneau (PANEL_RES_X*
// PANEL_CHAIN=128, PANEL_RES_Y=32) correspond exactement au premier cas.
// N'est enregistre/actif QUE si featVpinballDmd est active (config.ini,
// desactive par defaut) -- voir declaration de featVpinballDmd.
static void handleVpinballHandshake()
{
  if (!featVpinballDmd && !recalboxNativeMode && !featRaWindow) { webServer->send(404, "text/plain", "disabled"); return; } // v66 -- aussi actif en mode Recalbox natif
  g_esDmdIp = (uint32_t)webServer->client().remoteIP();  // annonce a la Recalbox au prochain PONG

  // VPINBALL_DMD_TOTAL_WIDTH/_HEIGHT (pas PANEL_RES_X/PANEL_CHAIN, definis
  // plus bas dans RecalBox_DMD.ino, apres ce point d'inclusion) -- voir leur
  // definition juste avant #include "web_config.h".
  const int totalWidth  = VPINBALL_DMD_TOTAL_WIDTH;
  const int totalHeight = VPINBALL_DMD_TOTAL_HEIGHT;

  // Champs 0-19, ordre exact du protocole ZeDMD-WiFi (voir commentaire
  // ci-dessus). Ports/valeurs 6-15 et 17-19 sont des reglages materiels
  // specifiques a ZeDMD sans equivalent direct chez nous -- valeurs neutres
  // (le client ne les valide pas, contrairement a 0/1).
  String hs;
  hs.reserve(160);
  hs += totalWidth;               hs += "|"; // 0 largeur
  hs += totalHeight;              hs += "|"; // 1 hauteur
  hs += "1.0.0|";                            // 2 version (la notre, pas celle de ZeDMD)
  hs += "0|";                                // 3 S3 (non, ESP32 classique)
  hs += "UDP|";                              // 4 protocole
  hs += VPINBALL_DMD_UDP_PORT;    hs += "|"; // 5 port du canal de donnees
  hs += "0|";                                // 6 udpDelay (aucun delai artificiel)
  hs += "0|";                                // 7 usbPackageSize (sans objet en WiFi)
  hs += "15|";                               // 8 brightness (echelle 0-15 ZeDMD, valeur neutre)
  hs += "0|";                                // 9 rgbOrder (RGB standard)
  hs += "0|0|0|0|0|0|";                      // 10-15 reglages panneau ZeDMD sans equivalent
  hs += wifiSSID;                 hs += "|"; // 16 ssid
  hs += "0|";                                // 17 hdHalf (non applicable)
  hs += "0|";                                // 18 shortId (pas de multi-appareil ici)
  hs += "0";                                 // 19 wifiPower (non suivi)

  webServer->send(200, "text/plain", hs);
}

void setupWebConfig()
{
  if (webServer) delete webServer;
  webServer = new WebServer(80);
  // Piste 1 : fermeture apres la reponse COMPLETE (le middleware serveur englobe _handleRequest, terminaison chunked comprise).
  webServer->addMiddleware([](WebServer &server, Middleware::Callback next) { (void)server; const bool r = next(); webCloseAfterResponse(); return r; });
  webServer->on("/", handleWebConfigRoot);
  webServer->on("/cfg.css", handleCfgCss);
  webServer->on("/cfg.js", handleCfgJs);
  webServer->on("/webpack-retry", handleWebPackRetry);   // v405 (v116 : POST = relancer le telechargement ; GET = page de secours)
  webServer->on("/webpack-status", HTTP_GET, handleWebPackStatus);   // v116
  webServer->on("/config/settings", handleWebConfigSettingsPage);
  webServer->on("/config/basic", handleWebConfigBasicPage);
  webServer->on("/config/playlist", handleWebConfigPlaylistPage);
  webServer->on("/config/network", handleWebConfigNetworkPage);
  webServer->on("/config/clock", handleWebConfigClockPage);
  webServer->on("/config/button", handleWebConfigButtonPage);   // v82
  webServer->on("/config/brightness", handleWebConfigBrightPage);   // v357
  webServer->on("/config/widgets", handleWebConfigDecoPage);       // v84
  webServer->on("/config/deco", handleWebConfigDecoPage);          // v100 : ancienne adresse conservee
  webServer->on("/config/place", handleWebConfigPlacePage);     // v91
  webServer->on("/config/events", handleWebConfigEventsPage);   // v92
  webServer->on("/config/schedule", handleWebConfigSchedulePage);   // v119
  webServer->on("/config/sports", handleWebConfigSportsPage);   // v112
  webServer->on("/sports-teams", HTTP_GET, handleSportsTeams);   // v406
  webServer->on("/stats-reset", HTTP_POST, handleStatsReset);   // v98
  webServer->on("/config/clockcolors", handleWebConfigClockColorsPage);   // v103
  webServer->on("/clock-color", HTTP_POST, handleClockColor);
  webServer->on("/config/quotes", handleWebConfigQuotesPage);   // v100
  webServer->on("/quotes-list", HTTP_GET, handleQuotesList);
  webServer->on("/quotes-get", HTTP_GET, handleQuotesGet);
  webServer->on("/quotes-delete", HTTP_POST, handleQuotesDelete);
  webServer->on("/season-rules", HTTP_GET, handleSeasonRulesGet);     // v401
  webServer->on("/season-rules", HTTP_POST, handleSeasonRulesPost);   // v401
  webServer->on("/game-gifs-exclude", HTTP_GET, handleGameGifsExcludeGet);     // v423
  webServer->on("/game-gifs-exclude", HTTP_POST, handleGameGifsExcludePost);   // v423
  webServer->on("/quotes-restore", HTTP_POST, handleQuotesRestore);
  webServer->on("/config/media", handleWebConfigMediaPage);
  webServer->on("/load", handleWebConfigLoad);
  webServer->on("/reels_installed", handleReelsInstalled);   // v398
  webServer->on("/lsplaylists", handleWebConfigListPlaylists);
  webServer->on("/lsgifdirs", handleWebConfigListGifDirs);
  webServer->on("/generate-playlist", HTTP_POST, handleWebConfigGeneratePlaylist);
  webServer->on("/generate-playlist-status", handleWebConfigGeneratePlaylistStatus);
  webServer->on("/generate-playlist-stop", HTTP_POST, handleWebConfigGeneratePlaylistStop);
  webServer->on("/playlist-dirs", handleWebConfigPlaylistDirs);
  webServer->on("/delete-playlist", HTTP_POST, handleWebConfigDeletePlaylist);
  webServer->on("/prepare-upload", HTTP_POST, handleWebConfigPrepareUpload);
  webServer->on("/upload", HTTP_POST, handleWebConfigUpload, handleWebConfigUploadFile);
  webServer->on("/boot-anim", HTTP_GET, handleWebConfigBootAnim);   // v362
  webServer->on("/boot-season", HTTP_GET, handleWebConfigBootSeason);   // v367
  webServer->on("/create-folder", HTTP_POST, handleWebConfigCreateFolder);
  webServer->on("/delete-folders", HTTP_POST, handleWebConfigDeleteFolders);
  webServer->on("/scan-wifi", handleWebConfigScanWiFi);
  webServer->on("/save-ap", HTTP_POST, handleWebConfigSaveAP);
  // Firefox/Edge demandent systematiquement /favicon.ico au chargement de
  // toute page (Chrome aussi, mais semble plus tolerant) -- sans route
  // dediee, cette requete tombe sur le 404 par defaut de la lib WebServer,
  // point d'incertitude ecarte ici a peu de frais (2026-07-30, lenteur page
  // rapportee, plus marquee sur Firefox/Edge que Chrome).
  webServer->on("/favicon.ico", []() { webServer->send(204); });
  webServer->on("/lang", handleWebConfigLang);
  webServer->on("/save-language", HTTP_POST, handleWebConfigSaveLanguage);
  webServer->on("/add-to-playlists-batch", HTTP_POST, handleWebConfigAddToPlaylistsBatch);
  webServer->on("/dmd-pause", HTTP_POST, handleDmdPause);
  webServer->on("/dmd-resume", HTTP_POST, handleDmdResume);
  webServer->on("/dmd-hb", HTTP_POST, handleDmdHb);
  webServer->on("/dmd-leave", HTTP_POST, handleDmdLeave);
  webServer->on("/config/diag", handleWebConfigDiagPage);   // v391
  webServer->on("/diag-data", HTTP_GET, handleDiagData);
  webServer->on("/diag-start", HTTP_POST, handleDiagStart);
  webServer->on("/diag-stop", HTTP_POST, handleDiagStop);
  webServer->on("/ota/start", HTTP_POST, handleOtaStart);   // v71
  webServer->on("/panel", HTTP_ANY, handlePanel);   // v446 : profil de dalle (scan 1/8, puce, decodeur, phase d'horloge)
  webServer->on("/rgb-order", HTTP_POST, handleRgbOrder);   // v429 : ordre des couleurs de la dalle
  webServer->on("/dmd-open", HTTP_POST, handleDmdOpen);
  webServer->on("/set-brightness", HTTP_POST, handleWebConfigSetBrightness);
  webServer->on("/clock-preview", HTTP_POST, handleWebConfigClockPreview);
  webServer->on("/save", HTTP_POST, handleWebConfigSave);
  webServer->on("/reboot", handleWebConfigReboot);
  webServer->on("/native.js", handleNativeJs); // v67
  webServer->on("/nstat", []() { webServer->send(200, "application/json", nativeStatusJson()); });   // v79 -- etat du flux ZeDMD du mode natif (diagnostic sans redemarrer le DMD)
  webServer->on("/handshake", handleVpinballHandshake); // Phase 1 vpinball/libdmdutil, voir plus haut
  { static const char *specHdrs[] = { "Purpose", "Sec-Purpose", "X-moz" }; webServer->collectHeaders(specHdrs, 3); }   // v78 -- detection des requetes speculatives
  webServer->begin();
  Serial.println("[WEB] Interface config sur http://" + WiFi.localIP().toString());
  // DIAGNOSTIC TEMPORAIRE (2026-08-02) -- verifie que la redefinition de
  // HTTP_UPLOAD_BUFLEN (voir tout en haut de web_config.h) est bien prise en
  // compte par la bibliotheque WebServer (sizeof(HTTPUpload) doit refleter
  // ~512+quelques octets de champs String/enum, pas ~1436+).
  Serial.println("[WEB] sizeof(HTTPUpload)=" + String(sizeof(HTTPUpload)) + " HTTP_UPLOAD_BUFLEN=" + String(HTTP_UPLOAD_BUFLEN));
}

// Fiabilisation upload (2026-08-02) -- tentative d'interception de
// l'exception std::bad_alloc levee par operator new() quand
// WebServer::_parseForm() echoue a allouer un HTTPUpload sous heap
// fragmente (voir HTTP_UPLOAD_BUFLEN en tete de fichier -- cause confirmee
// par plusieurs backtraces decodees, mais la reduction seule du buffer ne
// suffit pas a l'eliminer). Les exceptions C++ SONT compilees dans ce
// build (confirme : la trace de crash passe par __cxa_throw, jamais genere
// si -fno-exceptions) -- un try/catch ICI, autour de TOUT handleClient(),
// devrait rattraper l'exception avant qu'elle n'atteigne std::terminate()/
// abort() et ne redemarre tout l'appareil. Risque assume, non verifie
// avant ce commit : la bibliotheque WebServer n'est pas concue pour etre
// interrompue en cours de route par une exception -- son etat interne
// (_currentClient/_currentUpload prives) pourrait rester incoherent pour
// l'appel suivant. Mais le pire cas resterait probablement moins grave
// qu'un reboot complet (perte de la session de lecture en cours), donc
// teste malgre l'incertitude.
// PISTE 2C (04/12 02h53) : Chrome ouvre jusqu'a 6 connexions ; le serveur n'en traite qu'une, les autres attendent dans la file d'acceptation
// avec leur requete deja recue (tampons de reception Wi-Fi dynamiques, memoire 8 bits) : 4-5 en attente = 18 -> 13 Ko libres, puis blocage
// d'envoi (3 onglets : 12 vues sur 31 en defaut). Memoire basse => file reduite a 1 : les SYN en trop sont ignores par lwIP et le navigateur
// les renvoie (~1 s plus tard) au lieu d'occuper la memoire. File normale (4) des que la memoire revient. Verrou lwIP au plus toutes les 100 ms.
static void webAdjustListenBacklog()
{
  static unsigned long s_last = 0; static uint8_t s_cur = 0;
  const unsigned long now = millis();
  if (now - s_last < 100) return;
  s_last = now;
  webReapLingering();
  // PISTE 1 (04/12 04h) : file normale 4 -> 2. A 03:36 (fix2d), 3 connexions Chrome entrees en file quand la memoire semblait saine
  // (>= 8 Ko) ont ensuite fait tomber le plus gros bloc a 1,2 Ko pendant l'envoi en cours (segment non emis faute de tampon Wi-Fi).
  const uint8_t want = (heap_caps_get_largest_free_block(MALLOC_CAP_INTERNAL | MALLOC_CAP_8BIT) < 8192) ? 1 : 2;
  if (want == s_cur) return;
  LOCK_TCPIP_CORE();
  for (struct tcp_pcb_listen *lp = tcp_listen_pcbs.listen_pcbs; lp; lp = lp->next) if (lp->local_port == 80) lp->backlog = want;
  UNLOCK_TCPIP_CORE();
  s_cur = want;
  Serial.print("[NETMEM] file d'acceptation web = "); Serial.println(want);
}

void handleWebConfig() {
  if (!webServer) return;
  webAdjustListenBacklog();
  try {
    webServer->handleClient();
  } catch (std::exception &e) {
    Serial.println(String("[WEB] EXCEPTION rattrapee dans handleClient() (probablement heap critique) : ") + e.what());
  } catch (...) {
    Serial.println("[WEB] EXCEPTION inconnue rattrapee dans handleClient()");
  }
}

#endif
