#!/usr/bin/env python3
# ============================================
# safe-modify — Historique des modifications
# ============================================
# Version actuelle : v30
#
# v30 - 2026-12-27 - safe-modify - SCRIPTS_BUNDLE 23 -> 25 : dmd_hiscore_generic v8 (alpha). Aucun autre changement de ce fichier.
# v29 - 2026-12-27 - safe-modify - SCRIPTS_BUNDLE 21 -> 23 : dmd_hiscore_generic v7 (alpha). Aucun autre changement de ce fichier.
# v28 - 2026-12-24 - safe-modify - VERSION MAJEURE DE LA RECALBOX annoncee au DMD (« CMD=rbinfo ARG=11 », lue dans /recalbox/recalbox.version), avant themeopt / theme : un DMD
#   partage entre une Recalbox 10 et une 11 affiche alors le theme par defaut de CELLE qui est allumee (meme nom recalbox-next, logos differents : dossier recalbox-next__rb10
#   de la carte SD). Le NUMERO seulement, jamais « stable / alpha » : rien a changer quand la 11 devient stable. Un firmware plus ancien ignore cette commande.
#
# v27 - 2026-12-20 - safe-modify - SCRIPTS_BUNDLE 17 -> 19 (alpha) : regle « alpha > stable » (CHANNELS.md) : le lot stable etait 18 (report du lot 17 alpha) alors que l'alpha restait a 17 ; une Recalbox 11 (scripts pris sur alpha par le Mode 9) affichait donc a jamais « lot 18 disponible (lot 17 installe) » sur la page d'un DMD stable. Aucun autre changement de ce fichier ni des scripts.
# v26 - 2026-12-16 - safe-modify - SUCCES RETROACHIEVEMENTS sur ESP32 : ES envoie l'image de son alerte avant que dmd_achievement n'ouvre la fenetre (« CMD=ra_window »), et l'ESP32 a sa
#   socket fermee a ce moment-la (tas insuffisant pour garder une image) : l'alerte s'affichait vide ou partielle. Ce script ECOUTE (sans rien detourner) ce que la Recalbox envoie aux DMD
#   sur UDP 3333, garde l'image en memoire, et la renvoie COMPLETE apres l'ordre d'ouverture. Aucun reglage d'ES ni du script shell a changer ; si l'ecoute est impossible, le reste du
#   script fonctionne comme avant. SCRIPTS_BUNDLE 16 -> 17.
#
# v20 - 2026-11-09 - safe-modify - PLUSIEURS AFFICHEURS (ex. 1 ESP32 + 1 Raspberry Pi sur la meme Recalbox) : jusqu'ici /tmp/dmd_udp_ip ne gardait que le DERNIER afficheur qui avait ecrit, si bien que l'autre ne recevait plus rien (veille, navigation, jeux). Nouveau fichier /tmp/dmd_udp_ips (une adresse par ligne) = tous les afficheurs annonces a CETTE Recalbox ; les scripts d'envoi (marquee, dmd_score, dmd_achievement, dmd_rbwidgets) envoient a chacun. Le CHOIX se fait dans la page web de chaque DMD (liste d'adresses Recalbox + Recalbox cible) : un DMD ne contacte que les Recalbox de sa liste, donc 2 Recalbox + 2 DMD restent possibles (chacun a la sienne). Inscription sur tout paquet recu (HELLO, FEATURES, PING ; les sondes d'un DMD en mode auto n'ont lieu que si sa Recalbox active est muette) ; retrait apres 120 s de silence (ping toutes les 15 s). /tmp/dmd_udp_ip garde le dernier qui a parle (dmd_vpx_config, compatibilite). SCRIPTS_BUNDLE 9 -> 10.
#
# v13 - 2026-10-07 - safe-modify - FAUSSE ALERTE « scripts Recalbox a mettre a jour » apres un Mode 9 + redemarrage de la Recalbox (DMD reste allume) : « CMD=scriptver » n'etait envoye que sur un HELLO (demarrage / reconnexion Wi-Fi du DMD), jamais quand seule la Recalbox redemarre ; le DMD n'avait donc aucun numero et la page web (web_config.h : Recalbox muette depuis >= 90 s => scripts anciens) affichait l'alerte. Le numero est maintenant AUSSI annonce (1) en reponse au message FEATURES, que le DMD renvoie des que ses pings reviennent apres une coupure de la Recalbox, et (2) au 1er PING recu par DMD depuis le demarrage de ce script. Aucun changement du firmware ni de la page. SCRIPTS_BUNDLE 2 -> 3.
#
# v12 - 2026-10-06 - safe-modify - SCRIPTS_BUNDLE 1 -> 2 : le script marquee passe en v54 (extinction propre de la Recalbox : EVENT=shutdown -> retour playlist immediat du DMD). Aucune autre modification de ce fichier.
#
# v11 - 2026-10-04 - safe-modify - NUMERO DE VERSION DES SCRIPTS annonce au DMD (« CMD=scriptver ARG=<SCRIPTS_BUNDLE> », a chaque hello) : le DMD l'expose dans sa page web et le toolkit le lit pour dire
#   « scripts Recalbox a mettre a jour : lancez la boite a outils et faites un Mode 9 ». SCRIPTS_BUNDLE = numero d'ensemble des scripts publies dans tools/recalbox_scripts : A INCREMENTER A CHAQUE
#   MODIFICATION D'UN SCRIPT PUBLIE (et le recopier dans docs/install/manifest.json, cle « scripts » -- le workflow sync-installer-version.yml le fait).
#
# v10 - 2026-10-04 - safe-modify - BUG REEL corrige (retour utilisateur : « quand je fais Reprendre DMD, le DMD passe sur un ecran vide ; il faut renvoyer une commande de navigation pour qu'il
#   affiche le logo » au lieu d'afficher l'etat de la RB a la reprise) : la resync (reponse au hello du DMD) ne connaissait que les JEUX (rungame / rundemo / position sur un jeu) ; quand ES
#   affichait un SYSTEME (Action=systembrowsing ou gamelistbrowsing sans jeu, ex. SystemId=lastplayed, favorites, snes...), elle repondait « default » -> le DMD reprenait une playlist vide
#   (ecran noir). Desormais : systeme affiche sans jeu -> « system <SystemId> » (meme commande que la navigation, marquee.sh), le DMD affiche le logo du systeme courant.
#
# v9 - 2026-10-04 - safe-modify - BUG REEL corrige (retour utilisateur : « theme change dans ES, le DMD garde les logos de l'ancien theme ») : v8 envoyait « themeopt » puis
#   « theme » dans la MEME milliseconde. Le DMD ne retient QU'UN paquet par passage de sa boucle de reception quand plusieurs arrivent ensemble (regle v7/v163 du firmware : le
#   premier tant que le retard est petit) : « theme » etait jete, seul « themeopt » (identique, donc sans effet) passait. Confirme au moniteur serie : 2 changements de theme, 2 paquets
#   themeopt recus, AUCUN paquet theme. Correctif : 0,5 s d'ecart entre les deux datagrammes (le firmware 2.39 traite en plus theme / themeopt directement a la reception).
#
# v8 - 2026-10-03 - safe-modify - LANGUE ET REGION A LA VOLEE (firmware v238 : commande UDP "CMD=themeopt ARG=<langue>,<region>", ex. "fr,eu"). Lit
#   system.language (2 premieres lettres, defaut "en") et emulationstation.theme.region (us / eu / jp, defaut "us" -- ES ne deduit PAS la region de la langue :
#   ThemeData.cpp, RecalboxConf.h). Envoye AVANT "theme", au HELLO du DMD et sur les PING des que la langue ou la region change : le DMD affiche alors les logos
#   de theme (sous-dossiers l_<langue>/ et r_<region>/) ET les images par defaut (_defaults/<langue>/) dans la langue / la region de la Recalbox, sans reinstallation.
#   Un firmware plus ancien ignore la commande (comportement inchange : base US / anglais).
#
# v7 - 2026-10-03 - safe-modify - THEME PAR DEFAUT : quand emulationstation.theme.folder est ABSENT de recalbox.conf (l'utilisateur n'a jamais
#   change de theme), ES utilise "recalbox-next" (RecalboxConf.h : DefineGetterSetter(ThemeFolder, ..., "recalbox-next")). Jusqu'en v6 on
#   annoncait alors un theme vide (= logos par defaut du DMD) : la majorite des utilisateurs, restes sur le theme par defaut, ne beneficiaient
#   jamais des logos de theme. On annonce maintenant "recalbox-next" ; si la carte SD n'a pas ce dossier, le firmware l'ignore et garde les
#   logos par defaut (aucun risque). Une cle presente mais VIDE reste "pas de theme".
#
# v6 - 2026-10-03 - safe-modify - THEME RECALBOX pour les logos systeme du DMD (firmware v233, commande UDP "CMD=theme ARG=<dossier>").
#   Lit emulationstation.theme.folder (et dmd.logo s'il existe : different de "theme" => theme desactive) dans
#   /recalbox/share/system/recalbox.conf. Nom assaini comme le firmware ([A-Za-z0-9._-], 31 car. max : le dossier des logos
#   sur la SD doit porter ce nom tronque). Envoye : a chaque HELLO du DMD (boot/reconnexion, AVANT la resync, pour que
#   le logo qui suit utilise deja le theme) et, sur les PING (15 s), des que la valeur change (changement de theme dans ES
#   pris en compte en <= 15 s). UDP sans accuse : un theme perdu est renvoye au prochain hello/changement.
#
# v5 - 2026-09-19 - safe-modify - BUG REEL corrige (retour utilisateur
#   externe, testeur tiers : "le DMD reste en playlist" alors que les
#   scripts sont bien installes/actives) : marquee.sh/dmd_score.sh/
#   dmd_achievement.sh visaient tous les 3 DMD_UDP_IP="192.168.0.51",
#   l'IP FIXE du DMD de developpement -- ne fonctionnait que par coincidence
#   si le DMD de l'installateur obtenait cette meme adresse. Ce script
#   recoit deja TOUS les paquets du DMD (hello au boot/reconnexion WiFi,
#   PING toutes les 15s, FEATURES a chaque sauvegarde web) et connait donc
#   deja son IP source reelle (addr[0]) a chaque appel -- ecrit desormais
#   cette IP dans DMD_IP_CACHE_PATH a CHAQUE paquet recu (avant tout
#   traitement specifique), lu par les 3 scripts shell au lieu de leur
#   ancienne IP codee en dur (repli conserve si ce fichier n'existe pas
#   encore, ex. tout debut avant le 1er hello). Auto-decouverte, se
#   corrige aussi tout seul si l'IP du DMD change (nouveau bail DHCP) des
#   le prochain PING (<=15s).
#
# v4 - 2026-09-12 - safe-modify - BUG REEL trouve en direct (retour
#   utilisateur : "j'ai un sacre melange... playlist melange avec hiscore
#   du jeu en demo") : compute_current_state() ne reconnaissait QUE
#   Action=rungame/gamelistbrowsing/systembrowsing -- AUCUN cas pour
#   "rundemo" (reactive cette session, voir marquee.sh v50/dmd_score.sh
#   v50), donc tout hello de resync recu PENDANT la veille demo (ex. juste
#   apres un reboot DMD) retombait sur le cas par defaut ("default",
#   playlist) au lieu de restaurer le jeu demo REELLEMENT affiche --
#   pendant que le round-robin ingame/hiscore (independant de l'etat du
#   DMD) continuait d'envoyer ses overlays HI-SCORE par-dessus, d'ou le
#   melange observe. Ce trou existait avant la reactivation de rundemo,
#   simplement jamais expose (ce cas ne pouvait jamais se produire tant
#   que rundemo etait un no-op). Fix : "rundemo" rejoint "rungame" dans le
#   test -- memes champs es_state.inf (GamePath/SystemId), meme
#   comportement de restauration. Se corrige aussi tout seul au prochain
#   vrai changement de jeu demo (~98s), mais laisse un melange visible
#   inutilement jusque-la sans ce fix.
#
# v3 - 2026-09-10 - safe-modify - Ping/pong DEDIE a l'alerte firmware
#   "RecalBox non connectee" (v183, RecalBox_DMD.ino) -- INDEPENDANT du
#   "HELLO" de resync ci-dessous (outil de diagnostic du gel de reception,
#   pas un mecanisme de fiabilite -- retour utilisateur explicite : ne pas
#   batir l'alerte de connectivite sur l'outil qui sert a mesurer/
#   contourner le bug qu'on cherche a resoudre). Reconnait desormais un
#   3e type de message sur ce port : "PING" (le firmware l'envoie toutes
#   les 15s, cadence alignee sur l'ancien keepalive MQTT) -> reponse
#   "PONG" immediate, brute, SANS relire es_state.inf (accuse de vie pur,
#   aussi leger/rapide que possible -- contrairement au hello qui
#   recalcule l'etat de navigation complet).
#
# v2 - 2026-09-08 - safe-modify - BUG REEL trouve en revue (pas en usage
#   reel -- retour utilisateur explicite : "qu'est-ce qu'on aurait pu
#   oublier de mettre a jour ?"). broadcastFeatureStatus() (RecalBox_DMD.ino,
#   les 8 reglages hi-score/info/description/RA de la page web du DMD) ne
#   publiait plus QUE via MQTT (marquee/status/features, lu par
#   dmd_score.sh ET dmd_achievement.sh via mosquitto_sub) -- mort depuis la
#   bascule full UDP (v161, MQTT_ENABLED=false) : tout changement de
#   reglage sur la page web du DMD n'atteignait plus jamais RB1,
#   silencieusement (les 2 scripts continuaient de lire un cache perime
#   dans FEATURES_CACHE_PATH). Fix cote firmware (RecalBox_DMD.ino v13,
#   sendUdpFeatureStatus()) : envoie desormais aussi un message
#   "FEATURES:<meme format qu'avant>" sur ce MEME port (UDP_HELLO_PORT) a
#   chaque sauvegarde web ET a chaque (re)connexion WiFi. Ce script
#   distingue maintenant les 2 types de message recus sur ce port (au lieu
#   de traiter systematiquement tout paquet comme un "hello") -- un
#   message FEATURES: est ecrit tel quel dans FEATURES_CACHE_PATH (meme
#   format/emplacement que l'ancien features_watcher() MQTT, aucun
#   changement cote dmd_score.sh/dmd_achievement.sh necessaire).
#
# v1 - 2026-09-08 - safe-modify - Creation. Piste UDP full (voir
#   TRANSPORT_PLAN_UDP.md, RecalBox_DMD.ino v161 MQTT_ENABLED=false,
#   marquee.sh v45/dmd_score.sh v48) : sans retain MQTT, un DMD qui
#   reboote/perd le WiFi en cours de session reste fige sur son dernier
#   etat jusqu'au prochain evenement REEL de navigation -- ce script comble
#   ce trou. Ecoute en permanence un "hello" UDP envoye par le DMD a chaque
#   connexion/reconnexion WiFi (voir sendUdpHello() cote firmware) ; a
#   chaque hello recu, relit /tmp/es_state.inf A NEUF (pas un etat mis en
#   cache) et renvoie l'etat REEL courant en UDP -- garantit que le DMD
#   rattrape la bonne position meme s'il a manque plusieurs changements
#   pendant sa coupure. Duplique volontairement (pas factorise) la logique
#   de decision Action=rungame/gamelistbrowsing deja presente en shell dans
#   marquee.sh (case start), meme motif que send_udp() duplique plutot que
#   factorise entre marquee.sh/dmd_score.sh : la logique shell est un
#   chemin eprouve depuis des mois, ne pas la restructurer pour ce
#   mecanisme pas encore valide en charge. PAS ENCORE TESTE SUR MATERIEL.
#
# ============================================
#
# Lance en arriere-plan par marquee.sh a son demarrage (processus persistant
# associe au singleton marquee -- meme cycle de vie que features_watcher(),
# voir marquee.sh v45). N'ecoute PAS les evenements ES : purement reactif au
# "hello" UDP du DMD, rien d'autre. Etat mis a jour ("resync") = meme
# format de payload que MQTT/marquee.sh ("CMD=<nom> ARG=<valeur>"), envoye
# directement au DMD par socket UDP brut (memes port/IP que send_udp() cote
# shell).

import ctypes
import os
import re
import socket
import struct
import sys
import threading
import time
import zlib

UDP_HELLO_PORT = 5006  # doit rester identique a UDP_HELLO_PORT, RecalBox_DMD.ino
DMD_UDP_PORT = 5005  # doit rester identique a UDP_CMD_PORT, RecalBox_DMD.ino
ES_STATE_PATH = "/tmp/es_state.inf"
LOG_PATH = "/recalbox/share/system/logs/dmd_udp_resync.log"
# v2 -- meme chemin/format que FEATURES_FILE dans dmd_score.sh (voir
# features_watcher()/feat_enabled()) -- ecrit tel quel, lu par dmd_score.sh
# ET dmd_achievement.sh sans aucun changement de leur cote.
FEATURES_CACHE_PATH = "/tmp/dmd_features_cache"
FEATURES_PREFIX = "FEATURES:"
GAMEGIF_DONE_PATH = "/tmp/dmd_gamegif_done"   # v21 -- pose a la reception de « GGDONE » (voir main()), lu/efface par dmd_score.sh
# v5 -- IP source reelle du DMD, apprise de chaque paquet recu sur ce port
# (hello/PING/FEATURES, peu importe le type) -- lue par marquee.sh/
# dmd_score.sh/dmd_achievement.sh au lieu de leur ancienne IP codee en dur.
DMD_IP_CACHE_PATH = "/tmp/dmd_udp_ip"
DMD_IPS_PATH = "/tmp/dmd_udp_ips"   # v20 -- tous les afficheurs annonces a cette Recalbox (un par ligne)
DMD_TARGET_TTL_S = 120              # v20 -- retrait d'un afficheur muet depuis ce delai
_dmd_targets = {}                   # v20 -- ip -> derniere reception (time.time())
# v6 -- theme Recalbox (voir changelog v6).
RECALBOX_CONF_PATH = "/recalbox/share/system/recalbox.conf"
RECALBOX_VERSION_PATH = "/recalbox/recalbox.version"   # ex. « 10.1.1 », « 11.0-patron-3.2 »
_last_theme_sent = {}  # ip du DMD -> dernier (options, theme) envoye (changement detecte sur les PING)
_scriptver_announced = set()  # v13 -- IP des DMD a qui le numero d'ensemble a deja ete annonce depuis le demarrage de ce script (1er PING)


def log(msg):
    ts = time.strftime("%H:%M:%S")
    line = f"{ts} {msg}"
    try:
        with open(LOG_PATH, "a") as f:
            f.write(line + "\n")
    except Exception:
        pass


def extract_field(content, key):
    # meme motif que extract_field() en shell (marquee.sh/dmd_score.sh) :
    # une ligne "KEY=valeur", valeur prend tout le reste de la ligne.
    m = re.search(rf"^{re.escape(key)}=(.*)$", content, re.MULTILINE)
    return m.group(1).strip() if m else ""


def normalize_rom(game_path):
    # meme motif que basename+sed dans marquee.sh (retire l'extension,
    # retire les espaces) -- pas de garantie de correspondance parfaite
    # avec normalize_system()/le detail des conventions ES, suffisant pour
    # ce mecanisme de secours (resync post-coupure, pas le chemin principal).
    base = os.path.basename(game_path)
    base = re.sub(r"\.[^.]*$", "", base)
    base = base.replace(" ", "")
    return base


def compute_current_state():
    """Relit es_state.inf A NEUF et retourne une liste de (cmd, arg) a
    envoyer -- meme decision que le case start) de marquee.sh (v17/v32/v33,
    voir son commentaire complet)."""
    try:
        with open(ES_STATE_PATH, "r", errors="replace") as f:
            content = f.read()
    except Exception as e:
        log(f"ERREUR lecture {ES_STATE_PATH}: {e}")
        return [("default", "1")]

    action = extract_field(content, "Action")
    game_path = extract_field(content, "GamePath")
    system_id = extract_field(content, "SystemId")

    if action in ("rungame", "rundemo") and game_path:
        rom = normalize_rom(game_path)
        if system_id and rom:
            return [("game", f"{system_id}/{rom}"), ("ingame", "1")]
        return [("default", "1")]

    if action in ("systembrowsing", "gamelistbrowsing") and game_path and not os.path.isdir(game_path):
        rom = normalize_rom(game_path)
        if system_id and rom:
            return [("game", f"{system_id}/{rom}")]
        return [("default", "1")]

    # v10 -- systeme affiche sans jeu (liste des systemes, ou liste de jeux dont le curseur est sur un dossier) : meme commande que la navigation en direct
    if action in ("systembrowsing", "gamelistbrowsing"):
        sysid = re.sub(r"[^A-Za-z0-9_.-]", "", system_id)
        if sysid:
            return [("system", sysid)]

    return [("default", "1")]


def write_dmd_targets():
    # v20 -- ecrit /tmp/dmd_udp_ips (best-effort), du plus recent au plus ancien.
    try:
        ips = sorted(_dmd_targets, key=lambda k: _dmd_targets[k], reverse=True)
        with open(DMD_IPS_PATH, "w") as f:
            f.write("\n".join(ips) + ("\n" if ips else ""))
    except Exception as e:
        log(f"ERREUR ecriture {DMD_IPS_PATH}: {e}")


def prune_dmd_targets():
    now = time.time()
    gone = [ip for ip, ts in _dmd_targets.items() if now - ts > DMD_TARGET_TTL_S]
    for ip in gone:
        del _dmd_targets[ip]
        log(f"afficheur {ip} retire (muet depuis plus de {DMD_TARGET_TTL_S} s)")
    if gone:
        write_dmd_targets()


def touch_dmd_target(ip, text):
    # v20 -- inscrit / rafraichit l'afficheur sur TOUT paquet recu (HELLO, FEATURES, PING). Un DMD ne contacte que les Recalbox de sa liste ; ses sondes (autres Recalbox) n'ont lieu que si sa Recalbox active est muette, et il bascule alors sur celle qui repond.
    known = ip in _dmd_targets
    _dmd_targets[ip] = time.time()
    if not known:
        log(f"afficheur {ip} inscrit (afficheurs : {', '.join(_dmd_targets)})")
        write_dmd_targets()


def update_dmd_ip_cache(ip):
    # v5 -- best-effort, appele a CHAQUE paquet recu -- voir DMD_IP_CACHE_PATH.
    try:
        with open(DMD_IP_CACHE_PATH, "w") as f:
            f.write(ip)
    except Exception as e:
        log(f"ERREUR ecriture {DMD_IP_CACHE_PATH}: {e}")


SCRIPTS_BUNDLE = 35   # hi-score : gradius/nemesis/rapheroa decodes, decodeur v11 (33 -> 35) ; hi-score : 17 tables par defaut MAME 0287 (31 -> 33) ; hi-score : dmd_hiscore_generic v10, .hi a zero ignore (29 -> 31) ; hi-score : 88 tables par defaut MAME 0287 (27 -> 29) ; hi-score : dmd_hiscore_generic v9 (25 -> 27) ; hi-score : dmd_hiscore_generic v8 (23 -> 25) ; hi-score : dmd_hiscore_generic v7 (21 -> 23) ; v28 -- version majeure de la Recalbox annoncee au DMD, CMD=rbinfo (19 -> 21) ; v27 -- alpha > stable : le stable est a 18, l'alpha passe de 17 a 19 (aucun script modifie) ; v26 -- image d'alerte RetroAchievements renvoyee a l'ouverture de la fenetre (16 -> 17) ; v25 -- dmd_achievement v10 : active la journalisation RetroArch, sans laquelle aucun succes n'etait detecte (14 -> 16) ; v24 -- renumerotation : le lot 11 avait designe deux contenus (ancien alpha et stable) ; stable = 13, alpha = 14 (12 -> 14) ; v23 -- les 6 scripts manuels trouvent le DMD tout seuls, plus d'IP fixe (11 -> 12) ; v21 -- GIFs du jeu : dmd_score v55 (panneau « gifs » de la rotation, CMD=gamegif) (10 -> 11) ; v20 -- plusieurs afficheurs par Recalbox (/tmp/dmd_udp_ips) : dmd_udp_resync v20, marquee v57, dmd_score, dmd_achievement, dmd_rbwidgets v2 (9 -> 10) ; v19 -- marquee v56 : le pont survit au bouton d'alimentation du Pi 5 en jeu (Recalbox 11 : ES termine tout son arbre de processus) -- detache d'ES (setsid), reconnexion de mosquitto_sub, DMD remis en navigation (8 -> 9) ; v18 -- nouveau script manuel « DMD Diagnostic » (CMD=diag : mode diagnostic Wi-Fi / Recalbox du DMD ; firmware 4.00, demon Pi 3.76) (7 -> 8) ; v17 -- marquee v44 : logos de jeu daphne/Singe en navigation (6 -> 7) ; v16 -- nouveaux scripts dmd_rbwidgets (widgets Recalbox challenge / recompenses / sante, UDP CMD=rbw ; firmware 3.50) (5 -> 6) ; v15 -- dmd_vpx_config v3 : ecrit l'adresse ZeDMD WiFi de Recalbox (dmd.zedmd.wifi) dans la config Visual Pinball (4 -> 5) ; v14 -- fusion mode natif / fenetre RA : dmd_achievement v9 (3 -> 4) ; a incrementer a chaque modification d'un script publie
THEME_PACKET_GAP_S = 0.5   # v9 -- ecart entre CMD=themeopt et CMD=theme
DEFAULT_THEME_FOLDER = "recalbox-next"   # valeur par defaut de emulationstation.theme.folder dans Recalbox 9/10/11


def compute_theme():
    """Theme a annoncer au DMD (chaine vide = logos par defaut).
    Regle (choix utilisateur : automatique) : dmd.logo absent ou "theme" => on suit emulationstation.theme.folder ;
    dmd.logo = autre chose (recalbox/custom) => pas de theme. Lignes commentees (; ou #) ignorees."""
    wanted = ("emulationstation.theme.folder", "dmd.logo")
    values = {}
    try:
        with open(RECALBOX_CONF_PATH, "r", errors="replace") as f:
            for line in f:
                line = line.strip()
                if not line or line[0] in ";#" or "=" not in line:
                    continue
                key, val = line.split("=", 1)
                if key.strip() in wanted:
                    values[key.strip()] = val.strip()
    except Exception as e:
        log(f"ERREUR lecture {RECALBOX_CONF_PATH}: {e}")
        return ""
    logo_mode = values.get("dmd.logo", "").lower()
    if logo_mode and logo_mode != "theme":
        return ""
    # meme assainissement que le firmware (CMD=theme) : caracteres autorises puis 31 max
    # v7 : cle absente => theme par defaut d'ES ; cle presente mais vide => rien
    folder = re.sub(r"[^A-Za-z0-9._-]", "", values.get("emulationstation.theme.folder", DEFAULT_THEME_FOLDER))[:31]
    return "" if folder in ("", ".", "..") else folder


def compute_theme_options():
    """'<langue>,<region>' a annoncer au DMD (ex. 'fr,eu'), chaine vide si recalbox.conf est illisible.
    langue = 2 premieres lettres de system.language (defaut en) ; region = emulationstation.theme.region si us/eu/jp, sinon us."""
    values = {}
    try:
        with open(RECALBOX_CONF_PATH, "r", errors="replace") as f:
            for line in f:
                line = line.strip()
                if not line or line[0] in ";#" or "=" not in line:
                    continue
                key, val = line.split("=", 1)
                if key.strip() in ("system.language", "emulationstation.theme.region"):
                    values[key.strip()] = val.strip().lower()
    except Exception as e:
        log(f"ERREUR lecture {RECALBOX_CONF_PATH}: {e}")
        return ""
    m = re.match(r"^([a-z]{2})", values.get("system.language", "en_us"))
    lang = m.group(1) if m else "en"
    region = values.get("emulationstation.theme.region", "us")
    return f"{lang},{region if region in ('us', 'eu', 'jp') else 'us'}"


def compute_rb_major():
    """Version majeure de la Recalbox (« 11 »), chaine vide si illisible (le DMD garde alors le dossier de base du theme)."""
    try:
        with open(RECALBOX_VERSION_PATH, "r", errors="replace") as f:
            m = re.match(r"\s*(\d{1,2})\b", f.read(80))
        return m.group(1) if m else ""
    except Exception as e:
        log(f"ERREUR lecture {RECALBOX_VERSION_PATH}: {e}")
        return ""


def send_theme(sock, dmd_ip, force=False):
    """Envoie CMD=rbinfo (version majeure), CMD=themeopt (langue, region) puis CMD=theme si force ou si l'un d'eux a change depuis le dernier envoi a ce DMD."""
    opts = compute_theme_options()
    theme = compute_theme()
    major = compute_rb_major()
    state = (opts, theme, major)
    changed = _last_theme_sent.get(dmd_ip) != state
    if force or changed:
        if major:
            send_udp(sock, dmd_ip, "rbinfo", major)       # AVANT themeopt / theme : le DMD la memorise, la selection se fait a leur reception
            time.sleep(THEME_PACKET_GAP_S)                # un firmware ancien prend rbinfo pour « le » paquet du passage : meme ecart que v9
        if opts:
            send_udp(sock, dmd_ip, "themeopt", opts)      # AVANT le theme : une seule selection cote DMD
            time.sleep(THEME_PACKET_GAP_S)                # v9 : jamais 2 paquets dans le meme passage de la boucle de reception du DMD (un seul est retenu)
        send_udp(sock, dmd_ip, "theme", theme)
        if changed:
            log(f"theme pour {dmd_ip}: {theme or '(defaut)'} ; langue/region: {opts or '(inconnues)'} ; Recalbox {major or '?'}")
        _last_theme_sent[dmd_ip] = state


def send_udp(sock, dmd_ip, cmd, arg):
    payload = f"CMD={cmd} ARG={arg}".encode("utf-8", "replace")
    sock.sendto(payload, (dmd_ip, DMD_UDP_PORT))


# v26 -- copie de l'image qu'ES envoie aux DMD (voir l'en-tete). 128x32 = 128 zones de 8x4 pixels.
ZEDMD_PORT = 3333
ZEDMD_SYNC = b"ZeDMD"
RA_RECENT_S = 3.0              # une image plus ancienne que l'ordre d'ouverture de plus de 3 s n'est pas renvoyee
RA_RESEND_AT_S = (0.35, 1.2)   # le DMD ouvre sa socket a la reception de l'ordre ; 2e envoi au cas ou


class RaMirror:
    def __init__(self):
        self.screens = {}   # ip -> {"zones": {n: 64 octets RGB565}, "t": derniere image, "rest": fin de datagramme en attente, "rt": sa date}
        self.lock = threading.Lock()
        self.out = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.out.bind(("0.0.0.0", 0))
        self.out_port = self.out.getsockname()[1]   # nos propres renvois ne sont pas relus

    def screen(self, ip):
        return self.screens.setdefault(ip, {"zones": {}, "t": 0.0, "rest": b"", "rt": 0.0})

    def feed(self, ip, data):
        scr = self.screen(ip)
        now = time.time()
        if scr["rest"] and now - scr["rt"] < 0.3 and not data.startswith((b"FRAME", ZEDMD_SYNC)):
            data = scr["rest"] + data
        scr["rest"] = b""
        pos = data.find(ZEDMD_SYNC)
        while pos >= 0:
            if pos + 9 > len(data):
                break
            cmd, size, comp = struct.unpack(">BHB", data[pos + 5:pos + 9])
            end = pos + 9 + size
            if end > len(data):   # message coupe : la suite arrive dans le datagramme suivant
                scr["rest"], scr["rt"] = data[pos:], now
                break
            payload = data[pos + 9:end]
            if cmd == 10:
                with self.lock:
                    scr["zones"].clear()
                    scr["t"] = 0.0
            elif cmd in (4, 5):
                if comp:
                    payload = zlib.decompressobj().decompress(payload, 65536)
                self.store(scr, payload, cmd == 5, now)
            pos = data.find(ZEDMD_SYNC, end)

    def store(self, scr, payload, rgb565, now):
        size = 64 if rgb565 else 96
        pos = 0
        with self.lock:
            while pos < len(payload):
                n = payload[pos]
                pos += 1
                if n >= 128:      # zone effacee
                    scr["zones"].pop(n - 128, None)
                else:
                    if pos + size > len(payload):
                        break
                    z = payload[pos:pos + size]
                    pos += size
                    if not rgb565:
                        z = b"".join(struct.pack("<H", ((z[i] >> 3) << 11) | ((z[i + 1] >> 2) << 5) | (z[i + 2] >> 3)) for i in range(0, 96, 3))
                    scr["zones"][n] = z
                scr["t"] = now

    def message(self, cmd, payload=b""):
        data = zlib.compress(payload) if payload else b""
        return ZEDMD_SYNC + struct.pack(">BHB", cmd, len(data), 1 if payload else 0) + data

    def resend(self, ip, asked):
        scr = self.screen(ip)
        with self.lock:
            if scr["t"] == 0.0 or scr["t"] < asked - RA_RECENT_S:
                return False
            zones = [bytes([n]) + scr["zones"].get(n, bytes(64)) for n in range(128)]
        for i in range(0, 128, 16):   # 1040 octets par message : sous le tampon de decompression de l'ESP32 (2048)
            self.out.sendto(self.message(5, b"".join(zones[i:i + 16])), (ip, ZEDMD_PORT))
            time.sleep(0.012)
        self.out.sendto(self.message(6), (ip, ZEDMD_PORT))
        return True

    def replay(self, ip, asked):
        sent = 0
        try:
            for delay in RA_RESEND_AT_S:
                time.sleep(max(0.0, asked + delay - time.time()))
                sent += 1 if self.resend(ip, asked) else 0
            log(f"ra_window vers {ip} : " + (f"image complete renvoyee {sent} fois" if sent else "aucune image recente d'ES a renvoyer"))
        except Exception as e:
            log(f"ERREUR renvoi de l'image vers {ip}: {e}")

    def open_sniffer(self):
        s = socket.socket(socket.AF_PACKET, socket.SOCK_DGRAM, socket.htons(3))
        # filtre noyau : seuls les paquets IPv4 / UDP vers 3333 (images) ou 5005 (commandes aux DMD) remontent au script
        prog = [(0x30, 0, 0, 0), (0x54, 0, 0, 0xF0), (0x15, 0, 9, 0x40), (0x30, 0, 0, 9), (0x15, 0, 7, 17), (0x28, 0, 0, 6),
                (0x45, 5, 0, 0x1FFF), (0xB1, 0, 0, 0), (0x48, 0, 0, 2), (0x15, 1, 0, ZEDMD_PORT), (0x15, 0, 1, DMD_UDP_PORT),
                (0x06, 0, 0, 0xFFFF), (0x06, 0, 0, 0)]
        buf = ctypes.create_string_buffer(b"".join(struct.pack("HBBI", *ins) for ins in prog))
        s.setsockopt(socket.SOL_SOCKET, 26, struct.pack("HP", len(prog), ctypes.addressof(buf)))   # SO_ATTACH_FILTER
        return s

    def run(self):
        try:
            sniffer = self.open_sniffer()
        except Exception as e:
            log(f"image d'alerte RetroAchievements : ecoute reseau impossible ({e})")
            return
        log("image d'alerte RetroAchievements : ecoute des envois vers les DMD active")
        while True:
            try:
                d, a = sniffer.recvfrom(65535)
                if a[2] != 4 or len(d) < 28 or d[0] >> 4 != 4 or d[9] != 17:   # 4 = paquet SORTANT de la Recalbox
                    continue
                h = (d[0] & 15) * 4
                sport, dport, ulen = struct.unpack("!HHH", d[h:h + 6])
                ip = socket.inet_ntoa(d[16:20])
                data = d[h + 8:h + ulen]
                if dport == ZEDMD_PORT and sport != self.out_port:
                    self.feed(ip, data)
                elif dport == DMD_UDP_PORT and data.startswith(b"CMD=ra_window"):
                    threading.Thread(target=self.replay, args=(ip, time.time()), daemon=True).start()
            except Exception as e:
                log(f"ERREUR ecoute des images: {e}")
                time.sleep(1)


def main():
    threading.Thread(target=RaMirror().run, daemon=True).start()   # v26
    listen_sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    listen_sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    listen_sock.bind(("0.0.0.0", UDP_HELLO_PORT))
    listen_sock.settimeout(30)   # v20 -- purge periodique des afficheurs muets
    try:
        os.remove(DMD_IPS_PATH)   # v20 -- liste vide au demarrage (reconstruite par les annonces)
    except OSError:
        pass
    send_sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    log(f"demarre, ecoute UDP {UDP_HELLO_PORT}, repond a l'IP source de chaque paquet recu")

    while True:
        try:
            data, addr = listen_sock.recvfrom(1024)   # v21 : 256 -> 1024 (le message FEATURES fait ~275 octets depuis game_gifs / game_gif_count : a 256 il etait tronque, queue perdue)
        except socket.timeout:
            prune_dmd_targets()   # v20 -- retrait des afficheurs muets
            continue
        except Exception as e:
            log(f"ERREUR recvfrom: {e}")
            time.sleep(1)
            continue

        # v5 -- apprend l'IP reelle du DMD de CHAQUE paquet recu, peu importe
        # son type -- voir DMD_IP_CACHE_PATH.
        update_dmd_ip_cache(addr[0])
        text_head = data.decode("utf-8", "replace")
        touch_dmd_target(addr[0], text_head)   # v20
        prune_dmd_targets()

        # v2 -- distingue desormais 2 types de message sur ce port (avant,
        # v1 traitait TOUT paquet comme un "hello") :
        # - "FEATURES:<...>" : reglages hi-score/info/description/RA, ecrits
        #   tels quels dans FEATURES_CACHE_PATH (voir sa declaration).
        # - tout le reste (typiquement "HELLO") : comportement v1 inchange,
        #   resync de l'etat de navigation courant.
        text = data.decode("utf-8", "replace")
        # v3 -- ping/pong dedie, voir changelog v3 -- reponse immediate,
        # brute (pas via send_udp(), qui formate en "CMD=.../ARG=...").
        if text == "PING":
            send_sock.sendto(b"PONG", (addr[0], DMD_UDP_PORT))
            send_theme(send_sock, addr[0])  # v6 -- pris en compte si le theme a change (<= 15 s)
            if addr[0] not in _scriptver_announced:   # v13 -- 1er PING apres le demarrage de ce script : le DMD n'a peut-etre jamais recu le numero (voir l'en-tete)
                send_udp(send_sock, addr[0], "scriptver", str(SCRIPTS_BUNDLE))
                _scriptver_announced.add(addr[0])
            continue
        if text == "GGDONE":   # v21 -- le DMD a fini de jouer les GIFs du jeu demandes (CMD=gamegif) : leve le drapeau attendu par le panneau « gifs » de dmd_score
            try:
                with open(GAMEGIF_DONE_PATH, "w") as f:
                    f.write("1\n")
            except Exception as e:
                log(f"ERREUR ecriture {GAMEGIF_DONE_PATH}: {e}")
            continue
        if text.startswith(FEATURES_PREFIX):
            payload = text[len(FEATURES_PREFIX):]
            try:
                with open(FEATURES_CACHE_PATH, "w") as f:
                    f.write(payload + "\n")
                log(f"features de {addr[0]} -> cache mis a jour: {payload}")
            except Exception as e:
                log(f"ERREUR ecriture {FEATURES_CACHE_PATH}: {e}")
            send_udp(send_sock, addr[0], "scriptver", str(SCRIPTS_BUNDLE))   # v13 -- le DMD renvoie FEATURES des que la Recalbox repond a nouveau apres une coupure
            continue

        send_udp(send_sock, addr[0], "scriptver", str(SCRIPTS_BUNDLE))  # v11 -- version des scripts, lue par la page web du DMD et le toolkit
        send_theme(send_sock, addr[0], force=True)  # v6 -- AVANT la resync : le logo systeme qui suit utilise deja le theme
        cmds = compute_current_state()
        log(f"hello de {addr[0]} -> resync {cmds}")
        for cmd, arg in cmds:
            send_udp(send_sock, addr[0], cmd, arg)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit(0)
