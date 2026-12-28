# ============================================
# safe-modify - Historique des modifications
# ============================================
# Version actuelle : v138
#
# v138 - 2026-12-25 - safe-modify - MODES 6 ET 7 LANCES SEULS (retour utilisateur) : le dossier de sortie est cree avant l'ecriture de games_cache.bin / systems_cache.dat (FileNotFoundError si %TEMP%\RecalBoxDMD n'existait pas encore). Scope: common
# v137 - 2026-12-24 - safe-modify - TELECHARGEMENT INTERROMPU : les fichiers annules ou inacheves comptent comme manquants (_parallel_download_batch), donc plus de marqueur « a jour »
#   sur un theme incomplet (logos manquants / anciens gardes au lancement suivant). Ancien marqueur retire avant le telechargement ; chaque fichier est ecrit a cote puis renomme
#   (jamais de fichier tronque) ; une seule ligne au journal apres un arret. Scope: common
# v136 - 2026-12-24 - safe-modify - THEME PAR VERSION DE RECALBOX SUR RASPBERRY PI (demon >= 4.24 alpha / 4.23 stable) : meme regle que l'ESP32, les deux dossiers sont installes ; un demon
#   plus ancien ignore <theme>__rb<N> et affiche le theme de base. follow_recalbox_profiles() repart de zero a chaque operation (rien d'herite d'un autre DMD) et, tant qu'une version de
#   Recalbox est inconnue, garde les dossiers __rb<N> deja presents sur le DMD (nom des dossiers : sd_names pour un Pi). Scope: common
# v135 - 2026-12-24 - safe-modify - THEME PAR VERSION : LA CARTE SD FAIT FOI (retour utilisateur, capture page Themes : RB2 eteinte, RB1 seule selectionnee -> recalbox-next « a mettre a
#   jour » en version 10 et recalbox-next__rb10 « a supprimer »). Carte dans le PC = DMD eteint, donc liste des Recalbox lue dans son config.ini (sd_recalbox_hosts) ; version d'une
#   Recalbox inconnue + dossier __rb<N> deja sur la carte = une plus recente existe (jamais de retour en arriere du theme de base). theme_pkg_changes : plus de faux avis quand le profil
#   change d'un demarrage a l'autre. Scope: common
# v134 - 2026-12-24 - safe-modify - drop_theme_variants() : une operation vers un Raspberry Pi n'herite jamais des dossiers <theme>__rb<N> poses par une operation ESP32 precedente
#   (cas reproduit : Pi dont la Recalbox est eteinte, profil non relu). Scope: common
# v133 - 2026-12-24 - safe-modify - THEME PAR DEFAUT SELON LA VERSION DE CHAQUE RECALBOX (1 DMD pour une Recalbox 10 et une 11) : le manifeste du paquet porte, en plus du
#   theme du profil le plus recent, une entree « <theme>__rb<N> » (paquet complet) pour chaque profil plus ancien present parmi les Recalbox du DMD ; installee avec son
#   theme, jamais listee comme un theme a part (theme_variant_split). Liste ordonnee des profils = cles de PROFILE_OK_CHANNELS (theme_profiles) : plus de « rb10 / rb11 » en
#   dur ; repli de theme_profile() lie a cette table (bascule seul a la promotion). recalbox_versions_known() : Recalbox eteinte = derniere version memorisee. Scope: common
# v107 - 2026-12-23 - safe-modify - PROFILS DE DALLE (firmware >= 4.46) : PANEL_PROFILES (« clk1 » phase d'horloge inversee en 2e position), write_dmd_panel_profile(), dmd_panel_get(), dmd_panel_apply() (GET/POST /panel). Report de la ligne dev/panel-compat. Utilise par le Mode 1 (GUI) et le Mode 21.
#
# v132 - 2026-12-16 - safe-modify - PISTE ALPHA (pre-release 253132) : import d'un DOSSIER d'images (custom_logos.py + sa fenetre) : wheels « Nom_de_la_rom_<empreinte>.png » reconnus ; fichiers ambigus, proches ou inconnus associes a la main (propositions, recherche limitee au systeme vise).
# v131 - 2026-12-14 - safe-modify - Ecran de fin de l'installation guidee (Mode 1) : le bouton « Terminer (copier plus tard) » etait coupe ; les 3 boutons tiennent sur une rangee (texte sur 2 lignes) et le recapitulatif passe sur 2 colonnes quand la hauteur manque (RecalBoxDMD_mode1_guide). Builds 253130 (stable) / 253131 (alpha). Scope: common
# v129 - 2026-12-09 - safe-modify - PISTE ALPHA (pre-release 253129) : cartes texte aux couleurs du theme VALIDEES (etiquette card_theme_colors retiree de FEATURE_MATURITY, comme la stable 253128 / outil v129) ; aucune autre modification. Numero v129 pour que l'alpha (253129) reste au-dessus de la stable 253128. Scope: promotion
# v127 - 2026-12-08 - safe-modify - PISTE ALPHA (pre-release 253127) : aucun changement de code par rapport a la v126 ; numero porte a v127 pour que l'alpha reste >= la stable 253126 (branche dev/toolkit-stable-census = base stable 253122 + recensement seul). Scope: common
# v126 - 2026-12-08 - safe-modify - RECENSEMENT ANONYME DES DMD, RATTRAPAGE DES ANCIENS FIRMWARES (decision utilisateur : compter les DMD, leur version et leur branche) : _dmd_probe() appelle census_catchup() quand le /load du DMD n'a PAS la cle « census » (firmware < 4.32 stable / 4.41 alpha, demon Pi < 4.07) : empreinte SHA-256 tronquee de la MAC lue dans la table ARP de Windows (meme forme que le DMD : ESP32 = meme identifiant, Pi = alias relie par le serveur), version, branche, src=toolkit, en HTTP simple vers rbdmd-stats.retroboxled.workers.dev ; seulement au changement de version/branche ou tous les 30 jours (preference census_sent), fil en arriere-plan, echec silencieux ; preference cachee anon_stats=0 = rien. Aucune page ni bouton. Scope: common
# v125 - 2026-12-07 - safe-modify - CARTES TEXTE AUX COULEURS DU THEME (experimental, fw >= 4.40) : card_colors.py (couleurs Recalbox + repere), card_system(), refresh_theme_colors() (_themes/<theme>/_colors.txt) apres installation / conversion des themes et apres le Mode 18.
#   complement avant publication (2026-12-07) : themes DEJA installes sur le DMD -- couleurs ecrites apres toute copie vers une carte, au Mode 18 sur la carte inseree (refresh_theme_colors_on_card) ou par Wi-Fi sur un Pi (pi_refresh_theme_colors) ; GUI : _theme_colors_for_installed(). Scope: common
# v124 - 2026-12-07 - safe-modify - en-tete explicatif de config.ini (CONFIG_INI_HEADER + ensure_dmd_config_header(), appele par write_dmd_first_boot() donc a chaque preparation de carte du Mode 1) : lignes # ASCII sans signe egal, idempotent, les patchs write_dmd_*() ne touchent que les lignes cle=valeur. Meme texte que la page web du firmware 4.39 et le demon Pi.
# v123 - 2026-12-04 - safe-modify - LOGOS RETROUVES PAR LEUR NOM (incident du 03/12 : une Recalbox 9.2.3 a reecrit des gamelists partages et supprime les <logo>, les fichiers de media/wheels intacts) : wheel_name_index / find_wheel_by_name (« <nom> <empreinte 32 hex>.png », candidat UNIQUE seulement : 74,4 % retrouves, 0,3 % faux sur 48 208 jeux reels) ; Mode 1 (extract_system) les copie au lieu d'une carte texte (LOGO_MEMORY reste prioritaire) ; Mode 18 ne leur fait plus de carte ; scan_profile_coverage ajoute wheels_by_name + legacy_sampled / legacy_logo_like (media_looks_like_logo : au moins 1,6 fois plus large que haut). Scope: common
# v122 - 2026-12-03 - safe-modify - toute version de Recalbox lue est memorisee (preference rb_versions_seen) pour le rapport de diagnostic. Scope: common
# v121 - 2026-12-02 - safe-modify - ALERTE DE MISE A JOUR EN STABLE : check_for_updates() lisait releases/latest, qui peut etre une release du demon Pi (pi-vX.YY, meme depot) : aucun numero de build reconnu, donc AUCUNE alerte, sans erreur. Lit maintenant la liste des releases (per_page=100) et garde le plus grand RecalBoxDMD_tool_v<N> du canal (stable = non pre-release, alpha = pre-release), comme toolkit_release_url().
# v120 - 2026-11-30 - safe-modify - RASPBERRY PI EN ETHERNET : _dmd_probe expose wired / wifi_ip, find_dmd / find_dmds essaient rbpidmd.local avant le balayage, dedupe_dmds (un Pi branche en Ethernet ET en Wi-Fi = un seul DMD, adresse filaire gardee).
# v119 - 2026-11-29 - safe-modify - HI-SCORES MAME : LES ALIAS mame_old / mame_latest NE SONT SUIVIS QUE SUR RB11. RB1 (Recalbox 10.1.1) a un mame.core=mame_latest herite d'un essai RB11 : _pick_mame_core() ne traduit plus l'alias ; _mame_target_cores(primary, dirs, conf_text) decide selon le profil lu par read_recalbox_version() (rb11 : alias + mame0278 + mame0287 ; rb10 : coeur mame0NNN du conf + MAME_RB10_VERSIONS mame0258/mame0278 ; inconnu : alias suivi seulement s'il est dans recalbox.conf). Les dossiers sont toujours crees (le plugin hiscore ne cree que le dernier niveau).
# v118 - 2026-11-28 - safe-modify - HI-SCORES MAME RB10/RB11 (source GitLab package/libretro-mame, patch 0001-fix-hiscore) : le plugin hiscore ecrit dans saves/mame/<version>/hiscore (mame_old=mame0278, mame_latest=mame0287 ; RB10 mame0NNN), PAS dans saves/mame/mame (cfg/diff/nvram seulement). _pick_mame_core() resout les alias, _mame_target_cores() installe dans le coeur de recalbox.conf + MAME_RB11_VERSIONS + dossiers mame0NNN presents ; le pack hiscore_hi_pack_v2.zip est lu sur la branche du canal de la Recalbox visee (repli main). Pack 0278 verifie compatible 0287 par l'utilisateur. MAJ de MAME_RB11_VERSIONS a chaque bump du .mk GitLab.
# v117 - 2026-11-28 - safe-modify - toolkit_release_url(canal) : lien « Telecharger la boite a outils <canal> » = derniere PRE-RELEASE (alpha) ou derniere release normale (stable) de la boite a outils, plus la page generique /releases (qui montrait la release stable en premier a un testeur alpha). Non teste en reel.
# v116 - 2026-11-28 - safe-modify - FILET DE SECURITE DU MODE 1 : LOGO_MEMORY / build_logo_memory() ; extract_system() conserve le logo deja connu (sortie precedente) quand le gamelist.xml n'en a plus, au lieu de fabriquer une carte texte (cas reel : gamelist mame du 23/11 avec 4 <logo> sur 15 707 jeux). Le logo du gamelist reste prioritaire. Non teste sur materiel.
# v115 - 2026-11-25 - safe-modify - INTEGRATION DE LA REFONTE THEMES (session aa) : theme_sync.py (moteur), comparaison de version cote Recalbox (lecture seule), Mode 1 / Mode 13 : themes installes hors paquet convertis en local ; builds 201115 (alpha) / 201114 (stable)
# v114 - 2026-11-24 - safe-modify - MODE 12 : le theme par defaut dont la copie est a la revision du paquet n'est plus marque MISE A JOUR d'apres la version du hub (merge_package_state, commit 8b6ccc0d de la session des themes) ; build 201114 (alpha) / 201113 (stable) avec GUI v201.
# v113 - 2026-11-24 - safe-modify - PAQUET DE LOGOS DE THEMES PAR PROFIL RECALBOX (commit 5a962f9d, session des themes) : _themes = profil rb10, _themes_rb11 = surcharge rb11 (set_theme_profile / theme_profile_for) ; build 201113 (alpha) / 201112 (stable) avec GUI v201.
# v112 - 2026-11-23 - safe-modify - CAMPAGNE P3 : mode14_latest() / mode14_state() (testables) ; DEFAUT corrige : le Mode 14 comparait la version d'un Pi au numero de firmware ESP32 publie (un Pi alpha 3.98 a jour se voyait proposer la v4.33). GUI v196. PLUS : _dmd_probe renvoie utf8_names (cle de /load) pour pi_logos.name_ok (report 64098f4c).
# v111 - 2026-11-23 - safe-modify - capacite « playlists par Wi-Fi » SONDEE (pi_playlist.route_exists) ; mention ALPHA sur les fonctions grisees. GUI v194.
# v110 - 2026-11-23 - safe-modify - ETIQUETTE DE MATURITE PAR FONCTION : FEATURE_MATURITY / feature_visible() (visible en pre-release, masquee en release stable ; override RECALBOXDMD_EXPERIMENTAL=1 / --experimental) ; la case utilisateur « fonctions experimentales » est supprimee. GUI v193.
# v109 - 2026-11-23 - safe-modify - PROFIL DE COMPATIBILITE RECALBOX PAR VERSION MAJEURE (regle utilisateur) : recalbox_profile_of() (>= 11 = rb11), recalbox_is_prerelease() (maturite seulement), PROFILE_OK_CHANNELS / PROFILE_SCRIPTS_CHANNEL = les 2 SEULES tables a basculer a la promotion de la Recalbox 11 stable ; recalbox_channel_mismatch() accepte plusieurs canaux ; scripts du Mode 9 choisis par PROFIL. GUI v191.
# v108 - 2026-11-23 - safe-modify - CAPACITES (audit, point 3) : _dmd_probe renvoie `caps` (cles de /load : game_gifs) ; le GUI grise une fonction sur une cible qui ne l'annonce pas. GUI v190.
# v107 - 2026-11-23 - safe-modify - LES DONNEES SUIVENT LA CIBLE (audit, point 1) : target_channel() (canal annonce par le DMD memorise, repli = canal du build) ; Mode 1 : fonds d'image et paquet de pages du canal du DMD VISE (un toolkit alpha sur un DMD stable copiait un paquet au mauvais hash) ; fetch_channel_manifests() (stable + alpha) pour comparer chaque DMD a la version publiee de SON canal. GUI v188.
# v106 - 2026-11-23 - safe-modify - LES SCRIPTS SUIVENT LA CIBLE (audit compatibilite) : les scripts du Mode 9 etaient telecharges sur la branche `main` EN DUR (un toolkit alpha installait les scripts STABLE, lot 10, donc l avis « lot 11 » ne disparaissait jamais) ; set_scripts_channel() / scripts_branch() / _gh_scripts_raw() / _gh_scripts_api() (branche = canal de la Recalbox visee) ; mode9_preflight() (version + canal de la Recalbox, lot installe / lot propose, detection d un RETOUR EN ARRIERE) ; fetch_scripts_bundle() / read_installed_scripts_bundle(). GUI v187.
# v105 - 2026-11-23 - safe-modify - NOTES D'UN LOT DE SCRIPTS : changelog_find(scripts=N) ne retient que la ou les LIGNES qui citent le lot (une entree dont le titre parle du firmware / du demon donnait une note sans rapport avec les scripts) ; plus de repli sur l'entree du toolkit. GUI v181.
# v104 - 2026-11-23 - safe-modify - MULTI-CIBLES : _dmd_probe renvoie aussi rb_ips (liste recalbox_ip du DMD) et rb_active ; find_dmds() = TOUS les DMD du reseau (ESP32 + Pi) au lieu du premier ; read_recalbox_versions(hotes) = version de chaque Recalbox (SSH lecture seule, en parallele). GUI v179.
# v103 - 2026-11-23 - safe-modify - (1) NOTES DE VERSION PRECISES : changelog_find() / changelog_url(lang, anchor) / fetch_changelog_text(..., token, scripts) -> chaque avis (toolkit, firmware, demon Pi, scripts) ouvre et affiche SA PROPRE entree du CHANGELOG (par numero de version, ancre GitHub), plus les ~1 500 premiers caracteres de tout le CHANGELOG ; (2) ALERTE CANAL RECALBOX : recalbox_channel_of() (version numerique = stable ; alpha / patron / beta = alpha), read_recalbox_version(host) (SSH lecture seule de /recalbox/recalbox.version, SANS installation de paramiko, silencieux), recalbox_channel_mismatch() ; regle : firmware / toolkit STABLE sur Recalbox stable, ALPHA sur Recalbox patron / alpha.
#
# v102 - 2026-11-21 - safe-modify - scan_profile_coverage() : mesure, par profil Recalbox, combien de jeux examines (echantillon) ont leur logo (balise du profil + fichier present) ; sert a l'alerte « version Recalbox / medias » du Mode 1. Voir DECISIONS.md (2026-11-21).
# v101 - 2026-11-21 - safe-modify - clear_dmd_recalbox_ip() : retire recalbox_ip= / recalbox_ips= de config.ini (page « Sans Recalbox » de l'onglet Installation). Voir DECISIONS.md (2026-11-21).
# v100 - 2026-11-18 - safe-modify - CANAUX STABLE / ALPHA : BUILD_CHANNEL (verrouille), UPDATE_CHANNELS / channel_cfg() / widget_assets_base() ; check_for_updates, fetch_update_manifest, fonds d'image et CHANGELOG suivent le canal du build (alpha = manifeste de la branche alpha, pre-releases GitHub) ; _dmd_probe lit fw_channel du DMD (absent = stable). Alertes communes (citations, themes) inchangees.
# v99 - 2026-11-18 - safe-modify - download_theme_logos() : apres un telechargement COMPLET d'un theme, les fichiers perimes du dossier (reste d'une reconversion depuis le hub, logo retire du paquet) sont supprimes -- ils pouvaient partir vers le Pi / la SD. Voir DECISIONS.md (2026-11-18).
# v98 - 2026-11-18 - safe-modify - MODE 12 (fenetre des themes, RecalBoxDMD_theme_logos_gui.py) : meme defaut que le Mode 13 sur un autre chemin -- les boutons « Mettre a jour » et « Convertir » et la proposition « nouveau theme » envoyaient recalbox-next vers la CONVERSION (hub public fige, ancien design) parce que la ligne du theme par defaut ne portait pas la mention « paquet GitHub ». Nouveau `_is_alpha_default()` : le theme par defaut dont le paquet GitHub est issu d'une Recalbox alpha (packaged_from « rb ») est TOUJOURS telecharge depuis le paquet (SD / Pi), jamais reconverti depuis le hub. (La proposition affichee a l'ouverture de la fenetre passait deja par le telechargement.) Voir DECISIONS.md (2026-11-18).
# v97 - 2026-11-18 - safe-modify - BUG REEL (retour utilisateur : « Mode 13 sur le Pi et sur l'ESP32, Favoris garde son coeur ; Derniers jeux joues au lieu de Last played ») : le Mode 13 (et le Mode 1) telechargeaient le paquet GitHub de recalbox-next (issu de la Recalbox ALPHA : etoile, variantes l_fr a jour) puis `convert_system_themes()` le RECONVERTISSAIT depuis l'archive PUBLIQUE du hub (figee a fevrier 2026, ancien design a coeur) + les logos embarques de l'archive publique 11.0-patron-1, ECRASANT le paquet (_source.json source « hub », 194 logos). Correctif : `convert_system_themes()` saute un theme systeme que le paquet GitHub fournit avec packaged_from « rb » quand la copie du dossier est celle du paquet (_source.json source « package ») ; `download_theme_logos()` ne considere plus une copie « a jour » si son _source.json n'est pas de source « package » (une copie convertie depuis le hub la remplace donc au lancement suivant). Voir DECISIONS.md (2026-11-18).
# v96 - 2026-11-16 - safe-modify - THEME PAR DEFAUT MIS A JOUR (branche dev/toolkit-theme-notice, NON publie) : compare_sd_with_theme_package() marque le theme par defaut (DEFAULT_THEME = recalbox-next ; champ row["default"]) et lui donne le message « thème par défaut mis à jour : à retélécharger depuis GitHub » ; une copie convertie localement depuis le hub (source "hub") n'est plus ignorée (LOCAL) quand le paquet vient d'une Recalbox alpha (packaged_from "rb") : elle est perimee (MAJ).
# v95 - 2026-11-16 - safe-modify - ENVOI WI-FI VERS UN RASPBERRY PI (branche dev/toolkit-pi-wifi, demon Pi 3.84, NON publie) : pi_defaults_supported / pi_defaults_send_file / pi_defaults_list / pi_defaults_get / pi_defaults_delete / defaults_tree_files / send_defaults_tree_to_pi / pi_theme_shadow -- ecriture et lecture de systems/_defaults du Pi par HTTP (POST /upload?kind=defaults, GET /defaults-list, /defaults-file, POST /defaults-delete). Support teste par la ROUTE elle-meme (pas par le numero de version : un demon de developpement a un numero plus eleve sans cette route). Sert les Modes 2, 12 et 13.
#
# v94 - 2026-11-09 - safe-modify - MODE 1 : SPRITES DES OBJETS FLOTTANTS du widget Liquide (firmware >= 4.18, branche dev/liquid-floaters) -- widget_assets_plan() lit les cles wspr_<nom>.spr_size / _sha256 du manifeste (nom [a-z0-9]+.spr, 12 o a 400 Ko) et copie widget_assets/liq/<nom>.spr vers widgets/liquid/<nom>.spr (taille + sha256 verifies, un sprite de taille differente est reecrit, un sprite identique ignore).
#
# v93 - 2026-11-08 - safe-modify - MODE 1 : RESSOURCES DU FIRMWARE >= 4.04 SUR LA SD (branche dev/assets-sd) -- fetch_update_manifest(), widget_assets_plan(), install_widget_assets() : les 12 fonds d'image des widgets (sd_card/widgets/quotes/bg/) et le PAQUET DE PAGES web du firmware publie (sd_card/web/pack_<hash>.bin) sont copies dans le dossier SD prepare (taille + sha256 du manifeste verifies, ecriture .part puis remplacement ; un fond deja present n'est jamais ecrase ; un ancien paquet est supprime). Echec ou hors ligne : simple avertissement, le DMD telecharge lui-meme ces fichiers au demarrage (Wi-Fi + SD).
# v92 - 2026-11-07 - safe-modify - QUIZ (QCM) : quiz_truncated_answers() / _tt_width() -- une reponse tient sur 1 ligne (<= zw-2 px) ou 2 lignes (la derniere : 8 px de moins pour le chiffre du decompte), zw = 128 / nombre de choix ; au-dela le DMD la COUPE ; sanitize_community_theme() retire aussi les lignes dont une reponse serait coupee (meme verdict que le bot Discord, ttfit.py, verifie sur 450 lignes reelles). Mise en page du QCM : firmware 4.03 (ESP32) / demon Pi 3.79.
# v91 - 2026-11-05 - safe-modify - THEMES DE LA COMMUNAUTE (fenetre du Mode 15, officiels + communaute) : QUOTES_COMMUNITY_RAW_BASE, fetch_community_manifest() (manifeste au schema du paquet officiel + champ author ; repli CONTRIBUTORS.md), validate_community_theme() (contenu de tiers : taille, UTF-8, lignes <= 239 + 79), community_theme_states() / install_community_themes() (SD, index _pack_community.json) et Wi-Fi : quotes_wifi_target() (Pi >= 3.58, ESP32 >= 2.83), quotes_wifi_list/get/send_theme() (POST /upload?kind=quote&lang=&dir=, relecture /quotes-get et comparaison), community_wifi_states(), install_community_themes_wifi() (sauvegarde du theme remplace, un envoi a la fois, 3 essais ESP32 sur « heap critique », limite de 24 themes) ; fetch_quotes_manifest / quotes_theme_states / install_quote_themes acceptent base_url / index_name / validate (officiel inchange) ; check_for_updates() renvoie community_latest. Test : test_community_quotes_core.py. Non publie. AJOUTS du 06/11 (build 14891) : (1) sanitize_community_theme() : une question de quiz de plus de 3 lignes d'ecran (quiz_question_lines(), avances TomThumb, meme coupe que decoWrapTT du firmware) est RETIREE au lieu de refuser le theme (le QCM ne s'afficherait pas) ; COMMUNITY_DROPPED ; (2) with_author_header() : ligne « # auteur: <pseudo> » en tete du theme installe (SD et Wi-Fi), lue par la liste du web config ; (3) trace cote PC de ce qui a ete ECRIT (_inst_put/_inst_matches, ~/RecalBoxDMD_backups/quotes/_installed.json) : un theme transforme n'est plus « a mettre a jour » indefiniment ; (4) dmd_transfer_pause()/dmd_transfer_resume() : ESP32 en pause pendant l'envoi Wi-Fi, repris a la fin (finally) ; Raspberry Pi non concerne.
# v90 - 2026-11-02 - safe-modify - FILIGRANE INVISIBLE « DGC » dans les visuels raw565 / raw565pack ecrits par la boite a outils (dgc_mark.py, meme fichier que DMD GIF Creator et le bot Discord) : _rgb_to_raw565_marked() = seul point d'ecriture (4 sites : image seule, pack, extraction, variantes) ; bit de poids faible du vert des pixels « porteurs » (jamais un noir), +-4/255, idempotent ; un echec du marquage ne bloque jamais la conversion. Egalement dans localization_compose.py et theme_logos.py (logos de themes / localises). Le bot Discord reagit aux fichiers marques.
# v89 - 2026-11-01 - safe-modify - PLAYLISTS SAISONNIERES (firmware 4.01) : season_* (regles de /playlists/seasons.ini : lecture, ecriture, chevauchements 0/1/2 identiques a playlist_seasons.h -- test_season_crosscheck.py --, envoi et lecture Wi-Fi POST/GET /season-rules). Utilise par RecalBoxDMD_GUI v146.
# v88 - 2026-10-31 - safe-modify - SCRIPTS MANUELS : « DMD Diagnostic » ajoute a _MANUAL_SCRIPT_MARKERS (route vers userscripts/manual) ; build 14588 (GUI v145 + outil v88).
# v87 - 2026-10-29 - safe-modify - MISE A JOUR OTA : dmd_ota_start() envoie la langue du toolkit (POST /ota/start?lang=fr|en|es) ; le firmware 3.99 la memorise dans config.ini et affiche les messages du boot de mise a jour (jusque-la en francais en dur) dans cette langue. Sans effet sur les firmwares plus anciens.
# v86 - 2026-10-29 - safe-modify - MODE 3 : run_extraction(text_cards=False) -> aucune carte texte (images brutes pour DMD GIF Creator) ; run_extraction() accepte text_cards (vrai par defaut, autres modes inchanges).
# v85 - 2026-10-28 - safe-modify - MODE 3 : run_extraction(text_cards=False) -> aucune carte texte (images brutes pour DMD GIF Creator) ; run_extraction() accepte text_cards (vrai par defaut, autres modes inchanges). Fusion de dev/custom-logos (onglet Personnalisation, custom_logos.py).
# v84 - 2026-10-28 - safe-modify - ENVOI DES LOGOS REELS AU RASPBERRY PI PAR WI-FI (Mode 20) : find_pi_dmd() (cherche un Pi, pas le premier DMD venu), logos_reels_files(), pi_send_reels_file() (POST /upload?kind=reels&dir=base|r_us|r_eu|r_jp, .tmp + renommage cote demon), send_logos_reels_to_pi() (demon >= 3.74 exige : un demon plus ancien rangerait les fichiers comme des GIF ; fin d'envoi = POST /reels-refresh). Pi uniquement. Non publie.
# v83 - 2026-10-27 - safe-modify - LOGOS REELS : download_logos_reels() (Mode 20) telecharge UNIQUEMENT le dossier logos-reels du paquet GitHub (_themes/logos-reels : logos reels des consoles, base monde + r_us / r_eu / r_jp avec leurs index) dans le dossier de travail, via download_theme_logos(themes=[LOGOS_REELS_THEME]) : meme manifeste, meme marqueur _package.json, deja-a-jour non retelecharge. Non publie (branche dev/logos-reels-fw).
# v82 - 2026-10-27 - safe-modify - check_for_updates() lit aussi la cle « pi » du manifeste (pi_latest : version du demon Raspberry Pi) ; _dmd_probe() annonce is_pi / platform (champ « platform » de /load : « rpi » ou « esp32 », annonce par le firmware 3.97 et le demon Pi 3.72 ; sinon boot_reason « raspberry-pi », valable pour tous les Pi existants) ; dmd_is_raspberry_pi() idem.
#
# v81 - 2026-10-26 - safe-modify - IMAGE DE SECOURS PAR WI-FI (ESP32 >= 3.95, Raspberry Pi >= 3.69) : default_image_raw565_bytes() (meme conversion que set_default_fallback_image) et send_default_image_to_dmd() : POST /prepare-upload (l'ESP32 peut redemarrer en mode config) puis POST /upload?dir=_defaults&kind=defimg ; firmware plus ancien -> « unsupported » sans rien envoyer (il rangerait le fichier comme un GIF). Le DMD ecrit un .tmp, verifie 8192 octets et remplace default.raw565.
#
# v80 - 2026-10-26 - safe-modify - DETECTION DU DMD (find_dmd) renforcee : « DMD : non trouve » au lancement chez un utilisateur de la version installee (preferences non enregistrees -> aucune IP memorisee, et le balayage ne couvrait que le /24 de l'interface devinee, avec 0,35 s par hote). Maintenant : IP memorisee, nom dmd-marquee.local (mDNS), 192.168.0.51/.52, puis balayage du /24 de CHAQUE interface IPv4 active (_local_ipv4_prefixes), delai 1 s puis 2,5 s ; LAST_FIND_DMD_REPORT garde le detail de la recherche (affiche dans le journal [UPDATE]).
# v79 - 2026-10-26 - safe-modify - ONGLET PLAYLIST : la suppression d'un dossier/fichier de GIF retire aussi ses lignes de playlists/cache_master_gifs.dat (remove_from_master_gifs_cache) ; avant, le cache gardait des chemins disparus. Non publie.
#
# v78 - 2026-10-25 - safe-modify - ONGLET PLAYLIST DU TOOLKIT : envoi de dossiers de GIF du PC vers gifs/ d'un DMD RASPBERRY PI par Wi-Fi (dmd_is_raspberry_pi, send_gif_folders_to_pi, pi_send_gif_file ; Pi uniquement : l'ESP32 garde la copie sur carte SD). Non publie.
#
# v76 - 2026-10-22 - safe-modify - ANIMATIONS DE DEMARRAGE DU DMD (par defaut + 5 fetes : halloween, noel, nouvelan, valentin, paques) : boot_anim_fnv(), fetch_boot_anim() (defaut) et fetch_boot_anims() (toutes ; manifest.json {frames, files{...}} de binaries/boot_anim/ du depot, sha256 verifie, ou dossier local), install_boot_anim_to_dir(..., name) (Mode 1 : copie + relecture + empreinte), install_boot_anim_to_dmd() (envoi POST /upload?dir=_boot puis verification par GET /boot-anim du firmware >= 3.62, une reprise, etats ok/fail/unsupported), dmd_reboot(). Essais : copie, rejet d'un fichier invalide, envoi reel sur DMD1 (refus d'une ecriture SD tronquee detecte, empreinte fausse refusee). Non publie.
# v69 - 2026-10-07 - safe-modify - convert_system_themes() (Mode 13, themes SYSTEME recalbox-next / recalbox-240p) : embedded=True -> ajoute les logos EMBARQUES de la Recalbox (${system.logo}, depot GitLab Recalbox 10.1.1) pour que le DMD affiche les memes logos que l'ecran (« Multiplayer » et non la traduction par defaut « Multijoueur »). Numero de build : GUI v109 + tool v69 = 10969.
#
# v75 - 2026-10-20 - safe-modify - Raspberry Pi + cartes texte : etiquette de media par cible (ESP32 RECALBOXDMD / Pi RBPIDMD), cartes texte (text_card.py) pour les jeux sans logo, regle de conversion fidele (pixel-perfect, repli BOX exact si perte > 3 %), lecture d'images tolerante (scrapes illisibles), regenerate_text_cards() (Mode 18), conversion parallele, profil « 11.x-10.x ».
# v74 - 2026-10-16 - safe-modify - AVIS DE MISE A JOUR : changelog_url(lang) et fetch_changelog_text(lang) (derniere entree du CHANGELOG GitHub, Markdown retire, ~1 500 car., "" hors ligne) pour le lien « Notes de version » et la bulle de survol de la fenetre d'avis du GUI.
# v73 - 2026-10-15 - safe-modify - APERCUS des modes du menu « Download from GitHub » (infobulles du GUI) : build_download_previews(kind) -> [(png, legende)] pour le Mode 2 (6 logos de systemes _defaults), le Mode 11 (image du milieu de 6 GIFs du pack) et le Mode 13 (le logo SNES de chaque theme du paquet) ; raw565_bytes_to_png().
# v72 - 2026-10-15 - safe-modify - Mode 15 : apercus des themes de citations (fetch_quote_backgrounds() telecharge les fonds du paquet, render_quote_preview() dessine le fond assombri + un exemple de texte aux couleurs du fond, PNG 256x64).
# v71 - 2026-10-15 - safe-modify - THEMES DE CITATIONS (Mode 15 du GUI) : fetch_quotes_manifest(), quotes_theme_states(), install_quote_themes() (paquet GitHub carte SD/widgets/quotes/, sha256 verifie, fichier remplace sauvegarde dans widgets/quotes/_backup/<date>/, index _pack.json) ; check_for_updates() renvoie aussi quotes_latest (revision du paquet).
# v70 - 2026-10-14 - safe-modify - Plusieurs Recalbox (firmware 3.x) : split_recalbox_ips(), write_dmd_recalbox_ip(sd_dir, ip, all_ips) ecrit recalbox_ip + recalbox_ips dans le config.ini de la SD ; description du Mode 9 mise a jour (plusieurs IP, widgets Recalbox). Numero de build : inchange (a fixer a la publication).
# v68 - 2026-10-06 - safe-modify - reboot_recalbox() : redemarre la Recalbox par SSH (propose par le GUI v107 apres un Mode 9, les scripts utilisateur ne sont pris en compte qu'au demarrage). Numero de build : GUI v107 + tool v68 = 10768.
#
# v67 - 2026-10-04 - safe-modify - MISE A JOUR DU FIRMWARE PAR WI-FI (firmware 2.44) : dmd_supports_ota() (seuil OTA_MIN_FW_NUM=244), dmd_ota_start() (POST /ota/start), dmd_ota_wait() (interroge GET /load jusqu'a ota_last : en-cours -> ok:<v> | ok:deja-a-jour | echec:<cause>, delai 6 min, tolere les redemarrages du DMD). Le DMD telecharge lui-meme depuis GitHub ; la boite a outils ne fait que declencher et suivre. Utilise par le Mode 14 du GUI (v105).
#
# v66 - 2026-10-04 - safe-modify - La verification de mise a jour couvre aussi les SCRIPTS RECALBOX : check_for_updates() lit « scripts » dans manifest.json (numero d'ensemble publie) ; _dmd_probe() lit
#   scripts_bundle / rb_age dans GET /load du DMD (numero annonce par dmd_udp_resync v11 via « CMD=scriptver ») ; scripts_state() compare. Le GUI (v104) dit alors de faire un Mode 9. Numero de build : GUI v104 + tool v66 = 10466.
#
# v65 - 2026-10-04 - safe-modify - BUG REEL corrige via theme_logos v4 (embarque dans le build) : en mode variantes, les logos de BASE etaient convertis avec le chemin NEUTRE du theme au lieu de la variante US / anglais (midnight : la Super Nintendo de base etait la version japonaise « Super Famicom », region US comprise). Les conversions locales du Mode 12 et le paquet GitHub (PIPELINE_VERSION 3) sont corriges. Aucun changement de code dans ce fichier : numero de version releve pour produire un nouveau numero de build (GUI v103 + tool v65 = 10365).
#
# v64 - 2026-10-03 - safe-modify - LANGUE ET REGION A LA VOLEE (firmware v238 + script dmd_udp_resync v8) : plus de choix de langue pour les images. (1) download_defaults() telecharge TOUJOURS le jeu EN a plat PUIS les surcharges fr/ et es/ dans des SOUS-DOSSIERS _defaults/fr/ et _defaults/es/ (plus aplaties par-dessus la base) avec un _index.bin chacune ; le parametre lang est conserve mais ignore. (2) download_theme_logos() installe la base US + TOUTES les variantes du paquet (sous-dossiers l_<langue>/ et r_<region>/ avec leur _index.bin) ; marqueur sans langue. (3) compare_sd_with_theme_package() ne compare plus la langue. Le DMD choisit selon la langue et la region ANNONCEES par la Recalbox.
#
# v63 - 2026-10-03 - safe-modify - THEME PAR DEFAUT DE RECALBOX (recalbox-next, absent du hub et du dossier share/themes) : system_theme_names(), read_recalbox_active_theme() (emulationstation.theme.folder via SMB, "recalbox-next" si la cle est absente = defaut d'ES), convert_system_themes() (archive GitLab du depot recalbox/recalbox-themes, conversion EN LOCAL par theme_logos v2, deja a jour = ignore). Licence CC BY-NC-ND 4.0 : jamais dans le paquet GitHub.
#
# v62 - 2026-10-03 - safe-modify - find_dmd() / fw_version_num() : le toolkit lit la VERSION DU FIRMWARE FLASHE dans le DMD (champ fw_version de GET /load, firmware >= 2.37). Le DMD est cherche dans l'ordre : IP memorisee (prefs dmd_ip), 192.168.0.51/.52 (adresses constatees), puis balayage du /24 local (connexion TCP port 80 en parallele, 0,35 s, puis GET /load sur les seuls hotes qui repondent ; signature = champ "brightness"). Firmware < 2.37 : DMD reconnu mais version None (= anterieure a 2.37). Utilise par le GUI v100 pour comparer avec le dernier firmware publie.
#
# v61 - 2026-10-03 - safe-modify - check_for_updates() : verification discrete (6 s, silencieuse hors ligne) de la derniere version publiee. Boite a outils = derniere release GitHub (tag RecalBoxDMD_tool_vNNNN), firmware = docs/install/manifest.json (version lue dans le binaire par le workflow sync-installer-version.yml). Utilisee par le GUI v99 au demarrage.
#
# v60 - 2026-10-03 - safe-modify - download_theme_logos() : trace dans le journal des themes telecharges (nom + nombre de fichiers) et des themes deja a jour.
#
# v59 - 2026-10-03 - safe-modify - Mode 1 : choix des themes Recalbox a installer (demande utilisateur). write_dmd_theme_follow()
#      (cle feat_theme_follow= de config.ini, option du firmware v234), list_recalbox_themes() (dossiers de themes installes sur la
#      Recalbox, SMB puis SSH/SFTP), list_package_themes() (themes disponibles dans le paquet GitHub), match_recalbox_themes_to_package().
#
# v58 - 2026-10-03 - safe-modify - logos de theme : revision par theme + comparaison SD / paquet GitHub (demande utilisateur).
#      Le manifeste du paquet porte une revision (entry["rev"]) par theme ; download_theme_logos() la recopie dans
#      <theme>/_source.json (package_rev) et dans le marqueur _package.json (le marqueur ne depend plus de la date globale du
#      manifeste : un theme inchange n'est plus retelecharge quand un autre theme change). Nouvelles fonctions
#      fetch_theme_package_manifest() et compare_sd_with_theme_package() (fenetre Logos de theme : propose la MAJ de la SD).
#
# v57 - 2026-10-03 - safe-modify - LOGOS DE THEME RECALBOX (demande utilisateur, a ajouter au Mode 1) : download_theme_logos() telecharge le paquet publie sur GitHub (carte SD/systems/_defaults/_themes/ : manifest.json + logos de base US + surcharges fr/es a plat, generes par build_theme_package.py) dans systems/_defaults/_themes/<theme>/, DANS LA MEME LANGUE que les logos par defaut (parametre lang de download_defaults). Un seul fichier manifest.json (pas de listing API : quota 60/h). Telechargement parallele (_parallel_download_batch), marqueur _package.json par theme (generated+langue : theme deja a jour = saute), best-effort comme la surcharge de langue des defauts. Appele par le GUI (Mode 1, juste apres download_defaults).
#
# v56 - 2026-09-30 - safe-modify - BUG UTILISATEUR (toolkit build 8055 : carte SD 16 Go FAT32 reconnue par
#      Windows (lettre F:, DriveType=2, FAT32) mais pas listee par le toolkit). Cause NON reproduite ; le filtre
#      DriveType=2 n'est PAS en cause (hypothese DriveType=3 ecartee par l'utilisateur). Fragilites reelles
#      corrigees dans _query_logical_disks() (toutes silencieuses : except Exception: pass => liste vide) :
#      (1) decodage : subprocess text=True decodait en cp1252 la sortie PowerShell ecrite en page OEM (cp850/cp437
#      sur Windows FR/EN) ; un libelle de volume avec p.ex. u trema / E accent aigu (octets 0x81/0x90, indefinis en
#      cp1252) levait UnicodeDecodeError => liste vide. Sortie desormais forcee en UTF-8 et decodee en UTF-8
#      (errors=replace). (2) timeout PowerShell 15 -> 30 s (demarrage lent sous antivirus). (3) NOUVEAU repli Win32
#      natif _query_logical_disks_win32() (ctypes : GetLogicalDrives/GetDriveTypeW/GetVolumeInformationW/
#      GetDiskFreeSpaceExW, sans PowerShell ni WMI) utilise des que PowerShell echoue ou ne renvoie rien, avant
#      l'ancien repli wmic (absent de Windows 11 recent). Comportement inchange si PowerShell repond normalement.
#      Verifie : meme liste G/H/K/L sur la machine de dev qu'avant ; cause exacte chez l'utilisateur a confirmer.
#
# v55 - 2026-09-26 - safe-modify - Report dans la branche de dev du correctif publie dans main le 2026-09-25
#      (commit 5401df5, tools/RecalBoxDMD_tool_v8053 "v54") : REGRESSION v52 corrigee -- le type p/g/B de
#      systems_cache.dat est de nouveau deduit des images de JEUX de systems/<sys>/ (sous-dossiers compris),
#      jamais de _defaults/ (images systeme toujours en .raw565 => la v52 mettait tous les systemes en p et le
#      firmware v229 ne lisait plus aucun raw565pack de jeu en navigation rapide). Images non converties
#      comptees comme ce qu'elles deviendront (.png fixe, .gif animee). Nouvelle fonction _game_image_kinds().
#      Code identique a celui de main ; seule la numerotation differe (v54 de dev = Mode 4 fichiers a plat).
#
# v54 - 2026-09-25 - safe-modify - BUG REEL (retour utilisateur : "le tools ne convertit pas les GIF du dossier
#      personnalise en mode 4", dossier calib_quality/test_materiel = 10 .gif poses directement a la racine) :
#      _find_systems_images() (GUI, modes 4/5) traite un dossier contenant des images a son 1er niveau comme
#      UN systeme portant son propre nom, mais run_conversion_raw_only() filtrait sur rel.parts[0] = nom du
#      FICHIER -> 0 PNG / 0 GIF convertis, sans erreur. Meme regle que run_conversion() (Mode 5, system_key) :
#      un fichier a plat appartient au systeme systems_dir.name ; et sa sortie va dans
#      output_dir/<systems_dir.name>/ (avant : directement dans output_dir, hors de tout dossier systeme).
#      Dossiers organises en sous-dossiers systeme : chemins de sortie inchanges.
#
# v53 - 2026-09-24 - safe-modify - Flag "lent" de systems_cache.dat : les images non encore converties comptent
#      comme les fichiers qu'elles deviendront sur la SD (.png -> .raw565, .gif -> .raw565pack + .meta), compte par
#      nom de jeu (un jeu present en .png ET en .raw565 = 1). Retour utilisateur : mame/S = 1326 .png non convertis
#      donnait N au lieu de L. Verifie : dossier temporaire reel -> mame L (S=L, M=N, P=L) ; cas synthetiques
#      801 .raw565 -> L et 800 -> N (inchanges), 801 .png -> L, 500 .png + 500 .raw565 de memes noms -> N,
#      801 .gif -> L, 801 .png a plat -> L.
#
# v52 - 2026-09-24 - safe-modify - BUG REEL (retour utilisateur : Mode 7 "0 systemes trouves" sur le dossier
#      temporaire, alors que _defaults/ contient ses 280 .raw565). build_systems_cache() deduisait le type p/g/B
#      du contenu de systems/<sys>/ (images de JEUX converties) -- depuis le 1er commit de l'outil, contrairement
#      a sa docstring et au firmware (buildSysDefaultCache(), sysDefaultType() : le type sert a choisir l'image
#      par defaut _defaults/<sys>.raw565 ou .raw565pack). Des jeux encore en PNG (Mode 3) => 0 systeme. Type
#      desormais deduit de _defaults/<sys>.raw565 / .raw565pack+.meta. Liste des systemes limitee aux dossiers de
#      systems/ (+ default) : l'ancien complement "tout stem de _defaults" aurait donne 281 entrees (> SYS_CACHE_MAX
#      = 160 cote firmware, troncature). Messages [DEBUG] de l'ancienne logique retires. Verifie sur le dossier
#      temporaire reel : 73 entrees (72 systemes + default), 0 ecart avec la regle du firmware. Impacte aussi le
#      Mode 1 (meme fonction).
#
# v51 - 2026-09-23 - safe-modify - Copie des .hi MAME sans version en dur : zip
#      hiscore_hi_pack_v2.zip avec "mame/hiscore/<rom>.hi", dossier cible choisi sur
#      la Recalbox (mame.core de recalbox.conf, sinon plus recent saves/mame/mame0NNN).
#      Un changement de set/coeur MAME ne demande plus de modifier le toolkit. Voir
#      _pick_mame_core()/_map_hiscore_paths(). Chaines hiscore_mame_core/no_mame_core.
#
# v50 - 2026-09-22 - safe-modify - Mode 1 ET Mode 9 copient aussi les fichiers .hi
#      (hi-scores fbneo + mame0278, ~3000 fichiers) vers /recalbox/share/saves/ de la
#      Recalbox, JAMAIS en ecrasant un .hi deja present (demande utilisateur).
#      Nouveau : install_hiscore_files() (SMB puis repli SSH, creation exclusive "xb"
#      cote SMB, listing distant par dossier cote SFTP) alimentee par UN zip GitHub
#      (tools/hiscore_recalbox/hiscore_hi_pack.zip) ; appelee par les modes console 1
#      et 9 et par la GUI (v75). Les JSON hi-score (verified_default_scores.json,
#      hiscore_manifest.json) etaient DEJA installes avec userscripts/dmd_helpers/
#      (Modes 1 et 9) : aucun code a ajouter, seul le fichier GitHub est mis a jour.
#      Nouvelles chaines FR/EN/ES : hiscore_phase/fetch_fail/unavailable/result/summary.
#
# v49 - 2026-09-20 - safe-modify - download_defaults() n'installait jamais
#      _shuffle.raw565pack ni _shuffle.meta (filtre limite a .png/.gif/.raw565) :
#      sur une SD creee par le toolkit, le mode shuffle affichait un ecran vide
#      au lieu de l'image de brouillage CRT (firmware : _defaults en raw-only
#      strict). Extensions .raw565pack et .meta ajoutees au filtre.
#
# v48 - 2026-09-14 - safe-modify - Suite a un cas utilisateur reel : un
#      utilisateur avait deja une IP fixe attribuee AUTOMATIQUEMENT par son
#      routeur, puis a AUSSI configure une IP statique cote DMD -- cette
#      "double validation" (reservation DHCP routeur + IP statique DMD) a
#      cause un probleme de connexion important. Aucune API generique/
#      independante du fabricant n'existe pour detecter une reservation
#      DHCP deja en place cote routeur (verifie : chaque marque -- Freebox,
#      Livebox, etc. -- expose au mieux sa propre API proprietaire), donc
#      pas de detection automatique fiable possible. A la place : 2
#      nouvelles fonctions pour une etape IP fixe EXPLICITE et OPTIONNELLE
#      (case a cocher, decochee par defaut) ajoutee a la suite du dialogue
#      WiFi du Mode 1 (GUI) : get_local_network_hint() (best-effort,
#      Get-NetIPConfiguration -- proprietes structurees non traduites,
#      meme piege de libelles localises deja corrige sur netsh en v46 evite
#      d'emblee) pre-remplit passerelle/masque/DNS a partir de la config
#      reseau ACTUELLE de ce PC pour reduire le risque de faute de frappe
#      (cause probable du cas remonte), et write_dmd_static_ip() ecrit
#      wifi_static_enabled/wifi_static_ip/wifi_gateway/wifi_subnet/
#      wifi_dns1/wifi_dns2 dans config.ini (meme motif lecture-
#      modification-ecriture en une passe que write_dmd_wifi()) -- n'ecrit
#      rien si la case reste decochee (ip vide), comportement par defaut
#      inchange. Le dialogue GUI avertit explicitement l'utilisateur de ne
#      configurer qu'UNE seule des deux methodes (meme message que FAQ.md).
#
# v47 - 2026-09-14 - safe-modify - BUG REEL corrige (retour utilisateur en
#      direct : "l'app ne repond plus apres le clic sur Continuer" / "la
#      detection de la Recalbox a ete tres longue et a freeze l'app", juste
#      apres avoir teste avec succes le nouveau scan/verify WiFi de v45/v46)
#      -- 2 correctifs complementaires :
#      (1) verify_wifi_password() : supprimer le profil WLAN temporaire en
#      fin de fonction laisse le PC brievement sans reseau, le temps que
#      Windows se reassocie seul a son reseau habituel -- attend desormais
#      (timeout borne 8s) que l'interface soit reconnectee avant de rendre
#      la main, au lieu de laisser l'appelant s'enchainer immediatement sur
#      un adaptateur encore instable.
#      (2) detect_recalbox_share() : root cause du gel -- `Path(r"\\
#      RECALBOX\share").exists()` (resolution UNC/NetBIOS) n'a AUCUN
#      timeout configurable via l'API standard, et cette fonction est
#      appelee sur le thread principal du GUI juste apres l'etape WiFi
#      ci-dessus -- un adaptateur encore en reassociation peut la faire
#      bloquer des dizaines de secondes, gelant TOUTE l'application (pas
#      seulement cette fonction). Fix : execute le test dans un thread
#      demon avec timeout borne (3s) -- au-dela, retourne None (identique
#      au cas "non trouve" deja gere : repli prefs/saisie manuelle) au lieu
#      de bloquer indefiniment.
#
# v46 - 2026-09-14 - safe-modify - 2 BUGS REELS corriges (retour
#      utilisateur : "le popup ne detecte aucun reseau wifi", sur un
#      Windows en francais) dans les fonctions ajoutees en v45 :
#      (1) scan_wifi_networks_24ghz() decodait la sortie de netsh.exe via
#      `text=True` (encodage devine, cp1252 sur ce systeme) alors que
#      netsh produit reellement de l'UTF-8 -- mojibake constate en direct
#      ("lâ€™interfaceÂ : Wi-Fi") qui corrompait le separateur "espace
#      insecable + deux-points" utilise par Windows en francais avant
#      chaque valeur, cassant tous les regex (aucun SSID jamais retenu).
#      Fix : encoding="utf-8" explicite. (2) Le libelle "Channel" (anglais)
#      ne matchait jamais sur ce Windows qui affiche "Canal" -- meme bug
#      dans verify_wifi_password() avec "State"/"Etat" (retournait TOUJOURS
#      False). Fix scan : detection basee sur la VALEUR "x,x GHz"/"x.x GHz"
#      (libelle "Bande"/"Band" ignore, seul le separateur decimal varie),
#      fallback canal FR/EN "Canal"/"Channel". Fix verify : la ligne "SSID"
#      (jamais traduite) n'apparait de toute facon que si l'interface est
#      reellement connectee -- son match seul suffit, plus besoin de
#      "State"/"Etat". Verifie en direct : scan_wifi_networks_24ghz()
#      retourne maintenant correctement les reseaux 2,4GHz reels du poste
#      de test.
#
# v45 - 2026-09-13 - safe-modify - Demande utilisateur, suite au bug "boucle
#      sur l'AP au 1er demarrage" : nouvelles fonctions backend pour une
#      etape de pre-configuration WiFi en tete du Mode 1 (GUI v65) --
#      scan_wifi_networks_24ghz() (liste les SSID 2,4GHz visibles via
#      `netsh wlan show networks`, filtre par canal <=14),
#      verify_wifi_password() (verifie REELLEMENT un mot de passe en
#      tentant une connexion Windows via un profil WLAN temporaire
#      cree/detruit, `netsh wlan add/connect/delete profile` -- seule
#      methode fiable, pas de moyen de "tester" un mot de passe WPA2 sans
#      tenter une vraie association), write_dmd_wifi() (ecrit
#      wifi_enabled/wifi_ssid/wifi_password dans config.ini, meme motif
#      patch-cle-par-cle que write_dmd_recalbox_ip() ci-dessus -- ne touche
#      a aucune autre cle). Objectif : le DMD peut rejoindre le WiFi des le
#      1er boot sans jamais passer par l'AP/captive-portal.
#
# v44 - 2026-09-13 - safe-modify - Retour utilisateur : des fenetres
#      console (DOS) s'ouvraient brievement pendant le Mode 1 (pip
#      install Pillow/paramiko, detection de lecteurs amovibles via
#      PowerShell/wmic, et surtout la copie SD via robocopy -- la plus
#      visible car la plus longue). Cause : ces subprocess.Popen()/
#      check_call()/check_output() n'avaient pas creationflags=
#      CREATE_NO_WINDOW, donc Windows ouvre une console pour tout
#      processus enfant lance sans console attachee explicitement.
#      Fix : ajoute creationflags=(subprocess.CREATE_NO_WINDOW if
#      sys.platform=="win32" else 0) a chaque appel concerne
#      (ensure_dependencies(), _ensure_paramiko(), _list_removable_
#      drives() PowerShell+wmic, _robocopy()). Meme correctif applique
#      a _net_use_connect()/_net_use_disconnect() dans
#      RecalBoxDMD_GUI.py (utilises par le mode reseau SMB).
#
# v43 - 2026-09-06 - safe-modify - Retour utilisateur (test reel Mode 9
#      post-fusion v42) : ni dmd_helpers/ ni le nettoyage stale
#      n'apparaissaient dans le log Mode 9. Cause (2 volets) :
#      (1) dmd_helpers/ n'existait pas encore sur GitHub (confirme en
#      direct par appel API) -- l'utilisateur va le publier dans un
#      NOUVEAU sous-dossier dedie tools/recalbox_scripts/ (manual/ et
#      dmd_helpers/ en sous-dossiers, scripts d'evenement a plat a la
#      racine -- remplace l'ancien tools/ a plat). GITHUB_SCRIPTS_API_BASE/
#      GITHUB_SCRIPTS_RAW_BASE repointes en consequence ; nouvelle fonction
#      _list_recalbox_manual_files() (meme contrat que
#      _list_recalbox_dmd_helpers_files()) -- les scripts manuels ne sont
#      plus tries par nom (_is_manual_script) depuis une liste plate
#      partagee, ils viennent de leur propre sous-dossier GitHub.
#      (2) download_recalbox_scripts()/_download_recalbox_scripts_via_ssh()
#      (Mode 9, chemin SMB direct + repli SSH) ne geraient ni dmd_helpers/
#      ni le nettoyage stale -- seules stage_recalbox_scripts_locally()/
#      install_staged_scripts_to_share() (Mode 1) les geraient depuis le
#      v41. Les deux fonctions Mode 9 recoivent desormais le meme
#      traitement (fetch dmd_helpers/manual separement, copie routee par
#      sous-dossier d'origine, nettoyage stale APRES la copie -- SAUF si
#      le lot a ete interrompu via Stop/Skip, nouvelle garde
#      stopped_early). Corrige au passage un bug latent jamais exerce dans
#      le repli SSH : _sftp_ensure_userscripts_dirs() retourne un tuple
#      (manual_dst, helpers_dst), l'appelant ne le depaquetait pas
#      (manual_dst = tuple entier), remote_path aurait ete invalide des le
#      premier script manuel si ce chemin avait jamais ete declenche.
#      py_compile OK. PAS ENCORE TESTE EN CONDITIONS REELLES (le nouveau
#      dossier tools/recalbox_scripts/ n'existe pas encore sur GitHub au
#      moment de ce commit) -- a valider une fois publie.
#
# v42 - 2026-09-06 - safe-modify - Fusion `master` -> `dev/core-reassignment`
#      (resolution de la divergence des deux branches) : les deux branches
#      avaient chacune numerote leurs propres versions depuis v35 (commun),
#      historique reconstitue et renumerote sequentiellement par date
#      reelle ci-dessous, rien de perdu. Voir HANDOFF_SESSION_2026-09-05_
#      merge-divergence.md pour le detail du diagnostic et le plan de
#      resolution.
#
# v41 - 2026-09-04 - safe-modify - Toujours en dev/core-reassignment, RIEN
#   publie sur GitHub (branche main/master) a ce stade -- ces changements
#   corrigent le CODE de l'installeur pour quand une publication aura lieu,
#   le depot GitHub public reste lui-meme inchange pour l'instant (verifie :
#   contient encore les anciens noms de scripts manuels et ne contient PAS
#   dmd_score[...].sh/dmd_achievement[...].sh/dmd_helpers/ -- decalage
#   attendu tant que dev n'est pas fusionne/publie).
#   (1) 5 scripts manuels renommes ("DMD" en premier au lieu de la fin,
#   retour utilisateur : regroupe les 5 dans le tri alphabetique du
#   gestionnaire de contenu Recalbox) -- _MANUAL_SCRIPT_MARKERS mis a jour,
#   _LEGACY_MANUAL_SCRIPT_NAMES ajoute (anciens noms, utilises UNIQUEMENT
#   pour detection/suppression lors d'une reinstallation, jamais pour de
#   nouveaux telechargements).
#   (2) dmd_helpers/ (helpers Python hi-score/infos/description + manifest
#   + singleton_lock.sh, v156/v42 firmware+scripts) etait ENTIEREMENT
#   absent du perimetre de cet installeur -- _list_recalbox_dmd_helpers_files()/
#   stage_recalbox_scripts_locally()/install_staged_scripts_to_share()/
#   install_staged_scripts_via_ssh() le gerent desormais (sous-dossier
#   distinct, tout fichier present copie tel quel, absence cote GitHub
#   traitee comme "0 fichier", pas une erreur).
#   (3) Nettoyage des fichiers STALES ajoute (demande explicite
#   utilisateur : "bien verifier qu'il supprime les anciens") -- APRES la
#   copie des nouveaux fichiers, jamais avant (garde les anciens
#   fonctionnels si la copie echoue en cours de route). 2 mecanismes
#   distincts selon le type : scripts manuels via une liste explicite de
#   noms legacy connus (_LEGACY_MANUAL_SCRIPT_NAMES) ; scripts d'evenement
#   via la "famille" du nom (partie avant le premier "[", voir
#   _event_script_family()) -- detecte et supprime automatiquement
#   d'anciennes variantes d'un meme script dont la liste d'evenements entre
#   crochets a change entre versions (meme classe de probleme que les
#   fichiers "_disabled_stale_..." deja trouves a la main sur RB1, voir
#   DECISIONS.md). dmd_helpers/ volontairement EXCLU de ce nettoyage --
#   aucune convention de famille/renommage n'y existe encore. Implemente
#   en filesystem (_remove_stale_files_fs(), SMB -- pathlib gere les UNC
#   nativement) ET en SFTP (_sftp_remove_stale_files(), repli SSH).
#   py_compile verifie OK. PAS ENCORE TESTE EN CONDITIONS REELLES (aucune
#   Recalbox avec les anciens noms encore installes disponible ce soir
#   pour un vrai test de migration) -- a valider au prochain deploiement
#   via ce tool specifiquement (le deploiement direct plink/pscp de ce
#   soir n'est pas passe par ce code).
#
# v40 - 2026-08-23 - safe-modify - Retour utilisateur : "le cadre de
#      selection de la carte SD est toujours vide, aucun lecteur dedans"
#      -- bug DEJA CORRIGE sur master (commit 88d2f1b, v38 (master)
#      ci-dessous), jamais porte vers cette branche dev (divergee juste
#      avant ce fix). Porte tel quel depuis master, meme code, non
#      redivergee -- voir v38 (master) ci-dessous pour le detail complet
#      (root cause wmic.exe, _query_logical_disks() via Get-CimInstance).
#
# v39 - 2026-08-23 - safe-modify - Chantier "bucket" : flag "lent" (L,
#      declenche l'ecran masque d'attente cote firmware) calcule PAR SOUS-
#      DOSSIER ALPHABETIQUE (bucket) au lieu de PAR SYSTEME ENTIER --
#      penalisait inutilement un sous-dossier peu peuple des qu'un AUTRE
#      sous-dossier du meme systeme faisait depasser le seuil au total
#      agrege. Porte depuis le worktree dev-slow-flag-per-bucket (v29,
#      jamais merge) vers dev-core-reassignment. _bucket_letter_for_stem
#      (stem) : nouvelle fonction, factorise la regle de bucket (1ere
#      lettre du nom sans extension, majuscule, '#' si non-alpha/vide)
#      auparavant dupliquee dans _alpha_subdir()/_alpha_subdir_if_needed()
#      -- ces deux fonctions l'appellent desormais au lieu de reimplementer
#      le calcul, comportement strictement inchange. build_systems_cache()
#      : count_ext_over() (comptage recursif os.walk sur tout l'arbre)
#      remplace par count_ext_over_per_bucket() (scan NON recursif
#      os.scandir de chacun des 27 sous-dossiers + des eventuels fichiers
#      residuels laisses "a plat" -- assignes a leur bucket via
#      _bucket_letter_for_stem()). systems_cache.dat gagne un 4eme champ
#      optionnel (27 caracteres 'L'/'N', ordre de LETTERS), ecrit apres le
#      flag agrege (toujours calcule, OR de tous les buckets, pour compat
#      firmware non modifie). Cote firmware : voir changelog de
#      RecalBox_DMD.ino v124 (meme plan, plus un bug d'initialisation
#      heap evite en portant, absent de la branche source).
#      IMPORTANT : slow_threshold s'applique desormais PAR BUCKET (pas
#      par systeme entier) -- valeur par defaut ramenee de 5000 a 800 en
#      consequence (voir RecalBoxDMD_prefs.py v9/RecalBoxDMD_GUI.py v54,
#      retour utilisateur explicite : le 5000 avait ete introduit
#      uniquement pour compenser l'ancien calcul agrege par systeme
#      entier, qui n'existe plus).
#
# v38 (master) - 2026-08-19 - safe-modify - Fix detection carte SD (bug
#      utilisateur : carte visible dans l'Explorateur Windows mais jamais
#      dans le tool, "Aucun lecteur amovible detecte" en Mode 1/6/8). Root
#      cause confirmee en reproduisant en direct : _list_removable_drives()/
#      _ex() reposaient exclusivement sur "wmic logicaldisk", or wmic.exe
#      est retire par defaut sur les builds recentes de Windows 11 --
#      subprocess levait FileNotFoundError, avalee par l'except Exception:
#      pass existant, donc liste vide silencieuse quel que soit l'etat reel
#      des lecteurs. Les 2 fonctions partagent desormais
#      _query_logical_disks() (nouveau), qui interroge WMI via
#      "Get-CimInstance Win32_LogicalDisk" (PowerShell, pas le CLI wmic.exe
#      deprecie) et parse le CSV avec le module csv standard au lieu d'un
#      split(",") manuel. Repli sur l'ancien "wmic" conserve en dernier
#      recours (machines ou powershell serait absent/bloque) -- best
#      effort, non garanti. Comportement inchange sinon : toujours
#      DriveType=2 (amovible), memes tuples de retour pour les 4 sites
#      d'appel existants (GUI Mode 1/6/8, CLI Mode 6/8).
#
# v37 - 2026-08-16 - safe-modify - Fix lenteur signalee "16 par 16, plusieurs
#      minutes entre chaque lot" sur les telechargements _defaults/pack GIFs :
#      _parallel_download_batch()/_dl_one() appelait
#      urllib.request.urlretrieve() SANS timeout -- avec 16 threads en
#      parallele (_PARALLEL_DOWNLOAD_MAX_WORKERS), une seule connexion qui
#      traine bloquait son slot indefiniment (souvent plusieurs minutes
#      avant un eventuel timeout OS) avant que le lot suivant ne demarre.
#      Fix : socket.setdefaulttimeout(20) pose avant de lancer le
#      ThreadPoolExecutor, restaure apres (valeur precedente sauvegardee).
#      Absent de dev-core-reassignment jusqu'a la fusion v42 (2026-09-06).
#
# v36 - 2026-08-15 - safe-modify - download_defaults() : nouveau parametre
#      optionnel lang="en" (aussi "fr"/"es"). Apres le telechargement du jeu
#      EN habituel (base/fallback garanti pour tout systeme/genre), si
#      lang != "en" on recupere en plus le sous-dossier GitHub
#      systems/_defaults/<lang>/ (memes noms de fichiers) et on ecrase
#      localement, a plat, les seuls fichiers qui y existent -- les genres
#      non traduits restent donc en EN plutot que d'echouer/manquer. Le
#      sous-dossier distant est ignore par le listing existant (qui filtre
#      deja type=="file", les dossiers "fr"/"es" ne remontaient pas) : rien
#      ne change pour lang="en" (comportement identique a avant ce patch).
#      Absent de dev-core-reassignment jusqu'a la fusion v42 (2026-09-06) --
#      voir RecalBoxDMD_GUI.py v50 (systems_image_lang, appelant cote GUI).
#
# v35 - 2026-08-13 - safe-modify - Support des 2 nouveaux scripts Recalbox
#      "Luminosite DMD +10%.sh"/"-10%.sh" (marquee/cmd/brightness_up et
#      /brightness_down, cf. firmware v77) : marqueur "Luminosite DMD"
#      ajoute a _MANUAL_SCRIPT_MARKERS pour qu'ils soient routes vers
#      userscripts/manual (comme Reboot/WiFi Recovery/Config Web) et non
#      userscripts/ racine (reserve aux scripts d'evenement). mode9_desc
#      (FR/EN/ES) et docstring de download_recalbox_scripts() mis a jour
#      pour citer les 6 scripts installes par Mode 1/Mode 9 (au passage,
#      corrige une omission preexistante : "Reboot DMD" n'y etait deja pas
#      mentionne alors que le marqueur existait depuis un fix precedent).
#
# v34 - 2026-08-11 - safe-modify - "main_opt_quit" (bouton Quitter, 3
#      langues) en MAJUSCULES -- demande utilisateur (voir aussi
#      RecalBoxDMD_GUI.py v46 pour le bouton Demarrer).
#
# v33 - 2026-08-11 - safe-modify - Seuil flag "L" (build_systems_cache(),
#      jusqu'ici code en dur a 5000) rendu reglable : nouveau parametre
#      optionnel slow_threshold sur build_systems_cache(), resolu depuis
#      RecalBoxDMD_prefs.get("slow_threshold") quand non fourni explicitement
#      -- source unique, tous les appelants (GUI Mode 1/3/8, CLI) heritent
#      automatiquement du reglage utilisateur (onglet Parametres, GUI v45)
#      sans modification de leurs appels. Repli 5000 sur toute erreur de
#      lecture/conversion (coherent avec la valeur par defaut historique).
#
# v32 - 2026-08-10 - safe-modify - Repli du seuil flag "L" de 15000 (v31,
#      test) a 5000, suite au test reel v31 : mame/S (1547) et mame/M (1019)
#      confirmes trop lents SANS mask (2-3s par jeu, cas fallback/jeu absent
#      mesure a 3.3s -- cause identifiee : drawRaw565() tente d'abord le
#      chemin alphaSubdirPath, qui force un scan du dossier physique complet
#      quand le fichier est absent -- 4641 entrees dans mame/S). mame redevient
#      seul systeme en flag L (10420 > 5000, tous les autres restent sous
#      5000 : atarist 3926 est le plus proche). Voir
#      [[project-recalbox-dmd-slow-flag-per-bucket]].
#
# v31 - 2026-08-10 - safe-modify - Seuil du flag "L" (lent, ecran masque
#      d'attente) remonte de 800 a 15000 (build_systems_cache(), 3 appels
#      count_ext_over sur .raw565/.raw565pack/.meta) -- decision utilisateur
#      pour tester en reel si le mask est encore necessaire maintenant que
#      le cache bigramme (games_cache.bin) est fiable (fix v30). Objectif :
#      plus AUCUN systeme en flag L avec ce seuil (le plus gros, mame,
#      totalise 10420 fichiers par extension < 15000). Si le delai reel
#      s'avere trop lent sans mask, repli prevu a 5000 (mame resterait seul
#      en L, tous les autres systemes restent sous cette barre -- voir
#      [[project-recalbox-dmd-slow-flag-per-bucket]] pour le detail des
#      comptages par systeme/bucket).
#
# v30 - 2026-08-09 - safe-modify - Fix bug reel signale par l'utilisateur :
#      flags "?" (fallback) sur de nombreux logos de jeux sur les systemes
#      flag "L" (lents, ex: amiga600), meme quand le fichier converti
#      existe bel et bien sur la carte SD sous le bon nom. Root cause
#      trouvee par comparaison exhaustive (676 paires de lettres testees,
#      script dedie) : _calc_bigram_idx() (ici, cote construction du
#      cache games_cache.bin) et bigramIndex() (RecalBox_DMD.ino, cote
#      lecture au runtime) calculaient des index COMPLETEMENT differents
#      pour la meme paire de lettres -- 100% de desaccord sur les 676 cas
#      testes. Les deux formules ne s'accordaient QUE par coincidence
#      quand le 1er caractere n'est pas une lettre (les deux cotes
#      retournent 0 dans ce cas special) -- ce qui explique pourquoi
#      certains jeux (ex: "4D Sport Driving", commence par un chiffre)
#      s'affichaient correctement alors que d'autres sur le MEME systeme
#      flag L (ex: "Zynaps") echouaient systematiquement : le systeme
#      flag L n'a AUCUN repli sur un acces disque direct en cas d'echec du
#      cache (a la difference des systemes normaux, ou openBestMedia() est
#      tente ensuite), donc un index bigramme errone y donne TOUJOURS "?".
#      Fix : _calc_bigram_idx() reecrite pour reproduire EXACTEMENT
#      l'algorithme bigramIndex() du firmware (meme decoupage 1+i1*27,
#      meme gestion des cas non-alphabetiques) -- verifie par script de
#      comparaison directe sur les 676 paires, 0 desaccord restant apres
#      fix. Necessite de regenerer games_cache.bin (Mode 5/6) et de le
#      recopier sur la carte SD pour que le fix prenne effet -- aucun
#      changement firmware necessaire (bigramIndex() cote C++ reste la
#      reference, c'est le cote Python qui s'aligne dessus).
#
# v29 - 2026-08-03 - safe-modify - RECONSTRUCTION apres perte accidentelle
#      du worktree dev-cache-externalisation (git worktree remove --force
#      execute par une autre session sur un worktree contenant des
#      fichiers jamais suivis par git -- tools/*.py entier, aucun backup
#      exterieur disponible). Reconstruit depuis la memoire projet
#      detaillee (project_recalbox_dmd_playlist_tab.md) directement dans
#      ce worktree (dev-tous-txt-filter, "chantier actif"), a l'etat
#      FINAL documente (sans rejouer chaque etape intermediaire de
#      l'historique v29-v49 d'origine). Ajout `import filecmp`
#      (necessaire pour copy_external_gifs_to_sd). Backend Playlist
#      complet : PLAYLIST_GIFS_DIRNAME/PLAYLIST_DIR_NAME/
#      PLAYLIST_FULL_MARKER_PREFIX, list_playlist_gif_folders(),
#      list_gif_files_in_folder(), list_existing_playlists(),
#      _parse_full_folders_marker(), read_playlist()/
#      read_playlist_full_folders(), write_playlist() (parametre
#      full_folders -> marqueur "# FULL:dossier1,dossier2" en tete si
#      non vide, retrocompatible sinon), delete_playlist(),
#      build_playlist_entries_from_folders()/_from_files(),
#      copy_external_gifs_to_sd() (collision : identique->skip via
#      filecmp, different->renommage auto _2/_3), regenerate_playlist_gifs_cache()
#      (cache_master_gifs.dat, extension .dat hors convention .txt donc
#      invisible pour le firmware/list_existing_playlists), update_playlists_referencing_folder()
#      (ajout auto aux playlists FULL qui referencent le dossier + repli
#      retrocompatible pour les playlists sans marqueur qui referencaient
#      deja le dossier), remove_playlist_entries()/delete_gif_file()/
#      delete_gif_folder() (suppression physique + nettoyage playlists).
#      Verifie (script scratchpad, 8 scenarios bout-en-bout : listing,
#      ecriture/lecture avec et sans marqueur, suppression, 3 cas de
#      collision de copie, regeneration du cache maitre, mise a jour
#      selective FULL vs personnalise vs legacy, suppression en cascade)
#      -- **1 vrai bug trouve et corrige pendant la reconstruction**
#      (absent de la version d'origine perdue, ou alors deja corrige la-
#      bas sans que la memoire le mentionne) : remove_playlist_entries()
#      couplait a tort la mise a jour du marqueur FULL au changement des
#      entrees de ligne (un dossier entierement supprime dont aucune
#      entree de playlist ne subsistait deja ne retirait pas ce dossier
#      du marqueur) -- les 2 aspects sont desormais verifies
#      independamment. py_compile + smoke-test OK.
#
# v28 - 2026-07-26 - safe-modify - VRAIE cause du bug v25/v26/v27 (repli SSH
#      qui echouait toujours avec "Authentication failed", meme apres le fix
#      look_for_keys=False de v26, meme IP confirmee identique au nom qui
#      marche en SMB) : RECALBOX_SSH_PASSWORD etait "root", alors que le
#      vrai mot de passe root par defaut de Recalbox est "recalboxroot"
#      (confirme par l'utilisateur -- "root" est correct uniquement pour le
#      nom d'utilisateur). Toutes les tentatives precedentes (v25 pre-check
#      reachability, v26 look_for_keys/allow_agent, v27 diagnostic repr())
#      etaient donc de fausses pistes qui n'auraient jamais pu resoudre une
#      authentification avec un mot de passe simplement faux. Corrige :
#      RECALBOX_SSH_PASSWORD = "recalboxroot". py_compile verifie OK. PAS
#      ENCORE reteste en conditions reelles (mais tres haute confiance --
#      cause directement confirmee par l'utilisateur, pas une deduction).
#
# v27 - 2026-07-26 - safe-modify - Suite du bug v25/v26 : IP confirmee
#      identique au nom "recalbox" par l'utilisateur (meme machine), donc
#      ni une IP perimee ni le blocage invite SMB classique (le message
#      remonte etait mode9_share_unreachable, pas mode9_guest_blocked).
#      Piste retenue la plus probable : Windows traite differemment un nom
#      simple (NetBIOS, zone "intranet local") d'une IP brute pour le SMB
#      invite -- comportement du client SMB de Windows, hors de portee du
#      code Python. Ajout d'un log de diagnostic (repr(recalbox_host)) en
#      entree de download_recalbox_scripts() pour ecarter definitivement un
#      caractere invisible (espace largeur nulle etc.) issu d'un copier-
#      coller, que .strip() ne retire pas et qu'un print() normal ne
#      revelerait pas -- les 2 chemins de saisie (CLI input().strip(), GUI
#      Entry.get().strip()) sont deja corrects par ailleurs. py_compile
#      verifie OK. PAS ENCORE reteste en conditions reelles.
#
# v26 - 2026-07-26 - safe-modify - Suite du bug v25 : l'utilisateur confirme
#      que l'IP saisie est correcte (accessible en SSH via un outil tiers
#      avec les memes identifiants root/root) -- donc pas un probleme d'IP
#      perimee, mais un vrai echec d'authentification paramiko cote outil
#      ("Authentication failed"). Cause probable : _ssh_connect_recalbox()
#      appelait client.connect() SANS look_for_keys=False/allow_agent=False
#      -- par defaut paramiko essaie d'abord toute cle privee locale (~/.ssh)
#      puis un agent SSH (Pageant...) AVANT le mot de passe fourni ; si
#      l'utilisateur a des cles SSH configurees pour d'autres usages, ces
#      tentatives peuvent epuiser le nombre max de tentatives d'authen-
#      tification du serveur dropbear de la Recalbox avant meme que
#      root/root soit essaye, remontant un echec generique meme si le mot
#      de passe est correct. Fix : look_for_keys=False, allow_agent=False
#      ajoutes -- force un essai direct par mot de passe/keyboard-
#      interactive, jamais de cle. python -m py_compile verifie OK. PAS
#      ENCORE reteste en conditions reelles.
#
# v25 - 2026-07-26 - safe-modify - Bug remonte : le Mode 9 (installation des
#      scripts Recalbox seule) transferait bien en saisissant le nom
#      ("recalbox") mais pas en saisissant directement l'IP. Cause trouvee
#      par lecture du code : download_recalbox_scripts() (utilisee par le
#      Mode 9) tentait os.listdir() sur le chemin UNC SANS la
#      pre-verification rapide is_recalbox_reachable() (port 445, ~1.5s)
#      que install_recalbox_scripts() (Mode 1) fait deja avant d'appeler
#      son equivalent -- asymetrie trouvee entre les deux modes. Sans ce
#      garde, un hote saisi en IP peut faire attendre le redirecteur SMB
#      de Windows tres longtemps avant de lever une erreur qui declenche le
#      repli SSH (v24), donnant l'impression que l'IP "ne marche pas" alors
#      que SSH aurait fonctionne s'il avait ete atteint plus vite. Fix :
#      meme garde is_recalbox_reachable() ajoutee dans
#      download_recalbox_scripts(), repli SSH immediat si le port SMB n'est
#      pas rapidement joignable. python -m py_compile verifie OK. PAS
#      ENCORE reteste en conditions reelles (a confirmer specifiquement
#      avec une IP directe).
#
# v24 - 2026-07-23 - safe-modify - Demande utilisateur (cas reel : un
#      utilisateur sur reseau segmente par VLAN a SSH joignable mais SMB
#      bloque -- 445/139 filtres, 22 autorise) : repli SSH/SFTP automatique
#      pour Mode 1 ET Mode 9 quand le partage SMB est injoignable.
#      Nouveau : RECALBOX_SSH_USER/PASSWORD ("root"/"root", identifiants
#      par defaut documentes publiquement par Recalbox),
#      RECALBOX_SSH_USERSCRIPTS_PATH ("/recalbox/share/userscripts"),
#      _ensure_paramiko() (installe paramiko via pip a la demande, meme
#      mecanisme que Pillow/ensure_dependencies() mais seulement si le
#      repli SSH est reellement tente), is_recalbox_ssh_reachable() (test
#      TCP port 22), _ssh_connect_recalbox()/_sftp_ensure_userscripts_dirs()
#      (helpers partages), install_staged_scripts_via_ssh() (Mode 1 --
#      copie via SFTP les fichiers deja mis en scene localement),
#      install_recalbox_scripts() (Mode 1 -- tente SMB, repli SSH
#      automatique si injoignable, retourne aussi la methode utilisee),
#      _download_recalbox_scripts_via_ssh() (Mode 9 -- meme repli mais
#      telechargement direct GitHub->SFTP, sans mise en scene locale,
#      pour ne pas changer le comportement de download_recalbox_scripts()
#      au-dela de l'ajout du repli). download_recalbox_scripts() (Mode 9)
#      appelle desormais ce repli des que le partage SMB est injoignable
#      (share introuvable OU acces invite bloque winerror 1272) au lieu de
#      simplement abandonner. Smoke-teste : is_recalbox_ssh_reachable,
#      _ensure_paramiko (installation reelle via pip reussie), toutes les
#      nouvelles fonctions chargent sans erreur. PAS ENCORE teste avec une
#      vraie Recalbox joignable en SSH seul (cas reel du VLAN).
#
# v23 - 2026-07-22 - safe-modify - Nouvelle write_dmd_recalbox_ip(sd_dir,
#      ip) (demande utilisateur) : ecrit/patch "recalbox_ip=" dans
#      config.ini (meme logique lecture-modification-ecriture que
#      write_dmd_language()). Cette cle est deja lue par le firmware pour
#      le MQTT et pre-remplit le champ "IP Recalbox" de la page web config
#      -- normalement auto-detectee par mDNS au premier boot, mais
#      seulement si la Recalbox est joignable a ce moment precis. L'ecrire
#      directement avec l'IP deja validee par l'utilisateur en Mode 1 (RB
#      confirmee ET scripts installes avec succes) evite cette dependance,
#      meme Recalbox eteinte au moment du premier boot/de la config web.
#      Appelee depuis RecalBoxDMD_GUI.py::_pipeline_mode_1() (v38).
#      Smoke-teste (3 cas : absent/present-patch-cible/ip-vide-no-op) OK.
#
# v22 - 2026-07-22 - safe-modify - Bug trouve : le dossier
#      "recalbox_userscripts" (mise en scene locale Mode 1, v21) etait
#      copie tel quel vers la carte SD par _copy_to_drive() (utilisee par
#      le GUI, Mode 6) -- alors qu'il est destine a une copie MANUELLE vers
#      le partage reseau de la Recalbox, pas a la SD du DMD. Fix : nouveau
#      _walk_for_sd_copy(src) (os.walk avec elagage top-level via
#      _SD_COPY_EXCLUDED_DIRS) utilise par _copy_to_drive() pour le
#      decompte total ET la boucle de copie (les deux DOIVENT utiliser le
#      meme elagage, sinon total_files desynchronise de copied). _robocopy()
#      (utilisee par le CLI, chemin distinct) recoit le meme traitement via
#      son flag /XD existant. Smoke-teste (dossier temporaire avec
#      systems/ + recalbox_userscripts/manual/) : seul systems/ apparait
#      dans le parcours, total_files correct.
#
# v21 - 2026-07-22 - safe-modify - Refonte de l'installation des scripts
#      Recalbox en Mode 1 (demande utilisateur, nouveau flux complet) :
#      (1) Nouvelle _list_recalbox_script_files() : factorise l'appel API
#      GitHub (deja present dans download_recalbox_scripts(), extrait sans
#      changement de comportement). (2) Nouvelle
#      stage_recalbox_scripts_locally(dest_dir, progress_cb) : telecharge
#      les scripts vers un dossier LOCAL (dest_dir/manual/ + dest_dir/,
#      meme arborescence que le partage reseau) -- ne necessite aucun acces
#      a une Recalbox, juste Internet. Appelee INCONDITIONNELLEMENT en tete
#      de _pipeline_mode_1() (GUI), pour que l'utilisateur ait toujours une
#      copie prete a glisser-deposer manuellement, meme si l'install reseau
#      echoue/n'est pas tentee. (3) Nouvelle
#      install_staged_scripts_to_share(staged_dir, host, progress_cb) :
#      copie (pas de re-telechargement GitHub) les scripts DEJA mis en
#      scene localement vers \\<host>\share\userscripts\... -- remplace
#      download_recalbox_scripts() comme mecanisme d'install reseau pour le
#      Mode 1 (Mode 9 continue d'utiliser download_recalbox_scripts()
#      directement, inchange). Smoke-teste : resolve_recalbox_ip,
#      is_recalbox_reachable, stage_recalbox_scripts_locally (4/4 fichiers,
#      arborescence manual/ correcte) OK.
#
# v20 - 2026-07-22 - safe-modify - Nouvelle resolve_recalbox_ip(host) :
#      resout un nom NetBIOS ("RECALBOX") en IP numerique via
#      socket.gethostbyname(), pour affichage utilisateur dans le pre-vol
#      Mode 1 du GUI -- le nom "RECALBOX" est identique quelle que soit la
#      Recalbox physique allumee sur le reseau (detection auto par nom de
#      machine par defaut), donc inutile pour distinguer laquelle est visee
#      quand plusieurs sont allumees ; seule l'IP le permet.
#
# v19 - 2026-07-22 - safe-modify - (1) Nouvelle is_recalbox_reachable(host) :
#      connexion TCP courte (port 445/SMB, timeout 1.5s) pour tester la
#      joignabilite REELLE d'une cible Recalbox, utilisee par le GUI en
#      pre-vol Mode 1 (le simple "il y a une IP en cache dans les prefs" ne
#      prouvait pas que la Recalbox etait allumee maintenant -- bug remonte
#      par l'utilisateur : aucun prompt ni test de connexion visible).
#      (2) mode1_title harmonise fr/en/es (contenu complet identique,
#      prefixe "MODE 1 (AUTO) —"/"MODO 1 (AUTO) —" au lieu de "MODE AUTO"
#      en FR / description tronquee en EN/ES).
#
# v18 - 2026-07-21 - safe-modify - mode_full() (Mode 1) : installation des
#      scripts Recalbox deplacee tout en tete de pipeline (avant extraction/
#      téléchargement/conversion), juste apres write_dmd_language() -- le
#      script marquee est indispensable au bon fonctionnement de l'appareil
#      (pas juste optionnel), demande utilisateur pour tenter cette etape
#      des le debut, pendant que l'utilisateur est encore devant son ecran,
#      au lieu de l'enterrer en fin de pipeline non surveille.
#
# v17 - 2026-07-21 - safe-modify - DMD multilingue (demande utilisateur) :
#      nouveau CURRENT_LANG (code langue courant "fr"/"en"/"es", tenu a
#      jour partout ou T est reassigne -- select_language() ici,
#      RecalBoxDMD_GUI.py::_set_toolkit_language() cote GUI). Nouvelle
#      write_dmd_language(sd_dir, lang) : ecrit/patch la cle "language="
#      dans sd_dir/config.ini (lecture-modification-ecriture, cree le
#      fichier si absent, preserve toute autre cle deja presente). Appelee
#      automatiquement dans mode_full() (Mode 1 uniquement, le pipeline
#      "premier lancement") juste apres prepare_sd_card(). Meme langue
#      pour l'outil et le DMD (pas de preference separee) -- decision
#      utilisateur. Smoke-test des 3 cas (absent/present/langue invalide)
#      OK.
#
# v16 - 2026-07-21 - safe-modify - [Session parallele, suite du v15] Une fois
#      le blocage invite SMB leve, `download_recalbox_scripts()` echouait
#      encore avec "HTTP Error 404" x4 (2 sous-dossiers x 2 tentatives) :
#      GITHUB_SCRIPTS_API_BASE pointait vers "contents/scripts" avec des
#      sous-dossiers "scripts/manual"/"scripts/events" qui n'existent pas
#      sur github.com/shan-aya/RecalBoxDMD (verifie en direct contre l'API
#      -- la racine du depot contient binaries/, carte SD/, docs/, history/,
#      medias/, tools/ ; aucun dossier "scripts"). Les 3 scripts existent en
#      realite a plat sous tools/ (WiFi Recovery DMD.sh, Config Web
#      DMD(sync)(progress).sh, marquee[...].sh). Fix : GITHUB_SCRIPTS_API_
#      BASE/GITHUB_SCRIPTS_RAW_BASE pointent desormais vers "contents/tools"
#      (un seul listing, plus de sous-dossiers cote GitHub) ; le tri manuel
#      vs evenement se fait cote client par nom de fichier (nouvelle
#      fonction _is_manual_script(), marqueur "Config Web DMD" -> userscripts
#      /manual, sinon -> userscripts/). Verifie en direct contre l'API
#      GitHub reelle : listing + routage + telechargement raw des 3 fichiers
#      OK (plus de 404).
#
# v15 - 2026-07-21 - safe-modify - [Session parallele -- voir aussi v14
#      ci-dessous, ecrit par une autre session Claude Code sur le meme lot
#      Mode 9] Diagnostic reseau reel sur un cas concret (IP 192.168.0.35,
#      Recalbox allumee/joignable confirme, ping+port 445 OK) : le message
#      mode9_share_unreachable() etait affiche a tort -- cause reelle =
#      Windows bloque l'acces invite SMB non authentifie
#      (EnableInsecureGuestLogons=False, defaut Windows 10/11), identique
#      que la cible soit "RECALBOX" ou l'IP directe (confirme par
#      `net use` -> erreur systeme 1272). `download_recalbox_scripts()`
#      remplace le test `share_root.exists()` (qui avale silencieusement
#      l'erreur reelle) par un `os.listdir(share_root)` explicite : si
#      `OSError.winerror == 1272`, affiche desormais le message dedie
#      `mode9_guest_blocked` (diagnostic + commande PowerShell admin
#      Set-SmbClientConfiguration -EnableInsecureGuestLogons $true -Force)
#      au lieu du message generique "partage introuvable" qui aiguillait a
#      tort vers une verification reseau/IP. Nouvelle cle TRANSLATIONS
#      (parite stricte fr/en/es, 219/219/219 verifie).
#
# v14 - 2026-07-21 - safe-modify - Backup pris apres coup (voir
#      _backups/_index.md, checkpoint 2026-07-21_00-31-49) : nouveau mode 9
#      "Installer les scripts Recalbox", remplace le mecanisme FTP cote
#      firmware (abandonne : la Recalbox cible ne fait tourner aucun serveur
#      FTP). Le transfert passe desormais par ce meme outil Windows, via
#      simple copie de fichier vers le partage SMB de la Recalbox
#      (`\\<host>\share\...`, resolu nativement par Windows, aucune
#      bibliotheque FTP/SMB ajoutee). Nouveau : constantes
#      GITHUB_SCRIPTS_API_BASE/GITHUB_SCRIPTS_RAW_BASE (depot
#      shan-aya/RecalBoxDMD, dossier scripts/), detect_recalbox_share()
#      (tente `\\RECALBOX\share` -- resolution NetBIOS du nom par defaut,
#      zero dependance -- avant repli sur saisie manuelle),
#      download_recalbox_scripts() (telecharge scripts/manual -> userscripts
#      /manual et scripts/events -> userscripts, meme mecanisme Contents API
#      + urlretrieve que download_defaults()), mode_install_recalbox_scripts
#      _console() (wrapper console, entree "9" dans show_advanced_menu()/
#      run_mode()), et une nouvelle phase dans mode_full() (Mode 1) juste
#      apres download_defaults() : resout la cible via detect_recalbox_share
#      () puis prefs.get("recalbox_ip"), execute si trouvee, saute
#      silencieusement sinon (pas de saisie interactive forcee en plein
#      pipeline). Nouvelles cles TRANSLATIONS (parite stricte fr/en/es) :
#      mode9_title/mode9_short_title/mode9_desc/mode9_ip_prompt/
#      mode9_autodetect_ok/mode9_result_ok/mode9_result_fail/
#      mode9_share_unreachable/mode1_scripts_phase/mode1_scripts_skip.
#
# v13 - 2026-07-20 - safe-modify - Audit complet de la traduction FR/EN/ES :
#      ~45 nouvelles cles ajoutees (popup Tkinter de conversion, messages
#      GIF/build_cache/download_defaults/suppression PNG-GIF, copie SD
#      (_copy_to_drive/_copy_specific_files/_robocopy), console Mode 1
#      (check_missing_images_gamelist/check_final_media), labels de
#      progression GUI). Corrige 2 bugs reels trouves pendant l'audit :
#      (1) main_opt2_desc existait deja traduit mais n'etait jamais appele
#      (texte francais en dur affiche dans les 3 langues au menu avance) ;
#      (2) tr('dl_done') etait affiche sans etre appele avec son argument
#      dans mode_extract_download_defaults_only() (affichait la repr Python
#      de la lambda au lieu du texte) -- remplace par mode2_no_other_step/
#      mode2_copy_hint. Restaure aussi def _robocopy() qui avait disparu
#      (son "def" avait ete supprime, laissant le corps en code mort
#      inatteignable dans _copy_specific_files) : le Mode 6 "Copier sur la
#      carte SD" plantait avec NameError des qu'on l'utilisait. Les rapports
#      generes sur disque (mode8_report_*.txt, mode8_final_report_*.csv/.txt)
#      sont desormais en anglais fixe (choix utilisateur) au lieu du
#      francais fixe precedent, independamment de la langue d'interface.
#      Parite des cles verifiee (208/208/208 fr/en/es), compilation +
#      smoke-test des nouvelles cles (47 cles x 3 langues) OK.
#
# v12 - 2026-07-13 - safe-modify - download_defaults() : nouveau parametre
#      overwrite_existing_files=True. Quand un fichier de systems/_defaults/
#      existe deja et que ce parametre est False, le fichier est conserve
#      (message dl_file_skip) au lieu d'etre re-telecharge -- sauf
#      "default.raw565" qui est TOUJOURS re-telecharge/ecrase quel que soit
#      ce parametre (c'est l'image de secours geree par
#      set_default_fallback_image()/_apply_custom_default_fallback() cote
#      GUI, elle doit rester coherente avec le choix utilisateur courant).
#      Suppression du shutil.rmtree(defaults_dir) precedent (qui rendait
#      tout choix "conserver" impossible) : le dossier est desormais cree
#      avec mkdir(exist_ok=True) sans purge prealable. Nouvelle cle de
#      traduction dl_file_skip (fr/en/es).
#
# v11 - 2026-07-11 - safe-modify - Ajout de set_default_fallback_image() :
#      convertit une image (PNG ou autre) vers systems/_defaults/default.raw565,
#      reutilisant convert_png_to_raw565_only() telle quelle (deja compatible :
#      _alpha_subdir_if_needed() exclut "_defaults" du bucketing alphabetique,
#      donc le chemin de sortie n'est jamais modifie). Permet a l'utilisateur
#      de choisir l'image de secours du firmware (cote GUI : nouveau bouton
#      "Image de secours").
#
# v10 - 2026-07-11 - safe-modify - Renommage des identifiants de profil
#      RECALBOX_PROFILES : "10.1" -> "11.x-10.x", "9.2" -> "9.x" (plus generique,
#      couvre les sous-versions). "legacy" inchange. Repercute cote
#      RecalBoxDMD_GUI.py (combobox Mode 1/3/8, traductions, valeurs par
#      defaut) et RecalBoxDMD_prefs.py.
# v9 - 2026-07-10 - safe-modify - Mode 1 : gestion des versions Recalbox pour
#      le scrape marquee/logo. Profil "9.x" corrige (tag "thumbnail" au lieu
#      de "image" -- recommandation : la marquee doit etre scrapee dans le
#      champ "Selectionnez le type de vignette", pas "type d'image", pour
#      eviter le conflit avec un autre visuel). img_subdir corrige pour
#      "9.x"/"legacy" : "media/thumbnails"/"media/images" (prefixe "media/"
#      confirme par captures d'ecran reelles fournies par l'utilisateur,
#      coherent avec "media/wheels" du profil 10.x). Ajout
#      list_scrape_media_files() et clean_scrape_media_folders() :
#      nettoyage (avec apercu prealable) des dossiers media sur le partage
#      ROMs reel, systeme par systeme, avant un nouveau scrape Recalbox.
# v8 - 2026-07-10 - safe-modify - Reprise apres interruption de la copie SD
#      (_copy_to_drive) : ecriture atomique via fichier .part + os.replace()
#      (empeche un fichier corrompu/partiel d'etre pris pour "deja copie"
#      apres un crash/debranchement), skip par comparaison de taille au
#      lieu de la seule existence, arret precoce si la destination
#      disparait en cours de copie, manifest JSON persiste
#      (_copy_progress.json) pour detecter une copie interrompue au
#      prochain lancement. Ajout _copy_specific_files() pour un retry
#      cible sur les fichiers en echec (extrait _copy_one_file() en
#      fonction partagee)
# v7 - 2026-07-10 - safe-modify - check_final_media() : si le sous-dossier
#      d'un systeme (3do, amiga600...) est totalement absent d'un cote
#      (dossier temporaire OU SD), ce cote est ignore pour ce systeme
#      (verification basee sur l'autre cote uniquement) au lieu de
#      signaler chaque jeu comme "absent". Si absent des deux cotes,
#      compte a part dans "not_checked" (aucun motif affiche)
# v6 - 2026-07-10 - safe-modify - check_missing_images_gamelist() et
#      check_final_media() appellent desormais progress_cb() (kinds
#      "mode8_check"/"final_media") avec une progression globale reelle
#      (jeux traites/total), corrige la barre de progression figee pendant
#      le Mode 8
# v1 -
# v2 - 2026-07-08 - safe-modify - Ajout Mode 8 2026-07-08 - Version de base
# v3 - 2026-07-10 - safe-modify - check_missing_images_gamelist : utilise
#      resolve_image_path() (chemin exact du gamelist.xml) au lieu du
#      matching fuzzy par nom nettoye (hash/parentheses), source des
#      erreurs de reconnaissance en mode 8
# v4 - 2026-07-10 - safe-modify - _alpha_subdir_if_needed() idempotent :
#      corrige un bug ou convert_png_to_raw565_only()/
#      convert_gif_to_raw565pack_meta() re-imbriquaient un 2e sous-dossier
#      alphabetique (ex: systems/snes/K/K/nom.raw565) sur un fichier deja
#      bucketise, rendant le fichier invisible pour le firmware (qui ne
#      teste que systems/<sys>/<Lettre>/nom.raw565 puis le chemin plat)
# v5 - 2026-07-10 - safe-modify - Ajout check_final_media() +
#      generate_final_media_report() : compare le rapport Mode 8 avec le
#      dossier temporaire (et en option la SD physique) pour distinguer
#      images manquantes cote ROMs / non converties / non copiees sur SD
# ============================================

#!/usr/bin/env python3
"""
recalbox_toolkit.py — Unified tool for ESP32 Marquee
=====================================================
1. Gamelist extraction + 128x32 conversion + build cache
2. Gamelist extraction only
3. 128x32 conversion only
4. Build games_cache only
"""

# ─────────────────────────────────────────────────────────────────────────────
# CHANGELOG / MODIFS (GUI + docs) — RetroBoxLED_tool3.3
#
# Contexte : ces notes documentent les changements appliqués sur le toolkit
# (et l’interface GUI associée) dans le dossier retroboxled_tools3.3.
# ─────────────────────────────────────────────────────────────────────────────
# 1) Mode 2 (GUI) : comportement “download-only”
#    - Mode 2 ne doit plus déclencher extraction/conversion/sélection systèmes.
#    - La pipeline GUI passe désormais selected_systems = None pour Mode 2.
#    - L’autodétection/zone “systèmes” n’est plus visible en Mode 2.
#
# 2) Mode 2 (GUI) : titres / descriptifs harmonisés
#    - Mise à jour du titre Mode 2 (FR/EN/ES) pour refléter “systems/_defaults via GitHub uniquement”.
#    - Mise à jour des textes “Détail du mode” en langage courant.
#
# 3) Mode 1 (GUI) : correction sélection manuelle
#    - Bug corrigé : la sélection manuelle d’1 seul système n’influençait pas le traitement.
#    - Fix : le pipeline Mode 1 utilise désormais cfg.systems_selected (au lieu d’écraser par None).
#
# 4) Mode 7 / Copie SD (GUI) : barre de progression supportée
#    - Bug corrigé : la barre de progression ne bougeait pas pendant la copie robocopy.
#    - Fix : Mode 7 repasse la ProgressBar en mode indeterminate pendant robocopy, puis à 100% en fin.
#
# 5) Aide GUI (README)
#    - README.fr.md réécrit pour coller aux fonctionnalités du script tool3.3 (modes + fichiers générés).
#    - Traductions EN/ES ajoutées/sauvegardées (README.md, README.es.md) avec le même contenu adapté.
#
# 6) Cache unifié (v3.3.1)
#    - build_cache() remplace collect_games_for_folder : scan récursif rglob unique, produit un seul
#      games_cache.bin au lieu de multiples fichiers par lettre.
#    - _calc_bigram_idx() : calcul d'index bigramme compatible NB_IDX=703 (format ESP32).
#    - EXTENSIONS_CACHE étendu à .raw565 et .raw565pack pour que le cache trouve les fichiers
#      après conversion PNG→raw565 et GIF→raw565pack.
#
# 7) Pillow DeprecationWarning (v3.3.1)
#    - Trois appels à rgb_img.getdata() remplacés par rgb_img.tobytes() avec itération sur les
#      triplets RGB, supprimant le warning DeprecationWarning de Pillow.
#
# NOTE :
# - Les modifications ci-dessus impactent principalement RetroBoxLED_gui.py
#   (et les fichiers README *.md). Ce changelog résume l’historique pour RetroBoxLED_tool3.3.py.
# ─────────────────────────────────────────────────────────────────────────────

import os
import re
import sys
import shutil
import struct
import time
import threading
import tempfile
import json
import filecmp
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path
from typing import Optional
from urllib.parse import unquote

import RecalBoxDMD_prefs as prefs

# ─────────────────────────────────────────────────────────────────────────────
#  PAUSE CONTROLLER
# ─────────────────────────────────────────────────────────────────────────────


class PauseController:
    """
    Écoute la touche P en arrière-plan pendant un traitement.
    États : RUNNING / PAUSED / SKIP / STOP
    """

    RUNNING = "running"
    PAUSED = "paused"
    SKIP = "skip"
    STOP = "stop"

    def __init__(self):
        self.state = self.RUNNING
        self._lock = threading.Lock()
        self._thread = None
        self._active = False

    def start(self, listen_keyboard: bool = False):
        self.state = self.RUNNING
        self._active = True
        self._thread = None
        # Le thread clavier console a été retiré — la GUI pilote pause/stop.
        pass

    def stop(self):
        self._active = False

    def request_pause(self):
        with self._lock:
            if self.state == self.RUNNING:
                self.state = self.PAUSED

    def request_resume(self):
        with self._lock:
            if self.state in (self.PAUSED, self.SKIP):
                self.state = self.RUNNING

    def request_skip(self):
        with self._lock:
            if self.state in (self.RUNNING, self.PAUSED):
                self.state = self.SKIP

    def request_stop(self):
        with self._lock:
            if self.state in (self.RUNNING, self.PAUSED, self.SKIP):
                self.state = self.STOP

    def is_running(self):
        with self._lock:
            return self.state == self.RUNNING

    def should_skip(self):
        with self._lock:
            return self.state == self.SKIP

    def should_stop(self):
        with self._lock:
            return self.state == self.STOP

    def wait_if_paused(self):
        """Attend tant que l'état est PAUSED (bloque le thread principal)."""
        while True:
            with self._lock:
                if self.state != self.PAUSED:
                    break
            time.sleep(0.1)


# Global pause controller
PAUSE = PauseController()

# ─────────────────────────────────────────────────────────────────────────────
#  TRANSLATIONS
# ─────────────────────────────────────────────────────────────────────────────

TRANSLATIONS = {
    "fr": {
        "pillow_installing": "⚙️  Pillow n'est pas installé. Installation automatique en cours...",
        "pillow_ok": "✅ Pillow installé avec succès !\n",
        "pillow_fail": "❌ Impossible d'installer Pillow.\n   Lance manuellement : pip install Pillow\n   La conversion 128x32 sera désactivée.\n",
        "main_title": "RetroBoxLED Toolkit for Recalbox",
        "dl_title": "🌐  DOSSIER _defaults (images systèmes)",
        "dl_missing": "   ℹ️  Aucun dossier _defaults/ trouvé dans sd_card/systems/.",
        "dl_exists": "   ℹ️  Le dossier _defaults/ existe déjà dans sd_card/systems/.",
        "dl_ask_download": "Télécharger _defaults/ depuis GitHub (RetroBoxLED) ?",
        "dl_ask_update": "Mettre à jour _defaults/ depuis GitHub (RetroBoxLED) ?",
        "dl_skip": "   ⏭️  Téléchargement ignoré.",
        "dl_starting": "⬇️  Téléchargement des fichiers depuis GitHub...",
        "dl_file_ok": lambda n, i, t: f"   {i:4d}/{t} ✅ {n}",
        "dl_file_err": lambda n, e: f"   ⚠️  {n} — {e}",
        "dl_interrupted": lambda n: f"   ⏹️  Téléchargement interrompu : {n} fichier(s) manquant(s), repris au prochain lancement",
        "dl_file_skip": lambda n, i, t: f"   {i:4d}/{t} ⏭️  {n} (deja present, conserve)",
        "dl_done": lambda n: f"✅ {n} fichiers téléchargés dans _defaults/",
        "dl_lang_title": lambda lang: f"🌐  Téléchargement des images systèmes traduites ({lang})",
        "dl_lang_fail": lambda lang: f"⚠️  Échec du téléchargement des images {lang} — les visuels EN restent en place.",
        "dl_lang_done": lambda n, lang: f"✅ {n} fichiers {lang} téléchargés (les genres non traduits restent en EN)",
        "theme_pkg_title": lambda lang: f"🎨  Logos des thèmes Recalbox ({lang})",
        "theme_pkg_fail": "⚠️  Paquet de logos de thèmes indisponible — les logos par défaut restent en place.",
        "theme_pkg_uptodate": "✅ Logos de thèmes déjà à jour.",
        "theme_pkg_starting": lambda n, f: f"   ⬇️  {n} thème(s), {f} fichier(s) à télécharger…",
        "theme_pkg_done": lambda n, t, lang: f"✅ {n} fichiers téléchargés pour {t} thème(s) ({lang})",
        "dl_fail_api": "❌ API GitHub inaccessible. Vérifiez votre connexion internet.",
        "github_rate_limit_msg": lambda reset_time: (
            f"⏳ Limite de requêtes GitHub atteinte (quota horaire de l'API, "
            f"60 requêtes/heure sans connexion). Réessayez après {reset_time}."
        ),
        "gifpack_title": "📦 Téléchargement du pack gratuit de GIFs...",
        "gifpack_fail_api": lambda e: f"❌ API GitHub inaccessible ({e}). Vérifiez votre connexion internet.",
        "gifpack_fail_subfolder": lambda sub, e: f"   ⚠️  Sous-dossier '{sub}' ignoré ({e})",
        "gifpack_starting": lambda total, nsub: f"   {total} GIFs trouvés dans {nsub} sous-dossier(s)",
        "gifpack_file_ok": lambda n, i, t: f"   {i:4d}/{t} ✅ {n}",
        "gifpack_file_err": lambda n, e: f"   ⚠️  {n} — {e}",
        "gifpack_done": lambda n: f"✅ {n} GIFs téléchargés",
        "gifpack_playlist_ok": "✅ Playlist vitrine 'RpiTeaM eLLuiGi.txt' téléchargée et sélectionnée par défaut",
        "gifpack_playlist_fail": lambda e: f"⚠️  Échec téléchargement playlist vitrine ({e}) — repli sur ALL.txt",
        "all_playlist_created": lambda n: f"✅ Playlist 'ALL.txt' créée ({n} dossier(s), tous les GIFs de la carte)",
        "all_playlist_skipped_empty": "ℹ️  Aucun GIF sur la carte — playlist 'ALL.txt' non créée, aucune playlist par défaut",
        "dl_replacing": "🗑️  Remplacement du _defaults/ existant...",
        "main_prompt": "Que voulez-vous faire ?",
        "main_opt1": "Extraction gamelist + Conversion 128x32 + Build cache  (TOUT)",
        "main_opt2": "Seulement extraire les images des gamelists",
        "main_opt3": "Seulement convertir des images en 128x32",
        "main_opt4": "Seulement construire le games_cache.bin",
        "main_opt7": "Interface graphique (Tkinter)",
        "mode9_title": "MODE 9 — Installer les scripts Recalbox",
        "mode9_short_title": "Installer les scripts Recalbox",
        "mode9_desc": "Installe/met à jour les scripts utilisateur Recalbox (WiFi Recovery, Config Web, Reboot, Luminosité +10%/-10%, pont marquee) directement sur le partage réseau de la Recalbox — y compris les widgets Recalbox (challenge, récompenses, santé). Vous pouvez saisir PLUSIEURS Recalbox, adresses IP séparées par des virgules : les scripts sont installés sur chacune.",
        "mode9_ip_prompt": "Adresse IP ou nom réseau de la Recalbox (plusieurs possibles, séparées par des virgules)",
        "mode9_autodetect_ok": lambda host: f"✅ Recalbox détectée automatiquement : {host}",
        "mode9_result_ok": lambda n: f"   ✅ {n}",
        "mode9_result_fail": lambda n, e: f"   ❌ {n} — {e}",
        "mode9_result_removed": lambda n: f"   🗑️ {n} (ancienne version, supprimée)",
        "mode9_share_unreachable": lambda host: f"❌ Partage réseau introuvable ({host or 'aucune cible'}) — vérifie que la Recalbox est allumée et joignable.",
        "mode9_guest_blocked": "❌ Accès invité SMB bloqué par la stratégie de sécurité Windows (pas un problème réseau/IP) — active \"Autoriser les connexions invité non sécurisées\" : PowerShell en Administrateur -> Set-SmbClientConfiguration -EnableInsecureGuestLogons $true -Force, puis réessaie.",
        "mode9_smb_fallback_ssh": "⚠️  Partage SMB injoignable — tentative de repli via SSH (identifiants Recalbox par défaut)...",
        "paramiko_installing": "⚙️  paramiko n'est pas installé (nécessaire pour le repli SSH). Installation automatique en cours...",
        "paramiko_ok": "✅ paramiko installé avec succès !\n",
        "paramiko_fail": "❌ Impossible d'installer paramiko.\n   Lance manuellement : pip install paramiko\n   Le repli SSH sera désactivé.\n",
        "ssh_connect_fail": lambda host, e: f"❌ Connexion SSH impossible ({host}) — {e}",
        "mode1_scripts_staged": "\n📥  Préparation locale des scripts Recalbox (dossier temporaire)...",
        "mode1_scripts_phase": "\n📂  Installation des scripts Recalbox...",
        "mode1_scripts_skip": "\n⏭️  Recalbox non confirmée — scripts non installés automatiquement (copie manuelle possible depuis le dossier temporaire, ou Mode 9 plus tard).",
        "mode1_scripts_installed_via": lambda m: f"   ℹ️  Installés via {'SMB' if m == 'smb' else 'SSH (repli)'}.",
        "hiscore_phase": "\n🏆  Copie des fichiers hi-score (.hi) vers la Recalbox — les .hi déjà présents ne sont jamais écrasés...",
        "hiscore_fetch_fail": lambda e: f"❌ Téléchargement des .hi impossible (GitHub) — {e}",
        "hiscore_unavailable": "❌ Copie des .hi impossible : ni le partage SMB ni SSH n'ont répondu (Recalbox éteinte ou injoignable). Relance le Mode 9 plus tard.",
        "hiscore_result": lambda c, s, m: f"   ✅ {c} .hi copiés, {s} déjà présents (conservés tels quels) — via {'SMB' if m == 'smb' else 'SSH (repli)'}.",
        "hiscore_summary": lambda c, s: f".hi : {c} copiés, {s} déjà présents",
        "hiscore_mame_core": lambda core: f"   ℹ️  .hi MAME installés pour le cœur {core} (saves/mame/{core}/hiscore).",
        "hiscore_no_mame_core": lambda n: f"   ⚠️  Cœur MAME introuvable sur la Recalbox (recalbox.conf) — {n} .hi MAME non copiés. Lance un jeu MAME une fois puis relance le Mode 9.",
        "main_choice": "Votre choix (1-9) : ",
        "main_opt_quit": "QUITTER",
        "main_warn": "⚠️  Tape un chiffre entre 0 et 9.\n",
        "back": "↩  Retour en arrière",
        "back_main": "\n  ↩  Retour au menu principal...",
        "back_roms": "\n  ↩  Retour au choix du dossier roms...",
        "yes_no": "(o/n)",
        "yes_vals": ("o", "oui", "y", "yes"),
        "no_vals": ("n", "non", "no"),
        "warn_yn": "⚠️  Tape o ou n.\n",
        "warn_choice": "⚠️  Tape 0, 1 ou 2.\n",
        "after_menu": "Que voulez-vous faire ensuite ?",
        "after_opt1": "Retour au menu principal",
        "after_opt6": "Copier sur la carte microSD maintenant  (mode 8)",
        "after_opt_files": "Copier les fichiers générés sur la carte microSD",
        "press_enter": "Appuie sur Entrée pour fermer...",
        "press_enter_cont": "Appuie sur Entrée pour continuer quand même...",
        "path_local": "  1  →  Lecteur local  (ex: D:\\Recalbox\\roms)",
        "path_network": "  2  →  Réseau / NAS   (ex: \\\\192.168.1.1\\share\\roms)",
        "path_choice": "Votre choix (0, 1 ou 2) : ",
        "path_local_lbl": "Chemin du dossier  (0 pour revenir) : ",
        "path_net_lbl": "Chemin réseau      (0 pour revenir) : ",
        "path_not_found": "❌ Dossier introuvable. Vérifie le chemin et réessaie.\n",
        "sd_erase_ask": "Voulez-vous l'effacer complètement avant de continuer ?",
        "sd_erased": "🗑️  Dossier effacé et recréé.",
        "sd_erase_err": "❌ Erreur lors de l'effacement. Ferme les fichiers ouverts dans sd_card/ et réessaie.",
        "sd_kept": "   ℹ️  Contenu conservé, les fichiers existants seront écrasés ou ignorés.",
        "ext_title": "🚀 ÉTAPE 1/3 — EXTRACTION DES IMAGES",
        "ext_roms_where": "\n📍 OÙ SE TROUVENT VOS ROMS ?",
        "ext_systems": "systèmes avec gamelist.xml détectés",
        "ext_games_found": "jeux trouvés",
        "ext_xml_err": "ERREUR XML",
        "ext_already": "déjà présente",
        "ext_missing_tag": "MANQUANT",
        "ext_summary_copied": "copiées",
        "ext_summary_skip": "déjà présentes",
        "ext_summary_miss": "manquantes",
        "ext_log_header": "=== IMAGES MANQUANTES ===\n",
        "ext_log_source": "Source : ",
        "ext_log_summary": "=== RÉSUMÉ ===\n",
        "ext_log_games": "Jeux parcourus    : ",
        "ext_log_copied": "Images copiées    : ",
        "ext_log_skipped": "Déjà présentes    : ",
        "ext_log_missing": "Images manquantes : ",
        "conv_title": "🖼️  ÉTAPE 2/3 — CONVERSION 128x32",
        "conv_png_only": "\n⚠️  INFO : Seuls les fichiers PNG seront convertis en 128x32.\n          Les GIF sont conservés tels quels.\n",
        "conv_gif_info": "GIF trouvés → convertis en raw565pack/meta.",
        "conv_png_count": "PNG à convertir en 128x32",
        "conv_summary_done": "PNG convertis",
        "conv_summary_err": "erreurs",
        "conv_summary_gif": "GIF raw565pack/meta",
        "conv_no_pillow": "❌ Pillow n'est pas installé. Installe-le avec : pip install Pillow",
        "conv_src_where": "\n📍 OÙ SE TROUVENT LES IMAGES À CONVERTIR ?\n   (dossier systems/ contenant les sous-dossiers par système)",
        "cache_title": "💾 ÉTAPE 3/3 — BUILD GAMES CACHE",
        "cache_scan": "[INFO] Scan de : ",
        "cache_found_sys": "systèmes,",
        "cache_found_games": "jeux trouvés",
        "cache_no_sys": "⚠️  Aucun système trouvé. Vérifiez le dossier systems/.",
        "cache_size": "Ko",
        "cache_sys_where": "\n📍 OÙ SE TROUVE LE DOSSIER SYSTEMS ?",
        "cache_sys_detected": "✅ Dossier systems/ détecté : ",
        "cache_sys_use": "Utiliser ce dossier ?",
        "cache_sys_missing": "⚠️  Aucun dossier systems/ trouvé dans ",
        "mode1_title": "MODE 1 (AUTO) — Extraction images depuis Recalbox + Conversion raw 128x32 + Cache + copie vers la SD",
        "mode2_title": "MODE 2 — Téléchargement systems/_defaults via GitHub uniquement",
        "mode3_title": "MODE 3 — Extraction des images depuis Gamelist.xml uniquement (dossier ROMS)",
        "mode4_title": "MODE 4 — Conversion PNG→raw565 + GIF→raw565pack/meta depuis un dossier spécifié",
        "mode5_title": "MODE 5 — Conversion en 128x32 uniquement",
        "mode6_title": "MODE 6 — Génération de games_cache.bin uniquement",
        "mode7_title": "MODE 7 — Génération de systems_cache.dat uniquement",
        "done": "🎉 TERMINÉ !",
        "done_sd": "📂 Dossier microSD card       : ",
        "done_cache": "💾 Cache                 : ",
        "done_log": "📋 Log images manquantes : ",
        "done_copy_sd": "Copiez le contenu de ce dossier à la racine de votre carte microSD.",
        "done_extracted": "📂 Images extraites dans : ",
        "done_log2": "📋 Log : ",
        "done_converted": "📂 Images converties dans : ",
        "done_cache2": "💾 Cache généré : ",
        "done_copy_cache": "Copiez ces fichiers à la racine de votre carte microSD.",
        "done_cache_files": "💾 Fichiers générés :",
        "src_ok": "✅ Dossier : ",
        "roms_ok": "✅ Dossier ROMs : ",
        "sysc_title": "MODE 7 — Génération de systems_cache.dat",
        "sysc_no_defaults": "⚠️  Aucun dossier _defaults/ trouvé dans systems/.",
        "sysc_found": lambda n: f"   📂 {n} systèmes trouvés dans _defaults/",
        "sysc_line": lambda t, n: f"   {'✅' if t != '?' else '⚠️ '} {t}  {n}",
        "sysc_unknown": "⚠️  Pas de .gif ni .png trouvé pour ce système.",
        "sysc_done": lambda n, p: f"✅ {n} systèmes écrits dans {p}",
        "sysc_copy": "Copiez systems_cache.dat à la racine de votre carte microSD.",
        "sysc_hint": "   (L'ESP32 l'utilisera au prochain démarrage sans rescanner)",
        "flash_title": "MODE 8 — Copier sur la carte microSD",
        "flash_no_sdcard": "⚠️  Le dossier sd_card/ est vide ou absent. Lancez un autre mode d'abord.",
        "flash_no_win": "⚠️  Ce mode est uniquement disponible sur Windows.",
        "flash_admin_warn": "⚠️  Droits administrateur requis. Relancez le script en tant qu'Administrateur.",
        "flash_drives_title": "\n💾  LECTEURS DISPONIBLES (amovibles / carte microSD) :",
        "flash_no_drives": "⚠️  Aucun lecteur amovible détecté. Insérez votre carte microSD et réessayez.",
        "flash_drive_choice": "Choisissez le lecteur de destination (0 pour revenir) : ",
        "flash_drive_warn": "⚠️  Choix invalide.\n",
        "flash_drive_sel": lambda d, s: f"\n✅ Destination : {d}  ({s})",
        "flash_mode_title": "\n⚙️  MODE DE COPIE",
        "flash_mode_opt1": "Formater en FAT32 puis copier  (ATTENTION : efface tout sur la SD)",
        "flash_mode_opt2": "Copier uniquement — écraser les fichiers existants",
        "flash_mode_opt3": "Copier uniquement — ignorer les fichiers existants (garder ce qui est déjà là)",
        "flash_mode_choice": "Votre choix (0-2) : ",
        "flash_mode_warn": "⚠️  Tape 0, 1 ou 2.\n",
        "flash_fmt_confirm": lambda d: f"⚠️  TOUTES LES DONNÉES sur {d} seront effacées. Êtes-vous sûr ?",
        "flash_fmt_abort": "   ↩  Formatage annulé.",
        "flash_fmt_start": lambda d: f"🗑️  Formatage de {d} en FAT32...",
        "flash_fmt_ok": "✅ Formatage terminé.",
        "flash_fmt_err": lambda e: f"❌ Erreur de formatage : {e}",
        "flash_copy_start": lambda s, d: f"\n📋 Copie de {s} → {d} (robocopy /MT:32)...",
        "flash_copy_ok": "✅ Copie terminée.",
        "flash_copy_err": lambda c, copied, total: f"⚠️ robocopy retour {c} — {copied}/{total} copiés (vérifiez la sortie ci-dessus)",
        "main_opt6": "Copier sd_card/ sur la carte microSD  (rapide, robocopy)",
        "main_opt5": "Générer systems_cache.dat  (index systèmes ESP32)",
        "pause_hint": "   ⏸️  Appuie sur [ESC] pour mettre en pause",
        "pause_title": "\n⏸️  PAUSE",
        "pause_opt1": "Continuer",
        "pause_opt2": "Passer à l'étape suivante",
        "pause_opt3": "Arrêter le script",
        "pause_choice": "Votre choix (1-3) : ",
        "pause_warn": "⚠️  Tape 1, 2 ou 3.\n",
        "pause_resuming": "▶️  Reprise...",
        "pause_skipping": "⏭️  Passage à l'étape suivante...",
        "pause_stopping": "🛑  Arrêt demandé.",
        "sys_sel_title": "🎮  SYSTÈMES DÉTECTÉS",
        "sys_sel_none": "⚠️  Aucun système avec gamelist.xml trouvé dans ce dossier.",
        "sys_sel_prompt": "Quels systèmes traiter ?",
        "sys_sel_opt_all": "Tous les systèmes",
        "sys_sel_opt_pick": "Choisir les systèmes à traiter",
        "sys_sel_pick_hint": "Entrez les numéros séparés par des virgules (ex: 1,3,5) ou 0 pour tout sélectionner :",
        "sys_sel_warn": "⚠️  Sélection invalide. Réessayez.\n",
        "sys_sel_selected": lambda n: f"✅ {n} système(s) sélectionné(s).",
        "main_opt_advanced": "Menu avancé  (modes 2 à 8)",
        "advanced_title": "MODES AVANCÉS",
        "advanced_prompt": "Choisissez un mode avancé :",
        "advanced_back": "Retour au menu principal",
        "main_opt2_desc": "Extraction + téléchargement _defaults depuis GitHub (uniquement)",
        "popup_conv_title": "RetroBoxLED — Conversion 128x32",
        "popup_conv_msg": lambda out_dir: f"Préparation conversion 128x32.\n\nSortie :\n{out_dir}",
        "popup_conv_explore": "Explorer dossier",
        "popup_conv_continue": "Continuer",
        "conv_gif_converted": lambda n: f"\n   🎞️  Conversion GIF -> raw565pack/meta : {n} fichiers",
        "cache_build_header": lambda ts, tf: f"\n--- games_cache.bin ({ts} systèmes, {tf} jeux) ---",
        "cache_build_done": lambda name, ns, ng: f"   {name}  ({ns} systèmes, {ng} jeux)",
        "mode1_dl_phase": "\n⬇️  Téléchargement _defaults depuis GitHub...",
        "mode1_assets_phase": "\n⬇️  Fonds d'image des widgets + pages de l'interface web (firmware 4.04+) vers la SD...",
        "mode1_assets_res": lambda n, s, f: f"   ✅ {n} fichier(s) copié(s), {s} déjà présent(s)" + (f", ⚠️ {f} échec(s) : le DMD les téléchargera lui-même au démarrage (Wi-Fi + carte microSD)" if f else ""),
        "mode1_assets_offline": "   ⚠️  Manifeste GitHub injoignable : le DMD téléchargera lui-même ces fichiers au démarrage (Wi-Fi + carte microSD).",
        "mode1_removed_files": lambda n: f"\n🗑️  {n} fichiers .png/.gif supprimés (remplacés par raw565)",
        "mode1_removed_errors": lambda n: f"⚠️  {n} fichiers .png/.gif n'ont pas pu être supprimés",
        "mode1_conv_errors": lambda n: f"\n⚠️  {n} erreur(s) de conversion (voir détails ci-dessus)",
        "mode2_no_other_step": "ℹ️  (aucune autre étape n'est exécutée)",
        "mode2_copy_hint": "↩  Vous pouvez ensuite copier sd_card/ sur la carte microSD.",
        "copy_files_total": lambda n, dst: f"   📊 {n} fichiers à copier vers {dst}",
        "copy_files_from": lambda n, src: f"   📊 {n} fichiers à copier depuis {src}",
        "copy_sd_unreachable": lambda copied, total: f"   ❌ CARTE SD INACCESSIBLE — copie arrêtée à {copied}/{total} fichiers",
        "copy_file_error": lambda rel, detail: f"   ❌ ERREUR: {rel} — {detail}",
        "copy_progress_line": lambda icon, copied, total, rel, tag: f"   {icon} {copied}/{total} — {rel} ({tag})",
        "copy_file_progress": lambda copied, total, line: f"   📄 Copie {copied}/{total} : {line}",
        "copy_tag_skipped": "ignoré",
        "copy_tag_ok": "OK",
        "copy_interrupted": lambda copied, total: f"   ⚠️  Copie interrompue : {copied}/{total} fichiers copiés",
        "copy_done_with_failed": lambda copied, total, nfailed: f"   ⚠️  Copie terminée : {copied}/{total} fichiers OK, {nfailed} en échec",
        "copy_done_all": lambda copied, total: f"   ✅ Copie terminée : {copied}/{total} fichiers",
        "copy_status_interrupted": "Interrompu",
        "copy_status_done": "Terminé",
        "retry_total": lambda n, dst: f"   📊 {n} fichier(s) en échec à réessayer vers {dst}",
        "retry_sd_unreachable": "   ❌ CARTE SD INACCESSIBLE — retry arrêté",
        "retry_file_ok": lambda i, total, relp: f"   ✅ {i}/{total} — {relp}",
        "retry_done_with_failed": lambda copied, total, nfailed: f"   ⚠️  Retry terminé : {copied}/{total} OK, {nfailed} en échec",
        "retry_done_all": lambda copied, total: f"   ✅ Retry terminé : {copied}/{total} fichiers",
        "m1_no_systems": "   Aucun système avec gamelist.xml trouvé.",
        "m1_systems_detected": lambda n: f"   {n} systèmes détectés.",
        "m1_tag_xml": lambda tag: f"   Tag XML : <{tag}>",
        "m1_profile": lambda desc: f"   Profil : {desc}",
        "m1_analyzing": lambda sys_name: f"   [{sys_name}] Analyse en cours...",
        "m1_xml_error": lambda e: f"      Erreur XML : {e}",
        "m1_xml_error_sys": lambda sys_name, e: f"      Erreur XML [{sys_name}] : {e}",
        "m1_games_summary": lambda games, present, missing: f"      {games} jeux, {present} présentes, {missing} manquantes",
        "m1_no_games": "      Aucun jeu trouvé",
        "m1_more_others": lambda n: f"         ... et {n} autre(s)",
        "m1_result_summary": lambda games, present, missing: f"RESULTAT : {games} jeux scannés, {present} images présentes, {missing} manquantes",
        "cache_file_line": lambda path, ns, ng: f"   💾 {path}  ({ns} systèmes, {ng} jeux)",
        "progress_conv_idle": "aucun PNG ni GIF à convertir",
        "progress_conv_running": "conversion en cours",
        "progress_conv_raw_running": "raw conversion en cours",
    },
    "en": {
        "pillow_installing": "⚙️  Pillow is not installed. Installing automatically...",
        "pillow_ok": "✅ Pillow installed successfully!\n",
        "pillow_fail": "❌ Could not install Pillow.\n   Run manually: pip install Pillow\n   128x32 conversion will be disabled.\n",
        "main_title": "RetroBoxLED Toolkit for Recalbox",
        "dl_title": "🌐  _defaults FOLDER (system images)",
        "dl_missing": "   ℹ️  No _defaults/ folder found in sd_card/systems/.",
        "dl_exists": "   ℹ️  _defaults/ already exists in sd_card/systems/.",
        "dl_ask_download": "Download _defaults/ from GitHub (RetroBoxLED)?",
        "dl_ask_update": "Update _defaults/ from GitHub (RetroBoxLED)?",
        "dl_skip": "   ⏭️  Download skipped.",
        "dl_starting": "⬇️  Downloading files from GitHub...",
        "dl_file_ok": lambda n, i, t: f"   {i:4d}/{t} ✅ {n}",
        "dl_file_err": lambda n, e: f"   ⚠️  {n} — {e}",
        "dl_interrupted": lambda n: f"   ⏹️  Download interrupted: {n} file(s) missing, retried next time",
        "dl_file_skip": lambda n, i, t: f"   {i:4d}/{t} ⏭️  {n} (already present, kept)",
        "dl_done": lambda n: f"✅ {n} files downloaded into _defaults/",
        "dl_lang_title": lambda lang: f"🌐  Downloading translated system images ({lang})",
        "dl_lang_fail": lambda lang: f"⚠️  Failed to download {lang} images — EN visuals remain in place.",
        "dl_lang_done": lambda n, lang: f"✅ {n} {lang} files downloaded (untranslated genres stay EN)",
        "theme_pkg_title": lambda lang: f"🎨  Recalbox theme logos ({lang})",
        "theme_pkg_fail": "⚠️  Theme logo package unavailable — default logos stay in place.",
        "theme_pkg_uptodate": "✅ Theme logos already up to date.",
        "theme_pkg_starting": lambda n, f: f"   ⬇️  {n} theme(s), {f} file(s) to download…",
        "theme_pkg_done": lambda n, t, lang: f"✅ {n} files downloaded for {t} theme(s) ({lang})",
        "dl_fail_api": "❌ GitHub API unreachable. Check your internet connection.",
        "github_rate_limit_msg": lambda reset_time: (
            f"⏳ GitHub API rate limit reached (hourly quota, 60 requests/hour "
            f"unauthenticated). Try again after {reset_time}."
        ),
        "gifpack_title": "📦 Downloading the free GIF pack...",
        "gifpack_fail_api": lambda e: f"❌ GitHub API unreachable ({e}). Check your internet connection.",
        "gifpack_fail_subfolder": lambda sub, e: f"   ⚠️  Subfolder '{sub}' skipped ({e})",
        "gifpack_starting": lambda total, nsub: f"   {total} GIFs found in {nsub} subfolder(s)",
        "gifpack_file_ok": lambda n, i, t: f"   {i:4d}/{t} ✅ {n}",
        "gifpack_file_err": lambda n, e: f"   ⚠️  {n} — {e}",
        "gifpack_done": lambda n: f"✅ {n} GIFs downloaded",
        "gifpack_playlist_ok": "✅ Showcase playlist 'RpiTeaM eLLuiGi.txt' downloaded and set as default",
        "gifpack_playlist_fail": lambda e: f"⚠️  Failed to download showcase playlist ({e}) — falling back to ALL.txt",
        "all_playlist_created": lambda n: f"✅ 'ALL.txt' playlist created ({n} folder(s), every GIF on the card)",
        "all_playlist_skipped_empty": "ℹ️  No GIFs on the card — 'ALL.txt' playlist not created, no default playlist",
        "dl_replacing": "🗑️  Replacing existing _defaults/...",
        "main_prompt": "What do you want to do?",
        "main_opt1": "Gamelist extraction + 128x32 conversion + Build cache  (ALL)",
        "main_opt2": "Gamelist image extraction only",
        "main_opt3": "128x32 conversion only",
        "main_opt4": "Build games_cache.bin only",
        "main_opt7": "Graphical interface (Tkinter)",
        "mode9_title": "MODE 9 — Install Recalbox scripts",
        "mode9_short_title": "Install Recalbox scripts",
        "mode9_desc": "Installs/updates the Recalbox user scripts (WiFi Recovery, Web Config, Reboot, Brightness +10%/-10%, marquee bridge) directly on the Recalbox network share — including the Recalbox widgets (challenge, rewards, health). You can enter SEVERAL Recalbox units, IP addresses separated by commas: the scripts are installed on each one.",
        "mode9_ip_prompt": "Recalbox IP address or network name (several allowed, separated by commas)",
        "mode9_autodetect_ok": lambda host: f"✅ Recalbox auto-detected: {host}",
        "mode9_result_ok": lambda n: f"   ✅ {n}",
        "mode9_result_fail": lambda n, e: f"   ❌ {n} — {e}",
        "mode9_result_removed": lambda n: f"   🗑️ {n} (old version, removed)",
        "mode9_share_unreachable": lambda host: f"❌ Network share not found ({host or 'no target'}) — check that the Recalbox is powered on and reachable.",
        "mode9_guest_blocked": "❌ SMB guest access blocked by Windows security policy (not a network/IP problem) — enable \"insecure guest logons\": PowerShell as Administrator -> Set-SmbClientConfiguration -EnableInsecureGuestLogons $true -Force, then try again.",
        "mode9_smb_fallback_ssh": "⚠️  SMB share unreachable — trying SSH fallback (default Recalbox credentials)...",
        "paramiko_installing": "⚙️  paramiko is not installed (required for the SSH fallback). Installing automatically...",
        "paramiko_ok": "✅ paramiko installed successfully!\n",
        "paramiko_fail": "❌ Could not install paramiko.\n   Run manually: pip install paramiko\n   The SSH fallback will be disabled.\n",
        "ssh_connect_fail": lambda host, e: f"❌ SSH connection failed ({host}) — {e}",
        "mode1_scripts_staged": "\n📥  Staging Recalbox scripts locally (temp folder)...",
        "mode1_scripts_phase": "\n📂  Installing Recalbox scripts...",
        "mode1_scripts_skip": "\n⏭️  Recalbox not confirmed — scripts not installed automatically (manual copy possible from the temp folder, or Mode 9 later).",
        "mode1_scripts_installed_via": lambda m: f"   ℹ️  Installed via {'SMB' if m == 'smb' else 'SSH (fallback)'}.",
        "hiscore_phase": "\n🏆  Copying hi-score files (.hi) to the Recalbox — existing .hi files are never overwritten...",
        "hiscore_fetch_fail": lambda e: f"❌ Could not download the .hi files (GitHub) — {e}",
        "hiscore_unavailable": "❌ Could not copy the .hi files: neither the SMB share nor SSH answered (Recalbox off or unreachable). Run Mode 9 again later.",
        "hiscore_result": lambda c, s, m: f"   ✅ {c} .hi copied, {s} already present (kept as they are) — via {'SMB' if m == 'smb' else 'SSH (fallback)'}.",
        "hiscore_summary": lambda c, s: f".hi: {c} copied, {s} already present",
        "hiscore_mame_core": lambda core: f"   ℹ️  MAME .hi installed for the {core} core (saves/mame/{core}/hiscore).",
        "hiscore_no_mame_core": lambda n: f"   ⚠️  MAME core not found on the Recalbox (recalbox.conf) — {n} MAME .hi not copied. Start a MAME game once, then run Mode 9 again.",
        "main_choice": "Your choice (1-9): ",
        "main_opt_quit": "QUIT",
        "main_warn": "⚠️  Enter a number between 0 and 9.\n",
        "back": "↩  Go back",
        "back_main": "\n  ↩  Back to main menu...",
        "back_roms": "\n  ↩  Back to ROMs folder selection...",
        "yes_no": "(y/n)",
        "yes_vals": ("y", "yes", "o", "oui"),
        "no_vals": ("n", "no", "non"),
        "warn_yn": "⚠️  Type y or n.\n",
        "warn_choice": "⚠️  Type 0, 1 or 2.\n",
        "after_menu": "What do you want to do next?",
        "after_opt1": "Back to main menu",
        "after_opt6": "Copy to microSD card now  (mode 8)",
        "after_opt_files": "Copy generated files to microSD card",
        "press_enter": "Press Enter to close...",
        "press_enter_cont": "Press Enter to continue anyway...",
        "path_local": "  1  →  Local drive  (e.g.: D:\\Recalbox\\roms)",
        "path_network": "  2  →  Network / NAS  (e.g.: \\\\192.168.1.1\\share\\roms)",
        "path_choice": "Your choice (0, 1 or 2): ",
        "path_local_lbl": "Folder path  (0 to go back): ",
        "path_net_lbl": "Network path (0 to go back): ",
        "path_not_found": "❌ Folder not found. Check the path and try again.\n",
        "sd_erase_ask": "Do you want to completely erase it before continuing?",
        "sd_erased": "🗑️  Folder erased and recreated.",
        "sd_erase_err": "❌ Error while erasing. Close any open files in sd_card/ and try again.",
        "sd_kept": "   ℹ️  Content kept, existing files will be overwritten or skipped.",
        "ext_title": "🚀 STEP 1/3 — IMAGE EXTRACTION",
        "ext_roms_where": "\n📍 WHERE ARE YOUR ROMS?",
        "ext_systems": "systems with gamelist.xml detected",
        "ext_games_found": "games found",
        "ext_xml_err": "XML ERROR",
        "ext_already": "already exists",
        "ext_missing_tag": "MISSING",
        "ext_summary_copied": "copied",
        "ext_summary_skip": "already present",
        "ext_summary_miss": "missing",
        "ext_log_header": "=== MISSING IMAGES ===\n",
        "ext_log_source": "Source: ",
        "ext_log_summary": "=== SUMMARY ===\n",
        "ext_log_games": "Games scanned   : ",
        "ext_log_copied": "Images copied   : ",
        "ext_log_skipped": "Already present : ",
        "ext_log_missing": "Missing images  : ",
        "conv_title": "🖼️  STEP 2/3 — 128x32 CONVERSION",
        "conv_png_only": "\n⚠️  INFO: Only PNG files will be converted to 128x32.\n          GIFs are kept as-is.\n",
        "conv_gif_info": "GIF found → converted to raw565pack/meta.",
        "conv_png_count": "PNG to convert to 128x32",
        "conv_summary_done": "PNG converted",
        "conv_summary_err": "errors",
        "conv_summary_gif": "GIF raw565pack/meta",
        "conv_no_pillow": "❌ Pillow is not installed. Install it with: pip install Pillow",
        "conv_src_where": "\n📍 WHERE ARE THE IMAGES TO CONVERT?\n   (systems/ folder containing subfolders per system)",
        "cache_title": "💾 STEP 3/3 — BUILD GAMES CACHE",
        "cache_scan": "[INFO] Scanning: ",
        "cache_found_sys": "systems,",
        "cache_found_games": "games found",
        "cache_no_sys": "⚠️  No systems found. Check the systems/ folder.",
        "cache_size": "KB",
        "cache_sys_where": "\n📍 WHERE IS THE SYSTEMS FOLDER?",
        "cache_sys_detected": "✅ systems/ folder detected: ",
        "cache_sys_use": "Use this folder?",
        "cache_sys_missing": "⚠️  No systems/ folder found in ",
        "mode1_title": "MODE 1 (AUTO) — Recalbox image extraction + 128x32 raw conversion + Cache + copy to SD",
        "mode2_title": "MODE 2 — systems/_defaults download via GitHub only",
        "mode3_title": "MODE 3 — Gamelist Extraction only",
        "mode4_title": "MODE 4 — PNG→raw565 + GIF→raw565pack/meta",
        "mode5_title": "MODE 5 — 128x32 conversion only",
        "mode6_title": "MODE 6 — Build Games Cache only",
        "mode7_title": "MODE 7 — Build systems_cache.dat only",
        "done": "🎉 DONE!",
        "done_sd": "📂 microSD card folder        : ",
        "done_cache": "💾 Cache                 : ",
        "done_log": "📋 Missing images log    : ",
        "done_copy_sd": "Copy the contents of this folder to the root of your microSD card.",
        "done_extracted": "📂 Images extracted to: ",
        "done_log2": "📋 Log: ",
        "done_converted": "📂 Images converted in: ",
        "done_cache2": "💾 Cache generated: ",
        "done_copy_cache": "Copy these files to the root of your microSD card.",
        "done_cache_files": "💾 Generated files:",
        "src_ok": "✅ Folder: ",
        "roms_ok": "✅ ROMs folder: ",
        "sysc_title": "MODE 7 — Build systems_cache.dat",
        "sysc_no_defaults": "⚠️  No _defaults/ folder found in systems/.",
        "sysc_found": lambda n: f"   📂 {n} systems found in _defaults/",
        "sysc_line": lambda t, n: f"   {'✅' if t != '?' else '⚠️ '} {t}  {n}",
        "sysc_unknown": "⚠️  No .gif or .png found for this system.",
        "sysc_done": lambda n, p: f"✅ {n} systems written to {p}",
        "sysc_copy": "Copy systems_cache.dat to the root of your microSD card.",
        "sysc_hint": "   (The ESP32 will use this on next boot instead of rescanning)",
        "flash_title": "MODE 8 — Copy to microSD card",
        "flash_no_sdcard": "⚠️  sd_card/ folder is empty or missing. Run another mode first.",
        "flash_no_win": "⚠️  This mode is only available on Windows.",
        "flash_admin_warn": "⚠️  Administrator rights required. Please relaunch as Administrator.",
        "flash_drives_title": "\n💾  AVAILABLE DRIVES (removable / microSD card) :",
        "flash_no_drives": "⚠️  No removable drive detected. Insert your microSD card and try again.",
        "flash_drive_choice": "Choose destination drive (0 to go back): ",
        "flash_drive_warn": "⚠️  Invalid choice.\n",
        "flash_drive_sel": lambda d, s: f"\n✅ Destination: {d}  ({s})",
        "flash_mode_title": "\n⚙️  COPY MODE",
        "flash_mode_opt1": "Format FAT32 then copy  (WARNING: erases everything on the SD)",
        "flash_mode_opt2": "Copy only — overwrite existing files",
        "flash_mode_opt3": "Copy only — skip existing files (keep what's already there)",
        "flash_mode_choice": "Your choice (0-2): ",
        "flash_mode_warn": "⚠️  Type 0, 1 or 2.\n",
        "flash_fmt_confirm": lambda d: f"⚠️  ALL DATA on {d} will be erased. Are you sure?",
        "flash_fmt_abort": "   ↩  Format cancelled.",
        "flash_fmt_start": lambda d: f"🗑️  Formatting {d} in FAT32...",
        "flash_fmt_ok": "✅ Format complete.",
        "flash_fmt_err": lambda e: f"❌ Format error: {e}",
        "flash_copy_start": lambda s, d: f"\n📋 Copying {s} → {d} (robocopy /MT:32)...",
        "flash_copy_ok": "✅ Copy complete.",
        "flash_copy_err": lambda c, copied, total: f"⚠️ robocopy returned {c} — {copied}/{total} copied (check output above)",
        "main_opt6": "Copy sd_card/ to microSD card  (fast, robocopy)",
        "main_opt5": "Build systems_cache.dat  (ESP32 system index)",
        "pause_hint": "   ⏸️  Press [ESC] to pause",
        "pause_title": "\n⏸️  PAUSED",
        "pause_opt1": "Continue",
        "pause_opt2": "Skip to next step",
        "pause_opt3": "Stop the script",
        "pause_choice": "Your choice (1-3): ",
        "pause_warn": "⚠️  Type 1, 2 or 3.\n",
        "pause_resuming": "▶️  Resuming...",
        "pause_skipping": "⏭️  Skipping to next step...",
        "pause_stopping": "🛑  Stop requested.",
        "sys_sel_title": "🎮  DETECTED SYSTEMS",
        "sys_sel_none": "⚠️  No system with gamelist.xml found in this folder.",
        "sys_sel_prompt": "Which systems to process?",
        "sys_sel_opt_all": "All systems",
        "sys_sel_opt_pick": "Choose specific systems",
        "sys_sel_pick_hint": "Enter numbers separated by commas (e.g. 1,3,5) or 0 to select all:",
        "sys_sel_warn": "⚠️  Invalid selection. Try again.\n",
        "sys_sel_selected": lambda n: f"✅ {n} system(s) selected.",
        "main_opt_advanced": "Advanced menu  (modes 2 to 8)",
        "advanced_title": "ADVANCED MODES",
        "advanced_prompt": "Choose an advanced mode:",
        "advanced_back": "Back to main menu",
        "main_opt2_desc": "Extraction + download _defaults from GitHub (only)",
        "popup_conv_title": "RetroBoxLED — 128x32 Conversion",
        "popup_conv_msg": lambda out_dir: f"Preparing 128x32 conversion.\n\nOutput:\n{out_dir}",
        "popup_conv_explore": "Open folder",
        "popup_conv_continue": "Continue",
        "conv_gif_converted": lambda n: f"\n   🎞️  GIF conversion -> raw565pack/meta: {n} files",
        "cache_build_header": lambda ts, tf: f"\n--- games_cache.bin ({ts} systems, {tf} games) ---",
        "cache_build_done": lambda name, ns, ng: f"   {name}  ({ns} systems, {ng} games)",
        "mode1_dl_phase": "\n⬇️  Downloading _defaults from GitHub...",
        "mode1_assets_phase": "\n⬇️  Widget background images + web interface pages (firmware 4.04+) to the SD...",
        "mode1_assets_res": lambda n, s, f: f"   ✅ {n} file(s) copied, {s} already present" + (f", ⚠️ {f} failed: the DMD will download them itself at boot (Wi-Fi + microSD card)" if f else ""),
        "mode1_assets_offline": "   ⚠️  GitHub manifest unreachable: the DMD will download these files itself at boot (Wi-Fi + microSD card).",
        "mode1_removed_files": lambda n: f"\n🗑️  {n} .png/.gif files removed (replaced by raw565)",
        "mode1_removed_errors": lambda n: f"⚠️  {n} .png/.gif files could not be removed",
        "mode1_conv_errors": lambda n: f"\n⚠️  {n} conversion error(s) (see details above)",
        "mode2_no_other_step": "ℹ️  (no other step is executed)",
        "mode2_copy_hint": "↩  You can then copy sd_card/ to the microSD card.",
        "copy_files_total": lambda n, dst: f"   📊 {n} files to copy to {dst}",
        "copy_files_from": lambda n, src: f"   📊 {n} files to copy from {src}",
        "copy_sd_unreachable": lambda copied, total: f"   ❌ SD CARD UNREACHABLE — copy stopped at {copied}/{total} files",
        "copy_file_error": lambda rel, detail: f"   ❌ ERROR: {rel} — {detail}",
        "copy_progress_line": lambda icon, copied, total, rel, tag: f"   {icon} {copied}/{total} — {rel} ({tag})",
        "copy_file_progress": lambda copied, total, line: f"   📄 Copying {copied}/{total}: {line}",
        "copy_tag_skipped": "skipped",
        "copy_tag_ok": "OK",
        "copy_interrupted": lambda copied, total: f"   ⚠️  Copy interrupted: {copied}/{total} files copied",
        "copy_done_with_failed": lambda copied, total, nfailed: f"   ⚠️  Copy finished: {copied}/{total} files OK, {nfailed} failed",
        "copy_done_all": lambda copied, total: f"   ✅ Copy finished: {copied}/{total} files",
        "copy_status_interrupted": "Interrupted",
        "copy_status_done": "Done",
        "retry_total": lambda n, dst: f"   📊 {n} failed file(s) to retry to {dst}",
        "retry_sd_unreachable": "   ❌ SD CARD UNREACHABLE — retry stopped",
        "retry_file_ok": lambda i, total, relp: f"   ✅ {i}/{total} — {relp}",
        "retry_done_with_failed": lambda copied, total, nfailed: f"   ⚠️  Retry finished: {copied}/{total} OK, {nfailed} failed",
        "retry_done_all": lambda copied, total: f"   ✅ Retry finished: {copied}/{total} files",
        "m1_no_systems": "   No system with gamelist.xml found.",
        "m1_systems_detected": lambda n: f"   {n} systems detected.",
        "m1_tag_xml": lambda tag: f"   XML tag: <{tag}>",
        "m1_profile": lambda desc: f"   Profile: {desc}",
        "m1_analyzing": lambda sys_name: f"   [{sys_name}] Analyzing...",
        "m1_xml_error": lambda e: f"      XML error: {e}",
        "m1_xml_error_sys": lambda sys_name, e: f"      XML error [{sys_name}]: {e}",
        "m1_games_summary": lambda games, present, missing: f"      {games} games, {present} present, {missing} missing",
        "m1_no_games": "      No games found",
        "m1_more_others": lambda n: f"         ... and {n} more",
        "m1_result_summary": lambda games, present, missing: f"RESULT: {games} games scanned, {present} images present, {missing} missing",
        "cache_file_line": lambda path, ns, ng: f"   💾 {path}  ({ns} systems, {ng} games)",
        "progress_conv_idle": "no PNG or GIF to convert",
        "progress_conv_running": "conversion in progress",
        "progress_conv_raw_running": "raw conversion in progress",
    },
    "es": {
        "pillow_installing": "⚙️  Pillow no está instalado. Instalando automáticamente...",
        "pillow_ok": "✅ ¡Pillow instalado correctamente!\n",
        "pillow_fail": "❌ No se pudo instalar Pillow.\n   Ejecútalo manualmente: pip install Pillow\n   La conversión 128x32 estará desactivada.\n",
        "main_title": "RetroBoxLED Toolkit for Recalbox",
        "dl_title": "🌐  CARPETA _defaults (imágenes de sistemas)",
        "dl_missing": "   ℹ️  No se encontró carpeta _defaults/ en sd_card/systems/.",
        "dl_exists": "   ℹ️  La carpeta _defaults/ ya existe en sd_card/systems/.",
        "dl_ask_download": "¿Descargar _defaults/ desde GitHub (RetroBoxLED)?",
        "dl_ask_update": "¿Actualizar _defaults/ desde GitHub (RetroBoxLED)?",
        "dl_skip": "   ⏭️  Descarga omitida.",
        "dl_starting": "⬇️  Descargando archivos desde GitHub...",
        "dl_file_ok": lambda n, i, t: f"   {i:4d}/{t} ✅ {n}",
        "dl_file_err": lambda n, e: f"   ⚠️  {n} — {e}",
        "dl_interrupted": lambda n: f"   ⏹️  Descarga interrumpida: faltan {n} archivo(s), se reintentará la próxima vez",
        "dl_file_skip": lambda n, i, t: f"   {i:4d}/{t} ⏭️  {n} (ya presente, conservado)",
        "dl_done": lambda n: f"✅ {n} archivos descargados en _defaults/",
        "dl_lang_title": lambda lang: f"🌐  Descargando imágenes de sistemas traducidas ({lang})",
        "dl_lang_fail": lambda lang: f"⚠️  Error al descargar las imágenes {lang} — se mantienen los visuales EN.",
        "dl_lang_done": lambda n, lang: f"✅ {n} archivos {lang} descargados (los géneros sin traducir quedan en EN)",
        "theme_pkg_title": lambda lang: f"🎨  Logos de los temas de Recalbox ({lang})",
        "theme_pkg_fail": "⚠️  Paquete de logos de temas no disponible — se mantienen los logos por defecto.",
        "theme_pkg_uptodate": "✅ Logos de temas ya actualizados.",
        "theme_pkg_starting": lambda n, f: f"   ⬇️  {n} tema(s), {f} archivo(s) por descargar…",
        "theme_pkg_done": lambda n, t, lang: f"✅ {n} archivos descargados para {t} tema(s) ({lang})",
        "dl_fail_api": "❌ API de GitHub inaccesible. Verifica tu conexión a internet.",
        "github_rate_limit_msg": lambda reset_time: (
            f"⏳ Límite de solicitudes de GitHub alcanzado (cuota horaria de la "
            f"API, 60 solicitudes/hora sin conexión). Vuelve a intentarlo "
            f"después de las {reset_time}."
        ),
        "gifpack_title": "📦 Descargando el pack gratuito de GIFs...",
        "gifpack_fail_api": lambda e: f"❌ API de GitHub inaccesible ({e}). Verifica tu conexión a internet.",
        "gifpack_fail_subfolder": lambda sub, e: f"   ⚠️  Subcarpeta '{sub}' omitida ({e})",
        "gifpack_starting": lambda total, nsub: f"   {total} GIFs encontrados en {nsub} subcarpeta(s)",
        "gifpack_file_ok": lambda n, i, t: f"   {i:4d}/{t} ✅ {n}",
        "gifpack_file_err": lambda n, e: f"   ⚠️  {n} — {e}",
        "gifpack_done": lambda n: f"✅ {n} GIFs descargados",
        "gifpack_playlist_ok": "✅ Playlist de muestra 'RpiTeaM eLLuiGi.txt' descargada y seleccionada por defecto",
        "gifpack_playlist_fail": lambda e: f"⚠️  Fallo al descargar la playlist de muestra ({e}) — se usará ALL.txt",
        "all_playlist_created": lambda n: f"✅ Playlist 'ALL.txt' creada ({n} carpeta(s), todos los GIFs de la tarjeta)",
        "all_playlist_skipped_empty": "ℹ️  No hay GIFs en la tarjeta — playlist 'ALL.txt' no creada, sin playlist por defecto",
        "dl_replacing": "🗑️  Reemplazando _defaults/ existente...",
        "main_prompt": "¿Qué desea hacer?",
        "main_opt1": "Extracción gamelist + Conversión 128x32 + Build cache  (TODO)",
        "main_opt2": "Solo extraer imágenes de los gamelists",
        "main_opt3": "Solo convertir imágenes a 128x32",
        "main_opt4": "Solo construir games_cache.bin",
        "main_opt7": "Interfaz gráfica (Tkinter)",
        "mode9_title": "MODO 9 — Instalar scripts de Recalbox",
        "mode9_short_title": "Instalar scripts de Recalbox",
        "mode9_desc": "Instala/actualiza los scripts de usuario de Recalbox (WiFi Recovery, Config Web, Reboot, Brillo +10%/-10%, puente marquee) directamente en el recurso compartido de red de la Recalbox — incluidos los widgets Recalbox (desafío, recompensas, salud). Puedes indicar VARIAS Recalbox, direcciones IP separadas por comas: los scripts se instalan en cada una.",
        "mode9_ip_prompt": "Dirección IP o nombre de red de la Recalbox",
        "mode9_autodetect_ok": lambda host: f"✅ Recalbox detectada automáticamente: {host}",
        "mode9_result_ok": lambda n: f"   ✅ {n}",
        "mode9_result_fail": lambda n, e: f"   ❌ {n} — {e}",
        "mode9_result_removed": lambda n: f"   🗑️ {n} (versión antigua, eliminada)",
        "mode9_share_unreachable": lambda host: f"❌ Recurso compartido no encontrado ({host or 'sin destino'}) — comprueba que la Recalbox esté encendida y accesible.",
        "mode9_guest_blocked": "❌ Acceso invitado SMB bloqueado por la política de seguridad de Windows (no es un problema de red/IP) — activa \"inicios de sesión de invitado no seguros\": PowerShell como Administrador -> Set-SmbClientConfiguration -EnableInsecureGuestLogons $true -Force, luego vuelve a intentarlo.",
        "mode9_smb_fallback_ssh": "⚠️  Recurso compartido SMB inalcanzable — probando repliegue por SSH (credenciales por defecto de Recalbox)...",
        "paramiko_installing": "⚙️  paramiko no está instalado (necesario para el repliegue SSH). Instalando automáticamente...",
        "paramiko_ok": "✅ ¡paramiko instalado correctamente!\n",
        "paramiko_fail": "❌ No se pudo instalar paramiko.\n   Ejecútalo manualmente: pip install paramiko\n   El repliegue SSH estará desactivado.\n",
        "ssh_connect_fail": lambda host, e: f"❌ Conexión SSH fallida ({host}) — {e}",
        "mode1_scripts_staged": "\n📥  Preparando localmente los scripts de Recalbox (carpeta temporal)...",
        "mode1_scripts_phase": "\n📂  Instalando scripts de Recalbox...",
        "mode1_scripts_skip": "\n⏭️  Recalbox no confirmada — scripts no instalados automáticamente (copia manual posible desde la carpeta temporal, o Modo 9 más tarde).",
        "mode1_scripts_installed_via": lambda m: f"   ℹ️  Instalados vía {'SMB' if m == 'smb' else 'SSH (repliegue)'}.",
        "hiscore_phase": "\n🏆  Copiando los archivos de récords (.hi) a la Recalbox — los .hi ya presentes nunca se sobrescriben...",
        "hiscore_fetch_fail": lambda e: f"❌ No se pudieron descargar los .hi (GitHub) — {e}",
        "hiscore_unavailable": "❌ No se pudieron copiar los .hi: ni el recurso SMB ni SSH respondieron (Recalbox apagada o inaccesible). Vuelve a ejecutar el Modo 9 más tarde.",
        "hiscore_result": lambda c, s, m: f"   ✅ {c} .hi copiados, {s} ya presentes (conservados tal cual) — vía {'SMB' if m == 'smb' else 'SSH (repliegue)'}.",
        "hiscore_summary": lambda c, s: f".hi: {c} copiados, {s} ya presentes",
        "hiscore_mame_core": lambda core: f"   ℹ️  .hi de MAME instalados para el núcleo {core} (saves/mame/{core}/hiscore).",
        "hiscore_no_mame_core": lambda n: f"   ⚠️  Núcleo MAME no encontrado en la Recalbox (recalbox.conf) — {n} .hi de MAME no copiados. Inicia un juego MAME una vez y vuelve a ejecutar el Modo 9.",
        "main_choice": "Su eleccion (1-9): ",
        "main_opt_quit": "SALIR",
        "main_warn": "⚠️  Escribe un número entre 0 y 9.\n",
        "back": "↩  Volver atrás",
        "back_main": "\n  ↩  Volver al menú principal...",
        "back_roms": "\n  ↩  Volver a la selección de carpeta ROMs...",
        "yes_no": "(s/n)",
        "yes_vals": ("s", "si", "sí", "y", "yes", "o", "oui"),
        "no_vals": ("n", "no", "non"),
        "warn_yn": "⚠️  Escribe s o n.\n",
        "warn_choice": "⚠️  Escribe 0, 1 o 2.\n",
        "after_menu": "¿Qué desea hacer a continuación?",
        "after_opt1": "Volver al menú principal",
        "after_opt6": "Copiar a la tarjeta microSD ahora  (modo 8)",
        "after_opt_files": "Copiar los archivos generados a la tarjeta microSD",
        "press_enter": "Pulsa Intro para cerrar...",
        "press_enter_cont": "Pulsa Intro para continuar de todas formas...",
        "path_local": "  1  →  Disco local  (ej: D:\\Recalbox\\roms)",
        "path_network": "  2  →  Red / NAS    (ej: \\\\192.168.1.1\\share\\roms)",
        "path_choice": "Su elección (0, 1 o 2): ",
        "path_local_lbl": "Ruta de la carpeta  (0 para volver): ",
        "path_net_lbl": "Ruta de red         (0 para volver): ",
        "path_not_found": "❌ Carpeta no encontrada. Verifica la ruta e inténtalo de nuevo.\n",
        "sd_erase_ask": "¿Desea borrarla completamente antes de continuar?",
        "sd_erased": "🗑️  Carpeta borrada y recreada.",
        "sd_erase_err": "❌ Error al borrar. Cierra los archivos abiertos en sd_card/ e inténtalo de nuevo.",
        "sd_kept": "   ℹ️  Contenido conservado, los archivos existentes serán sobreescritos o ignorados.",
        "ext_title": "🚀 PASO 1/3 — EXTRACCIÓN DE IMÁGENES",
        "ext_roms_where": "\n📍 ¿DÓNDE ESTÁN SUS ROMS?",
        "ext_systems": "sistemas con gamelist.xml detectados",
        "ext_games_found": "juegos encontrados",
        "ext_xml_err": "ERROR XML",
        "ext_already": "ya existe",
        "ext_missing_tag": "FALTA",
        "ext_summary_copied": "copiadas",
        "ext_summary_skip": "ya presentes",
        "ext_summary_miss": "faltantes",
        "ext_log_header": "=== IMÁGENES FALTANTES ===\n",
        "ext_log_source": "Fuente: ",
        "ext_log_summary": "=== RESUMEN ===\n",
        "ext_log_games": "Juegos analizados : ",
        "ext_log_copied": "Imágenes copiadas : ",
        "ext_log_skipped": "Ya presentes      : ",
        "ext_log_missing": "Imágenes faltantes: ",
        "conv_title": "🖼️  PASO 2/3 — CONVERSIÓN 128x32",
        "conv_png_only": "\n⚠️  INFO: Solo los archivos PNG serán convertidos a 128x32.\n          Los GIF se conservan tal cual.\n",
        "conv_gif_info": "GIF encontrados → convertidos a raw565pack/meta.",
        "conv_png_count": "PNG a convertir a 128x32",
        "conv_summary_done": "PNG convertidos",
        "conv_summary_err": "errores",
        "conv_summary_gif": "GIF raw565pack/meta",
        "conv_no_pillow": "❌ Pillow no está instalado. Instálalo con: pip install Pillow",
        "conv_src_where": "\n📍 ¿DÓNDE ESTÁN LAS IMÁGENES A CONVERTIR?\n   (carpeta systems/ con subcarpetas por sistema)",
        "cache_title": "💾 PASO 3/3 — BUILD GAMES CACHE",
        "cache_scan": "[INFO] Analizando: ",
        "cache_found_sys": "sistemas,",
        "cache_found_games": "juegos encontrados",
        "cache_no_sys": "⚠️  No se encontraron sistemas. Verifica la carpeta systems/.",
        "cache_size": "KB",
        "cache_sys_where": "\n📍 ¿DÓNDE ESTÁ LA CARPETA SYSTEMS?",
        "cache_sys_detected": "✅ Carpeta systems/ detectada: ",
        "cache_sys_use": "¿Usar esta carpeta?",
        "cache_sys_missing": "⚠️  No se encontró carpeta systems/ en ",
        "mode1_title": "MODO 1 (AUTO) — Extracción de imágenes desde Recalbox + Conversión raw 128x32 + Cache + copia a la SD",
        "mode2_title": "MODO 2 — descarga systems/_defaults via GitHub (solo)",
        "mode3_title": "MODO 3 — Solo Extracción Gamelist",
        "mode4_title": "MODO 4 — PNG→raw565 + GIF→raw565pack/meta",
        "mode5_title": "MODO 5 — Solo Conversión 128x32",
        "mode6_title": "MODO 6 — Solo Build Games Cache",
        "mode7_title": "MODO 7 — Solo Build systems_cache.dat",
        "done": "🎉 ¡TERMINADO!",
        "done_sd": "📂 Carpeta microSD card       : ",
        "done_cache": "💾 Cache                 : ",
        "done_log": "📋 Log imágenes faltantes: ",
        "done_copy_sd": "Copia el contenido de esta carpeta en la raíz de tu tarjeta microSD.",
        "done_extracted": "📂 Imágenes extraídas en: ",
        "done_log2": "📋 Log: ",
        "done_converted": "📂 Imágenes convertidas en: ",
        "done_cache2": "💾 Cache generado: ",
        "done_copy_cache": "Copia estos archivos en la raíz de tu tarjeta microSD.",
        "done_cache_files": "💾 Archivos generados:",
        "src_ok": "✅ Carpeta: ",
        "roms_ok": "✅ Carpeta ROMs: ",
        "sysc_title": "MODO 7 — Generar systems_cache.dat",
        "sysc_no_defaults": "⚠️  No se encontró carpeta _defaults/ en systems/.",
        "sysc_found": lambda n: f"   📂 {n} sistemas encontrados en _defaults/",
        "sysc_line": lambda t, n: f"   {'✅' if t != '?' else '⚠️ '} {t}  {n}",
        "sysc_unknown": "⚠️  No se encontró .gif ni .png para este sistema.",
        "sysc_done": lambda n, p: f"✅ {n} sistemas escritos en {p}",
        "sysc_copy": "Copia systems_cache.dat en la raíz de tu tarjeta microSD.",
        "sysc_hint": "   (El ESP32 lo usará en el próximo arranque sin rescanear)",
        "flash_title": "MODO 8 — Copiar a la tarjeta microSD",
        "flash_no_sdcard": "⚠️  La carpeta sd_card/ está vacía o no existe. Ejecuta otro modo primero.",
        "flash_no_win": "⚠️  Este modo solo está disponible en Windows.",
        "flash_admin_warn": "⚠️  Se requieren derechos de administrador. Relanza el script como Administrador.",
        "flash_drives_title": "\n💾  UNIDADES DISPONIBLES (extraíbles / tarjeta microSD) :",
        "flash_no_drives": "⚠️  No se detectó ninguna unidad extraíble. Inserta tu tarjeta microSD e inténtalo de nuevo.",
        "flash_drive_choice": "Elige la unidad de destino (0 para volver): ",
        "flash_drive_warn": "⚠️  Elección inválida.\n",
        "flash_drive_sel": lambda d, s: f"\n✅ Destino: {d}  ({s})",
        "flash_mode_title": "\n⚙️  MODO DE COPIA",
        "flash_mode_opt1": "Formatear en FAT32 y copiar  (ATENCIÓN: borra todo en la SD)",
        "flash_mode_opt2": "Solo copiar — sobreescribir archivos existentes",
        "flash_mode_opt3": "Solo copiar — ignorar archivos existentes (conservar lo que ya está)",
        "flash_mode_choice": "Su elección (0-2): ",
        "flash_mode_warn": "⚠️  Escribe 0, 1 o 2.\n",
        "flash_fmt_confirm": lambda d: f"⚠️  TODOS LOS DATOS en {d} serán borrados. ¿Estás seguro?",
        "flash_fmt_abort": "   ↩  Formateo cancelado.",
        "flash_fmt_start": lambda d: f"🗑️  Formateando {d} en FAT32...",
        "flash_fmt_ok": "✅ Formateo completado.",
        "flash_fmt_err": lambda e: f"❌ Error de formateo: {e}",
        "flash_copy_start": lambda s, d: f"\n📋 Copiando {s} → {d} (robocopy /MT:32)...",
        "flash_copy_ok": "✅ Copia completada.",
        "flash_copy_err": lambda c, copied, total: f"⚠️ robocopy devolvió {c} — {copied}/{total} copiados (revisa la salida arriba)",
        "main_opt6": "Copiar sd_card/ a la tarjeta microSD  (rápido, robocopy)",
        "main_opt5": "Generar systems_cache.dat  (índice de sistemas ESP32)",
        "pause_hint": "   ⏸️  Pulsa [ESC] para pausar",
        "pause_title": "\n⏸️  PAUSADO",
        "pause_opt1": "Continuar",
        "pause_opt2": "Saltar al siguiente paso",
        "pause_opt3": "Detener el script",
        "pause_choice": "Su elección (1-3): ",
        "pause_warn": "⚠️  Escribe 1, 2 o 3.\n",
        "pause_resuming": "▶️  Reanudando...",
        "pause_skipping": "⏭️  Saltando al siguiente paso...",
        "pause_stopping": "🛑  Parada solicitada.",
        "sys_sel_title": "🎮  SISTEMAS DETECTADOS",
        "sys_sel_none": "⚠️  No se encontró ningún sistema con gamelist.xml en esta carpeta.",
        "sys_sel_prompt": "¿Qué sistemas procesar?",
        "sys_sel_opt_all": "Todos los sistemas",
        "sys_sel_opt_pick": "Elegir sistemas específicos",
        "sys_sel_pick_hint": "Introduce los números separados por comas (ej: 1,3,5) o 0 para todos:",
        "sys_sel_warn": "⚠️  Selección inválida. Inténtalo de nuevo.\n",
        "sys_sel_selected": lambda n: f"✅ {n} sistema(s) seleccionado(s).",
        "main_opt_advanced": "Menú avanzado  (modos 2 a 8)",
        "advanced_title": "MODOS AVANZADOS",
        "advanced_prompt": "Elija un modo avanzado:",
        "advanced_back": "Volver al menú principal",
        "main_opt2_desc": "Extracción + descarga _defaults desde GitHub (solo)",
        "popup_conv_title": "RetroBoxLED — Conversión 128x32",
        "popup_conv_msg": lambda out_dir: f"Preparando conversión 128x32.\n\nSalida:\n{out_dir}",
        "popup_conv_explore": "Abrir carpeta",
        "popup_conv_continue": "Continuar",
        "conv_gif_converted": lambda n: f"\n   🎞️  Conversión GIF -> raw565pack/meta: {n} archivos",
        "cache_build_header": lambda ts, tf: f"\n--- games_cache.bin ({ts} sistemas, {tf} juegos) ---",
        "cache_build_done": lambda name, ns, ng: f"   {name}  ({ns} sistemas, {ng} juegos)",
        "mode1_dl_phase": "\n⬇️  Descargando _defaults desde GitHub...",
        "mode1_assets_phase": "\n⬇️  Imágenes de fondo de los widgets + páginas de la interfaz web (firmware 4.04+) a la SD...",
        "mode1_assets_res": lambda n, s, f: f"   ✅ {n} archivo(s) copiado(s), {s} ya presente(s)" + (f", ⚠️ {f} fallo(s): el DMD los descargará él mismo al arrancar (Wi-Fi + tarjeta microSD)" if f else ""),
        "mode1_assets_offline": "   ⚠️  Manifiesto de GitHub inaccesible: el DMD descargará él mismo estos archivos al arrancar (Wi-Fi + tarjeta microSD).",
        "mode1_removed_files": lambda n: f"\n🗑️  {n} archivos .png/.gif eliminados (reemplazados por raw565)",
        "mode1_removed_errors": lambda n: f"⚠️  {n} archivos .png/.gif no se pudieron eliminar",
        "mode1_conv_errors": lambda n: f"\n⚠️  {n} error(es) de conversión (ver detalles arriba)",
        "mode2_no_other_step": "ℹ️  (no se ejecuta ningún otro paso)",
        "mode2_copy_hint": "↩  A continuación puedes copiar sd_card/ en la tarjeta microSD.",
        "copy_files_total": lambda n, dst: f"   📊 {n} archivos a copiar en {dst}",
        "copy_files_from": lambda n, src: f"   📊 {n} archivos a copiar desde {src}",
        "copy_sd_unreachable": lambda copied, total: f"   ❌ TARJETA SD INACCESIBLE — copia detenida en {copied}/{total} archivos",
        "copy_file_error": lambda rel, detail: f"   ❌ ERROR: {rel} — {detail}",
        "copy_progress_line": lambda icon, copied, total, rel, tag: f"   {icon} {copied}/{total} — {rel} ({tag})",
        "copy_file_progress": lambda copied, total, line: f"   📄 Copiando {copied}/{total}: {line}",
        "copy_tag_skipped": "omitido",
        "copy_tag_ok": "OK",
        "copy_interrupted": lambda copied, total: f"   ⚠️  Copia interrumpida: {copied}/{total} archivos copiados",
        "copy_done_with_failed": lambda copied, total, nfailed: f"   ⚠️  Copia terminada: {copied}/{total} archivos OK, {nfailed} con error",
        "copy_done_all": lambda copied, total: f"   ✅ Copia terminada: {copied}/{total} archivos",
        "copy_status_interrupted": "Interrumpido",
        "copy_status_done": "Terminado",
        "retry_total": lambda n, dst: f"   📊 {n} archivo(s) con error para reintentar en {dst}",
        "retry_sd_unreachable": "   ❌ TARJETA SD INACCESIBLE — reintento detenido",
        "retry_file_ok": lambda i, total, relp: f"   ✅ {i}/{total} — {relp}",
        "retry_done_with_failed": lambda copied, total, nfailed: f"   ⚠️  Reintento terminado: {copied}/{total} OK, {nfailed} con error",
        "retry_done_all": lambda copied, total: f"   ✅ Reintento terminado: {copied}/{total} archivos",
        "m1_no_systems": "   No se encontró ningún sistema con gamelist.xml.",
        "m1_systems_detected": lambda n: f"   {n} sistemas detectados.",
        "m1_tag_xml": lambda tag: f"   Etiqueta XML: <{tag}>",
        "m1_profile": lambda desc: f"   Perfil: {desc}",
        "m1_analyzing": lambda sys_name: f"   [{sys_name}] Analizando...",
        "m1_xml_error": lambda e: f"      Error XML: {e}",
        "m1_xml_error_sys": lambda sys_name, e: f"      Error XML [{sys_name}]: {e}",
        "m1_games_summary": lambda games, present, missing: f"      {games} juegos, {present} presentes, {missing} faltantes",
        "m1_no_games": "      No se encontraron juegos",
        "m1_more_others": lambda n: f"         ... y {n} más",
        "m1_result_summary": lambda games, present, missing: f"RESULTADO: {games} juegos escaneados, {present} imágenes presentes, {missing} faltantes",
        "cache_file_line": lambda path, ns, ng: f"   💾 {path}  ({ns} sistemas, {ng} juegos)",
        "progress_conv_idle": "no hay PNG ni GIF para convertir",
        "progress_conv_running": "conversión en curso",
        "progress_conv_raw_running": "conversión raw en curso",
    },
}

# Global translation dict (set in main after language selection)
T = TRANSLATIONS["fr"]
# Code langue courant ("fr"/"en"/"es"), tenu a jour partout ou T est
# reassigne (select_language() ci-dessous, RecalBoxDMD_GUI.py::
# _set_toolkit_language()) -- transmis au DMD via write_dmd_language()
# (meme langue pour l'outil et l'appareil, cf demande utilisateur).
CURRENT_LANG = "fr"


def tr(key):
    return T[key]


# ─────────────────────────────────────────────────────────────────────────────
#  INSTALLATION AUTOMATIQUE DES DÉPENDANCES
# ─────────────────────────────────────────────────────────────────────────────

PIL_AVAILABLE = False


def ensure_dependencies():
    global PIL_AVAILABLE
    try:
        from PIL import Image

        PIL_AVAILABLE = True
        return
    except ImportError:
        print(tr("pillow_installing"))
        import subprocess

        try:
            subprocess.check_call(
                [sys.executable, "-m", "pip", "install", "Pillow"],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                creationflags=(subprocess.CREATE_NO_WINDOW if sys.platform == "win32" else 0),
            )
            print(tr("pillow_ok"))
            PIL_AVAILABLE = True
        except subprocess.CalledProcessError:
            print(tr("pillow_fail"))
            PIL_AVAILABLE = False


def _ensure_paramiko() -> bool:
    """
    Installe paramiko (pip) si absent -- meme mecanisme que
    ensure_dependencies()/Pillow, mais installe seulement a la demande
    (repli SSH declenche uniquement si le partage SMB est injoignable,
    pas systematiquement au demarrage) : la plupart des utilisateurs n'en
    ont jamais besoin. Retourne True si paramiko est disponible (deja
    installe ou installation reussie).
    """
    try:
        import paramiko  # noqa: F401

        return True
    except ImportError:
        print(tr("paramiko_installing"))
        import subprocess

        try:
            subprocess.check_call(
                [sys.executable, "-m", "pip", "install", "paramiko"],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                creationflags=(subprocess.CREATE_NO_WINDOW if sys.platform == "win32" else 0),
            )
            print(tr("paramiko_ok"))
            return True
        except subprocess.CalledProcessError:
            print(tr("paramiko_fail"))
            return False


# ─────────────────────────────────────────────────────────────────────────────
#  CONSTANTES
# ─────────────────────────────────────────────────────────────────────────────

TARGET_W = 128
TARGET_H = 32
EXTENSIONS_CACHE = {".gif": 0x67, ".png": 0x70, ".raw565": 0x70, ".raw565pack": 0x67}
LETTERS = "#ABCDEFGHIJKLMNOPQRSTUVWXYZ"
NB_LETTERS = len(LETTERS)

# ─────────────────────────────────────────────────────────────────────────────
#  UTILITAIRES COMMUNS
# ─────────────────────────────────────────────────────────────────────────────


def sep(char="═", width=70):
    print(char * width)


def title(text):
    sep()
    print(f"  {text}")
    sep()


def ask_yes_no(question):
    yn = tr("yes_no")
    yes = tr("yes_vals")
    no = tr("no_vals")
    while True:
        r = input(f"{question} {yn} : ").strip().lower()
        if r in yes:
            return True
        if r in no:
            return False
        print(tr("warn_yn"))


def ask_path(must_exist=True):
    """Demande un chemin local ou réseau. Retourne Path ou None (retour arrière)."""
    while True:
        print()
        print(tr("path_local"))
        print(tr("path_network"))
        print(f"  0  →  {tr('back')}")
        print()
        choix = input(tr("path_choice")).strip()
        if choix == "0":
            return None
        if choix not in ("1", "2"):
            print(tr("warn_choice"))
            continue
        lbl = tr("path_local_lbl") if choix == "1" else tr("path_net_lbl")
        chemin = input(lbl).strip().strip('"')
        if chemin == "0":
            continue
        p = Path(chemin)
        if not must_exist or (p.exists() and p.is_dir()):
            return p
        print(tr("path_not_found"))


def sanitize_filename(name: str) -> str:
    for ch in r'\/:*?"<>|':
        name = name.replace(ch, "_")
    name = name.replace(" ", "")
    return name.strip()


# --------------------------------------------------
# Calcul d'index bigramme pour le cache (compatible ESP32, NB_IDX=703)
# --------------------------------------------------
def _calc_bigram_idx(name: str) -> int:
    """Calcule l'index bigramme (0-702) a partir du nom du jeu.

    Doit reproduire EXACTEMENT bigramIndex() (RecalBox_DMD.ino) -- c'est le
    firmware qui relit games_cache.bin au runtime, cette fonction ne fait
    que le construire. Un desaccord entre les deux formules rend le cache
    inutilisable (voir changelog v30 : 100% de desaccord avant ce fix,
    seul le cas particulier "1er caractere non-alphabetique -> 0" etait
    identique des deux cotes, par coincidence).
    """
    if not name:
        return 0
    c1 = name[0].upper()
    if not ("A" <= c1 <= "Z"):
        return 0
    i1 = ord(c1) - ord("A")
    base = 1 + i1 * 27
    if len(name) < 2:
        return base
    c2 = name[1].upper()
    if not ("A" <= c2 <= "Z"):
        return base
    return base + (ord(c2) - ord("A")) + 1


# --------------------------------------------------
# Sous-dossiers alphabétiques A..Z et #
# Convertit un chemin de destination pour écrire dans
# un sous-dossier A..Z ou # basé sur la première lettre
# du nom de fichier (sans extension).
#
# Exemples:
#   dst="/systems/nes/zelda.raw565"  -> "/systems/nes/Z/zelda.raw565"
#   dst="/systems/nes/123.raw565"    -> "/systems/nes/#/123.raw565"
#   dst avec _defaults/              -> inchangé
# --------------------------------------------------
def _bucket_letter_for_stem(stem: str) -> str:
    """
    Regle du bucket alphabetique (1ere lettre du nom de fichier SANS
    extension, majuscule, '#' si non-alpha ou nom vide) -- factorisee ici
    (chantier "bucket") car dupliquee auparavant dans _alpha_subdir()/
    _alpha_subdir_if_needed() (meme calcul, deux endroits). Reutilisee
    aussi par le comptage par bucket de build_systems_cache() (flag L par
    sous-dossier). Meme regle que bucketLetterForFilename() cote firmware.
    """
    first = stem[0].upper() if stem else "?"
    return first if first.isalpha() else "#"


def _alpha_subdir(dst: Path) -> Path:
    subdir = _bucket_letter_for_stem(dst.stem)
    new_dir = dst.parent / subdir
    new_dir.mkdir(parents=True, exist_ok=True)
    return new_dir / dst.name


# --------------------------------------------------
# Applique _alpha_subdir à un chemin de destination
# si ce n'est pas un chemin _defaults/
#
# Idempotent : si dst est déjà dans son bon sous-dossier alphabétique
# (ex: raw565 écrit à côté d'un PNG source déjà bucketisé par
# extract_system), on ne réimbrique pas un 2e niveau A..Z/#.
# --------------------------------------------------
def _alpha_subdir_if_needed(dst: Path) -> Path:
    if "_defaults" in dst.parts:
        return dst
    expected_subdir = _bucket_letter_for_stem(dst.stem)
    if dst.parent.name == expected_subdir:
        return dst
    return _alpha_subdir(dst)


# ─────────────────────────────────────────────────────────────────────────────
#  SD CARD
# ─────────────────────────────────────────────────────────────────────────────


def get_sd_card_dir(script_dir: Path) -> Path:
    """
    Emplacement GUI/Tk : dossier temporaire dans %LOCALAPPDATA%/Temp.
    On utilise un sous-dossier pour éviter de polluer le temp global.
    """
    local_appdata = os.environ.get("LOCALAPPDATA")
    if local_appdata:
        base = Path(local_appdata) / "Temp"
    else:
        # fallback (devrait être rare sur Windows)
        base = Path(tempfile.gettempdir())  # type: ignore[name-defined]

    return base / "RecalBoxDMD"


def prepare_sd_card(sd_dir: Path, interactive: bool = True):
    if sd_dir.exists():
        items = list(sd_dir.iterdir())
        if items:
            print(f"\n⚠️  '{sd_dir}' ({len(items)} items)")
            if not interactive:
                # GUI: pas de question clavier. On garde le contenu.
                print(tr("sd_kept"))
                return
            if ask_yes_no(tr("sd_erase_ask")):
                try:
                    shutil.rmtree(sd_dir)
                    sd_dir.mkdir(parents=True)
                    print(tr("sd_erased"))
                except Exception as e:
                    print(f"{tr('sd_erase_err')}\n   {e}")
                    input(tr("press_enter_cont"))
                    sd_dir.mkdir(parents=True, exist_ok=True)
            else:
                print(tr("sd_kept"))
    else:
        sd_dir.mkdir(parents=True, exist_ok=True)


def write_dmd_language(sd_dir: Path, lang: str) -> None:
    """
    Ecrit/patch la cle "language=" dans sd_dir/config.ini -- lecture-
    modification-ecriture (meme logique que writeConfigFlag() cote firmware
    RecalBox_DMD.ino) : cree le fichier s'il n'existe pas encore, sinon ne
    touche QUE la ligne "language=", tout le reste (wifi_*, playlist,
    recalbox_ip, etc. si deja presents) est preserve tel quel.
    Objectif : que le DMD demarre dans la langue de l'utilisateur des le
    premier boot (page AP + bannieres ecran), sans ressaisie manuelle.
    """
    if lang not in ("fr", "en", "es"):
        return
    cfg_path = sd_dir / "config.ini"
    lines: list[str] = []
    found = False
    if cfg_path.exists():
        lines = cfg_path.read_text(encoding="utf-8").splitlines()
        for i, line in enumerate(lines):
            if line.startswith("language="):
                lines[i] = f"language={lang}"
                found = True
                break
    if not found:
        lines.append(f"language={lang}")
    cfg_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


# Profils de dalle (firmware >= 4.46) : cle -> (panel_scan, panel_driver, panel_line_decoder, panel_clkphase, panel_i2s_mhz).
# L'ordre est celui de la liste proposee a l'utilisateur ; « std » = dalle 64x32 1/16 standard (comportement d'origine du firmware).
# Les libelles (FR/EN/ES) sont dans la GUI (cles panel_prof_<cle>). Les valeurs sont celles que le firmware reconnait (POST /panel).
PANEL_MIN_FW_NUM = 446
PANEL_PROFILES = {
    "std":          ("1_16",    "shiftreg", "138", "0", "10"),
    "clk1":         ("1_16",    "shiftreg", "138", "1", "10"),
    "scan8":        ("1_8",     "shiftreg", "138", "0", "10"),
    "scan8alt":     ("1_8_alt", "shiftreg", "138", "0", "10"),
    "dec595":       ("1_16",    "shiftreg", "595", "0", "10"),
    "dec595dp":     ("1_16",    "dp3246",   "595", "0", "10"),
    "scan8dec595":  ("1_8",     "shiftreg", "595", "0", "10"),
    "fm6126a":      ("1_16",    "fm6126a",  "138", "0", "10"),
}
_PANEL_INI_KEYS = ("panel_scan", "panel_driver", "panel_line_decoder", "panel_clkphase", "panel_i2s_mhz")


def write_dmd_panel_profile(sd_dir: Path, key: str) -> bool:
    """
    Ecrit/patch les 5 cles panel_* dans sd_dir/config.ini (lecture-modification-ecriture, meme logique que write_dmd_language()).
    Le firmware >= 4.46 les adopte au demarrage (NVS) et redemarre une fois si elles different du profil en cours ; un firmware plus
    ancien les ignore. Retourne False (rien d'ecrit) si la cle de profil est inconnue.
    """
    prof = PANEL_PROFILES.get(key)
    if not prof:
        return False
    cfg_path = sd_dir / "config.ini"
    lines: list[str] = []
    if cfg_path.exists():
        lines = cfg_path.read_text(encoding="utf-8").splitlines()
    for k, v in zip(_PANEL_INI_KEYS, prof):
        for i, line in enumerate(lines):
            if line.startswith(k + "="):
                lines[i] = f"{k}={v}"
                break
        else:
            lines.append(f"{k}={v}")
    cfg_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return True


def dmd_panel_get(ip: str):
    """Profil de dalle en cours (GET /panel : « scan=1_16 driver=shiftreg ... »), ou None si le DMD ne repond pas / firmware < 4.46."""
    try:
        txt = _dmd_http(ip, "/panel", "GET", 8.0).strip()
        return txt if txt.startswith("scan=") else None
    except Exception:
        return None


def dmd_panel_apply(ip: str, key: str, test: bool = True):
    """Envoie un profil de dalle au DMD (POST /panel). Le DMD l'enregistre PUIS REDEMARRE (la dalle est creee au demarrage) ; test=True : motif de test de 12 s apres le redemarrage.
    Retourne (ok, detail)."""
    prof = PANEL_PROFILES.get(key)
    if not prof:
        return False, "profil inconnu"
    import urllib.parse
    q = urllib.parse.urlencode({"scan": prof[0], "driver": prof[1], "dec": prof[2], "clk": prof[3], "mhz": prof[4], "test": "1" if test else "0"})
    try:
        resp = _dmd_http(ip, "/panel?" + q, "POST", 10.0)
        return ("OK" in resp), resp.strip()[:80]
    except Exception as e:
        return False, f"{type(e).__name__}: {e}"


def split_recalbox_ips(value) -> list:
    """Liste d'adresses a partir d'une saisie « a, b c ; d » (v315 firmware : plusieurs Recalbox) -- sans doublon, 4 maximum."""
    out: list = []
    for part in re.split(r"[,;\s]+", str(value or "")):
        part = part.strip()
        if part and part not in out:
            out.append(part)
    return out[:4]


def write_dmd_recalbox_ip(sd_dir: Path, ip: str, all_ips=None) -> None:
    """
    Ecrit/patch la cle "recalbox_ip=" dans sd_dir/config.ini (meme logique
    lecture-modification-ecriture que write_dmd_language()). Cette cle est
    deja lue par le firmware (RecalBox_DMD.ino) pour se connecter au broker
    MQTT de la Recalbox, et pre-remplit le champ "IP Recalbox" de la page
    web config -- normalement auto-detectee par mDNS au premier boot, mais
    seulement si la Recalbox est allumee et joignable a ce moment-la.
    Ecrire directement l'IP deja validee par l'utilisateur en Mode 1 (RB
    confirmee + scripts installes avec succes) evite de dependre de cette
    detection mDNS, meme si la Recalbox est eteinte au moment du premier
    boot/de la config web.
    """
    if not ip:
        return
    # v315 firmware (multi-Recalbox) : `ip` = IP active (1re), `all_ips` = liste complete ecrite dans recalbox_ips=
    ips = split_recalbox_ips(",".join([ip] + list(all_ips or [])))
    cfg_path = sd_dir / "config.ini"
    lines: list[str] = []
    if cfg_path.exists():
        lines = cfg_path.read_text(encoding="utf-8").splitlines()
    for key, value in (("recalbox_ip", ips[0]), ("recalbox_ips", ",".join(ips))):
        for i, line in enumerate(lines):
            if line.startswith(key + "="):
                lines[i] = f"{key}={value}"
                break
        else:
            lines.append(f"{key}={value}")
    cfg_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def clear_dmd_recalbox_ip(sd_dir: Path) -> None:
    """Retire recalbox_ip= et recalbox_ips= de sd_dir/config.ini (installation SANS Recalbox : une adresse d'un traitement precedent ne doit pas partir sur la carte).
    Le reste du fichier est conserve ; sans effet si le fichier ou les cles sont absents."""
    cfg_path = sd_dir / "config.ini"
    if not cfg_path.exists():
        return
    lines = cfg_path.read_text(encoding="utf-8").splitlines()
    kept = [l for l in lines if not (l.startswith("recalbox_ip=") or l.startswith("recalbox_ips="))]
    if len(kept) != len(lines):
        cfg_path.write_text("\n".join(kept) + "\n", encoding="utf-8")


def write_dmd_theme_follow(sd_dir: Path, enabled: bool) -> None:
    """
    Ecrit/patch la cle "feat_theme_follow=" (1/0) dans sd_dir/config.ini (meme logique lecture-modification-ecriture que
    write_dmd_language()). Option "suivi du theme Recalbox" du firmware (v234+) : 1 = le DMD affiche les logos du theme actif
    dans Recalbox quand ils sont sur la SD ; 0 = logos par defaut uniquement. Absente = actif (comportement v233).
    """
    cfg_path = sd_dir / "config.ini"
    value = "1" if enabled else "0"
    lines: list[str] = []
    found = False
    if cfg_path.exists():
        lines = cfg_path.read_text(encoding="utf-8").splitlines()
        for i, line in enumerate(lines):
            if line.startswith("feat_theme_follow="):
                lines[i] = f"feat_theme_follow={value}"
                found = True
                break
    if not found:
        lines.append(f"feat_theme_follow={value}")
    cfg_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def scan_wifi_networks_24ghz() -> list[str]:
    """
    Liste les SSID des reseaux WiFi **2,4 GHz** visibles depuis le PC, via
    `netsh wlan show networks mode=bssid` (Windows uniquement). Le canal
    (1-14 = 2,4 GHz, 36+ = 5/6 GHz) est le seul champ fiable pour distinguer
    la bande -- le "Type radio" (802.11n/ac/ax) ne suffit pas, ces normes
    existent sur les deux bandes. Retourne une liste de SSID uniques, triee,
    vide en cas d'echec (pas de WiFi, netsh absent, aucun reseau trouve) --
    jamais d'exception remontee a l'appelant.

    2026-09-13 -- ajoute pour la nouvelle etape "Configurer le WiFi du DMD"
    en tete du Mode 1 (demande utilisateur, suite au bug "boucle sur l'AP
    au 1er demarrage") : evite entierement le parcours AP/captive-portal en
    ecrivant le WiFi directement dans config.ini des la fabrication de la
    carte SD.
    """
    if sys.platform != "win32":
        return []
    import subprocess
    try:
        # encoding="utf-8" explicite -- BUG REEL corrige (2026-09-14) :
        # `text=True` seul laisse Python deviner l'encodage (locale.
        # getpreferredencoding(), typiquement cp1252 sur un Windows en
        # francais) alors que la sortie reelle de netsh.exe est en UTF-8 --
        # constate en direct (mojibake "lâ€™interfaceÂ : Wi-Fi" au lieu de
        # "l'interface : Wi-Fi"). Consequence concrete : le sÃ©parateur
        # "espace insecable + deux-points" utilise par Windows en francais
        # avant chaque valeur se corrompait, cassant TOUS les regex de
        # cette fonction (aucun SSID jamais retenu, cf verify_wifi_password
        # pour un bug jumeau sur "State"/"Etat").
        out = subprocess.check_output(
            ["netsh", "wlan", "show", "networks", "mode=bssid"],
            encoding="utf-8", errors="replace", stderr=subprocess.DEVNULL, timeout=15,
            creationflags=(subprocess.CREATE_NO_WINDOW if sys.platform == "win32" else 0),
        )
    except Exception:
        return []

    # 2026-09-14 -- BUG REEL corrige (retour utilisateur : "le popup ne
    # detecte aucun reseau wifi"). La ligne "Canal"/"Channel" est LOCALISEE
    # par Windows selon la langue du systeme (ex. Windows en francais ->
    # "netsh" affiche "Canal            : 1", jamais "Channel") -- l'ancien
    # regex `^Channel\s*:\s*(\d+)$` ne matchait donc RIEN sur un Windows en
    # francais, aucun SSID n'etait jamais retenu quel que soit le reseau
    # reel. Fix : detection basee en priorite sur la ligne "Bande"/"Band"
    # dont la VALEUR ("2,4 GHz" ou "2.4 GHz") n'est jamais traduite dans son
    # unite ("GHz") -- seul le separateur decimal change selon la locale
    # (virgule FR, point EN), gere via le remplacement "," -> ".". Fallback
    # sur le numero de canal (<=14) avec le libelle en FR/EN/ES (memes 3
    # langues que l'outil, meilleur effort) si jamais une version de Windows
    # n'expose pas la ligne "Bande"/"Band" (formats plus anciens de netsh).
    ssids_24ghz: set[str] = set()
    current_ssid: Optional[str] = None
    for raw_line in out.splitlines():
        line = raw_line.strip()
        m = re.match(r"^SSID\s+\d+\s*:\s*(.*)$", line)
        if m:
            current_ssid = m.group(1).strip()
            continue
        if not current_ssid:
            continue
        m = re.search(r":\s*([\d.,]+)\s*GHz", line, re.IGNORECASE)
        if m:
            try:
                band = float(m.group(1).replace(",", "."))
            except ValueError:
                band = 0.0
            if 2.0 <= band < 5.0:
                ssids_24ghz.add(current_ssid)
            continue
        m = re.match(r"^(?:Channel|Canal)\s*:\s*(\d+)", line, re.IGNORECASE)
        if m:
            try:
                channel = int(m.group(1))
            except ValueError:
                channel = 0
            if 0 < channel <= 14:
                ssids_24ghz.add(current_ssid)
    return sorted(ssids_24ghz, key=str.lower)


def verify_wifi_password(ssid: str, password: str, timeout_s: float = 15.0) -> bool:
    """
    Verifie qu'un mot de passe WiFi (WPA2-PSK) est correct en tentant une
    VRAIE connexion depuis le PC (Windows uniquement) : cree un profil WLAN
    temporaire (`netsh wlan add profile`), s'y connecte, attend jusqu'a
    `timeout_s` que l'interface rapporte "State : connected" ET le bon
    SSID, puis retire le profil temporaire dans tous les cas (succes ou
    echec) via un `finally`. Retourne True/False, jamais d'exception.

    Effet de bord assume (demande utilisateur) : le PC se connecte
    reellement, brievement, au reseau teste -- c'est le seul moyen fiable
    de verifier un mot de passe WPA2 sans materiel DMD sous la main.
    Comme le DMD va rejoindre ce meme reseau, ce n'est pas une regression
    pour l'utilisateur (le PC devrait de toute facon pouvoir s'y connecter).

    2026-09-13 -- voir scan_wifi_networks_24ghz() ci-dessus pour le contexte.
    """
    if sys.platform != "win32" or not ssid:
        return False
    import subprocess

    def _xml_escape(s: str) -> str:
        return (
            s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            .replace('"', "&quot;").replace("'", "&apos;")
        )

    profile_name = "RecalBoxDMD_verify_" + re.sub(r"[^A-Za-z0-9_]", "_", ssid)[:32]
    profile_xml = f"""<?xml version="1.0"?>
<WLANProfile xmlns="http://www.microsoft.com/networking/WLAN/profile/v1">
    <name>{_xml_escape(profile_name)}</name>
    <SSIDConfig>
        <SSID>
            <name>{_xml_escape(ssid)}</name>
        </SSID>
    </SSIDConfig>
    <connectionType>ESS</connectionType>
    <connectionMode>manual</connectionMode>
    <MSM>
        <security>
            <authEncryption>
                <authentication>WPA2PSK</authentication>
                <encryption>AES</encryption>
                <useOneX>false</useOneX>
            </authEncryption>
            <sharedKey>
                <keyType>passPhrase</keyType>
                <protected>false</protected>
                <keyMaterial>{_xml_escape(password)}</keyMaterial>
            </sharedKey>
        </security>
    </MSM>
</WLANProfile>
"""
    no_window = subprocess.CREATE_NO_WINDOW if sys.platform == "win32" else 0

    def _current_ssid() -> str:
        try:
            status = subprocess.check_output(
                ["netsh", "wlan", "show", "interfaces"],
                encoding="utf-8", errors="replace", stderr=subprocess.DEVNULL, timeout=10,
                creationflags=no_window,
            )
        except Exception:
            return ""
        m = re.search(r"^\s*SSID\s*:\s*(.+)$", status, re.MULTILINE)
        return m.group(1).strip() if m else ""

    # Reseau d'origine du PC (avant le test) -- utilise en sortie pour
    # attendre que la reconnexion soit effective, voir le commentaire dans
    # le `finally` ci-dessous.
    original_ssid = _current_ssid()

    tmp_path = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", suffix=".xml", delete=False, encoding="utf-8"
        ) as tmp:
            tmp.write(profile_xml)
            tmp_path = tmp.name

        add = subprocess.run(
            ["netsh", "wlan", "add", "profile", f"filename={tmp_path}", "user=all"],
            capture_output=True, text=True, timeout=10, creationflags=no_window,
        )
        if add.returncode != 0:
            return False

        subprocess.run(
            ["netsh", "wlan", "connect", f"name={profile_name}", f"ssid={ssid}"],
            capture_output=True, text=True, timeout=10, creationflags=no_window,
        )

        deadline = time.time() + timeout_s
        while time.time() < deadline:
            time.sleep(1.0)
            try:
                # encoding="utf-8" explicite : meme bug/fix que
                # scan_wifi_networks_24ghz() ci-dessus.
                status = subprocess.check_output(
                    ["netsh", "wlan", "show", "interfaces"],
                    encoding="utf-8", errors="replace", stderr=subprocess.DEVNULL, timeout=10,
                    creationflags=no_window,
                )
            except Exception:
                continue
            # 2026-09-14 -- BUG REEL corrige (retour utilisateur : le
            # dialogue WiFi ne detectait aucun reseau -- meme cause racine
            # ici, testee en meme temps). Le libelle "State" EST TRADUIT par
            # Windows selon la langue du systeme (ex. "Etat" sur un Windows
            # en francais, jamais "State") -- ce regex ne matchait donc
            # jamais sur ce genre de systeme, verify_wifi_password()
            # retournait TOUJOURS False quel que soit le mot de passe.
            # Fix : la ligne "SSID" (libelle JAMAIS traduit par Windows,
            # confirme sur plusieurs sorties netsh francaises) n'apparait de
            # toute facon QUE lorsque l'interface est reellement associee a
            # un reseau -- son seul match, avec la bonne valeur, suffit a
            # prouver la connexion sans dependre du libelle "State"/"Etat".
            ssid_match = re.search(r"^\s*SSID\s*:\s*(.+)$", status, re.MULTILINE)
            if ssid_match and ssid_match.group(1).strip() == ssid:
                return True
        return False
    except Exception:
        return False
    finally:
        subprocess.run(
            ["netsh", "wlan", "delete", "profile", f"name={profile_name}"],
            capture_output=True, text=True, timeout=10, creationflags=no_window,
        )
        if tmp_path:
            try:
                os.remove(tmp_path)
            except OSError:
                pass
        # BUG REEL corrige (2026-09-14, retour utilisateur en direct : "l'app
        # ne repond plus apres le clic sur Continuer" / "la detection de la
        # Recalbox a ete tres longue et a freeze l'app"). Cause : supprimer
        # le profil temporaire ci-dessus laisse le PC brievement SANS
        # reseau, le temps que Windows se reassocie de lui-meme a son reseau
        # habituel -- ce retour de fonction ne l'attendait pas, la suite du
        # pipeline (detect_recalbox_share(), Path(r"\\RECALBOX\share").
        # exists() -- resolution UNC/NetBIOS SANS timeout explicite
        # possible via l'API standard) s'executait donc immediatement sur un
        # adaptateur encore en cours de reassociation, bloquant tout le
        # thread principal du GUI le temps que Windows abandonne (souvent
        # bien plus que quelques secondes). Fix : attendre ici, avec un
        # timeout borne, que l'interface WiFi soit reconnectee (n'importe
        # quel reseau -- Windows se reassocie normalement seul a son reseau
        # favori/original) avant de rendre la main a l'appelant.
        if original_ssid:
            reconnect_deadline = time.time() + 8.0
            while time.time() < reconnect_deadline:
                if _current_ssid():
                    break
                time.sleep(0.5)


def write_dmd_wifi(sd_dir: Path, ssid: str, password: str) -> None:
    """
    Ecrit/patch wifi_enabled=1, wifi_ssid= et wifi_password= dans
    sd_dir/config.ini en UNE SEULE lecture-modification-ecriture (meme
    logique que write_dmd_language()/write_dmd_recalbox_ip(), mais les 3
    cles en une passe plutot que 3 -- cf writeConfigFlags() cote firmware,
    v205, ajoutee pour la meme raison meme si le risque n'est pas identique
    cote PC).

    Ecrire directement le WiFi ici (au lieu de ne compter que sur la page
    AP de premier demarrage) permet au DMD de rejoindre le reseau des le
    tout premier boot -- setupWiFiFromConfig() (RecalBox_DMD.ino) saute
    entierement le mode AP si wifi_ssid est deja non vide dans config.ini.
    """
    if not ssid:
        return
    cfg_path = sd_dir / "config.ini"
    lines: list[str] = []
    if cfg_path.exists():
        lines = cfg_path.read_text(encoding="utf-8").splitlines()

    patch = {"wifi_enabled": "1", "wifi_ssid": ssid, "wifi_password": password}
    remaining = dict(patch)
    for i, line in enumerate(lines):
        for key, value in list(remaining.items()):
            if line.startswith(key + "="):
                lines[i] = f"{key}={value}"
                del remaining[key]
                break
    for key, value in remaining.items():
        lines.append(f"{key}={value}")
    cfg_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def _prefix_to_subnet_mask(prefix: int) -> str:
    """Convertit un prefixe CIDR (0-32, tel que rendu par
    Get-NetIPConfiguration) en masque decimal pointe ("24" -> "255.255.
    255.0"). Retourne "" si hors plage (ne devrait pas arriver avec des
    donnees Windows valides, mais get_local_network_hint() ne doit jamais
    lever d'exception)."""
    if not (0 <= prefix <= 32):
        return ""
    mask = (0xFFFFFFFF << (32 - prefix)) & 0xFFFFFFFF if prefix else 0
    return ".".join(str((mask >> shift) & 0xFF) for shift in (24, 16, 8, 0))


def _looks_like_ipv4(s: str) -> bool:
    parts = s.split(".")
    if len(parts) != 4:
        return False
    try:
        return all(0 <= int(p) <= 255 for p in parts)
    except ValueError:
        return False


def get_local_network_hint() -> Optional[dict]:
    """
    Best-effort (Windows uniquement) : lit la configuration IPv4 ACTUELLE
    de ce PC (passerelle, masque, DNS) via PowerShell
    `Get-NetIPConfiguration`, pour PRE-REMPLIR les champs optionnels d'IP
    fixe du DMD dans _prompt_wifi_dialog() (GUI) avec des valeurs
    plausibles au lieu de champs vides -- reduit le risque de faute de
    frappe/valeur fausse dans une passerelle ou un masque saisis a la
    main (cause reelle d'un probleme de connexion rapporte par un
    utilisateur ayant configure une IP fixe cote DMD alors que son
    routeur en attribuait deja une automatiquement, voir DECISIONS.md).

    NE DETECTE PAS et NE PEUT PAS detecter si le routeur a deja une
    reservation DHCP pour ce DMD -- aucune API generique/independante du
    fabricant n'existe pour ca (chaque marque de routeur/box -- Freebox,
    Livebox, etc. -- expose au mieux sa propre API proprietaire, pas de
    standard). C'est pourquoi l'IP fixe reste une case a cocher EXPLICITE
    avec un avertissement dans le dialogue, jamais une decision
    automatique -- cf DECISIONS.md pour le detail de cette investigation.

    Utilise Get-NetIPConfiguration (proprietes structurees .NET, noms non
    traduits quelle que soit la langue du systeme) plutot que `ipconfig`
    (sortie texte localisee -- meme piege deja rencontre et corrige sur
    netsh.exe, v46 : libelles "Channel"/"Canal", "State"/"Etat").

    Retourne un dict {"gateway", "subnet", "dns1", "dns2"} (chaines,
    "dns2" peut etre vide) construit a partir de l'interface qui a une
    passerelle par defaut (= l'interface reellement utilisee pour sortir
    sur Internet, evite de tomber sur une interface secondaire/VPN/
    virtuelle), ou None en cas d'echec (pas de reseau, PowerShell absent,
    sortie inattendue) -- jamais d'exception remontee a l'appelant.
    """
    if sys.platform != "win32":
        return None
    import subprocess

    ps_cmd = (
        "Get-NetIPConfiguration | Where-Object { $_.IPv4DefaultGateway } "
        "| Select-Object -First 1 -Property "
        "@{N='gateway';E={$_.IPv4DefaultGateway.NextHop}}, "
        "@{N='prefix';E={$_.IPv4Address.PrefixLength}}, "
        "@{N='dns';E={$_.DNSServer.ServerAddresses}} "
        "| ConvertTo-Json -Compress"
    )
    try:
        out = subprocess.check_output(
            ["powershell", "-NoProfile", "-NonInteractive", "-Command", ps_cmd],
            encoding="utf-8", errors="replace", stderr=subprocess.DEVNULL, timeout=10,
            creationflags=(subprocess.CREATE_NO_WINDOW if sys.platform == "win32" else 0),
        )
        data = json.loads(out.strip() or "{}")
    except Exception:
        return None
    if not isinstance(data, dict):
        return None

    gateway = str(data.get("gateway") or "").strip()
    if not gateway or not _looks_like_ipv4(gateway):
        return None
    prefix = data.get("prefix")
    subnet = _prefix_to_subnet_mask(prefix) if isinstance(prefix, int) else ""

    dns = data.get("dns") or []
    if isinstance(dns, str):
        dns = [dns]
    dns_list = [d for d in dns if isinstance(d, str) and _looks_like_ipv4(d)]

    return {
        "gateway": gateway,
        "subnet": subnet,
        "dns1": dns_list[0] if dns_list else gateway,
        "dns2": dns_list[1] if len(dns_list) > 1 else "",
    }


def write_dmd_static_ip(
    sd_dir: Path, ip: str, gateway: str, subnet: str, dns1: str, dns2: str = ""
) -> None:
    """
    Ecrit/patch wifi_static_enabled=1 + wifi_static_ip/wifi_gateway/
    wifi_subnet/wifi_dns1/wifi_dns2 dans sd_dir/config.ini (meme motif
    lecture-modification-ecriture EN UNE SEULE PASSE que write_dmd_wifi()
    ci-dessus) -- cles lues par loadConfig() cote firmware
    (RecalBox_DMD.ino) et appliquees par applyStaticIP() (WiFi.config())
    avant WiFi.begin().

    N'ecrit RIEN si `ip` est vide (case "IP fixe" decochee dans
    _prompt_wifi_dialog(), cas normal/par defaut) -- le DMD reste alors
    en DHCP classique, comportement inchange. Cette fonction n'ecrit
    jamais wifi_static_enabled=0 explicitement : une carte SD reutilisee
    qui avait deja une IP fixe configuree manuellement (web config du
    DMD, hors Mode 1) la conserve si l'utilisateur ne coche pas cette
    option ici -- seul un appel explicite avec `ip` non vide modifie ces
    cles.

    2026-09-14 -- ajoutee suite a un retour utilisateur (cas reel :
    utilisateur ayant deja une IP fixe attribuee automatiquement cote
    routeur, PUIS configure une IP statique cote DMD -- "double
    validation" -- qui a cause un probleme de connexion). Voir
    get_local_network_hint() ci-dessus (pre-remplissage best-effort des
    champs gateway/subnet/dns) et le dialogue GUI correspondant, qui
    avertit explicitement de ne configurer qu'UNE seule des deux methodes
    (meme message que FAQ.md, section IP fixe).
    """
    if not ip:
        return
    cfg_path = sd_dir / "config.ini"
    lines: list[str] = []
    if cfg_path.exists():
        lines = cfg_path.read_text(encoding="utf-8").splitlines()

    patch = {
        "wifi_static_enabled": "1",
        "wifi_static_ip": ip,
        "wifi_gateway": gateway,
        "wifi_subnet": subnet,
        "wifi_dns1": dns1,
        "wifi_dns2": dns2,
    }
    remaining = dict(patch)
    for i, line in enumerate(lines):
        for key, value in list(remaining.items()):
            if line.startswith(key + "="):
                lines[i] = f"{key}={value}"
                del remaining[key]
                break
    for key, value in remaining.items():
        lines.append(f"{key}={value}")
    cfg_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


# v124 - 2026-12-07 - En-tete explicatif de config.ini (meme texte que la page web du firmware 4.39 et que le demon Pi). REGLES : lignes entieres
# commencant par #, ASCII, AUCUN signe egal (les lecteurs patchent « cle= » par recherche de texte). Les fonctions write_dmd_*() ne touchent
# que les lignes « cle=... » : l'en-tete traverse donc tous leurs patchs. La page web du DMD le remplace par ses propres commentaires a la 1re sauvegarde.
CONFIG_INI_HEADER = (
    "# ------------------------------------------------------------\n"
    "# RecalBox DMD - fichier de configuration (config.ini)\n"
    "# Une ligne qui commence par # est un commentaire.\n"
    "# Ce fichier est reecrit a chaque sauvegarde depuis la page web : les\n"
    "# commentaires sont alors remplaces par ceux du firmware, et toute\n"
    "# ligne que la page web ne connait pas est supprimee. Les valeurs,\n"
    "# elles, sont conservees.\n"
    "# Apres une modification a la main, redemarrer le DMD.\n"
    "# N'utilisez ni # ni ; dans une valeur (mot de passe Wi-Fi compris) :\n"
    "# tout ce qui suit serait ignore.\n"
    "# 1 signifie active, 0 signifie desactive.\n"
    "# ------------------------------------------------------------\n"
)


def ensure_dmd_config_header(sd_dir: Path) -> None:
    """Ajoute CONFIG_INI_HEADER en tete de sd_dir/config.ini s'il n'y est pas deja (idempotent, ne touche a aucune ligne « cle=valeur »)."""
    cfg_path = sd_dir / "config.ini"
    if not cfg_path.exists():
        return
    text = cfg_path.read_text(encoding="utf-8")
    if "# RecalBox DMD - fichier de configuration" in text[:400]:
        return   # deja present (en-tete du toolkit, ou commentaires ecrits par la page web du firmware)
    cfg_path.write_text(CONFIG_INI_HEADER + "\n" + text.lstrip("\r\n"), encoding="utf-8")


def write_dmd_first_boot(sd_dir: Path) -> None:
    """
    Force "first_boot=1" dans sd_dir/config.ini (meme logique lecture-
    modification-ecriture que write_dmd_language()) -- demande
    utilisateur : le Mode 1 doit garantir que la carte SD produite
    declenche bien le parcours "premier demarrage" en 2 temps sur le
    DMD (1. WiFi via smartphone, 2. config DMD via navigateur, voir
    mode1_next_steps_msg cote GUI), meme si le dossier de travail
    contenait deja un config.ini residuel d'une session precedente ou
    d'un test materiel reel (ou le firmware aurait pu ecrire
    first_boot=0 lui-meme -- prepare_sd_card() en mode GUI ne vide
    jamais un dossier de travail deja rempli). Sans cet appel explicite,
    rien dans l'outil PC n'ecrit jamais cette cle : elle ne serait
    activee que par defaut (variable g_firstBoot=true cote firmware) SI
    la cle est totalement absente -- un residu "first_boot=0" resterait
    sinon silencieusement en place.
    """
    cfg_path = sd_dir / "config.ini"
    lines: list[str] = []
    found = False
    if cfg_path.exists():
        lines = cfg_path.read_text(encoding="utf-8").splitlines()
        for i, line in enumerate(lines):
            if line.startswith("first_boot="):
                lines[i] = "first_boot=1"
                found = True
                break
    if not found:
        lines.append("first_boot=1")
    cfg_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    ensure_dmd_config_header(sd_dir)   # v124 : en-tete explicatif (idempotent) ; write_dmd_first_boot() est appele a chaque preparation de carte du Mode 1


def write_dmd_default_playlist(sd_dir: Path, name: str) -> None:
    """
    Ecrit/patch la cle "playlist=" dans sd_dir/config.ini (meme logique
    lecture-modification-ecriture que write_dmd_language()/
    write_dmd_recalbox_ip()) -- deja lue par le firmware (loadConfig(),
    RecalBox_DMD.ino : `if(key=="playlist" && value.length()) playlistName
    = value;`) pour determiner la playlist active au demarrage
    (playlistSourcePath = "/playlists/" + playlistName).

    name : nom de FICHIER seul (ex: "ALL.txt" ou GITHUB_DEFAULT_PLAYLIST_NAME),
    pas un chemin. name="" (ou falsy) retire la cle existante au lieu
    d'en ecrire une vide -- le firmware ignore de toute facon une valeur
    vide (`value.length()` ci-dessus), meme effet, mais un config.ini sans
    cle orpheline est plus propre.
    """
    cfg_path = sd_dir / "config.ini"
    lines: list[str] = []
    if cfg_path.exists():
        lines = [
            line for line in cfg_path.read_text(encoding="utf-8").splitlines()
            if not line.startswith("playlist=")
        ]
    if name:
        lines.append(f"playlist={name}")
    cfg_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


# ─────────────────────────────────────────────────────────────────────────────
#  EXTRACTION GAMELIST
# ─────────────────────────────────────────────────────────────────────────────

_INVALID_XML_CHARS = re.compile(
    r"[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]" r"|&#(?:x[0-9a-fA-F]+|\d+);"
)


def _is_valid_codepoint(m: re.Match) -> bool:
    s = m.group()
    if not s.startswith("&#"):
        return False
    inner = s[2:-1]
    code = int(inner[1:], 16) if inner.startswith("x") else int(inner)
    return (
        code == 0x9
        or code == 0xA
        or code == 0xD
        or 0x20 <= code <= 0xD7FF
        or 0xE000 <= code <= 0xFFFD
        or 0x10000 <= code <= 0x10FFFF
    )


def sanitize_xml(raw: bytes) -> bytes:
    text = raw.decode("utf-8", errors="replace")
    cleaned = _INVALID_XML_CHARS.sub(
        lambda m: "" if not _is_valid_codepoint(m) else m.group(), text
    )
    return cleaned.encode("utf-8")


def resolve_image_path(sys_dir: Path, raw_path: str) -> Path:
    p = raw_path.strip()
    if p.startswith("/"):
        return Path(p)
    return sys_dir / p


def parse_gamelist(gamelist_path: Path):
    raw = gamelist_path.read_bytes()
    cleaned = sanitize_xml(raw)
    root = ET.fromstring(cleaned)
    return root.findall(".//game")


def ask_extraction_config():
    """
    Depuis la MAJ Recalbox, la balise <logo> remplace <thumbnail>/<image>.
    Mais selon les gamelist.xml (anciennes versions / variantes), certains systèmes
    peuvent ne contenir que <image> ou <thumbnail>.

    Retourne [(tag, folder)] dans un ordre de fallback :
      - logo (prioritaire)
      - image
      - thumbnail
    """
    return [("logo", "")]


# Cartes texte ecrites pendant CE processus : {systeme: {noms de fichier sans extension, en minuscules}}. Lu puis vide par custom_logos.write_snapshot() : sur la
# SD une carte est un .raw565 comme un autre, seul l'instantane (custom/games.json, drapeau « c ») permet a l'onglet Personnalisation de la distinguer d'un logo.
CARDS_MADE: dict = {}


def _note_card_made(system: str, stem: str) -> None:
    CARDS_MADE.setdefault(system, set()).add(str(stem).lower())


# v116 -- MEMOIRE DES LOGOS (filet de securite du Mode 1) : {systeme: {nom de fichier sans extension, en minuscules: Path d'un .raw565 de 8192 octets}}.
# Un jeu dont le gamelist.xml n'a plus de logo (scrape incomplet ou degrade de la Recalbox) recevait une carte texte meme si la sortie precedente avait son vrai logo.
# extract_system() consulte cette memoire AVANT de fabriquer une carte : un logo connu n'est jamais remplace par une carte. Le logo du gamelist, quand il existe,
# reste prioritaire (la memoire ne sert que la ou une carte aurait ete creee). Remplie par build_logo_memory(), videe par le GUI en fin d'extraction.
LOGO_MEMORY: dict = {}


def build_logo_memory(sources, system_names, log=print) -> dict:
    """Indexe les logos deja produits : sources = [(dossier systems/ , chemin du games.json de l'instantane qui l'accompagne), ...] par ordre de priorite ;
    system_names = noms des dossiers de systemes traites. Sont exclus : les cartes texte (drapeau « c » de l'instantane) et tout fichier qui n'est pas un
    .raw565 de 128x32 (8192 octets). Ne leve jamais : une source illisible est ignoree. Renvoie {systeme: {nom: Path}} (aussi range dans LOGO_MEMORY)."""
    mem: dict = {}
    try:
        import custom_logos as _cl
    except Exception as e:   # noqa: BLE001
        log(f"[GUI] Memoire des logos : custom_logos indisponible ({type(e).__name__}) -- filet desactive")
        return mem
    for sys_dir, snap_path in sources:
        try:
            sys_dir = Path(sys_dir)
            if not sys_dir.is_dir():
                continue
            try:
                snap = _cl.load_snapshot(snap_path)
            except Exception:   # noqa: BLE001
                snap = {"systems": {}}
            for name in system_names:
                base = sys_dir / name
                if not base.is_dir():
                    continue
                cards = set()
                for g in ((snap["systems"].get(name) or {}).get("games") or []):
                    if g.get("c"):
                        st = _cl.stem_for_rom(g["r"]).lower()
                        cards.add(st)
                        cards.add(sanitize_filename(st).lower())
                m = mem.setdefault(name, {})
                for p in base.rglob("*.raw565"):
                    k = p.stem.lower()
                    if k in m or k in cards:
                        continue
                    try:
                        if p.stat().st_size != 8192:
                            continue
                    except OSError:
                        continue
                    m[k] = p
        except Exception as e:   # noqa: BLE001
            log(f"[GUI] Memoire des logos : source {sys_dir} ignoree ({type(e).__name__}: {e})")
    mem = {s: m for s, m in mem.items() if m}
    LOGO_MEMORY.clear()
    LOGO_MEMORY.update(mem)
    return mem


def extract_system(
    sys_dir,
    systems_out,
    tag_configs,
    sys_index,
    total_systems,
    log_file,
    progress_cb=None,
    progress_global_total_images: int = 0,
    progress_global_done_offset: int = 0,
    text_cards: bool = True,
):
    sys_name = sys_dir.name
    print(f"\n[{sys_index}/{total_systems}] 📁 {sys_name}")

    try:
        games = parse_gamelist(sys_dir / "gamelist.xml")
    except ET.ParseError as e:
        msg = f"[{sys_name}] {tr('ext_xml_err')} : {e}"
        print(f"   ❌ {msg}")
        log_file.write(msg + "\n")
        return 0, 0, 0, 0

    total = len(games)
    copied = 0
    skipped = 0
    missing = 0
    carded = 0          # jeux sans logo habilles d'une carte texte (text_card.py)
    kept = 0            # v116 : jeux dont le gamelist n'a plus de logo mais dont le logo connu est conserve (LOGO_MEMORY) au lieu d'une carte
    nongame = 0         # « non-jeux » (ZZZ...) et jeux caches : ni logo ni carte
    by_name = 0         # v123 : logos absents du gamelist retrouves dans media/wheels par le nom du jeu (comptes aussi dans « copied »)
    wheel_idx = None    # v123 : index de media/wheels, construit au premier besoin
    print(f"   🎮 {total} {tr('ext_games_found')}")
    total_images_global = max(progress_global_total_images, 1)

    for i, game in enumerate(games, 1):
        PAUSE.wait_if_paused()
        if PAUSE.should_stop() or PAUSE.should_skip():
            break
        path_elem = game.find("path")
        if path_elem is None:
            missing += 1
            continue

        raw_path = unquote(path_elem.text or "").strip()
        if not raw_path:
            missing += 1
            continue

        game_name = sanitize_filename(Path(raw_path).stem)

        def _try_card(folder, i=i, game=game, raw_path=raw_path, game_name=game_name):
            """Jeu sans logo : carte texte avec son nom (style E) ; non-jeux et jeux caches exclus. True si le cas est traite (aucun « manquant »)."""
            nonlocal carded, nongame, skipped, kept
            if not text_cards:
                return False
            try:
                import text_card as _tc
                gname = (game.findtext("name") or "").strip()
                hidden = (game.findtext("hidden") or "").strip().lower() == "true"
                if _tc.is_non_game(gname, Path(raw_path).stem, hidden):
                    nongame += 1
                    return True
                dst_dir = systems_out / sys_name / tag_configs[-1][1]
                dst_dir.mkdir(parents=True, exist_ok=True)
                # v116 : logo deja connu (sortie precedente) -> conserve, jamais remplace par une carte texte
                _known = LOGO_MEMORY.get(sys_name, {}).get(game_name.lower())
                if _known is not None and Path(_known).is_file():
                    dst_raw = _alpha_subdir_if_needed(dst_dir / f"{game_name}.raw565")
                    if dst_raw.exists():
                        skipped += 1
                        return True
                    dst_raw.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(_known, dst_raw)
                    kept += 1
                    print(f"   {i:4d}/{total} ♻️  logo conservé (absent du gamelist) : {game_name}.raw565")
                    return True
                dst = _alpha_subdir_if_needed(dst_dir / f"{game_name}.png")
                if dst.exists():
                    skipped += 1
                    return True
                _tc.make_text_card(gname or Path(raw_path).stem, dst, system=card_system(sys_name))
                _note_card_made(sys_name, dst.stem)
                carded += 1
                print(f"   {i:4d}/{total} 🪧 carte texte : {game_name}.png")
                return True
            except Exception as e:   # noqa: BLE001
                print(f"   {i:4d}/{total} ⚠️  carte texte impossible ({type(e).__name__}: {e})")
                return False

        def _by_name(tag, folder, i=i, game=game, game_name=game_name):
            """v123 : logo absent du gamelist (balise <logo> supprimee par une Recalbox plus ancienne) mais fichier present dans media/wheels,
            retrouve par le nom du jeu (candidat unique). Un logo deja connu (LOGO_MEMORY, sortie precedente) reste prioritaire. True si copie."""
            nonlocal copied, skipped, by_name, wheel_idx
            if tag != "logo":
                return False
            if text_cards and LOGO_MEMORY.get(sys_name, {}).get(game_name.lower()) is not None:
                return False
            if wheel_idx is None:
                wheel_idx = wheel_name_index(sys_dir)
            src = find_wheel_by_name(game, wheel_idx) if wheel_idx else None
            if src is None:
                return False
            try:
                dst_dir = systems_out / sys_name / folder
                dst_dir.mkdir(parents=True, exist_ok=True)
                dst = _alpha_subdir_if_needed(dst_dir / f"{game_name}{src.suffix.lower() or '.png'}")
                if dst.exists():
                    skipped += 1
                    return True
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src, dst)
            except Exception as e:   # noqa: BLE001
                print(f"   {i:4d}/{total} ⚠️  logo retrouvé par son nom mais non copié ({type(e).__name__}: {e})")
                return False
            copied += 1
            by_name += 1
            print(f"   {i:4d}/{total} 🔎 logo retrouvé par son nom (absent du gamelist) : {src.name} → {dst.name}")
            log_file.write(f"[{sys_name}] {game_name} : logo retrouve par son nom -> {src}\n")
            return True

        for tag, folder in tag_configs:
            img_elem = game.find(tag)
            if img_elem is None or not (img_elem.text or "").strip():
                if _by_name(tag, folder):
                    break
                if tag == tag_configs[-1][0] and _try_card(folder):
                    break
                missing += 1
                continue

            image_raw = unquote(img_elem.text.strip())
            src_image = resolve_image_path(sys_dir, image_raw)
            ext = src_image.suffix or ".png"

            dst_dir = systems_out / sys_name / folder
            dst_dir.mkdir(parents=True, exist_ok=True)
            dst_image = dst_dir / f"{game_name}{ext}"
            dst_image = _alpha_subdir_if_needed(dst_image)

            current_file = f"{game_name}{ext}"
            if progress_cb is not None:
                # Détail “images copiées/total + fichier en cours”.
                # On envoie la progression globale (toutes les images, tous systèmes)
                # pour que le % soit cohérent.
                progress_cb(
                    "extraction_imgs",
                    progress_global_done_offset + copied + skipped,
                    progress_global_total_images,
                    f"{copied}/{total} — {current_file}",
                )

            if dst_image.exists():
                skipped += 1
                print(
                    f"   {i:4d}/{total} ⏭️  [{folder}] {game_name}{ext} ({tr('ext_already')})"
                )
                continue

            if not src_image.exists():
                print(
                    f"   {i:4d}/{total} ⚠️  {tr('ext_missing_tag')} ({tag}): {src_image.name}"
                )
                log_file.write(f"[{sys_name}] {game_name} ({tag}) → {src_image}\n")
                if _by_name(tag, folder):
                    break
                if tag == tag_configs[-1][0] and _try_card(folder):
                    break
                missing += 1
                continue

            shutil.copy2(src_image, dst_image)
            copied += 1

            if progress_cb is not None:
                # Progression globale après copie.
                progress_cb(
                    "extraction_imgs",
                    progress_global_done_offset + copied + skipped,
                    progress_global_total_images,
                    f"{copied}/{total} — {current_file}",
                )

            print(f"   {i:4d}/{total} ✅ [{folder}] {game_name}{ext}")
            time.sleep(0.003)
            # Image trouvée → ne pas essayer les autres balises
            break

    print(
        f"   → ✅ {copied} {tr('ext_summary_copied')} | "
        f"⏭️  {skipped} {tr('ext_summary_skip')} | "
        f"⚠️  {missing} {tr('ext_summary_miss')}"
        + (f" | 🪧 {carded} cartes texte" if carded else "")
        + (f" | ♻️  {kept} logos conservés (absents du gamelist)" if kept else "")
        + (f" | 🔎 {by_name} logos retrouvés par leur nom (absents du gamelist)" if by_name else "")
        + (f" | 🚫 {nongame} non-jeux exclus" if nongame else "")
    )
    return total, copied + carded + kept, skipped, missing


def ask_system_selection(roms_root: Path):
    """
    Liste les systèmes détectés dans roms_root et propose à l'utilisateur
    de choisir lesquels traiter. Retourne la liste des Path sélectionnés,
    ou None si l'utilisateur revient en arrière.
    """
    systems = sorted(
        [
            d
            for d in roms_root.iterdir()
            if d.is_dir() and (d / "gamelist.xml").exists()
        ],
        key=lambda d: d.name.lower(),
    )

    sep("─")
    print(f"\n{tr('sys_sel_title')}")
    sep("─")

    if not systems:
        print(tr("sys_sel_none"))
        return None

    for i, s in enumerate(systems, 1):
        print(f"  {i:3d}  →  {s.name}")
    print()
    print(f"  {tr('sys_sel_prompt')}")
    print()
    print(f"  1  →  {tr('sys_sel_opt_all')}")
    print(f"  2  →  {tr('sys_sel_opt_pick')}")
    print(f"  0  →  {tr('back')}")
    print()

    while True:
        raw = input("  > ").strip()
        if raw == "0":
            return None
        if raw == "1":
            print(tr("sys_sel_selected")(len(systems)))
            return systems
        if raw == "2":
            break
        print(tr("sys_sel_warn"))

    # Sélection manuelle
    print()
    print(f"  {tr('sys_sel_pick_hint')}")
    print()
    while True:
        raw = input("  > ").strip()
        if raw == "0":
            print(tr("sys_sel_selected")(len(systems)))
            return systems
        parts = [p.strip() for p in raw.split(",") if p.strip()]
        selected = []
        valid = True
        seen = set()
        for p in parts:
            if not p.isdigit():
                valid = False
                break
            idx = int(p)
            if idx < 1 or idx > len(systems) or idx in seen:
                valid = False
                break
            seen.add(idx)
            selected.append(systems[idx - 1])
        if valid and selected:
            print(tr("sys_sel_selected")(len(selected)))
            return selected
        print(tr("sys_sel_warn"))


def run_extraction(
    roms_root,
    systems_out,
    tag_configs,
    log_file,
    selected_systems=None,
    progress_cb=None,
    listen_keyboard: bool = True,
    text_cards: bool = True,
):
    if selected_systems is not None:
        systems = selected_systems
    else:
        systems = [
            d
            for d in roms_root.iterdir()
            if d.is_dir() and (d / "gamelist.xml").exists()
        ]
    total_systems = len(systems)
    print(f"\n📂 {total_systems} {tr('ext_systems')}")
    print(tr("pause_hint"))

    # Pour que le % reflète la progression globale (images),
    # on calcule le total global de "games" sur tous les systèmes.
    global_total_images = 0
    for sys_dir in systems:
        try:
            games = parse_gamelist(sys_dir / "gamelist.xml")
            global_total_images += len(games)
        except Exception:
            # Si un système a un XML invalide, il ne contribuera pas au total.
            pass
    global_total_images = max(global_total_images, 1)

    # compteur global d’images "faites" = copiées + déjà présentes (skipped)
    global_done_images = 0

    PAUSE.start(listen_keyboard=listen_keyboard)
    grand = {"games": 0, "copied": 0, "skipped": 0, "missing": 0, "done": 0}
    for idx, sys_dir in enumerate(systems, 1):
        PAUSE.wait_if_paused()
        if PAUSE.should_stop() or PAUSE.should_skip():
            break

        if progress_cb is not None:
            sys_label = f"{idx}/{total_systems} — {sys_dir.name}"
            progress_cb(
                "extraction",
                global_done_images,
                global_total_images,
                sys_label,
            )

        g, c, s, m = extract_system(
            sys_dir,
            systems_out,
            tag_configs,
            idx,
            total_systems,
            log_file,
            progress_cb=progress_cb,
            progress_global_total_images=global_total_images,
            progress_global_done_offset=global_done_images,
            text_cards=text_cards,
        )

        global_done_images += c + s

        grand["games"] += g
        grand["copied"] += c
        grand["skipped"] += s
        grand["missing"] += m
        if g > 0:
            grand["done"] += 1

    PAUSE.stop()

    return grand, total_systems


# ─────────────────────────────────────────────────────────────────────────────
#  CONVERSION 128x32
# ─────────────────────────────────────────────────────────────────────────────


def _repair_png_bytes(b: bytes):
    """Rend lisible un PNG abime a la source du scrape (constate sur ~0,02 % des logos de la Recalbox, 2026-10-20) : texte d'erreur PHP du serveur de
    scrape AVANT la signature PNG, ou chunk annexe (iCCP...) au CRC faux que Pillow refuse. Recalcule les CRC, retire le texte parasite. None si irrecuperable."""
    import struct
    import zlib
    sig = b"\x89PNG\r\n\x1a\n"
    i = b.find(sig)
    if i < 0:
        return None
    b = b[i:]
    out = bytearray(sig)
    pos = 8
    while pos + 8 <= len(b):
        ln, typ = struct.unpack(">I4s", b[pos:pos + 8])
        data = b[pos + 8:pos + 8 + ln]
        if len(data) < ln:
            return None          # fichier tronque
        out += b[pos:pos + 8 + ln] + struct.pack(">I", zlib.crc32(typ + data) & 0xFFFFFFFF)
        pos += 12 + ln
        if typ == b"IEND":
            return bytes(out)
    return None


def _open_image_tolerant(src):
    """Image.open() qui repare les PNG abimes a la source (voir _repair_png_bytes) et dit CLAIREMENT pourquoi une image est inutilisable
    (video .mp4 enregistree sous un nom .png, message d'erreur du serveur de scrape...) au lieu de « cannot identify image file »."""
    import io
    from PIL import Image, UnidentifiedImageError
    try:
        return Image.open(src)
    except UnidentifiedImageError as first:
        try:
            raw = Path(src).read_bytes()
        except OSError:
            raise first
        fixed = _repair_png_bytes(raw)
        if fixed is not None:
            im = Image.open(io.BytesIO(fixed))
            print(f"   🩹 image reparee (defaut a la source du scrape) : {Path(src).name}")
            return im
        if raw[4:8] == b"ftyp":
            why = "fichier VIDEO (.mp4) enregistre sous un nom image : scrape defectueux a la source"
        elif raw[:1] == b"<":
            why = "reponse d'ERREUR du serveur de scrape (texte PHP/HTML) enregistree comme image : a re-scraper"
        else:
            why = "format non reconnu (debut " + raw[:8].hex(" ") + ")"
        raise OSError(why) from None


def _fit_logo_rgb(img_rgba):
    """Logo (RGBA) -> canvas RGB 128x32 centre sur fond noir, FIDELE a l'original (2026-10-20, regle de DMD GIF Creator `adaptive_resize` pixel-perfect) :
    - source plus petite que la dalle : facteur ENTIER (NEAREST, aucun flou) ;
    - source plus grande : reduction BOX (moyenne exacte de chaque LED) par un DIVISEUR ENTIER, sauf si ce diviseur rapetisse le logo de plus de 3 % par rapport
      a l'echelle exacte du cadre : alors BOX a l'echelle exacte (le logo occupe toute la hauteur / largeur disponible).
    Pas d'epaississement des traits : mesure sur de vrais logos, il eclaircit les logos sombres et detailles (jusqu'a +150 % de lumiere) et les eloigne de
    l'original ; il reste reserve aux logos de THEME (theme_logos.py). Meme luminosite que l'original a +-1 %."""
    import math

    from PIL import Image

    w, h = img_rgba.size
    bg = Image.new("RGB", (w, h), (0, 0, 0))
    bg.paste(img_rgba, (0, 0), img_rgba)
    if w <= TARGET_W and h <= TARGET_H:
        k = max(1, min(TARGET_W // w, TARGET_H // h))
        small = bg.resize((w * k, h * k), Image.NEAREST)
    else:
        ratio = min(TARGET_W / w, TARGET_H / h)
        fw, fh = max(1, int(w * ratio)), max(1, int(h * ratio))                 # echelle exacte du cadre
        d = max(1, math.ceil(max(w / TARGET_W, h / TARGET_H)))                  # diviseur entier
        iw, ih = max(1, round(w / d)), max(1, round(h / d))
        if iw < fw * 0.97 or ih < fh * 0.97:
            small = bg.resize((fw, fh), Image.BOX)
        else:
            small = bg.resize((iw, ih), Image.BOX)
    canvas = Image.new("RGB", (TARGET_W, TARGET_H), (0, 0, 0))
    canvas.paste(small, ((TARGET_W - small.width) // 2, (TARGET_H - small.height) // 2))
    return canvas


def _convert_parallel(files, convert_one, report, batch: int = 64) -> bool:
    """Convertit `files` par lots sur plusieurs threads (le pipeline haute qualite coute ~30 ms/logo contre ~1 ms : numpy/Pillow liberent le GIL).
    report(i, src, erreur_ou_None) est appele dans l'ordre depuis le thread appelant. Renvoie False si Stop/Skip a interrompu."""
    from concurrent.futures import ThreadPoolExecutor

    workers = max(1, min(8, os.cpu_count() or 2))
    i = 0
    with ThreadPoolExecutor(workers) as ex:
        for k in range(0, len(files), batch):
            PAUSE.wait_if_paused()
            if PAUSE.should_stop() or PAUSE.should_skip():
                return False
            chunk = files[k:k + batch]
            futs = [ex.submit(convert_one, f) for f in chunk]
            for f, fu in zip(chunk, futs):
                i += 1
                try:
                    fu.result()
                    err = None
                except Exception as e:   # noqa: BLE001
                    err = e
                report(i, f, err)
    return True


def _rgb_to_raw565_marked(raw_rgb: bytes) -> bytes:
    """RGB888 (3 octets/pixel, ligne par ligne) -> RGB565 petit-boutiste avec le filigrane invisible DGC (dgc_mark.mark_raw565).
    Seul point d'ecriture des visuels raw565 / raw565pack de ce module ; un echec du marquage ne doit jamais bloquer la conversion."""
    out = b"".join(
        struct.pack("<H", ((raw_rgb[i] & 0xF8) << 8) | ((raw_rgb[i + 1] & 0xFC) << 3) | (raw_rgb[i + 2] >> 3))
        for i in range(0, len(raw_rgb), 3)
    )
    try:
        import dgc_mark
        return dgc_mark.mark_raw565(out)
    except Exception:  # noqa: BLE001
        return out


def convert_image_file(src: Path, dst: Path):
    from PIL import Image

    with _open_image_tolerant(src) as img:
        img = img.convert("RGBA")
        rgb_img = _fit_logo_rgb(img)
        rgb_img.save(dst, "PNG", optimize=False, interlace=False)

        # Génère aussi un raw565 (4096 pixels * 2 bytes = 8192 bytes)
        raw_path = dst.with_suffix(".raw565")
        raw_bytes = rgb_img.tobytes()  # row-major
        with open(raw_path, "wb") as f:
            f.write(_rgb_to_raw565_marked(raw_bytes))


def convert_png_to_raw565_only(src_png: Path, dst_raw565=None) -> Path:
    """
    Convertit un PNG en .raw565 (RGB565) sans modifier le PNG d'origine.
    Même logique de centrage/redimensionnement que convert_image_file().
    """
    from PIL import Image

    raw_path = dst_raw565 if dst_raw565 is not None else src_png.with_suffix(".raw565")

    with _open_image_tolerant(src_png) as img:
        img = img.convert("RGBA")
        rgb_img = _fit_logo_rgb(img)
        raw_bytes = rgb_img.tobytes()  # row-major

        # Écrire dans le sous-dossier alphabétique (sauf _defaults)
        sub_raw_path = _alpha_subdir_if_needed(raw_path)

        with open(sub_raw_path, "wb") as f:
            f.write(_rgb_to_raw565_marked(raw_bytes))

    return sub_raw_path


def _detect_background_color(img_rgba) -> tuple[int, int, int]:
    """
    Detecte la couleur de fond par mediane sur des blocs aux 4 coins de
    l'image -- ne suppose JAMAIS un fond sombre (repond a la question
    reelle "quelle est la couleur de fond, sombre ou pas" plutot que de
    forcer du noir comme convert_png_to_raw565_only()).
    """
    w, h = img_rgba.size
    n = min(4, w, h)
    px = img_rgba.load()
    samples: list[tuple[int, int, int]] = []
    for cx, cy in ((0, 0), (w - n, 0), (0, h - n), (w - n, h - n)):
        for x in range(cx, cx + n):
            for y in range(cy, cy + n):
                r, g, b, a = px[x, y]
                if a > 0:
                    samples.append((r, g, b))
    if not samples:
        return (0, 0, 0)
    rs = sorted(s[0] for s in samples)
    gs = sorted(s[1] for s in samples)
    bs = sorted(s[2] for s in samples)
    mid = len(samples) // 2
    return (rs[mid], gs[mid], bs[mid])


def _flatten_background_noise(img_rgba, bg_color: tuple[int, int, int], threshold: float = 24.0):
    """
    Aplatit en couleur de fond EXACTE tout pixel opaque dont la distance
    couleur a bg_color est sous threshold -- retire le bruit
    d'antialiasing colore residuel autour d'un fond cense etre uni, sans
    toucher aux details nets (contraste eleve avec le fond).
    """
    img = img_rgba.copy()
    px = img.load()
    w, h = img.size
    br, bgn, bb = bg_color
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a == 0:
                continue
            dist = ((r - br) ** 2 + (g - bgn) ** 2 + (b - bb) ** 2) ** 0.5
            if dist < threshold:
                px[x, y] = (br, bgn, bb, a)
    return img


def _pixel_perfect_fit_dims(orig_w: int, orig_h: int, target_w: int, target_h: int):
    """
    Dimensions "fit" a echelle ENTIERE (jamais de redimensionnement
    fractionnaire) : agrandissement -> facteur entier (NEAREST, aucun
    flou), reduction -> diviseur entier (BOX, moyenne les blocs de pixels
    au lieu du LANCZOS fractionnaire de convert_png_to_raw565_only()).
    Reimplementation pure Python du mode "fit" de
    DMDEngine._pixel_perfect_dims() (project dmd_gif_converter).
    """
    import math

    from PIL import Image

    if orig_w <= target_w and orig_h <= target_h:
        factor = max(1, min(target_w // orig_w, target_h // orig_h))
        return orig_w * factor, orig_h * factor, Image.NEAREST

    divisor = max(1, math.ceil(max(orig_w / target_w, orig_h / target_h)))
    new_w = max(1, orig_w // divisor)
    new_h = max(1, orig_h // divisor)
    return new_w, new_h, Image.BOX


def convert_png_to_raw565_cleaned(src_png: Path, dst_raw565=None, background_threshold: float = 24.0) -> Path:
    """
    Variante "nettoyee" de convert_png_to_raw565_only(), reservee a
    l'image de secours (_defaults) : redimensionnement pixel-perfect
    (_pixel_perfect_fit_dims) + aplatissement du bruit de fond
    (_flatten_background_noise) sur un canvas de letterbox rempli de la
    couleur de fond DETECTEE (pas force en noir). Perimetre volontairement
    limite a l'image de secours -- convert_png_to_raw565_only() reste
    inchangee et utilisee partout ailleurs (visuels ROM).
    """
    from PIL import Image

    raw_path = dst_raw565 if dst_raw565 is not None else src_png.with_suffix(".raw565")

    with _open_image_tolerant(src_png) as img:
        img = img.convert("RGBA")
        orig_w, orig_h = img.size

        bg_color = _detect_background_color(img)
        if max(bg_color) <= 32:
            # fond (quasi) noir = cas des visuels de la dalle : moteur de conversion des logos (2026-10-20), pleine largeur et net, au lieu du diviseur
            # entier qui rapetissait l'image ; le bruit de fond residuel est aplati comme avant
            rgb_img = _flatten_background_noise(_fit_logo_rgb(img).convert("RGBA"), (0, 0, 0), background_threshold).convert("RGB")
        else:
            new_w, new_h, resample = _pixel_perfect_fit_dims(orig_w, orig_h, TARGET_W, TARGET_H)
            resized = img.resize((new_w, new_h), resample)
            cleaned = _flatten_background_noise(resized, bg_color, background_threshold)

            canvas = Image.new("RGBA", (TARGET_W, TARGET_H), (*bg_color, 255))
            offset_x = (TARGET_W - new_w) // 2
            offset_y = (TARGET_H - new_h) // 2
            canvas.paste(cleaned, (offset_x, offset_y), cleaned)

            rgb_img = canvas.convert("RGB")
        raw_bytes = rgb_img.tobytes()  # row-major

        sub_raw_path = _alpha_subdir_if_needed(raw_path)
        with open(sub_raw_path, "wb") as f:
            f.write(_rgb_to_raw565_marked(raw_bytes))

    return sub_raw_path


def set_default_fallback_image(src_image: Path, sd_dir: Path) -> Path:
    """
    Convertit src_image (PNG ou autre format lisible par Pillow) en
    systems/_defaults/default.raw565 dans sd_dir -- l'image de secours que
    le firmware affiche quand aucun visuel specifique n'est trouve
    (chemin code en dur cote firmware : /systems/_defaults/default.raw565).

    Utilise convert_png_to_raw565_cleaned() (pixel-perfect + aplatissement
    du bruit de fond) plutot que convert_png_to_raw565_only() -- couvre a
    la fois les visuels bundles ET toute image personnalisee choisie par
    l'utilisateur (meme fonction dans les 2 cas). Le dossier "_defaults"
    reste exclu du bucketing alphabetique par _alpha_subdir_if_needed(),
    donc le chemin de sortie n'est jamais modifie/deplace.
    """
    dst = sd_dir / "systems" / "_defaults" / "default.raw565"
    dst.parent.mkdir(parents=True, exist_ok=True)
    return convert_png_to_raw565_cleaned(Path(src_image), dst)


def convert_gif_to_raw565pack_meta(
    gif_path: Path, dst_raw565pack=None, dst_meta=None
) -> None:
    """
    Génère un pack unique:
      - NAME.raw565pack : frames RGB565 concaténées (frame0, frame1, ...)
      - NAME.meta        : suite uint16 little-endian = delay_ms par frame

    Important: on fait un "centrage + redimensionnement" identique aux PNG
    sur un canvas 128x32. Le timing est conservé via frame.info['duration'].
    """
    from PIL import Image, ImageSequence

    raw_pack_path = (
        dst_raw565pack
        if dst_raw565pack is not None
        else gif_path.with_suffix(".raw565pack")
    )
    meta_path = dst_meta if dst_meta is not None else gif_path.with_suffix(".meta")

    frame_bytes = TARGET_W * TARGET_H * 2  # 128*32*2 = 8192

    with Image.open(gif_path) as im:
        im.seek(0)

        # Ouvre en écriture; on reconstruit à chaque conversion.
        # Sous-dossier alphabétique (sauf _defaults)
        sub_raw_pack_path = _alpha_subdir_if_needed(raw_pack_path)
        sub_meta_path = _alpha_subdir_if_needed(meta_path)

        with open(sub_raw_pack_path, "wb") as pack_f, open(
            sub_meta_path, "wb"
        ) as meta_f:
            for frame in ImageSequence.Iterator(im):
                # Frame -> canvas 128x32
                frame_rgba = frame.convert("RGBA")
                orig_w, orig_h = frame_rgba.size

                ratio = min(TARGET_W / orig_w, TARGET_H / orig_h)
                new_w = max(1, int(orig_w * ratio))
                new_h = max(1, int(orig_h * ratio))

                resized = frame_rgba.resize((new_w, new_h), Image.LANCZOS)
                canvas = Image.new("RGBA", (TARGET_W, TARGET_H), (0, 0, 0, 255))
                offset_x = (TARGET_W - new_w) // 2
                offset_y = (TARGET_H - new_h) // 2
                canvas.paste(resized, (offset_x, offset_y), resized)

                rgb_img = canvas.convert("RGB")
                raw_bytes = rgb_img.tobytes()

                pack_f.write(_rgb_to_raw565_marked(raw_bytes))

                # delay_ms per frame (fallback = durée globale GIF)
                fallback_ms = im.info.get("duration", 50)
                try:
                    fallback_ms = int(fallback_ms)
                except Exception:
                    fallback_ms = 10
                if fallback_ms <= 0:
                    fallback_ms = 10
                if fallback_ms > 0xFFFF:
                    fallback_ms = 0xFFFF

                delay_ms = frame.info.get("duration", fallback_ms)
                try:
                    delay_ms = int(delay_ms)
                except Exception:
                    delay_ms = fallback_ms
                if delay_ms <= 0:
                    delay_ms = fallback_ms
                if delay_ms > 0xFFFF:
                    delay_ms = 0xFFFF

                meta_f.write(struct.pack("<H", delay_ms))


def open_folder_in_explorer(folder: Path) -> None:
    try:
        folder = folder.resolve()
    except Exception:
        folder = folder

    try:
        if os.name == "nt":
            os.startfile(str(folder))  # type: ignore[attr-defined]
            return
    except Exception:
        pass

    # fallback (non-Windows)
    try:
        import subprocess

        subprocess.Popen(["xdg-open", str(folder)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)  # type: ignore[call-arg]
    except Exception:
        pass


def popup_confirm_before_conversion(out_dir: Path) -> bool:
    """
    Popup Tkinter (bloquant) :
      - Continuer -> True
      - Explorer -> ouvre out_dir
      - X -> False
    Si Tkinter échoue, on retourne True (fallback).
    """
    try:
        import tkinter as tk
    except Exception:
        return True

    ok_holder = {"ok": False}

    root = tk.Tk()
    root.title(tr("popup_conv_title"))
    root.resizable(False, False)

    # Message
    msg = tk.Label(
        root,
        text=tr("popup_conv_msg")(str(out_dir)),
        justify="left",
        padx=14,
        pady=12,
    )
    msg.pack()

    buttons = tk.Frame(root, padx=10, pady=10)
    buttons.pack()

    def on_explore():
        open_folder_in_explorer(out_dir)

    def on_continue():
        ok_holder["ok"] = True
        root.destroy()

    def on_close():
        root.destroy()

    explore_btn = tk.Button(
        buttons, text=tr("popup_conv_explore"), width=18, command=on_explore
    )
    explore_btn.grid(row=0, column=0, padx=8, pady=6)

    cont_btn = tk.Button(buttons, text=tr("popup_conv_continue"), width=18, command=on_continue)
    cont_btn.grid(row=0, column=1, padx=8, pady=6)

    root.protocol("WM_DELETE_WINDOW", on_close)
    root.mainloop()
    return bool(ok_holder["ok"])


def run_conversion(
    systems_dir: Path,
    progress_cb=None,
    listen_keyboard: bool = True,
    output_dir: Path | None = None,
    system_names=None,
):
    if not PIL_AVAILABLE:
        print(tr("conv_no_pillow"))
        return

    print(tr("conv_png_only"))

    png_files = list(systems_dir.rglob("*.png"))
    gif_files = list(systems_dir.rglob("*.gif"))

    if system_names is not None:
        wanted = set(system_names)

        def system_key(p: Path) -> str:
            rel = p.relative_to(systems_dir)
            # Cas "images directement dans systems_dir" => rel.parts == (filename,)
            # On mappe alors le "système" vers systems_dir.name.
            if len(rel.parts) <= 1:
                return systems_dir.name
            return rel.parts[0]

        png_files = [p for p in png_files if system_key(p) in wanted]
        gif_files = [p for p in gif_files if system_key(p) in wanted]
    total_png = len(png_files)
    total_gif = len(gif_files)
    total = total_png + total_gif
    done = errors = 0

    # Assure que l'UI passe en "Conversion" même si total == 0
    if progress_cb is not None:
        progress_cb(
            "conversion",
            0,
            max(total, 1),
            tr("progress_conv_idle") if total == 0 else tr("progress_conv_running"),
        )

    if gif_files:
        print(f"   🎞️  {len(gif_files)} {tr('conv_gif_info')}")
    print(f"   🖼️  {total_png} {tr('conv_png_count')}")
    print(tr("pause_hint"))
    sep("─")

    PAUSE.start(listen_keyboard=listen_keyboard)

    def _one(src):
        # On convertit aussi les PNG dans _defaults/ pour générer leur raw565.
        # (Sinon le firmware peut afficher le PNG mais pas le mask lors du fallback raw.)
        if output_dir is None:
            convert_image_file(src, src)
        else:
            rel = src.relative_to(systems_dir)
            dst_png = output_dir / rel
            dst_png.parent.mkdir(parents=True, exist_ok=True)
            convert_image_file(src, dst_png)

    def _report(i, src, err):
        nonlocal done, errors
        if progress_cb is not None:
            # Envoi : system|filename (pour que la GUI affiche system en ligne 1,
            # et le filename tronqué en ligne 2 sans pousser la mise en page)
            progress_cb("conversion", i, total, f"{src.parent.name}|{src.name}")
        if err is None:
            done += 1
            print(f"   {i:5d}/{total} ✅ {src.relative_to(systems_dir)}")
        else:
            errors += 1
            print(f"   {i:5d}/{total} ❌ {src.relative_to(systems_dir)} — {err}")

    _convert_parallel(png_files, _one, _report)

    # GIF -> raw565pack + meta (timing via frame duration)
    gif_done = 0
    gif_errors = 0
    if gif_files and not PAUSE.should_stop():
        print(tr("conv_gif_converted")(len(gif_files)))
        for j, gif_src in enumerate(gif_files, 1):
            PAUSE.wait_if_paused()
            if PAUSE.should_stop() or PAUSE.should_skip():
                break

            if progress_cb is not None:
                progress_cb(
                    "conversion",
                    total_png + j,
                    max(total, 1),
                    f"{gif_src.parent.name}|{gif_src.name}",
                )

            try:
                convert_gif_to_raw565pack_meta(gif_src)
                gif_done += 1
                print(
                    f"   {j:5d}/{len(gif_files)} ✅ {gif_src.relative_to(systems_dir)}"
                )
            except Exception as e:
                gif_errors += 1
                errors += 1
                print(
                    f"   {j:5d}/{len(gif_files)} ❌ {gif_src.relative_to(systems_dir)} — {e}"
                )

    PAUSE.stop()

    sep("─")
    print(
        f"✅ {done} {tr('conv_summary_done')} | "
        f"❌ {errors} {tr('conv_summary_err')} | "
        f"🎞️  {gif_done} {tr('conv_summary_gif')}"
    )


def run_conversion_raw_only(
    systems_dir: Path,
    progress_cb=None,
    listen_keyboard: bool = True,
    output_dir=None,
    system_names=None,
):
    """
    Conversion raw-only :
      - PNG  -> *.raw565 (sans ré-écrire les PNG)
      - GIF  -> *.raw565pack + *.meta (timing via duration frame)
    """
    if not PIL_AVAILABLE:
        print(tr("conv_no_pillow"))
        return 0

    png_files = list(systems_dir.rglob("*.png"))
    gif_files = list(systems_dir.rglob("*.gif"))

    # v54 : une image posee directement dans systems_dir (dossier choisi = un
    # seul "systeme", voir _find_systems_images cote GUI) appartient au systeme
    # systems_dir.name, comme dans run_conversion() (Mode 5).
    def _out_rel(p: Path) -> Path:
        rel = p.relative_to(systems_dir)
        if len(rel.parts) <= 1:
            return Path(systems_dir.name) / rel
        return rel

    if system_names is not None:
        wanted = set(system_names)
        png_files = [p for p in png_files if _out_rel(p).parts[0] in wanted]
        gif_files = [p for p in gif_files if _out_rel(p).parts[0] in wanted]
    total_png = len(png_files)
    total_gif = len(gif_files)
    total = total_png + total_gif
    done = errors = 0

    if progress_cb is not None:
        progress_cb(
            "conversion",
            0,
            max(total, 1),
            tr("progress_conv_idle") if total == 0 else tr("progress_conv_raw_running"),
        )

    print(f"\n   🖼️  {total_png} {tr('conv_png_count')}")
    if gif_files:
        print(f"   🎞️  {total_gif} {tr('conv_gif_info')} (pack/meta)")
    print(tr("pause_hint"))
    sep("─")

    PAUSE.start(listen_keyboard=listen_keyboard)

    def _one(src):
        if output_dir is None:
            convert_png_to_raw565_only(src)
        else:
            dst_png = output_dir / _out_rel(src)
            dst_png.parent.mkdir(parents=True, exist_ok=True)
            convert_png_to_raw565_only(src, dst_raw565=dst_png.with_suffix(".raw565"))

    def _report(i, src, err):
        nonlocal done, errors
        if progress_cb is not None:
            progress_cb("conversion", i, max(total, 1), f"{src.parent.name}|{src.name}")
        if err is None:
            done += 1
            print(f"   {i:5d}/{total} ✅ {src.relative_to(systems_dir)}")
        else:
            errors += 1
            print(f"   {i:5d}/{total} ❌ {src.relative_to(systems_dir)} — {err}")

    _convert_parallel(png_files, _one, _report)

    gif_done = 0
    if gif_files and not PAUSE.should_stop():
        print(tr("conv_gif_converted")(len(gif_files)))
        for j, gif_src in enumerate(gif_files, 1):
            PAUSE.wait_if_paused()
            if PAUSE.should_stop() or PAUSE.should_skip():
                break

            if progress_cb is not None:
                progress_cb(
                    "conversion",
                    total_png + j,
                    max(total, 1),
                    f"{gif_src.parent.name}|{gif_src.name}",
                )

            try:
                if output_dir is None:
                    convert_gif_to_raw565pack_meta(gif_src)
                else:
                    dst_png = output_dir / _out_rel(gif_src)
                    dst_png.parent.mkdir(parents=True, exist_ok=True)
                    convert_gif_to_raw565pack_meta(
                        gif_src,
                        dst_raw565pack=dst_png.with_suffix(".raw565pack"),
                        dst_meta=dst_png.with_suffix(".meta"),
                    )
                gif_done += 1
                print(
                    f"   {j:5d}/{len(gif_files)} ✅ {gif_src.relative_to(systems_dir)}"
                )
            except Exception as e:
                errors += 1
                print(
                    f"   {j:5d}/{len(gif_files)} ❌ {gif_src.relative_to(systems_dir)} — {e}"
                )

    PAUSE.stop()

    sep("─")
    print(
        f"✅ {done} {tr('conv_summary_done')} | "
        f"❌ {errors} {tr('conv_summary_err')} | "
        f"🎞️  {gif_done} {tr('conv_summary_gif')}"
    )
    return errors


# ─────────────────────────────────────────────────────────────────────────────
#  BUILD GAMES CACHE — index bigramme 702 entrees
#
#  Structure de l'index par systeme : 702 x 4 bytes (offsets absolus)
#  Index 0       = '#'  (chiffres, tirets, etc.)
#  Index 1       = 'A'  (jeux commencant par A + caractere non-lettre)
#  Index 2..27   = 'AA'..'AZ'
#  Index 28      = 'B'
#  Index 29..54  = 'BA'..'BZ'
#  ...
#  Index 703     = 'Z'
#  Total         = 1 + 26 * 27 = 703  (indices 0..702)
# ─────────────────────────────────────────────────────────────────────────────

NB_IDX = 703  # nombre total d'entrees dans la table bigramme


def bigram_index(name):
    """
    Calcule l'index bigramme (0..702) pour un nom de jeu.
    - Commence par non-lettre  -> 0  (#)
    - Commence par A seul (ex: "a1")   -> 1
    - Commence par AA..AZ      -> 2..27
    - Commence par B seul      -> 28
    - etc.
    """
    if not name:
        return 0
    c1 = name[0].upper()
    if not c1.isalpha():
        return 0  # '#'
    i1 = ord(c1) - ord("A")  # 0..25
    base = 1 + i1 * 27  # base pour la lettre c1

    if len(name) < 2:
        return base  # lettre seule

    c2 = name[1].upper()
    if not c2.isalpha():
        return base  # lettre seule (2eme char non-lettre)

    i2 = ord(c2) - ord("A")  # 0..25
    return base + i2 + 1  # base + 1..26


def collect_games_for_folder(systems_dir: Path, folder: str):
    """
    Collecte les jeux pour un dossier image specifique.
    folder = "" pour la racine du systeme,
    folder = "" pour la racine du système (pas de sous-dossier).
    Retourne un dict { sysname: defaultdict(list) }
    """
    result = {}
    for sysname in sorted(os.listdir(systems_dir)):
        syspath = systems_dir / sysname
        if not syspath.is_dir() or sysname.lower() == "_defaults":
            continue

        if folder:
            scan_dir = syspath / folder
            if not scan_dir.exists() or not scan_dir.is_dir():
                continue
            scan_dirs = [scan_dir]
        else:
            scan_dirs = [syspath]

        games = {}
        try:
            for scan_dir in scan_dirs:
                # Parcours récursif des sous-dossiers (A-Z, #, etc.)
                for fpath in scan_dir.rglob("*"):
                    if not fpath.is_file():
                        continue
                    fname = fpath.name
                    name, ext = os.path.splitext(fname)
                    ext = ext.lower()
                    if ext not in EXTENSIONS_CACHE:
                        continue
                    ftype = EXTENSIONS_CACHE[ext]
                    key = name.lower()
                    if key not in games or ftype == 0x67:
                        games[key] = (name, ftype)
        except PermissionError:
            continue

        if not games:
            continue

        by_idx = defaultdict(list)
        for key in sorted(games.keys()):
            _orig, ftype = games[key]
            by_idx[bigram_index(key)].append((key, ftype))

        result[sysname] = by_idx

    return result


def _write_cache_binary(data: dict, output_path: Path, lower: bool = True):
    """Ecrit un games_cache.bin avec index bigramme 702 entrees.
    lower=False : noms ecrits tels quels (mise a jour d'un cache existant : les consoles non touchees doivent rester identiques)."""
    total_systems = len(data)
    total_games = sum(len(gl) for by_idx in data.values() for gl in by_idx.values())

    if total_systems == 0:
        print(tr("cache_no_sys"))
        return 0, 0

    HEADER_SIZE = 4 + total_systems * 36
    data_buf = bytearray()
    sys_offsets = {}

    for sysname, by_idx in data.items():
        sys_offsets[sysname] = len(data_buf)
        letter_table_pos = len(data_buf)
        data_buf += b"\x00" * (NB_IDX * 4)

        idx_offsets = [0] * NB_IDX
        for li in range(NB_IDX):
            games = by_idx.get(li, [])
            if not games:
                continue
            idx_offsets[li] = HEADER_SIZE + len(data_buf)
            for gamename, gtype in games:
                name_bytes = (gamename.lower() if lower else gamename).encode("utf-8") + b"\x00"
                data_buf += bytes([gtype]) + name_bytes

        for li in range(NB_IDX):
            pos = letter_table_pos + li * 4
            data_buf[pos : pos + 4] = struct.pack("<I", idx_offsets[li])

    output_path.parent.mkdir(parents=True, exist_ok=True)   # mode 6 / 7 lance seul : le dossier de travail peut ne pas exister
    with open(output_path, "wb") as f:
        f.write(struct.pack("<I", total_systems))
        for sysname in data.keys():
            name_b = sysname.encode("utf-8")[:31].ljust(32, b"\x00")
            offset = HEADER_SIZE + sys_offsets[sysname]
            f.write(name_b)
            f.write(struct.pack("<I", offset))
        f.write(data_buf)

    size_kb = os.path.getsize(output_path) / 1024
    print(f"[OK] {output_path}")
    print(
        f"     {total_systems} {tr('cache_found_sys')} {total_games} {tr('cache_found_games')} | {size_kb:.1f} {tr('cache_size')}"
    )
    return total_systems, total_games


def build_cache(systems_dir: Path, output_dir: Path, progress_cb=None):
    """
    Genere UN SEUL games_cache.bin contenant toutes les images
    de tous les systemes, y compris celles dans les sous-dossiers
    alphabetiques (#, A..Z). Les fichiers images sont trouves
    recursivement dans chaque dossier systeme.
    """
    print(f"{tr('cache_scan')}{systems_dir}")

    data: dict[str, dict[int, list[tuple[str, int]]]] = {}
    total_files = 0

    for sysname in os.listdir(systems_dir):
        PAUSE.wait_if_paused()
        if PAUSE.should_stop() or PAUSE.should_skip():
            break
        syspath = systems_dir / sysname
        if not syspath.is_dir() or sysname.lower() == "_defaults":
            continue

        by_idx: dict[int, list[tuple[str, int]]] = {}
        # Parcours recursif pour trouver toutes les images (dans #, A..Z ou racine)
        for ext, code in EXTENSIONS_CACHE.items():
            for f in syspath.rglob(f"*{ext}"):
                try:
                    fs = f.stat()
                    stem = f.stem
                    # Index bigramme compatible avec _write_cache_binary (NB_IDX=703)
                    li = _calc_bigram_idx(stem)
                    by_idx.setdefault(li, []).append((stem, code))
                    total_files += 1
                except OSError:
                    pass

        if by_idx:
            data[sysname] = by_idx

        if progress_cb is not None:
            progress_cb("cache", len(data), 1, sysname)

    if not data:
        print(tr("cache_no_sys"))
        return []

    total_sys = len(data)
    output_path = output_dir / "games_cache.bin"
    print(tr("cache_build_header")(total_sys, total_files))
    nb_sys, nb_games = _write_cache_binary(data, output_path)

    print(tr("cache_build_done")(output_path.name, nb_sys, nb_games))
    return [(output_path, nb_sys, nb_games)]


def _ask_roms_and_config():
    """Boucle commune : demande roms + sélection systèmes.
    Depuis la MAJ Recalbox, la config image est fixe : balise <logo> -> racine du système.
    Retourne (roms_root, tag_configs, selected_systems) ou (None, None, None)."""
    while True:
        print(tr("ext_roms_where"))
        sep("─")
        roms_root = ask_path()
        if roms_root is None:
            return None, None, None
        print(f"{tr('roms_ok')}{roms_root}")

        selected_systems = ask_system_selection(roms_root)
        if selected_systems is None:
            print(tr("back_roms"))
            continue

        tag_configs = ask_extraction_config()  # retourne toujours [("logo", "")]
        return roms_root, tag_configs, selected_systems


def _write_log(log_file, roms_root, grand):
    log_file.write(tr("ext_log_header"))
    log_file.write(f"{tr('ext_log_source')}{roms_root}\n\n")
    log_file.write(tr("ext_log_summary"))
    log_file.write(f"{tr('ext_log_games')}{grand['games']}\n")
    log_file.write(f"{tr('ext_log_copied')}{grand['copied']}\n")
    log_file.write(f"{tr('ext_log_skipped')}{grand['skipped']}\n")
    log_file.write(f"{tr('ext_log_missing')}{grand['missing']}\n")


def mode_full(sd_dir: Path):
    title(tr("mode1_title"))
    prepare_sd_card(sd_dir)
    # Meme langue que l'outil, transmise au DMD via config.ini -- pour que le
    # premier lancement se fasse deja dans la langue de l'utilisateur (page
    # AP + bannieres ecran), sans ressaisie manuelle. Uniquement en Mode 1
    # (pipeline complet "premier lancement"), pas dans les autres modes.
    write_dmd_language(sd_dir, CURRENT_LANG)

    # ── Installation/mise a jour des scripts Recalbox ───────────────────────
    # Deplacee en tout premier (avant extraction/téléchargement/conversion) :
    # le script marquee est indispensable au bon fonctionnement de
    # l'appareil, pas juste une option -- autant tenter cette etape tant que
    # l'utilisateur est encore devant son ecran plutot que de l'enterrer en
    # fin de pipeline. Detection auto ("RECALBOX") en priorite, sinon repli
    # sur la derniere cible enregistree (Mode 9). Si aucune des deux ne
    # donne de resultat, message explicite (pas juste un skip silencieux) :
    # l'utilisateur peut relancer plus tard via le Mode 9 dedie.
    recalbox_target = detect_recalbox_share() or (split_recalbox_ips(prefs.get("recalbox_ip")) or [""])[0]
    if recalbox_target:
        print(tr("mode1_scripts_phase"))
        download_recalbox_scripts(recalbox_target, listen_keyboard=True)
        # v50 -- .hi hi-score (jamais d'ecrasement), voir install_hiscore_files()
        install_hiscore_files(recalbox_target)
    else:
        print(tr("mode1_scripts_skip"))

    systems_out = sd_dir / "systems"
    systems_out.mkdir(parents=True, exist_ok=True)

    roms_root, tag_configs, selected_systems = _ask_roms_and_config()
    if roms_root is None:
        print(tr("back_main"))
        return

    sep("─")
    print(f"\n{tr('ext_title')}")
    log_path = sd_dir / "images_manquantes.txt"
    with open(log_path, "w", encoding="utf-8") as log_file:
        grand, _ = run_extraction(
            roms_root, systems_out, tag_configs, log_file, selected_systems
        )
        _write_log(log_file, roms_root, grand)

    sep("─")
    if PAUSE.should_stop():
        sep()
        print(tr("done"))
        print(tr("pause_stopping"))
        return

    # ── Téléchargement _defaults depuis GitHub (AVANT la conversion) ────────
    print(tr("mode1_dl_phase"))
    download_defaults(sd_dir)

    # v93 -- fonds d'image des widgets + paquet de pages web du firmware >= 4.04 (le DMD les telecharge sinon lui-meme au demarrage)
    print(tr("mode1_assets_phase"))
    _wa_ch = target_channel()      # v107 : ressources (fonds, paquet de pages) du canal du DMD VISE, pas du canal du build du toolkit
    if _wa_ch != ACTIVE_CHANNEL:
        print(f"[MODE 1] ressources du canal {_wa_ch.upper()} (canal du DMD vise ; ce toolkit est {ACTIVE_CHANNEL.upper()})")
    _wa_man = fetch_update_manifest(channel=_wa_ch)
    if not widget_assets_plan(_wa_man):
        print(tr("mode1_assets_offline"))
    else:
        _wa_done, _wa_skip, _wa_fail = install_widget_assets(sd_dir, manifest=_wa_man, base=widget_assets_base(_wa_ch))
        print(tr("mode1_assets_res")(len(_wa_done), len(_wa_skip), len(_wa_fail)))

    sep("─")
    if PAUSE.should_stop():
        sep()
        print(tr("done"))
        print(tr("pause_stopping"))
        return

    # ── Conversion raw565 (PNG et GIF) ──────────────────────────────────────
    print(f"\n{tr('conv_title')}")
    PAUSE.state = PAUSE.RUNNING
    conv_errors = run_conversion_raw_only(systems_out)

    # ── Suppression des .png et .gif après conversion réussie ──────────────
    removed_files = 0
    removed_errors = 0
    for ext in ("*.png", "*.gif"):
        for f in Path(systems_out).rglob(ext):
            raw565_path = f.parent / (
                f.stem + (".raw565" if f.suffix == ".png" else ".raw565pack")
            )
            if raw565_path.exists():
                try:
                    f.unlink()
                    removed_files += 1
                except Exception:
                    removed_errors += 1
    print(tr("mode1_removed_files")(removed_files))
    if removed_errors:
        print(tr("mode1_removed_errors")(removed_errors))

    sep("─")
    if PAUSE.should_stop():
        sep()
        print(tr("done"))
        print(tr("pause_stopping"))
        return
    print(f"\n{tr('cache_title')}")
    build_cache(systems_out, sd_dir)

    # ── Auto-génération systems_cache.dat ────────────────────────────────────
    sep("─")
    print(f"\n{tr('sysc_title')}")
    sysc_out = sd_dir / "systems_cache.dat"
    build_systems_cache(systems_out, sysc_out)

    sep()
    print(tr("done"))
    print(f"{tr('done_sd')}{sd_dir}")
    print(f"{tr('done_log')}{log_path}")
    if conv_errors > 0:
        print(tr("mode1_conv_errors")(conv_errors))
    print(f"\n   {tr('done_copy_sd')}")


def mode_extract_download_defaults_only(sd_dir: Path):
    """
    Nouveau mode 2 (intercalé):
      - Extraction gamelists (images)
      - Téléchargement GitHub de systems/_defaults
      - Rien d'autre (pas conversion, pas build cache, pas systems_cache.dat)
    """
    title(tr("mode2_title"))
    prepare_sd_card(sd_dir)

    systems_out = sd_dir / "systems"
    systems_out.mkdir(parents=True, exist_ok=True)

    roms_root, tag_configs, selected_systems = _ask_roms_and_config()
    if roms_root is None:
        print(tr("back_main"))
        return

    sep("─")
    print(f"\n{tr('ext_title')}")
    log_path = sd_dir / "images_manquantes.txt"
    with open(log_path, "w", encoding="utf-8") as log_file:
        grand, _ = run_extraction(
            roms_root,
            systems_out,
            tag_configs,
            log_file,
            selected_systems=selected_systems,
            listen_keyboard=True,
        )
        _write_log(log_file, roms_root, grand)

    if PAUSE.should_stop():
        sep()
        print(tr("done"))
        print(tr("pause_stopping"))
        return

    # Téléchargement _defaults uniquement (GitHub)
    sep("─")
    download_defaults(sd_dir)

    sep()
    print(tr("done"))
    print(f"{tr('done_sd')}{sd_dir}")
    print(f"{tr('done_log')}{log_path}")
    print(f"\n   {tr('mode2_no_other_step')}")
    print(f"\n   {tr('mode2_copy_hint')}")


def mode_extract_only(sd_dir: Path):
    title(tr("mode3_title"))
    prepare_sd_card(sd_dir)
    systems_out = sd_dir / "systems"
    systems_out.mkdir(parents=True, exist_ok=True)

    roms_root, tag_configs, selected_systems = _ask_roms_and_config()
    if roms_root is None:
        print(tr("back_main"))
        return

    log_path = sd_dir / "images_manquantes.txt"
    with open(log_path, "w", encoding="utf-8") as log_file:
        # Mode 3 = images brutes pour DMD GIF Creator : jamais de cartes texte (elles seraient converties comme de vraies images)
        grand, _ = run_extraction(
            roms_root, systems_out, tag_configs, log_file, selected_systems, text_cards=False
        )
        _write_log(log_file, roms_root, grand)

    sep()
    print(tr("done"))
    print(f"{tr('done_extracted')}{systems_out}")
    print(f"{tr('done_log2')}{log_path}")


def mode_convert_only(sd_dir: Path):
    title(tr("mode4_title"))

    if not PIL_AVAILABLE:
        print(tr("conv_no_pillow"))
        return

    print(tr("conv_src_where"))
    sep("─")
    src_dir = ask_path()
    if src_dir is None:
        print(tr("back_main"))
        return
    print(f"{tr('src_ok')}{src_dir}")

    run_conversion_raw_only(src_dir)

    sep()
    print(tr("done"))
    print(f"{tr('done_converted')}{src_dir}")


def mode_convert_128_only(sd_dir: Path):
    title(tr("mode5_title"))

    if not PIL_AVAILABLE:
        print(tr("conv_no_pillow"))
        return

    print(tr("conv_src_where"))
    sep("─")
    src_dir = ask_path()
    if src_dir is None:
        print(tr("back_main"))
        return
    print(f"{tr('src_ok')}{src_dir}")

    run_conversion(src_dir)

    sep()
    print(tr("done"))
    print(f"{tr('done_converted')}{src_dir}")


def mode_cache_only(sd_dir: Path):
    title(tr("mode5_title"))

    default_systems = sd_dir / "systems"
    if default_systems.exists():
        print(f"{tr('cache_sys_detected')}{default_systems}")
        if ask_yes_no(tr("cache_sys_use")):
            systems_dir = default_systems
        else:
            print(tr("cache_sys_where"))
            sep("─")
            systems_dir = ask_path()
            if systems_dir is None:
                print(tr("back_main"))
                return
    else:
        print(f"{tr('cache_sys_missing')}{sd_dir}")
        print(tr("cache_sys_where"))
        sep("─")
        systems_dir = ask_path()
        if systems_dir is None:
            print(tr("back_main"))
            return

    sd_dir.mkdir(parents=True, exist_ok=True)
    generated = build_cache(systems_dir, sd_dir)

    sep()
    print(tr("done"))
    if generated:
        print(tr("done_cache_files"))
        for path, nb_sys, nb_games in generated:
            print(tr("cache_file_line")(path, nb_sys, nb_games))
        print(f"\n   {tr('done_copy_cache')}")
    return [path for path, _, _ in generated] if generated else []


def _describe_github_api_error(e: Exception) -> tuple:
    """
    Message utilisateur pour un echec d'appel a l'API Contents GitHub
    (api.github.com -- LISTING des dossiers, PAS raw.githubusercontent.com
    qui sert les fichiers eux-memes et n'a pas ce quota). Detecte
    specifiquement le quota horaire (60 requetes/heure sans
    authentification -- reellement rencontre en test le 2026-08-04 a
    force d'appels repetes) via l'en-tete HTTP "X-RateLimit-Remaining"
    de la reponse 403, et indique l'heure LOCALE exacte de
    reinitialisation ("X-RateLimit-Reset", timestamp Unix) plutot qu'un
    message d'erreur brut peu actionnable.

    Retourne (est_rate_limit: bool, detail: str) -- detail est soit
    l'heure formattee HH:MM (si rate-limit detecte, a injecter dans
    tr("github_rate_limit_msg")), soit str(e) tel quel sinon (a injecter
    dans le message d'erreur generique habituel de l'appelant).
    """
    import urllib.error
    import datetime

    if isinstance(e, urllib.error.HTTPError) and e.code == 403:
        remaining = e.headers.get("X-RateLimit-Remaining")
        reset_ts = e.headers.get("X-RateLimit-Reset")
        if remaining == "0" and reset_ts:
            try:
                reset_dt = datetime.datetime.fromtimestamp(int(reset_ts))
                return True, reset_dt.strftime("%H:%M")
            except (ValueError, OSError, OverflowError):
                pass
    return False, str(e)


# ─────────────────────────────────────────────────────────────────────────────
#  TÉLÉCHARGEMENT PARALLÈLE (utilitaire partagé download_defaults()/download_gif_pack())
# ─────────────────────────────────────────────────────────────────────────────

_PARALLEL_DOWNLOAD_MAX_WORKERS = 16


def _parallel_download_batch(
    tasks: list,
    progress_cb,
    stage: str,
    skip_aborts: bool = True,
    max_workers: int = _PARALLEL_DOWNLOAD_MAX_WORKERS,
) -> tuple:
    """
    Telecharge une liste de fichiers EN PARALLELE
    (concurrent.futures.ThreadPoolExecutor) au lieu d'un par un --
    utilitaire partage par download_defaults()/download_gif_pack().

    Gain mesure en conditions reelles (2026-08-04, 600 fichiers du pack
    GIFs, ~94 Mo) : ~130s en sequentiel -> ~7-10s en parallele (16
    threads). Le cout dominant n'est PAS la bande passante mais la
    latence reseau (connexion HTTPS) repetee a chaque fichier, qui se
    chevauche au lieu de s'additionner des qu'on parallelise. Verifie a
    pleine echelle (600/600 fichiers reussis, 0 echec) : aucune
    limitation cote raw.githubusercontent.com meme a 16 requetes
    simultanees -- SEULE l'API Contents (api.github.com, utilisee pour
    LISTER les dossiers, jamais ici) a un vrai quota documente (60
    requetes/heure sans authentification), inchange par cette fonction.

    tasks : liste de tuples (raw_url, dst_path, label) -- deja filtree
    par l'appelant (fichiers a sauter selon overwrite_existing_files
    exclus en amont, jamais teste ici).

    PAUSE (wait_if_paused/should_stop/should_skip) verifiee UNE FOIS avant
    de lancer le lot entier (plus de sens de le refaire fichier par
    fichier : le lot entier se termine desormais en quelques secondes).
    skip_aborts : True -> should_skip() interrompt le lot (aucun fichier
    telecharge), comme should_stop() (download_defaults()) ; False ->
    should_skip() est traite comme une simple demande de reprise, le lot
    se telecharge quand meme (download_gif_pack(), comportement
    preexistant conserve tel quel).

    Retourne (nb_reussis, [labels_en_echec]). Pas d'impression individuelle
    par fichier ici (delegue a l'appelant, pour son propre tr()) -- avec
    des completions qui arrivent desormais dans un ordre non-sequentiel,
    un compte-rendu par fichier perd beaucoup de son interet et noierait
    les logs pour une operation qui dure maintenant quelques secondes.
    """
    import concurrent.futures as cf
    import socket
    import urllib.request

    total = len(tasks)
    if total == 0:
        return 0, []

    PAUSE.wait_if_paused()
    if PAUSE.should_stop() or (skip_aborts and PAUSE.should_skip()):
        return 0, [label for _u, _d, label in tasks]      # v137 : rien telecharge = tout manque
    if PAUSE.should_skip():
        PAUSE.request_resume()

    def _dl_one(item):
        raw_url, dst, label = item
        part = f"{dst}.{threading.get_ident()}.part"      # v137 : ecrit a cote puis renomme (arret / coupure = jamais de fichier tronque)
        try:
            # urlretrieve() n'a pas de parametre timeout direct -- il herite
            # du timeout socket par defaut du thread (None = bloque
            # indefiniment si la connexion traine/stall). Avec 16 threads en
            # parallele (_PARALLEL_DOWNLOAD_MAX_WORKERS), un seul fichier
            # lent bloquait tout son slot jusqu'a un eventuel timeout OS
            # (souvent plusieurs minutes) avant que le lot suivant ne
            # demarre -- symptome remonte : "16 par 16, plusieurs minutes
            # entre chaque lot". socket.setdefaulttimeout() est global au
            # PROCESSUS (pas par-thread) mais chaque thread du pool
            # l'applique des sa premiere connexion -- fixe une fois avant de
            # lancer le lot (voir plus bas) plutot que dans _dl_one().
            urllib.request.urlretrieve(raw_url, part)
            os.replace(part, dst)
            return True, label, None
        except Exception as e:
            try:
                os.unlink(part)
            except OSError:
                pass
            return False, label, str(e)

    done = 0
    pending = {}
    stopped = False
    # Timeout socket global au processus (par-thread, herite a la premiere
    # connexion) -- borne les connexions qui trainent au lieu de bloquer
    # indefiniment (voir commentaire dans _dl_one()). Restaure la valeur
    # precedente apres coup pour ne pas affecter le reste du programme
    # (ex: connexions SMB/SSH ailleurs, qui passent deja leur propre
    # timeout explicite et ne sont donc pas impactees, mais autant rester
    # prudent).
    _prev_timeout = socket.getdefaulttimeout()
    socket.setdefaulttimeout(20)
    ex = cf.ThreadPoolExecutor(max_workers=max_workers)
    try:
        futures = {ex.submit(_dl_one, item): item for item in tasks}
        pending = {fut: item[2] for fut, item in futures.items()}      # v137 : tout ce qui n'est pas CONFIRME reussi (echec, annule, inacheve) est manquant
        for i, fut in enumerate(cf.as_completed(futures), 1):
            ok, label, _err = fut.result()
            if ok:
                done += 1
                del pending[fut]
            if progress_cb:
                progress_cb(stage, i, total, label)
            if PAUSE.should_stop():
                stopped = True
                break
    finally:
        ex.shutdown(wait=not stopped, cancel_futures=stopped)
        socket.setdefaulttimeout(_prev_timeout)

    return done, list(pending.values())


def _report_missing(failed: list, key: str) -> None:
    """v137 : journal des fichiers manquants d'un lot ; apres un arret demande, une seule ligne (pas une par fichier jamais tente)."""
    if failed and (PAUSE.should_stop() or PAUSE.should_skip()):
        print(tr("dl_interrupted")(len(failed)))
        return
    for label in failed:
        print(tr(key)(label, "échec téléchargement"))


# ─────────────────────────────────────────────────────────────────────────────
#  TÉLÉCHARGEMENT _defaults DEPUIS GITHUB
# ─────────────────────────────────────────────────────────────────────────────

GITHUB_API_URL = "https://api.github.com/repos/shan-aya/RecalBoxDMD/contents/carte%20SD/systems/_defaults"
GITHUB_RAW_BASE = "https://raw.githubusercontent.com/shan-aya/RecalBoxDMD/main/carte%20SD/systems/_defaults"


def download_defaults(
    sd_dir: Path,
    progress_cb=None,
    listen_keyboard: bool = True,
    replace_existing=None,
    download_missing=None,
    overwrite_existing_files: bool = True,
    lang: str = "en",
):
    """
    Propose de télécharger _defaults/ depuis GitHub.
    - Si absent  → propose de télécharger
    - Si présent → propose de mettre à jour (remplace)
    - Dans les deux cas, l'utilisateur peut refuser

    overwrite_existing_files : si False, un fichier deja present dans
    _defaults/ est CONSERVE tel quel (pas retelecharge) -- SAUF
    "default.raw565", toujours ecrase (c'est le fichier que l'utilisateur
    peut personnaliser via set_default_fallback_image()/le bouton "Image de
    secours" ; on garantit qu'il refletera toujours le dernier choix
    applique, quel que soit ce reglage). Ne supprime plus tout le dossier
    (auparavant : shutil.rmtree) -- seuls les fichiers effectivement
    retelecharges sont ecrases, fichier par fichier.

    lang : "en" (defaut) / "fr" / "es" -- langue des images systemes/genres.
    Le jeu EN complet est TOUJOURS telecharge en premier (garantit un
    fallback pour tout systeme/genre, traduit ou non). Si lang != "en", les
    fichiers du sous-dossier GitHub systems/_defaults/<lang>/ sont ensuite
    telecharges par-dessus, a plat (memes noms), pour les seuls genres qui y
    existent -- ceux qui n'ont pas encore de traduction restent en EN.
    """
    import urllib.request
    import json

    defaults_dir = sd_dir / "systems" / "_defaults"
    exists = defaults_dir.exists() and any(defaults_dir.iterdir())

    sep("─")
    print(f"\n{tr('dl_title')}")
    sep("─")
    print(f"   ↪ defaults_dir = {defaults_dir}")
    print(f"   ↪ GITHUB_API_URL = {GITHUB_API_URL}")
    print(f"   ↪ GITHUB_RAW_BASE = {GITHUB_RAW_BASE}")

    # Si lancé depuis la GUI (listen_keyboard=False), on évite ask_yes_no()
    # et on s'appuie sur replace_existing/download_missing fournis.
    if exists:
        print(tr("dl_exists"))
        if replace_existing is None:
            if listen_keyboard:
                replace_existing = ask_yes_no(tr("dl_ask_update"))
            else:
                replace_existing = False  # safe default: ne pas effacer
        if not replace_existing:
            print(tr("dl_skip"))
            return
        print(tr("dl_replacing"))
        defaults_dir.mkdir(parents=True, exist_ok=True)
    else:
        print(tr("dl_missing"))
        if download_missing is None:
            if listen_keyboard:
                download_missing = ask_yes_no(tr("dl_ask_download"))
            else:
                download_missing = True  # GUI : on télécharge toujours (l'utilisateur a cliqué Démarrer)
        if not download_missing:
            print(tr("dl_skip"))
            return

        # (si on arrive ici: soit on remplace, soit il faut télécharger)
        defaults_dir.mkdir(parents=True, exist_ok=True)

    # Récupère la liste des fichiers via l'API GitHub
    try:
        req = urllib.request.Request(
            GITHUB_API_URL, headers={"User-Agent": "recalbox-toolkit"}
        )
        with urllib.request.urlopen(req, timeout=15) as resp:
            files = json.loads(resp.read().decode("utf-8"))
    except Exception as e:
        is_rl, detail = _describe_github_api_error(e)
        if is_rl:
            print(tr("github_rate_limit_msg")(detail))
        else:
            print(tr("dl_fail_api"))
            print(f"   {detail}")
        return

    # Filtre uniquement les fichiers image/resources (png, gif, raw565) +
    # .raw565pack/.meta : image de brouillage CRT du mode shuffle
    # (_shuffle.raw565pack + _shuffle.meta, seuls fichiers de ce type dans _defaults)
    media_files = [
        f
        for f in files
        if f.get("type") == "file"
        and Path(f["name"]).suffix.lower() in (".png", ".gif", ".raw565", ".raw565pack", ".meta")
    ]

    total = len(media_files)
    print(tr("dl_starting"))

    # Filtre overwrite/skip applique EN AMONT (une seule fois, avant le lot
    # parallele) -- rien d'autre ne cree ces fichiers entretemps, pas besoin
    # de le re-verifier fichier par fichier pendant le telechargement.
    # "default.raw565" est toujours retelecharge/ecrase (voir docstring) ;
    # les autres fichiers respectent le choix overwrite/skip de
    # l'utilisateur s'ils existent deja.
    tasks = []
    skipped = 0
    for f in media_files:
        fname = f["name"]
        dst = defaults_dir / fname
        if (
            not overwrite_existing_files
            and fname != "default.raw565"
            and dst.exists()
        ):
            skipped += 1
            continue
        raw_url = f"{GITHUB_RAW_BASE}/{urllib.request.quote(fname)}"
        tasks.append((raw_url, dst, fname))
    if skipped:
        print(f"   ⏭️  {skipped} fichier(s) deja present(s), conserve(s)")

    PAUSE.start(listen_keyboard=listen_keyboard)
    try:
        done, failed = _parallel_download_batch(
            tasks, progress_cb, "download_defaults", skip_aborts=True
        )
        _report_missing(failed, "dl_file_err")
    finally:
        PAUSE.stop()

    print(tr("dl_done")(done))

    # v64 -- langue a la volee : les surcharges fr/ et es/ sont TOUJOURS installees (sous-dossiers), le DMD choisit selon la langue de la Recalbox
    for _lg in ("fr", "es"):
        _download_defaults_lang_overlay(defaults_dir, _lg, progress_cb, listen_keyboard)


def _download_defaults_lang_overlay(
    defaults_dir: Path, lang: str, progress_cb=None, listen_keyboard: bool = True
):
    """
    Telecharge systems/_defaults/<lang>/ (GitHub) par-dessus defaults_dir,
    a plat (les fichiers gardent leur nom sans le sous-dossier) -- seuls les
    genres qui ont une traduction <lang> sont ecrases, les autres restent en
    EN (deja telecharges par download_defaults() juste avant). Best-effort :
    une erreur ici (dossier <lang>/ absent du depot, reseau...) n'interrompt
    jamais le pipeline, le jeu EN deja en place reste utilisable tel quel.
    """
    import urllib.request
    import json

    api_url = f"{GITHUB_API_URL}/{lang}"
    raw_base = f"{GITHUB_RAW_BASE}/{lang}"

    print(f"\n{tr('dl_lang_title')(lang.upper())}")
    print(f"   ↪ {api_url}")

    try:
        req = urllib.request.Request(api_url, headers={"User-Agent": "recalbox-toolkit"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            files = json.loads(resp.read().decode("utf-8"))
    except Exception as e:
        is_rl, detail = _describe_github_api_error(e)
        if is_rl:
            print(tr("github_rate_limit_msg")(detail))
        else:
            print(tr("dl_lang_fail")(lang.upper()))
            print(f"   {detail}")
        return

    media_files = [
        f
        for f in files
        if f.get("type") == "file"
        and Path(f["name"]).suffix.lower() in (".png", ".gif", ".raw565")
    ]

    # v64 : sous-dossier _defaults/<lang>/ (plus aplati sur la base) + _index.bin pour que le firmware n'ouvre pas un fichier absent
    lang_dir = defaults_dir / lang
    lang_dir.mkdir(parents=True, exist_ok=True)
    tasks = [
        (f"{raw_base}/{urllib.request.quote(f['name'])}", lang_dir / f["name"], f["name"])
        for f in media_files
    ]

    PAUSE.start(listen_keyboard=listen_keyboard)
    try:
        done, failed = _parallel_download_batch(
            tasks, progress_cb, "download_defaults_lang", skip_aborts=True
        )
        _report_missing(failed, "dl_file_err")
    finally:
        PAUSE.stop()

    try:
        import theme_logos as _tl
        _tl.write_index(str(lang_dir))
    except Exception as e:
        print(f"   ⚠️  index {lang}/ non ecrit ({type(e).__name__}: {e}) -- le DMD cherchera les fichiers directement")
    print(tr("dl_lang_done")(done, lang.upper()))


# ─────────────────────────────────────────────────────────────────────────────
#  LOGOS DE THEME RECALBOX (paquet GitHub) -- Mode 1
# ─────────────────────────────────────────────────────────────────────────────
GITHUB_THEMES_RAW_BASE = GITHUB_RAW_BASE + "/_themes"
_THEME_LANG_FOLDERS = ("fr", "es")

# PAQUET DE THEMES PAR PROFIL RECALBOX (decision utilisateur 2026-11-24, DEV_RULES.md : « les donnees suivent la cible »). `_themes` = paquet du profil rb10 (Recalbox 10.x) ;
# `_themes_rb11` = SURCHARGE du profil rb11 (Recalbox >= 11, patron / alpha / 11.0 stable : memes logos) : seuls les themes qui different y figurent (recalbox-next reconstruit depuis
# la Recalbox 11) ; les autres themes restent ceux de `_themes`. Les deux dossiers sont sur `main` : aucun changement de branche ni de workflow.
GITHUB_THEMES_RB11_RAW_BASE = GITHUB_RAW_BASE + "/_themes_rb11"
_THEME_PROFILE = [None]
# v133 : PLUSIEURS versions de Recalbox pour un DMD. Le dossier <theme> de la carte = profil le plus RECENT ; <theme>__rb<N> = paquet complet « pour les Recalbox jusqu'a la version N ».
_THEME_OLDER: list = []              # autres profils presents parmi les Recalbox du DMD, du plus recent au plus ancien
_THEME_SURE = [False]                # True : la version de TOUTES les Recalbox du DMD est connue (un dossier __rb<N> inutile peut alors etre signale)
_THEME_VARIANT_RE = re.compile(r"^(.+)__(rb\d+)$")


def _profile_major(profile) -> int:
    return int(str(profile)[2:])


def theme_profiles() -> list:
    """Profils connus, du plus ancien au plus recent = cles de PROFILE_OK_CHANNELS. Une Recalbox 12 au theme different : une ligne dans les deux tables + le dossier `_themes_rb12` du depot."""
    return sorted(PROFILE_OK_CHANNELS, key=_profile_major)


def _themes_overlay_base(profile) -> str:
    return f"{GITHUB_RAW_BASE}/_themes_{profile}"


def theme_variant_split(name):
    """« recalbox-next__rb10 » -> ("recalbox-next", "rb10") ; un theme ordinaire -> (nom, "")."""
    m = _THEME_VARIANT_RE.match(str(name or ""))
    return (m.group(1), m.group(2)) if m else (str(name or ""), "")


def set_theme_profile(profile=None) -> None:
    """Profil de la Recalbox VISEE (« rb10 » / « rb11 », voir recalbox_profile_of) pour choisir le paquet de logos de themes ; None = pas d'avis (voir theme_profile())."""
    _THEME_PROFILE[0] = profile if profile in theme_profiles() else None
    _THEME_OLDER.clear()
    _THEME_SURE[0] = False


def drop_theme_variants() -> None:
    """v134 / v136 : debut d'une operation : aucun profil ancien herite d'une operation precedente (autre DMD) ; le profil principal est conserve."""
    _THEME_OLDER.clear()
    _THEME_SURE[0] = False


def set_theme_profiles(profiles, sure: bool = False) -> str:
    """v133 : profils de TOUTES les Recalbox du DMD. Le plus recent devient le theme de base, les autres des dossiers <theme>__rb<N>. Retourne le plus recent (« » = aucun connu : inchange)."""
    ps = sorted({p for p in profiles or [] if p in theme_profiles()}, key=_profile_major, reverse=True)
    if not ps:
        return ""
    set_theme_profile(ps[0])
    _THEME_OLDER.extend(ps[1:])
    _THEME_SURE[0] = bool(sure)
    return ps[0]


def theme_variant_obsolete(name) -> bool:
    """Dossier <theme>__rb<N> dont plus aucune Recalbox du DMD n'a besoin (certain seulement si la version de toutes est connue)."""
    prof = theme_variant_split(name)[1]
    return bool(prof and _THEME_SURE[0] and prof not in _THEME_OLDER)


def theme_profile() -> str:
    """Profil effectif du paquet de themes : celui de la cible si connu, sinon le plus recent accepte par le canal du build (PROFILE_OK_CHANNELS : suit la promotion sans autre changement)."""
    ok = [p for p in theme_profiles() if ACTIVE_CHANNEL in PROFILE_OK_CHANNELS[p]]
    return _THEME_PROFILE[0] or (ok[-1] if ok else theme_profiles()[0])


def merge_theme_manifests(base: dict, overlay, overlay_base: str = "") -> dict:
    """Manifeste du paquet de themes pour un profil recent : les themes de `overlay` (`_themes_rb11`, puis `_themes_rb12`...) remplacent ceux de `base` ; chaque theme porte `_base` = adresse
    de son dossier. Fonction pure (testable sans reseau). Surcharge absente / illisible : `base` seul."""
    out = dict(base or {})
    themes = {}
    for name, entry in (out.get("themes") or {}).items():
        e = dict(entry)
        e.setdefault("_base", GITHUB_THEMES_RAW_BASE)
        themes[name] = e
    for name, entry in ((overlay or {}).get("themes") or {}).items():
        e = dict(entry)
        e["_base"] = overlay_base or GITHUB_THEMES_RB11_RAW_BASE
        themes[name] = e
    out["themes"] = themes
    return out


def add_theme_variants(man: dict, older) -> dict:
    """Ajoute a `man` (profil le plus recent) une entree « <theme>__rb<N> » par theme dont le paquet DIFFERE dans un profil plus ancien. older = [(profil, manifeste)], du plus recent au plus
    ancien ; compare a l'entree deja retenue (le DMD prend le plus petit N >= sa version : inutile de dupliquer un paquet identique). Fonction pure."""
    out = dict(man or {})
    themes = dict(out.get("themes") or {})
    for name, entry in list(themes.items()):
        ref = theme_entry_base(entry)
        for profile, m in older or []:
            e = (m.get("themes") or {}).get(name)
            if not e or theme_entry_base(e) == ref:
                continue
            themes[f"{name}__{profile}"] = dict(e, _src=name, variant_of=name, profile=profile)
            ref = theme_entry_base(e)
    out["themes"] = themes
    return out


def theme_entry_base(entry) -> str:
    """Adresse du dossier d'un theme du manifeste (surcharge rb11 ou paquet rb10)."""
    return (entry or {}).get("_base") or GITHUB_THEMES_RAW_BASE


def theme_profile_for(rb_versions, active_ip="") -> str:
    """Profil (« rb10 » / « rb11 ») de la Recalbox ACTIVE (pref recalbox_ip, une ou plusieurs adresses separees par des virgules : la 1re dont la version est lue) d'apres
    `rb_versions` = {adresse: version} (read_recalbox_versions) ; "" si inconnu (le repli est alors le canal du build, voir theme_profile())."""
    vs = rb_versions or {}
    for ip in (split_recalbox_ips(active_ip) if active_ip else []):
        p = recalbox_profile_of(vs.get(ip))
        if p:
            return p
    return ""


def startup_theme_profile(hosts, versions, remembered=None, active_ip="") -> str:
    """Profil du paquet de themes pour l'avis de DEMARRAGE (sans question : la boite de conflit n'apparait qu'a l'operation). Recalbox du DMD (`hosts`) : profil unique, ou choix deja memorise,
    ou -- profils differents sans choix -- celui de la 1re Recalbox lue ; aucune Recalbox du DMD lisible : celle du reglage `active_ip` (theme_profile_for) ; sinon "" (repli : canal du build)."""
    profile, conflict = theme_profile_conflict(hosts, versions, remembered)
    if profile:
        return profile
    if conflict:
        for h in hosts or []:
            if h in conflict["by_host"]:
                return conflict["by_host"][h][1]
    return theme_profile_for(versions, active_ip)


def theme_pkg_revs(timeout: int = 20):
    """{theme: rev} du manifeste du paquet pour le profil COURANT (set_theme_profile), ou None si injoignable."""
    tm = fetch_theme_package_manifest(timeout=timeout)
    return ({str(k): str((v or {}).get("rev") or "") for k, v in ((tm or {}).get("themes") or {}).items()} or None) if tm else None


def recalbox_versions_known(hosts) -> dict:
    """v133 : {adresse: version} : lue maintenant, sinon la derniere memorisee (rb_versions_seen) -- les Recalbox d'un meme DMD sont rarement allumees ensemble."""
    out = read_recalbox_versions(hosts)
    seen = prefs.get("rb_versions_seen")
    for h in hosts or []:
        v = (seen.get(h) or {}).get("v") if isinstance(seen, dict) and isinstance(seen.get(h), dict) else None
        if h and h not in out and v:
            out[h] = v
    return out


def config_recalbox_hosts(text: str) -> list:
    """v136 : Recalbox du DMD inscrites dans le texte de son config.ini (recalbox_ips, sinon recalbox_ip)."""
    vals = {}
    for line in str(text or "").splitlines():
        k, eq, v = line.strip().partition("=")
        if eq and k in ("recalbox_ips", "recalbox_ip"):
            vals[k] = v
    return split_recalbox_ips(vals.get("recalbox_ips") or vals.get("recalbox_ip") or "")


def sd_recalbox_hosts(root) -> list:
    """v135 : Recalbox du DMD inscrites dans le config.ini de sa carte SD ; [] si illisible."""
    try:
        return config_recalbox_hosts((Path(root) / "config.ini").read_text(encoding="utf-8", errors="replace"))
    except (OSError, TypeError):
        return []


def _card_theme_names(root) -> list:
    try:
        return [p.name for p in (Path(root) / "systems" / "_defaults" / "_themes").iterdir() if p.is_dir()]
    except (OSError, TypeError):
        return []


def _card_profiles(names) -> list:
    """v136 : profils prouves par les dossiers <theme>__rb<N> du DMD : les leurs, et celui juste au-dessus (une Recalbox plus recente partage ce DMD). [] sans dossier de ce genre."""
    found = [p for p in (theme_variant_split(n)[1] for n in names or []) if p]
    top = max((_profile_major(p) for p in found), default=None)
    return found + [p for p in theme_profiles() if found and _profile_major(p) > top][:1]


def follow_recalbox_profiles(hosts, sd_root=None, sd_names=None) -> tuple:
    """v133 : pose les profils de toutes les Recalbox `hosts` (set_theme_profiles). Retourne (profil le plus recent ou "", versions connues).
    v135 : `sd_root` = carte SD du DMD : ses propres Recalbox (config.ini) s'ajoutent a `hosts`. v136 : `sd_names` = noms des themes du DMD (Raspberry Pi : pas de carte a lire)."""
    drop_theme_variants()
    hosts = [h for h in dict.fromkeys(list(hosts or []) + (sd_recalbox_hosts(sd_root) if sd_root else [])) if h]
    versions = recalbox_versions_known(hosts)
    known = {h: recalbox_profile_of(versions.get(h)) for h in hosts}
    sure = bool(hosts) and all(known.values())
    profiles = [p for p in known.values() if p]
    if not sure:
        profiles += _card_profiles(sd_names if sd_names is not None else _card_theme_names(sd_root))
    return set_theme_profiles(profiles, sure=sure), versions


def theme_profile_conflict(hosts, versions, remembered=None):
    """Profil du paquet de themes pour les Recalbox VISEES par une operation (Mode 1 : cible confirmee + autres Recalbox du DMD ; page Themes : Recalbox traitees).
    `versions` = {adresse: version} (read_recalbox_versions). Retourne (profil, conflit) :
    - aucune version lue -> ("", None) : l'appelant garde le profil courant ;
    - un seul profil parmi les Recalbox lues -> (profil, None) ;
    - plusieurs profils (ex. une 10.x et une 11) : le DMD ne peut garder qu'UN recalbox-next -> si `remembered` (choix deja fait pour ce groupe) est l'un d'eux : (remembered, None),
      sinon ("", {"profiles": [...dans l'ordre des Recalbox...], "by_host": {adresse: (version, profil)}}) : l'appelant POSE LA QUESTION."""
    by_host = {}
    for h in hosts or []:
        v = (versions or {}).get(h)
        p = recalbox_profile_of(v)
        if p:
            by_host[h] = (v, p)
    profiles = list(dict.fromkeys(p for _v, p in by_host.values()))
    if not profiles:
        return "", None
    if len(profiles) == 1:
        return profiles[0], None
    if remembered in profiles:
        return remembered, None
    return "", {"profiles": profiles, "by_host": by_host}


def download_theme_logos(
    sd_dir: Path,
    progress_cb=None,
    listen_keyboard: bool = False,
    lang: str = "en",
    themes=None,
    force: bool = False,
) -> int:
    """
    Telecharge le paquet de logos de themes Recalbox (GitHub, dossier _defaults/_themes/) dans
    <sd_dir>/systems/_defaults/_themes/<theme>/ -- logos que le DMD affiche a la place des logos par defaut quand ce
    theme est actif dans Recalbox (firmware v233, commande CMD=theme envoyee par dmd_udp_resync.py).

    lang : "en" / "fr" / "es", LA MEME valeur que download_defaults(lang=...) -- les logos de base (variante US) sont
    telecharges puis, si lang != "en", la surcharge <lang>/ du theme (seulement les logos qui different) les remplace
    a plat, comme pour _defaults/<lang>/. themes : liste de dossiers de themes a installer (defaut : tous).
    force : retelecharge meme si le marqueur _package.json indique un theme deja a jour.

    Un seul fichier manifest.json decrit le paquet (aucun listing par l'API GitHub : quota 60 requetes/heure).
    Best-effort : toute erreur est affichee, jamais levee -- les logos par defaut restent utilisables.
    Retourne le nombre de fichiers telecharges.
    """
    import json
    import urllib.request

    themes_dir = sd_dir / "systems" / "_defaults" / "_themes"
    sep("─")
    print(f"\n{tr('theme_pkg_title')(lang.upper())}")
    sep("─")
    manifest = fetch_theme_package_manifest(timeout=20)      # profil de la cible : paquet rb10 + surcharge rb11 (voir set_theme_profile)
    if manifest is None:
        print(tr("theme_pkg_fail"))
        return 0

    gen = manifest.get("generated")
    q = urllib.request.quote
    tasks: list = []
    planned: list = []
    uptodate_names: list = []
    # v133 : un theme demande amene ses dossiers __rb<N> ; ils passent AVANT lui (coupure pendant l'ecriture : le dossier de base reste valide)
    for name, entry in sorted(manifest.get("themes", {}).items(), key=lambda kv: (0 if kv[1].get("variant_of") else 1, kv[0])):
        if themes and name not in themes and entry.get("variant_of") not in themes:
            continue
        tdir = themes_dir / name
        marker = tdir / "_package.json"
        key = {"rev": entry.get("rev") or gen, "n": len(entry.get("files", [])) + sum(len(v) for v in (entry.get("overlays") or {}).values())}
        if not force and marker.exists() and (tdir / "_index.bin").exists():
            try:
                _src_kind = json.loads((tdir / "_source.json").read_text(encoding="utf-8")).get("source") if (tdir / "_source.json").exists() else "package"
                if json.loads(marker.read_text(encoding="utf-8")) == key and _src_kind == "package":
                    uptodate_names.append(name)
                    continue            # deja a jour, meme langue (v97 : et fichiers vraiment ceux du paquet, pas une reconversion depuis le hub)
            except Exception:
                pass
        _tbase, _src = theme_entry_base(entry), q(entry.get("_src") or name)
        plan = {f: f"{_tbase}/{_src}/{q(f)}" for f in entry.get("files", []) + ["_index.bin"]}
        # v64 : toutes les variantes (l_<langue>/ et r_<region>/), chacune avec son index -- le DMD choisit selon la Recalbox
        for code, files in (entry.get("overlays") or {}).items():
            if not re.fullmatch(r"[lr]_[a-z]{2}", code):
                continue            # ancien format (fr / es a plat) : ignore, la base US suffit
            for f in list(files) + ["_index.bin"]:
                plan[f"{code}/{f}"] = f"{_tbase}/{_src}/{code}/{q(f)}"
        tdir.mkdir(parents=True, exist_ok=True)
        for fname, url in plan.items():
            (tdir / fname).parent.mkdir(parents=True, exist_ok=True)
            tasks.append((url, tdir / fname, f"{name}/{fname}"))
        planned.append((name, tdir, key, entry))
    if uptodate_names:
        print(f"   = deja a jour (non retelecharges) : {', '.join(uptodate_names)}")
    if not tasks:
        print(tr("theme_pkg_uptodate"))
        refresh_theme_colors(sd_dir)
        return 0

    print(tr("theme_pkg_starting")(len(planned), len(tasks)))
    for _name, _tdir, _key, _entry in planned:
        _n = sum(1 for _t in tasks if _t[2].startswith(_name + "/"))
        print(f"   • {_name} — {_n} fichier(s) vers {_tdir}")
    for _name, _tdir, _key, _entry in planned:      # v137 : le marqueur n'existe que pour un theme COMPLET ; il est reecrit apres le dernier fichier
        try:
            (_tdir / "_package.json").unlink(missing_ok=True)
        except OSError:
            pass
    PAUSE.start(listen_keyboard=listen_keyboard)
    try:
        done, failed = _parallel_download_batch(tasks, progress_cb, "download_theme_logos", skip_aborts=True)
        _report_missing(failed[:20] if not (PAUSE.should_stop() or PAUSE.should_skip()) else failed, "dl_file_err")
    finally:
        PAUSE.stop()

    bad_themes = {lbl.split("/", 1)[0] for lbl in failed}
    for name, tdir, key, entry in planned:
        if name in bad_themes:
            continue                    # pas de marqueur : sera retente au prochain lancement
        try:        # v99 -- fichiers perimes (reste d'une reconversion depuis le hub, logo retire du paquet) : retires APRES un telechargement complet, jamais avant (un echec ne vide pas le dossier)
            _wanted = {str(Path(t[1]).relative_to(tdir)).replace("\\", "/") for t in tasks if t[2].startswith(name + "/")}
            for _f in list(tdir.rglob("*")):
                if _f.is_file() and not _f.name.startswith("_package") and _f.name != "_source.json" and str(_f.relative_to(tdir)).replace("\\", "/") not in _wanted:
                    _f.unlink()
        except Exception:
            pass
        try:
            (tdir / "_package.json").write_text(json.dumps(key), encoding="utf-8")
            (tdir / "_source.json").write_text(json.dumps({
                "pipeline": manifest.get("pipeline"), "source": "package", "hub_version": entry.get("version"),
                "packaged_from": entry.get("packaged_from"), "converted": gen,
                "logo_count": len(entry.get("files", [])), "package_rev": entry.get("rev"),
                "overlays": {k: len(v) for k, v in (entry.get("overlays") or {}).items()},
            }, ensure_ascii=False, indent=2), encoding="utf-8")
        except Exception:
            pass
    print(tr("theme_pkg_done")(done, len(planned) - len(bad_themes), lang.upper()))
    refresh_theme_colors(sd_dir)
    return done

LOGOS_REELS_THEME = "logos-reels"      # v82 : dossier du paquet (carte SD/systems/_defaults/_themes/logos-reels), ne vient pas du hub (voir build_theme_package.py EXTRA_THEMES)


def download_logos_reels(sd_dir: Path, progress_cb=None, listen_keyboard: bool = False, force: bool = False) -> int:
    """Mode 20 : telecharge UNIQUEMENT le dossier des logos reels des consoles (logos-reels : base monde + r_us / r_eu / r_jp, avec leurs index)
    dans <sd_dir>/systems/_defaults/_themes/logos-reels/, sans toucher aux autres themes. Meme manifeste, meme marqueur _package.json et memes
    verifications que download_theme_logos() (qui fait le travail) : un dossier deja a jour n'est pas retelecharge sauf force=True.
    Retourne le nombre de fichiers telecharges."""
    return download_theme_logos(sd_dir, progress_cb=progress_cb, listen_keyboard=listen_keyboard, themes=[LOGOS_REELS_THEME], force=force)


def fetch_theme_package_manifest(timeout: int = 20):
    """Manifeste du paquet de logos de themes publie sur GitHub (dict) ou None si injoignable. Profil rb11 : le paquet rb10 (`_themes`) surcharge par `_themes_rb11` (chaque theme porte `_base`).
    v133 : + une entree « <theme>__rb<N> » par profil plus ancien present parmi les Recalbox du DMD (set_theme_profiles)."""
    import json
    import urllib.request

    def _get(base):
        req = urllib.request.Request(f"{base}/manifest.json", headers={"User-Agent": "recalbox-toolkit"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    try:
        base = _get(GITHUB_THEMES_RAW_BASE)
    except Exception:
        return None
    overlays: dict = {}

    def _for(profile):
        man = base
        for p in theme_profiles()[1:]:
            if _profile_major(p) > _profile_major(profile):
                break
            if p not in overlays:
                try:
                    overlays[p] = _get(_themes_overlay_base(p))
                except Exception:
                    overlays[p] = None          # surcharge illisible : paquet du profil precedent (best-effort, jamais d'erreur)
            man = merge_theme_manifests(man, overlays[p], _themes_overlay_base(p))
        return man
    man = _for(theme_profile())
    return add_theme_variants(man, [(p, _for(p)) for p in _THEME_OLDER]) if _THEME_OLDER else man


# ─────────────────────────────────────────────────────────────────────────────
#  THEMES DE CITATIONS (widget Citations du DMD) -- Mode 15
# ─────────────────────────────────────────────────────────────────────────────
QUOTES_RAW_BASE = "https://raw.githubusercontent.com/shan-aya/RecalBoxDMD/main/carte%20SD/widgets/quotes"


def fetch_quotes_manifest(timeout: int = 20, base: str = None):
    """Manifeste du paquet de themes de citations publie sur GitHub ({"rev": int, "themes": [...]}) ou None si injoignable / invalide."""
    import json
    import urllib.request
    try:
        req = urllib.request.Request(f"{base or QUOTES_RAW_BASE}/manifest.json", headers={"User-Agent": "recalbox-toolkit", "Cache-Control": "no-cache"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            man = json.loads(resp.read().decode("utf-8"))
        if isinstance(man, dict) and isinstance(man.get("themes"), list) and man["themes"]:
            return man
    except Exception:
        pass
    return None


def _quotes_sha256(path) -> str:
    import hashlib
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def _inst_rec_path() -> Path:
    env = os.environ.get("RECALBOXDMD_INSTALLED_REC")      # tests : fichier de trace isole (ne touche pas celui de l'utilisateur)
    return Path(env) if env else Path.home() / "RecalBoxDMD_backups" / "quotes" / "_installed.json"


def _inst_load() -> dict:
    import json
    try:
        d = json.loads(_inst_rec_path().read_text(encoding="utf-8"))
        return d if isinstance(d, dict) else {}
    except Exception:
        return {}


def _inst_put(target: str, rel: str, manifest_sha: str, written: bytes) -> None:
    """Memorise (cote PC) ce qui a ete ECRIT pour `rel` sur `target` (« sd:<dossier> » ou « wifi:<ip> ») quand ce n'est pas le fichier du paquet tel quel
    (lignes de quiz retirees, en-tete « # auteur »). Sans cela le theme serait vu « a mettre a jour » indefiniment."""
    import hashlib
    import json
    sha = hashlib.sha256(written).hexdigest()
    d = _inst_load()
    if sha == manifest_sha:
        d.get(target, {}).pop(rel, None)
    else:
        d.setdefault(target, {})[rel] = {"m": manifest_sha, "w": sha}
    try:
        pth = _inst_rec_path()
        pth.parent.mkdir(parents=True, exist_ok=True)
        pth.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    except OSError:
        pass


def _inst_matches(target: str, rel: str, manifest_sha: str, disk_sha: str) -> bool:
    """Le fichier present est exactement celui que NOUS avons ecrit pour cette version du paquet."""
    r = _inst_load().get(target, {}).get(rel)
    return bool(r) and r.get("m") == manifest_sha and r.get("w") == disk_sha


def _inst_written(target: str, rel: str, disk_sha: str) -> bool:
    """Le fichier present est celui que nous avons ecrit (meme si le paquet a change depuis : -> « update », pas « modified »)."""
    r = _inst_load().get(target, {}).get(rel)
    return bool(r) and r.get("w") == disk_sha


def quotes_theme_states(sd_root, manifest, index_name: str = "_pack.json") -> list:
    """Etat de chaque theme du paquet sur la carte SD (<sd_root>/widgets/quotes/<langue>/<theme>.txt) :
    "absent" (a installer) | "ok" (identique au paquet) | "update" (different du paquet, non modifie depuis notre installation
    ou sans trace d'installation) | "modified" (modifie par l'utilisateur depuis notre installation : un remplacement le sauvegarde)."""
    import json
    base = Path(sd_root) / "widgets" / "quotes"
    recorded = {}
    try:
        recorded = json.loads((base / index_name).read_text(encoding="utf-8")).get("files", {})
    except Exception:
        pass
    out = []
    for th in manifest.get("themes", []):
        rel = th["file"]
        p = base / rel.replace("/", os.sep)
        if not p.exists():
            state = "absent"
        else:
            try:
                sha = _quotes_sha256(p)
            except OSError:
                sha = ""
            if sha == th["sha256"] or _inst_matches("sd:" + str(base), rel, th["sha256"], sha):
                state = "ok"
            elif rel in recorded and recorded[rel] != sha and not _inst_written("sd:" + str(base), rel, sha):
                state = "modified"
            else:
                state = "update"
        out.append(dict(th, state=state))
    return out


def install_quote_themes(sd_root, manifest, picks, progress_cb=None, base_url: str = None, index_name: str = "_pack.json", validate=None, transform=None):
    """Telecharge les themes `picks` (liste de chemins « fr/blagues.txt ») dans <sd_root>/widgets/quotes/. Chaque fichier est verifie (sha256 du
    manifeste) avant d'etre ecrit (fichier .part puis remplacement) ; un fichier different deja present est copie dans
    widgets/quotes/_backup/<date>/ avant d'etre remplace. Retourne (installes, echecs, dossier_de_sauvegarde_ou_None)."""
    import hashlib
    import json
    import urllib.request
    base = Path(sd_root) / "widgets" / "quotes"
    themes = {th["file"]: th for th in manifest.get("themes", [])}
    idx_path = base / index_name
    try:
        index = json.loads(idx_path.read_text(encoding="utf-8"))
        if not isinstance(index.get("files"), dict):
            index = {"files": {}}
    except Exception:
        index = {"files": {}}
    bak_dir = base / "_backup" / time.strftime("%Y%m%d-%H%M%S")
    done, failed, backed = [], [], False
    for i, rel in enumerate(picks, 1):
        th = themes.get(rel)
        if th is None:
            failed.append(rel)
            continue
        if progress_cb:
            progress_cb(i, len(picks), th.get("title") or rel)
        try:
            req = urllib.request.Request(f"{base_url or QUOTES_RAW_BASE}/{urllib.request.quote(rel)}", headers={"User-Agent": "recalbox-toolkit", "Cache-Control": "no-cache"})
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = resp.read()
            if hashlib.sha256(data).hexdigest() != th["sha256"]:
                raise ValueError("sha256")
            if transform is not None:
                data = transform(rel, data, th.get("kind", ""), th.get("author", ""))   # apres le sha256 : retire les lignes inutilisables au lieu de refuser le theme
            if validate is not None:
                bad = validate(data, th.get("kind", ""))
                if bad:
                    raise ValueError(bad)
            dst = base / rel.replace("/", os.sep)
            dst.parent.mkdir(parents=True, exist_ok=True)
            if dst.exists() and dst.read_bytes() != data:
                b = bak_dir / rel.replace("/", os.sep)
                b.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(dst, b)
                backed = True
            part = dst.with_name(dst.name + ".part")
            part.write_bytes(data)
            os.replace(part, dst)
            _inst_put("sd:" + str(base), rel, th["sha256"], data)
            index["files"][rel] = th["sha256"]
            done.append(rel)
        except Exception:
            failed.append(rel)
    index["rev"] = manifest.get("rev")
    try:
        base.mkdir(parents=True, exist_ok=True)
        idx_path.write_text(json.dumps(index, ensure_ascii=False, indent=1), encoding="utf-8")
    except OSError:
        pass
    return done, failed, (bak_dir if backed else None)


# ─────────────────────────────────────────────────────────────────────────────
#  THEMES DE CITATIONS DE LA COMMUNAUTE (fenetre du Mode 15) -- propositions des membres du Discord, validees par le staff et publiees par le bot
#  dans carte SD/widgets/quotes_community/ (meme arborescence <langue>/<nom>.txt et meme schema de manifeste que le paquet officiel, + « author »)
# ─────────────────────────────────────────────────────────────────────────────
QUOTES_COMMUNITY_RAW_BASE = "https://raw.githubusercontent.com/shan-aya/RecalBoxDMD/main/carte%20SD/widgets/quotes_community"
QUOTES_COMMUNITY_INDEX = "_pack_community.json"
QUOTES_MAX_BYTES, QUOTES_MAX_TEXT, QUOTES_MAX_SUITE, QUOTES_MAX_THEMES = 65536, 239, 79, 24   # limites du firmware (64 Ko par envoi, texte, suite, 24 themes par langue)
QUOTES_MIN_PI = 358      # 1er demon Raspberry Pi qui accepte POST /upload?kind=quote (jalon 6, 3.58)
QUOTES_MIN_ESP32 = 283   # 1er firmware ESP32 qui accepte POST /upload?kind=quote (page /config/quotes, 2.83)


# Largeurs d'avance de la police TomThumb (ASCII 0x20-0x7E, rpi_daemon/src/display/TomThumb.h) : sert a mesurer une question de quiz comme le DMD.
_TOMTHUMB_ADV = [int(x) for x in "2,2,4,4,4,4,4,2,3,3,4,4,3,4,2,4,4,3,4,4,4,4,4,4,4,4,2,3,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,3,4,4,4,4,4,4,4,4,2,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,2,4,4,2,4,4,4,4,2,4,4,4,4,3,4,3,4,4,4,4,4,4,3,4,4,4,4,2,4,3,4,4".split(",")][:95]


def quiz_question_lines(question: str, max_px: int = 124) -> int:
    """Nombre de lignes d'ecran d'une question de quiz (meme coupe que decoWrapTT du firmware : majuscules sans accent, 124 px, 38 car. par ligne).
    Le QCM (3 choix + decompte) n'est affiche que si la question tient en 3 lignes ; au-dela le DMD retombe sur un affichage degrade (choix caches, « | n » visible)."""
    import unicodedata
    t = "".join(c for c in unicodedata.normalize("NFKD", question) if not unicodedata.combining(c))
    t = t.replace("\u0153", "oe").replace("\u0152", "OE").replace("\u2019", "'").upper()
    adv = lambda c: 4 if ord(c) < 0x20 or ord(c) > 0x7E else _TOMTHUMB_ADV[ord(c) - 0x20]
    n, i, ln = 0, 0, len(t)
    while i < ln:
        while i < ln and t[i] == " ":
            i += 1
        if i >= ln:
            break
        j, last, w = i, -1, 0
        while j < ln and j - i < 38:
            a = adv(t[j])
            if w + a > max_px:
                break
            w += a
            if t[j] == " ":
                last = j
            j += 1
        cut = ln if j >= ln else (last if last > i else j)
        n += 1
        i = cut
    return n


COMMUNITY_DROPPED: dict = {}   # {« fr/nom.txt » : [questions retirees]} -- rempli par la derniere installation, lu par l'interface pour le compte rendu


def sanitize_community_theme(data: bytes, kind: str = "") -> tuple:
    """-> (octets nettoyes, [lignes retirees]). Quiz : une question de plus de 3 lignes d'ecran est RETIREE (le QCM ne s'afficherait pas : choix caches,
    « | n » visible) plutot que de refuser tout le theme. Les autres lignes, commentaires et lignes vides sont conservees telles quelles."""
    if kind != "quiz":
        return data, []
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        return data, []
    keep, dropped = [], []
    for line in text.replace("\r\n", "\n").split("\n"):
        s_ = line.strip()
        if s_ and not s_.startswith("#"):
            head, _, tail = s_.partition(" | ")
            if tail.count(" | ") == 1:
                _ch = [x.strip() for x in tail.rsplit(" | ", 1)[0].split(" / ")]
                if quiz_question_lines(head) > 3 or quiz_truncated_answers(_ch):
                    dropped.append(head)      # question de plus de 3 lignes OU reponse qui serait coupee (> 2 lignes)
                    continue
        keep.append(line)
    return ("\n".join(keep)).encode("utf-8"), dropped


def _tt_width(t: str) -> int:
    return sum(4 if ord(c) < 0x20 or ord(c) > 0x7E else _TOMTHUMB_ADV[ord(c) - 0x20] for c in t)


def quiz_truncated_answers(choices) -> list:
    """Reponses d'un QCM que le DMD COUPERAIT (mise en page fixe, firmware >= 4.03) : une reponse tient sur 1 ligne (<= zw-2 px) ou sur 2 lignes ;
    la derniere sur 2 lignes est plus etroite de 8 px (chiffre du decompte) ; au-dela de 2 lignes elle est coupee. zw = 128 / nombre de choix."""
    import unicodedata
    nc = len(choices)
    zw = 128 // max(1, nc)
    out = []
    for k, c in enumerate(choices):
        t = "".join(ch for ch in unicodedata.normalize("NFKD", c.strip()) if not unicodedata.combining(ch)).replace("\u2019", "'").upper()
        if _tt_width(t) <= zw - 2:
            continue
        # memes coupes que quiz_question_lines (decoWrapTT) mais avec la largeur de la zone
        def lines(maxpx):
            return quiz_question_lines(t, maxpx)
        n = lines(zw - 10 if k == nc - 1 else zw - 2)
        if n > 2 and k == nc - 1:
            n = lines(zw - 2)
        if not (1 <= n <= 2):
            out.append(c.strip())
    return out


def validate_community_theme(data: bytes, kind: str = ""):
    """Controle d'un theme telecharge avant de l'ecrire (contenu de tiers) : None si OK, sinon le motif. Memes limites que le firmware."""
    if not data or len(data) > QUOTES_MAX_BYTES:
        return "taille"
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        return "utf8"
    if any(ord(c) < 32 and c not in "\r\n\t" for c in text):
        return "caracteres"
    n = 0
    for line in text.replace("\r\n", "\n").split("\n"):
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        n += 1
        head, _, tail = s.partition(" | ")
        if len(head) > QUOTES_MAX_TEXT or len(tail) > QUOTES_MAX_SUITE:
            return "ligne trop longue"
    return None if n else "vide"


def _community_authors(timeout: int = 15) -> dict:
    """{fichier « fr/nom.txt » : pseudo} lu dans CONTRIBUTORS.md (tableau tenu par le bot) -- repli quand le manifeste n'a pas de champ author."""
    import re
    import urllib.request
    out = {}
    try:
        req = urllib.request.Request(f"{QUOTES_COMMUNITY_RAW_BASE}/CONTRIBUTORS.md", headers={"User-Agent": "recalbox-toolkit", "Cache-Control": "no-cache"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            text = resp.read(400000).decode("utf-8", "replace")
        for m in re.finditer(r"^\|[^|]*\|\s*(.+?)\s*\(([^()|]*)\)\s*\|\s*\[([^\]]+\.txt)\]", text, re.M):
            out[m.group(3)] = m.group(1).strip()          # derniere ligne gagnante : un thème republié garde son dernier auteur
    except Exception:
        pass
    return out


def fetch_community_manifest(timeout: int = 20):
    """Manifeste des themes de la communaute (meme schema que le paquet officiel, + author) ou None. Les auteurs absents sont completes depuis CONTRIBUTORS.md."""
    man = fetch_quotes_manifest(timeout, base=QUOTES_COMMUNITY_RAW_BASE)
    if not man:
        return None
    themes = [t for t in man.get("themes", []) if isinstance(t, dict) and t.get("file") and t.get("sha256") and t.get("lang") in ("fr", "en", "es")]
    if any(not t.get("author") for t in themes):
        authors = _community_authors(timeout)
        for t in themes:
            if not t.get("author"):
                t["author"] = authors.get(t["file"], "")
    man["themes"] = themes
    return man


def community_theme_states(sd_root, manifest) -> list:
    """Etat de chaque theme communautaire sur la carte SD (comme quotes_theme_states, index _pack_community.json)."""
    return quotes_theme_states(sd_root, manifest, index_name=QUOTES_COMMUNITY_INDEX)


AUTHOR_MARK = "# auteur: "   # 1re ligne d'un theme communautaire ; lue par la liste du web config (Pi et ESP32) pour distinguer communaute / officiel ; ignoree par l'affichage (lignes « # »)


def with_author_header(data: bytes, author: str) -> bytes:
    """Ajoute « # auteur: <pseudo> » en tete du theme s'il n'y est pas deja (pseudo nettoye : une ligne, 40 caracteres, sans « | »)."""
    a = " ".join(str(author or "").replace("|", " ").split())[:40]
    if not a or data.lstrip(b"\xef\xbb\xbf")[:12].lower().startswith((b"# auteur:", b"# author:", b"# autor:")):
        return data
    return (AUTHOR_MARK + a + "\n").encode("utf-8") + data


def _community_transform(rel: str, data: bytes, kind: str, author: str = "") -> bytes:
    data, dropped = sanitize_community_theme(data, kind)
    if dropped:
        COMMUNITY_DROPPED[rel] = dropped
    return with_author_header(data, author)


def install_community_themes(sd_root, manifest, picks, progress_cb=None):
    """Mode 15 -> carte SD : installe les themes communautaires coches (sha256 + controle de contenu, sauvegarde du fichier remplace)."""
    COMMUNITY_DROPPED.clear()
    return install_quote_themes(sd_root, manifest, picks, progress_cb, base_url=QUOTES_COMMUNITY_RAW_BASE,
                                index_name=QUOTES_COMMUNITY_INDEX, validate=validate_community_theme, transform=_community_transform)


# --- Wi-Fi : meme serveur web que la page /config/quotes (Raspberry Pi >= 3.58 ; ESP32 >= 2.83, un envoi a la fois : sa memoire est comptee)
def quotes_wifi_target(ip: str) -> dict:
    """Sonde le DMD et dit s'il peut recevoir des themes par Wi-Fi : {"ok": bool, "platform": "pi"|"esp32"|None, "version": str|None, "detail": str}."""
    probe = _dmd_probe(ip, 8.0)
    if not probe:
        return {"ok": False, "platform": None, "version": None, "detail": "unreachable"}
    plat = "pi" if probe.get("is_pi") else "esp32"
    need = QUOTES_MIN_PI if plat == "pi" else QUOTES_MIN_ESP32
    have = fw_version_num(probe.get("version"))
    if have < need:
        return {"ok": False, "platform": plat, "version": probe.get("version"), "detail": f"too_old:{need // 100}.{need % 100:02d}"}
    return {"ok": True, "platform": plat, "version": probe.get("version"), "detail": ""}


def quotes_wifi_list(ip: str, lang: str, timeout: float = 10.0) -> list:
    """[{"n": nom, "s": taille}] des themes presents sur le DMD pour cette langue (le firmware en liste 24 au plus) ; leve en cas d'echec."""
    import json
    return json.loads(_dmd_http(ip, "/quotes-list?lang=" + lang, "GET", timeout) or "[]")


def quotes_wifi_get(ip: str, lang: str, name: str, timeout: float = 10.0):
    """Contenu (octets) d'un theme present sur le DMD, ou None."""
    import urllib.parse
    import urllib.request
    try:
        req = urllib.request.Request(f"http://{ip}/quotes-get?lang={lang}&name=" + urllib.parse.quote(name), headers={"User-Agent": "recalbox-toolkit"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.read(QUOTES_MAX_BYTES + 1)
    except Exception:
        return None


def quotes_wifi_send_theme(ip: str, lang: str, name: str, data: bytes, platform: str = "pi", timeout: float = 60.0) -> tuple:
    """POST /upload?kind=quote&lang=<l>&dir=<nom> (fichier <nom>.txt, 64 Ko max), puis RELECTURE (/quotes-get) et comparaison octet a octet. -> (ok, detail).
    ESP32 : il ecrit directement le fichier (pas de .tmp) et peut refuser « heap critique » : jusqu'a 3 essais espaces de 2 s ; le theme est verifie apres envoi."""
    import json
    import time
    import urllib.parse
    import urllib.request
    body, ctype = _multipart_file_utf8("file", name + ".txt", data)
    last = "echec"
    for attempt in range(3 if platform == "esp32" else 2):
        try:
            req = urllib.request.Request(f"http://{ip}/upload?kind=quote&lang={lang}&dir=" + urllib.parse.quote(name), data=body, method="POST",
                                         headers={"Content-Type": ctype, "User-Agent": "recalbox-toolkit"})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                raw = resp.read(20000).decode("utf-8", "replace")
            ok_ans = False
            try:
                ans = json.loads(raw)
                files = ans.get("files") if isinstance(ans, dict) else None
                ok_ans = bool(files and files[0].get("ok")) if files else bool(ans.get("ok"))
                last = str((files[0].get("err") if files else ans.get("err")) or "reponse vide")
            except (ValueError, AttributeError):
                ok_ans = raw.strip().upper().startswith("OK")        # l'ESP32 repond en texte (« OK ... » ou « ERR: ... »)
                last = raw.strip()[:120] or "reponse vide"
            if ok_ans:
                back = quotes_wifi_get(ip, lang, name)
                if back == data:
                    return True, "ok"
                last = "verification : le theme relu sur le DMD ne correspond pas a l'envoi"
        except Exception as e:
            last = f"{type(e).__name__}: {e}"
        if attempt < (2 if platform == "esp32" else 1):
            time.sleep(2.0)
    return False, last


def community_wifi_states(ip: str, manifest: dict) -> list:
    """Etat de chaque theme communautaire sur le DMD (par Wi-Fi) : absent | ok (meme contenu) | update (different). Lit /quotes-list puis /quotes-get des themes de meme nom."""
    import hashlib
    present = {}
    for lang in ("fr", "en", "es"):
        try:
            present[lang] = {e["n"]: e.get("s", 0) for e in quotes_wifi_list(ip, lang)}
        except Exception:
            present[lang] = {}
    out = []
    for th in manifest.get("themes", []):
        name = Path(th["file"]).stem
        lang = th["lang"]
        if name not in present.get(lang, {}):
            state = "absent"
        else:
            back = quotes_wifi_get(ip, lang, name)
            bsha = hashlib.sha256(back).hexdigest() if back is not None else ""
            state = "ok" if bsha and (bsha == th["sha256"] or _inst_matches("wifi:" + ip, th["file"], th["sha256"], bsha)) else "update"
        out.append(dict(th, state=state))
    return out


def dmd_transfer_pause(ip: str, msg: str = "ENVOI DES THEMES") -> bool:
    """Met le DMD en pause / mode web config avant un transfert (POST /dmd-pause) : le GIF en cours est ferme et la memoire liberee pour la copie ;
    le message s'affiche sur la dalle. True si le DMD a accepte. Ne leve jamais."""
    import urllib.parse
    import urllib.request
    try:
        body = urllib.parse.urlencode({"msg": msg, "color": "1"}).encode()
        req = urllib.request.Request(f"http://{ip}/dmd-pause", data=body, method="POST",
                                     headers={"User-Agent": "recalbox-toolkit", "Content-Type": "application/x-www-form-urlencoded"})
        with urllib.request.urlopen(req, timeout=8.0) as resp:
            return resp.status == 200
    except Exception:
        return False


def dmd_transfer_resume(ip: str) -> bool:
    """« Reprendre DMD » apres un transfert (POST /dmd-resume) : retour a l'affichage normal, sans redemarrage. True si accepte. Ne leve jamais."""
    try:
        return "OK" in _dmd_http(ip, "/dmd-resume", "POST", 10.0)
    except Exception:
        return False


def install_community_themes_wifi(ip: str, manifest: dict, picks, progress_cb=None, backup_dir=None, base_url: str = None) -> dict:
    """Mode 15 -> DMD par Wi-Fi : un ESP32 est mis en pause (mode web config) pendant tout l'envoi puis REPRIS a la fin (liberation des ressources pour la copie) ; un Raspberry Pi n'est pas mis en pause.
    Detail : voir _install_community_themes_wifi_core."""
    tgt = quotes_wifi_target(ip)
    paused = bool(tgt.get("ok")) and tgt.get("platform") == "esp32" and dmd_transfer_pause(ip)   # ESP32 seulement : le Pi a assez de memoire, pas besoin de le mettre en pause
    try:
        return _install_community_themes_wifi_core(ip, manifest, picks, progress_cb, backup_dir, base_url)
    finally:
        if paused:
            dmd_transfer_resume(ip)


def _install_community_themes_wifi_core(ip: str, manifest: dict, picks, progress_cb=None, backup_dir=None, base_url: str = None) -> dict:
    """Mode 15 -> DMD par Wi-Fi (themes de la communaute ; base_url = paquet officiel pour les themes officiels) : telecharge chaque theme coche (sha256 + controle de contenu), sauvegarde celui qu'il remplace (backup_dir/<langue>/<nom>.txt),
    refuse de depasser 24 themes par langue, envoie UN theme a la fois puis le verifie. Un echec n'arrete pas les suivants (sauf DMD muet).
    -> {"state": "ok"|"partial"|"fail"|"unsupported", "installed": [rel], "failed": [(rel, motif)], "backup": dossier|None, "detail": str}."""
    import hashlib
    import urllib.request
    res = {"state": "fail", "installed": [], "failed": [], "backup": None, "detail": ""}
    COMMUNITY_DROPPED.clear()
    tgt = quotes_wifi_target(ip)
    if not tgt["ok"]:
        res.update(state="unsupported" if tgt["detail"].startswith("too_old") else "fail", detail=tgt["detail"])
        return res
    themes = {t["file"]: t for t in manifest.get("themes", [])}
    counts = {}
    for lang in ("fr", "en", "es"):
        try:
            counts[lang] = {e["n"] for e in quotes_wifi_list(ip, lang)}
        except Exception:
            counts[lang] = set()
    dead = 0
    for i, rel in enumerate(picks, 1):
        th = themes.get(rel)
        if th is None:
            res["failed"].append((rel, "inconnu"))
            continue
        if progress_cb:
            progress_cb(i, len(picks), th.get("title") or rel)
        name, lang = Path(rel).stem, th["lang"]
        try:
            req = urllib.request.Request(f"{base_url or QUOTES_COMMUNITY_RAW_BASE}/{urllib.request.quote(rel)}", headers={"User-Agent": "recalbox-toolkit", "Cache-Control": "no-cache"})
            with urllib.request.urlopen(req, timeout=30) as r:
                data = r.read(QUOTES_MAX_BYTES + 1)
            if hashlib.sha256(data).hexdigest() != th["sha256"]:
                raise ValueError("sha256")
            data = _community_transform(rel, data, th.get("kind", ""), th.get("author", ""))
            bad = validate_community_theme(data, th.get("kind", ""))
            if bad:
                raise ValueError(bad)
        except Exception as e:
            res["failed"].append((rel, f"telechargement : {type(e).__name__}: {e}"))
            continue
        if name not in counts[lang] and len(counts[lang]) >= QUOTES_MAX_THEMES:
            res["failed"].append((rel, f"limite de {QUOTES_MAX_THEMES} themes atteinte pour cette langue"))
            continue
        if name in counts[lang] and backup_dir:
            old = quotes_wifi_get(ip, lang, name)
            if old is not None and old != data:
                try:
                    dst = Path(backup_dir) / lang / (name + ".txt")
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    dst.write_bytes(old)
                    res["backup"] = str(backup_dir)
                except OSError:
                    pass
        ok, detail = quotes_wifi_send_theme(ip, lang, name, data, tgt["platform"])
        if ok:
            _inst_put("wifi:" + ip, rel, th["sha256"], data)
            res["installed"].append(rel)
            counts[lang].add(name)
            dead = 0
        else:
            res["failed"].append((rel, detail))
            dead = dead + 1 if any(k in detail for k in ("timed out", "refused", "unreachable", "reset")) else 0
            if dead >= 3:
                res["detail"] = "le DMD ne repond plus"
                break
    res["state"] = "ok" if res["installed"] and not res["failed"] else ("partial" if res["installed"] else "fail")
    return res


def fetch_quote_backgrounds(manifest, timeout: int = 20) -> dict:
    """Fonds d'image du paquet (themes_citations/bg) : {nom: (octets raw565 128x32, texte .col ou "")}. Best-effort : un fond introuvable est omis."""
    import urllib.request
    out = {}
    for b in manifest.get("backgrounds", []):
        fn = b.get("file", "")
        try:
            req = urllib.request.Request(f"{QUOTES_RAW_BASE}/{urllib.request.quote(fn)}", headers={"User-Agent": "recalbox-toolkit"})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                data = resp.read()
        except Exception:
            continue
        name, _, ext = Path(fn).name.rpartition(".")
        slot = out.setdefault(name, [b"", ""])
        if ext == "raw565":
            slot[0] = data
        elif ext == "col":
            slot[1] = data.decode("utf-8", "replace")
    return {k: (v[0], v[1]) for k, v in out.items() if len(v[0]) == 128 * 32 * 2}


def render_quote_preview(raw565: bytes, col: str, sample: str, kind: str, scale: int = 2) -> bytes:
    """Apercu PNG (128*scale x 32*scale) d'un theme : fond assombri comme sur la dalle + un exemple de texte (majuscules) aux couleurs du fond
    (.col : question, reponse, ombre, luminosite %, fenetre x0 x1 y0 y1). Approximation fidele aux couleurs et a la mise en page, pas a la police."""
    import io
    from PIL import Image, ImageDraw, ImageFont
    q, a, dim, x0, x1, y0, y1 = (255, 200, 0), (255, 255, 255), 80, 0, 128, 0, 32
    try:
        f = col.split()
        if len(f) >= 2:
            q = tuple(int(f[0][i:i + 2], 16) for i in (0, 2, 4))
            a = tuple(int(f[1][i:i + 2], 16) for i in (0, 2, 4))
        if len(f) >= 4 and 10 <= int(f[3]) <= 100:
            dim = int(f[3])
        if len(f) >= 8:
            x0, x1, y0, y1 = (int(v) for v in f[4:8])
    except (ValueError, IndexError):
        pass
    img = Image.new("RGB", (128, 32))
    px = img.load()
    for i in range(128 * 32):
        c = raw565[2 * i] | (raw565[2 * i + 1] << 8)       # uint16 natif (little endian)
        r, g, b = ((c >> 11) & 31) * 255 // 31, ((c >> 5) & 63) * 255 // 63, (c & 31) * 255 // 31
        px[i % 128, i // 128] = (r * dim // 100, g * dim // 100, b * dim // 100)
    img = img.resize((128 * scale, 32 * scale), Image.NEAREST)
    import unicodedata
    sample = "".join(ch for ch in unicodedata.normalize("NFKD", sample) if not unicodedata.combining(ch)).replace("\u0153", "oe")   # la police de la dalle n'a pas d'accents
    parts = [s.strip() for s in sample.split(" | ")]
    head = parts[0].upper()
    tail = []
    if kind == "quiz" and len(parts) >= 2:
        tail = [parts[1].upper()]
    elif kind in ("quote", "joke", "riddle") and len(parts) >= 2:
        tail = [("- " + parts[1] if kind == "quote" else parts[1]).upper()]
    W, H = (x1 - x0) * scale - 6, (y1 - y0) * scale - 2
    d = ImageDraw.Draw(img)
    for size in (12, 11, 10, 9, 8, 7):
        try:
            font = ImageFont.load_default(size=size)
        except TypeError:
            font = ImageFont.load_default()
        def wrap(txt):
            lines, cur = [], ""
            for w in txt.split():
                cand = (cur + " " + w).strip()
                if d.textlength(cand, font=font) <= W or not cur:
                    cur = cand
                else:
                    lines.append(cur); cur = w
            return lines + ([cur] if cur else [])
        rows = [(l, q) for l in wrap(head)] + [(l, a) for t_ in tail for l in wrap(t_)]
        lh = size + 2
        if len(rows) * lh <= H:
            break
    y = y0 * scale + max(1, (H - len(rows) * lh) // 2 + 1)
    for line, colr in rows:
        x = x0 * scale + (W + 6 - d.textlength(line, font=font)) / 2
        d.text((x, y), line, font=font, fill=colr, stroke_width=1, stroke_fill=(0, 0, 0))
        y += lh
    buf = io.BytesIO()
    img.save(buf, "PNG")
    return buf.getvalue()


# ─────────────────────────────────────────────────────────────────────────────
#  APERCUS (infobulles du menu « Download from GitHub » du GUI)
# ─────────────────────────────────────────────────────────────────────────────
PREVIEW_DEFAULT_SYSTEMS = ["snes", "megadrive", "nes", "psx", "arcade", "neogeo"]
PREVIEW_THEME_SYSTEMS = ["snes", "megadrive", "mame", "nes", "arcade"]
PREVIEW_GIFS = ["Arcade/ARCADE_3Wonders01.gif", "Consoles/DS_Hamtaro01.gif", "Computers/AMIGA_IKplus01.gif",
                "Pinball_Story/PINBALL_Gottlieb.gif", "Halloween/HALLOWEEN_ARCADE_MetalSlug3Prisoner.gif", "Other/OTHER_NINTENDO_LOGO_Zelda01.gif"]


def _http_get_bytes(url: str, timeout: int = 20):
    import urllib.request
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "recalbox-toolkit"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.read()
    except Exception:
        return None


def _png_bytes(img) -> bytes:
    import io
    buf = io.BytesIO()
    img.save(buf, "PNG")
    return buf.getvalue()


def raw565_bytes_to_png(data: bytes, scale: int = 2) -> bytes:
    """Image brute 128x32 RGB565 little-endian (8 192 octets) -> PNG agrandi (plus proche voisin, pixels nets). b"" si taille invalide."""
    import struct
    from PIL import Image
    if not data or len(data) < 128 * 32 * 2:
        return b""
    vals = struct.unpack("<%dH" % (128 * 32), data[:128 * 32 * 2])
    img = Image.new("RGB", (128, 32))
    img.putdata([(((v >> 11) & 31) * 255 // 31, ((v >> 5) & 63) * 255 // 63, (v & 31) * 255 // 31) for v in vals])
    return _png_bytes(img.resize((128 * scale, 32 * scale), Image.NEAREST))


def build_download_previews(kind: str) -> list:
    """Apercus [(png, legende)] d'un mode de la categorie « Download from GitHub » : "2" (_defaults), "11" (pack de GIFs), "13" (themes Recalbox).
    Best-effort : un fichier introuvable est omis ; liste vide si rien n'a pu etre recupere (hors ligne)."""
    import io
    from concurrent.futures import ThreadPoolExecutor
    import urllib.request
    from PIL import Image
    out = []
    if kind == "2":
        urls = [(n, f"{GITHUB_RAW_BASE}/{n}.raw565") for n in PREVIEW_DEFAULT_SYSTEMS]
        with ThreadPoolExecutor(6) as ex:
            res = list(ex.map(lambda u: _http_get_bytes(u[1]), urls))
        for (n, _u), data in zip(urls, res):
            png = raw565_bytes_to_png(data or b"")
            if png:
                out.append((png, n))
    elif kind == "11":
        urls = [(f.rsplit("/", 1)[1][:-4], f"{GITHUB_GIFS_RAW_BASE}/{f}") for f in PREVIEW_GIFS]
        with ThreadPoolExecutor(6) as ex:
            res = list(ex.map(lambda u: _http_get_bytes(u[1], 30), urls))
        for (n, _u), data in zip(urls, res):
            try:
                im = Image.open(io.BytesIO(data))
                im.seek(max(0, getattr(im, "n_frames", 1) // 2))
                out.append((_png_bytes(im.convert("RGB").resize((256, 64), Image.NEAREST)), n.split("_", 1)[-1][:26]))
            except Exception:
                continue
    elif kind == "13":
        man = fetch_theme_package_manifest() or {}
        jobs = []
        for name, entry in sorted((man.get("themes") or {}).items()):
            if entry.get("variant_of"):
                continue
            files = set(entry.get("files", []))
            sysn = next((s for s in PREVIEW_THEME_SYSTEMS if s + ".raw565" in files), None)
            if sysn:
                jobs.append((name, f"{theme_entry_base(entry)}/{urllib.request.quote(name)}/{sysn}.raw565"))
        with ThreadPoolExecutor(8) as ex:
            res = list(ex.map(lambda j: _http_get_bytes(j[1]), jobs))
        for (name, _u), data in zip(jobs, res):
            png = raw565_bytes_to_png(data or b"")
            if png:
                out.append((png, name))
    return out


UPDATE_MANIFEST_URL = "https://shan-aya.github.io/RecalBoxDMD/install/manifest.json"
UPDATE_RELEASES_API = "https://api.github.com/repos/shan-aya/RecalBoxDMD/releases?per_page=100"   # v121 : LISTE, pas releases/latest (le demon Pi publie dans le meme depot : une release pi-v... « latest » masquait l'alerte)
UPDATE_INSTALLER_URL = "https://shan-aya.github.io/RecalBoxDMD/install/"
UPDATE_RELEASES_PAGE = "https://github.com/shan-aya/RecalBoxDMD/releases/latest"

# v93 -- RESSOURCES DU FIRMWARE >= 4.04 : fonds d'image des widgets (widget_assets/bg/) + paquet de pages web (widget_assets/web/<hash>/pack.bin).
# Le manifeste publie porte wbg_<fichier>_size / _sha256 et webpack_hash / _size / _sha256 (voir tools/gen_widget_assets_manifest.py).
WIDGET_ASSETS_RAW_BASE = "https://raw.githubusercontent.com/shan-aya/RecalBoxDMD/main/widget_assets"

# CANAUX DE MISE A JOUR (stable / alpha) : le canal choisi par l'utilisateur (preference « update_channel », jamais « alpha » par defaut)
# decide QUELLES versions sont annoncees (manifeste, releases, fonds d'image, CHANGELOG). stable = branche `main` ; alpha = branche `alpha`
# (son manifeste docs/install/manifest.json est lu en direct sur raw.githubusercontent.com : GitHub Pages ne sert que `main`).
UPDATE_CHANNELS = {
    "stable": {"branch": "main", "manifest": UPDATE_MANIFEST_URL, "releases_api": UPDATE_RELEASES_API,
               "installer": UPDATE_INSTALLER_URL, "releases_page": UPDATE_RELEASES_PAGE, "prerelease": False},
    "alpha": {"branch": "alpha",
              "manifest": "https://raw.githubusercontent.com/shan-aya/RecalBoxDMD/alpha/docs/install/manifest.json",
              "releases_api": "https://api.github.com/repos/shan-aya/RecalBoxDMD/releases?per_page=30",
              "installer": "https://shan-aya.github.io/RecalBoxDMD/install-alpha/",
              "releases_page": "https://github.com/shan-aya/RecalBoxDMD/releases", "prerelease": True},
}
# CANAL DU BUILD : verrouille, PAS un choix de l'utilisateur. Cette ligne est reecrite automatiquement apres chaque push par le workflow
# .github/workflows/sync-installer-version.yml (etape « Lock the channel ») : "stable" sur la branche main, "alpha" sur la branche alpha.
# Une fusion alpha -> main se corrige donc toute seule ; ne pas la modifier a la main. Valeur inconnue = stable.
BUILD_CHANNEL = "alpha"
ACTIVE_CHANNEL = BUILD_CHANNEL if BUILD_CHANNEL in UPDATE_CHANNELS else "stable"


def channel_cfg(channel=None) -> dict:
    """Adresses du canal (celui passe, sinon le canal actif)."""
    return UPDATE_CHANNELS.get(channel if channel in UPDATE_CHANNELS else ACTIVE_CHANNEL, UPDATE_CHANNELS["stable"])


# v110 -- ETIQUETTE DE MATURITE PAR FONCTION (remplace la case « fonctions experimentales » : decision utilisateur du 2026-11-23). Une fonction qui ne depend d'aucune capacite du
# firmware (donc que rien ne grise) mais qui n'est pas encore validee sur la cible STABLE (Recalbox 10 + DMD stable) porte l'etiquette « experimental » : visible dans les builds
# PRE-RELEASE seulement (BUILD_CHANNEL alpha), masquee dans une release stable. PROMOTION d'une fonction = retirer son etiquette ICI, apres validation reelle sur la cible stable
# (commit « Scope: promotion », voir DEV_RULES.md). Pour le developpeur : RECALBOXDMD_EXPERIMENTAL=1 ou l'argument --experimental forcent l'affichage.
FEATURE_MATURITY = {
    "custom_logos_tab": "experimental",      # onglet Personnalisation (remplacement de logo + GIFs du jeu)
}


def feature_visible(name: str) -> bool:
    """Une fonction est visible si elle est validee (etiquette absente), ou si ce build est une pre-release, ou si le developpeur le force."""
    if FEATURE_MATURITY.get(name, "validated") != "experimental":
        return True
    if ACTIVE_CHANNEL == "alpha" or os.environ.get("RECALBOXDMD_EXPERIMENTAL") == "1" or "--experimental" in sys.argv:
        return True
    return False


def card_system(system: str):
    """Systeme a passer a text_card : None tant que la fonction « couleurs du theme » n'est pas visible (cartes d'avant, palette tiree du nom)."""
    return system if feature_visible("card_theme_colors") else None


def refresh_theme_colors(sd_dir) -> None:
    """_colors.txt de chaque theme present dans <sd_dir> : couleurs que le DMD applique aux cartes texte."""
    if not feature_visible("card_theme_colors"):
        return
    try:
        import card_colors
        n = card_colors.write_theme_colors(Path(sd_dir) / "systems" / "_defaults" / "_themes")
        if n:
            print(f"[THEMES] couleurs des cartes texte ecrites pour {n} theme(s)")
    except Exception as e:   # noqa: BLE001
        print(f"[THEMES] couleurs des cartes texte non ecrites ({type(e).__name__}: {e})")


def refresh_theme_colors_on_card():
    """Themes DEJA installes sur la carte du DMD inseree dans le PC (installes avant cette fonction : le dossier de travail ne les a pas). -> lettre de la carte, ou None."""
    if not feature_visible("card_theme_colors"):
        return None
    try:
        for d in _list_removable_drives_ex(any_target=True):
            if str(d[1]).upper() != target_media_label():
                continue
            root = Path(d[0] + "\\")
            if (root / "systems" / "_defaults" / "_themes").is_dir():
                refresh_theme_colors(root)
                return d[0]
    except Exception as e:   # noqa: BLE001
        print(f"[THEMES] carte du DMD non lue ({type(e).__name__}: {e})")
    return None


def pi_refresh_theme_colors(ip: str, progress_cb=None) -> int:
    """Themes DEJA installes sur un Raspberry Pi : lit leurs logos par Wi-Fi, calcule _colors.txt et l'envoie. Un theme non officiel qui a deja son fichier est laisse
    tel quel (il vient avec le theme). -> nombre de fichiers envoyes. Jamais d'exception."""
    if not feature_visible("card_theme_colors"):
        return 0
    sent = 0
    try:
        import card_colors
        top = pi_defaults_list(ip, "_themes")
        names = [d for d in (top or {}).get("dirs", []) if d not in card_colors.NOT_A_THEME and not d.startswith("_")]
        for k, name in enumerate(names, 1):
            if progress_cb:
                progress_cb(k, len(names), name)
            rel = f"_themes/{name}"
            listing = pi_defaults_list(ip, rel)
            if listing is None:
                print(f"[THEMES] {name} : liste illisible sur le Pi")
                continue
            have = {str(f.get("n")) for f in listing.get("files", [])}
            official = card_colors.is_official(name)
            if "_colors.txt" in have and not official:
                continue
            with tempfile.TemporaryDirectory() as tmp:
                work = Path(tmp) / name
                work.mkdir()
                complete = True
                for system in ([] if official else sorted(card_colors.RB_COLORS)):
                    logo = f"{system}.raw565"
                    if logo not in have:
                        continue
                    data = pi_defaults_get(ip, rel, logo)
                    if data is None:
                        complete = False
                        break
                    (work / logo).write_bytes(data)
                if not complete:
                    print(f"[THEMES] {name} : logos illisibles sur le Pi, couleurs non envoyees")
                    continue
                text = card_colors.theme_colors_text(work).encode("ascii")
                if not text or ("_colors.txt" in have and pi_defaults_get(ip, rel, "_colors.txt") == text):
                    continue
                (work / "_colors.txt").write_bytes(text)
                good, detail = pi_defaults_send_file(ip, rel, work / "_colors.txt")
                if good:
                    sent += 1
                else:
                    print(f"[THEMES] {name} : couleurs non envoyees ({detail})")
        if sent:
            print(f"[THEMES] couleurs des cartes texte envoyees au Pi pour {sent} theme(s)")
    except Exception as e:   # noqa: BLE001
        print(f"[THEMES] couleurs des cartes texte non envoyees au Pi ({type(e).__name__}: {e})")
    return sent


def target_channel(default=None, timeout: float = 3.0) -> str:
    """v107 -- CANAL DE LA CIBLE (point 1 de l'audit de compatibilite : les donnees suivent la cible, pas le canal du build du toolkit). Canal annonce par le DMD memorise
    (pref dmd_ip, GET /load -> fw_channel) ; DMD injoignable ou inconnu : `default`, sinon canal du build."""
    try:
        ip = (prefs.get("dmd_ip") or "").strip()
        r = _dmd_probe(ip, timeout) if ip else None
        if r and r.get("channel") in UPDATE_CHANNELS:
            return r["channel"]
    except Exception:
        pass
    return default if default in UPDATE_CHANNELS else ACTIVE_CHANNEL


def fetch_channel_manifests(timeout: int = 12) -> dict:
    """v107 : {"stable": manifeste|None, "alpha": manifeste|None} : chaque DMD est compare a la version publiee de SON canal."""
    return {ch: fetch_update_manifest(timeout=timeout, channel=ch) for ch in UPDATE_CHANNELS}


def widget_assets_base(channel=None) -> str:
    return "https://raw.githubusercontent.com/shan-aya/RecalBoxDMD/%s/widget_assets" % channel_cfg(channel)["branch"]


def fetch_update_manifest(timeout: int = 20, url: str = None, channel: str = None):
    """Manifeste d'installation publie (dict) ou None (hors ligne / illisible) -- ne leve jamais. Canal : voir UPDATE_CHANNELS."""
    import json
    import urllib.request
    try:
        req = urllib.request.Request(url or channel_cfg(channel)["manifest"], headers={"User-Agent": "recalbox-toolkit", "Cache-Control": "no-cache"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            man = json.loads(resp.read().decode("utf-8"))
        return man if isinstance(man, dict) else None
    except Exception:
        return None


def widget_assets_plan(man) -> list:
    """Fichiers a copier sur la SD d'apres le manifeste : [{rel, url, size, sha256, kind}] ; rel est relatif a la racine de la SD, url a WIDGET_ASSETS_RAW_BASE.
    Les entrees invalides (nom avec separateur, sha256 ou taille incoherents) sont ignorees."""
    plan = []
    if not isinstance(man, dict):
        return plan
    for k in sorted(man):
        m = re.fullmatch(r"wbg_(.+)_sha256", k)
        if not m:
            continue
        f = m.group(1)
        size = man.get("wbg_%s_size" % f)
        sha = str(man[k]).lower()
        if "/" in f or "\\" in f or f.startswith(".") or not isinstance(size, int) or size < 1 or not re.fullmatch(r"[0-9a-f]{64}", sha):
            continue
        plan.append({"rel": "widgets/quotes/bg/" + f, "url": "bg/" + f, "size": size, "sha256": sha, "kind": "bg"})
    for k in sorted(man):   # v94 : sprites des objets flottants du widget Liquide (firmware >= 4.18) : wspr_<nom>.spr_size / _sha256 -> widgets/liquid/<nom>.spr
        m = re.fullmatch(r"wspr_(.+)_sha256", k)
        if not m:
            continue
        f = m.group(1)
        size = man.get("wspr_%s_size" % f)
        sha = str(man[k]).lower()
        if not re.fullmatch(r"[a-z0-9]+\.spr", f) or not isinstance(size, int) or size < 12 or size > 400000 or not re.fullmatch(r"[0-9a-f]{64}", sha):
            continue
        plan.append({"rel": "widgets/liquid/" + f, "url": "liq/" + f, "size": size, "sha256": sha, "kind": "liq"})
    h = str(man.get("webpack_hash", ""))
    psha = str(man.get("webpack_sha256", "")).lower()
    psize = man.get("webpack_size")
    if re.fullmatch(r"[0-9a-f]{8}", h) and isinstance(psize, int) and psize > 0 and re.fullmatch(r"[0-9a-f]{64}", psha):
        plan.append({"rel": "web/pack_%s.bin" % h, "url": "web/%s/pack.bin" % h, "size": psize, "sha256": psha, "kind": "pack"})
    return plan


def install_widget_assets(sd_dir, manifest=None, base: str = None, timeout: int = 30, progress_cb=None):
    """Copie dans <sd_dir> les fonds d'image des widgets et le paquet de pages web du firmware publie. Retourne (installes, ignores, echecs) : listes de chemins relatifs.
    - un fond DEJA present n'est jamais ecrase (fonds personnalises) ; le paquet est identifie par son hash (nom de fichier) : present et complet = ignore, sinon ecrit ;
    - taille ET sha256 du manifeste verifies avant d'ecrire (.part puis remplacement) ; un echec n'interrompt pas les autres fichiers ;
    - apres un paquet valide, les anciens web/pack_*.bin sont supprimes ;
    - hors ligne / manifeste illisible : ([], [], []) sans exception (le DMD telecharge ces fichiers au demarrage)."""
    import hashlib
    sd_dir = Path(sd_dir)
    man = manifest if manifest is not None else fetch_update_manifest(timeout=timeout)
    plan = widget_assets_plan(man)
    base = (base or widget_assets_base()).rstrip("/")
    done, skipped, failed = [], [], []
    for i, it in enumerate(plan, 1):
        dest = sd_dir / it["rel"].replace("/", os.sep)
        if progress_cb:
            progress_cb(i, len(plan), it["rel"])
        try:
            if dest.exists():
                if it["kind"] == "bg" or dest.stat().st_size == it["size"]:
                    skipped.append(it["rel"])
                    continue
            data = _http_get_bytes(base + "/" + it["url"], timeout=timeout)
            if data is None or len(data) != it["size"] or hashlib.sha256(data).hexdigest() != it["sha256"]:
                failed.append(it["rel"])
                continue
            dest.parent.mkdir(parents=True, exist_ok=True)
            part = dest.with_name(dest.name + ".part")
            part.write_bytes(data)
            os.replace(str(part), str(dest))
            done.append(it["rel"])
            if it["kind"] == "pack":
                for old in dest.parent.glob("pack_*.bin"):
                    if old.name != dest.name:
                        try:
                            old.unlink()
                        except OSError:
                            pass
        except OSError:
            failed.append(it["rel"])
    return done, skipped, failed


def check_for_updates(current_build, timeout: int = 6) -> dict:
    """Derniere version publiee, sans jamais lever d'exception (hors ligne => champs None).

    Retourne {toolkit_latest: "9860"|None, toolkit_newer: bool, toolkit_url: str, firmware_latest: "2.36"|None, installer_url: str}.
    toolkit_newer : le numero de build de la derniere release est strictement superieur a current_build."""
    import json
    import re
    import urllib.request
    cfg = channel_cfg()          # canal actif : stable (par defaut) ou alpha -> manifeste, releases et pages differents
    out = {"toolkit_latest": None, "toolkit_newer": False, "toolkit_url": cfg["releases_page"], "channel": ACTIVE_CHANNEL,
           "firmware_latest": None, "pi_latest": None, "scripts_latest": None, "quotes_latest": None, "community_latest": None, "themes_pkg": None, "installer_url": cfg["installer"]}

    def _get(url):
        req = urllib.request.Request(url, headers={"User-Agent": "recalbox-toolkit", "Cache-Control": "no-cache"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))

    try:
        man = _get(cfg["manifest"])
        v = str(man.get("version", "")).strip()
        if re.fullmatch(r"\d+\.\d{2}", v):
            out["firmware_latest"] = v
        pv = str(man.get("pi", "")).strip()              # v82 : version du demon Raspberry Pi (le DMD trouve peut etre un Pi : sa version n'est pas celle du firmware ESP32)
        if re.fullmatch(r"\d+\.\d{2}", pv):
            out["pi_latest"] = pv
        s = str(man.get("scripts", "")).strip()          # v66 : numero d'ensemble des scripts Recalbox publies
        if re.fullmatch(r"\d+", s):
            out["scripts_latest"] = s
    except Exception:
        pass
    try:
        qm = fetch_quotes_manifest(timeout=timeout)      # v71 : revision du paquet de themes de citations
        if qm and str(qm.get("rev", "")).isdigit():
            out["quotes_latest"] = int(qm["rev"])
    except Exception:
        pass
    try:
        cm = fetch_quotes_manifest(timeout=timeout, base=QUOTES_COMMUNITY_RAW_BASE)      # Mode 15 : revision des themes de la communaute
        if cm and str(cm.get("rev", "")).isdigit() and cm.get("themes"):
            out["community_latest"] = int(cm["rev"])
    except Exception:
        pass
    try:        # v103 : revision de CHAQUE theme du paquet de logos (manifeste du PROFIL rb10 / rb11) -> avis « theme mis a jour : Mode 12 » (voir theme_pkg_changes)
        tm = fetch_theme_package_manifest(timeout=timeout)
        out["themes_pkg"] = {str(k): str((v or {}).get("rev") or "") for k, v in ((tm or {}).get("themes") or {}).items()} or None
    except Exception:
        pass
    try:
        rel = _get(cfg["releases_api"])
        if isinstance(rel, list):        # liste des releases -> la boite a outils au plus grand numero de build DU CANAL (les releases pi-v... du meme depot sont ignorees)
            best = None
            for r in rel:
                # v121 : alpha = PRE-RELEASES seulement, stable = releases normales seulement (jamais l'autre canal)
                if r.get("draft") or bool(r.get("prerelease")) != bool(cfg.get("prerelease")):
                    continue
                mm = re.search(r"^RecalBoxDMD_tool_v(\d+)$", str(r.get("tag_name", "")))
                if mm and (best is None or int(mm.group(1)) > best[0]):
                    best = (int(mm.group(1)), r)
            rel = best[1] if best else {}
        m = re.search(r"_v(\d+)$", str(rel.get("tag_name", "")))
        if m:
            out["toolkit_latest"] = m.group(1)
            out["toolkit_url"] = rel.get("html_url") or cfg["releases_page"]
            try:
                out["toolkit_newer"] = int(m.group(1)) > int(str(current_build))
            except ValueError:
                pass
    except Exception:
        pass
    return out


def toolkit_release_url(channel: str = None, timeout: int = 6) -> str:
    """v117 : page de la DERNIERE boite a outils du canal demande (alpha = la plus haute PRE-RELEASE RecalBoxDMD_tool_v<N>, stable = la plus haute release normale),
    jamais la page generique des releases : celle-ci montre en premier la release la plus recente, qui peut etre de l'AUTRE canal (cas reel : un testeur alpha
    arrivait sur la release stable). Ordre : API GitHub (autorite) -> numero « toolkit » du manifeste du canal (tag RecalBoxDMD_tool_v<N>) -> page generique du canal.
    Ne leve jamais."""
    import json
    import urllib.request
    ch = channel if channel in UPDATE_CHANNELS else ACTIVE_CHANNEL
    cfg = channel_cfg(ch)
    want_pre = bool(cfg.get("prerelease"))
    try:
        req = urllib.request.Request("https://api.github.com/repos/shan-aya/RecalBoxDMD/releases?per_page=30",
                                     headers={"User-Agent": "recalbox-toolkit", "Cache-Control": "no-cache"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            rels = json.loads(resp.read().decode("utf-8"))
        best = None
        for r in rels if isinstance(rels, list) else []:
            if r.get("draft") or bool(r.get("prerelease")) != want_pre:
                continue
            mm = re.search(r"^RecalBoxDMD_tool_v(\d+)$", str(r.get("tag_name", "")))
            if mm and (best is None or int(mm.group(1)) > best[0]):
                best = (int(mm.group(1)), r)
        if best and best[1].get("html_url"):
            return best[1]["html_url"]
    except Exception:
        pass
    try:
        man = fetch_update_manifest(timeout=timeout, channel=ch)
        n = str((man or {}).get("toolkit", "")).strip()
        if re.fullmatch(r"\d+", n):
            return "https://github.com/shan-aya/RecalBoxDMD/releases/tag/RecalBoxDMD_tool_v" + n
    except Exception:
        pass
    return cfg["releases_page"]


def changelog_url(lang: str = "en", anchor: str = "") -> str:
    """v74 : page GitHub du CHANGELOG dans la langue (fr / es ; anglais sinon). v103 : anchor = ancre de l'entree precise (voir changelog_find)."""
    return "https://github.com/shan-aya/RecalBoxDMD/blob/%s/CHANGELOG" % channel_cfg()["branch"] + {"fr": ".fr", "es": ".es"}.get(lang, "") + ".md" + ("#" + anchor if anchor else "")


_CHANGELOG_CACHE = {}


def _changelog_md(lang: str = "en", timeout: int = 6) -> str:
    """v103 : texte brut du CHANGELOG du canal dans la langue, mis en cache par (branche, langue) pendant la session ; "" hors ligne (non memorise)."""
    import urllib.request
    key = (channel_cfg()["branch"], lang if lang in ("fr", "es") else "en")
    if key in _CHANGELOG_CACHE:
        return _CHANGELOG_CACHE[key]
    url = "https://raw.githubusercontent.com/shan-aya/RecalBoxDMD/%s/CHANGELOG" % key[0] + {"fr": ".fr", "es": ".es"}.get(lang, "") + ".md"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "recalbox-toolkit", "Cache-Control": "no-cache"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            md = resp.read().decode("utf-8")
    except Exception:
        return ""
    _CHANGELOG_CACHE[key] = md
    return md


def _md_clean(part: str) -> str:
    import re
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", part).replace("**", "").replace("`", "").replace("*", "")
    s = re.sub(r"^- ", "• ", s, flags=re.M)
    return re.sub(r"\n{3,}", "\n\n", s).strip()


def _gh_anchor(heading: str) -> str:
    """v103 : ancre GitHub d'un titre Markdown (minuscules, ponctuation retiree, espaces -> tirets ; les accents sont gardes)."""
    import re
    s = re.sub(r"[`*_\[\]]", "", heading.strip().lower())
    s = re.sub(r"[^\w\s-]", "", s, flags=re.U)
    return re.sub(r"\s", "-", s)


def changelog_find(lang: str = "en", token: str = "", scripts: str = "", timeout: int = 6):
    """v103 : entree PRECISE du CHANGELOG pour un avis de mise a jour, ou None (hors ligne / pas d'entree).
    token   = numero de version du composant (firmware « 4.33 », demon Pi « 3.96 », toolkit « 177102 ») : premiere entree (la plus recente) dont le TITRE le contient ;
    scripts = numero d'ensemble des scripts Recalbox (« 11 ») : premiere entree qui parle d'un « lot / bundle / lote / scripts » portant ce numero (titre ou texte).
    Retourne {"heading": ..., "text": texte nettoye de l'entree, "anchor": ancre GitHub}."""
    import re
    md = _changelog_md(lang, timeout)
    if not md:
        return None
    parts = re.split(r"^## ", md.replace("\r", ""), flags=re.M)[1:]
    if token:
        pat = re.compile(r"(?<![\d.])" + re.escape(str(token)) + r"(?![\d])")
        pick = next((p for p in parts if pat.search(p.split("\n", 1)[0])), None)
    elif scripts:
        n = re.escape(str(scripts))
        # « lot de scripts n°9 », « scripts bundle 9 », « lote n.º 9 », « scripts Recalbox version 10 » ; JAMAIS « script v11 » (version d'UN script, pas du lot)
        pat = re.compile(r"(?:bundle|lots?|lotes?|ensemble|conjunto)[^\n\d]{0,40}?" + n + r"(?![\d.])|(?:scripts Recalbox|Recalbox scripts)\s+(?:version|versi[oó]n|n°|no\.|n\.º|nº)\s*" + n + r"(?![\d.])", re.I)
        pick = next((p for p in parts if pat.search(p)), None)
        if pick is not None and not pat.search(pick.split("\n", 1)[0]):
            # v105 : le lot n'est cite que DANS une ligne de cette entree (dont le titre parle du firmware / du demon / du toolkit) : seule(s) cette(s) ligne(s) comptent
            head, _, body = pick.partition("\n")
            sel = [b for b in re.split(r"\n(?=- )", body) if pat.search(b)]
            return {"heading": head.strip(), "text": _md_clean(head.strip().split(" \u2014 ")[0] + "\n\n" + "\n".join(sel)), "anchor": _gh_anchor(head)}
    else:
        return None
    if pick is None:
        return None
    head, _, body = pick.partition("\n")
    return {"heading": head.strip(), "text": _md_clean(head.strip() + "\n\n" + body), "anchor": _gh_anchor(head)}


def fetch_changelog_text(lang: str = "en", timeout: int = 6, max_chars: int = 1500, token: str = "", scripts: str = "") -> str:
    """v74 : texte des DERNIERES entrees du CHANGELOG (mise en forme Markdown retiree, ~1 500 caracteres) pour la bulle de survol des avis de mise a jour ; "" hors ligne.
    v103 : avec token / scripts, SEULE l'entree de ce composant (voir changelog_find) ; "" si elle n'existe pas (la bulle reste vide plutot que d'afficher d'autres composants)."""
    import re
    if token or scripts:
        e = changelog_find(lang, token=token, scripts=scripts, timeout=timeout)
        out = e["text"] if e else ""
    else:
        md = _changelog_md(lang, timeout)
        if not md:
            return ""
        out = ""
        for part in re.split(r"^## ", md.replace("\r", ""), flags=re.M)[1:]:
            if len(out) >= 1300:
                break
            out += ("\n\n" if out else "") + _md_clean(part)
    if len(out) > max_chars:
        out = re.sub(r"\s+\S*$", "", out[:max_chars]) + " …"
    return out


# v103 -- CANAL DE LA RECALBOX : firmware / toolkit STABLE sur une Recalbox stable, ALPHA sur une Recalbox patron / alpha (regle de l'utilisateur, 2026-11-23).
# v109 -- PROFIL DE COMPATIBILITE RECALBOX (regle de l'utilisateur, 2026-11-23) : la version MAJEURE decide du profil (rb10 = Recalbox 10.x, rb11 = Recalbox >= 11) ;
# « patron / alpha / beta » n'est qu'un indicateur de MATURITE (acces anticipe), jamais un profil : sinon la sortie de la Recalbox 11 STABLE (« 11.0 », numerique)
# serait prise pour une Recalbox 10. Les DEUX tables ci-dessous sont les SEULS endroits a modifier le jour de la PROMOTION (voir DEV_RULES.md, « Promotion »).
PROFILE_OK_CHANNELS = {"rb10": ("stable",), "rb11": ("alpha",)}      # canaux de firmware / toolkit acceptes pour ce profil (le 1er = celui conseille) ; PROMOTION 11.0 : "rb11": ("stable", "alpha")
PROFILE_SCRIPTS_CHANNEL = {"rb10": "stable", "rb11": "alpha"}         # canal (= branche GitHub) des scripts du Mode 9 pour ce profil ; PROMOTION 11.0 : "rb11": "stable"


def recalbox_profile_of(version) -> str:
    """« 10.1.1 » -> "rb10" ; « 11.0 », « 11.0-patron-3.2 » -> "rb11" ; vide / illisible -> "" (aucun avis)."""
    m = re.match(r"\s*(\d+)", str(version or ""))
    if not m:
        return ""
    ps = theme_profiles()
    return ([p for p in ps if _profile_major(p) <= int(m.group(1))] or ps[:1])[-1]      # v133 : le plus recent profil connu qui ne depasse pas cette version


def recalbox_is_prerelease(version) -> bool:
    """Acces anticipe (patron / alpha / beta / rc) : indicateur de MATURITE, pas de compatibilite."""
    return bool(re.search(r"alpha|patron|beta|\brc\b", str(version or "").lower()))


def recalbox_ok_channels(version) -> tuple:
    return PROFILE_OK_CHANNELS.get(recalbox_profile_of(version), ())


def recalbox_channel_of(version) -> str:
    """Canal CONSEILLE pour cette Recalbox (1er de PROFILE_OK_CHANNELS), "" si inconnu. Conserve pour les appelants existants."""
    ok = recalbox_ok_channels(version)
    return ok[0] if ok else ""


def recalbox_channel_mismatch(rb_version, dmd_channel, toolkit_channel) -> dict:
    """Ecart entre le PROFIL de la Recalbox et le canal du firmware du DMD (si trouve) / de la boite a outils.
    Retourne {"rb": "STABLE|ALPHA" (maturite affichee), "who": "dmd"|"toolkit"|"both", "want": canal conseille, "ok": canaux acceptes} ou {}."""
    ok = recalbox_ok_channels(rb_version)
    if not ok:
        return {}
    bad_dmd = bool(dmd_channel) and dmd_channel not in ok
    bad_tk = bool(toolkit_channel) and toolkit_channel not in ok
    if not (bad_dmd or bad_tk):
        return {}
    return {"rb": "alpha" if recalbox_is_prerelease(rb_version) else "stable", "who": "both" if (bad_dmd and bad_tk) else ("dmd" if bad_dmd else "toolkit"),
            "want": ok[0], "ok": ok}


def read_recalbox_version(host: str, timeout: float = 4.0) -> str:
    """v103 : version de la Recalbox (contenu de /recalbox/recalbox.version) lue en SSH LECTURE SEULE (identifiants par defaut), ou "".
    Silencieuse : jamais d'exception, aucun message, ET AUCUNE installation de paramiko (c'est une verification de fond, pas une action de l'utilisateur)."""
    if not host or not is_recalbox_ssh_reachable(host, 1.5):
        return ""
    try:
        import paramiko
    except Exception:
        return ""
    client = None
    try:
        client = paramiko.SSHClient()
        client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        client.connect(host, username=RECALBOX_SSH_USER, password=RECALBOX_SSH_PASSWORD, timeout=timeout, banner_timeout=timeout,
                       auth_timeout=timeout, look_for_keys=False, allow_agent=False)
        _i, out, _e = client.exec_command("cat /recalbox/recalbox.version 2>/dev/null | head -c 80", timeout=timeout)
        lines = out.read().decode("utf-8", "replace").strip().splitlines()
        return lines[0].strip() if lines else ""
    except Exception:
        return ""
    finally:
        try:
            if client:
                client.close()
        except Exception:
            pass


def scripts_state(installed, rb_age, latest) -> str:
    """Etat des scripts Recalbox vu par le DMD : "outdated" | "ok" | "unknown".

    installed : numero annonce par dmd_udp_resync (chaine, vide si rien annonce) ; rb_age : secondes depuis le 1er paquet de la
    Recalbox. Rien annonce alors que la Recalbox parle depuis >= 90 s = scripts anciens (avant v11) -> "outdated". Recalbox absente
    ou trop recente pour conclure -> "unknown" (aucun avis)."""
    try:
        lat = int(str(latest or "").strip())
    except ValueError:
        return "unknown"
    inst = str(installed or "").strip()
    if inst.isdigit():
        return "outdated" if int(inst) < lat else "ok"
    try:
        age = int(rb_age or 0)
    except (TypeError, ValueError):
        age = 0
    return "outdated" if age >= 90 else "unknown"


def fw_version_num(v) -> int:
    """"2.37" -> 237 ; 0 si absent ou invalide."""
    import re
    m = re.fullmatch(r"(\d+)\.(\d{2})", str(v or "").strip())
    return int(m.group(1)) * 100 + int(m.group(2)) if m else 0


def _dmd_port_open(ip: str, timeout: float) -> bool:
    import socket
    try:
        with socket.create_connection((ip, 80), timeout=timeout):
            return True
    except OSError:
        return False


def _dmd_probe(ip: str, timeout: float = 8.0):
    """GET /load : {ip, version} si l'hote est un DMD (signature : champ brightness), sinon None."""
    import json
    import urllib.request
    try:
        req = urllib.request.Request(f"http://{ip}/load", headers={"User-Agent": "recalbox-toolkit"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            d = json.loads(resp.read(200000).decode("utf-8", "replace"))
        if isinstance(d, dict) and "brightness" in d:
            v = str(d.get("fw_version") or "").strip()
            try:
                age = int(str(d.get("rb_age") or "0"))
            except ValueError:
                age = 0
            # v82 : champ « platform » ("rpi" / "esp32", annonce par le firmware 3.97+ et le demon Pi 3.72+) ; sinon « boot_reason » vaut « raspberry-pi » sur un Pi (un ESP32 y met sa cause de reset) : meme requete
            plat = str(d.get("platform") or "").strip().lower()
            # v100 : canal du firmware (champ « fw_channel », firmware >= 4.28 / demon Pi >= 3.93) ; absent = firmware anterieur aux canaux = STABLE
            fch = str(d.get("fw_channel") or "").strip().lower()
            # v104 : Recalbox(s) liees a ce DMD (« recalbox_ip » = liste separee par des virgules ; « recalbox_active » = celle qui l'alimente en ce moment) : plusieurs DMD / une Recalbox ou un DMD / plusieurs Recalbox
            rbs = [x.strip() for x in str(d.get("recalbox_ip") or "").split(",") if x.strip()]
            if "census" not in d:   # v126 : ancien firmware / demon sans recensement integre : le toolkit le rattrape (fil en arriere-plan, jamais bloquant)
                census_catchup_async(ip, v, "alpha" if fch == "alpha" else "stable",
                                     "rpi" if (plat == "rpi" or (not plat and str(d.get("boot_reason") or "").strip() == "raspberry-pi")) else "esp32")
            return {"ip": ip, "version": v or None, "scripts": str(d.get("scripts_bundle") or "").strip(), "rb_age": age,
                    "rb_ips": rbs, "rb_active": str(d.get("recalbox_active") or "").strip(),
                    "caps": {"game_gifs": "feat_game_gifs" in d},   # v108 : CAPACITES annoncees par /load (cles presentes) : les fonctions se grisent sur une cible qui ne les annonce pas, jamais d'apres un nom de canal
                    "channel": "alpha" if fch == "alpha" else "stable",
                    "platform": plat or None,
                    "utf8_names": str(d.get("utf8_names") or "").strip() == "1",
                    "wifi_ip": str(d.get("wifi_cur_ip") or "").strip(),      # adresse de SON interface Wi-Fi : sert a reconnaitre un meme Pi vu par deux adresses (Ethernet + Wi-Fi)
                    "wired": str(d.get("net_wired") or "").strip() == "1",      # demon Pi >= 4.02 : liaison Ethernet active (le toolkit joint le DMD par son adresse IP, quelle que soit l'interface)
                    "is_pi": plat == "rpi" if plat else str(d.get("boot_reason") or "").strip() == "raspberry-pi"}
    except Exception:
        pass
    return None


# v126 -- RECENSEMENT ANONYME : RATTRAPAGE DES DMD SANS ENVOI INTEGRE. Protocole : F:\RETROBOXLED_stats\README.md (meme serveur que le firmware 4.32 / 4.41 et le demon Pi 4.07).
CENSUS_URL = "http://rbdmd-stats.retroboxled.workers.dev/dmd"   # HTTP simple, comme le DMD
CENSUS_PERIOD_S = 30 * 86400
_census_lock = threading.Lock()
_census_done = set()   # adresses deja traitees pendant cette session (_dmd_probe est appele souvent)


def census_mac_from_arp(ip: str) -> str:
    """MAC du DMD lue dans la table ARP de Windows (« AA:BB:CC:DD:EE:FF »), ou "" : un DMD derriere un routeur n'y figure pas (sa MAC serait celle du routeur, jamais utilisee)."""
    import re
    import subprocess
    if sys.platform != "win32":
        return ""
    try:
        out = subprocess.run(["arp", "-a", ip], capture_output=True, timeout=5, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0)).stdout
        txt = out.decode("ascii", "replace")
    except Exception:   # noqa: BLE001
        return ""
    for line in txt.splitlines():
        parts = line.split()
        if len(parts) >= 2 and parts[0] == ip and re.fullmatch(r"(?:[0-9a-fA-F]{2}-){5}[0-9a-fA-F]{2}", parts[1]):
            mac = parts[1].replace("-", ":").upper()
            return "" if mac in ("FF:FF:FF:FF:FF:FF", "00:00:00:00:00:00") else mac
    return ""


def census_id(mac: str) -> str:
    """16 premiers octets de SHA-256("rbdmd:" + MAC) en hexadecimal : pour un ESP32, identique a l'identifiant envoye par le DMD lui-meme."""
    import hashlib
    return hashlib.sha256(("rbdmd:" + mac).encode("ascii")).hexdigest()[:32]


def census_catchup(ip: str, fw: str, channel: str, platform: str) -> str:
    """Envoie (au plus une fois par version / branche, ou tous les 30 jours) la ligne d'un DMD qui ne s'annonce pas lui-meme. Retourne l'etat (journal / essais)."""
    import json
    import re
    import time
    import urllib.parse
    import urllib.request
    try:
        import RecalBoxDMD_prefs as prefs
    except Exception:   # noqa: BLE001
        return "prefs indisponibles"
    if (prefs.get("anon_stats") or "1") == "0":
        return "coupe (anon_stats=0)"
    if not re.fullmatch(r"\d\.\d{2}", fw or "") or channel not in ("stable", "alpha") or platform not in ("esp32", "rpi"):
        return "version / branche / plateforme inconnues"
    mac = census_mac_from_arp(ip)
    if not mac:
        return "MAC introuvable (DMD hors du reseau local ?)"
    alias = census_id(mac)
    tag = f"{fw}/{channel}"
    try:
        sent = json.loads(prefs.get("census_sent") or "{}")
        if not isinstance(sent, dict):
            sent = {}
    except ValueError:
        sent = {}
    last = str(sent.get(alias) or "")
    now = int(time.time())
    if "|" in last:
        ltag, lts = last.split("|", 1)
        if ltag == tag and lts.isdigit() and now - int(lts) < CENSUS_PERIOD_S:
            return "deja envoye"
    body = urllib.parse.urlencode({"id": alias, "p": platform, "fw": fw, "ch": channel, "src": "toolkit"}).encode("ascii")
    try:
        req = urllib.request.Request(CENSUS_URL, data=body, method="POST",
                                     headers={"Content-Type": "application/x-www-form-urlencoded", "User-Agent": "recalbox-toolkit"})
        with urllib.request.urlopen(req, timeout=8) as resp:
            status = resp.status
    except Exception as e:   # noqa: BLE001
        return f"echec ({type(e).__name__})"
    if status != 204:
        return f"echec (HTTP {status})"
    try:   # relu juste avant l'ecriture : deux DMD traites en meme temps ne s'effacent pas
        cur = json.loads(prefs.get("census_sent") or "{}")
        cur = cur if isinstance(cur, dict) else {}
    except ValueError:
        cur = {}
    cur[alias] = f"{tag}|{now}"
    prefs.set("census_sent", json.dumps(cur, separators=(",", ":")))
    return "envoye"


def census_catchup_async(ip: str, fw, channel: str, platform: str) -> None:
    """Lance census_catchup() dans un fil en arriere-plan, une fois par adresse et par session ; aucune exception ne remonte."""
    with _census_lock:
        if ip in _census_done:
            return
        _census_done.add(ip)

    def run():
        try:
            census_catchup(ip, str(fw or ""), channel, platform)
        except Exception:   # noqa: BLE001
            pass
    threading.Thread(target=run, name="census", daemon=True).start()


DMD_MDNS_NAME = "dmd-marquee.local"   # nom annonce par le firmware (MDNS.begin("dmd-marquee"))
LAST_FIND_DMD_REPORT = ""   # v80 : derniere recherche (adresses essayees, reseaux balayes) -- affichee quand le DMD n'est pas trouve


def _local_ipv4_prefixes() -> list:
    """v80 : prefixes /24 de TOUTES les interfaces IPv4 actives (interface « principale » devinee par le routage en premier ; VPN, WSL, Hyper-V ou plusieurs cartes ne cachent plus le reseau du DMD).
    Ignore boucle locale (127.), APIPA (169.254.) et les adresses invalides."""
    import socket
    found = []

    def add(ip):
        parts = str(ip).split(".")
        if len(parts) != 4 or not all(p.isdigit() for p in parts):
            return
        if parts[0] in ("0", "127") or (parts[0] == "169" and parts[1] == "254"):
            return
        pre = ".".join(parts[:3])
        if pre not in found:
            found.append(pre)

    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("10.255.255.255", 1))   # aucun paquet envoye : sert a connaitre l'interface principale
        add(s.getsockname()[0])
        s.close()
    except OSError:
        pass
    try:
        for info in socket.getaddrinfo(socket.gethostname(), None, socket.AF_INET):
            add(info[4][0])
    except OSError:
        pass
    return found


def _resolve_mdns(name: str, timeout: float = 2.5):
    """v80 : adresse IPv4 d'un nom .local (mDNS de Windows), ou None. Dans un fil a part : la resolution peut bloquer plus que le delai voulu."""
    import socket
    from concurrent.futures import ThreadPoolExecutor
    ex = ThreadPoolExecutor(max_workers=1)
    try:
        return ex.submit(socket.gethostbyname, name).result(timeout=timeout)
    except Exception:
        return None
    finally:
        ex.shutdown(wait=False)


def find_dmd(known_ip=None, scan_timeout: float = 1.0):
    """Trouve le DMD sur le reseau local et lit sa version de firmware (None si introuvable, jamais d'exception).

    Ordre : IP memorisee, nom dmd-marquee.local (mDNS), 192.168.0.51 / .52, puis balayage du /24 de CHAQUE interface IPv4 active
    (connexion TCP seule puis GET /load sur les hotes qui repondent ; deuxieme passe plus patiente si rien). Lecture par le
    RESEAU (Wi-Fi), jamais par le port serie : le toolkit n'est pas branche au DMD en usage normal. Cas courant (IP memorisee) = une
    seule requete HTTP. v80 : LAST_FIND_DMD_REPORT garde le detail de la recherche."""
    global LAST_FIND_DMD_REPORT
    import socket
    from concurrent.futures import ThreadPoolExecutor
    report = []
    try:
        tried = []
        # UNE seule requete par adresse candidate (pas de test de port separe) : le serveur web du DMD est mono-tache et fragile
        # sous rafale de connexions (constate le 03/10 : plusieurs sondages rapproches pendant la lecture d'un GIF ont retarde
        # la reception du DMD d'environ 18 s pendant quelques minutes, retabli seul ensuite).
        candidates = [known_ip]
        if known_ip:
            report.append(f"IP memorisee {known_ip}")
        r = _probe_known(candidates, tried, report)
        if r:
            LAST_FIND_DMD_REPORT = "; ".join(report)
            return r
        mdns_ip = _resolve_mdns(DMD_MDNS_NAME)
        report.append(f"{DMD_MDNS_NAME} -> {mdns_ip or 'non resolu'}")
        r = _probe_known([mdns_ip, "192.168.0.51", "192.168.0.52"], tried, report)
        if r:
            LAST_FIND_DMD_REPORT = "; ".join(report)
            return r
        pi_ip = _resolve_mdns("rbpidmd.local")      # DMD Raspberry Pi (Ethernet ou Wi-Fi) : son nom mDNS, avant le balayage du reseau
        report.append(f"rbpidmd.local -> {pi_ip or 'non resolu'}")
        r = _probe_known([pi_ip], tried, report)
        if r:
            LAST_FIND_DMD_REPORT = "; ".join(report)
            return r
        prefixes = _local_ipv4_prefixes()
        report.append("reseaux balayes : " + (", ".join(p + ".0/24" for p in prefixes) or "aucun (pas d'interface IPv4 active)"))
        for timeout in (scan_timeout, scan_timeout * 2.5):
            for prefix in prefixes:
                hosts = [f"{prefix}.{i}" for i in range(1, 255) if f"{prefix}.{i}" not in tried]
                with ThreadPoolExecutor(max_workers=64) as ex:
                    opened = [h for h, ok in zip(hosts, ex.map(lambda h: _dmd_port_open(h, timeout), hosts)) if ok]
                for h in opened:
                    r = _dmd_probe(h, 5.0)
                    if r:
                        LAST_FIND_DMD_REPORT = "; ".join(report)
                        return r
                report.append(f"{prefix}.0/24 : {len(opened)} hote(s) avec le port 80 ouvert, aucun DMD (delai {timeout:g} s)")
    except Exception as e:
        report.append(f"erreur : {type(e).__name__}: {e}")
    LAST_FIND_DMD_REPORT = "; ".join(report)
    return None


def find_dmds(known_ips=None, scan_timeout: float = 0.6, scan: bool = True) -> list:
    """v104 : TOUS les DMD du reseau local (ESP32 et Raspberry Pi), sans s'arreter au premier : adresses memorisees, nom mDNS, 192.168.0.51 / .52, puis balayage du /24
    de chaque interface (connexion TCP seule puis GET /load sur les hotes qui repondent). Chaque element = le dict de _dmd_probe (ip, version, channel, platform, is_pi,
    scripts, rb_age, rb_ips, rb_active). Liste vide si rien ; jamais d'exception. Sert aux avis de mise a jour : plusieurs DMD / une Recalbox ou un DMD / plusieurs Recalbox."""
    from concurrent.futures import ThreadPoolExecutor
    found, tried = [], set()
    try:
        # v202 : detection EN PARALLELE (avant : noms mDNS resolus l'un apres l'autre, puis chaque adresse candidate sondee a la suite avec un delai de 6 s, puis le balayage du /24 :
        # plus de 20 s quand .52 n'existe pas). Maintenant : noms mDNS resolus ensemble, adresses candidates sondees ensemble (3 s) pendant que le /24 est balaye. Toujours UNE seule requete
        # HTTP par adresse (le serveur web du DMD est mono-tache), jamais deux sur la meme.
        names = [DMD_MDNS_NAME, "rbpidmd.local"] if scan else []

        def _scan_prefix(prefix):
            hosts = [f"{prefix}.{i}" for i in range(1, 255)]
            with ThreadPoolExecutor(max_workers=64) as ex2:
                return [h for h, ok in zip(hosts, ex2.map(lambda h: _dmd_port_open(h, scan_timeout), hosts)) if ok]

        prefixes = _local_ipv4_prefixes() if scan else []
        with ThreadPoolExecutor(max_workers=8) as ex:
            f_scan = [ex.submit(_scan_prefix, p) for p in prefixes]      # le balayage du /24 part tout de suite, pendant la resolution mDNS (lente : 2-3 s)
            resolved = list(ex.map(_resolve_mdns, names))
            cand = []
            for ip in [i for i in (known_ips or []) if i] + resolved + (["192.168.0.51", "192.168.0.52"] if scan else []):   # scan=False (tests) : uniquement les adresses donnees
                if ip and ip not in cand:
                    cand.append(ip)
            tried.update(cand)
            f_cand = [ex.submit(_dmd_probe, ip, 3.0) for ip in cand]
            for f in f_cand:
                r = f.result()
                if r:
                    found.append(r)
            opened = []
            for f in f_scan:
                opened.extend(f.result())
        for h in opened:
            if h not in tried:
                tried.add(h)
                r = _dmd_probe(h, 5.0)
                if r:
                    found.append(r)
    except Exception:
        pass
    seen, out = set(), []
    for r in found:
        if r["ip"] not in seen:
            seen.add(r["ip"])
            out.append(r)
    return dedupe_dmds(out)


def dedupe_dmds(dmds: list) -> list:
    """Un Raspberry Pi branche en Ethernet ET connecte en Wi-Fi repond sur deux adresses : il serait compte comme DEUX DMD (« plusieurs DMD »). Chaque DMD annonce l'adresse de SON
    interface Wi-Fi (wifi_cur_ip) : si cette adresse est celle d'un autre DMD de la liste (meme plateforme), c'est le meme appareil. On garde l'adresse FILAIRE (Ethernet), la plus stable,
    et on note l'autre dans « alt_ips »."""
    out = list(dmds or [])
    drop = set()
    for r in out:
        w = r.get("wifi_ip") or ""
        if not w or w == r["ip"]:
            continue
        for s in out:
            if s is not r and s["ip"] == w and s.get("platform") == r.get("platform"):
                drop.add(s["ip"])
                r["alt_ips"] = list(r.get("alt_ips") or []) + [s["ip"]]
    return [r for r in out if r["ip"] not in drop]


def read_recalbox_versions(hosts, timeout: float = 4.0) -> dict:
    """v104 : {adresse: version} pour chaque Recalbox de la liste (lecture SSH silencieuse, en parallele ; adresse sans reponse = absente du resultat)."""
    from concurrent.futures import ThreadPoolExecutor
    hs = [h for h in dict.fromkeys(hosts or []) if h]
    if not hs:
        return {}
    with ThreadPoolExecutor(max_workers=min(4, len(hs))) as ex:
        vs = list(ex.map(lambda h: read_recalbox_version(h, timeout), hs))
    out = {h: v for h, v in zip(hs, vs) if v}
    remember_recalbox_versions(out)
    return out


def remember_recalbox_versions(versions: dict) -> None:
    """v122 : derniere version lue de chaque Recalbox (preference « rb_versions_seen ») : le rapport de diagnostic la donne meme Recalbox eteinte. Silencieuse."""
    if not versions:
        return
    try:
        import RecalBoxDMD_prefs as prefs
        seen = prefs.get("rb_versions_seen")
        seen = dict(seen) if isinstance(seen, dict) else {}
        at = time.strftime("%Y-%m-%d %H:%M")
        seen.update({h: {"v": v, "at": at} for h, v in versions.items() if v})
        prefs.set("rb_versions_seen", seen)
    except Exception:   # noqa: BLE001
        pass


def _probe_known(ips, tried, report):
    """v80 : sonde chaque adresse candidate une seule fois (liste `tried` partagee) ; le DMD si l'une repond."""
    for ip in ips:
        if ip and ip not in tried:
            tried.append(ip)
            r = _dmd_probe(ip, 6.0)
            if r:
                return r
            report.append(f"{ip} : pas de DMD")
    return None


OTA_MIN_FW_NUM = 244   # 2.44 : premier firmware avec deux emplacements de mise a jour (table de partitions min_spiffs) et la route POST /ota/start


def mode14_latest(dmd, manifests):
    """v112 (campagne P3) -- version publiee COMPARABLE a celle de ce DMD : cle « pi » pour un Pi, « version » pour un ESP32, dans le manifeste de SON canal. Avant : le Mode 14
    comparait la version d'un Pi (3.98) au numero de firmware ESP32 publie (4.33) et lui proposait une « mise a jour » alors qu'il etait a jour."""
    man = (manifests or {}).get((dmd or {}).get("channel") or "stable") or {}
    v = str(man.get("pi" if (dmd or {}).get("is_pi") else "version") or "").strip()
    return v or None


def mode14_state(dmd, latest) -> str:
    """"too_old" (ESP32 < 2.44 : pas d'OTA) | "offline" (version publiee inconnue) | "uptodate" | "available". Un Pi n'est jamais « too_old » : son demon a /ota/start depuis le jalon 6."""
    if not (dmd or {}).get("is_pi") and not dmd_supports_ota((dmd or {}).get("version")):
        return "too_old"
    if not latest:
        return "offline"
    if fw_version_num(latest) <= fw_version_num((dmd or {}).get("version")):
        return "uptodate"
    return "available"


def dmd_supports_ota(version) -> bool:
    """Le firmware flashe peut-il se mettre a jour par Wi-Fi ? (False pour 2.43 et avant : reinstallation USB unique necessaire.)"""
    return fw_version_num(version) >= OTA_MIN_FW_NUM


def _dmd_http(ip: str, path: str, method: str = "GET", timeout: float = 8.0) -> str:
    import urllib.request
    req = urllib.request.Request(f"http://{ip}{path}", data=(b"" if method == "POST" else None), method=method,
                                 headers={"User-Agent": "recalbox-toolkit"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read(200000).decode("utf-8", "replace")


def dmd_ota_start(ip: str, force: bool = False) -> bool:
    """Demande au DMD de se mettre a jour depuis GitHub (POST /ota/start). Il redemarre en mode mise a jour ; True si la demande est acceptee."""
    try:
        # v87 : lang=<langue du toolkit> -> le firmware >= 3.99 la memorise (language=) et affiche « UPDATE » / « ACTUALIZAR » au boot de mise a jour ; ignore par les firmwares plus anciens
        q = "lang=" + (CURRENT_LANG if CURRENT_LANG in ("fr", "en", "es") else "en")
        return "OK" in _dmd_http(ip, "/ota/start?" + ("force=1&" if force else "") + q, "POST", 10.0)
    except Exception:
        return False


def _dmd_ota_read(ip: str):
    """(version, ota_last) lus sur GET /load, ou None si le DMD ne repond pas (redemarrage en cours)."""
    import json
    import time
    try:
        d = json.loads(_dmd_http(ip, f"/load?_={int(time.time())}", "GET", 4.0))
        return str(d.get("fw_version") or ""), str(d.get("ota_last") or "")
    except Exception:
        return None


def dmd_ota_wait(ip: str, progress_cb=None, timeout: float = 360.0, poll: float = 3.0, _read=None, _sleep=None, _now=None) -> dict:
    """Attend la fin de la mise a jour demandee par dmd_ota_start().

    Le firmware ecrit ota_last="en-cours" avant de redemarrer, puis "ok:<version>" | "ok:deja-a-jour(...)" | "echec:<cause>" ;
    le DMD ne repond pas pendant ses redemarrages. Retourne {"state": "ok"|"uptodate"|"fail"|"timeout", "detail": str, "version": str}.
    progress_cb(secondes_ecoulees) est appele a chaque interrogation. _read/_sleep/_now : injection pour les tests."""
    import time
    read = _read or (lambda: _dmd_ota_read(ip))
    sleep = _sleep or time.sleep
    now = _now or time.monotonic
    t0 = now()
    while True:
        sleep(poll)
        elapsed = now() - t0
        if elapsed > timeout:
            return {"state": "timeout", "detail": "", "version": ""}
        if progress_cb:
            progress_cb(int(elapsed))
        r = read()
        if not r:
            continue
        ver, last = r
        if last in ("", "en-cours"):
            continue
        if last.startswith("ok:deja"):
            return {"state": "uptodate", "detail": last[3:], "version": ver}
        if last.startswith("ok:"):
            return {"state": "ok", "detail": last[3:], "version": ver}
        return {"state": "fail", "detail": last[6:] if last.startswith("echec:") else last, "version": ver}


# ----------------------------------------------------------------------------------------------------------------------
#  ANIMATION DE DEMARRAGE DU DMD (logo Shan_ayA) -- Mode 19 (envoi Wi-Fi) et Mode 1 (carte SD)
#  Fichier : 100 images 128x32 RGB565 a la suite (819 200 octets), lu par le firmware >= 3.61 dans <SD>/gifs/_boot/boot_anim.raw565pack.
#  Verification : empreinte FNV-1a 32 bits des images entieres, la meme que celle du log serie [BOOTANIM] et de GET /boot-anim (firmware >= 3.62).
# ----------------------------------------------------------------------------------------------------------------------
BOOT_ANIM_FRAME_BYTES = 128 * 32 * 2
BOOT_ANIM_SD_REL = "gifs/_boot/boot_anim.raw565pack"
# v77 : les animations ont leur PROPRE dossier du depot (boot_anim/, « binaries/ » est reserve au firmware) ; l'ancien emplacement binaries/boot_anim/ est CONSERVE : les
# firmwares 3.63 a 3.82 y telechargent leurs animations (adresse ecrite dans leur code), on l'essaie en repli.
BOOT_ANIM_RAW_BASES = ("https://raw.githubusercontent.com/shan-aya/RecalBoxDMD/main/boot_anim",
                       "https://raw.githubusercontent.com/shan-aya/RecalBoxDMD/main/binaries/boot_anim")
BOOT_ANIM_RAW_BASE = BOOT_ANIM_RAW_BASES[0]
BOOT_SEASON_NAMES = ("halloween", "noel", "nouvelan", "valentin", "paques")
BOOT_ANIM_MIN_FW_NUM = 362   # 3.62 : premiere version avec GET /boot-anim (verification de la copie par Wi-Fi)


def boot_anim_fnv(data: bytes) -> str:
    """FNV-1a 32 bits (8 chiffres hexa) des IMAGES ENTIERES de data : exactement ce que calcule le firmware."""
    h = 2166136261
    for b in bytes(data)[: (len(data) // BOOT_ANIM_FRAME_BYTES) * BOOT_ANIM_FRAME_BYTES]:
        h = ((h ^ b) * 16777619) & 0xFFFFFFFF
    return "%08x" % h


def boot_anim_info(data: bytes, source: str = "") -> dict:
    return {"bytes": len(data), "frames": len(data) // BOOT_ANIM_FRAME_BYTES, "fnv": boot_anim_fnv(data), "source": source}


def _boot_anim_manifest(timeout: float = 60.0) -> dict:
    """boot_anim/manifest.json du depot (repli : binaries/boot_anim/) : {"frames": 100, "files": {"boot_anim": {file, bytes, sha256}, ...}, "_base": adresse retenue}."""
    import json
    import urllib.request
    last = None
    for base in BOOT_ANIM_RAW_BASES:
        try:
            req = urllib.request.Request(f"{base}/manifest.json", headers={"User-Agent": "recalbox-toolkit"})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                man = json.loads(resp.read(200_000).decode("utf-8"))
            man["_base"] = base
            return man
        except Exception as e:
            last = e
    raise last


def _boot_anim_check(data: bytes) -> None:
    if len(data) < 2 * BOOT_ANIM_FRAME_BYTES or len(data) % BOOT_ANIM_FRAME_BYTES:
        raise ValueError(f"fichier d'animation invalide ({len(data)} octets, multiple de {BOOT_ANIM_FRAME_BYTES} attendu)")


def _boot_anim_download(entry: dict, timeout: float) -> bytes:
    import hashlib
    import urllib.request
    req = urllib.request.Request(f"{entry.get('_base') or BOOT_ANIM_RAW_BASE}/{entry['file']}", headers={"User-Agent": "recalbox-toolkit"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        data = resp.read(8_000_000)
    if len(data) != int(entry["bytes"]) or hashlib.sha256(data).hexdigest() != str(entry["sha256"]).lower():
        raise ValueError(f"{entry['file']} : telechargement incomplet ou corrompu")
    return data


def fetch_boot_anim(local_path=None, timeout: float = 60.0):
    """-> (data, info) : l'animation PAR DEFAUT. local_path (fichier .raw565pack) prioritaire ; sinon depot GitHub (sha256 verifie).
    Leve ValueError / OSError si le fichier est absent, incomplet ou corrompu."""
    if local_path:
        data = Path(local_path).read_bytes()
        source = str(local_path)
    else:
        man = _boot_anim_manifest(timeout)
        data = _boot_anim_download(dict(man["files"]["boot_anim"], _base=man["_base"]), timeout)
        source = "GitHub"
    _boot_anim_check(data)
    return data, boot_anim_info(data, source)


def fetch_boot_anims(local=None, timeout: float = 60.0):
    """Mode 1 : TOUTES les animations (par defaut « boot_anim » + une par fete « boot_halloween », « boot_noel », ...).
    local : dossier contenant des <nom>.raw565pack (essais) ou fichier unique (= l'animation par defaut) ; sinon depot GitHub (sha256 verifie).
    -> (liste de (nom, data, info), liste de (nom, erreur)). Une variante manquante ou corrompue est signalee sans empecher les autres."""
    ok, err = [], []
    if local and Path(local).is_file():
        try:
            d, i = fetch_boot_anim(local, timeout)
            ok.append(("boot_anim", d, i))
        except Exception as e:
            err.append(("boot_anim", f"{type(e).__name__}: {e}"))
        return ok, err
    base = None
    try:
        if not local:
            man = _boot_anim_manifest(timeout)
            base = man["_base"]
            names = list(man["files"].items())
        else:
            names = None
    except Exception as e:
        return ok, [("manifest", f"{type(e).__name__}: {e}")]
    if local:
        names = [(p.stem, {"file": p.name}) for p in sorted(Path(local).glob("boot_*.raw565pack"))]
    for name, entry in names:
        try:
            data = Path(local, entry["file"]).read_bytes() if local else _boot_anim_download(dict(entry, _base=base), timeout)
            _boot_anim_check(data)
            ok.append((name, data, boot_anim_info(data, str(local) if local else "GitHub")))
        except Exception as e:
            err.append((name, f"{type(e).__name__}: {e}"))
    return ok, err


def install_boot_anim_to_dir(dest_root, data: bytes, info: dict, name: str = "boot_anim") -> dict:
    """Mode 1 : copie l'animation <name> dans <dest_root>/gifs/_boot/<name>.raw565pack (dossier de travail ou carte SD), relit le fichier et compare l'empreinte.
    -> {"state": "ok"|"fail", "path": str, "detail": str}"""
    path = Path(dest_root) / "gifs" / "_boot" / f"{name}.raw565pack"
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
        back = path.read_bytes()
    except OSError as e:
        return {"state": "fail", "path": str(path), "detail": f"{type(e).__name__}: {e}"}
    if len(back) != info["bytes"] or boot_anim_fnv(back) != info["fnv"]:
        return {"state": "fail", "path": str(path), "detail": "relecture differente de l'original"}
    return {"state": "ok", "path": str(path), "detail": info["fnv"]}


def _multipart_file(field: str, filename: str, data: bytes):
    boundary = "----rbdmd" + hashlib_md5_hex(data)[:16]
    head = (f"--{boundary}\r\nContent-Disposition: form-data; name=\"{field}\"; filename=\"{filename}\"\r\n"
            f"Content-Type: application/octet-stream\r\n\r\n").encode("ascii")
    tail = f"\r\n--{boundary}--\r\n".encode("ascii")
    return head + data + tail, f"multipart/form-data; boundary={boundary}"


def hashlib_md5_hex(data: bytes) -> str:
    import hashlib
    return hashlib.md5(data).hexdigest()


def boot_anim_season(name: str):
    """« boot_halloween » -> « halloween » ; « boot_anim » (animation par defaut) -> None."""
    return name[5:] if name.startswith("boot_") and name != "boot_anim" else None


def dmd_boot_anim_read(ip: str, season=None) -> dict:
    """GET /boot-anim[?s=<fete>] -> {"size","frames","fnv"} (size 0 = absent). Leve une exception si le DMD ne repond pas / firmware < 3.62."""
    import json
    return json.loads(_dmd_http(ip, "/boot-anim" + (f"?s={season}" if season else ""), "GET", 30.0))


def dmd_boot_season_supported(ip: str) -> bool:
    """Le DMD (ESP32 >= 3.67, Raspberry Pi >= 3.62) connait-il les animations de fete ? Sonde GET /boot-season (fonction pure, sans effet)."""
    import json
    try:
        d = json.loads(_dmd_http(ip, "/boot-season?d=20261030", "GET", 10.0))
        return isinstance(d, dict) and "fete" in d
    except Exception:
        return False


def install_boot_anim_to_dmd(ip: str, data: bytes, info: dict, progress_cb=None, _sleep=None, name: str = "boot_anim") -> dict:
    """Mode 19 : envoie l'animation <name> (« boot_anim » ou « boot_<fete> ») par le serveur web du DMD (POST /upload?dir=_boot) puis VERIFIE taille + empreinte (GET /boot-anim[?s=]).
    Un envoi peut rester tronque alors que le DMD repond OK (constate le 21/10) : jamais de succes sans verification ; une seule reprise.
    -> {"state": "ok"|"fail"|"unsupported", "detail": str}. progress_cb(etape: str) est facultatif."""
    import json
    import time
    import urllib.request
    sleep = _sleep or time.sleep
    say = progress_cb or (lambda s: None)
    probe = _dmd_probe(ip, 8.0)
    if not probe:
        return {"state": "fail", "detail": "DMD injoignable"}
    if fw_version_num(probe.get("version")) < BOOT_ANIM_MIN_FW_NUM:
        return {"state": "unsupported", "detail": f"firmware {probe.get('version') or '?'} (>= 3.62 requis : Mode 14)"}
    season = boot_anim_season(name)
    if season and not dmd_boot_season_supported(ip):
        return {"state": "unsupported", "detail": f"firmware {probe.get('version') or '?'} sans animations de fete (ESP32 >= 3.67, Raspberry Pi >= 3.62)"}
    body, ctype = _multipart_file("file", f"{name}.raw565pack", data)
    last = "echec"
    for attempt in (1, 2):
        try:
            say("prepare")
            prep = json.loads(_dmd_http(ip, "/prepare-upload", "POST", 20.0) or "{}")
            if prep.get("reboot"):   # playlist active : le DMD redemarre en mode config avant de recevoir des fichiers
                say("reboot")
                sleep(8)
                for _ in range(20):
                    if _dmd_probe(ip, 4.0):
                        break
                    sleep(3)
            say("upload")
            req = urllib.request.Request(f"http://{ip}/upload?dir=_boot", data=body, method="POST",
                                         headers={"Content-Type": ctype, "User-Agent": "recalbox-toolkit"})
            with urllib.request.urlopen(req, timeout=180) as resp:
                ans = json.loads(resp.read(20000).decode("utf-8", "replace"))
            files = ans.get("files") or []
            if not files or not files[0].get("ok"):
                last = "envoi refuse : " + str((files[0].get("err") if files else "") or "reponse vide")
                continue
            say("verify")
            got = dmd_boot_anim_read(ip, season)
            if int(got.get("size", 0)) == info["bytes"] and str(got.get("fnv", "")) == info["fnv"] and not got.get("error"):
                say("done")
                return {"state": "ok", "detail": info["fnv"]}
            last = f"copie differente sur la SD du DMD (taille {got.get('size')} / {info['bytes']}, empreinte {got.get('fnv')} / {info['fnv']})"
        except Exception as e:
            last = f"{type(e).__name__}: {e}"
    return {"state": "fail", "detail": last}


def install_boot_anims_to_dmd(ip: str, items, progress_cb=None, _sleep=None, skip_identical: bool = True) -> list:
    """Mode 19 : envoie PLUSIEURS animations (liste de (nom, data, info), voir fetch_boot_anims) au DMD, ESP32 ou Raspberry Pi.
    Une animation deja identique sur le DMD (meme taille et meme empreinte) n'est pas renvoyee. progress_cb(nom, etape) facultatif.
    -> liste de (nom, {"state": "ok"|"uptodate"|"fail"|"unsupported", "detail": str}) ; un echec n'empeche pas les suivantes."""
    out = []
    for name, data, info in items:
        if skip_identical:
            try:
                got = dmd_boot_anim_read(ip, boot_anim_season(name))
                if int(got.get("size", 0)) == info["bytes"] and str(got.get("fnv", "")) == info["fnv"] and not got.get("error"):
                    out.append((name, {"state": "uptodate", "detail": info["fnv"]}))
                    continue
            except Exception:
                pass   # DMD sans /boot-anim ou injoignable : l'envoi ci-dessous rend le verdict
        res = install_boot_anim_to_dmd(ip, data, info, progress_cb=(lambda s, n=name: progress_cb(n, s)) if progress_cb else None, _sleep=_sleep, name=name)
        out.append((name, res))
        if name == "boot_anim" and res["state"] in ("unsupported",) or (res["state"] == "fail" and res["detail"] == "DMD injoignable"):
            break   # firmware trop ancien pour tout, ou DMD disparu : inutile d'insister
    return out


DEFAULT_IMAGE_MIN_FW_ESP32 = 395   # v80 : premier firmware ESP32 qui accepte POST /upload?kind=defimg (3.95) -- un firmware plus ancien rangerait le fichier comme un GIF
DEFAULT_IMAGE_MIN_FW_PI = 369      # v80 : premier demon Raspberry Pi qui l'accepte (3.69)


def default_image_raw565_bytes(src_image) -> bytes:
    """v80 : image de secours -> les 8192 octets de default.raw565 (meme conversion que set_default_fallback_image, donc meme rendu que sur la carte SD)."""
    import tempfile
    with tempfile.TemporaryDirectory(prefix="rbdmd_defimg_") as tmp:
        out = set_default_fallback_image(Path(src_image), Path(tmp))
        data = Path(out).read_bytes()
    if len(data) != TARGET_W * TARGET_H * 2:
        raise ValueError(f"conversion inattendue ({len(data)} octets au lieu de {TARGET_W * TARGET_H * 2})")
    return data


def send_default_image_to_dmd(ip: str, data: bytes, progress_cb=None, _sleep=None) -> dict:
    """v80 : remplace l'image de secours (systems/_defaults/default.raw565) du DMD par Wi-Fi, ESP32 ou Raspberry Pi, sans sortir la carte SD.
    data = les 8192 octets de default_image_raw565_bytes(). POST /upload?dir=_defaults&kind=defimg ; le DMD ecrit un fichier temporaire, verifie la taille puis remplace
    default.raw565 (un envoi interrompu laisse l'ancienne image). Firmware trop ancien -> "unsupported" (il rangerait le fichier comme un GIF : jamais d'envoi dans ce cas).
    -> {"state": "ok"|"fail"|"unsupported", "detail": str, "target": "pi"|"esp32"|""}. progress_cb(etape) facultatif."""
    import json
    import time
    import urllib.request
    sleep = _sleep or time.sleep
    say = progress_cb or (lambda s: None)
    if len(data) != TARGET_W * TARGET_H * 2:
        return {"state": "fail", "detail": f"image de {len(data)} octets (8192 attendus)", "target": ""}
    say("probe")
    probe = _dmd_probe(ip, 8.0)
    if not probe:
        return {"state": "fail", "detail": "DMD injoignable", "target": ""}
    is_pi = dmd_is_raspberry_pi(ip)
    target = "pi" if is_pi else "esp32"
    need = DEFAULT_IMAGE_MIN_FW_PI if is_pi else DEFAULT_IMAGE_MIN_FW_ESP32
    if fw_version_num(probe.get("version")) < need:
        return {"state": "unsupported", "target": target,
                "detail": f"{'demon Raspberry Pi' if is_pi else 'firmware'} {probe.get('version') or '?'} (>= {need // 100}.{need % 100:02d} requis : Mode 14)"}
    body, ctype = _multipart_file("file", "default.raw565", data)
    last = "echec"
    for attempt in (1, 2):
        try:
            say("prepare")
            prep = json.loads(_dmd_http(ip, "/prepare-upload", "POST", 20.0) or "{}")
            if prep.get("reboot"):   # playlist active : l'ESP32 redemarre en mode config avant de recevoir des fichiers
                say("reboot")
                sleep(8)
                for _ in range(20):
                    if _dmd_probe(ip, 4.0):
                        break
                    sleep(3)
            say("upload")
            req = urllib.request.Request(f"http://{ip}/upload?dir=_defaults&kind=defimg", data=body, method="POST",
                                         headers={"Content-Type": ctype, "User-Agent": "recalbox-toolkit"})
            with urllib.request.urlopen(req, timeout=60) as resp:
                ans = json.loads(resp.read(20000).decode("utf-8", "replace"))
            files = ans.get("files") or []
            if files and files[0].get("ok"):
                say("done")
                return {"state": "ok", "detail": "", "target": target}
            last = "envoi refuse : " + str((files[0].get("err") if files else "") or "reponse vide")
        except Exception as e:
            last = f"{type(e).__name__}: {e}"
    return {"state": "fail", "detail": last, "target": target}


def dmd_reboot(ip: str) -> bool:
    """Redemarre le DMD (GET /reboot) pour qu'il joue tout de suite la nouvelle animation. True si la demande est partie."""
    try:
        _dmd_http(ip, "/reboot", "GET", 10.0)
        return True
    except Exception:
        return False


def dmd_is_raspberry_pi(ip: str, timeout: float = 8.0) -> bool:
    """v78 : l'appareil a cette adresse est-il un DMD **Raspberry Pi** ? (/load : « boot_reason » vaut « raspberry-pi » ; un ESP32 y met sa cause de reset.)"""
    import json
    import urllib.request
    try:
        req = urllib.request.Request(f"http://{ip}/load", headers={"User-Agent": "recalbox-toolkit"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            d = json.loads(resp.read(200000).decode("utf-8", "replace"))
        if not isinstance(d, dict):
            return False
        plat = str(d.get("platform") or "").strip().lower()   # v82 : annonce explicite (3.97+ / Pi 3.72+), sinon boot_reason
        return plat == "rpi" if plat else str(d.get("boot_reason") or "").strip() == "raspberry-pi"
    except Exception:
        return False


def pi_gif_folder_name_ok(name: str) -> bool:
    """v78 : nom de dossier accepte sous gifs/ du Pi : ni chemin, ni « .. », ni caractere de controle, et pas « _boot » (reserve aux animations de demarrage)."""
    n = (name or "").strip()
    if not n or n in (".", "..") or "/" in n or "\\" in n or n.lower() == "_boot":
        return False
    return all(ord(c) >= 32 for c in n)


def pi_ascii_name(name: str, max_len: int = 100) -> str:
    """v78 : nom utilisable sur la partition FAT du Pi, montee avec iocharset=ascii (constate le 25/10 : « Invalid argument » des qu'un nom contient un accent) :
    accents retires (e accent aigu -> e), autres caracteres hors ASCII et interdits en FAT (\\ / : * ? " < > |) -> « _ », espaces et points de fin retires. L'extension est conservee."""
    import re
    import unicodedata
    n = unicodedata.normalize("NFKD", name or "")
    n = "".join(c for c in n if not unicodedata.combining(c))
    for a, b in (("\u0153", "oe"), ("\u0152", "OE"), ("\u00e6", "ae"), ("\u00c6", "AE"), ("\u00df", "ss"), ("\u00f8", "o"), ("\u00d8", "O")):
        n = n.replace(a, b)
    n = re.sub(r'[^\x20-\x7E]', "_", n)
    n = re.sub(r'[\\/:*?"<>|]', "_", n)
    n = n.strip(" .")
    if len(n) > max_len:
        p = Path(n)
        n = p.stem[: max(1, max_len - len(p.suffix))] + p.suffix
    return n


def pi_gif_files(src) -> list:
    """v78 : fichiers .gif DIRECTEMENT dans le dossier (pas ses sous-dossiers), tries sans tenir compte de la casse."""
    p = Path(src)
    return sorted((x for x in p.iterdir() if x.is_file() and x.suffix.lower() == ".gif"), key=lambda x: x.name.lower())


def _multipart_file_utf8(field: str, filename: str, data: bytes):
    """Comme _multipart_file() mais le nom du fichier est ecrit en UTF-8 (les noms de GIF ont souvent des accents)."""
    boundary = "----rbdmd" + hashlib_md5_hex(data)[:16]
    safe = filename.replace('"', "'").replace("\r", "").replace("\n", "")
    head = (f'--{boundary}\r\nContent-Disposition: form-data; name="{field}"; filename="{safe}"\r\n'
            f"Content-Type: application/octet-stream\r\n\r\n").encode("utf-8")
    tail = f"\r\n--{boundary}--\r\n".encode("ascii")
    return head + data + tail, f"multipart/form-data; boundary={boundary}"


def pi_send_gif_file(ip: str, folder: str, path, timeout: float = 180.0, upload_name=None) -> tuple:
    """v78 : envoie UN gif dans gifs/<folder>/ du Pi (POST /upload?dir=...), sous le nom upload_name (defaut : son nom). -> (ok, detail). Une reprise en cas d'echec."""
    import json
    import urllib.parse
    import urllib.request
    p = Path(path)
    try:
        data = p.read_bytes()
    except OSError as e:
        return False, f"lecture impossible : {e}"
    body, ctype = _multipart_file_utf8("file", upload_name or p.name, data)
    last = "echec"
    for _ in (1, 2):
        try:
            req = urllib.request.Request(f"http://{ip}/upload?dir=" + urllib.parse.quote(folder), data=body, method="POST",
                                         headers={"Content-Type": ctype, "User-Agent": "recalbox-toolkit"})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                ans = json.loads(resp.read(20000).decode("utf-8", "replace"))
            files = ans.get("files") or []
            if files and files[0].get("ok"):
                return True, "ok"
            last = str((files[0].get("err") if files else "") or "reponse vide")
        except Exception as e:
            last = f"{type(e).__name__}: {e}"
    return False, last


def send_gif_folders_to_pi(ip: str, folders, progress_cb=None) -> list:
    """v78 : envoie des dossiers de GIF du PC dans gifs/ d'un DMD **Raspberry Pi** par Wi-Fi (Pi uniquement : onglet Playlist du toolkit).
    folders : liste de (dossier_source, nom_de_destination). Pour chacun : creation de gifs/<nom> (POST /create-folder, sans effet s'il existe) puis un envoi par .gif ;
    un fichier qui echoue n'arrete pas les suivants. progress_cb(idx_dossier, nb_dossiers, idx_fichier, nb_fichiers, nom_fichier) facultatif.
    Les noms (dossier et fichiers) sont convertis en ASCII (pi_ascii_name) ; deux fichiers qui donneraient le meme nom recoivent _2, _3...
    -> liste de {"name" (nom final), "state": "ok"|"partial"|"fail", "sent": int, "total": int, "renamed": int (fichiers dont le nom a change), "folder_renamed": bool, "failed": [(fichier, detail)], "detail": str}."""
    import urllib.parse
    out = []
    n_dirs = len(folders)
    for di, (src, dest) in enumerate(folders, 1):
        dest_raw = dest
        dest = pi_ascii_name(dest_raw)
        res = {"name": dest, "state": "fail", "sent": 0, "total": 0, "renamed": 0, "folder_renamed": dest != dest_raw, "failed": [], "detail": ""}
        out.append(res)
        if not pi_gif_folder_name_ok(dest):
            res["detail"] = "nom de dossier refuse"
            continue
        try:
            files = pi_gif_files(src)
        except OSError as e:
            res["detail"] = f"dossier illisible : {e}"
            continue
        res["total"] = len(files)
        if not files:
            res["detail"] = "aucun .gif"
            continue
        try:
            ans = _dmd_http(ip, "/create-folder?dir=" + urllib.parse.quote(dest), "POST", 20.0)
            if not ans.strip().startswith("OK"):
                res["detail"] = "creation refusee : " + ans.strip()[:80]
                continue
        except Exception as e:
            res["detail"] = f"{type(e).__name__}: {e}"
            if "timed out" in str(e) or "refused" in str(e) or "unreachable" in str(e).lower():
                break   # le Pi ne repond plus : inutile d'insister sur les dossiers suivants
            continue
        used = set()
        for fi, fp in enumerate(files, 1):
            if progress_cb:
                progress_cb(di, n_dirs, fi, len(files), fp.name)
            up = pi_ascii_name(fp.name) or "gif.gif"
            if not up.lower().endswith(".gif"):
                up += ".gif"
            base, k = up, 2
            while up.lower() in used:
                up = f"{Path(base).stem}_{k}{Path(base).suffix}"
                k += 1
            used.add(up.lower())
            if up != fp.name:
                res["renamed"] += 1
            ok, detail = pi_send_gif_file(ip, dest, fp, upload_name=up)
            if ok:
                res["sent"] += 1
            else:
                res["failed"].append((fp.name, detail))
        res["state"] = "ok" if res["sent"] == res["total"] else ("partial" if res["sent"] else "fail")
    return out


REELS_MIN_PI = 374   # v84 : premier demon Raspberry Pi qui accepte POST /upload?kind=reels (3.74) -- un demon plus ancien rangerait les fichiers comme des GIF dans gifs/<dir>/ : jamais d'envoi dans ce cas


def find_pi_dmd(known_ip=None, scan_timeout: float = 1.0):
    """v84 : trouve un DMD **Raspberry Pi** sur le reseau. find_dmd() renvoie le PREMIER DMD trouve (souvent un ESP32 en 192.168.0.51) : ici on cherche
    specifiquement un Pi -- IP memorisee, rbpidmd.local, puis balayage du /24 de chaque interface (hotes au port 80 ouvert + GET /load). -> dict de _dmd_probe() ou None. Jamais d'exception."""
    from concurrent.futures import ThreadPoolExecutor
    try:
        tried = []
        for ip in (known_ip, _resolve_mdns("rbpidmd.local")):
            if ip and ip not in tried:
                tried.append(ip)
                r = _dmd_probe(ip, 6.0)
                if r and r.get("is_pi"):
                    return r
        for timeout in (scan_timeout, scan_timeout * 2.5):
            for prefix in _local_ipv4_prefixes():
                hosts = [f"{prefix}.{i}" for i in range(1, 255) if f"{prefix}.{i}" not in tried]
                with ThreadPoolExecutor(max_workers=64) as ex:
                    opened = [h for h, ok in zip(hosts, ex.map(lambda h: _dmd_port_open(h, timeout), hosts)) if ok]
                for h in opened:
                    tried.append(h)
                    r = _dmd_probe(h, 5.0)
                    if r and r.get("is_pi"):
                        return r
    except Exception:
        pass
    return None


def logos_reels_files(src) -> list:
    """v84 : fichiers du dossier logos-reels a envoyer au Pi : [(sous-dossier "base" | "r_us" | "r_eu" | "r_jp", chemin)]. Les .raw565 d'abord, _index.bin en DERNIER de chaque
    dossier (un index envoye avant ses logos masquerait ceux qui ne sont pas encore la)."""
    p = Path(src)
    out = []
    for sub, d in (("base", p), ("r_us", p / "r_us"), ("r_eu", p / "r_eu"), ("r_jp", p / "r_jp")):
        if not d.is_dir():
            continue
        fs = [x for x in d.iterdir() if x.is_file() and (x.suffix.lower() == ".raw565" or x.name in ("_index.bin", "LISEZMOI.txt"))]
        fs.sort(key=lambda x: (x.name == "_index.bin", x.name.lower()))
        out += [(sub, x) for x in fs]
    return out


def pi_send_reels_file(ip: str, sub: str, path, timeout: float = 60.0) -> tuple:
    """v84 : envoie UN fichier de logos reels (POST /upload?dir=<base|r_us|r_eu|r_jp>&kind=reels). Le demon ecrit un .tmp puis renomme (jamais de logo tronque). -> (ok, detail). Une reprise."""
    import json
    import urllib.parse
    import urllib.request
    p = Path(path)
    try:
        data = p.read_bytes()
    except OSError as e:
        return False, f"lecture impossible : {e}"
    body, ctype = _multipart_file_utf8("file", p.name, data)
    last = "echec"
    for _ in (1, 2):
        try:
            req = urllib.request.Request(f"http://{ip}/upload?kind=reels&dir=" + urllib.parse.quote(sub), data=body, method="POST",
                                         headers={"Content-Type": ctype, "User-Agent": "recalbox-toolkit"})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                ans = json.loads(resp.read(20000).decode("utf-8", "replace"))
            files = ans.get("files") or []
            if files and files[0].get("ok"):
                return True, "ok"
            last = str((files[0].get("err") if files else "") or "reponse vide")
        except Exception as e:
            last = f"{type(e).__name__}: {e}"
    return False, last


def send_logos_reels_to_pi(ip: str, src_dir, progress_cb=None) -> dict:
    """v84 : envoie le dossier logos-reels (base + r_us / r_eu / r_jp avec leurs index) a un DMD **Raspberry Pi** par Wi-Fi, sans sortir sa carte SD (Pi uniquement : l'ESP32 garde la copie sur carte SD).
    Refuse ("unsupported") si l'appareil n'est pas un Pi ou si le demon est < 3.74 (il rangerait les fichiers comme des GIF). Un fichier qui echoue n'arrete pas les suivants (sauf si le Pi ne repond plus) ;
    en fin d'envoi POST /reels-refresh : le demon recharge les index et redessine le logo a l'ecran. progress_cb(idx, total, "<sous-dossier>/<fichier>") facultatif.
    -> {"state": "ok"|"partial"|"fail"|"unsupported"|"empty", "sent": int, "total": int, "failed": [(fichier, detail)], "detail": str}."""
    res = {"state": "fail", "sent": 0, "total": 0, "failed": [], "detail": ""}
    probe = _dmd_probe(ip, 8.0)
    if not probe:
        res["detail"] = "DMD injoignable"
        return res
    if not probe.get("is_pi"):
        res.update(state="unsupported", detail="cet appareil n'est pas un Raspberry Pi (ESP32 : copiez le dossier sur la carte microSD)")
        return res
    if fw_version_num(probe.get("version")) < REELS_MIN_PI:
        res.update(state="unsupported", detail=f"demon Raspberry Pi {probe.get('version') or '?'} (>= {REELS_MIN_PI // 100}.{REELS_MIN_PI % 100:02d} requis : Mode 17)")
        return res
    files = logos_reels_files(src_dir)
    res["total"] = len(files)
    if not files:
        res.update(state="empty", detail="aucun fichier a envoyer (dossier logos-reels absent ou vide)")
        return res
    dead = 0
    for i, (sub, fp) in enumerate(files, 1):
        if progress_cb:
            progress_cb(i, len(files), f"{sub}/{fp.name}")
        ok, detail = pi_send_reels_file(ip, sub, fp)
        if ok:
            res["sent"] += 1
            dead = 0
        else:
            res["failed"].append((f"{sub}/{fp.name}", detail))
            dead = dead + 1 if ("timed out" in detail or "refused" in detail or "unreachable" in detail.lower()) else 0
            if dead >= 3:   # le Pi ne repond plus : inutile d'insister
                res["detail"] = "le Pi ne repond plus"
                break
    if res["sent"]:
        try:
            _dmd_http(ip, "/reels-refresh", "POST", 20.0)
        except Exception as e:
            res["detail"] = (res["detail"] + " ; " if res["detail"] else "") + f"rechargement non confirme ({type(e).__name__})"
    res["state"] = "ok" if res["sent"] == res["total"] else ("partial" if res["sent"] else "fail")
    return res


DEFAULTS_MIN_PI = 384   # v95 : premier demon Raspberry Pi qui accepte POST /upload?kind=defaults et GET /defaults-list|file (3.84)
_DEFAULTS_EXTS = (".raw565", ".raw565pack", ".bin", ".dat", ".json", ".txt")
_DEFAULTS_LAST = ("_index.bin", "_source.json", "_package.json")   # envoyes EN DERNIER : un index ou un marqueur qui arrive avant ses logos ferait croire le theme complet
_DEFAULTS_MARKERS = ("_source.json", "_package.json")


def pi_defaults_supported(probe) -> tuple:
    """v95 : (ok, raison) -- le demon repond-il aux routes systems/_defaults ? probe = resultat de _dmd_probe()/find_pi_dmd()."""
    if not probe:
        return False, "DMD injoignable"
    if not probe.get("is_pi"):
        return False, "cet appareil n'est pas un Raspberry Pi"
    # la VERSION ne suffit pas (des demons de developpement ont un numero superieur sans cette route) : on interroge la route elle-meme
    if pi_defaults_list(probe["ip"], ".", 8.0) is None:
        return False, f"demon Raspberry Pi {probe.get('version') or '?'} sans l'envoi Wi-Fi des themes (>= {DEFAULTS_MIN_PI // 100}.{DEFAULTS_MIN_PI % 100:02d} requis : mettez le Pi a jour par le Mode 17 ou la page web du Pi)"
    return True, ""


def _pi_defaults_query(rel: str, name: str = "") -> str:
    import urllib.parse
    q = "dir=" + urllib.parse.quote(rel or ".", safe="/")
    if name:
        q += "&name=" + urllib.parse.quote(name)
    return q


def pi_defaults_send_file(ip: str, rel: str, path, timeout: float = 60.0) -> tuple:
    """v95 : envoie UN fichier dans systems/_defaults/<rel>/ du Pi (POST /upload?kind=defaults). rel = chemin relatif (« . » = la racine). Le demon ecrit un .tmp puis renomme. -> (ok, detail). Une reprise."""
    import json
    import urllib.request
    p = Path(path)
    try:
        data = p.read_bytes()
    except OSError as e:
        return False, f"lecture impossible : {e}"
    body, ctype = _multipart_file_utf8("file", p.name, data)
    last = "echec"
    for _ in (1, 2):
        try:
            req = urllib.request.Request(f"http://{ip}/upload?kind=defaults&" + _pi_defaults_query(rel), data=body, method="POST",
                                         headers={"Content-Type": ctype, "User-Agent": "recalbox-toolkit"})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                ans = json.loads(resp.read(20000).decode("utf-8", "replace"))
            files = ans.get("files") or []
            if files and files[0].get("ok"):
                return True, "ok"
            last = str((files[0].get("err") if files else "") or "reponse vide")
        except Exception as e:
            last = f"{type(e).__name__}: {e}"
    return False, last


def pi_defaults_list(ip: str, rel: str = ".", timeout: float = 15.0):
    """v95 : GET /defaults-list -> {"dirs": [...], "files": [{"n", "s"}]} ou None si le Pi ne repond pas / refuse (demon < 3.84)."""
    import json
    try:
        return json.loads(_dmd_http(ip, "/defaults-list?" + _pi_defaults_query(rel), "GET", timeout))
    except Exception:
        return None


def pi_defaults_get(ip: str, rel: str, name: str, timeout: float = 15.0):
    """v95 : GET /defaults-file -> octets du fichier, ou None (absent, trop gros, Pi injoignable)."""
    import urllib.request
    try:
        req = urllib.request.Request(f"http://{ip}/defaults-file?" + _pi_defaults_query(rel, name), headers={"User-Agent": "recalbox-toolkit"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.read(300000)
    except Exception:
        return None


def pi_defaults_delete(ip: str, rel: str, name: str, timeout: float = 15.0) -> bool:
    """v95 : POST /defaults-delete : supprime CE fichier (jamais un dossier). True s'il a ete supprime."""
    try:
        return '"deleted":true' in _dmd_http(ip, "/defaults-delete?" + _pi_defaults_query(rel, name), "POST", timeout).replace(" ", "")
    except Exception:
        return False


def defaults_tree_files(src, skip_top=()) -> list:
    """v95 : fichiers d'un dossier a envoyer sous systems/_defaults : [(dossier_relatif_au_dossier_source en « / » ou ".", chemin)]. Extensions admises par le demon seulement ;
    ni dossier ni fichier cache ou commencant par « _pending » ; l'ordre place _index.bin puis les marqueurs EN DERNIER."""
    root = Path(src)
    out = []
    skip_low = {s.lower() for s in skip_top}      # skip_top : dossiers de PREMIER niveau a ignorer (ex. « _themes » pour l'envoi de _defaults)
    if not root.is_dir():
        return out
    for dp, dn, fn in os.walk(str(root)):
        dn[:] = sorted(d for d in dn if not d.startswith(".") and not d.startswith("_pending") and not (Path(dp) == root and d.lower() in skip_low))
        rel = os.path.relpath(dp, str(root)).replace("\\", "/")
        for f in fn:
            if f.startswith(".") or not f.lower().endswith(_DEFAULTS_EXTS):
                continue
            out.append((rel, Path(dp) / f))
    out.sort(key=lambda t: (2 if t[1].name in _DEFAULTS_MARKERS else (1 if t[1].name == "_index.bin" else 0), t[0], t[1].name.lower()))
    return out


def pi_defaults_name_ok(name: str) -> bool:
    """Meme regle que defaultsNameOk() du demon Pi (webmedia.cpp) : 1 a 96 caracteres [A-Za-z0-9_.@+-], jamais « . » / « .. » ni un nom commencant par un point. Un nom avec une ESPACE
    (ex. « arcade-manufacturer-data east.raw565 ») est refuse par le demon : inutile de l'envoyer (il serait compte en echec a tort)."""
    return 0 < len(name) <= 96 and name not in (".", "..") and not name.startswith(".") and all(ch.isascii() and (ch.isalnum() or ch in "_-.@+") for ch in name)


def pi_defaults_path_ok(sub: str, name: str) -> bool:
    segs = [x for x in (sub or ".").split("/") if x not in ("", ".")]
    return pi_defaults_name_ok(name) and len(segs) <= 4 and all(pi_defaults_name_ok(x) and len(x) <= 64 for x in segs)


def send_defaults_tree_to_pi(ip: str, src_dir, dest_rel: str = ".", progress_cb=None, probe=None, refresh: bool = True, skip_top=()) -> dict:
    """v95 : envoie un dossier du PC (ex. systems/_defaults/_themes/<theme>) dans systems/_defaults/<dest_rel>/ d'un DMD **Raspberry Pi** par Wi-Fi, sans sortir sa carte SD.
    dest_rel : destination relative a systems/_defaults (« . » = la racine ; « _themes/midnight » pour un theme). Les sous-dossiers (l_fr, r_us...) sont recrees.
    Refuse ("unsupported") si l'appareil n'est pas un Pi ou si le demon est < 3.84. Un fichier qui echoue n'arrete pas les suivants (sauf si le Pi ne repond plus) ;
    en fin d'envoi POST /reels-refresh (best effort : le demon recharge ses index et redessine). progress_cb(idx, total, "<dossier>/<fichier>") facultatif.
    -> {"state": "ok"|"partial"|"fail"|"unsupported"|"empty", "sent", "total", "failed": [(fichier, detail)], "detail"}."""
    res = {"state": "fail", "sent": 0, "total": 0, "failed": [], "detail": "", "skipped": []}
    probe = probe or _dmd_probe(ip, 8.0)
    ok, why = pi_defaults_supported(probe)
    if not ok:
        res.update(state="unsupported" if probe else "fail", detail=why)
        return res
    files = []
    for sub, fp in defaults_tree_files(src_dir, skip_top):
        if pi_defaults_path_ok(sub, fp.name):
            files.append((sub, fp))
        else:
            res["skipped"].append((f"{sub}/{fp.name}" if sub not in (".", "") else fp.name))      # nom que le demon refuse : ignore, pas un echec d'envoi
    res["total"] = len(files)
    if not files:
        res.update(state="empty", detail="aucun fichier a envoyer (dossier absent ou vide)")
        return res
    base = (dest_rel or ".").strip("/")
    dead = 0
    for i, (sub, fp) in enumerate(files, 1):
        rel = base if sub in (".", "") else (sub if base in (".", "") else f"{base}/{sub}")
        label = f"{rel}/{fp.name}"
        if progress_cb:
            progress_cb(i, len(files), label)
        good, detail = pi_defaults_send_file(ip, rel or ".", fp)
        if good:
            res["sent"] += 1
            dead = 0
        else:
            res["failed"].append((label, detail))
            dead = dead + 1 if ("timed out" in detail or "refused" in detail or "unreachable" in detail.lower()) else 0
            if dead >= 3:
                res["detail"] = "le Pi ne repond plus"
                break
    if refresh and res["sent"]:
        try:
            _dmd_http(ip, "/reels-refresh", "POST", 20.0)
        except Exception as e:
            res["detail"] = (res["detail"] + " ; " if res["detail"] else "") + f"rechargement non confirme ({type(e).__name__})"
    res["state"] = "ok" if res["sent"] == res["total"] else ("partial" if res["sent"] else "fail")
    return res


def pi_theme_shadow(ip: str, shadow_root, progress_cb=None) -> int:
    """v95 : reconstruit dans <shadow_root>/systems/_defaults/_themes/ une IMAGE LEGERE de ce que le Pi contient (Mode 12 : etats des themes d'un Pi en Wi-Fi) : pour chaque theme
    du Pi, ses marqueurs _source.json / _package.json (copies) et un fichier vide _pi.raw565 s'il a des logos. Meme arborescence qu'une carte SD : le reste de la fenetre n'a rien a changer.
    -> nombre de themes vus ; -1 si le Pi ne repond pas / demon trop ancien. shadow_root est vide d'abord (jamais de theme fantome)."""
    import shutil
    top = pi_defaults_list(ip, "_themes")
    if top is None:
        return -1
    tdir = Path(shadow_root) / "systems" / "_defaults" / "_themes"
    shutil.rmtree(tdir, ignore_errors=True)
    tdir.mkdir(parents=True, exist_ok=True)
    dirs = [d for d in top.get("dirs", []) if d != "logos-reels" and not d.startswith("_")]
    for k, name in enumerate(dirs, 1):
        if progress_cb:
            progress_cb(k, len(dirs), name)
        (tdir / name).mkdir(parents=True, exist_ok=True)
        sub = pi_defaults_list(ip, f"_themes/{name}") or {}
        names = {f.get("n") for f in sub.get("files", [])}
        if any(str(n).lower().endswith(".raw565") for n in names):
            (tdir / name / "_pi.raw565").write_bytes(b"")
        for m in _DEFAULTS_MARKERS:
            if m in names:
                data = pi_defaults_get(ip, f"_themes/{name}", m)
                if data is not None:
                    (tdir / name / m).write_bytes(data)
    return len(dirs)


DEFAULT_THEME = "recalbox-next"      # v96 : theme PAR DEFAUT de Recalbox (« Recalbox NEXT 2025 », de Bounitos) : son paquet GitHub est reconstruit depuis chaque Recalbox alpha


def theme_pkg_changes(current, seen) -> list:
    """v103 : noms des themes dont la revision du paquet de logos a CHANGE depuis la derniere fois vue (themes_pkg_seen). Vide au PREMIER lancement (aucune reference : elle est
    memorisee en silence par l'appelant) et pour un theme nouveau : seule une MISE A JOUR d'un theme deja connu est signalee."""
    if not current or not seen:
        return []
    def fam(d, n):            # v135 : revisions du theme et de ses dossiers __rb<N> : un simple changement de profil (10 <-> 10 + 11) n'est pas une mise a jour
        return {str(r) for k, r in d.items() if theme_variant_split(k)[0] == theme_variant_split(n)[0]}
    return sorted({theme_variant_split(n)[0] for n, rev in current.items()
                   if n in seen and str(rev) not in fam(seen, n) and str(seen[n]) not in fam(current, n)})


def compare_sd_with_theme_package(root, manifest: dict, lang: str = "en") -> list:
    """Compare les themes presents dans <root>/systems/_defaults/_themes/ (carte SD ou dossier de travail) avec le paquet GitHub.

    Retourne une liste de dicts {theme, state, detail, sd_version, pkg_version} pour les themes DU PAQUET deja presents :
      MAJ      : le paquet a une revision plus recente (ou une autre langue) que la copie de la SD
      INCONNU  : la version de la copie n'est pas connue (copie manuelle, ancien format de marqueur) -> a verifier / mettre a jour
      A JOUR   : meme revision et meme langue
      LOCAL    : theme converti localement par la fenetre (source hub/rb) : pas compare au paquet
    Les themes du paquet absents de la SD ne sont pas listes (rien a mettre a jour)."""
    import json
    themes_dir = Path(root) / "systems" / "_defaults" / "_themes"
    out = []
    variants = []           # v133 : dossiers <theme>__rb<N> : juges avec leur theme, jamais une ligne a part
    for name, entry in sorted((manifest or {}).get("themes", {}).items()):
        if entry.get("variant_of"):
            variants.append((name, entry))
            continue
        tdir = themes_dir / name
        if not tdir.is_dir():
            continue
        try:
            src = json.loads((tdir / "_source.json").read_text(encoding="utf-8"))
        except Exception:
            src = None
        try:
            marker = json.loads((tdir / "_package.json").read_text(encoding="utf-8"))
        except Exception:
            marker = None
        pkg_v = entry.get("version")
        sd_v = (src or {}).get("hub_version")
        row = {"theme": name, "sd_version": sd_v, "pkg_version": pkg_v}
        row["default"] = (name == DEFAULT_THEME)
        if name == DEFAULT_THEME and entry.get("packaged_from") == "rb" and src and src.get("source") == "hub":
            # v96 : le paquet GitHub du theme par defaut vient maintenant d'une Recalbox alpha (plus recent que l'archive publique dont la copie LOCALE a ete convertie) :
            # une copie convertie depuis le hub n'est plus « locale a ne pas comparer », elle est perimee.
            row.update(state="MAJ", detail="thème par défaut mis à jour : à retélécharger depuis GitHub")
        elif src and src.get("source") in ("hub", "rb"):
            row.update(state="LOCAL", detail="converti localement (non comparé au paquet)")
        elif not src or not src.get("package_rev"):
            row.update(state="INCONNU", detail="version inconnue (copie manuelle ou ancien format)")
        elif src.get("package_rev") != entry.get("rev"):
            row.update(state="MAJ", detail=f"v{sd_v} → v{pkg_v}" if str(sd_v) != str(pkg_v) else "paquet régénéré")
            if name == DEFAULT_THEME:
                row["detail"] = "thème par défaut mis à jour : à retélécharger depuis GitHub"
        else:
            row.update(state="A JOUR", detail=f"v{sd_v}")
        out.append(row)
    by_name = {r["theme"]: r for r in out}
    for name, entry in variants:
        row = by_name.get(entry["variant_of"])
        if not row or row["state"] != "A JOUR":
            continue            # theme absent de la carte, converti localement, ou deja a mettre a jour (ses dossiers __rb<N> suivent)
        try:
            rev = json.loads((themes_dir / name / "_source.json").read_text(encoding="utf-8")).get("package_rev")
        except Exception:
            rev = None
        if not rev or rev != entry.get("rev"):
            row.update(state="MAJ", detail=("thème par défaut : " if row["default"] else "") + f"logos pour Recalbox {_profile_major(entry['profile'])} à {'mettre à jour' if rev else 'ajouter'}")
    return out


def merge_package_state(m, r):
    """Fenetre « Gestion des themes » : decision (etat, detail) a appliquer a la ligne `m` du tableau d'apres la comparaison carte SD <-> paquet `r` (compare_sd_with_theme_package),
    ou None (ligne inchangee). Deux cas :
      1. la copie est PLUS ANCIENNE que le paquet (MAJ / INCONNU) -> MAJ, comme avant ;
      2. THEME PAR DEFAUT dont la copie est a la revision du paquet (A JOUR) mais que la comparaison au HUB a marque MAJ (« hub 1.0 -> 2026-02-05-febce03 ») : le paquet est issu d'une
         Recalbox plus recente que l'archive publique du hub, dont la version est une date / un hash ; version_newer() dit « plus recent » des que les textes different -> fausse alerte
         permanente (la ligne repassait orange apres chaque telechargement). La revision du paquet fait foi : A JOUR. Les autres causes de MAJ (rendu, langue / region) sont conservees."""
    if not m or m.get("rb"):
        return None             # la Recalbox est la reference, pas le paquet GitHub
    st, rs = m.get("state"), r.get("state")
    if rs in ("MAJ", "INCONNU") and st in ("A JOUR", "DIFFERENT", "SANS LOGOS", "NOUVEAU", None):
        return "MAJ", (r["detail"] if r.get("default") else "paquet GitHub : " + r["detail"])
    if rs == "A JOUR" and r.get("default") and st == "MAJ" and str(m.get("detail", "")).startswith("hub "):
        return "A JOUR", f"à jour avec le paquet GitHub (v{r.get('sd_version')})"
    return None


RECALBOX_THEMES_SSH_PATH = "/recalbox/share/themes"


def _package_theme_name(folder: str) -> str:
    """Meme assainissement que theme_logos.theme_dir_name() / le firmware : [A-Za-z0-9._-], 31 car. max."""
    import re
    clean = re.sub(r"[^A-Za-z0-9._-]", "", folder or "")[:31]
    return "" if clean in ("", ".", "..") else clean


PATRON_DESCRIPTOR_RE = r"https://media\.recalbox\.com/hub-patron/-/raw/main/[A-Za-z0-9._-]+/"


def rb_patron_latest_versions(recalbox_host: str, rb_themes_path: str, log=print) -> dict:
    r"""LECTURE SEULE : derniere version publiee des themes PATRON installes sur la Recalbox ({dossier: version}).
    La requete est faite PAR LA RECALBOX (SSH, wget) avec SA PROPRE cle patron (lue par le shell de la Recalbox) : le toolkit ne lit, ne stocke et n'envoie JAMAIS la cle.
    L'adresse vient de .installedFrom (ecrit par le gestionnaire de themes de la Recalbox) : elle n'est utilisee que si elle designe le hub-patron de media.recalbox.com.
    Retourne {} s'il n'y a aucun theme patron installe, si le SSH est impossible ou si la Recalbox n'a pas de cle valide (aucune erreur : cas normal pour un non-patron)."""
    import json
    import re
    import shlex
    urls = {}
    try:
        for n in sorted(os.listdir(rb_themes_path)):
            try:
                with open(os.path.join(rb_themes_path, n, ".installedFrom"), encoding="utf-8", errors="replace") as f:
                    u = f.read().strip()
            except OSError:
                continue
            if re.match(PATRON_DESCRIPTOR_RE, u):
                urls[n] = u.rsplit("/", 1)[0] + "/descriptor.json"
    except OSError:
        return {}
    if not urls:
        return {}
    client = _ssh_connect_recalbox(recalbox_host)
    if client is None:
        log("[THEMES] themes patron : Recalbox non joignable en SSH, version disponible non verifiee")
        return {}
    out = {}
    try:
        for n, url in urls.items():
            cmd = ("K=$(grep '^patron.privatekey=' /recalbox/share/system/recalbox.conf | cut -d= -f2-); "
                   "wget -qO- -T 20 --header=\"Authorization: Bearer $K\" " + shlex.quote(url))
            try:
                _i, o, _e = client.exec_command(cmd, timeout=40)
                d = json.loads(o.read().decode("utf-8-sig"))
                if d.get("version") is not None:
                    out[n] = str(d["version"])
            except Exception:
                continue            # cle refusee (reponse vide), reseau, JSON invalide : theme non verifie
    finally:
        client.close()
    return out


def list_recalbox_themes(recalbox_host: str) -> tuple:
    r"""
    Themes installes sur la Recalbox (dossiers de /recalbox/share/themes contenant theme.xml). SMB (\\<host>\share\themes) en
    priorite, repli SSH/SFTP (identifiants par defaut Recalbox). Retourne (noms tries, methode) ; ([], None) si la Recalbox est
    injoignable ou si aucune des deux methodes n'aboutit (le Mode 1 propose alors la liste du depot).
    """
    if not recalbox_host:
        return ([], None)
    try:
        base = Path(rf"\\{recalbox_host}\share\themes")
        if base.is_dir():
            return (sorted(p.name for p in base.iterdir() if p.is_dir() and (p / "theme.xml").is_file()), "smb")
    except OSError:
        pass
    client = _ssh_connect_recalbox(recalbox_host)
    if client is None:
        return ([], None)
    try:
        import stat as stat_module
        sftp = client.open_sftp()
        try:
            names = []
            for attr in sftp.listdir_attr(RECALBOX_THEMES_SSH_PATH):
                if stat_module.S_ISDIR(attr.st_mode):
                    try:
                        sftp.stat(f"{RECALBOX_THEMES_SSH_PATH}/{attr.filename}/theme.xml")
                        names.append(attr.filename)
                    except IOError:
                        pass
            return (sorted(names), "ssh")
        finally:
            sftp.close()
    except Exception:
        return ([], None)
    finally:
        client.close()


def list_package_themes(manifest: Optional[dict] = None) -> list:
    """Themes du paquet GitHub : liste de dicts {name, version, size_mb, variants} triee par nom ([] si le depot est injoignable)."""
    if manifest is None:
        manifest = fetch_theme_package_manifest()
    out = []
    for name, e in sorted((manifest or {}).get("themes", {}).items(), key=lambda kv: kv[0].lower()):
        if e.get("variant_of"):
            continue
        out.append({"name": name, "version": e.get("version"), "size_mb": (e.get("bytes") or 0) / 1e6, "variants": e.get("variants") or {}})
    return out


def system_theme_names() -> list:
    """Themes fournis avec Recalbox, absents du hub (ex. recalbox-next) : convertis en local depuis GitLab."""
    try:
        import theme_logos as tl
        return list(tl.SYSTEM_THEMES)
    except Exception:
        return []


def read_recalbox_active_theme(recalbox_host: str):
    r"""emulationstation.theme.folder de la Recalbox (SMB \\<host>\share\system\recalbox.conf). Cle absente = theme par defaut d'ES
    ("recalbox-next") ; None si le fichier est illisible."""
    try:
        p = Path(rf"\\{recalbox_host}\share\system\recalbox.conf")
        if not p.is_file():
            return None
        val = None
        for line in p.read_text(encoding="utf-8", errors="replace").splitlines():
            line = line.strip()
            if line.startswith("emulationstation.theme.folder="):
                val = line.split("=", 1)[1].strip()
        return val if val is not None else "recalbox-next"
    except OSError:
        return None


def convert_system_themes(sd_dir: Path, names: list, log=print) -> int:
    """Convertit en local (logos du theme -> .raw565) les themes SYSTEME demandes dans <sd_dir>/systems/_defaults/_themes/<theme>/.
    Telecharge l'archive GitLab du theme (~26 Mo, cache). Deja a jour (meme version + meme rendu) = ignore. Best-effort : erreur
    affichee, jamais levee. Retourne le nombre de themes convertis. Licence CC BY-NC-ND : usage personnel, ne pas redistribuer."""
    import json
    done = 0
    try:
        import theme_logos as tl
    except Exception as e:
        log(f"[THEMES] conversion des themes systeme impossible ({type(e).__name__}: {e})")
        return 0
    wanted = [n for n in names if n in tl.SYSTEM_THEMES]
    if not wanted:
        return 0
    try:
        cat = {h["folder"]: h for h in tl.system_catalog(log)}
    except Exception as e:
        log(f"[THEMES] catalogue des themes systeme injoignable : {e}")
        return 0
    known = tl.known_systems_from_dir(str(sd_dir / "systems" / "_defaults"))
    pkg = None
    for name in wanted:
        h = cat.get(name)
        if not h:
            log(f"[THEMES] theme systeme {name} : GitLab injoignable")
            continue
        out = sd_dir / "systems" / "_defaults" / "_themes" / tl.theme_dir_name(name)
        try:
            src_json = json.loads((out / "_source.json").read_text(encoding="utf-8"))
        except Exception:
            src_json = {}
        if src_json.get("source") == "package":
            # v97 : le paquet GitHub peut venir d'une Recalbox ALPHA (packaged_from « rb » : theme par defaut, plus recent que l'archive publique figee) : le reconvertir depuis le hub l'ECRASERAIT par l'ancien design
            if pkg is None:
                pkg = fetch_theme_package_manifest() or {}
            ent = (pkg.get("themes") or {}).get(name) or (pkg.get("themes") or {}).get(tl.theme_dir_name(name)) or {}
            if ent.get("packaged_from") == "rb":
                log(f"[THEMES] {name} : fourni par le paquet GitHub (issu d'une Recalbox alpha, plus recent que l'archive publique) : conversion locale IGNOREE")
                continue
        if src_json.get("pipeline", 0) >= tl.PIPELINE_VERSION and str(src_json.get("hub_version")) == str(h["version"]) and (out / "_index.bin").exists():
            log(f"[THEMES] {name} : deja converti et a jour ({h['version']})")
            continue
        try:
            log(f"[THEMES] {name} : telechargement depuis GitLab et conversion locale (licence {h['license']} : usage personnel, ne pas redistribuer)")
            src, _rf = tl.open_hub_source(h, log=log)
            tl.convert_theme(src, str(out), known, log=log, hub_info={"hub_version": h["version"], "zip": h["zips"][0]}, source_label="hub", embedded=True)   # v69 : + logos embarques de la Recalbox
            done += 1
        except Exception as e:
            log(f"[THEMES] {name} : ECHEC ({type(e).__name__}: {e})")
    refresh_theme_colors(sd_dir)
    return done


def convert_rb_themes(sd_dir: Path, names: list, rb_host: str, log=print) -> int:
    r"""Mode 1 : themes INSTALLES sur la Recalbox mais absents du paquet GitHub (perso, patron...) : conversion LOCALE depuis la copie de la Recalbox (partage reseau
    \\<hote>\share\themes), dans <sd_dir>/systems/_defaults/_themes/<theme>/ (copie vers la SD / envoi au Pi ensuite, comme les autres themes). Un theme deja converti a la meme
    version (meme pipeline) est ignore. Best-effort : une erreur est journalisee, jamais levee. Retourne le nombre de themes convertis."""
    import theme_logos as tl
    if not names or not rb_host:
        return 0
    rb_themes = rf"\\{rb_host}\share\themes"
    root = Path(sd_dir) / "systems" / "_defaults"
    known = tl.known_systems_from_dir(str(root))
    prefer = tl.prefer_keys(tl.read_rb_language(rb_themes), tl.read_rb_region(rb_themes))
    done = 0
    for n in names:
        src_dir = os.path.join(rb_themes, n)
        if not os.path.isfile(os.path.join(src_dir, "theme.xml")):
            log(f"[THEMES] {n} : introuvable sur la Recalbox (partage reseau), ignore")
            continue
        out = root / "_themes" / tl.theme_dir_name(n)
        ver = tl.theme_xml_version(src_dir)
        prev = tl._read_source_json(str(root / "_themes"), n)
        if (prev and prev.get("source") == "rb" and prev.get("pipeline", 0) >= tl.PIPELINE_VERSION and ver
                and tl.same_version(prev.get("hub_version"), ver) and (out / "_index.bin").exists()):
            log(f"[THEMES] {n} : deja converti a la version {ver}")
            continue
        try:
            log(f"[THEMES] {n} : conversion locale depuis la copie de la Recalbox (v{ver or '?'})")
            tl.convert_theme(tl.DirSource(src_dir), str(out), known, log=log, hub_info={"hub_version": ver}, source_label="rb", prefer=prefer)
            done += 1
        except Exception as e:
            log(f"[THEMES] {n} : ECHEC ({type(e).__name__}: {e})")
    refresh_theme_colors(sd_dir)
    return done


def match_recalbox_themes_to_package(rb_names: list, package_names: list) -> tuple:
    """Rapproche les themes de la Recalbox de ceux du depot (nom assaini, insensible a la casse).
    Retourne (themes_du_depot_installes_sur_la_Recalbox, themes_de_la_Recalbox_absents_du_depot)."""
    by_lower = {n.lower(): n for n in package_names}
    found, missing = [], []
    for rb in rb_names:
        hit = by_lower.get(_package_theme_name(rb).lower())
        if hit:
            if hit not in found:
                found.append(hit)
        else:
            missing.append(rb)
    return (found, missing)


# ─────────────────────────────────────────────────────────────────────────────
#  BANQUE DE GIFS (pack gratuit GitHub) -- plan Mode 1 / banque de GIFs
# ─────────────────────────────────────────────────────────────────────────────
GITHUB_GIFS_API_URL = "https://api.github.com/repos/shan-aya/RecalBoxDMD/contents/carte%20SD/gifs"
GITHUB_GIFS_RAW_BASE = "https://raw.githubusercontent.com/shan-aya/RecalBoxDMD/main/carte%20SD/gifs"


def download_gif_pack(sd_dir: Path, progress_cb=None, listen_keyboard: bool = True,
                       overwrite_existing_files: bool = True) -> tuple[int, int]:
    """
    Telecharge le pack gratuit de GIFs (~600) depuis
    github.com/shan-aya/RecalBoxDMD ("carte SD/gifs") vers
    <sd_dir>/gifs/<sous-dossier>/. Contrairement a download_defaults()
    (un seul niveau, plat), ce dossier contient plusieurs sous-dossiers
    thematiques : liste le niveau racine via l'API Contents (1 requete),
    puis 1 requete Contents supplementaire PAR sous-dossier trouve
    (type=="dir"), chaque echec de sous-dossier etant non bloquant (log +
    continue, meme philosophie best-effort que download_defaults). Meme
    convention que download_defaults()/_copy_to_drive : PAUSE.should_stop()/
    should_skip(), progress_cb(stage, i, total, nom). Retourne
    (fichiers_telecharges, sous_dossiers_trouves).
    """
    import urllib.request
    import json

    sep("─")
    print(f"\n{tr('gifpack_title')}")

    try:
        req = urllib.request.Request(GITHUB_GIFS_API_URL, headers={"User-Agent": "RecalBoxDMD-tool"})
        with urllib.request.urlopen(req) as resp:
            root_entries = json.loads(resp.read().decode("utf-8"))
    except Exception as e:
        is_rl, detail = _describe_github_api_error(e)
        print(tr("github_rate_limit_msg")(detail) if is_rl else tr("gifpack_fail_api")(detail))
        return 0, 0

    subfolders = [e["name"] for e in root_entries if e.get("type") == "dir"]

    manifest: list[tuple[str, str]] = []
    for sub in subfolders:
        try:
            sub_url = f"{GITHUB_GIFS_API_URL}/{urllib.request.quote(sub)}"
            req = urllib.request.Request(sub_url, headers={"User-Agent": "RecalBoxDMD-tool"})
            with urllib.request.urlopen(req) as resp:
                sub_entries = json.loads(resp.read().decode("utf-8"))
            for entry in sub_entries:
                if entry.get("type") == "file" and entry["name"].lower().endswith(".gif"):
                    manifest.append((sub, entry["name"]))
        except Exception as e:
            is_rl, detail = _describe_github_api_error(e)
            if is_rl:
                # Inutile de continuer a interroger les sous-dossiers
                # restants : le quota etant epuise, ils echoueraient tous
                # de la meme facon -- un seul message clair plutot qu'une
                # repetition par sous-dossier restant.
                print(tr("github_rate_limit_msg")(detail))
                break
            print(tr("gifpack_fail_subfolder")(sub, detail))
            continue

    total = len(manifest)
    print(tr("gifpack_starting")(total, len(subfolders)))

    dest_root = sd_dir / PLAYLIST_GIFS_DIRNAME
    dest_root.mkdir(parents=True, exist_ok=True)
    # Pre-cree tous les sous-dossiers de destination AVANT le telechargement
    # parallele : plusieurs threads pourraient sinon tenter de creer le
    # meme sous-dossier au meme instant (mkdir(exist_ok=True) est sur en
    # soi, mais autant l'eviter completement).
    for sub in subfolders:
        (dest_root / sub).mkdir(parents=True, exist_ok=True)

    tasks = []
    skipped = 0
    for sub, fname in manifest:
        dst = dest_root / sub / fname
        label = f"{sub}/{fname}"
        if not overwrite_existing_files and dst.exists():
            skipped += 1
            continue
        raw_url = f"{GITHUB_GIFS_RAW_BASE}/{urllib.request.quote(sub)}/{urllib.request.quote(fname)}"
        tasks.append((raw_url, dst, label))
    if skipped:
        print(f"   ⏭️  {skipped} fichier(s) deja present(s), conserve(s)")

    PAUSE.start(listen_keyboard=listen_keyboard)
    try:
        done, failed = _parallel_download_batch(
            tasks, progress_cb, "download_gif_pack", skip_aborts=False
        )
        _report_missing(failed, "gifpack_file_err")
    finally:
        PAUSE.stop()

    print(tr("gifpack_done")(done))
    return done, len(subfolders)


# Playlist "vitrine" fournie avec le pack (carte SD/playlists/ du depot,
# PAS carte SD/gifs/ -- un dossier different, jamais couvert par
# download_gif_pack() ci-dessus qui ne liste que gifs/). Nom garde tel
# quel (espaces reels, PAS %20) car c'est le nom de fichier reel attendu
# sur la carte SD -- le firmware le compare tel quel (loadConfig(),
# "playlist=" -> playlistSourcePath = "/playlists/" + playlistName).
GITHUB_DEFAULT_PLAYLIST_NAME = "RpiTeaM eLLuiGi.txt"
GITHUB_DEFAULT_PLAYLIST_RAW_URL = (
    "https://raw.githubusercontent.com/shan-aya/RecalBoxDMD/main/"
    "carte%20SD/playlists/RpiTeaM%20eLLuiGi.txt"
)


def download_default_gif_playlist(sd_dir: Path) -> bool:
    """
    Telecharge la playlist "vitrine" du pack GitHub
    (GITHUB_DEFAULT_PLAYLIST_NAME, carte SD/playlists/ du depot) vers
    <sd_dir>/playlists/ -- best-effort comme download_gif_pack() : aucune
    exception ne remonte, juste un message + False en cas d'echec (reseau,
    fichier absent du depot, etc.), laissant l'appelant se rabattre sur
    ALL.txt (voir create_all_gifs_playlist()).
    """
    import urllib.request

    pl_dir = sd_dir / PLAYLIST_DIR_NAME
    pl_dir.mkdir(parents=True, exist_ok=True)
    dst = pl_dir / GITHUB_DEFAULT_PLAYLIST_NAME
    try:
        req = urllib.request.Request(
            GITHUB_DEFAULT_PLAYLIST_RAW_URL, headers={"User-Agent": "RecalBoxDMD-tool"}
        )
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = resp.read()
        dst.write_bytes(data)
        print(tr("gifpack_playlist_ok"))
        return True
    except Exception as e:
        print(tr("gifpack_playlist_fail")(e))
        return False


def create_all_gifs_playlist(sd_dir: Path, name: str = "ALL") -> Optional[str]:
    """
    Cree <sd_dir>/playlists/<name>.txt referencant TOUS les dossiers de
    <sd_dir>/gifs/ EN ENTIER (marqueur "# FULL:" avec tous les dossiers,
    cf write_playlist()) -- playlist de secours "tout inclus" utilisee
    comme playlist par defaut du Mode 1 quand la playlist vitrine du pack
    GitHub (GITHUB_DEFAULT_PLAYLIST_NAME) n'est pas disponible (pack non
    demande, ou telechargement echoue) mais que la carte contient quand
    meme des GIFs (import personnel via l'onglet Playlist, ou pack
    partiellement telecharge). Ne cree RIEN et retourne None si gifs/ est
    vide ou absent (aucun dossier trouve) -- jamais de playlist "vide"
    inutile, et le config.ini associe (write_dmd_default_playlist()) doit
    alors rester sans playlist par defaut. Retourne "<name>.txt" si creee.
    """
    folders = [n for n, _count in list_playlist_gif_folders(sd_dir)]
    if not folders:
        print(tr("all_playlist_skipped_empty"))
        return None
    entries = build_playlist_entries_from_folders(sd_dir, folders)
    write_playlist(sd_dir, name, entries, full_folders=folders)
    print(tr("all_playlist_created")(len(folders)))
    return f"{name}.txt"


# ─────────────────────────────────────────────────────────────────────────────
#  INSTALLATION DES SCRIPTS RECALBOX (userscripts) DEPUIS GITHUB
# ─────────────────────────────────────────────────────────────────────────────
#
# Remplace l'ancienne tentative d'installation par le DMD lui-meme (client
# FTP ecrit a la main cote firmware) : la Recalbox cible ne fait tourner
# aucun serveur FTP (confirme en test reel, port 21 refuse). Windows resout
# nativement le partage SMB de la Recalbox comme un chemin de fichier normal
# (\\<host>\share) -- donc une simple copie de fichier suffit, aucune
# bibliotheque FTP/SMB/SSH necessaire. Meme mecanisme de telechargement que
# download_defaults() ci-dessus (API Contents GitHub + raw.githubusercontent.com),
# mais la destination est un chemin UNC sur la Recalbox plutot qu'un dossier
# local sur la carte SD.

# v42 -- pointent desormais vers tools/recalbox_scripts/ (sous-dossier
# dedie, cree par l'utilisateur sur GitHub) au lieu de tools/ a plat :
# scripts d'evenement toujours a la racine de ce sous-dossier, scripts
# manuels dans recalbox_scripts/manual/, dmd_helpers/ dans
# recalbox_scripts/dmd_helpers/ -- voir _list_recalbox_script_files()/
# _list_recalbox_manual_files()/_list_recalbox_dmd_helpers_files().
GITHUB_SCRIPTS_API_BASE = "https://api.github.com/repos/shan-aya/RecalBoxDMD/contents/tools/recalbox_scripts"
GITHUB_SCRIPTS_RAW_BASE = "https://raw.githubusercontent.com/shan-aya/RecalBoxDMD/main/tools/recalbox_scripts"


# v106 -- LES SCRIPTS SUIVENT LA CIBLE : jusqu'ici les scripts du Mode 9 etaient telecharges sur la branche `main` EN DUR (un toolkit alpha installait donc les scripts STABLE).
# La branche est maintenant celle du canal de la Recalbox visee (set_scripts_channel() avant chaque installation ; sans valeur : canal du build du toolkit).
_SCRIPTS_CHANNEL = [None]


def set_scripts_channel(ch=None) -> None:
    _SCRIPTS_CHANNEL[0] = ch if ch in UPDATE_CHANNELS else None


def scripts_branch() -> str:
    return channel_cfg(_SCRIPTS_CHANNEL[0])["branch"]


def _gh_scripts_raw() -> str:
    return f"https://raw.githubusercontent.com/shan-aya/RecalBoxDMD/{scripts_branch()}/tools/recalbox_scripts"


def _gh_scripts_api(sub: str = "") -> str:
    return GITHUB_SCRIPTS_API_BASE + (("/" + sub) if sub else "") + "?ref=" + scripts_branch()


def _bundle_of(text) -> Optional[int]:
    m = re.search(r"^SCRIPTS_BUNDLE\s*=\s*(\d+)", text or "", re.M)
    return int(m.group(1)) if m else None


def fetch_scripts_bundle(channel=None, timeout: int = 10) -> Optional[int]:
    """Numero d'ensemble des scripts PUBLIES sur la branche du canal (SCRIPTS_BUNDLE de dmd_udp_resync.py), ou None (hors ligne)."""
    import urllib.request
    url = f"https://raw.githubusercontent.com/shan-aya/RecalBoxDMD/{channel_cfg(channel)['branch']}/tools/recalbox_scripts/dmd_helpers/dmd_udp_resync.py"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "recalbox-toolkit", "Cache-Control": "no-cache"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return _bundle_of(resp.read(60000).decode("utf-8", "replace"))
    except Exception:
        return None


def read_installed_scripts_bundle(host: str, timeout: float = 5.0) -> Optional[int]:
    """Numero d'ensemble des scripts DEJA INSTALLES sur la Recalbox (lecture seule de userscripts/dmd_helpers/dmd_udp_resync.py), ou None.
    SSH silencieux d'abord (rapide, aucune installation de paramiko) ; sinon partage Windows dans un fil a delai borne (un UNC injoignable peut bloquer longtemps)."""
    rel = "userscripts/dmd_helpers/dmd_udp_resync.py"
    if host and is_recalbox_ssh_reachable(host, 1.5):
        try:
            import paramiko
            c = paramiko.SSHClient()
            c.set_missing_host_key_policy(paramiko.AutoAddPolicy())
            try:
                c.connect(host, username=RECALBOX_SSH_USER, password=RECALBOX_SSH_PASSWORD, timeout=timeout, banner_timeout=timeout, auth_timeout=timeout,
                          look_for_keys=False, allow_agent=False)
                _i, o, _e = c.exec_command("head -c 30000 /recalbox/share/" + rel + " 2>/dev/null", timeout=timeout)
                n = _bundle_of(o.read().decode("utf-8", "replace"))
                if n is not None:
                    return n
            finally:
                c.close()
        except Exception:
            pass
    try:
        from concurrent.futures import ThreadPoolExecutor
        ex = ThreadPoolExecutor(max_workers=1)
        fut = ex.submit(lambda: Path("\\\\" + host + "\\share\\" + rel.replace("/", "\\")).read_text(encoding="utf-8", errors="replace")[:30000])
        txt = fut.result(timeout=timeout)
        ex.shutdown(wait=False)
        return _bundle_of(txt)
    except Exception:
        return None


def mode9_preflight(host: str) -> dict:
    """v106 -- CONTROLE AVANT le Mode 9 sur UNE Recalbox : version et canal de la Recalbox (SSH lecture seule), canal des scripts a installer (= celui de la Recalbox ;
    inconnu : celui du build), lot installe / lot propose, et `downgrade` (lot installe PLUS RECENT que le lot propose : installer ferait RECULER les scripts)."""
    ver = read_recalbox_version(host) if host else ""
    rbc = recalbox_channel_of(ver)
    sch = PROFILE_SCRIPTS_CHANNEL.get(recalbox_profile_of(ver)) or ACTIVE_CHANNEL
    inst = read_installed_scripts_bundle(host)
    tgt = fetch_scripts_bundle(sch)
    return {"host": host, "rb_version": ver, "rb_channel": rbc, "scripts_channel": sch, "installed": inst, "target": tgt,
            "downgrade": bool(inst is not None and tgt is not None and inst > tgt)}

# tools/ est a plat sur GitHub (pas de sous-dossier scripts/manual|events) --
# route chaque .sh vers userscripts/manual (lancement manuel depuis Recalbox)
# ou userscripts/ (scripts d'evenement) selon son nom.
# v38 -- noms renommes ("DMD" en premier au lieu de la fin, retour
# utilisateur : regroupe les 5 scripts DMD ensemble dans le tri
# alphabetique du gestionnaire de contenu Recalbox, au lieu d'etre
# disperses parmi d'autres scripts non-DMD). Marqueurs mis a jour en
# consequence.
_MANUAL_SCRIPT_MARKERS = ("DMD Config Web", "DMD WiFi Recovery", "DMD Reboot", "DMD Luminosite", "DMD Diagnostic")   # 2026-10-31 : « DMD Diagnostic.sh » (CMD=diag -> mode diagnostic Wi-Fi / Recalbox du DMD)

# v38 -- noms D'AVANT le renommage ci-dessus -- utilises UNIQUEMENT pour
# detecter et supprimer d'anciennes copies deja installees lors d'une
# reinstallation (voir install_staged_scripts_to_share()/_via_ssh()),
# jamais pour de nouveaux telechargements. Sans ca, une Recalbox deja
# equipee de l'ancien build se retrouve avec 10 scripts manuels (5
# anciens + 5 nouveaux) au lieu de 5 apres mise a jour -- meme classe de
# probleme que les copies de dmd_score[...].sh perimees deja rencontrees
# apres un changement de la liste d'evenements entre crochets (voir
# DECISIONS.md, fichiers "_disabled_stale_..." trouves sur RB1).
_LEGACY_MANUAL_SCRIPT_NAMES = (
    "Config Web DMD(sync)(progress).sh",
    "WiFi Recovery DMD.sh",
    "Reboot DMD.sh",
    "Luminosite DMD +10%.sh",
    "Luminosite DMD -10%.sh",
)


def _is_manual_script(fname: str) -> bool:
    return any(marker in fname for marker in _MANUAL_SCRIPT_MARKERS)


def _event_script_family(fname: str) -> Optional[str]:
    """Extrait la "famille" d'un script d'evenement -- la partie AVANT le
    premier "[" (ex. "dmd_score" pour "dmd_score[rungame,endgame](...).sh").
    Retourne None si fname ne contient pas de "[" (scripts manuels, ou
    tout fichier hors convention) -- ne jamais toucher a un fichier dont
    on ne peut pas etablir la famille avec certitude. Sert a reperer
    d'anciennes variantes d'un meme script (liste d'evenements entre
    crochets differente d'une version a l'autre) pour les supprimer avant
    d'installer la nouvelle -- risque de collision avec un script tiers
    quasi nul (motif tres specifique a ce projet)."""
    idx = fname.find("[")
    return fname[:idx] if idx > 0 else None


def _remove_stale_files_fs(dst_dir: Path, new_names) -> int:
    """Supprime, dans dst_dir (chemin filesystem normal OU UNC
    \\\\host\\share\\..., pathlib traite les deux identiquement sous
    Windows), les fichiers stales par rapport a new_names (voir
    _find_stale_files() -- is_manual determine automatiquement d'apres le
    nom du dossier, "manual" ou non). N'echoue jamais bruyamment : une
    suppression individuelle en echec (permission, fichier deja parti) est
    juste signalee, n'interrompt pas les suivantes. Retourne le nombre de
    fichiers effectivement supprimes."""
    if not dst_dir.exists():
        return 0
    is_manual = dst_dir.name == "manual"
    existing_names = [p.name for p in dst_dir.iterdir() if p.is_file()]
    stale = _find_stale_files(existing_names, new_names, is_manual)
    removed = 0
    for name in sorted(stale):
        try:
            (dst_dir / name).unlink()
            removed += 1
            print(tr("mode9_result_removed")(name))
        except OSError as e:
            print(tr("mode9_result_fail")(name, e))
    return removed


def _find_stale_files(existing_names, new_names, is_manual: bool):
    """Calcule la liste des noms de fichiers PRESENTS dans existing_names
    qui doivent etre supprimes avant/apres l'installation de new_names --
    soit un nom legacy connu (manuel, voir _LEGACY_MANUAL_SCRIPT_NAMES),
    soit une autre variante de la MEME famille (evenement, voir
    _event_script_family()) que l'un des fichiers qu'on installe. Ne
    retourne jamais un nom present dans new_names lui-meme (on ne
    supprime jamais ce qu'on vient d'installer)."""
    stale = set()
    if is_manual:
        for name in existing_names:
            if name in _LEGACY_MANUAL_SCRIPT_NAMES and name not in new_names:
                stale.add(name)
        return stale
    new_families = {_event_script_family(n) for n in new_names}
    new_families.discard(None)
    for name in existing_names:
        if name in new_names:
            continue
        fam = _event_script_family(name)
        if fam is not None and fam in new_families:
            stale.add(name)
    return stale


def detect_recalbox_share(timeout_s: float = 3.0) -> Optional[str]:
    r"""
    Tente de resoudre le partage reseau de la Recalbox via son nom machine
    par defaut ("RECALBOX", resolution NetBIOS Windows native) -- aucune
    bibliotheque tierce, aucun scan reseau. Retourne "RECALBOX" si
    \\RECALBOX\share repond, sinon None (repli sur les prefs / la saisie
    manuelle). Le nom de machine par defaut de Recalbox n'est pas modifiable
    depuis ce module -- si l'utilisateur l'a personnalise, la detection
    echoue simplement et on retombe sur le mecanisme manuel existant.

    2026-09-14 -- BUG REEL corrige (retour utilisateur en direct : "l'app ne
    repond plus" / "la detection de la Recalbox a ete tres longue et a
    freeze l'app", juste apres l'ajout de la verification WiFi en tete du
    Mode 1). `Path(...).exists()` sur un chemin UNC declenche une resolution
    NetBIOS/SMB bloquante SANS timeout configurable via l'API standard --
    normalement quasi instantanee, mais peut prendre bien plus de temps
    (dizaines de secondes) si l'adaptateur reseau est en cours de
    reassociation (ex. juste apres un test WiFi qui a force une
    deconnexion/reconnexion). Cet appel se fait sur le thread principal du
    GUI (avant le lancement du pipeline Mode 1) -- un blocage ici gele toute
    l'application, pas juste cette fonction. Fix : execute le test dans un
    thread demon avec un timeout borne -- en cas dedepassement, retourne
    None (identique au cas "non trouve" deja gere par l'appelant, repli
    prefs/saisie manuelle) au lieu de bloquer indefiniment ; le thread
    residuel (rare, seulement si Windows met reellement plus de
    `timeout_s` secondes) se termine de lui-meme en arriere-plan sans
    empecher la fermeture de l'application (daemon=True).
    """
    import threading
    import queue

    result_q: "queue.Queue[Optional[str]]" = queue.Queue(maxsize=1)

    def _probe():
        try:
            result_q.put("RECALBOX" if Path(r"\\RECALBOX\share").exists() else None)
        except Exception:
            try:
                result_q.put(None)
            except Exception:
                pass

    t = threading.Thread(target=_probe, daemon=True)
    t.start()
    try:
        return result_q.get(timeout=timeout_s)
    except queue.Empty:
        return None


def resolve_recalbox_ip(host: str) -> str:
    """
    Resout `host` (nom NetBIOS type "RECALBOX" ou IP deja litterale) en
    adresse IP numerique, pour affichage utilisateur. Le nom d'hote
    "RECALBOX" (detection auto) est identique quelle que soit la Recalbox
    physique allumee sur le reseau -- seule l'IP permet a l'utilisateur de
    distinguer laquelle est visee quand plusieurs sont allumees. Retourne
    `host` tel quel si la resolution echoue (ne devrait pas arriver juste
    apres un test de joignabilite reussi).
    """
    import socket
    try:
        return socket.gethostbyname(host)
    except OSError:
        return host


def is_recalbox_reachable(host: str, timeout: float = 1.5) -> bool:
    r"""
    Teste reellement la joignabilite de `host` (connexion TCP au port SMB
    445), contrairement a un simple "il y a une IP en cache dans les prefs"
    qui ne prouve pas que la Recalbox est actuellement allumee/sur le
    reseau. Timeout court : appele sur le thread principal du GUI avant de
    lancer le pipeline Mode 1.

    2026-09-14 -- BUG REEL corrige (retour utilisateur, via une video d'un
    testeur tiers : "malgre l'IP saisie, l'outil indique ne pas avoir pu
    copier les scripts sur la Recalbox", alors que l'utilisateur confirme
    un acces normal au partage via l'Explorateur Windows,
    \\<ip>\share). Une connexion TCP BRUTE au port 445 peut echouer pour
    des raisons qui n'empechent PAS l'Explorateur d'acceder au meme
    partage -- le port 445 est une cible historique de regles pare-feu/
    antivirus visant specifiquement les connexions SMB brutes emises par
    un processus tiers non reconnu (heritage des vers exploitant SMB,
    type WannaCry), alors que le client SMB natif de Windows (utilise par
    l'Explorateur) passe outre ces regles. Un simple delai reseau
    transitoire plus long que le timeout court d'origine peut aussi en
    etre la cause.
    Fix : si la connexion socket brute echoue, tente en repli un VRAI
    acces au partage via son chemin UNC (\\<host>\share) -- exactement le
    mecanisme que Windows Explorer utilise lui-meme, donc un test
    beaucoup plus proche de ce que l'utilisateur constate reellement.
    Execute dans un thread borne (meme motif que detect_recalbox_share(),
    v47) pour eviter tout risque de blocage si le reseau est dans un etat
    inhabituel -- `Path(...).exists()` sur un chemin UNC n'a aucun timeout
    configurable via l'API standard.
    """
    if not host:
        return False
    import socket
    try:
        with socket.create_connection((host, 445), timeout=timeout):
            return True
    except OSError:
        pass

    import threading
    import queue

    result_q: "queue.Queue[bool]" = queue.Queue(maxsize=1)

    def _probe_unc():
        try:
            result_q.put(Path(rf"\\{host}\share").exists())
        except Exception:
            try:
                result_q.put(False)
            except Exception:
                pass

    t = threading.Thread(target=_probe_unc, daemon=True)
    t.start()
    try:
        return result_q.get(timeout=max(timeout, 2.5))
    except queue.Empty:
        return False


def _list_recalbox_script_files():
    """Interroge l'API GitHub (tools/recalbox_scripts/, a plat -- v42, ex-
    tools/ directement) pour la liste des scripts .sh D'EVENEMENT
    (marquee/dmd_score/dmd_achievement). Les scripts a lancement MANUEL
    vivent desormais dans le sous-dossier manual/ (voir
    _list_recalbox_manual_files()), donc n'apparaissent plus ici -- l'API
    GitHub ne liste que les enfants directs, manual/ remonte comme une
    entree "dir" deja filtree ci-dessous. Retourne None (message deja
    imprime) si l'appel API echoue, sinon la liste des entrees fichier
    (dicts "name"/"type")."""
    import urllib.request
    import json

    try:
        req = urllib.request.Request(
            _gh_scripts_api(), headers={"User-Agent": "recalbox-toolkit"}
        )
        with urllib.request.urlopen(req, timeout=15) as resp:
            files = json.loads(resp.read().decode("utf-8"))
    except Exception as e:
        is_rl, detail = _describe_github_api_error(e)
        if is_rl:
            print(tr("github_rate_limit_msg")(detail))
        else:
            print(tr("dl_fail_api"))
            print(f"   {detail}")
        return None

    return [
        f for f in files
        if f.get("type") == "file" and f.get("name", "").lower().endswith(".sh")
    ]


def _list_recalbox_manual_files():
    """Interroge l'API GitHub (tools/recalbox_scripts/manual/, v42) pour
    la liste des scripts a lancement manuel. Meme contrat que
    _list_recalbox_dmd_helpers_files() : retourne None (message deja
    imprime) si l'appel API echoue pour une raison autre que "dossier
    absent", [] si le dossier n'existe pas encore cote GitHub (pas une
    erreur en soi), sinon la liste des entrees fichier (dicts
    "name"/"type")."""
    import urllib.request
    import urllib.error
    import json

    url = _gh_scripts_api("manual")
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "recalbox-toolkit"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            files = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return []
        is_rl, detail = _describe_github_api_error(e)
        if is_rl:
            print(tr("github_rate_limit_msg")(detail))
        else:
            print(tr("dl_fail_api"))
            print(f"   {detail}")
        return None
    except Exception as e:
        is_rl, detail = _describe_github_api_error(e)
        if is_rl:
            print(tr("github_rate_limit_msg")(detail))
        else:
            print(tr("dl_fail_api"))
            print(f"   {detail}")
        return None

    return [f for f in files if f.get("type") == "file"]


# v38 -- dmd_helpers/ (helpers Python hi-score/infos/description + manifest
# + verrou anti-relance partage, voir singleton_lock.sh) n'etait PAS gere
# par ce module jusqu'ici -- seuls les .sh a plat de tools/ etaient
# consideres (voir _list_recalbox_script_files() ci-dessus). Or
# dmd_score[...].sh en depend au runtime (echoue silencieusement sans),
# et depuis v156/v42 les 3 scripts d'evenement EGALEMENT (verrou
# singleton_lock.sh) -- une installation qui l'omet laisse une Recalbox
# non fonctionnelle sans message d'erreur clair cote utilisateur. Fonction
# separee de _list_recalbox_script_files() : ce sous-dossier melange
# .py/.json/.sh, aucun filtrage par extension pertinent ici (tout fichier
# present doit etre copie tel quel).
def _list_recalbox_dmd_helpers_files():
    """Interroge l'API GitHub (tools/dmd_helpers/) pour la liste des
    fichiers du sous-dossier dmd_helpers. Retourne None (message deja
    imprime) si l'appel API echoue pour une raison autre que "dossier
    absent", [] si le dossier n'existe pas encore cote GitHub (pas une
    erreur en soi -- peut simplement ne pas avoir ete publie), sinon la
    liste des entrees fichier (dicts "name"/"type")."""
    import urllib.request
    import urllib.error
    import json

    url = _gh_scripts_api("dmd_helpers")
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "recalbox-toolkit"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            files = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return []
        is_rl, detail = _describe_github_api_error(e)
        if is_rl:
            print(tr("github_rate_limit_msg")(detail))
        else:
            print(tr("dl_fail_api"))
            print(f"   {detail}")
        return None
    except Exception as e:
        is_rl, detail = _describe_github_api_error(e)
        if is_rl:
            print(tr("github_rate_limit_msg")(detail))
        else:
            print(tr("dl_fail_api"))
            print(f"   {detail}")
        return None

    return [f for f in files if f.get("type") == "file"]


def stage_recalbox_scripts_locally(dest_dir: Path, progress_cb=None) -> tuple:
    r"""
    Telecharge les scripts utilisateur Recalbox depuis GitHub vers un
    dossier LOCAL (dest_dir/manual/ pour les scripts a lancement manuel,
    dest_dir/dmd_helpers/ pour les helpers Python/manifest/verrou partage,
    dest_dir/ pour les scripts d'evenement) -- meme arborescence que le
    partage reseau \\<host>\share\userscripts\..., pour que l'utilisateur
    puisse les copier lui-meme plus tard (glisser-deposer) si l'install
    reseau automatique (install_staged_scripts_to_share) a echoue ou n'a
    pas ete tentee. Ne necessite aucun acces reseau a une Recalbox, juste
    Internet (GitHub). Retourne (fichiers_ok, fichiers_total) ; (0, 0) si
    l'appel API GitHub echoue sur les scripts d'evenement (manual/ ou
    dmd_helpers/ absents cote GitHub n'est PAS un echec -- compte
    simplement 0 fichier supplementaire pour ce sous-dossier, voir
    _list_recalbox_manual_files()/_list_recalbox_dmd_helpers_files()).
    v42 : manual/ vient desormais de son propre appel API (sous-dossier
    GitHub dedie) au lieu d'un tri par nom (_is_manual_script) sur une
    liste plate partagee avec les scripts d'evenement.
    """
    import urllib.request

    script_files = _list_recalbox_script_files()
    if not script_files:
        return (0, 0)
    manual_files = _list_recalbox_manual_files()
    if manual_files is None:
        manual_files = []
    helper_files = _list_recalbox_dmd_helpers_files()
    if helper_files is None:
        helper_files = []

    manual_dir = dest_dir / "manual"
    helpers_dir = dest_dir / "dmd_helpers"
    manual_dir.mkdir(parents=True, exist_ok=True)
    dest_dir.mkdir(parents=True, exist_ok=True)
    if helper_files:
        helpers_dir.mkdir(parents=True, exist_ok=True)

    all_entries = (
        [(f, "event") for f in script_files]
        + [(f, "manual") for f in manual_files]
        + [(f, "helper") for f in helper_files]
    )
    ok_count = 0
    total_count = len(all_entries)
    for i, (f, kind) in enumerate(all_entries, 1):
        fname = f["name"]
        if progress_cb is not None:
            progress_cb("stage_recalbox_scripts", i, total_count, fname)
        if kind == "helper":
            raw_url = f"{_gh_scripts_raw()}/dmd_helpers/{urllib.request.quote(fname)}"
            dst = helpers_dir / fname
        elif kind == "manual":
            raw_url = f"{_gh_scripts_raw()}/manual/{urllib.request.quote(fname)}"
            dst = manual_dir / fname
        else:
            raw_url = f"{_gh_scripts_raw()}/{urllib.request.quote(fname)}"
            dst = dest_dir / fname
        try:
            urllib.request.urlretrieve(raw_url, dst)
            ok_count += 1
        except Exception as e:
            print(tr("mode9_result_fail")(fname, e))

    return (ok_count, total_count)


def install_staged_scripts_to_share(staged_dir: Path, recalbox_host: str, progress_cb=None) -> tuple:
    r"""
    Copie vers le partage reseau \\<recalbox_host>\share\userscripts\...
    des scripts DEJA telecharges localement par stage_recalbox_scripts_locally
    (evite un second telechargement GitHub quand une mise en scene locale a
    deja ete faite -- toujours le cas en Mode 1 desormais), y compris
    dmd_helpers/ (v38). Nettoie aussi les fichiers STALES (anciens noms
    manuels d'avant renommage, anciennes variantes de scripts d'evenement
    -- voir _remove_stale_files_fs()/_find_stale_files()) APRES avoir posé
    les nouveaux fichiers, jamais avant : si l'ecriture des nouveaux
    fichiers echoue en cours de route, on prefere garder les anciens en
    place (fonctionnels) plutot que se retrouver sans rien. Retourne
    (fichiers_ok, fichiers_total) ; (0, 0) si recalbox_host est vide, le
    dossier local est vide, ou le partage est injoignable.
    """
    if not recalbox_host or not staged_dir.exists():
        return (0, 0)

    share_root = Path(rf"\\{recalbox_host}\share")
    try:
        os.listdir(share_root)
    except OSError as e:
        # winerror 1272 = Windows bloque l'acces invite SMB non authentifie
        # (EnableInsecureGuestLogons=False, defaut Windows 10/11) -- distinct
        # d'un partage reellement injoignable, message dedie pour eviter que
        # l'utilisateur cherche du cote reseau/IP alors que RB repond bien.
        if getattr(e, "winerror", None) == 1272:
            print(tr("mode9_guest_blocked"))
        else:
            print(tr("mode9_share_unreachable")(recalbox_host))
        return (0, 0)

    manual_src = staged_dir / "manual"
    helpers_src = staged_dir / "dmd_helpers"
    src_files = []
    if manual_src.exists():
        src_files += [(p, "manual") for p in sorted(manual_src.glob("*.sh"))]
    if helpers_src.exists():
        src_files += [(p, "helper") for p in sorted(helpers_src.iterdir()) if p.is_file()]
    src_files += [(p, "event") for p in sorted(staged_dir.glob("*.sh"))]

    manual_dst = share_root / "userscripts" / "manual"
    helpers_dst = share_root / "userscripts" / "dmd_helpers"
    events_dst = share_root / "userscripts"
    manual_dst.mkdir(parents=True, exist_ok=True)
    events_dst.mkdir(parents=True, exist_ok=True)
    if helpers_src.exists():
        helpers_dst.mkdir(parents=True, exist_ok=True)

    dst_dir_for = {"manual": manual_dst, "helper": helpers_dst, "event": events_dst}

    ok_count = 0
    total_count = len(src_files)
    new_names_by_dir = {}
    for i, (src, kind) in enumerate(src_files, 1):
        fname = src.name
        if progress_cb is not None:
            progress_cb("install_recalbox_scripts", i, total_count, fname)
        dst_dir = dst_dir_for[kind]
        dst = dst_dir / fname
        new_names_by_dir.setdefault(dst_dir, set()).add(fname)
        try:
            shutil.copyfile(src, dst)
            ok_count += 1
            print(tr("mode9_result_ok")(fname))
        except Exception as e:
            print(tr("mode9_result_fail")(fname, e))

    # Nettoyage APRES la copie (voir docstring) -- helpers_dst exclu : ses
    # fichiers ne suivent pas la convention de famille par "[" et ne sont
    # jamais renommes entre versions jusqu'ici, rien de stale a y detecter.
    for dst_dir in (manual_dst, events_dst):
        _remove_stale_files_fs(dst_dir, new_names_by_dir.get(dst_dir, set()))

    return (ok_count, total_count)


# Identifiants par defaut Recalbox (SSH root, documentes publiquement par le
# projet Recalbox lui-meme) -- utilises uniquement pour le repli SSH/SFTP
# quand le partage SMB est injoignable (ex: segmentation VLAN qui bloque
# 445/139 mais autorise 22, cas reel rencontre par un utilisateur).
RECALBOX_SSH_USER = "root"
RECALBOX_SSH_PASSWORD = "recalboxroot"
RECALBOX_SSH_USERSCRIPTS_PATH = "/recalbox/share/userscripts"


def is_recalbox_ssh_reachable(host: str, timeout: float = 1.5) -> bool:
    """Teste la joignabilite reelle du port SSH (22) -- meme logique que
    is_recalbox_reachable() (port 445/SMB)."""
    if not host:
        return False
    import socket
    try:
        with socket.create_connection((host, 22), timeout=timeout):
            return True
    except OSError:
        return False


def _ssh_connect_recalbox(recalbox_host: str):
    """Ouvre une connexion SSH vers la Recalbox (identifiants par defaut).
    Retourne le client paramiko connecte, ou None si paramiko est
    indisponible ou la connexion echoue (message deja imprime)."""
    if not _ensure_paramiko():
        return None
    import paramiko

    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    try:
        client.connect(
            recalbox_host,
            username=RECALBOX_SSH_USER,
            password=RECALBOX_SSH_PASSWORD,
            timeout=5, banner_timeout=5, auth_timeout=5,
            # look_for_keys/allow_agent=False : par defaut paramiko essaie
            # d'abord toute cle privee locale (~/.ssh) puis un agent SSH
            # (Pageant, etc.) AVANT le mot de passe -- si l'utilisateur a des
            # cles SSH configurees pour d'autres usages (GitHub, serveurs de
            # travail...), ces tentatives peuvent epuiser le nombre max de
            # tentatives d'authentification du serveur dropbear de la
            # Recalbox avant meme que le mot de passe root/root soit essaye,
            # ce qui remonte "Authentication failed" alors que le mot de
            # passe est correct (confirme par un outil tiers fonctionnel
            # avec les memes identifiants). Recalbox est un systeme a
            # identifiants fixes connus : jamais besoin d'essayer une cle.
            look_for_keys=False, allow_agent=False,
        )
        return client
    except Exception as e:
        print(tr("ssh_connect_fail")(recalbox_host, e))
        return None


def reboot_recalbox(recalbox_host: str) -> bool:
    """v68 -- Redemarre la Recalbox par SSH (commande « reboot », memes identifiants que l'installation des scripts).
    Propose par le GUI apres un Mode 9 : les scripts utilisateur ne sont pris en compte qu'au demarrage. La connexion tombe
    pendant le redemarrage : on n'attend pas la fin de la commande. True si la commande a ete envoyee."""
    client = _ssh_connect_recalbox(recalbox_host)
    if client is None:
        return False
    try:
        client.exec_command("reboot", timeout=5)
        time.sleep(1.0)     # laisse partir la requete avant de fermer le canal
        return True
    except Exception as e:
        print(f"❌ Redémarrage de la Recalbox impossible : {e}")
        return False
    finally:
        try:
            client.close()
        except Exception:
            pass


def _sftp_ensure_userscripts_dirs(sftp) -> tuple:
    """Cree (si besoin) les dossiers userscripts/, userscripts/manual/ et
    userscripts/dmd_helpers/ distants (v38 -- ajout de dmd_helpers/).
    Retourne (manual_dst, helpers_dst)."""
    manual_dst = f"{RECALBOX_SSH_USERSCRIPTS_PATH}/manual"
    helpers_dst = f"{RECALBOX_SSH_USERSCRIPTS_PATH}/dmd_helpers"
    for remote_dir in (RECALBOX_SSH_USERSCRIPTS_PATH, manual_dst, helpers_dst):
        try:
            sftp.mkdir(remote_dir)
        except IOError:
            pass  # existe deja
    return manual_dst, helpers_dst


def _sftp_remove_stale_files(sftp, remote_dir: str, new_names) -> int:
    """Equivalent SFTP de _remove_stale_files_fs() -- meme logique
    (_find_stale_files()), sur un dossier distant via sftp.listdir()/
    sftp.remove() plutot que pathlib. is_manual determine d'apres le
    dernier segment du chemin distant ("manual" ou non)."""
    import stat as stat_module
    try:
        existing_names = [
            n for n in sftp.listdir(remote_dir)
            if not stat_module.S_ISDIR(sftp.stat(f"{remote_dir}/{n}").st_mode)
        ]
    except IOError:
        return 0
    is_manual = remote_dir.rstrip("/").rsplit("/", 1)[-1] == "manual"
    stale = _find_stale_files(existing_names, new_names, is_manual)
    removed = 0
    for name in sorted(stale):
        try:
            sftp.remove(f"{remote_dir}/{name}")
            removed += 1
            print(tr("mode9_result_removed")(name))
        except IOError as e:
            print(tr("mode9_result_fail")(name, e))
    return removed


def install_staged_scripts_via_ssh(staged_dir: Path, recalbox_host: str, progress_cb=None) -> tuple:
    r"""
    Repli SSH/SFTP de install_staged_scripts_to_share() quand le partage
    SMB (\\<host>\share) est injoignable -- ex: segmentation VLAN qui
    bloque les ports 445/139 mais autorise le port 22 (cas reel
    rencontre). Copie les scripts DEJA telecharges localement
    (stage_recalbox_scripts_locally) vers
    /recalbox/share/userscripts/... via SFTP, y compris dmd_helpers/
    (v38), avec les identifiants par defaut Recalbox (root/root). Nettoie
    aussi les fichiers stales APRES la copie (voir
    install_staged_scripts_to_share(), meme raisonnement -- garder les
    anciens fonctionnels si la copie des nouveaux echoue en cours de
    route). Retourne (fichiers_ok, fichiers_total) ; (0, 0) si paramiko
    indisponible, hote vide, dossier local vide, ou connexion SSH
    impossible.
    """
    if not recalbox_host or not staged_dir.exists():
        return (0, 0)

    manual_src = staged_dir / "manual"
    helpers_src = staged_dir / "dmd_helpers"
    src_files = []
    if manual_src.exists():
        src_files += [(p, "manual") for p in sorted(manual_src.glob("*.sh"))]
    if helpers_src.exists():
        src_files += [(p, "helper") for p in sorted(helpers_src.iterdir()) if p.is_file()]
    src_files += [(p, "event") for p in sorted(staged_dir.glob("*.sh"))]
    if not src_files:
        return (0, 0)

    client = _ssh_connect_recalbox(recalbox_host)
    if client is None:
        return (0, 0)

    ok_count = 0
    total_count = len(src_files)
    try:
        sftp = client.open_sftp()
        try:
            manual_dst, helpers_dst = _sftp_ensure_userscripts_dirs(sftp)
            remote_dir_for = {
                "manual": manual_dst,
                "helper": helpers_dst,
                "event": RECALBOX_SSH_USERSCRIPTS_PATH,
            }
            new_names_by_dir = {}
            for i, (src, kind) in enumerate(src_files, 1):
                fname = src.name
                if progress_cb is not None:
                    progress_cb("install_recalbox_scripts", i, total_count, fname)
                remote_dir = remote_dir_for[kind]
                remote_path = f"{remote_dir}/{fname}"
                new_names_by_dir.setdefault(remote_dir, set()).add(fname)
                try:
                    sftp.put(str(src), remote_path)
                    sftp.chmod(remote_path, 0o755)
                    ok_count += 1
                    print(tr("mode9_result_ok")(fname))
                except Exception as e:
                    print(tr("mode9_result_fail")(fname, e))

            # Nettoyage APRES la copie -- helpers_dst exclu (meme motif que
            # cote SMB, voir install_staged_scripts_to_share()).
            for remote_dir in (manual_dst, RECALBOX_SSH_USERSCRIPTS_PATH):
                _sftp_remove_stale_files(sftp, remote_dir, new_names_by_dir.get(remote_dir, set()))
        finally:
            sftp.close()
    finally:
        client.close()

    return (ok_count, total_count)


def install_recalbox_scripts(staged_dir: Path, recalbox_host: str, progress_cb=None) -> tuple:
    """
    Installe les scripts deja mis en scene localement (staged_dir) vers la
    Recalbox -- SMB en priorite (install_staged_scripts_to_share), repli
    SSH/SFTP automatique (install_staged_scripts_via_ssh) si le partage
    SMB est injoignable. Utilisee par le Mode 1. Retourne
    (fichiers_ok, fichiers_total, methode) ou methode vaut "smb", "ssh",
    ou None (aucune des deux methodes n'a abouti).
    """
    if not recalbox_host:
        return (0, 0, None)

    if is_recalbox_reachable(recalbox_host):
        ok, total = install_staged_scripts_to_share(staged_dir, recalbox_host, progress_cb=progress_cb)
        if total > 0:
            return (ok, total, "smb")

    print(tr("mode9_smb_fallback_ssh"))
    ok, total = install_staged_scripts_via_ssh(staged_dir, recalbox_host, progress_cb=progress_cb)
    if total > 0:
        return (ok, total, "ssh")

    return (0, 0, None)


# v50 -- fichiers .hi (hi-scores) : Mode 1 ET Mode 9 les copient aussi vers la
# Recalbox, JAMAIS en ecrasant un .hi deja present (demande utilisateur :
# un .hi existant vient peut-etre d'une vraie partie du joueur). Source :
# UN seul zip sur GitHub (tools/hiscore_recalbox/hiscore_hi_pack.zip, ~600 Ko,
# genere depuis tools/hiscore_recalbox/hi/) plutot que ~3000 telechargements
# unitaires ; les chemins DANS le zip sont ceux de /recalbox/share/saves/
# (fbneo/fbneo/<rom>.hi, mame/mame0278/hiscore/<rom>.hi). Les JSON hi-score
# (verified_default_scores.json, hiscore_manifest.json) ne sont PAS geres ici :
# ils voyagent deja avec userscripts/dmd_helpers/ (scripts Recalbox), il suffit
# de tenir tools/recalbox_scripts/dmd_helpers/ a jour sur GitHub.
#
# v51 -- plus de version MAME en dur (demande utilisateur : "a chaque
# changement de set il faudra refaire une modification du tools") : le zip v2
# range les .hi MAME dans "mame/hiscore/<rom>.hi" SANS numero de version, et
# le toolkit choisit le dossier cible sur la Recalbox elle-meme :
# saves/mame/<coeur>/hiscore/, <coeur> = mame.core de recalbox.conf (le dossier
# de sauvegarde suit le COEUR et non le romset -- verifie sur RB2 le 23/09 :
# roms mame0288, coeur mame0278, .hi dans saves/mame/mame0278/hiscore), a
# defaut le plus recent dossier saves/mame/mame0NNN present, a defaut rien
# (les .hi MAME sont alors sautes, message dedie). Nouveau nom de zip
# (hiscore_hi_pack_v2.zip) : l'ancien hiscore_hi_pack.zip (chemins mame0278)
# reste en place pour le build 7550 deja publie qui le lit tel quel.
# v218 -- le pack suit la branche du canal de la Recalbox visee (comme les scripts : scripts_branch()), repli sur main
GITHUB_HISCORE_PACK_URL = "https://raw.githubusercontent.com/shan-aya/RecalBoxDMD/main/tools/hiscore_recalbox/hiscore_hi_pack_v2.zip"


def _hiscore_pack_urls():
    urls = []
    try:
        br = scripts_branch()
    except Exception:
        br = "main"
    for b in (br, "main"):
        u = GITHUB_HISCORE_PACK_URL.replace("/RecalBoxDMD/main/", f"/RecalBoxDMD/{b}/")
        if u not in urls:
            urls.append(u)
    return urls
RECALBOX_SSH_SAVES_PATH = "/recalbox/share/saves"
RECALBOX_SSH_CONF_PATH = "/recalbox/share/system/recalbox.conf"
HISCORE_PACK_MAX_FILE_BYTES = 65536  # garde-fou : un .hi fait quelques dizaines/centaines d'octets
HISCORE_MAME_NEUTRAL_PREFIX = "mame/hiscore/"
# v218 -- SOURCE GitLab Recalbox (package/libretro-mame/*/0001-libretro-mame-fix-hiscore.patch, cœurs old ET latest) : le
# plugin hiscore ecrit dans /recalbox/share/saves/mame/<VERSION>/hiscore, VERSION = LIBRETRO_MAME_<OLD|LATEST>_VERSION_NAME
# du .mk (mame0278 pour mame_old, mame0287 pour mame_latest ; RB10 : coeurs mame0NNN). Seuls cfg/diff/nvram vont dans
# saves/mame/mame/ (mesure RB2 28/11) -- ne PAS y mettre les .hi. MAJ de MAME_RB11_VERSIONS a chaque bump du .mk GitLab.
# Dossiers .hi MAME a alimenter = coeur de recalbox.conf (alias resolu) + versions RB11 connues + dossiers mame0NNN presents.
import re as _re_hi
MAME_MODERN_CORE_RE = _re_hi.compile(r"^mame0\d{3}$")
MAME_CORE_ALIASES = {"mame_old": "mame0278", "mame_latest": "mame0287"}
MAME_RB11_VERSIONS = ("mame0278", "mame0287")
MAME_RB10_VERSIONS = ("mame0258", "mame0278")  # coeurs mame0NNN de la Recalbox 10 (systemlist.xml 10.1.1 de RB1)
# v219 -- LES ALIAS mame_old / mame_latest NE VALENT QUE SUR RB11 : RB1 (10.1.1, 29/11) garde un mame.core=mame_latest herite d'un essai RB11 alors
# que son coeur n'existe pas ; le traduire en mame0287 aurait cree un dossier faux. Profil de la Recalbox visee (rb10 / rb11 / "" inconnu) lu
# par install_hiscore_files() via read_recalbox_version() ; inconnu : l'alias n'est suivi que s'il est ecrit dans recalbox.conf.
_HISCORE_PROFILE = [""]


def _conf_mame_core_raw(conf_text):
    for line in (conf_text or "").splitlines():
        line = line.strip()
        if line.startswith("mame.core="):
            return line.split("=", 1)[1].strip()
    return ""


def _mame_target_cores(primary, mame_save_dirs, conf_text=""):
    """Dossiers saves/mame/<version>/hiscore a alimenter. Le plugin ne cree QUE le dernier niveau (mesure RB2) : un dossier <version>
    absent = aucun .hi sauvegarde, d'ou la creation de tous les coeurs reels de la version de Recalbox.
    rb11 : coeur de recalbox.conf (alias resolu) + mame0278 + mame0287 ; rb10 : coeur mame0NNN du conf + mame0258 + mame0278 ;
    inconnu : coeur du conf + (versions RB11 si le conf porte un alias) ; toujours + tout dossier mame0NNN deja present."""
    out = []
    def add(c):
        if c and c not in out:
            out.append(c)
    alias_core = MAME_CORE_ALIASES.get(_conf_mame_core_raw(conf_text))
    profile = _HISCORE_PROFILE[0] or ("rb11" if alias_core else "")
    add(primary)
    if profile == "rb11":
        add(alias_core)
        for v in MAME_RB11_VERSIONS:
            add(v)
    elif profile == "rb10":
        for v in MAME_RB10_VERSIONS:
            add(v)
    for d in sorted(mame_save_dirs or []):
        if MAME_MODERN_CORE_RE.match(d):
            add(d)
    return out


def _pick_mame_core(conf_text, mame_save_dirs):
    """Choisit le coeur MAME cible (ex. "mame0278").
    1. mame.core de recalbox.conf s'il est de la forme mame0NNN ;
    2. sinon le dossier saves/mame/mame0NNN/hiscore ou MAME a ecrit un .hi le
       plus RECEMMENT (= coeur reellement utilise). Constate sur RB1 (Pi) le
       23/09 : pas de mame.core dans recalbox.conf, coeur par defaut
       systemlist.xml = mame0258, mais les vrais .hi sont dans mame0278 (670
       fichiers contre 4) -- ni "le plus grand numero" ni "le coeur par defaut"
       ne sont donc fiables seuls ;
    3. sinon (aucun .hi nulle part) le plus grand numero de dossier present ;
    4. sinon None.
    mame_save_dirs : {nom_dossier: mtime du .hi le plus recent, 0 si aucun}
    (une simple liste de noms est aussi acceptee, mtimes alors a 0)."""
    import re
    modern = MAME_MODERN_CORE_RE
    for line in (conf_text or "").splitlines():
        line = line.strip()
        if line.startswith("mame.core="):
            core = line.split("=", 1)[1].strip()
            if modern.match(core):
                return core
            break
    if not isinstance(mame_save_dirs, dict):
        mame_save_dirs = {d: 0 for d in (mame_save_dirs or [])}
    cands = {d: m for d, m in mame_save_dirs.items() if modern.match(d)}
    if not cands:
        return None
    return max(cands, key=lambda d: (cands[d], d))


def _map_hiscore_paths(files, mame_core):
    """Remplace le prefixe neutre "mame/hiscore/" par "mame/<coeur>/hiscore/".
    Sans coeur determinable, les .hi MAME sont retires (message imprime)."""
    cores = [mame_core] if isinstance(mame_core, str) else [c for c in (mame_core or []) if c]
    mapped, dropped = [], 0
    for rel, data in files:
        if rel.startswith(HISCORE_MAME_NEUTRAL_PREFIX):
            if not cores:
                dropped += 1
                continue
            for c in cores:
                mapped.append((f"mame/{c}/hiscore/{rel[len(HISCORE_MAME_NEUTRAL_PREFIX):]}", data))
            continue
        mapped.append((rel, data))
    if dropped:
        print(tr("hiscore_no_mame_core")(dropped))
    elif cores:
        print(tr("hiscore_mame_core")(", ".join(cores)))
    return mapped


def _fetch_hiscore_pack():
    """Telecharge le zip des .hi depuis GitHub et retourne la liste
    [(chemin_relatif_a_saves, octets), ...], ou None (message deja imprime)
    si le telechargement/l'ouverture echoue. Ignore toute entree qui n'est
    pas un .hi, qui sort de l'arborescence (chemin absolu, "..", antislash)
    ou qui depasse HISCORE_PACK_MAX_FILE_BYTES."""
    import io
    import zipfile
    import urllib.request

    zf, err = None, None
    for url in _hiscore_pack_urls():
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "recalbox-toolkit"})
            with urllib.request.urlopen(req, timeout=60) as resp:
                data = resp.read()
            zf = zipfile.ZipFile(io.BytesIO(data))
            break
        except Exception as e:
            err = e
    if zf is None:
        print(tr("hiscore_fetch_fail")(err))
        return None

    files = []
    for info in zf.infolist():
        name = info.filename
        if info.is_dir() or not name.lower().endswith(".hi"):
            continue
        if name.startswith("/") or "\\" in name or ".." in name.split("/"):
            continue
        if info.file_size > HISCORE_PACK_MAX_FILE_BYTES:
            continue
        files.append((name, zf.read(info)))
    return files


def _install_hiscore_via_share(files, recalbox_host: str, progress_cb=None):
    r"""Copie les .hi vers \\<host>\share\saves\... sans jamais ecraser
    (creation exclusive "xb" : meme une course avec une partie en cours ne
    peut pas remplacer un fichier). Retourne (copies, deja_presents, total),
    ou None si le partage est injoignable (l'appelant tente alors SSH)."""
    share_root = Path(rf"\\{recalbox_host}\share")
    try:
        os.listdir(share_root)
    except OSError:
        return None

    saves = share_root / "saves"
    conf_text = ""
    try:
        conf_text = (share_root / "system" / "recalbox.conf").read_text(encoding="utf-8", errors="replace")
    except OSError:
        pass
    mame_dirs = {}
    try:
        for d in os.listdir(saves / "mame"):
            latest = 0
            try:
                with os.scandir(saves / "mame" / d / "hiscore") as it:
                    for e in it:
                        if e.name.endswith(".hi"):
                            latest = max(latest, e.stat().st_mtime)
            except OSError:
                pass
            mame_dirs[d] = latest
    except OSError:
        pass
    files = _map_hiscore_paths(files, _mame_target_cores(_pick_mame_core(conf_text, mame_dirs), mame_dirs, conf_text))

    existing_by_dir = {}
    copied = skipped = 0
    total = len(files)
    for i, (rel, data) in enumerate(files, 1):
        if progress_cb is not None and (i % 50 == 0 or i == total):
            progress_cb("install_hiscore", i, total, rel)
        dst = saves.joinpath(*rel.split("/"))
        d = dst.parent
        if d not in existing_by_dir:
            try:
                d.mkdir(parents=True, exist_ok=True)
                existing_by_dir[d] = set(os.listdir(d))
            except OSError as e:
                print(tr("mode9_result_fail")(str(d), e))
                existing_by_dir[d] = None
        names = existing_by_dir[d]
        if names is None:
            continue
        if dst.name in names:
            skipped += 1
            continue
        try:
            with open(dst, "xb") as fh:
                fh.write(data)
            copied += 1
        except FileExistsError:
            skipped += 1
        except OSError as e:
            print(tr("mode9_result_fail")(rel, e))
    return (copied, skipped, total)


def _sftp_mkdirs(sftp, remote_dir: str) -> None:
    """mkdir -p via SFTP (les segments existants sont ignores)."""
    cur = ""
    for part in [p for p in remote_dir.split("/") if p]:
        cur += "/" + part
        try:
            sftp.mkdir(cur)
        except IOError:
            pass  # existe deja


def _install_hiscore_via_ssh(files, recalbox_host: str, progress_cb=None):
    """Repli SSH/SFTP de _install_hiscore_via_share(), meme regle : un .hi
    deja present sur la Recalbox n'est jamais remplace (le contenu du
    dossier distant est liste une fois par dossier). Retourne
    (copies, deja_presents, total), ou None si SSH est indisponible."""
    import io

    client = _ssh_connect_recalbox(recalbox_host)
    if client is None:
        return None
    copied = skipped = 0
    try:
        sftp = client.open_sftp()
        try:
            conf_text = ""
            try:
                with sftp.open(RECALBOX_SSH_CONF_PATH, "r") as fh:
                    conf_text = fh.read().decode("utf-8", "replace")
            except IOError:
                pass
            mame_dirs = {}
            try:
                for d in sftp.listdir(f"{RECALBOX_SSH_SAVES_PATH}/mame"):
                    latest = 0
                    if MAME_MODERN_CORE_RE.match(d):
                        try:
                            for a in sftp.listdir_attr(f"{RECALBOX_SSH_SAVES_PATH}/mame/{d}/hiscore"):
                                if a.filename.endswith(".hi"):
                                    latest = max(latest, a.st_mtime or 0)
                        except IOError:
                            pass
                    mame_dirs[d] = latest
            except IOError:
                pass
            files = _map_hiscore_paths(files, _mame_target_cores(_pick_mame_core(conf_text, mame_dirs), mame_dirs, conf_text))
            total = len(files)
            existing_by_dir = {}
            for i, (rel, data) in enumerate(files, 1):
                if progress_cb is not None and (i % 50 == 0 or i == total):
                    progress_cb("install_hiscore", i, total, rel)
                remote_dir = f"{RECALBOX_SSH_SAVES_PATH}/{rel.rsplit('/', 1)[0]}"
                name = rel.rsplit("/", 1)[-1]
                if remote_dir not in existing_by_dir:
                    _sftp_mkdirs(sftp, remote_dir)
                    try:
                        existing_by_dir[remote_dir] = set(sftp.listdir(remote_dir))
                    except IOError:
                        existing_by_dir[remote_dir] = None
                names = existing_by_dir[remote_dir]
                if names is None:
                    continue
                if name in names:
                    skipped += 1
                    continue
                try:
                    sftp.putfo(io.BytesIO(data), f"{remote_dir}/{name}")
                    copied += 1
                except Exception as e:
                    print(tr("mode9_result_fail")(rel, e))
        finally:
            sftp.close()
    finally:
        client.close()
    return (copied, skipped, total)


def install_hiscore_files(recalbox_host: str, progress_cb=None) -> tuple:
    """Copie les .hi hi-score (fbneo + mame0278) vers /recalbox/share/saves/
    de la Recalbox, en sautant tout fichier deja present (jamais d'ecrasement).
    SMB en priorite, repli SSH/SFTP. Utilisee par le Mode 1 et le Mode 9.
    Imprime elle-meme la phase et le bilan. Retourne
    (copies, deja_presents, total, methode) avec methode "smb", "ssh" ou None
    (rien n'a pu etre fait : hote vide, GitHub ou Recalbox injoignable)."""
    if not recalbox_host:
        return (0, 0, 0, None)
    print(tr("hiscore_phase"))
    try:
        _HISCORE_PROFILE[0] = recalbox_profile_of(read_recalbox_version(recalbox_host))
    except Exception:
        _HISCORE_PROFILE[0] = ""
    files = _fetch_hiscore_pack()
    if not files:
        return (0, 0, 0, None)

    result, method = None, None
    if is_recalbox_reachable(recalbox_host):
        result = _install_hiscore_via_share(files, recalbox_host, progress_cb=progress_cb)
        method = "smb"
    if result is None:
        print(tr("mode9_smb_fallback_ssh"))
        result = _install_hiscore_via_ssh(files, recalbox_host, progress_cb=progress_cb)
        method = "ssh"
    if result is None:
        print(tr("hiscore_unavailable"))
        return (0, 0, 0, None)

    copied, skipped, total = result
    print(tr("hiscore_result")(copied, skipped, method))
    return (copied, skipped, total, method)


def download_recalbox_scripts(recalbox_host: str, progress_cb=None, listen_keyboard: bool = True):
    r"""
    Installe/met a jour les scripts utilisateur Recalbox (WiFi Recovery DMD,
    Config Web DMD, Reboot DMD, Luminosite DMD +10%/-10%, pont marquee,
    dmd_helpers/ -- v42) en les telechargeant depuis GitHub
    (tools/recalbox_scripts/ : scripts d'evenement a plat a la racine,
    manual/ et dmd_helpers/ en sous-dossiers dedies) directement vers le
    partage reseau \\<recalbox_host>\share, route vers userscripts/manual,
    userscripts/dmd_helpers ou userscripts/ (evenements) selon la
    provenance. Nettoie aussi les fichiers STALES apres la copie (meme
    logique que install_staged_scripts_to_share(), voir sa docstring) --
    v42, cette fonction ne le faisait pas jusqu'ici. Retourne un tuple
    (fichiers_ok, fichiers_total). Si recalbox_host est vide, retourne
    (0, 0) sans rien faire -- geree comme un skip silencieux par les
    appelants. Utilisee par le Mode 9 (installe directement, sans mise en
    scene locale) -- le Mode 1 utilise desormais
    stage_recalbox_scripts_locally() + install_recalbox_scripts().
    Repli SSH/SFTP automatique (_download_recalbox_scripts_via_ssh) si le
    partage SMB est injoignable -- ex: segmentation VLAN qui bloque
    445/139 mais autorise 22 (cas reel rencontre).
    """
    import urllib.request

    if not recalbox_host:
        return (0, 0)

    # Diagnostic : repr() plutot qu'un simple print -- un caractere invisible
    # (espace de largeur nulle U+200B, etc.) issu d'un copier-coller ne serait
    # jamais visible dans un print() normal ni retire par .strip() (qui ne
    # retire que les espaces Unicode "classiques"), mais apparaitrait ici en
    # toutes lettres (​...). Ajoute suite a un cas reel ou meme nom/IP
    # confirmes identiques cote utilisateur, le SMB par IP echouait sans
    # raison nette identifiee par ailleurs.
    print(f"[DEBUG] recalbox_host={recalbox_host!r}")

    # Pre-verification rapide (socket, ~1.5s) avant os.listdir() sur le
    # chemin UNC -- meme garde deja utilisee par install_recalbox_scripts()
    # (Mode 1) mais qui manquait ici (Mode 9). Sans elle, un hote saisi en
    # IP directe (par opposition a un nom NetBIOS resolu localement) peut
    # faire attendre le redirecteur SMB de Windows tres longtemps avant de
    # lever une erreur -- donnant l'impression que "l'IP ne marche pas" alors
    # que le repli SSH, plus bas, aurait tres bien fonctionne s'il avait ete
    # atteint plus vite.
    share_root = Path(rf"\\{recalbox_host}\share")
    if not is_recalbox_reachable(recalbox_host):
        print(tr("mode9_share_unreachable")(recalbox_host))
        return _download_recalbox_scripts_via_ssh(
            recalbox_host, progress_cb=progress_cb, listen_keyboard=listen_keyboard
        )
    try:
        os.listdir(share_root)
    except OSError as e:
        # winerror 1272 = Windows bloque l'acces invite SMB non authentifie
        # (EnableInsecureGuestLogons=False, defaut Windows 10/11) -- distinct
        # d'un partage reellement injoignable, message dedie pour eviter que
        # l'utilisateur cherche du cote reseau/IP alors que RB repond bien.
        # Dans les deux cas, tentative de repli SSH avant d'abandonner.
        if getattr(e, "winerror", None) == 1272:
            print(tr("mode9_guest_blocked"))
        else:
            print(tr("mode9_share_unreachable")(recalbox_host))
        return _download_recalbox_scripts_via_ssh(
            recalbox_host, progress_cb=progress_cb, listen_keyboard=listen_keyboard
        )

    event_files = _list_recalbox_script_files()
    if not event_files:
        return (0, 0)
    manual_files = _list_recalbox_manual_files()
    if manual_files is None:
        manual_files = []
    helper_files = _list_recalbox_dmd_helpers_files()
    if helper_files is None:
        helper_files = []

    manual_dir = share_root / "userscripts" / "manual"
    events_dir = share_root / "userscripts"
    helpers_dir = share_root / "userscripts" / "dmd_helpers"
    manual_dir.mkdir(parents=True, exist_ok=True)
    events_dir.mkdir(parents=True, exist_ok=True)
    if helper_files:
        helpers_dir.mkdir(parents=True, exist_ok=True)

    all_entries = (
        [(f, "event") for f in event_files]
        + [(f, "manual") for f in manual_files]
        + [(f, "helper") for f in helper_files]
    )
    ok_count = 0
    total_count = len(all_entries)
    new_names_by_dir = {}
    stopped_early = False

    PAUSE.start(listen_keyboard=listen_keyboard)
    try:
        for i, (f, kind) in enumerate(all_entries, 1):
            PAUSE.wait_if_paused()
            if PAUSE.should_stop() or PAUSE.should_skip():
                stopped_early = True
                break
            fname = f["name"]
            if progress_cb is not None:
                progress_cb("install_recalbox_scripts", i, total_count, fname)
            if kind == "helper":
                raw_url = f"{_gh_scripts_raw()}/dmd_helpers/{urllib.request.quote(fname)}"
                dst_dir = helpers_dir
            elif kind == "manual":
                raw_url = f"{_gh_scripts_raw()}/manual/{urllib.request.quote(fname)}"
                dst_dir = manual_dir
            else:
                raw_url = f"{_gh_scripts_raw()}/{urllib.request.quote(fname)}"
                dst_dir = events_dir
            dst = dst_dir / fname
            new_names_by_dir.setdefault(dst_dir, set()).add(fname)
            try:
                urllib.request.urlretrieve(raw_url, dst)
                ok_count += 1
                print(tr("mode9_result_ok")(fname))
            except Exception as e:
                print(tr("mode9_result_fail")(fname, e))
    finally:
        PAUSE.stop()

    # Nettoyage APRES la copie, jamais avant (voir install_staged_scripts_
    # to_share()) -- SEULEMENT si le lot complet a ete copie (pas de Stop/
    # Skip en cours de route) : un arret premature laisserait
    # new_names_by_dir incomplet, risquant de supprimer a tort des fichiers
    # pas encore remplaces. helpers_dir exclu, meme raison que Mode 1 (pas
    # de convention de renommage a y detecter).
    if not stopped_early:
        for dst_dir in (manual_dir, events_dir):
            _remove_stale_files_fs(dst_dir, new_names_by_dir.get(dst_dir, set()))

    return (ok_count, total_count)


def _download_recalbox_scripts_via_ssh(recalbox_host: str, progress_cb=None, listen_keyboard: bool = True) -> tuple:
    r"""
    Repli SSH/SFTP de download_recalbox_scripts() (Mode 9) quand le
    partage SMB est injoignable -- meme liste de scripts (GitHub), meme
    routage manual/dmd_helpers/racine et meme nettoyage stale (v42) que la
    version SMB, mais ecrits directement via SFTP dans
    /recalbox/share/userscripts/... (identifiants par defaut Recalbox)
    plutot que \\<host>\share. Retourne (fichiers_ok, fichiers_total) ;
    (0, 0) si paramiko indisponible ou connexion SSH impossible.

    v42 -- corrige au passage un bug latent jamais exerce (le SMB
    fonctionne toujours en pratique, ce repli SSH n'avait jamais ete
    reellement declenche) : _sftp_ensure_userscripts_dirs() retourne un
    tuple (manual_dst, helpers_dst), mais l'appel precedent le recuperait
    dans une seule variable non depaquetee (manual_dst = tuple entier),
    ce qui aurait produit un remote_path invalide des le premier script
    manuel copie par ce chemin.
    """
    import urllib.request

    event_files = _list_recalbox_script_files()
    if not event_files:
        return (0, 0)
    manual_files = _list_recalbox_manual_files()
    if manual_files is None:
        manual_files = []
    helper_files = _list_recalbox_dmd_helpers_files()
    if helper_files is None:
        helper_files = []

    client = _ssh_connect_recalbox(recalbox_host)
    if client is None:
        return (0, 0)

    all_entries = (
        [(f, "event") for f in event_files]
        + [(f, "manual") for f in manual_files]
        + [(f, "helper") for f in helper_files]
    )
    ok_count = 0
    total_count = len(all_entries)
    try:
        sftp = client.open_sftp()
        try:
            manual_dst, helpers_dst = _sftp_ensure_userscripts_dirs(sftp)
            new_names_by_dir = {}
            stopped_early = False
            PAUSE.start(listen_keyboard=listen_keyboard)
            try:
                for i, (f, kind) in enumerate(all_entries, 1):
                    PAUSE.wait_if_paused()
                    if PAUSE.should_stop() or PAUSE.should_skip():
                        stopped_early = True
                        break
                    fname = f["name"]
                    if progress_cb is not None:
                        progress_cb("install_recalbox_scripts", i, total_count, fname)
                    if kind == "helper":
                        raw_url = f"{_gh_scripts_raw()}/dmd_helpers/{urllib.request.quote(fname)}"
                        remote_dir = helpers_dst
                    elif kind == "manual":
                        raw_url = f"{_gh_scripts_raw()}/manual/{urllib.request.quote(fname)}"
                        remote_dir = manual_dst
                    else:
                        raw_url = f"{_gh_scripts_raw()}/{urllib.request.quote(fname)}"
                        remote_dir = RECALBOX_SSH_USERSCRIPTS_PATH
                    remote_path = f"{remote_dir}/{fname}"
                    new_names_by_dir.setdefault(remote_dir, set()).add(fname)
                    try:
                        with urllib.request.urlopen(raw_url, timeout=15) as resp:
                            data = resp.read()
                        with sftp.open(remote_path, "wb") as rf:
                            rf.write(data)
                        sftp.chmod(remote_path, 0o755)
                        ok_count += 1
                        print(tr("mode9_result_ok")(fname))
                    except Exception as e:
                        print(tr("mode9_result_fail")(fname, e))
            finally:
                PAUSE.stop()

            # Nettoyage APRES la copie, meme garde stopped_early que la
            # version SMB -- helpers_dst exclu, meme raison.
            if not stopped_early:
                for remote_dir in (manual_dst, RECALBOX_SSH_USERSCRIPTS_PATH):
                    _sftp_remove_stale_files(
                        sftp, remote_dir, new_names_by_dir.get(remote_dir, set())
                    )
        finally:
            sftp.close()
    finally:
        client.close()

    return (ok_count, total_count)


def mode_install_recalbox_scripts_console():
    """Mode avance (console) : installe/met a jour les scripts Recalbox seuls,
    sans rejouer tout le pipeline Mode 1."""
    title(tr("mode9_title"))
    print(tr("mode9_desc"))
    print()

    target = detect_recalbox_share()
    if target:
        print(tr("mode9_autodetect_ok")(target))
    else:
        default_host = (split_recalbox_ips(prefs.get("recalbox_ip")) or [""])[0]
        prompt = tr("mode9_ip_prompt")
        if default_host:
            prompt = f"{prompt} [{default_host}]"
        raw = input(f"  {prompt} : ").strip()
        target = raw or default_host
        if not target:
            print(tr("mode9_share_unreachable")(""))
            return
        prefs.set("recalbox_ip", target)

    ok_count, total = download_recalbox_scripts(target, listen_keyboard=True)
    # v50 -- .hi hi-score (jamais d'ecrasement), voir install_hiscore_files()
    install_hiscore_files(target)
    sep()
    print(tr("done"))
    if total > 0:
        print(f"  {ok_count}/{total}")


# ─────────────────────────────────────────────────────────────────────────────
#  BUILD SYSTEMS CACHE  (systems_cache.dat pour l'ESP32)
# ─────────────────────────────────────────────────────────────────────────────


_STATIC_GAME_EXTS = (".raw565", ".png")
_ANIM_GAME_EXTS = (".raw565pack", ".gif")


def _game_image_kinds(system_dir: Path) -> tuple[bool, bool]:
    """(images fixes presentes, images animees presentes) parmi les images de
    jeux de system_dir, sous-dossiers compris ; s'arrete des que les deux sont
    trouvees (v54)."""
    has_static = has_anim = False
    if not system_dir.is_dir():
        return False, False
    for _root, _dirs, files in os.walk(system_dir):
        for fn in files:
            low = fn.lower()
            if low.endswith(_ANIM_GAME_EXTS):
                has_anim = True
            elif low.endswith(_STATIC_GAME_EXTS):
                has_static = True
            if has_static and has_anim:
                return True, True
    return has_static, has_anim


def build_systems_cache(
    systems_dir: Path,
    output_path: Path,
    progress_cb=None,
    slow_threshold: Optional[int] = None,
):
    """
    Génère systems_cache.dat au format attendu par l'ESP32 :
      g nes
      p snes
      g neogeo
    Scanne systems_dir/_defaults/ — un fichier par système (gif prioritaire).

    slow_threshold : nombre de fichiers .raw565/.raw565pack/.meta au-dela
    duquel un BUCKET (sous-dossier alphabetique A..Z/#, voir chantier
    "bucket") recoit le flag "L" (lent). None (par defaut) = lu depuis
    la preference utilisateur "slow_threshold" (onglet Parametres, v33)
    -- source unique pour tous les appelants (GUI Mode 1/3/8, CLI), repli
    800 sur toute erreur de lecture/conversion (v8 RecalBoxDMD_prefs.py :
    800, pas 5000 -- ce seuil s'applique desormais PAR BUCKET, pas par
    systeme entier, le 5000 n'avait de sens que dans l'ancien calcul
    agrege).
    """
    if slow_threshold is None:
        try:
            slow_threshold = int(prefs.get("slow_threshold") or 800)
        except (TypeError, ValueError):
            slow_threshold = 800

    defaults_dir = systems_dir / "_defaults"
    if not defaults_dir.exists():
        print(tr("sysc_no_defaults"))
        return 0

    # Collecte tous les noms de systèmes présents dans _defaults/ et détermine p/g/b
    # Format attendu par le firmware (buildSysDefaultCache) :
    #   p : <sys>.raw565
    #   g : <sys>.raw565pack + <sys>.meta
    #   b : <sys>.raw565 + (<sys>.raw565pack + <sys>.meta)
    #
    # Compat legacy (PNG/GIF) : si raw565/raw565pack/meta manquants, on retombe sur
    #   - .gif -> g
    #   - .png -> p

    entries: dict[str, tuple[str, str]] = {}

    # Firmware : sysName vient des dossiers systèmes dans /systems (hors _defaults),
    # puis il teste /systems/_defaults/<sysName>.raw565 etc.
    # Donc on doit aligner la liste des "keys" sur les noms de dossiers dans systems_dir.
    sys_case: dict[str, str] = {}  # sys_lower -> sys_name (case d'origine)
    sys_lowers: set[str] = set()

    def add_sys_name(sys_name: str) -> None:
        sys_lower = sys_name.lower()
        sys_lowers.add(sys_lower)
        sys_case.setdefault(sys_lower, sys_name)

    # 1) noms depuis /systems (dossiers directs), pour matcher firmware
    for p in systems_dir.iterdir():
        if not p.is_dir():
            continue
        if p.name.lower() == "_defaults":
            continue
        add_sys_name(p.name)

    # 2) "default" peut n'avoir aucun dossier /systems/default, mais exister dans _defaults
    default_base = defaults_dir / "default"
    if default_base.with_suffix(".raw565").exists() or (
        default_base.with_suffix(".raw565pack").exists()
        and default_base.with_suffix(".meta").exists()
    ):
        add_sys_name("default")

    # 3) v52 -- PLUS de complement "tout stem de _defaults" : _defaults/
    # contient ~280 images (tous les systemes Recalbox + variantes comme
    # 3do-2, _shuffle), alors que le firmware ne garde que SYS_CACHE_MAX=160
    # systemes en memoire (troncature au-dela). Tant que le type etait deduit
    # des dossiers systems/<sys>/, ces noms sans dossier etaient ecartes ; avec
    # le type deduit de _defaults/ (voir plus bas) ils seraient tous retenus.
    # Liste alignee sur buildSysDefaultCache() du firmware : dossiers de
    # systems/ uniquement (+ "default", etape 2).

    # sysName vient de _defaults (ici: uniquement les raw565 présents)
    # classification b/g/p est faite en regardant systems/<sysName>/ (pas _defaults)
    defaults_raw565_stems: set[str] = set()
    for f in defaults_dir.iterdir():
        if not f.is_file():
            continue
        if f.suffix.lower() == ".raw565":
            defaults_raw565_stems.add(f.stem.lower())

    # DEBUG: vérifier que le dossier d'entrée contient bien des raw565pack/meta
    raw565pack_total = 0
    meta_total = 0
    raw565_total = 0
    try:
        for sys_entry in systems_dir.iterdir():
            if not sys_entry.is_dir():
                continue
            if sys_entry.name.lower() == "_defaults":
                continue
            for entry in sys_entry.iterdir():
                if not entry.is_file():
                    continue
                suf = entry.suffix.lower()
                if suf == ".raw565":
                    raw565_total += 1
                elif suf == ".raw565pack":
                    raw565pack_total += 1
                elif suf == ".meta":
                    meta_total += 1
    except Exception:
        pass

    print(
        f"[DEBUG] build_systems_cache systems_dir={systems_dir} "
        f"raw565={raw565_total} raw565pack={raw565pack_total} meta={meta_total}"
    )

    for sys_lower in sys_lowers:
        name = sys_case[sys_lower]

        # v54 -- type p/g/B deduit des images de JEUX de systems/<sys>/
        # (sous-dossiers compris), jamais de _defaults/ : les images systeme
        # de _defaults/ sont toujours en .raw565, seules les images de jeux
        # peuvent etre animees (regle utilisateur). Le firmware s'en sert pour
        # choisir l'ordre d'essai des images de jeux (CMD_GAME : raw565pack
        # d'abord si 'B') -- la v52 (type lu dans _defaults/) mettait TOUS les
        # systemes en 'p', et plus aucun raw565pack de jeu n'etait lu en
        # navigation. Images pas encore converties comptees comme ce qu'elles
        # deviendront (.png -> fixe, .gif -> animee, meme principe que le flag
        # lent v53) : corrige aussi le cas de la v52 (jeux encore en PNG issus
        # du Mode 3 => 0 systeme), sans repli sur _defaults/.
        #   p : image(s) fixe(s)   (.raw565 / .png)
        #   g : image(s) animee(s) (.raw565pack / .gif)
        #   B : les deux
        has_static, has_anim = _game_image_kinds(systems_dir / name)
        if sys_lower == "default":
            # pseudo-systeme sans jeux (etape 2) : garde son entree 'p' (v52)
            has_static = has_static or (defaults_dir / "default.raw565").exists()

        if has_anim and has_static:
            ftype = "B"
        elif has_anim:
            ftype = "g"
        elif has_static:
            ftype = "p"
        else:
            continue

        entries[sys_lower] = (name, ftype)

    count = len(entries)
    print(tr("sysc_found")(count))

    stems = sorted(entries.keys())
    total = len(stems)
    output_path.parent.mkdir(parents=True, exist_ok=True)   # mode 6 / 7 lance seul : le dossier de travail peut ne pas exister
    with open(output_path, "w", encoding="utf-8", newline="\n") as out:
        for idx, stem in enumerate(stems, 1):
            PAUSE.wait_if_paused()
            if PAUSE.should_stop() or PAUSE.should_skip():
                break

            name, ftype = entries[stem]

            # Flag "lent" (L) par SOUS-DOSSIER ALPHABETIQUE (bucket #/A..Z),
            # PAS par systeme entier (chantier "bucket", porte depuis le
            # worktree dev-slow-flag-per-bucket) : compte NON recursivement
            # (os.scandir) chaque bucket + les eventuels fichiers residuels
            # laisses "a plat" directement sous system_dir (contenu genere
            # par une version anterieure de l'outil, avant l'ajout du
            # bucketing alphabetique) -- ceux-ci sont assignes a leur
            # bucket via _bucket_letter_for_stem(), la MEME regle que celle
            # qui les aurait ranges au moment de l'ecriture. slow_threshold
            # (reglable, onglet Parametres -- v8 RecalBoxDMD_prefs.py :
            # defaut 800, PAS 5000 -- le 5000 n'avait de sens que pour
            # l'ancien calcul agrege par systeme entier, voir son
            # changelog) applique PAR BUCKET desormais, OR logique entre
            # les 3 extensions, identique a l'ancienne logique mais
            # appliquee par bucket plutot qu'a l'arbre entier.
            system_dir = systems_dir / name

            # v53 -- exts : extensions comptees comme UN MEME fichier final
            # sur la SD (demande utilisateur, 2026-09-24 : mame/S = 1326 .png
            # non convertis -> flag N, alors qu'une fois converti il donnerait
            # 1326 .raw565 -> L). Un .png deviendra un .raw565, un .gif un
            # .raw565pack + .meta (conversion 1 pour 1, puis suppression des
            # sources, voir _pipeline_mode_1). Compte par NOM DE JEU (stem) :
            # un jeu present a la fois en .png et en .raw565 (conversion
            # partielle) n'est compte qu'une fois. Inchange sur un dossier
            # deja converti.
            def count_ext_over_per_bucket(base: Path, exts: tuple, limit: int) -> dict:
                stems = {letter: set() for letter in LETTERS}
                for letter in LETTERS:
                    bucket_dir = base / letter
                    if not bucket_dir.is_dir():
                        continue
                    for entry in os.scandir(bucket_dir):
                        if entry.is_file() and entry.name.lower().endswith(exts):
                            stems[letter].add(Path(entry.name).stem.lower())
                # Residus non bucketises (a plat directement sous system_dir)
                for entry in os.scandir(base):
                    if entry.is_file() and entry.name.lower().endswith(exts):
                        stem = Path(entry.name).stem
                        stems[_bucket_letter_for_stem(stem)].add(stem.lower())
                return {letter: (len(s) > limit) for letter, s in stems.items()}

            raw565_over_b = {letter: False for letter in LETTERS}
            raw565pack_over_b = {letter: False for letter in LETTERS}
            meta_over_b = {letter: False for letter in LETTERS}
            if system_dir.exists() and system_dir.is_dir():
                raw565_over_b = count_ext_over_per_bucket(system_dir, (".raw565", ".png"), slow_threshold)
                raw565pack_over_b = count_ext_over_per_bucket(system_dir, (".raw565pack", ".gif"), slow_threshold)
                meta_over_b = count_ext_over_per_bucket(system_dir, (".meta", ".gif"), slow_threshold)

            bucket_flags = "".join(
                "L" if (raw565_over_b[letter] or raw565pack_over_b[letter] or meta_over_b[letter]) else "N"
                for letter in LETTERS
            )
            slow_flag = "L" if "L" in bucket_flags else "N"
            out.write(f"{ftype} {name} {slow_flag} {bucket_flags}\n")
            print(tr("sysc_line")(ftype, name))

            if progress_cb is not None:
                progress_cb("systems_cache", idx, total, stem)

    return count


def mode_systems_cache(sd_dir: Path):
    """Mode 5 : Génère systems_cache.dat depuis sd_card/systems/_defaults/"""
    title(tr("sysc_title"))

    default_systems = sd_dir / "systems"
    if default_systems.exists():
        print(f"{tr('cache_sys_detected')}{default_systems}")
        if ask_yes_no(tr("cache_sys_use")):
            systems_dir = default_systems
        else:
            print(tr("cache_sys_where"))
            sep("─")
            systems_dir = ask_path()
            if systems_dir is None:
                print(tr("back_main"))
                return
    else:
        print(f"{tr('cache_sys_missing')}{sd_dir}")
        print(tr("cache_sys_where"))
        sep("─")
        systems_dir = ask_path()
        if systems_dir is None:
            print(tr("back_main"))
            return

    sd_dir.mkdir(parents=True, exist_ok=True)
    output_path = sd_dir / "systems_cache.dat"

    count = build_systems_cache(systems_dir, output_path)

    sep()
    print(tr("done"))
    if count > 0:
        print(tr("sysc_done")(count, output_path))
        print(f"   💾 {output_path}")
        print(f"\n   {tr('sysc_copy')}")
        print(tr("sysc_hint"))
        return [output_path]
    return []


# ─────────────────────────────────────────────────────────────────────────────
#  MODE 6 — COPIE RAPIDE SUR CARTE SD (Windows / robocopy)
# ─────────────────────────────────────────────────────────────────────────────


def _format_size_gb(size_str) -> str:
    """Convertit une taille en octets (chaine, telle que renvoyee par WMI)
    en chaine lisible "X.X GB". "? GB" si vide/non convertible (ex: lecteur
    de carte SD sans carte inseree -- Size remonte vide dans ce cas)."""
    try:
        size_gb = int(str(size_str).strip()) / (1024**3)
        return f"{size_gb:.1f} GB"
    except Exception:
        return "? GB"


def _query_logical_disks_win32(drive_type: int = 2) -> list:
    """Lecteurs logiques d'un DriveType donne via l'API Win32 (kernel32 :
    GetLogicalDrives / GetDriveTypeW / GetVolumeInformationW /
    GetDiskFreeSpaceExW), meme format de retour que _query_logical_disks().
    Un lecteur sans media (lecteur de cartes vide) est renvoye avec
    VolumeName/Size/FileSystem vides, comme via WMI. SetErrorMode evite la
    boite "inserez un disque" de Windows. Erreur quelconque => []."""
    if sys.platform != "win32":
        return []
    try:
        import ctypes
        import string

        k32 = ctypes.windll.kernel32
        old_mode = k32.SetErrorMode(1)  # SEM_FAILCRITICALERRORS
        try:
            mask = k32.GetLogicalDrives()
            rows = []
            for i, ch in enumerate(string.ascii_uppercase):
                if not mask & (1 << i):
                    continue
                root = f"{ch}:\\"
                if k32.GetDriveTypeW(root) != drive_type:
                    continue
                label = ctypes.create_unicode_buffer(261)
                fs = ctypes.create_unicode_buffer(261)
                ok = k32.GetVolumeInformationW(root, label, 261, None, None, None, fs, 261)
                total = ctypes.c_ulonglong(0)
                has_size = k32.GetDiskFreeSpaceExW(root, None, ctypes.byref(total), None)
                rows.append(
                    {
                        "DeviceID": f"{ch}:",
                        "VolumeName": label.value if ok else "",
                        "Size": str(total.value) if (has_size and total.value) else "",
                        "FileSystem": fs.value if ok else "",
                    }
                )
            return rows
        finally:
            k32.SetErrorMode(old_mode)
    except Exception:
        return []


def _query_logical_disks(drive_type: int = 2) -> list:
    """
    Interroge WMI pour lister les lecteurs logiques d'un DriveType donne
    (2 = amovible, valeur utilisee par les 2 fonctions appelantes).

    v38 (master), safe-modify : remplace l'ancien appel direct a "wmic
    logicaldisk" (bug utilisateur -- carte SD visible dans l'Explorateur
    Windows mais jamais detectee par le tool, "cadre de selection vide,
    aucun lecteur dedans"). Root cause confirmee en reproduisant en direct :
    wmic.exe est retire par defaut sur les builds recentes de Windows 11,
    donc subprocess.check_output(["wmic", ...]) levait FileNotFoundError --
    avalee par l'ancien "except Exception: pass", ce qui rendait la liste
    vide silencieusement quel que soit l'etat reel des lecteurs.
    Get-CimInstance interroge le meme sous-systeme WMI mais via PowerShell
    (present nativement sur toutes les versions de Windows supportees), pas
    le CLI wmic.exe deprecie/retire. Porte a l'identique dans
    dev-core-reassignment en v40 (2026-08-23, voir entete de fichier).

    Repli sur l'ancien "wmic" en dernier recours (machine ou PowerShell
    serait absent/bloque -- cas tres rare/inhabituel) : best effort, non
    garanti.

    Retourne une liste de dict avec cles DeviceID/VolumeName/Size/
    FileSystem (chaines ; Size peut etre vide si le lecteur n'a pas de
    media insere, ex: lecteur de carte SD vide).
    """
    import csv
    import io
    import subprocess

    # v56 : sortie PowerShell forcee en UTF-8 et decodee en UTF-8 (errors="replace").
    # Avant : text=True => decodage cp1252 alors que PowerShell ecrit dans la
    # page OEM (cp850/cp437 sur un Windows FR/EN standard) quand stdout est un
    # pipe ; un libelle de volume contenant p.ex. "u" trema / "E" accent aigu
    # (octets 0x81/0x90 en cp850, indefinis en cp1252) levait UnicodeDecodeError,
    # avale par l'except => liste vide SILENCIEUSE. Timeout 15 -> 30 s (demarrage
    # PowerShell lent sous antivirus).
    ps_cmd = (
        "[Console]::OutputEncoding=[System.Text.Encoding]::UTF8; "
        f'Get-CimInstance -ClassName Win32_LogicalDisk -Filter "DriveType={drive_type}" '
        "| Select-Object DeviceID,VolumeName,Size,FileSystem "
        "| ConvertTo-Csv -NoTypeInformation"
    )
    try:
        out = subprocess.check_output(
            ["powershell", "-NoProfile", "-NonInteractive", "-Command", ps_cmd],
            stderr=subprocess.DEVNULL,
            timeout=30,
            creationflags=(subprocess.CREATE_NO_WINDOW if sys.platform == "win32" else 0),
        ).decode("utf-8", errors="replace").lstrip("﻿")
        rows = [row for row in csv.DictReader(io.StringIO(out)) if row.get("DeviceID")]
        if rows:
            return rows
    except Exception:
        pass

    # v56 : repli Win32 natif (ctypes, sans PowerShell ni WMI) -- couvre
    # PowerShell bloque/lent/en erreur ET WMI defaillant, et remplace le repli
    # wmic (absent des Windows 11 recents). Liste vide seulement si aucun
    # lecteur de ce type n'existe reellement.
    rows = _query_logical_disks_win32(drive_type)
    if rows:
        return rows

    # Repli wmic (best effort, machines ou powershell serait indisponible).
    try:
        out = subprocess.check_output(
            [
                "wmic",
                "logicaldisk",
                "where",
                f"drivetype={drive_type}",
                "get",
                "DeviceID,FileSystem,VolumeName,Size",
                "/format:csv",
            ],
            text=True,
            stderr=subprocess.DEVNULL,
            timeout=15,
            creationflags=(subprocess.CREATE_NO_WINDOW if sys.platform == "win32" else 0),
        )
        rows = []
        for line in out.splitlines():
            line = line.strip()
            if not line or line.startswith("Node"):
                continue
            parts = line.split(",")
            if len(parts) < 5:
                continue
            # Colonnes /format:csv triees par ordre ALPHABETIQUE du nom de
            # propriete, pas par l'ordre donne a "get" -- verifie
            # empiriquement : "DeviceID,FileSystem,VolumeName,Size" -> ordre
            # reel "Node,DeviceID,FileSystem,Size,VolumeName".
            device, fs, size_str, label = parts[1], parts[2], parts[3], parts[4]
            rows.append(
                {
                    "DeviceID": device.strip(),
                    "FileSystem": fs.strip(),
                    "Size": size_str.strip(),
                    "VolumeName": label.strip(),
                }
            )
        return rows
    except Exception:
        return []


def _list_removable_drives(any_target: bool = False):
    """
    Liste les lecteurs amovibles sur Windows.
    Retourne une liste de tuples (lettre, label, taille_lisible).
    Ne propose que les cartes de la cible globale (ESP32 : tout sauf RBPIDMD ; Pi : RBPIDMD) sauf any_target=True.
    """
    drives = []
    for d in _query_logical_disks(drive_type=2):
        letter = (d.get("DeviceID") or "").strip()
        if not letter:
            continue
        label = (d.get("VolumeName") or "").strip() or "NO LABEL"
        if not any_target and (label.upper() == PI_MEDIA_LABEL) != (_SD_TARGET == "pi"):
            continue
        drives.append((letter, label, _format_size_gb(d.get("Size"))))
    return drives


PI_MEDIA_LABEL = "RBPIDMD"   # etiquette de la partition media d'une carte de Raspberry Pi (la SD de l'ESP32 : RECALBOXDMD)
_SD_TARGET = "esp"          # cible globale des modes qui ecrivent sur une carte : "esp" (SD du DMD ESP32) ou "pi" (partition media du Pi)


def set_sd_target(v: str) -> None:
    global _SD_TARGET
    _SD_TARGET = "pi" if v == "pi" else "esp"


def get_sd_target() -> str:
    return _SD_TARGET


def target_media_label() -> str:
    """Etiquette de la carte de la cible : RBPIDMD (partition media du Pi) ou RECALBOXDMD (SD de l'ESP32)."""
    return PI_MEDIA_LABEL if _SD_TARGET == "pi" else "RECALBOXDMD"


def _list_removable_drives_ex(any_target: bool = False):
    """
    Fonction soeur de _list_removable_drives() (celle-ci NON modifiee : 4
    sites d'appel existants font un unpacking strict a 3 valeurs) --
    rajoute le systeme de fichiers. Retourne une liste de tuples (lettre,
    label, taille_lisible, filesystem).
    """
    drives = []
    for d in _query_logical_disks(drive_type=2):
        letter = (d.get("DeviceID") or "").strip()
        if not letter:
            continue
        label = (d.get("VolumeName") or "").strip() or "NO LABEL"
        fs = (d.get("FileSystem") or "").strip() or "?"
        is_pi = label.upper() == PI_MEDIA_LABEL
        if not any_target and is_pi != (_SD_TARGET == "pi"):
            continue   # la cible globale est l'autre type de carte : on ne la propose pas (ni ne l'ecrit par erreur)
        drives.append((letter, label, _format_size_gb(d.get("Size")), fs))
    return drives


def check_drive_fat32_and_min_size(letter: str, min_gb: float = 8.0) -> tuple[bool, str]:
    """
    Verifie qu'un lecteur amovible est formate en FAT32 et fait au moins
    min_gb. Utilise shutil.disk_usage() (octets exacts) plutot que de
    re-parser la chaine deja arrondie "X.X GB" de _list_removable_drives_ex().
    Retourne (True, "ok") si valide, sinon (False, raison) :
    "drive_not_found" (lettre absente de la liste des lecteurs amovibles),
    "filesystem=<fs>" (pas FAT32), "size_gb=<n>" (sous le seuil).
    """
    norm = letter.strip().rstrip("\\")
    if not norm.endswith(":"):
        norm += ":"

    drives = _list_removable_drives_ex(any_target=True)
    found = None
    for d_letter, _label, _size_s, fs in drives:
        if d_letter.rstrip("\\").upper() == norm.upper():
            found = fs
            break
    if found is None:
        return False, "drive_not_found"
    if found.upper() not in (("FAT32", "EXFAT") if _SD_TARGET == "pi" else ("FAT32",)):   # une carte de Pi peut etre en exFAT
        return False, f"filesystem={found}"

    try:
        total, _used, _free = shutil.disk_usage(f"{norm}\\")
    except OSError:
        return False, "drive_not_found"
    total_gb = total / (1024**3)
    if total_gb < min_gb:
        return False, f"size_gb={total_gb:.1f}"
    return True, "ok"


def _copy_one_file(src_file: Path, dst_file: Path, overwrite: bool) -> tuple[str, str]:
    """
    Copie atomique d'un seul fichier : ecrit dans un fichier temporaire
    "<nom>.part" a cote de la destination, puis os.replace() vers le nom
    final seulement une fois la copie terminee. Un crash ou une carte SD
    debranchee en cours d'ecriture laisse au pire un ".part" orphelin
    (jamais pris pour "deja copie" au prochain lancement), jamais un
    fichier final corrompu.

    Retourne (status, detail) avec status in {"copied", "skipped", "failed"}.
    """
    tmp_file = dst_file.with_name(dst_file.name + ".part")
    try:
        if dst_file.exists() and not overwrite:
            try:
                if dst_file.stat().st_size == src_file.stat().st_size:
                    return "skipped", ""
            except OSError:
                pass
            # Taille differente (ou stat impossible) : fichier incomplet
            # d'une copie precedente -> on le recopie.
        try:
            if tmp_file.exists():
                tmp_file.unlink()
        except OSError:
            pass
        shutil.copy2(src_file, tmp_file)
        os.replace(tmp_file, dst_file)
        return "copied", ""
    except PermissionError:
        return (
            "failed",
            "PERMISSION REFUSEE (carte microSD protegee en ecriture ou lecteur verrouille ?)",
        )
    except OSError as e:
        return "failed", str(e)
    except Exception as e:
        return "failed", str(e)
    finally:
        # Nettoyage best-effort d'un .part residuel (echec de cette
        # tentative, ou orphelin d'un crash precedent sur ce fichier).
        try:
            if tmp_file.exists():
                tmp_file.unlink()
        except Exception:
            pass


def _write_copy_manifest(manifest_path: Optional[Path], data: dict) -> None:
    if manifest_path is None:
        return
    try:
        payload = dict(data)
        payload["timestamp"] = time.strftime("%Y-%m-%d %H:%M:%S")
        manifest_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    except Exception:
        pass


def read_copy_manifest(manifest_path: Path) -> Optional[dict]:
    """Lit le manifest de copie SD s'il existe, sinon None."""
    try:
        if not manifest_path.exists():
            return None
        return json.loads(manifest_path.read_text(encoding="utf-8"))
    except Exception:
        return None


# Dossiers top-level de src a ne JAMAIS copier vers la carte SD du DMD --
# "recalbox_userscripts" (mise en scene locale des scripts Recalbox, Mode
# 1) est destine a une copie MANUELLE vers le partage reseau
# \\<host>\share\userscripts de la Recalbox, pas vers la SD.
#   "_snapshot" (liste des jeux du dernier Mode 1, custom_logos.py) est FUSIONNE
#   dans custom/games.json de la SD apres la copie, jamais copie tel quel : un
#   Mode 1 sur quelques systemes ecraserait la liste des autres.
_SD_COPY_EXCLUDED_DIRS = ("recalbox_userscripts", "_snapshot", "_pi_shadow")   # _pi_shadow : image legere d'un Pi en Wi-Fi (Mode 12), jamais copiee sur une carte


def _walk_for_sd_copy(src: Path):
    """os.walk(src) qui saute les dossiers top-level de _SD_COPY_EXCLUDED_DIRS."""
    for root, dirs, files in os.walk(str(src)):
        if Path(root) == src:
            dirs[:] = [d for d in dirs if d not in _SD_COPY_EXCLUDED_DIRS]
        yield root, dirs, files


def _copy_to_drive(
    src: Path,
    dst: str,
    overwrite: bool,
    progress_cb=None,
    manifest_path: Optional[Path] = None,
):
    """
    Copie fichier par fichier avec progression et logs.
    - 100k+ fichiers viable : print toutes les 50 lignes (évite de noyer le Text widget)
    - Erreurs claires : fichier → raison (ex: carte SD protégée, espace insuffisant)
    - Écriture atomique (voir _copy_one_file) + skip par comparaison de
      taille : une reprise après crash/débranchement ne saute jamais un
      fichier corrompu/partiel.
    - Arrêt immédiat si la destination devient inaccessible (carte SD
      débranchée en cours de copie), au lieu d'échouer fichier par fichier.
    - manifest_path : si fourni, un état JSON est écrit (et mis à jour
      périodiquement) pour permettre de détecter une copie interrompue au
      prochain lancement.
    - Retourne (copied, failed_files, interrupted) : interrupted=True si la
      destination est devenue inaccessible en cours de copie (à distinguer
      d'échecs fichier par fichier, qui remplissent failed_files).
    """
    dst_root_path = Path(dst)
    total_files = sum(len(files) for _, _, files in _walk_for_sd_copy(src))
    copied = 0
    skipped = 0
    failed: list[str] = []
    interrupted = False
    print(tr("copy_files_total")(total_files, dst))
    log_throttle = 0
    manifest_throttle = 0
    # Throttle par TEMPS (pas par comptage : la taille/nombre de fichiers
    # varie trop) pour eviter d'inonder la file d'evenements Tk (root.after)
    # avec des milliers de petits fichiers .raw565 -> barre de progression
    # qui "tremblote". Le dernier appel (apres la boucle, plus bas) reste
    # toujours envoye sans throttle -> garantit 100% + libelle final.
    last_progress_cb_time = 0.0
    PROGRESS_CB_MIN_INTERVAL = 0.1

    def _manifest(status: str) -> None:
        _write_copy_manifest(
            manifest_path,
            {
                "source": str(src),
                "destination": str(dst),
                "total_files": total_files,
                "copied": copied,
                "skipped": skipped,
                "failed": failed,
                "status": status,
            },
        )

    _manifest("in_progress")

    for root, dirs, files in _walk_for_sd_copy(src):
        if not dst_root_path.exists():
            print(tr("copy_sd_unreachable")(copied, total_files))
            interrupted = True
            break

        rel = Path(root).relative_to(src)
        dst_root = dst_root_path / rel
        dst_root.mkdir(parents=True, exist_ok=True)
        for fname in files:
            if fname.endswith(".part"):
                continue

            # Verifie a chaque fichier (pas seulement a chaque dossier) :
            # plusieurs milliers de fichiers peuvent partager un seul
            # dossier (ex: systems/<sys>/<Lettre>/), donc une carte SD
            # debranchee en cours de route doit interrompre immediatement,
            # pas apres avoir echoue sur tout le reste du dossier.
            if not dst_root_path.exists():
                print(
                    f"   ❌ CARTE SD INACCESSIBLE — copie arrêtée à {copied}/{total_files} fichiers"
                )
                interrupted = True
                break

            PAUSE.wait_if_paused()
            if PAUSE.should_stop():      # bouton Stop : la copie s'arrete au fichier suivant (aucun fichier partiel : ecriture atomique)
                print(f"   ⏹️ Arrêt demandé — copie interrompue à {copied}/{total_files} fichiers")
                interrupted = True
                break

            src_file = Path(root) / fname
            dst_file = dst_root / fname

            status, detail = _copy_one_file(src_file, dst_file, overwrite)
            log_throttle += 1
            if status == "failed":
                print(tr("copy_file_error")(rel / fname, detail))
                failed.append(str(rel / fname))
            else:
                copied += 1
                if status == "skipped":
                    skipped += 1
                if log_throttle % 50 == 0:
                    tag = tr("copy_tag_skipped") if status == "skipped" else tr("copy_tag_ok")
                    print(tr("copy_progress_line")('⏭️ ' if status == 'skipped' else '✅', copied, total_files, rel / fname, tag))

            if progress_cb:
                now = time.monotonic()
                if now - last_progress_cb_time >= PROGRESS_CB_MIN_INTERVAL:
                    last_progress_cb_time = now
                    progress_cb("copy_sd", copied, total_files, str(rel / fname))

            manifest_throttle += 1
            if manifest_throttle >= 25:
                manifest_throttle = 0
                _manifest("in_progress")

        if interrupted:
            break

    final_status = "interrupted" if interrupted else "completed"
    _manifest(final_status)

    if interrupted:
        print(tr("copy_interrupted")(copied, total_files))
    elif failed:
        print(tr("copy_done_with_failed")(copied, total_files, len(failed)))
    else:
        print(tr("copy_done_all")(copied, total_files))
    if not interrupted:
        refresh_theme_colors(dst)      # aussi les themes deja presents sur la carte, que le dossier copie n'a pas
    if progress_cb:
        progress_cb(
            "copy_sd",
            copied,
            total_files,
            tr("copy_status_interrupted") if interrupted else tr("copy_status_done"),
        )
    return copied, failed, interrupted


def _copy_specific_files(
    src: Path,
    dst: str,
    rel_paths: list[str],
    overwrite: bool = True,
    progress_cb=None,
) -> tuple[int, list[str]]:
    """
    Copie uniquement les fichiers indiqués (chemins relatifs à src) vers
    dst. Utilisé pour réessayer seulement les fichiers en échec d'une
    copie précédente, sans reparcourir toute l'arborescence.
    """
    dst_root_path = Path(dst)
    total = len(rel_paths)
    copied = 0
    failed: list[str] = []
    print(tr("retry_total")(total, dst))
    for i, relp in enumerate(rel_paths, 1):
        if not dst_root_path.exists():
            print(tr("retry_sd_unreachable"))
            failed.extend(rel_paths[i - 1 :])
            break

        PAUSE.wait_if_paused()
        if PAUSE.should_stop():
            print("   ⏹️ Arrêt demandé — nouvelle tentative interrompue")
            failed.extend(rel_paths[i - 1:])
            break
        src_file = src / relp
        dst_file = dst_root_path / relp
        dst_file.parent.mkdir(parents=True, exist_ok=True)

        status, detail = _copy_one_file(src_file, dst_file, overwrite)
        if status == "failed":
            print(tr("copy_file_error")(relp, detail))
            failed.append(relp)
        else:
            copied += 1
            print(tr("retry_file_ok")(i, total, relp))
        if progress_cb:
            progress_cb("copy_sd_retry", i, total, relp)

    if failed:
        print(tr("retry_done_with_failed")(copied, total, len(failed)))
    else:
        print(tr("retry_done_all")(copied, total))
    return copied, failed


def _robocopy(src: Path, dst: str, overwrite: bool = True, progress_cb=None) -> None:
    """
    Lance robocopy avec /MT:32 pour une copie rapide.
    overwrite=True  → /IS /IT (écrase les fichiers identiques aussi)
    overwrite=False → /XC /XN /XO (ignore fichiers plus récents/identiques/anciens)
    Autorise la récupération d'erreur (/R:3 /W:5).
    Liste les fichiers copiés dans les logs.
    """
    import subprocess

    src_str = str(src)
    # On retire /NFL et /NP pour voir les fichiers dans la sortie.
    # "recalbox_userscripts" (mise en scene locale des scripts Recalbox,
    # Mode 1) est exclu : destine a etre copie a la main vers le partage
    # reseau \\<host>\share\userscripts de la Recalbox, pas vers la carte
    # SD du DMD.
    flags = [
        "/E", "/MT:32", "/NJH", "/R:3", "/W:5",
        "/XD", "logs", "log", "recalbox_userscripts", "_snapshot",
    ]
    if overwrite:
        flags += ["/IS", "/IT"]
    else:
        flags += ["/XC", "/XN", "/XO"]

    cmd = ["robocopy", src_str, dst] + flags
    print(tr("flash_copy_start")(src_str, dst))

    # Compter les fichiers source
    total_files = sum(len(files) for _, _, files in os.walk(src_str))
    print(tr("copy_files_from")(total_files, src_str))
    copied = 0

    proc = subprocess.Popen(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        encoding="utf-8",
        errors="replace",
        creationflags=(subprocess.CREATE_NO_WINDOW if sys.platform == "win32" else 0),
    )

    for line in proc.stdout:
        line = line.rstrip()
        if not line:
            continue
        # Robocopy liste les fichiers sous forme "nouveau fichier  →  chemin"
        if "→" in line or "\t" in line:
            copied += 1
            # Afficher le fichier proprement sans interférence de spinner
            print(tr("copy_file_progress")(copied, total_files, line.strip()))
            if progress_cb:
                progress_cb("copy_sd", copied, total_files, line.strip()[:55])

    proc.wait()
    if proc.returncode is None:
        proc.returncode = 0

    if proc.returncode < 4:
        print(tr("copy_done_all")(copied, total_files))
        if progress_cb:
            progress_cb("copy_sd", copied, total_files, tr("copy_status_done"))
    else:
        msg = tr("flash_copy_err")(proc.returncode, copied, total_files)
        print(f"   {msg}")
        if progress_cb:
            progress_cb("copy_sd", copied, total_files, f"⚠️ code {proc.returncode}")
        raise RuntimeError(msg)


def _flash_files(files: list, sd_dir: Path):
    """Copie une liste de fichiers précis sur une carte SD (Windows uniquement)."""
    import subprocess

    if sys.platform != "win32":
        print(tr("flash_no_win"))
        return

    if not files:
        print(tr("flash_no_sdcard"))
        return

    while True:
        print(tr("flash_drives_title"))
        drives = _list_removable_drives()

        if not drives:
            print(tr("flash_no_drives"))
            input(tr("press_enter"))
            return

        for i, (letter, label, size) in enumerate(drives, 1):
            print(f"  {i}  →  {letter}\\  [{label}]  {size}")
        print(f"  0  →  {tr('back')}")
        print()

        raw = input(tr("flash_drive_choice")).strip()
        if raw == "0":
            print(tr("back_main"))
            return
        if not raw.isdigit() or not (1 <= int(raw) <= len(drives)):
            print(tr("flash_drive_warn"))
            continue

        letter, label, size = drives[int(raw) - 1]
        dst_drive = Path(f"{letter}\\")
        print(tr("flash_drive_sel")(f"{letter}\\  [{label}]", size))
        print()

        for src in files:
            dst = dst_drive / src.name
            print(f"📋 {src.name}  →  {dst}")
            try:
                import shutil as _shutil

                _shutil.copy2(src, dst)
                print(f"   ✅ OK")
            except Exception as e:
                print(f"   ❌ {e}")
        print()
        print(tr("flash_copy_ok"))
        return


def mode_flash_sd(sd_dir: Path):
    """Mode 6 : Copie rapide du contenu sd_card/ sur une carte SD via robocopy."""
    title(tr("flash_title"))

    # ── Vérification Windows ──────────────────────────────────────────────────
    if sys.platform != "win32":
        print(tr("flash_no_win"))
        return

    # ── Vérification sd_card/ non vide ───────────────────────────────────────
    if not sd_dir.exists() or not any(sd_dir.iterdir()):
        print(tr("flash_no_sdcard"))
        return

    while True:
        # ── Liste des lecteurs amovibles ──────────────────────────────────────
        print(tr("flash_drives_title"))
        drives = _list_removable_drives()

        if not drives:
            print(tr("flash_no_drives"))
            input(tr("press_enter"))
            return

        for i, (letter, label, size) in enumerate(drives, 1):
            print(f"  {i}  →  {letter}\\  [{label}]  {size}")
        print(f"  0  →  {tr('back')}")
        print()

        raw = input(tr("flash_drive_choice")).strip()
        if raw == "0":
            print(tr("back_main"))
            return
        if not raw.isdigit() or not (1 <= int(raw) <= len(drives)):
            print(tr("flash_drive_warn"))
            continue

        letter, label, size = drives[int(raw) - 1]
        dst_drive = f"{letter}\\"
        print(tr("flash_drive_sel")(f"{letter}\\  [{label}]", size))

        # ── Choix du mode de copie ────────────────────────────────────────────
        print(tr("flash_mode_title"))
        print(f"  1  →  {tr('flash_mode_opt2')}")
        print(f"  2  →  {tr('flash_mode_opt3')}")
        print(f"  0  →  {tr('back')}")
        print()

        while True:
            raw2 = input(tr("flash_mode_choice")).strip()
            if raw2 == "0":
                break
            if raw2 in ("1", "2"):
                break
            print(tr("flash_mode_warn"))

        if raw2 == "0":
            continue  # retour au choix du lecteur

        # ── Copie robocopy ────────────────────────────────────────────────────
        overwrite = raw2 == "1"
        _robocopy(sd_dir, dst_drive, overwrite)
        try:   # rejoue les logos personnalises (custom_logos.py) que cette copie a pu ecraser
            import custom_logos
            custom_logos.apply_on_drive(dst_drive)
        except Exception as e:   # noqa: BLE001
            print(f"⚠ Logos personnalises : reapplication impossible ({e})")

        sep()
        print(tr("done"))
        return


# ─────────────────────────────────────────────────────────────────────────────
#  SÉLECTION DE LANGUE
# ─────────────────────────────────────────────────────────────────────────────


def select_language():
    global T, CURRENT_LANG
    print()
    print("╔══════════════════════════════════════════════════════════════════╗")
    print("║          RetroBoxLED Toolkit for Recalbox                        ║")
    print("╚══════════════════════════════════════════════════════════════════╝")
    print()
    print("  Choisissez votre langue / Choose your language / Elija su idioma")
    print()
    print("  1  →  English")
    print("  2  →  Français")
    print("  3  →  Español")
    print()
    while True:
        raw = input("  > ").strip()
        if raw == "1":
            T = TRANSLATIONS["en"]
            CURRENT_LANG = "en"
            return
        if raw == "2":
            T = TRANSLATIONS["fr"]
            CURRENT_LANG = "fr"
            return
        if raw == "3":
            T = TRANSLATIONS["es"]
            CURRENT_LANG = "es"
            return
        print("  ⚠️  1 / 2 / 3\n")


# ─────────────────────────────────────────────────────────────────────────────
#  POINT D'ENTRÉE
# ─────────────────────────────────────────────────────────────────────────────


def show_main_menu():
    """Affiche le menu principal (onglet Main) et retourne le choix."""
    print()
    sep()
    print(f"  {tr('main_title')}  —  {tr('advanced_back')}")
    sep()
    print()
    print(f"  {tr('main_prompt')}")
    print()
    print(f"  1  →  {tr('main_opt1')}")
    print(f"  2  →  {tr('main_opt_advanced')}")
    print(f"  0  →  {tr('main_opt_quit')}")
    print()
    while True:
        choix = input(tr("main_choice")).strip()
        if choix in ("0", "1", "2"):
            break
        print(tr("main_warn"))
    print()
    return choix


def show_advanced_menu():
    """Affiche le menu avancé (onglet Avancé) et retourne le choix."""
    print()
    sep()
    print(f"  {tr('advanced_title')}")
    sep()
    print()
    print(f"  {tr('advanced_prompt')}")
    print()
    print(f"  2  →  {tr('main_opt2_desc')}")
    print(f"  3  →  {tr('main_opt2')}")
    print(f"  4  →  {tr('main_opt3')}")
    print(f"  5  →  {tr('main_opt4')}")
    print(f"  6  →  {tr('main_opt5')}")
    print(f"  7  →  {tr('main_opt6')}")
    print(f"  8  →  {tr('main_opt7')}")
    print(f"  9  →  {tr('mode9_short_title')}")
    print(f"  0  →  {tr('advanced_back')}")
    print()
    while True:
        choix = input(tr("main_choice")).strip()
        if choix in ("0", "2", "3", "4", "5", "6", "7", "8", "9"):
            break
        print(tr("main_warn"))
    print()
    return choix


def show_after_menu(choix, generated_files):
    """Menu de fin après exécution d'un mode."""
    print()
    sep("─")
    print(f"  {tr('after_menu')}")
    print()
    print(f"  1  →  {tr('after_opt1')}")
    if choix in ("6", "7"):
        if generated_files:
            print(f"  2  →  {tr('after_opt_files')}")
    else:
        print(f"  2  →  {tr('after_opt6')}")
    print(f"  0  →  {tr('press_enter').replace('...', '')}")
    print()

    valid = ["0", "1"]
    if choix not in ("6", "7") or generated_files:
        valid.append("2")

    while True:
        raw = input("  > ").strip()
        if raw in valid:
            break
        print(tr("main_warn"))
    return raw


def run_mode(choix, sd_dir):
    """Exécute le mode choisi et retourne les fichiers générés."""
    generated_files = []
    if choix == "1":
        mode_full(sd_dir)
    elif choix == "2":
        mode_extract_download_defaults_only(sd_dir)
    elif choix == "3":
        mode_extract_only(sd_dir)
    elif choix == "4":
        mode_convert_only(sd_dir)
    elif choix == "5":
        mode_convert_128_only(sd_dir)
    elif choix == "6":
        generated_files = mode_cache_only(sd_dir) or []
    elif choix == "7":
        generated_files = mode_systems_cache(sd_dir) or []
    elif choix == "8":
        mode_flash_sd(sd_dir)
    elif choix == "9":
        mode_install_recalbox_scripts_console()
    return generated_files


def main():
    select_language()
    ensure_dependencies()

    script_dir = Path(__file__).parent
    sd_dir = get_sd_card_dir(script_dir)

    # Choix initial : menu principal (onglet Main)
    choix = show_main_menu()

    while True:
        if choix == "0":
            break

        # Si choix == 2 en menu principal → basculer vers le menu avancé
        if choix == "2":
            choix = show_advanced_menu()
            if choix == "0":
                # Retour au menu principal
                choix = show_main_menu()
            continue

        generated_files = run_mode(choix, sd_dir)

        # ── Menu de fin ───────────────────────────────────────────────────────
        raw = show_after_menu(choix, generated_files)

        if raw == "0":
            break
        elif raw == "1":
            # Retour au menu principal
            choix = show_main_menu()
        elif raw == "2":
            if choix in ("5", "6") and generated_files:
                _flash_files(generated_files, sd_dir)
                # Menu de fin après copie ciblée
                print()
                sep("─")
                print(f"  {tr('after_menu')}")
                print()
                print(f"  1  →  {tr('after_opt1')}")
                print(f"  0  →  {tr('press_enter').replace('...', '')}")
                print()
                while True:
                    raw2 = input("  > ").strip()
                    if raw2 in ("0", "1"):
                        break
                    print(tr("main_warn"))
                if raw2 == "0":
                    break
                elif raw2 == "1":
                    choix = show_main_menu()
            else:
                choix = show_advanced_menu()


# v123 -- LOGOS RETROUVES PAR LEUR NOM. Une Recalbox plus ancienne (9.x) qui reecrit un gamelist.xml partage SUPPRIME les balises <logo> (champ qu'elle ne
# connait pas) sans toucher aux fichiers de media/wheels. Le scraper de Recalbox nomme ces fichiers « <nom du jeu> <empreinte 32 hex>.png » : le nom du
# jeu (balise <name>, normalisee : minuscules, lettres et chiffres seulement) permet de les retrouver. Mesure du 2026-12-04 sur 48 208 jeux reels (gamelists
# sains + vrai dossier media/wheels) : un seul candidat et c'est le bon = 74,4 % ; plusieurs candidats = 8,7 % (ignores) ; aucun = 16,6 % ; un seul candidat
# mais FAUX = 0,3 % (homonyme d'une autre annee). Seul un candidat UNIQUE est retenu.
_WHEEL_HASH_RE = re.compile(r"^(.*) ([0-9a-fA-F]{32})$")
_WHEEL_EXTS = (".png", ".jpg", ".jpeg", ".gif")


def _wheel_name_key(s: str) -> str:
    import unicodedata
    return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFKD", s or "").lower())


def wheel_name_index(sys_dir) -> dict:
    """{nom normalise: [Path, ...]} des fichiers « <nom> <empreinte>.<ext> » de <sys_dir>/media/wheels ; {} si absent ou illisible (ne leve jamais)."""
    idx: dict = {}
    try:
        for f in (Path(sys_dir) / "media" / "wheels").iterdir():
            if f.suffix.lower() not in _WHEEL_EXTS:
                continue
            m = _WHEEL_HASH_RE.match(f.stem)
            if m:
                idx.setdefault(_wheel_name_key(m.group(1)), []).append(f)
    except Exception:   # noqa: BLE001
        pass
    return idx


def find_wheel_by_name(game, index: dict) -> Optional[Path]:
    """Fichier de media/wheels d'un jeu (element <game>) retrouve par son <name> : seulement s'il y a UN candidat, sinon None."""
    try:
        key = _wheel_name_key((game.findtext("name") or "").strip())
        cands = index.get(key) if key else None
        return cands[0] if cands and len(cands) == 1 else None
    except Exception:   # noqa: BLE001
        return None


def media_looks_like_logo(path) -> Optional[bool]:
    """True si l'image est au moins 1,6 fois plus large que haute (logo / marquee), False sinon, None si illisible.
    Mesure du 2026-12-04 sur un echantillon reel : media/wheels = proportion mediane 2,4 (jamais sous 2,0) ; media/images (« mix » du scraper) = 1,0."""
    try:
        from PIL import Image
        with Image.open(path) as im:
            w, h = im.size
        return h > 0 and w / h >= 1.6
    except Exception:   # noqa: BLE001
        return None


RECALBOX_PROFILES = {
    "11.x-10.x": {
        "tag": "logo",
        "img_subdir": "media/wheels",
        "extensions": [".png"],
        "description": "Recalbox 11.x-10.x -- logo dans media/wheels/",
    },
    "9.x": {
        # La marquee doit etre scrapee dans le champ "Selectionnez le type
        # de vignette" (pas "Selectionnez le type d'image", qui sert
        # generalement a un autre visuel) : voir aide "Comment scraper ?"
        # dans le GUI Mode 1.
        "tag": "thumbnail",
        "img_subdir": "media/thumbnails",
        "extensions": [".png", ".gif"],
        "description": "Recalbox 9.x -- marquee dans media/thumbnails/ (champ vignette du scraper)",
    },
    "legacy": {
        "tag": "image",
        "img_subdir": "media/images",
        "extensions": [".png", ".gif"],
        "description": "Legacy -- marquee dans media/images/ (champ image du scraper)",
    },
}


def scan_profile_coverage(roms_root, selected_systems=None, per_system: int = 150, budget_s: float = 10.0) -> dict:
    """Pour chaque profil Recalbox (RECALBOX_PROFILES), combien de jeux EXAMINES ont leur logo : balise du profil renseignee dans le gamelist.xml ET fichier present.
    Echantillon regulier de `per_system` jeux par systeme (jeux caches et non-jeux exclus), duree plafonnee a `budget_s` secondes (dossier ROMs reseau).
    -> {"games": n examines, "systems": k lus, "profiles": {nom: jeux avec logo}} ; ne leve jamais.
    v123 : + "wheels_by_name" = jeux SANS logo valide pour 11.x-10.x mais dont le fichier de media/wheels est retrouve par leur nom (gamelist reecrit par
    une Recalbox plus ancienne) ; + "legacy_sampled" / "legacy_logo_like" = images de la balise <image> examinees / qui ont la forme d'un logo
    (au moins 1,6 fois plus larges que hautes ; le « mix » du scraper est carre). Les comptes de "profiles" restent BRUTS."""
    out = {"games": 0, "systems": 0, "profiles": {name: 0 for name in RECALBOX_PROFILES},
           "wheels_by_name": 0, "legacy_sampled": 0, "legacy_logo_like": 0}
    legacy_files: list = []
    t0 = time.monotonic()
    try:
        systems = list(selected_systems) if selected_systems is not None else [
            d for d in Path(roms_root).iterdir() if d.is_dir() and (d / "gamelist.xml").exists()]
    except Exception:   # noqa: BLE001
        return out
    try:
        import text_card as _tc
    except Exception:   # noqa: BLE001
        _tc = None
    for sd in systems:
        if time.monotonic() - t0 > budget_s:
            break
        try:
            games = parse_gamelist(Path(sd) / "gamelist.xml")
        except Exception:   # noqa: BLE001
            continue
        keep = []
        for g in games:
            pe = g.find("path")
            if pe is None or not (pe.text or "").strip():
                continue
            hidden = (g.findtext("hidden") or "").strip().lower() == "true"
            if hidden:
                continue
            try:
                if _tc is not None and _tc.is_non_game((g.findtext("name") or "").strip(), Path((pe.text or "").strip()).stem, hidden):
                    continue
            except Exception:   # noqa: BLE001
                pass
            keep.append(g)
        if not keep:
            continue
        out["systems"] += 1
        step = max(1, len(keep) // max(1, per_system))
        widx = None
        legacy_here = 0
        for g in keep[::step][:per_system]:
            out["games"] += 1
            for name, prof in RECALBOX_PROFILES.items():
                el = g.find(prof["tag"])
                found = None
                if el is not None and (el.text or "").strip():
                    try:
                        p = resolve_image_path(Path(sd), unquote(el.text.strip()))
                        if p.exists():
                            found = p
                    except Exception:   # noqa: BLE001
                        pass
                if found is not None:
                    out["profiles"][name] += 1
                    if name == "legacy" and legacy_here < 2 and len(legacy_files) < 16:
                        legacy_files.append(found)
                        legacy_here += 1
                elif name == "11.x-10.x":
                    if widx is None:
                        widx = wheel_name_index(sd)
                    if widx and find_wheel_by_name(g, widx) is not None:
                        out["wheels_by_name"] += 1
    for f in legacy_files:
        if time.monotonic() - t0 > budget_s + 5:
            break
        r = media_looks_like_logo(f)
        if r is None:
            continue
        out["legacy_sampled"] += 1
        if r:
            out["legacy_logo_like"] += 1
    return out


def _detect_profile_systems(
    roms_root: Path, selected_systems: Optional[list[Path]] = None
) -> list[Path]:
    """Liste les dossiers systeme cibles (chacun avec son propre gamelist.xml)."""
    if selected_systems:
        return [s for s in selected_systems if (s / "gamelist.xml").exists()]
    systems: list[Path] = []
    for d in roms_root.iterdir():
        if d.is_dir() and (d / "gamelist.xml").exists():
            systems.append(d)
    systems.sort(key=lambda p: p.name.lower())
    return systems


def list_scrape_media_files(
    roms_root: Path,
    selected_systems: Optional[list[Path]] = None,
    profile_name: str = "11.x-10.x",
) -> dict:
    """
    Parcourt chaque systeme cible (roms_root contient un sous-dossier par
    systeme, chacun avec son propre gamelist.xml ET son propre dossier
    media) et liste les fichiers presents dans
    "<systeme>/<img_subdir du profil>/" (images, thumbnails ou
    media/wheels selon le profil Recalbox choisi).

    Retourne un apercu (sans rien supprimer) utilise pour la confirmation
    avant nettoyage :
      {
          "profile": profile_name,
          "img_subdir": "media/wheels",
          "by_system": {sys_name: [Path, ...], ...},
          "total": n,
      }
    """
    profile = RECALBOX_PROFILES.get(profile_name, RECALBOX_PROFILES["11.x-10.x"])
    img_subdir = profile["img_subdir"]
    extensions = profile["extensions"]

    systems = _detect_profile_systems(roms_root, selected_systems)

    by_system: dict[str, list[Path]] = {}
    total = 0
    for sys_dir in systems:
        img_dir = sys_dir / img_subdir
        if not img_dir.exists():
            continue
        files: list[Path] = []
        for ext in extensions:
            files.extend(img_dir.glob(f"*{ext}"))
        if files:
            by_system[sys_dir.name] = files
            total += len(files)

    return {
        "profile": profile_name,
        "img_subdir": img_subdir,
        "by_system": by_system,
        "total": total,
    }


def clean_scrape_media_folders(
    roms_root: Path,
    selected_systems: Optional[list[Path]] = None,
    profile_name: str = "11.x-10.x",
    progress_cb=None,
) -> dict:
    """
    Supprime, systeme par systeme, les fichiers image du dossier media
    correspondant au profil Recalbox choisi (ex: "media/wheels" pour
    "11.x-10.x"). Ne supprime QUE les fichiers listes par
    list_scrape_media_files() (extensions du profil) -- jamais
    gamelist.xml, les ROMs, ni les dossiers media des AUTRES profils.
    Le dossier lui-meme est conserve (seuls les fichiers a l'interieur
    sont retires), pour que le prochain scrape Recalbox reparte de zero
    dans ce dossier.

    A appeler uniquement apres confirmation explicite de l'utilisateur
    (operation destructive sur le partage ROMs reel).
    """
    preview = list_scrape_media_files(roms_root, selected_systems, profile_name)
    by_system = preview["by_system"]

    deleted = 0
    errors: list[str] = []
    by_system_deleted: dict[str, int] = {}

    total_systems = max(len(by_system), 1)
    for i, (sys_name, files) in enumerate(by_system.items(), 1):
        PAUSE.wait_if_paused()
        if PAUSE.should_stop():
            break

        sys_deleted = 0
        for f in files:
            try:
                f.unlink()
                sys_deleted += 1
                deleted += 1
            except OSError as e:
                errors.append(f"{sys_name}/{f.name} : {e}")

        by_system_deleted[sys_name] = sys_deleted
        if progress_cb is not None:
            progress_cb("clean_scrape_media", i, total_systems, sys_name)

    return {
        "profile": profile_name,
        "img_subdir": preview["img_subdir"],
        "deleted": deleted,
        "errors": errors,
        "by_system": by_system_deleted,
    }


def check_missing_images_gamelist(
    roms_root: Path,
    selected_systems: Optional[list[Path]] = None,
    profile_name: str = "11.x-10.x",
    progress_cb=None,
) -> dict:
    """
    Parcourt les gamelist.xml du dossier ROMs et verifie pour chaque jeu
    si le fichier image reference par la balise <logo>/<image>/<thumbnail>
    (selon le profil Recalbox) existe reellement sur le disque.

    Le gamelist.xml donne le chemin exact de l'image (resolu via
    resolve_image_path, relatif a sys_dir ou absolu) : c'est exactement ce
    que Recalbox charge, donc pas besoin de deviner/reconstruire un nom de
    fichier a partir du nom de la ROM.
    """
    profile = RECALBOX_PROFILES.get(profile_name, RECALBOX_PROFILES["11.x-10.x"])
    tag = profile["tag"]

    systems: list[Path] = []
    if selected_systems:
        systems = [s for s in selected_systems if (s / "gamelist.xml").exists()]
    else:
        for d in roms_root.iterdir():
            if d.is_dir() and (d / "gamelist.xml").exists():
                systems.append(d)
        systems.sort(key=lambda p: p.name.lower())

    if not systems:
        print(tr("m1_no_systems"))
        return {
            "profile": profile_name,
            "roms_root": roms_root,
            "total_games": 0,
            "total_missing": 0,
            "total_present": 0,
            "systems": {},
            "missing_flat": [],
        }

    print(tr("m1_systems_detected")(len(systems)))
    print(tr("m1_tag_xml")(tag))
    print(tr("m1_profile")(profile["description"]))
    print()

    # Pre-comptage du nombre total de jeux (pour la progression globale).
    global_total_games = 0
    for sys_dir in systems:
        try:
            global_total_games += len(parse_gamelist(sys_dir / "gamelist.xml"))
        except ET.ParseError:
            pass
    global_total_games = max(global_total_games, 1)
    global_done_games = 0

    result: dict = {}
    total_games = 0
    total_missing = 0
    total_present = 0
    missing_flat: list[tuple[str, str, Path]] = []

    for sys_dir in systems:
        sys_name = sys_dir.name
        print(tr("m1_analyzing")(sys_name))

        try:
            games = parse_gamelist(sys_dir / "gamelist.xml")
        except ET.ParseError as e:
            print(tr("m1_xml_error")(e))
            continue

        sys_games = 0
        sys_missing = 0
        sys_present = 0
        sys_missing_list: list[tuple[str, Path]] = []

        for game in games:
            PAUSE.wait_if_paused()
            if PAUSE.should_stop():
                break

            global_done_games += 1
            if progress_cb is not None:
                progress_cb(
                    "mode8_check", global_done_games, global_total_games, sys_name
                )

            path_elem = game.find("path")
            if path_elem is None:
                continue
            raw_path = unquote(path_elem.text or "").strip()
            if not raw_path:
                continue

            game_name = Path(raw_path).stem

            img_elem = game.find(tag)
            if img_elem is None or not (img_elem.text or "").strip():
                continue

            image_raw = unquote(img_elem.text.strip())
            expected = resolve_image_path(sys_dir, image_raw)

            if expected.exists():
                sys_present += 1
            else:
                sys_missing += 1
                sys_missing_list.append((game_name, expected))
                missing_flat.append((sys_name, game_name, expected))

            sys_games += 1

        total_games += sys_games
        total_missing += sys_missing
        total_present += sys_present

        result[sys_name] = {
            "games": sys_games,
            "missing": sys_missing,
            "present": sys_present,
            "missing_list": sys_missing_list,
        }

        if sys_games > 0:
            print(tr("m1_games_summary")(sys_games, sys_present, sys_missing))
        else:
            print(tr("m1_no_games"))

        if sys_missing_list:
            for gname, _ in sys_missing_list[:3]:
                print(f"         {gname}")
            if len(sys_missing_list) > 3:
                print(tr("m1_more_others")(len(sys_missing_list) - 3))

    print()
    print(f"{'='*50}")
    print(tr("m1_result_summary")(total_games, total_present, total_missing))
    print(f"{'='*50}")

    return {
        "profile": profile_name,
        "roms_root": roms_root,
        "total_games": total_games,
        "total_missing": total_missing,
        "total_present": total_present,
        "systems": result,
        "missing_flat": missing_flat,
    }


def regenerate_text_cards(roms_root, selected_systems, profile_name, systems_out, progress_cb=None):
    """MODE 18 : regenere UNIQUEMENT les cartes texte (text_card.py) des jeux de la liste du Mode 8 (image referencee par le gamelist.xml mais absente
    du disque), directement en .raw565 dans systems_out/<systeme>/<A..Z|#>/. Les cartes existantes sont ECRASEES ; les non-jeux et jeux caches sont exclus.
    Retourne {"listed": n, "carded": n, "nongame": n, "errors": n}."""
    import tempfile

    import text_card as _tc

    PAUSE.start(listen_keyboard=False)
    result = check_missing_images_gamelist(roms_root, selected_systems, profile_name, progress_cb=progress_cb)
    todo = list(result["missing_flat"])
    # comme le Mode 1 (extract_system) : les jeux dont la balise logo est VIDE ou absente recoivent aussi une carte
    tag = RECALBOX_PROFILES.get(profile_name, RECALBOX_PROFILES["11.x-10.x"])["tag"]
    seen = {(s, n) for s, n, _ in todo}
    for sys_name in result["systems"]:
        try:
            games = parse_gamelist(roms_root / sys_name / "gamelist.xml")
        except Exception:   # noqa: BLE001
            continue
        for g in games:
            pe = g.find("path")
            stem = Path(unquote((pe.text or "") if pe is not None else "").strip()).stem
            if not stem or (sys_name, stem) in seen:
                continue
            if not (g.findtext(tag) or "").strip():
                todo.append((sys_name, stem, None))
                seen.add((sys_name, stem))
    # v123 : comme le Mode 1, un jeu dont le logo est retrouve par son nom dans media/wheels n'a pas de carte texte
    by_name = 0
    if tag == "logo" and todo:
        keep_todo = []
        cache: dict = {}
        for s, n, p in todo:
            if s not in cache:
                games_by_stem = {}
                try:
                    for g in parse_gamelist(roms_root / s / "gamelist.xml"):
                        pe = g.find("path")
                        st_ = Path(unquote((pe.text or "") if pe is not None else "").strip()).stem
                        if st_:
                            games_by_stem[st_] = g
                except Exception:   # noqa: BLE001
                    pass
                cache[s] = (games_by_stem, wheel_name_index(roms_root / s))
            gbs, widx = cache[s]
            g = gbs.get(n)
            if g is not None and widx and find_wheel_by_name(g, widx) is not None:
                by_name += 1
                continue
            keep_todo.append((s, n, p))
        todo = keep_todo
        if by_name:
            print(f"\n   🔎 {by_name} jeux ignorés : leur logo est retrouvé par son nom dans media/wheels (le Mode 1 l'utilise)")
    stats = {"listed": len(todo), "carded": 0, "nongame": 0, "errors": 0, "by_name": by_name}
    if not todo:
        print("\n   Aucune image manquante : aucune carte a regenerer.")
        return stats

    print(f"\n   🪧 Regeneration des cartes texte : {len(todo)} jeux (liste du Mode 8 + balises logo vides, comme le Mode 1)")
    names_by_sys: dict = {}

    def _names(sys_name):
        if sys_name not in names_by_sys:
            m = {}
            try:
                for g in parse_gamelist(roms_root / sys_name / "gamelist.xml"):
                    pe = g.find("path")
                    if pe is None:
                        continue
                    stem = Path(unquote(pe.text or "").strip()).stem
                    m[stem] = ((g.findtext("name") or "").strip(), (g.findtext("hidden") or "").strip().lower() == "true")
            except Exception:   # noqa: BLE001
                pass
            names_by_sys[sys_name] = m
        return names_by_sys[sys_name]

    with tempfile.TemporaryDirectory(prefix="dmd_cards_") as tmp:
        tmp_png = Path(tmp) / "card.png"
        for i, (sys_name, stem, _expected) in enumerate(todo, 1):
            PAUSE.wait_if_paused()
            if PAUSE.should_stop() or PAUSE.should_skip():
                break
            gname, hidden = _names(sys_name).get(stem, ("", False))
            if progress_cb is not None:
                progress_cb("conversion", i, len(todo), f"{sys_name}|{stem}")
            try:
                if _tc.is_non_game(gname, stem, hidden):
                    stats["nongame"] += 1
                    continue
                dst_dir = systems_out / sys_name
                dst_dir.mkdir(parents=True, exist_ok=True)
                dst = _alpha_subdir_if_needed(dst_dir / f"{sanitize_filename(stem)}.raw565")
                dst.parent.mkdir(parents=True, exist_ok=True)
                _tc.make_text_card(gname or stem, tmp_png, system=card_system(sys_name))
                convert_png_to_raw565_only(tmp_png, dst_raw565=dst)
                _note_card_made(sys_name, dst.stem)
                stats["carded"] += 1
                print(f"   {i:5d}/{len(todo)} 🪧 [{sys_name}] {dst.name}")
            except Exception as e:   # noqa: BLE001
                stats["errors"] += 1
                print(f"   {i:5d}/{len(todo)} ❌ [{sys_name}] {stem} — {type(e).__name__}: {e}")
    refresh_theme_colors(Path(systems_out).parent)
    print(f"\n   ✅ {stats['carded']} cartes regenerees, {stats['nongame']} non-jeux ignores, {stats['errors']} erreurs")
    return stats


def generate_missing_images_report(result: dict, sd_dir: Path) -> Path:
    """Genere un rapport texte dans sd_dir/reports/."""
    report_dir = sd_dir / "reports"
    report_dir.mkdir(parents=True, exist_ok=True)
    report_path = report_dir / "mode8_report_{}.txt".format(
        time.strftime("%Y%m%d_%H%M%S")
    )
    lines = [
        "=" * 60,
        "MODE 8 REPORT - Missing images (gamelist.xml verification)",
        "=" * 60,
        "Date         : " + time.strftime("%Y-%m-%d %H:%M:%S"),
        "Profile      : " + str(result.get("profile", "N/A")),
        "ROMs folder  : " + str(result.get("roms_root", "N/A")),
        "Total games  : " + str(result["total_games"]),
        "Present      : " + str(result["total_present"]),
        "Missing      : " + str(result["total_missing"]),
        "",
    ]
    systems = result.get("systems", {})
    if systems:
        lines.append("DETAIL BY SYSTEM:")
        lines.append("-" * 40)
        for sys_name in sorted(systems.keys()):
            sys_data = systems[sys_name]
            if sys_data["missing"] == 0:
                continue
            lines.append(
                "[{}] ({} missing out of {} game(s)):".format(
                    sys_name, sys_data["missing"], sys_data["games"]
                )
            )
            for game_name, expected_path in sys_data["missing_list"]:
                lines.append("   {} -> {}".format(game_name, expected_path))
            lines.append("")
    elif result.get("missing_flat"):
        lines.append("DETAIL OF MISSING IMAGES:")
        lines.append("-" * 40)
        for sys_name, game_name, expected_path in result["missing_flat"]:
            lines.append("[{}] {}".format(sys_name, game_name))
            lines.append("  -> {}".format(expected_path))
        lines.append("")
        lines.append("Total missing: " + str(result["total_missing"]))
    else:
        lines.append("No missing images!")
    lines.append("=" * 60)
    report_path.write_text("\n".join(lines), encoding="utf-8")
    print("Report generated: " + str(report_path))
    return report_path


def _expected_final_paths(
    systems_out: Path, sys_name: str, game_name: str, src_ext: str
) -> list[Path]:
    """
    Chemin(s) attendu(s) sur le support final pour un jeu donne, avec le
    meme bucketing alphabetique A..Z/# que la conversion reelle
    (voir _alpha_subdir_if_needed) :
      - PNG -> <game_name>.raw565
      - GIF -> <game_name>.raw565pack + <game_name>.meta
    """
    base = systems_out / sys_name
    if src_ext.lower() == ".gif":
        return [
            _alpha_subdir_if_needed(base / f"{game_name}.raw565pack"),
            _alpha_subdir_if_needed(base / f"{game_name}.meta"),
        ]
    return [_alpha_subdir_if_needed(base / f"{game_name}.raw565")]


def check_final_media(
    roms_root: Path,
    systems_out: Path,
    sd_root: Optional[Path] = None,
    selected_systems: Optional[list[Path]] = None,
    profile_name: str = "11.x-10.x",
    progress_cb=None,
) -> dict:
    """
    Etend la verification Mode 8 (gamelist.xml) en comparant avec ce qui
    existe reellement sur le support final :
      - systems_out : dossier temporaire de staging (sd_dir/systems)
        toujours verifie -> revele les echecs de conversion (PNG/GIF source
        mal formate, conversion non executee).
      - sd_root : racine de la carte SD physique (optionnel). Si fourni,
        verifie en plus systems_out vs sd_root/systems -> revele les
        echecs de copie vers la SD.

    Chaque jeu recoit un statut :
      OK                 : image trouvee au niveau attendu par la demande
      MISSING_SOURCE      : image absente cote ROMs (gamelist.xml)
      MISSING_CONVERTED   : source presente mais absente du dossier temporaire
      MISSING_ON_SD       : absente du cote SD (verification basee sur la SD)

    Si le sous-dossier d'un systeme (ex: 3do, amiga600...) est totalement
    absent d'un des deux cotes (dossier temporaire OU SD), ce cote est
    ignore pour ce systeme : on ne compare qu'avec l'autre cote, plutot que
    de signaler chaque jeu comme "absent" a cause d'un dossier entier
    manquant (qui n'a simplement pas encore ete extrait/copie a cet
    endroit). Si les deux cotes manquent ce systeme, les jeux ne sont pas
    verifies (comptes a part dans "not_checked").
    """
    profile = RECALBOX_PROFILES.get(profile_name, RECALBOX_PROFILES["11.x-10.x"])
    tag = profile["tag"]
    sd_systems_out = (sd_root / "systems") if sd_root is not None else None

    systems: list[Path] = []
    if selected_systems:
        systems = [s for s in selected_systems if (s / "gamelist.xml").exists()]
    else:
        for d in roms_root.iterdir():
            if d.is_dir() and (d / "gamelist.xml").exists():
                systems.append(d)
        systems.sort(key=lambda p: p.name.lower())

    # Pre-comptage du nombre total de jeux (pour la progression globale).
    global_total_games = 0
    for sys_dir in systems:
        try:
            global_total_games += len(parse_gamelist(sys_dir / "gamelist.xml"))
        except ET.ParseError:
            pass
    global_total_games = max(global_total_games, 1)
    global_done_games = 0

    entries: list[dict] = []
    counts = {
        "ok": 0,
        "missing_source": 0,
        "missing_converted": 0,
        "missing_on_sd": 0,
        "not_checked": 0,
    }

    for sys_dir in systems:
        sys_name = sys_dir.name
        try:
            games = parse_gamelist(sys_dir / "gamelist.xml")
        except ET.ParseError as e:
            print(tr("m1_xml_error_sys")(sys_name, e))
            continue

        # Un sous-dossier de systeme totalement absent d'un cote (temp ou
        # SD) n'est pas une "image manquante" jeu par jeu : c'est ce cote
        # entier qui n'a pas encore ete extrait/copie pour ce systeme.
        staging_has_system = (systems_out / sys_name).exists()
        sd_has_system = (
            (sd_systems_out / sys_name).exists()
            if sd_systems_out is not None
            else None
        )

        for game in games:
            PAUSE.wait_if_paused()
            if PAUSE.should_stop():
                break

            global_done_games += 1
            if progress_cb is not None:
                progress_cb(
                    "final_media", global_done_games, global_total_games, sys_name
                )

            path_elem = game.find("path")
            if path_elem is None:
                continue
            raw_path = unquote(path_elem.text or "").strip()
            if not raw_path:
                continue

            rom_stem = Path(raw_path).stem
            game_name = sanitize_filename(rom_stem)

            img_elem = game.find(tag)
            if img_elem is None or not (img_elem.text or "").strip():
                continue

            image_raw = unquote(img_elem.text.strip())
            src_image = resolve_image_path(sys_dir, image_raw)

            if not src_image.exists():
                entries.append(
                    {
                        "system": sys_name,
                        "game": rom_stem,
                        "status": "MISSING_SOURCE",
                        "source_path": str(src_image),
                        "staging_path": "",
                        "sd_path": "",
                        "reason": "Image missing from the ROMs folder (gamelist.xml)",
                    }
                )
                counts["missing_source"] += 1
                continue

            expected = _expected_final_paths(
                systems_out, sys_name, game_name, src_image.suffix
            )

            # Dossier du systeme absent des DEUX cotes : rien a comparer.
            if not staging_has_system and not sd_has_system:
                counts["not_checked"] += 1
                continue

            # Dossier du systeme absent cote temporaire seulement : on
            # verifie uniquement contre la SD (pas de motif "absent du
            # dossier temporaire").
            if not staging_has_system and sd_systems_out is not None and sd_has_system:
                sd_expected = [
                    sd_systems_out / p.relative_to(systems_out) for p in expected
                ]
                sd_missing = [p for p in sd_expected if not p.exists()]
                if sd_missing:
                    entries.append(
                        {
                            "system": sys_name,
                            "game": rom_stem,
                            "status": "MISSING_ON_SD",
                            "source_path": str(src_image),
                            "staging_path": "",
                            "sd_path": str(sd_expected[0]),
                            "reason": (
                                "Missing from the microSD card (copy not done or "
                                "failed)"
                            ),
                        }
                    )
                    counts["missing_on_sd"] += 1
                else:
                    counts["ok"] += 1
                continue

            # A partir d'ici, le dossier du systeme existe cote temporaire :
            # verification normale du dossier temporaire.
            staging_missing = [p for p in expected if not p.exists()]
            if staging_missing:
                entries.append(
                    {
                        "system": sys_name,
                        "game": rom_stem,
                        "status": "MISSING_CONVERTED",
                        "source_path": str(src_image),
                        "staging_path": str(expected[0]),
                        "sd_path": "",
                        "reason": (
                            "raw565 conversion missing from the staging folder "
                            "(malformed PNG/GIF source, or conversion not "
                            "executed)"
                        ),
                    }
                )
                counts["missing_converted"] += 1
                continue

            # Dossier du systeme absent cote SD seulement : on ne signale
            # pas chaque jeu comme "absent de la SD" (le systeme entier n'a
            # simplement pas encore ete copie) -- verification basee sur le
            # dossier temporaire uniquement, comme si la SD n'etait pas
            # demandee pour ce systeme.
            if sd_systems_out is not None and sd_has_system:
                sd_expected = [
                    sd_systems_out / p.relative_to(systems_out) for p in expected
                ]
                sd_missing = [p for p in sd_expected if not p.exists()]
                if sd_missing:
                    entries.append(
                        {
                            "system": sys_name,
                            "game": rom_stem,
                            "status": "MISSING_ON_SD",
                            "source_path": str(src_image),
                            "staging_path": str(expected[0]),
                            "sd_path": str(sd_expected[0]),
                            "reason": (
                                "Present in the staging folder but missing "
                                "from the microSD card (copy not done or failed)"
                            ),
                        }
                    )
                    counts["missing_on_sd"] += 1
                    continue

            counts["ok"] += 1

    return {
        "profile": profile_name,
        "roms_root": roms_root,
        "systems_out": systems_out,
        "sd_root": sd_root,
        "entries": entries,
        "counts": counts,
        "total": sum(counts.values()),
    }


def generate_final_media_report(result: dict, sd_dir: Path) -> tuple[Path, Path]:
    """
    Genere le rapport final Mode 8 :
      - un .csv structure (system, game, status, source_path, staging_path,
        sd_path, reason), directement exploitable pour regenerer les
        images manquantes ;
      - un .txt de resume lisible.
    Retourne (csv_path, txt_path).
    """
    import csv

    report_dir = sd_dir / "reports"
    report_dir.mkdir(parents=True, exist_ok=True)
    stamp = time.strftime("%Y%m%d_%H%M%S")
    csv_path = report_dir / f"mode8_final_report_{stamp}.csv"
    txt_path = report_dir / f"mode8_final_report_{stamp}.txt"

    fieldnames = [
        "system",
        "game",
        "status",
        "source_path",
        "staging_path",
        "sd_path",
        "reason",
    ]
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for entry in result["entries"]:
            writer.writerow(entry)

    counts = result["counts"]
    lines = [
        "=" * 60,
        "MODE 8 FINAL REPORT - ROMs / staging folder / SD comparison",
        "=" * 60,
        "Date              : " + time.strftime("%Y-%m-%d %H:%M:%S"),
        "Profile           : " + str(result.get("profile", "N/A")),
        "ROMs folder       : " + str(result.get("roms_root", "N/A")),
        "Staging folder    : " + str(result.get("systems_out", "N/A")),
        "Physical SD       : " + str(result.get("sd_root") or "(not checked)"),
        "",
        "Total games checked      : " + str(result["total"]),
        "OK                       : " + str(counts["ok"]),
        "Missing (ROMs)           : " + str(counts["missing_source"]),
        "Missing (conversion)     : " + str(counts["missing_converted"]),
        "Missing (SD copy)        : " + str(counts["missing_on_sd"]),
        "Not checked (system folder missing on both sides): "
        + str(counts.get("not_checked", 0)),
        "",
        "Detailed report (CSV, usable to regenerate missing images):",
        "   " + str(csv_path),
        "",
    ]

    problems = [e for e in result["entries"] if e["status"] != "OK"]
    if problems:
        lines.append("PROBLEM DETAILS:")
        lines.append("-" * 40)
        for e in problems:
            lines.append(f"[{e['system']}] {e['game']} -- {e['status']}")
            lines.append(f"   {e['reason']}")
        lines.append("")
    else:
        lines.append("No problems detected!")
    lines.append("=" * 60)
    txt_path.write_text("\n".join(lines), encoding="utf-8")

    print("Final CSV report generated: " + str(csv_path))
    print("Final TXT report generated: " + str(txt_path))
    return csv_path, txt_path


# ─────────────────────────────────────────────────────────────────────────────
# PLAYLISTS (PC-tool builder) -- onglet PLAYLIST du GUI
#
# Format consomme par le firmware (RecalBox_DMD.ino) : <SD>/playlists/<nom>.txt,
# une ligne = un chemin absolu "/gifs/<dossier>/<fichier>.gif". Le firmware
# reconstruit lui-meme (a chaque boot, via comparaison de hash) les fichiers
# compagnons <nom>.cache/<nom>.sig/<nom>.idx -- l'outil PC n'ecrit donc QUE
# le .txt. Les gifs eux-memes vivent dans <SD>/gifs/<dossier>/, distinct du
# dossier <SD>/systems/ utilise par ailleurs dans ce fichier (cache
# EmulationStation, sans rapport avec les playlists).
#
# RECONSTRUIT le 2026-08-03 : le worktree d'origine (dev-cache-externalisation)
# a ete supprime par erreur (--force sur un git worktree remove, fichiers
# jamais suivis par git) ; reconstruction fidele depuis la memoire projet
# detaillee (project_recalbox_dmd_playlist_tab.md), etat final directement,
# sans rejouer chaque etape intermediaire de l'historique.
# ─────────────────────────────────────────────────────────────────────────────
PLAYLIST_GIFS_DIRNAME = "gifs"
PLAYLIST_DIR_NAME = "playlists"
# Marqueur "dossier complet" en tete de playlist -- meme format que le
# firmware (RecalBox_DMD, branche dev-tous-txt-filter, handleWebConfig
# AddToPlaylistsBatch()) : "# FULL:dossier1,dossier2" (comma-separated,
# pas d'espaces), une ligne de commentaire ordinaire pour le parseur de
# playlist (deja ignoree par read_playlist()/isValidPlaylistLine() cote
# firmware, qui sautent toute ligne commencant par '#'). Liste les
# dossiers inclus INTEGRALEMENT (tout leur contenu au moment de
# l'ecriture) par opposition a une selection personnalisee de fichiers.
# Objectif : quand de nouveaux fichiers sont ajoutes a un dossier, ne
# proposer l'ajout automatique qu'aux playlists qui le referencent en
# entier (evite d'ajouter a tort un fichier a une playlist qui n'avait
# demande qu'une selection personnalisee de ce dossier).
PLAYLIST_FULL_MARKER_PREFIX = "# FULL:"


def list_playlist_gif_folders(sd_root: Path) -> list[tuple[str, int]]:
    """
    Liste les sous-dossiers de <sd_root>/gifs/ avec le nombre de fichiers
    .gif qu'ils contiennent chacun. Retourne une liste de tuples
    (nom_dossier, nb_gifs) triee par nom.
    """
    gifs_dir = sd_root / PLAYLIST_GIFS_DIRNAME
    if not gifs_dir.exists():
        return []
    out = []
    for entry in sorted(gifs_dir.iterdir(), key=lambda p: p.name.lower()):
        if not entry.is_dir():
            continue
        count = sum(1 for f in entry.iterdir() if f.is_file() and f.suffix.lower() == ".gif")
        out.append((entry.name, count))
    return out


def list_gif_files_in_folder(sd_root: Path, folder_name: str) -> list[str]:
    """Liste les fichiers .gif (noms seuls) d'un dossier <sd_root>/gifs/<folder_name>/."""
    folder = sd_root / PLAYLIST_GIFS_DIRNAME / folder_name
    if not folder.exists() or not folder.is_dir():
        return []
    return sorted(
        (f.name for f in folder.iterdir() if f.is_file() and f.suffix.lower() == ".gif"),
        key=str.lower,
    )


def list_existing_playlists(sd_root: Path) -> list[str]:
    """Liste les playlists existantes (<sd_root>/playlists/*.txt), noms sans extension, tries."""
    pl_dir = sd_root / PLAYLIST_DIR_NAME
    if not pl_dir.exists():
        return []
    return sorted(
        (f.stem for f in pl_dir.iterdir() if f.is_file() and f.suffix.lower() == ".txt"),
        key=str.lower,
    )


def _parse_full_folders_marker(raw_text: str) -> list[str]:
    """Extrait la liste de dossiers du marqueur '# FULL:' en tete de fichier
    (1ere ligne uniquement), [] si absent."""
    first_line = raw_text.splitlines()[0] if raw_text else ""
    if not first_line.startswith(PLAYLIST_FULL_MARKER_PREFIX):
        return []
    rest = first_line[len(PLAYLIST_FULL_MARKER_PREFIX):].strip()
    if not rest:
        return []
    return [f for f in rest.split(",") if f]


def read_playlist(sd_root: Path, name: str) -> list[str]:
    """Lit une playlist existante, retourne la liste des chemins /gifs/... (lignes non-commentaires)."""
    path = sd_root / PLAYLIST_DIR_NAME / f"{name}.txt"
    if not path.exists():
        return []
    entries = []
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or line.startswith(";"):
            continue
        entries.append(line)
    return entries


def read_playlist_full_folders(sd_root: Path, name: str) -> list[str]:
    """Lit le marqueur '# FULL:...' en tete d'une playlist existante, [] si absent/introuvable."""
    path = sd_root / PLAYLIST_DIR_NAME / f"{name}.txt"
    if not path.exists():
        return []
    try:
        raw = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return []
    return _parse_full_folders_marker(raw)


def write_playlist(
    sd_root: Path, name: str, entries: list[str], full_folders: Optional[list[str]] = None
) -> Path:
    """
    Ecrit <sd_root>/playlists/<name>.txt : une ligne = un chemin
    "/gifs/<dossier>/<fichier>.gif". Si full_folders est fourni et non
    vide, ecrit le marqueur "# FULL:dossier1,dossier2" en 1ere ligne
    (voir PLAYLIST_FULL_MARKER_PREFIX) -- retrocompatible si vide/None
    (aucun marqueur ecrit, comportement des anciennes playlists).
    """
    pl_dir = sd_root / PLAYLIST_DIR_NAME
    pl_dir.mkdir(parents=True, exist_ok=True)
    out_path = pl_dir / f"{name}.txt"
    lines = []
    if full_folders:
        lines.append(PLAYLIST_FULL_MARKER_PREFIX + ",".join(full_folders))
    lines.extend(entries)
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return out_path


def delete_playlist(sd_root: Path, name: str) -> bool:
    """Supprime une playlist existante. Retourne True si supprimee, False si absente."""
    path = sd_root / PLAYLIST_DIR_NAME / f"{name}.txt"
    if not path.exists():
        return False
    path.unlink()
    return True


# ─────────────────────────────────────────────────────────────────────────────
# Playlists SAISONNIERES (firmware >= 4.01) : /playlists/seasons.ini, une regle par
# ligne  fete=noel|start=1210|end=1226|playlist=Noel.txt|mode=excl|mix
# Meme logique que playlist_seasons.h (firmware) -- le test tools/test_season_crosscheck.py
# compare les deux sur des paires de regles tirees au hasard.
# Regle = dict {fete: "" ou nom de fete, start: MMDD (0 = dates de la fete), end: MMDD,
#               playlist: nom de playlist SANS .txt, mode: "excl" | "mix"}.
# ─────────────────────────────────────────────────────────────────────────────
SEASON_INI_NAME = "seasons.ini"
SEASON_MAX_RULES = 8
SEASON_OVERLAP_YEARS = 40
# Fetes du calendrier de boot (boot_seasons.h) : (debut MMDD, fin MMDD), None = Paques (dimanche -7 j / +1 j)
SEASON_FETES = {"halloween": (1015, 1102), "noel": (1210, 1226), "nouvelan": (1227, 103), "valentin": (207, 214), "paques": None}


def _season_days(y: int, m: int, d: int) -> int:
    """Jours depuis 1970-01-01 (days_from_civil, tolere un jour 31 hors mois comme le C++)."""
    y -= 1 if m <= 2 else 0
    era = (y if y >= 0 else y - 399) // 400
    yoe = y - era * 400
    doy = (153 * (m + (-3 if m > 2 else 9)) + 2) // 5 + d - 1
    doe = yoe * 365 + yoe // 4 - yoe // 100 + doy
    return era * 146097 + doe - 719468


def _season_easter(y: int) -> int:
    a, b, c = y % 19, y // 100, y % 100
    d, e, f = b // 4, b % 4, (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = c // 4, c % 4
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    month = (h + l - 7 * m + 114) // 31
    day = ((h + l - 7 * m + 114) % 31) + 1
    return _season_days(y, month, day)


def _season_md_ok(md: int) -> bool:
    return md == 0 or (1 <= md // 100 <= 12 and 1 <= md % 100 <= 31)


def season_rule_valid(rule: dict) -> bool:
    fete, start, end = rule.get("fete", ""), int(rule.get("start", 0)), int(rule.get("end", 0))
    if not rule.get("playlist"):
        return False
    if fete and fete not in SEASON_FETES:
        return False
    if start < 0 or end < 0 or not _season_md_ok(start) or not _season_md_ok(end):
        return False
    return ((start > 0) == (end > 0)) if fete else (start > 0 and end > 0)


def _season_span(rule: dict, y: int) -> tuple[int, int]:
    fete, start, end = rule.get("fete", ""), int(rule.get("start", 0)), int(rule.get("end", 0))
    if fete == "paques" and not (start > 0 and end > 0):
        e = _season_easter(y)
        return e - 7, e + 1
    if not (start > 0 and end > 0):
        start, end = SEASON_FETES[fete]
    return (_season_days(y, start // 100, start % 100),
            _season_days(y + (1 if end < start else 0), end // 100, end % 100))


def season_conflict(a: dict, b: dict, from_year: Optional[int] = None) -> int:
    """0 = aucun chevauchement, 1 = avertissement (l'une des deux est mixee), 2 = BLOQUANT (deux exclusives)."""
    if not season_rule_valid(a) or not season_rule_valid(b):
        return 0
    if from_year is None:
        import datetime
        from_year = datetime.date.today().year
    for y in range(from_year, from_year + SEASON_OVERLAP_YEARS):
        sa, ea = _season_span(a, y)
        for dy in (-1, 0, 1):
            sb, eb = _season_span(b, y + dy)
            if sa <= eb and sb <= ea:
                return 2 if (a.get("mode") != "mix" and b.get("mode") != "mix") else 1
    return 0


def season_blocking_pairs(rules: list[dict], from_year: Optional[int] = None) -> list[tuple[int, int]]:
    return [(i, j) for i in range(len(rules)) for j in range(i + 1, len(rules))
            if season_conflict(rules[i], rules[j], from_year) == 2]


def season_parse_line(line: str) -> Optional[dict]:
    line = line.strip()
    if not line or line[0] in "#;":
        return None
    kv = {}
    for part in line.split("|"):
        if "=" in part:
            k, v = part.split("=", 1)
            kv[k.strip()] = v.strip()
    pl = kv.get("playlist", "")
    if not pl:
        return None
    if pl.lower().endswith(".txt"):
        pl = pl[:-4]
    fete = kv.get("fete", "")
    try:
        start, end = int(kv.get("start", 0) or 0), int(kv.get("end", 0) or 0)
    except ValueError:
        return None
    return {"fete": fete if fete in SEASON_FETES else "", "start": start, "end": end,
            "playlist": pl, "mode": "mix" if kv.get("mode") == "mix" else "excl"}


def season_format_line(rule: dict) -> str:
    parts = [f"fete={rule.get('fete', '')}"]
    if int(rule.get("start", 0)) or int(rule.get("end", 0)):
        parts += [f"start={int(rule['start']):04d}", f"end={int(rule['end']):04d}"]
    parts += [f"playlist={rule['playlist']}.txt", f"mode={'mix' if rule.get('mode') == 'mix' else 'excl'}"]
    return "|".join(parts)


def season_rules_to_text(rules: list[dict]) -> str:
    return "\n".join(season_format_line(r) for r in rules) + ("\n" if rules else "")


def read_season_rules(sd_root: Path) -> list[dict]:
    path = sd_root / PLAYLIST_DIR_NAME / SEASON_INI_NAME
    if not path.exists():
        return []
    rules = []
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        r = season_parse_line(line)
        if r and len(rules) < SEASON_MAX_RULES:
            rules.append(r)
    return rules


def write_season_rules(sd_root: Path, rules: list[dict]) -> Optional[Path]:
    """Ecrit <sd_root>/playlists/seasons.ini ; liste vide = fichier supprime. Leve ValueError si une regle est invalide,
    si plus de SEASON_MAX_RULES regles, ou si deux regles EXCLUSIVES se recouvrent (chevauchement bloquant)."""
    if len(rules) > SEASON_MAX_RULES:
        raise ValueError("too_many")
    for i, r in enumerate(rules):
        if not season_rule_valid(r):
            raise ValueError(f"bad_rule:{i + 1}")
    pairs = season_blocking_pairs(rules)
    if pairs:
        raise ValueError("overlap:" + ",".join(f"{i + 1}-{j + 1}" for i, j in pairs))
    pl_dir = sd_root / PLAYLIST_DIR_NAME
    path = pl_dir / SEASON_INI_NAME
    if not rules:
        if path.exists():
            path.unlink()
        return None
    pl_dir.mkdir(parents=True, exist_ok=True)
    header = "# Playlists saisonnieres (une regle par ligne) : fete=<noel|halloween|nouvelan|valentin|paques ou vide>|start=MMJJ|end=MMJJ|playlist=<fichier.txt>|mode=<excl|mix>\n"
    path.write_text(header + season_rules_to_text(rules), encoding="utf-8")
    return path


def season_fetch_from_dmd(ip: str) -> list[dict]:
    """Regles actuellement enregistrees sur le DMD (GET /season-rules, firmware >= 4.01)."""
    import json
    d = json.loads(_dmd_http(ip, "/season-rules", "GET", 8.0))
    out = []
    for r in d.get("rules", []):
        pl = str(r.get("playlist", ""))
        out.append({"fete": str(r.get("fete", "")), "start": int(r.get("start", 0)), "end": int(r.get("end", 0)),
                    "playlist": pl[:-4] if pl.lower().endswith(".txt") else pl, "mode": "mix" if r.get("mode") == "mix" else "excl"})
    return out


def season_send_to_dmd(ip: str, rules: list[dict]) -> dict:
    """Envoie les regles au DMD par Wi-Fi (POST /season-rules). {"ok": bool, "status": int, "detail": str} ; 409 = chevauchement
    bloquant refuse par le DMD, 400 = ligne invalide, 404 = firmware trop ancien (< 4.01)."""
    import urllib.error
    import urllib.request
    body = season_rules_to_text(rules).encode("utf-8")
    req = urllib.request.Request(f"http://{ip}/season-rules", data=body, method="POST",
                                 headers={"Content-Type": "text/plain", "User-Agent": "recalbox-toolkit"})
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return {"ok": True, "status": resp.status, "detail": resp.read(2000).decode("utf-8", "replace")}
    except urllib.error.HTTPError as e:
        return {"ok": False, "status": e.code, "detail": e.read(2000).decode("utf-8", "replace")}
    except Exception as e:
        return {"ok": False, "status": 0, "detail": str(e)}


def build_playlist_entries_from_folders(sd_root: Path, folder_names: list[str]) -> list[str]:
    """Construit la liste d'entrees /gifs/<dossier>/<fichier>.gif pour un
    ensemble de dossiers pris INTEGRALEMENT (tous leurs .gif)."""
    entries = []
    for folder_name in folder_names:
        for fname in list_gif_files_in_folder(sd_root, folder_name):
            entries.append(f"/{PLAYLIST_GIFS_DIRNAME}/{folder_name}/{fname}")
    return entries


def build_playlist_entries_from_files(files: list[tuple[str, str]]) -> list[str]:
    """Construit la liste d'entrees /gifs/<dossier>/<fichier>.gif a partir
    d'une liste de tuples (folder_name, file_name) -- selection personnalisee."""
    return [f"/{PLAYLIST_GIFS_DIRNAME}/{folder}/{fname}" for folder, fname in files]


def find_gif_folders_recursive(root_path: Path) -> list[Path]:
    """
    Parcourt root_path RECURSIVEMENT (tous niveaux, pas seulement ses
    sous-dossiers immediats) et retourne la liste de tous les dossiers
    (root_path lui-meme inclus s'il est concerne) qui contiennent
    DIRECTEMENT au moins un fichier .gif. Un dossier "vide" de gifs
    n'est jamais retourne pour lui-meme, meme s'il a des sous-dossiers
    qui, eux, en contiennent -- seuls ces sous-dossiers le sont
    (demande utilisateur : "si un dossier contient des sous-dossiers
    avec des gifs, les lister... un dossier vide n'est pas ajoute").

    Utilise par "Ajouter un dossier PC..." (RecalBoxDMD_GUI.py) pour
    proposer en une seule case a cocher, en un seul passage, absolument
    tous les dossiers de GIFs presents sous la racine choisie -- plutot
    que de forcer l'utilisateur a choisir un dossier a la fois (le
    selecteur natif Windows ne permet qu'un seul dossier par appel,
    limitation du shell) ou a naviguer niveau par niveau.

    Trie par chemin relatif (insensible a la casse) pour un affichage
    stable et previsible, dossiers moins profonds d'abord a chemin egal.
    """
    found: list[Path] = []
    for dirpath, _dirnames, filenames in os.walk(root_path):
        if any(f.lower().endswith(".gif") for f in filenames):
            found.append(Path(dirpath))
    found.sort(key=lambda p: str(p.relative_to(root_path)).lower())
    return found


def copy_external_gifs_to_sd(
    sd_root: Path, src_folder: Path, dest_folder_name: str, progress_cb=None,
    only_files: Optional[list[str]] = None,
) -> tuple[int, int, int]:
    """
    Copie les .gif de src_folder (dossier PC externe) vers
    <sd_root>/gifs/<dest_folder_name>/. Gestion de collision par fichier :
    - meme nom, contenu identique (filecmp) -> skip
    - meme nom, contenu different -> renommage auto _2/_3/... (jamais
      d'ecrasement silencieux)
    only_files : si fourni, ne copie QUE les fichiers dont le nom exact
    figure dans cette liste (selection partielle validee par
    l'utilisateur sur un dossier "en attente" -- voir
    _on_playlist_copy_pending_clicked() cote GUI) ; None (defaut) copie
    tout le dossier, comportement inchange.
    Retourne (copies, ignores_identiques, renommes).
    """
    dst_folder = sd_root / PLAYLIST_GIFS_DIRNAME / dest_folder_name
    dst_folder.mkdir(parents=True, exist_ok=True)

    only_set = set(only_files) if only_files is not None else None
    src_files = sorted(
        (
            f for f in src_folder.iterdir()
            if f.is_file() and f.suffix.lower() == ".gif"
            and (only_set is None or f.name in only_set)
        ),
        key=lambda p: p.name.lower(),
    )
    total = len(src_files)
    copied = 0
    skipped_identical = 0
    renamed = 0

    for idx, src_file in enumerate(src_files, 1):
        dst_file = dst_folder / src_file.name
        if dst_file.exists():
            try:
                if filecmp.cmp(src_file, dst_file, shallow=False):
                    skipped_identical += 1
                    if progress_cb:
                        progress_cb("playlist_copy", idx, total, src_file.name)
                    continue
            except OSError:
                pass
            # Contenu different : renommage auto _2, _3, ...
            stem, suffix = src_file.stem, src_file.suffix
            n = 2
            while dst_file.exists():
                dst_file = dst_folder / f"{stem}_{n}{suffix}"
                n += 1
            renamed += 1

        shutil.copy2(src_file, dst_file)
        copied += 1
        if progress_cb:
            progress_cb("playlist_copy", idx, total, src_file.name)

    return copied, skipped_identical, renamed


def regenerate_playlist_gifs_cache(sd_root: Path) -> Path:
    """
    Scanne TOUT <sd_root>/gifs/ (tous les dossiers, sans selection) et
    ecrit <sd_root>/playlists/cache_master_gifs.dat -- meme format qu'une
    playlist (une ligne = /gifs/<dossier>/<fichier>.gif), extension .dat
    volontairement HORS de la convention .txt pour que list_existing_playlists()
    (et le firmware, qui ne scanne que les *.txt) ne le proposent jamais
    comme playlist selectionnable : ce n'est PAS une playlist, c'est un
    index de reference.

    ATTENTION -- ce fichier N'EST PAS inerte pour le firmware (verifie
    dans web_config.h, plan "cache_master_gifs", TOUS_MASTER_PATH =
    "/playlists/cache_master_gifs.dat", handleWebConfigGeneratePlaylist()/
    filterMasterIntoFile()/appendMatchingLines()) : le DMD lui-meme lit ce
    fichier pour accelerer SA PROPRE generation de playlist (chemin
    "hybride" -- filtrage texte quasi instantane pour tout dossier deja
    present ici, au lieu d'un scan SD complet), et considere un dossier
    "deja en cache" des qu'AU MOINS une ligne "/gifs/<dossier>/" y figure
    (simple recherche de sous-chaine, `fileContainsNeedle()`, independante
    du marqueur "# FULL:" -- celui-ci n'est qu'un artefact du format
    playlist standard, ignore sans erreur par le parseur firmware qui ne
    traite que les lignes commencant par "/gifs/"). Toute mutation du
    contenu de gifs/ faite par cet outil (import, suppression) doit donc
    rester cohérente avec ce fichier pour ne pas faire generer au DMD une
    playlist incomplete a partir d'un cache perime -- voir
    append_to_master_gifs_cache(), appelee automatiquement apres un import
    (_playlist_import_worker, RecalBoxDMD_GUI.py).
    """
    folders = [name for name, _count in list_playlist_gif_folders(sd_root)]
    entries = build_playlist_entries_from_folders(sd_root, folders)
    pl_dir = sd_root / PLAYLIST_DIR_NAME
    pl_dir.mkdir(parents=True, exist_ok=True)
    out_path = pl_dir / "cache_master_gifs.dat"
    lines = [PLAYLIST_FULL_MARKER_PREFIX + ",".join(folders)] if folders else []
    lines.extend(entries)
    out_path.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")
    return out_path


def append_to_master_gifs_cache(sd_root: Path, folder_name: str, filenames: list[str]) -> None:
    """
    Ajoute INCONDITIONNELLEMENT les fichiers nouvellement ajoutes d'un
    dossier a cache_master_gifs.dat -- contrepartie cote PC de la cible
    d'ajout inconditionnelle du firmware lors d'un upload web
    (handleWebConfigAddToPlaylistsBatch(), web_config.h, commentaire :
    "cache_master_gifs.dat est desormais une cible d'ajout INCONDITIONNELLE
    lors d'un upload"). Sans cette synchronisation, importer des GIFs via
    "Ajouter un dossier PC..." dans un dossier DEJA present au moins une
    fois dans le cache laisserait le DMD croire ce dossier entierement a
    jour (voir regenerate_playlist_gifs_cache() pour le detail du
    mecanisme de detection firmware) et generer une playlist incomplete
    (chemin "hybride" rapide) tant que l'utilisateur ne clique pas
    manuellement sur "Regenerer le cache playlist". Cree le fichier au
    besoin (bootstrap organique, meme comportement que le firmware) ;
    n'ecrit jamais/ne modifie jamais le marqueur "# FULL:" existant (le
    firmware ne le fait pas non plus dans ce fichier). Deduplique par
    ligne exacte (idempotent si rappelee sur les memes fichiers).
    """
    if not filenames:
        return
    cache_path = sd_root / PLAYLIST_DIR_NAME / "cache_master_gifs.dat"
    cache_path.parent.mkdir(parents=True, exist_ok=True)
    existing: set[str] = set()
    if cache_path.exists():
        try:
            existing = {
                line.strip()
                for line in cache_path.read_text(encoding="utf-8", errors="replace").splitlines()
                if line.strip().startswith(f"/{PLAYLIST_GIFS_DIRNAME}/")
            }
        except OSError:
            existing = set()
    new_lines = [
        entry
        for fname in filenames
        if (entry := f"/{PLAYLIST_GIFS_DIRNAME}/{folder_name}/{fname}") not in existing
    ]
    if not new_lines:
        return
    with open(cache_path, "a", encoding="utf-8") as f:
        for line in new_lines:
            f.write(line + "\n")


def update_playlists_referencing_folder(sd_root: Path, folder_name: str, filenames: list[str]) -> int:
    """
    Ajoute automatiquement les nouveaux fichiers (filenames, noms seuls
    avec extension .gif) d'un dossier a TOUTES les playlists existantes
    qui referencent ce dossier "en entier" (marqueur '# FULL:' contenant
    folder_name). Playlists SANS marqueur (anciennes, avant l'ajout du
    marqueur) : repli retrocompatible -- mise a jour si AU MOINS une
    entree existante reference deja ce dossier (comportement legacy,
    incapable de distinguer complet/personnalise). Playlists AVEC
    marqueur mais qui ne listent PAS ce dossier : jamais mises a jour
    (selection personnalisee de ce dossier, intention explicite de
    l'utilisateur). cache_master_gifs.dat (.dat, pas .txt) est exclu par
    construction de list_existing_playlists(). Retourne le nombre de
    playlists mises a jour.
    """
    if not filenames:
        return 0
    updated = 0
    new_entries = [f"/{PLAYLIST_GIFS_DIRNAME}/{folder_name}/{fname}" for fname in filenames]
    for pl_name in list_existing_playlists(sd_root):
        path = sd_root / PLAYLIST_DIR_NAME / f"{pl_name}.txt"
        try:
            raw = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        full_folders = _parse_full_folders_marker(raw)
        entries = read_playlist(sd_root, pl_name)
        prefix = f"/{PLAYLIST_GIFS_DIRNAME}/{folder_name}/"

        if full_folders:
            if folder_name not in full_folders:
                continue  # selection personnalisee de ce dossier, ne pas toucher
        else:
            if not any(e.startswith(prefix) for e in entries):
                continue  # playlist ancienne, ne referencait pas ce dossier

        existing_set = set(entries)
        to_add = [e for e in new_entries if e not in existing_set]
        if not to_add:
            continue
        entries.extend(to_add)
        write_playlist(sd_root, pl_name, entries, full_folders=full_folders or None)
        updated += 1
    return updated


def remove_playlist_entries(sd_root: Path, folder_name: str, filenames: Optional[list[str]] = None) -> int:
    """
    Retire d'une playlist toute entree correspondant a un dossier
    supprime (filenames=None -> tout le dossier) ou a des fichiers
    specifiques supprimes (filenames fourni). Symetrique de
    update_playlists_referencing_folder(). Retourne le nombre de
    playlists modifiees.
    """
    updated = 0
    prefix = f"/{PLAYLIST_GIFS_DIRNAME}/{folder_name}/"
    if filenames is not None:
        to_remove = {f"{prefix}{fname}" for fname in filenames}
    else:
        to_remove = None  # tout le dossier

    for pl_name in list_existing_playlists(sd_root):
        entries = read_playlist(sd_root, pl_name)
        full_folders = read_playlist_full_folders(sd_root, pl_name)
        if to_remove is None:
            new_entries = [e for e in entries if not e.startswith(prefix)]
            new_full_folders = [f for f in full_folders if f != folder_name]
        else:
            new_entries = [e for e in entries if e not in to_remove]
            new_full_folders = full_folders
        # Les 2 aspects (entrees / marqueur FULL) sont verifies
        # INDEPENDAMMENT -- un dossier peut disparaitre du marqueur FULL
        # meme si, pour une raison quelconque (etat incoherent), aucune
        # entree de ligne ne le referencait plus au moment du controle ;
        # ne pas coupler les 2 conditions en une seule (bug trouve par
        # test lors de la reconstruction du 2026-08-03).
        if new_entries == entries and new_full_folders == full_folders:
            continue
        write_playlist(sd_root, pl_name, new_entries, full_folders=new_full_folders or None)
        updated += 1
    return updated


def remove_from_master_gifs_cache(sd_root: Path, folder_name: str, filenames: Optional[list[str]] = None) -> int:
    """
    v79 : retire de cache_master_gifs.dat les lignes d'un dossier supprime
    (filenames=None) ou de fichiers precis. Sans cela, apres une suppression
    le cache gardait des chemins disparus (constate le 2026-10-26 : 25223
    octets inchangés après suppression du pack de 600 GIF) et le DMD pouvait
    generer une playlist pointant vers des fichiers absents (voir
    regenerate_playlist_gifs_cache() : le firmware lit ce fichier). Le
    marqueur "# FULL:" et les lignes etrangeres sont conservés tels quels.
    Retourne le nombre de lignes retirees (0 si le fichier n'existe pas).
    """
    cache_path = sd_root / PLAYLIST_DIR_NAME / "cache_master_gifs.dat"
    if not cache_path.exists():
        return 0
    prefix = f"/{PLAYLIST_GIFS_DIRNAME}/{folder_name}/"
    drop = None if filenames is None else {f"{prefix}{fname}" for fname in filenames}
    try:
        lines = cache_path.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        return 0
    kept = [
        ln for ln in lines
        if not (ln.strip().startswith(prefix) if drop is None else ln.strip() in drop)
    ]
    removed = len(lines) - len(kept)
    if removed:
        cache_path.write_text("\n".join(kept) + ("\n" if kept else ""), encoding="utf-8")
    return removed


def delete_gif_file(sd_root: Path, folder_name: str, filename: str) -> bool:
    """Supprime physiquement un fichier .gif puis nettoie automatiquement
    toutes les playlists qui le referencaient."""
    target = sd_root / PLAYLIST_GIFS_DIRNAME / folder_name / filename
    if not target.exists():
        return False
    target.unlink()
    remove_playlist_entries(sd_root, folder_name, [filename])
    remove_from_master_gifs_cache(sd_root, folder_name, [filename])
    return True


def delete_gif_folder(sd_root: Path, folder_name: str) -> bool:
    """Supprime physiquement un dossier de GIFs entier puis nettoie
    automatiquement toutes les playlists qui le referencaient."""
    target = sd_root / PLAYLIST_GIFS_DIRNAME / folder_name
    if not target.exists():
        return False
    shutil.rmtree(target)
    remove_playlist_entries(sd_root, folder_name, None)
    remove_from_master_gifs_cache(sd_root, folder_name, None)
    return True


if __name__ == "__main__":
    import RecalBoxDMD_GUI as gui
    from pathlib import Path

    script_dir = Path(__file__).parent
    sd_dir = get_sd_card_dir(script_dir)

    toolkit_module = sys.modules[__name__]
    app = gui.RetroBoxLEDGui(toolkit_module, sd_dir)
    app.run()
