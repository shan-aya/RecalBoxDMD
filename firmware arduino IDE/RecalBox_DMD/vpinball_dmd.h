// ============================================
// vpinball_dmd.h — Phase 2 integration vpinball/libdmdutil
//
// safe-modify — Historique des modifications
// ============================================
// Version actuelle : v21 (l'en-tete listait encore v1 ; les v2-v7 sont decrites
// a leurs emplacements dans le fichier et dans DECISIONS.md)
//
// v21 - 2026-10-11 - safe-modify - CAUSE PROBABLE du blocage de reception : WiFiUDP::parsePacket() (ioctl FIONREAD) ne consomme jamais un datagramme VIDE ; il reste en tete de la file lwIP et bloque tous les suivants jusqu'a la recreation du socket (le filet v20 debloquait apres 12 s : demarrage tres lent de la table, retour marquee lent). Remplace par un socket BSD (classe VpUdp : recvfrom non bloquant, datagrammes vides retires et comptes dans /nstat.emptyDropped). Filet de recreation du socket porte de 12 s a 30 s.
// v20 - 2026-10-11 - safe-modify - Le flush() de la v19 n'a PAS suffi (mesure : truncated=0, et les paquets d'essai envoyes depuis le PC n'etaient toujours pas recus apres les premiers paquets de VPX) : la reception du port 3333 se bloque, cause exacte encore inconnue (le serveur web et loop() tournent). Diagnostic ajoute a /nstat (parseCalls, parseHits, lastParse, rebinds) et FILET : si aucun datagramme n'est lu pendant 12 s en mode natif, le socket est recree (stop + begin) ; la ligne « [VPINBALL] aucun datagramme depuis 12 s : socket recree » dit si cela debloque.
//
// v19 - 2026-10-11 - safe-modify - BUG REEL probable du flux ZeDMD fige (test Visual Pinball sur DMD2, mesure par GET /nstat) : apres ~10 paquets d'une table, plus aucun paquet n'etait recu (meme des paquets d'essai envoyes depuis le PC) alors que la pile web repondait. WiFiUDP::parsePacket() renvoie 0 tant que le datagramme precedent n'a pas ete lu EN ENTIER (rx_buffer) : un datagramme plus grand que le tampon de reception (1500 o) laissait un reste et bloquait la reception pour toujours. -> flush() apres chaque lecture (le reste d'un message trop grand est perdu, le flux repart) ; compteur « truncated » dans /nstat ; GET /nstat (etat du flux sans redemarrer le DMD).
//
// v18 - 2026-10-11 - safe-modify - MODE NATIF, retours du test Visual Pinball : (1) la derniere image n'est sauvegardee que pendant la NAVIGATION (g_nativeInGame, pose par CMD=ingame) ; (2) NOUVEAU CLIENT = (IP, port source UDP) different : l'ecran est efface (le nouveau client part d'une base noire et n'envoie que les zones modifiees) ; la copie restauree au boot n'est conservee que si le 1er client est celui qui l'a produite (IP:port ajoutes en pied du fichier, 8 octets) ; coupe-circuit si le port change sans cesse ; (3) le message de la page web ne suspend le flux d'ES que 15 s.
//
// v17 - 2026-10-11 - safe-modify - MODE NATIF : la derniere image n'est plus sauvegardee que lorsqu'elle est STABLE (2 s sans changement) ; plus de sauvegarde periodique pendant une animation (retour du test Visual Pinball : un redemarrage laissait des zones perimees sous le score).
//
// v16 - 2026-10-11 - safe-modify - MODE NATIF : les messages de la page web (« WEB DMD CONFIG » + IP, « Enregistrement »...) s'affichent de nouveau (retour utilisateur apres la v251 qui les supprimait) : webDmdPause() efface la dalle et affiche le message, nativeOverlayActive suspend le DESSIN des trames d'ES (decodees dans nativeShadow), nativeRepaintFromShadow() redessine l'image d'ES a la reprise (webDmdResume) ou apres 120 s.
//
// v15 - 2026-10-11 - safe-modify - MODE NATIF : DERNIERE IMAGE CONSERVEE (essai demande par l'utilisateur : « au boot en mode natif l'ecran reste vide tant qu'on ne change pas de systeme ») : copie RGB565 de la dalle (nativeShadow, 8 Ko, tenue a jour par vpinballRenderZone / clear), ecrite dans /native_last.raw565 apres 2 s sans changement ou toutes les 30 s pendant une animation (nativeSnapService, appelee par pollVpinballUdp), relue et affichee au boot natif (nativeSnapRestore) ; le 1er clear « avant le flux » est saute quand une image a ete restauree. A REVERTER si le test est mauvais.
//
// v14e - 2026-10-04 - TAS : a l'ouverture d'une fenetre / partie vpinball le tas libre n'est que de ~12 Ko (mesure) ; 6 Ko de tampons + la file lwIP du flux ont fait planter la playlist (abort dans fopen). Les 3 tampons
//   EMPRUNTENT desormais raw565FullBuf (8 192 o, deja alloue par le pipeline logos/GIF et RELU depuis la SD a chaque dessin : son contenu n'est jamais conserve) -> 0 octet de tas supplementaire. Le pipeline etant suspendu
//   des le 1er paquet accepte, personne d'autre n'ecrit dedans pendant l'affichage. Repli : malloc si raw565FullBuf n'existe pas encore.
// v14d - 2026-10-04 - COHABITATION Pinball + fenetre RA (idee utilisateur : VPX n'a pas de RetroAchievements, donc les deux usages ne se chevauchent jamais) : avec l'option fenetre RA, le flux UDP 3333 n'est accepte que
//   (a) pendant une fenetre RA (alerte rendue par ES) ou (b) pendant une partie vpinball ANNONCEE par la Recalbox (« CMD=game ARG=vpinball/... » = contexte ouvert ; ferme par vpinball_end ou par toute autre commande
//   game/system/default). La socket 3333 et les tampons ne sont ouverts que dans ces deux cas (tas). Sans l'option fenetre RA : comportement Pinball d'origine (ecoute permanente, tout paquet valide entre en mode).
// v14c - 2026-10-04 - 2e cause du plantage (mesure : tas 13,6 Ko -> 5,4 Ko des que le flux d'ES arrive, meme sans tampons) : la FILE D'ATTENTE lwIP de la socket 3333 accumule les datagrammes non lus (~1,4 Ko chacun).
//   En mode fenetre RA la socket n'est donc ouverte QUE pendant la fenetre (begin() a l'ouverture, stop() a la fermeture) ; hors fenetre ES recoit un « port inaccessible » et le tas reste intact.
// v14b - 2026-10-04 - BUG REEL (test materiel DMD1 : abort() dans fopen() de la playlist, tas a 5,5 Ko) : les 3 tampons de reception (1500 + 2048 + 2400 octets) etaient alloues en permanence des le boot meme pour la
//   seule fenetre RA -> le tas, deja tres juste, ne permettait plus d'ouvrir un fichier. En mode fenetre RA les tampons ne sont alloues QU'A L'OUVERTURE de la fenetre (echec = fenetre ignoree, aucun plantage)
//   et liberes a sa fermeture ; hors fenetre les datagrammes d'ES sont jetes sans tampon (parsePacket + flush).
// v14 - 2026-10-04 - safe-modify - FENETRE RA (prototype, option feat_ra_window) : en mode NORMAL (ni Pinball ni natif) l'ecoute UDP 3333 est ouverte mais les trames d'ES sont IGNOREES, sauf pendant une fenetre
//   ouverte par « CMD=ra_window ARG=<ms> » (envoyee par dmd_achievement a chaque succes debloque) : la trame d'ES (badge + titre + points) passe alors par le meme chemin que le mode Pinball, puis le DMD reprend
//   son affichage normal (webDmdResume) a la fin de la fenetre. Compteur de trames ignorees journalise ([RAWIN]).
// v13 - 2026-10-02 - safe-modify - CLEAR SCREEN avant de laisser la main au flux ZeDMD (retour utilisateur : des restes de l'affichage de boot restaient en fond du DMD, le flux ZeDMD ne redessinant que les zones modifiees) : (1) enterVpinballModeFromBoot() efface l'ecran ; (2) en mode Recalbox natif, effacement UNIQUE juste avant le 1er paquet ZeDMD valide traite.
// v12 - 2026-10-02 - safe-modify - MODE RECALBOX NATIF (recalboxNativeMode, config.ini recalbox_native_mode, option du menu web) : ecoute UDP ouverte meme sans feat_vpinball_dmd, PAS de sortie du mode sur silence (VPINBALL_MODE_TIMEOUT_MS ignore) et PAS de sortie sur CMD=vpinball_end -- l'ecran appartient en permanence au flux ZeDMD de la Recalbox (ES/libdmdutil).
// v11 - 2026-09-20 - safe-modify - BUG REEL CORRIGE : REASSEMBLAGE des messages ZeDMD coupes entre 2 datagrammes (voir vpinballCarryBuf). Cause des fonds
// colores en surimpression / textes absents sur les tables colorisees (Serum). Stats : recolles / perdus.
//
// v10 - 2026-09-20 - safe-modify - Stats : + commandes Render (6), Clear (10), zones videes (idx>=128), flux RGB565/RGB888 recus -- pour comprendre
// pourquoi des fonds colorises (Serum) ne se rafraichiraient pas correctement (le firmware dessine chaque zone tout de suite, sans double tampon).
//
// v9 - 2026-09-20 - safe-modify - Mesures du mode Pinball : ligne [VPINBALL] stats toutes
// les 5 s (paquets, zones, octets, erreurs inflate, datagrammes tronques, temps
// de traitement max, intervalle max entre 2 passages de boucle, RSSI, heap) --
// diagnostic d'un affichage glitche/lent/surimprime constate sur la table Diner.
// Aucun changement de comportement d'affichage.
//
// v8 - 2026-09-20 - safe-modify - Exploration tables "score seul" : une
// commande ZeDMD non geree (default de vpinballHandleCommand) est desormais
// loggee une fois par valeur (cmd/size/compressee) au lieu d'etre ignoree
// silencieusement. Aucun changement de comportement d'affichage.
//
// v1 - 2026-09-16 - safe-modify - Canal de donnees ZeDMD-WiFi (voir
// DECISIONS.md "Nouveau chantier -- integration vpinball", worktree
// dev/vpinball-integration, Phase 1 = web_config.h::handleVpinballHandshake).
// Ecoute UDP sur VPINBALL_DMD_UDP_PORT, decode le protocole binaire ZeDMD
// (sync "ZeDMD" + header 4o + payload optionnellement compresse zlib/miniz)
// et affiche les zones recues via drawPixel(). Format verifie dans 2 sources
// reelles : generateur ZeDMD (main.cpp::HandleData(), PPUC/ZeDMD) et
// consommateur libzedmd (utilise par libdmdutil/Visual Pinball Standalone).
//
// Hypothese de simplification actee (a re-verifier si le decodage semble
// incorrect en test reel) : un paquet UDP contient un ou plusieurs MESSAGES
// COMPLETS (jamais un message coupe entre 2 paquets) -- HandleUdpPacket() de
// ZeDMD lui-meme appelle HandleData() avec un packet.data()/packet.length()
// complet, sans etat de fragmentation persistant entre paquets UDP distincts
// (contrairement au chemin TCP, qui lui accumule un flux). Simplifie
// enormement l'implementation (pas de machine a etats inter-paquets a
// maintenir) au prix de cette hypothese, raisonnable pour de l'UDP.
//
// N'est actif QUE si featVpinballDmd est active (config.ini) -- voir
// setupVpinballDmd()/pollVpinballUdp(), appeles depuis RecalBox_DMD.ino
// uniquement sous garde du flag.
//
// Decompression : PAS de copie vendoree de miniz ici -- la bibliotheque
// pngle (deja utilisee par ce firmware pour le PNG) embarque SA PROPRE
// copie complete de miniz.c, deja compilee et liee dans le binaire final.
// Une 2e copie provoque un conflit d'edition de liens ("multiple
// definition of mz_adler32/tinfl_decompress/...", constate en compilant).
// Fix : ne PAS recompiler miniz, juste declarer le PROTOTYPE des symboles
// bas niveau deja presents dans le binaire et les appeler directement --
// aucune redefinition, juste un appel a des symboles existants.
//
// v3 - 2026-09-17 - safe-modify - API BAS NIVEAU au lieu du wrapper
// tinfl_decompress_mem_to_mem() : ce wrapper declare son `tinfl_decompressor
// decomp;` en variable LOCALE (donc sur la pile de loopTask), cause d'un
// vrai crash reproduit en test materiel ("Stack canary watchpoint
// triggered (loopTask)", voir DECISIONS.md) des le premier paquet
// COMPRESSE recu depuis un vrai client vpinball/libdmdutil -- decouvert
// crucial en Phase 3 (test reel avec la table Batman sur RB2) : le vrai
// client envoie ses zones EXCLUSIVEMENT compressees (compressed=1 sur 100%
// des trames cmd=4/5 observees), contrairement a notre script de test
// Phase 2 qui envoyait du non-compresse -- la compression n'est donc PAS
// un cas marginal a ignorer, elle est indispensable pour tout affichage
// reel. Correction de la documentation d'alors : la structure
// tinfl_decompressor ne fait PAS 32 Ko comme documente au moment du crash
// (confusion avec `inflate_state::m_dict[TINFL_LZ_DICT_SIZE]`, une AUTRE
// structure, propre a l'API haut niveau mz_inflate*() jamais utilisee ici)
// -- lecture directe de pngle/src/miniz.c (struct tinfl_decompressor_tag,
// ~ligne 769) donne une taille reelle d'environ 11 Ko (3 tables de Huffman
// de ~3,4 Ko chacune + une poignee de champs scalaires), toujours bien
// trop pour une variable locale a cette profondeur d'appel mais permettant
// un fix simple : la meme structure declaree en variable GLOBALE/statique
// (donc en BSS, jamais sur la pile) suffit. tinfl_decompress() (la
// fonction coeur, deja liee via pngle, appelee EN INTERNE par le wrapper)
// est utilisable directement de la meme facon que tinfl_decompress_mem_to_mem
// le fait lui-meme (memes 2 flags, meme pOut_buf_start==pOut_buf_next) --
// tinfl_init() n'est qu'une macro amont (`r->m_state = 0`), reproduite ici
// a l'identique (pas de symbole a lier, juste une ecriture de champ).
// Definitions (struct/enums) copiees verbatim depuis pngle/src/miniz.c
// (lignes ~688-776) -- types mz_uintNN remplaces par les uintNN_t
// standard strictement equivalents (memes tailles), layout memoire
// identique donc compatible avec le tinfl_decompress() deja compile.
// v4 - 2026-09-19 - safe-modify - MODE PINBALL SANS REBOOT. Le decompresseur
// miniz/tinfl (etat de ~11 Ko, un seul bloc contigu) est REMPLACE par
// mini_inflate.h (~2 Ko de pile, aucune allocation) : impossible d'allouer
// 11 Ko d'un bloc en regime etabli (heap fragmente, maxalloc 4,6 Ko mesure
// sur DMD2), d'ou le reboot dedie a chaque lancement de table des v5-v7.
// Il ne reste que 2 buffers (reception 1500 o + sortie decompressee 2048 o)
// alloues UNE FOIS au demarrage (voir setupVpinballDmd(), quand le heap est
// encore sain) ; le 1er paquet ZeDMD valide bascule en mode vpinball EN PLACE
// (le pipeline GIF/playlist est simplement suspendu), sans perdre ce paquet,
// et le silence prolonge reprend l'affichage normal via webDmdResume() (hello
// UDP + resynchronisation depuis la Recalbox). Historique du reboot dedie
// (force_vpinball_boot, boot cible g_bootForVpinball) : conserve comme REPLI
// si l'allocation des 2 buffers echoue au demarrage (heap anormalement bas).
#define VPINBALL_DMD_RECV_BUF_SIZE 1500
#define VPINBALL_DMD_DECOMP_BUF_SIZE 2048
static uint8_t *vpinballRecvBuf = nullptr;
static uint8_t *vpinballDecompBuf = nullptr;

bool vpinballModeActive = false;
// v14 -- fenetre RA : voir l'en-tete. raWindowUntilMs = fin de la fenetre ouverte par CMD=ra_window ; raWindowActive = le mode d'affichage ES a ete ouvert PAR la fenetre (donc a refermer avec elle).
unsigned long raWindowUntilMs = 0;
bool raWindowActive = false;
static uint32_t raWindowDropped = 0;            // trames ES ignorees depuis le dernier journal (fenetre fermee)
static unsigned long raWindowDroppedLogMs = 0;
static inline bool raWindowGateMode() { return featRaWindow && !recalboxNativeMode; }   // v14d -- n'exclut plus Pinball : voir le contexte vpinball
bool g_pinballContext = false;   // v14d -- la Recalbox a annonce une partie vpinball (CMD=game ARG=vpinball/...)
// Appelee a la reception de CMD=game / system / default (RecalBox_DMD.ino, boucle de vidage UDP) : met a jour le contexte vpinball.
static void raNoteGameCommand(const char *pkt)
{
  if (!featRaWindow) return;
  const bool pin = featVpinballDmd && (strstr(pkt, "ARG=vpinball") != nullptr);
  if (pin != g_pinballContext)
  {
    g_pinballContext = pin;
    Serial.println(pin ? "[RAWIN] contexte vpinball ouvert (partie annoncee par la Recalbox)" : "[RAWIN] contexte vpinball ferme");
  }
}
static inline bool raWindowOpen() { return (long)(raWindowUntilMs - millis()) > 0; }
static unsigned long vpinballLastPacketMs = 0;
static uint32_t vpinballPktTotal = 0; // diagnostic
static uint32_t vpinballStatZonesAll = 0; // v19 -- zones dessinees depuis le boot (GET /nstat)
static uint32_t vpinballParseCalls = 0, vpinballParseHits = 0, vpinballRebinds = 0;   // v20 -- diagnostic de reception (GET /nstat)
static int vpinballLastParse = 0;
static unsigned long vpinballParseOkMs = 0, vpinballRebindMs = 0;
static uint32_t vpinballStatTruncAll = 0; // v19 -- datagrammes plus grands que le tampon de reception depuis le boot (GET /nstat)
#define VPINBALL_MODE_TIMEOUT_MS 5000

// v15 -- MODE NATIF : derniere image affichee (retour utilisateur 2026-10-11 : « au boot en mode natif l'ecran reste vide tant qu'on ne change pas de systeme »). EmulationStation n'envoie une
// image qu'a chaque evenement (et libzedmd n'envoie que les zones modifiees par rapport a SA derniere image) : un DMD qui demarre n'a rien a afficher. On garde donc une copie RGB565 de ce que
// la dalle montre (8 Ko, allouee une fois au boot natif), sauvegardee sur la SD apres 2 s sans changement (ou toutes les 30 s pendant une animation) et reaffichee au boot suivant.
#define NATIVE_SNAP_PATH "/native_last.raw565"
static uint16_t *nativeShadow = nullptr;
static bool nativeShadowDirty = false;
static bool nativeSnapRestored = false;
// v18 -- SESSION cliente : libzedmd n'envoie que les zones modifiees par rapport a SA derniere image. Un NOUVEAU client (VPX qui prend la main quand ES libere l'ecran, ES qui rouvre le DMD)
// part d'une base noire : l'image precedente (copie restauree ou dessin du client d'avant) doit etre effacee, sinon les zones qu'il ne renvoie pas restent perimees (« disp ver » sous les
// animations). Un client = (IP, port source UDP) ; la copie restauree au boot n'est conservee que si le 1er client est celui qui l'a produite (meme IP:port, memorise dans le fichier).
bool g_nativeInGame = false;                     // v18 -- « en jeu » (CMD=ingame 1/0 de la Recalbox) : la derniere image n'est sauvegardee QUE pendant la navigation (retour utilisateur)
static bool nativeSessKnown = false;
static uint32_t nativeSessIp = 0;
static uint16_t nativeSessPort = 0;
static uint32_t nativeSavedSessIp = 0;
static uint16_t nativeSavedSessPort = 0;
static uint8_t nativeSessChanges = 0;            // garde-fou : si le « port source » change a chaque paquet, la detection est coupee (pas de scintillement)
static unsigned long nativeSessWindowMs = 0;
static bool nativeSessDisabled = false;
static unsigned long nativeShadowChangeMs = 0;
static unsigned long nativeShadowSavedMs = 0;
static void nativeSnapRestore();

// Repli : 1er paquet en mode NORMAL sans buffers alloues -> reboot cible vers
// le mode vpinball (mecanisme v7, force_vpinball_boot dans config.ini).
static void triggerVpinballBootReboot()
{
  Serial.println("[VPINBALL] buffers absents -- repli : reboot cible vers le mode vpinball");
  writeConfigFlag("force_vpinball_boot", "1");
  if (display) showMessage("VPINBALL", "Detecte...", display->color565(255, 165, 0));
  delay(100);
  rbRestart("vpinba:194");
}

// Boot cible (repli) : les buffers existent deja (setupVpinballDmd()), il ne
// reste qu'a activer le mode.
static void enterVpinballModeFromBoot()
{
  if (!vpinballRecvBuf || !vpinballDecompBuf)
  {
    Serial.println("[VPINBALL] boot cible : buffers absents -- mode vpinball non active");
    return;
  }
  vpinballModeActive = true;
  vpinballLastPacketMs = millis();
  if (display) display->clearScreen(); // v13 -- plus de restes du boot en fond du flux ZeDMD
  if (recalboxNativeMode) nativeSnapRestore();   // v15 -- reaffiche la derniere image d'ES
  Serial.println("[VPINBALL] mode actif (boot cible)");
}

// Bascule EN PLACE (sans reboot) au 1er paquet ZeDMD valide.
static void enterVpinballModeInPlace()
{
  g_nativeReleased = false;   // v385 : le flux d'ES est de retour
  vpinballModeActive = true;
  vpinballLastPacketMs = millis();
  if (display) display->clearScreen();
  Serial.println("[VPINBALL] mode actif (en place, sans reboot) -- pipeline GIF/playlist suspendu");
}

// v5 -- sortie IMMEDIATE demandee par la Recalbox (marquee.sh envoie
// "CMD=vpinball_end" a l'evenement ES endgame d'une table vpinball) : le mode
// est desactive sans webDmdResume() -- les commandes que marquee.sh envoie
// juste apres (ingame 0, system vpinball) restaurent l'affichage normal.
// Fenetre de 3 s pendant laquelle un paquet ZeDMD retardataire (le client
// peut envoyer un dernier "clear" en quittant) ne re-declenche pas le mode.
static unsigned long vpinballNoEnterUntilMs = 0;
void vpinballExitFromRecalbox()
{
  g_pinballContext = false;   // v14d
  if (recalboxNativeMode) return; // v12 -- mode natif : l'ecran reste au flux Recalbox en permanence
  if (!vpinballModeActive) return;
  vpinballModeActive = false;
  vpinballNoEnterUntilMs = millis() + 3000;
  if (display) { display->clearScreen(); display->setBrightness8(screenBrightness); } // le flux ZeDMD peut avoir change la luminosite (cmd 22)
  Serial.println("[VPINBALL] fin de partie (Recalbox) -- retour immediat a l'affichage normal");
}

// Sortie par TIMEOUT (silence prolonge, le protocole ZeDMD n'a pas de signal
// explicite de fin de partie) : reprend l'affichage normal SANS reboot.
static void exitVpinballMode()
{
  if (!vpinballModeActive) return;
  Serial.println("[VPINBALL] timeout -- retour a l'affichage normal (sans reboot)");
  vpinballModeActive = false;
  raWindowActive = false;   // v14
  if (display) { display->clearScreen(); display->setBrightness8(screenBrightness); } // voir vpinballExitFromRecalbox()
  webDmdResume();
}

// v17 - 2026-10-24 - MODE NATIF : sortie quand la Recalbox est ETEINTE ou HORS LIGNE (« CMD=rb_shutdown » envoye par marquee.sh v55 a l'evenement shutdown, ou 2 PING sans PONG).
// Avant, l'ecran restait indefiniment sur la derniere image d'ES (v12 : aucune sortie en mode natif). Fenetre de 5 s pendant laquelle les dernieres images d'ES qui s'eteint
// ne rouvrent pas le mode ; le flux d'ES le rouvre normalement ensuite (1er paquet valide).
void vpinballReleaseNative()
{
  if (!recalboxNativeMode || !vpinballModeActive) return;
  vpinballModeActive = false;
  g_nativeReleased = true;   // v385 : webDmdResume() reprend alors la playlist au lieu de rouvrir le mode natif
  g_lastUdpSeenMs = 0;       // v386 : la Recalbox n'a plus donne signe de vie ; sinon webDmdResume() la croit joignable (paquet < 2 pings) et affiche « RecalBox connectee » avant la playlist
  vpinballNoEnterUntilMs = millis() + 5000;
  raWindowActive = false;
  if (display) { display->clearScreen(); display->setBrightness8(screenBrightness); }
  Serial.println("[VPINBALL] Recalbox eteinte / hors ligne -- l'ecran revient a la playlist (mode natif)");
  webDmdResume();
}

// Geometrie des zones -- formule identique a ZeDMD (panel.h), verifiee sur
// notre panneau 128x32 : 16 zones/ligne x 8 lignes = 128 zones de 8x4 px.
#define VPINBALL_DMD_ZONE_WIDTH    (VPINBALL_DMD_TOTAL_WIDTH / 16)
#define VPINBALL_DMD_ZONE_HEIGHT   (VPINBALL_DMD_TOTAL_HEIGHT / 8)
#define VPINBALL_DMD_ZONES_PER_ROW (VPINBALL_DMD_TOTAL_WIDTH / VPINBALL_DMD_ZONE_WIDTH)
#define VPINBALL_DMD_NUM_ZONES     (VPINBALL_DMD_ZONES_PER_ROW * (VPINBALL_DMD_TOTAL_HEIGHT / VPINBALL_DMD_ZONE_HEIGHT))
#define VPINBALL_DMD_ZONE_SIZE_888 (VPINBALL_DMD_ZONE_WIDTH * VPINBALL_DMD_ZONE_HEIGHT * 3)
#define VPINBALL_DMD_ZONE_SIZE_565 (VPINBALL_DMD_ZONE_WIDTH * VPINBALL_DMD_ZONE_HEIGHT * 2)

// Taille max d'un paquet UDP recu (marge sous la MTU Ethernet/WiFi usuelle).
// (VPINBALL_DMD_RECV_BUF_SIZE = 1500, defini plus haut.)
// v2 - 2026-09-16 - safe-modify - BUG REEL trouve en test materiel : un
// buffer initialement dimensionne au pire cas THEORIQUE (128 zones x 97
// octets = 12416, arrondi 12800) reduisait le heap dispo au bilan STATIQUE
// (BSS, reserve en permanence, pas seulement pendant l'usage) au point de
// faire echouer une allocation `operator new` PENDANT setupWebConfig()
// (WebServer::on() alloue un std::function sur le tas) -- crash reproduit
// (abort()/std::bad_alloc) UNIQUEMENT avec ce buffer present, absent sans
// (isole par comparaison directe avec la Phase 1 seule, voir DECISIONS.md).
// Fix : 2048 octets, MEME taille que ZeDMD lui-meme utilise en pratique
// pour son propre uncompressBuffer (main.cpp, valeur fixe quelle que soit
// la taille du panneau reel) -- une mise a jour realiste ne touche jamais
// les 128 zones a la fois d'un coup. Limite acceptee : si une trame
// legitimement plus grosse arrive, mz/tinfl echoue proprement (retour
// FAILED, log, frame ignoree) plutot que de crasher -- meme compromis que
// la reference elle-meme.
// (VPINBALL_DMD_DECOMP_BUF_SIZE = 2048, defini plus haut.)

// v21 -- SOCKET BSD au lieu de WiFiUDP : WiFiUDP::parsePacket() s'appuie sur ioctl(FIONREAD) et ne consomme JAMAIS un datagramme VIDE (taille 0) -- il reste en tete de la file lwIP et bloque pour toujours
// tous les suivants (constate le 2026-10-11 : la reception du port 3333 se figeait au demarrage d'un nouveau client ZeDMD, jusqu'a la recreation du socket). recvfrom() retire aussi les datagrammes vides.
// Meme interface que WiFiUDP pour le code qui suit (begin / stop / parsePacket / read / flush / remoteIP / remotePort).
#include <lwip/sockets.h>
#include <fcntl.h>
class VpUdp
{
public:
  bool begin(uint16_t port)
  {
    stop();
    _fd = ::socket(AF_INET, SOCK_DGRAM, IPPROTO_UDP);
    if (_fd < 0) return false;
    int one = 1; ::setsockopt(_fd, SOL_SOCKET, SO_REUSEADDR, &one, sizeof(one));
    struct sockaddr_in a; memset(&a, 0, sizeof(a));
    a.sin_family = AF_INET; a.sin_port = htons(port); a.sin_addr.s_addr = htonl(INADDR_ANY);
    if (::bind(_fd, (struct sockaddr *)&a, sizeof(a)) < 0) { ::close(_fd); _fd = -1; return false; }
    ::fcntl(_fd, F_SETFL, ::fcntl(_fd, F_GETFL, 0) | O_NONBLOCK);
    _n = 0; _off = 0; _emptyDropped = 0;
    return true;
  }
  void stop() { if (_fd >= 0) { ::close(_fd); _fd = -1; } _n = 0; _off = 0; }
  // taille du prochain datagramme NON VIDE (0 = rien a lire) ; les datagrammes vides sont retires de la file et comptes
  int parsePacket()
  {
    if (_fd < 0) return 0;
    if (_n > 0) return (int)(_n - _off);
    for (int i = 0; i < 16; i++)
    {
      struct sockaddr_in from; socklen_t fl = sizeof(from);
      const int r = ::recvfrom(_fd, _buf, sizeof(_buf), MSG_DONTWAIT, (struct sockaddr *)&from, &fl);
      if (r < 0) return 0;                       // EWOULDBLOCK : file vide
      _rip = (uint32_t)from.sin_addr.s_addr; _rport = ntohs(from.sin_port);
      if (r == 0) { _emptyDropped++; continue; } // datagramme vide : consomme, on regarde le suivant
      _n = (size_t)r; _off = 0;
      return r;
    }
    return 0;
  }
  int read(uint8_t *dst, size_t len)
  {
    if (_n == 0) return 0;
    const size_t k = (_n - _off) < len ? (_n - _off) : len;
    memcpy(dst, _buf + _off, k);
    _off += k;
    if (_off >= _n) { _n = 0; _off = 0; }
    return (int)k;
  }
  void flush() { _n = 0; _off = 0; }               // jette le reste du datagramme courant
  IPAddress remoteIP() const { return IPAddress(_rip); }
  uint16_t remotePort() const { return _rport; }
  uint32_t emptyDropped() const { return _emptyDropped; }
private:
  int _fd = -1;
  uint8_t _buf[1600];
  size_t _n = 0, _off = 0;
  uint32_t _rip = 0; uint16_t _rport = 0;
  uint32_t _emptyDropped = 0;
};
VpUdp vpinballUdp;
bool    vpinballUdpStarted = false;

// v9 -- mesures du mode Pinball (log toutes les 5 s tant que le mode est actif) :
// retour utilisateur sur une table (Diner) : ecran 'glitche', plus lent que la
// table, textes en surimpression -- sans mesure impossible de dire si c'est le
// WiFi (paquets perdus -> zones restees perimees), le decodage (trop lent) ou
// une boucle trop peu frequente. Compteurs simples, aucune allocation.
static uint32_t vpinballStatPkts = 0, vpinballStatZones = 0, vpinballStatBytes = 0;
static uint32_t vpinballStatInflateErr = 0, vpinballStatTruncated = 0;
static uint32_t vpinballStatRenders = 0, vpinballStatClears = 0, vpinballStatZoneClears = 0, vpinballStatRgb565 = 0, vpinballStatRgb888 = 0;
static uint32_t vpinballStatMaxHandleMs = 0, vpinballStatMaxGapMs = 0;
static unsigned long vpinballStatLastLogMs = 0, vpinballStatLastPollMs = 0;
static uint32_t vpinballStatSplitDone = 0, vpinballStatSplitLost = 0;

// v11 -- REASSEMBLAGE des messages coupes entre 2 datagrammes. BUG REEL trouve
// par capture cote Recalbox (paquets envoyes decodes sur PC, table Diner
// coloree) : le client (libzedmd) remplit chaque datagramme jusqu'a 1400 octets
// et COUPE un message au milieu ; la suite arrive dans le datagramme suivant,
// SANS prefixe "FRAME" ni "ZeDMD" (28 coupures sur 1207 datagrammes en 148 s).
// L'ancien code traitait chaque datagramme isolement : message tronque jete +
// suite ignoree comme "bruit" -> toutes les zones de ce message (les gros fonds
// colores !) jamais dessinees -> fond en surimpression / textes absents
// ("WINNER", score avant "REPLAY"), alors que les petits ecrans (CREDIT 0
// INSERT COIN) s'affichaient parfaitement. Un message en cours est accumule
// ici puis traite des qu'il est complet.
#define VPINBALL_DMD_CARRY_BUF_SIZE 2400
static uint8_t *vpinballCarryBuf = nullptr;
static bool     vpinballCarryActive = false;
static uint16_t vpinballCarryHave = 0, vpinballCarrySize = 0;
static uint8_t  vpinballCarryCmd = 0;
static bool     vpinballCarryComp = false;
static unsigned long vpinballCarryMs = 0;
static const uint8_t VPINBALL_SYNC[5] = {'Z', 'e', 'D', 'M', 'D'};
static const uint8_t VPINBALL_FRAME[5] = {'F', 'R', 'A', 'M', 'E'}; // prefixe de datagramme (libzedmd recent)

// v1 -- demarre l'ecoute UDP. Appelee depuis setup() UNIQUEMENT si
// featVpinballDmd est actif (voir RecalBox_DMD.ino) -- ne consomme aucune
// ressource sinon.
void setupVpinballDmd()
{
  if (!featVpinballDmd && !recalboxNativeMode && !featRaWindow) return; // v12 -- le mode natif ouvre aussi l'ecoute UDP ; v14 -- et la fenetre RA
  if (vpinballUdpStarted) return;
  if (raWindowGateMode()) { Serial.println("[RAWIN] option active -- socket UDP 3333 et tampons ouverts seulement pendant les fenetres"); return; }   // v14c
  // v4 -- buffers alloues UNE FOIS ici (heap encore sain au boot) : voir le
  // commentaire "MODE PINBALL SANS REBOOT" plus haut. Echec -> repli reboot.
  if (!raWindowGateMode())   // v14b -- mode fenetre RA : tampons alloues a l'ouverture de la fenetre seulement (voir raBuffersAcquire)
  {
    if (!vpinballRecvBuf) vpinballRecvBuf = (uint8_t*)malloc(VPINBALL_DMD_RECV_BUF_SIZE);
    if (!vpinballDecompBuf) vpinballDecompBuf = (uint8_t*)malloc(VPINBALL_DMD_DECOMP_BUF_SIZE);
    if (!vpinballCarryBuf) vpinballCarryBuf = (uint8_t*)malloc(VPINBALL_DMD_CARRY_BUF_SIZE); // v11 -- absent = pas de reassemblage (ancien comportement)
    if (!vpinballRecvBuf || !vpinballDecompBuf)
      Serial.println("[VPINBALL] echec malloc buffers -- repli reboot cible");
  }
  if (vpinballUdp.begin(VPINBALL_DMD_UDP_PORT))
  {
    vpinballUdpStarted = true;
    Serial.println("[VPINBALL] ecoute UDP demarree sur le port " + String(VPINBALL_DMD_UDP_PORT));
  }
  else
  {
    Serial.println("[VPINBALL] echec demarrage UDP");
  }
}

// v15 -- derniere image du mode natif : restauration au boot, copie des zones dessinees, sauvegarde SD differee.
static void nativeSnapRestore()
{
  if (!recalboxNativeMode || !display) return;
  const size_t n = (size_t)VPINBALL_DMD_TOTAL_WIDTH * VPINBALL_DMD_TOTAL_HEIGHT;
  if (!nativeShadow)
  {
    if (ESP.getMaxAllocHeap() < n * 2 + 16000) { Serial.println("[NATSNAP] tas insuffisant : derniere image non conservee"); return; }
    nativeShadow = (uint16_t *)malloc(n * 2);
    if (!nativeShadow) { Serial.println("[NATSNAP] allocation impossible : derniere image non conservee"); return; }
    memset(nativeShadow, 0, n * 2);
  }
  File f = SD.open(NATIVE_SNAP_PATH, FILE_READ);
  if (!f) { Serial.println("[NATSNAP] aucune image sauvegardee"); return; }
  const size_t fsz = (size_t)f.size();
  if (fsz != n * 2 && fsz != n * 2 + 8) { f.close(); Serial.println("[NATSNAP] image sauvegardee de taille inattendue, ignoree"); return; }
  const size_t got = f.read((uint8_t *)nativeShadow, n * 2);
  if (fsz == n * 2 + 8)   // v18 -- pied : IP (4) + port (2) + 2 octets nuls du client qui a produit l'image
  {
    uint8_t tr[8] = {0};
    if (f.read(tr, 8) == 8) { nativeSavedSessIp = (uint32_t)tr[0] | ((uint32_t)tr[1] << 8) | ((uint32_t)tr[2] << 16) | ((uint32_t)tr[3] << 24); nativeSavedSessPort = (uint16_t)(tr[4] | (tr[5] << 8)); }
  }
  f.close();
  if (got != n * 2) { memset(nativeShadow, 0, n * 2); Serial.println("[NATSNAP] lecture incomplete, image ignoree"); return; }
  for (int y = 0; y < VPINBALL_DMD_TOTAL_HEIGHT; y++)
    for (int x = 0; x < VPINBALL_DMD_TOTAL_WIDTH; x++)
      display->drawPixel(x, y, nativeShadow[y * VPINBALL_DMD_TOTAL_WIDTH + x]);
  nativeSnapRestored = true;
  nativeShadowSavedMs = millis();
  Serial.printf("[NATSNAP] derniere image restauree (%u octets)\n", (unsigned)(n * 2));
}

// v16 -- messages de la page web (« WEB DMD CONFIG » + adresse IP, « Enregistrement »...) en mode natif : la dalle est effacee et le message affiche (comme en mode normal) ; les trames d'ES
// continuent d'etre decodees dans la copie nativeShadow mais ne sont plus dessinees ; a la reprise (ou apres 120 s) la copie est redessinee en entier.
static bool nativeOverlayActive = false;
static unsigned long nativeOverlayMs = 0;
static void nativeRepaintFromShadow()
{
  nativeOverlayActive = false;
  if (!nativeShadow || !display) return;
  for (int y = 0; y < VPINBALL_DMD_TOTAL_HEIGHT; y++)
    for (int x = 0; x < VPINBALL_DMD_TOTAL_WIDTH; x++)
      display->drawPixel(x, y, nativeShadow[y * VPINBALL_DMD_TOTAL_WIDTH + x]);
}

static void nativeShadowClear()
{
  if (!nativeShadow) return;
  memset(nativeShadow, 0, (size_t)VPINBALL_DMD_TOTAL_WIDTH * VPINBALL_DMD_TOTAL_HEIGHT * 2);
  nativeShadowDirty = true;
  nativeShadowChangeMs = millis();
}

// Appelee a chaque tour de pollVpinballUdp() : ecrit la copie sur la SD quand l'image est stable (2 s) ou, pendant une animation, au plus toutes les 30 s.
static void nativeSnapService()
{
  if (nativeOverlayActive && (millis() - nativeOverlayMs) > 15000UL) { Serial.println("[NATSNAP] message de la page web expire : retour a l'image d'ES"); nativeRepaintFromShadow(); }   // v16
  if (!recalboxNativeMode || !nativeShadow || !nativeShadowDirty) return;
  const unsigned long now = millis();
  // v17 -- SEULES les images STABLES (2 s sans changement : logo de marquee d'ES...) sont sauvegardees. La sauvegarde « toutes les 30 s pendant une animation » (v15) donnait une image en retard
  // sur ce que le client (libzedmd / VPX, qui n'envoie que les zones modifiees) croit afficher : apres un redemarrage, les zones inchangees depuis restaient perimees (score par-dessus l'ancien texte).
  const bool quiet = (now - nativeShadowChangeMs) >= 2000;
  if (!quiet || g_nativeInGame) return;   // v18 -- jamais pendant une partie (marquee de jeu animee, table Visual Pinball...)
  if (g_sdOpInProgress || ESP.getMaxAllocHeap() < 12000) return;
  File f = SD.open(NATIVE_SNAP_PATH, FILE_WRITE);
  if (!f) { nativeShadowSavedMs = now; Serial.println("[NATSNAP] ouverture en ecriture impossible"); return; }
  const size_t want = (size_t)VPINBALL_DMD_TOTAL_WIDTH * VPINBALL_DMD_TOTAL_HEIGHT * 2;
  size_t put = f.write((const uint8_t *)nativeShadow, want);
  { const uint8_t tr[8] = { (uint8_t)nativeSessIp, (uint8_t)(nativeSessIp >> 8), (uint8_t)(nativeSessIp >> 16), (uint8_t)(nativeSessIp >> 24), (uint8_t)nativeSessPort, (uint8_t)(nativeSessPort >> 8), 0, 0 }; f.write(tr, 8); }   // v18 -- client producteur
  f.close();
  nativeShadowDirty = false;
  nativeShadowSavedMs = now;
  Serial.printf("[NATSNAP] image sauvegardee (%u/%u octets)\n", (unsigned)put, (unsigned)want);
}

// v19 -- diagnostic SANS redemarrer le DMD (ouvrir le port serie le redemarre) : GET /nstat renvoie l'etat du flux ZeDMD du mode natif.
String nativeStatusJson()
{
  uint32_t sum = 0;
  if (nativeShadow)
  {
    const size_t n = (size_t)VPINBALL_DMD_TOTAL_WIDTH * VPINBALL_DMD_TOTAL_HEIGHT;
    for (size_t i = 0; i < n; i++) sum = sum * 31u + nativeShadow[i];
  }
  String j = "{";
  j += "\"native\":" + String(recalboxNativeMode ? 1 : 0);
  j += ",\"modeActive\":" + String(vpinballModeActive ? 1 : 0);
  j += ",\"udpStarted\":" + String(vpinballUdpStarted ? 1 : 0);
  j += ",\"overlay\":" + String(nativeOverlayActive ? 1 : 0);
  j += ",\"inGame\":" + String(g_nativeInGame ? 1 : 0);
  j += ",\"pktTotal\":" + String((unsigned)vpinballPktTotal);
  j += ",\"lastPktAgoMs\":" + String((unsigned long)(millis() - vpinballLastPacketMs));
  j += ",\"sessKnown\":" + String(nativeSessKnown ? 1 : 0);
  j += ",\"sessIp\":\"" + String((unsigned)(nativeSessIp & 255)) + "." + String((unsigned)((nativeSessIp >> 8) & 255)) + "." + String((unsigned)((nativeSessIp >> 16) & 255)) + "." + String((unsigned)(nativeSessIp >> 24)) + "\"";
  j += ",\"sessPort\":" + String((unsigned)nativeSessPort);
  j += ",\"sessChanges\":" + String((unsigned)nativeSessChanges);
  j += ",\"sessDisabled\":" + String(nativeSessDisabled ? 1 : 0);
  j += ",\"snapRestored\":" + String(nativeSnapRestored ? 1 : 0);
  j += ",\"shadowDirty\":" + String(nativeShadowDirty ? 1 : 0);
  j += ",\"shadowSum\":" + String((unsigned long)sum);
  j += ",\"zonesTotal\":" + String((unsigned long)vpinballStatZonesAll);
  j += ",\"truncated\":" + String((unsigned long)vpinballStatTruncAll);
  j += ",\"emptyDropped\":" + String((unsigned long)vpinballUdp.emptyDropped());
  j += ",\"parseCalls\":" + String((unsigned long)vpinballParseCalls) + ",\"parseHits\":" + String((unsigned long)vpinballParseHits) + ",\"lastParse\":" + String(vpinballLastParse) + ",\"rebinds\":" + String((unsigned long)vpinballRebinds);
  j += ",\"heap\":" + String((unsigned)ESP.getFreeHeap());
  j += "}";
  return j;
}

// v1 -- remplit ou efface une zone a l'ecran. zoneIdx deja valide (< NUM_ZONES)
// par l'appelant. pix == nullptr => efface la zone (noir).
static void vpinballRenderZone(uint8_t zoneIdx, bool isRgb565, const uint8_t *pix)
{
  if (!display) return;
  vpinballStatZones++;
  vpinballStatZonesAll++;
  const int xOffset = (zoneIdx % VPINBALL_DMD_ZONES_PER_ROW) * VPINBALL_DMD_ZONE_WIDTH;
  const int yOffset = (zoneIdx / VPINBALL_DMD_ZONES_PER_ROW) * VPINBALL_DMD_ZONE_HEIGHT;
  if (nativeShadow) { nativeShadowDirty = true; nativeShadowChangeMs = millis(); }   // v15

  if (!pix)
  {
    for (int y = 0; y < VPINBALL_DMD_ZONE_HEIGHT; y++)
      for (int x = 0; x < VPINBALL_DMD_ZONE_WIDTH; x++)
      {
        if (!nativeOverlayActive) display->drawPixel(xOffset + x, yOffset + y, 0);
        if (nativeShadow) nativeShadow[(yOffset + y) * VPINBALL_DMD_TOTAL_WIDTH + xOffset + x] = 0;
      }
    return;
  }

  int p = 0;
  for (int y = 0; y < VPINBALL_DMD_ZONE_HEIGHT; y++)
  {
    for (int x = 0; x < VPINBALL_DMD_ZONE_WIDTH; x++)
    {
      uint8_t r, g, b;
      if (isRgb565)
      {
        // Little-endian, meme convention que ZeDMD (main.cpp, decode zone).
        const uint16_t v = pix[p] | ((uint16_t)pix[p + 1] << 8);
        p += 2;
        r = (uint8_t)(((v >> 11) & 0x1f) * 255 / 31);
        g = (uint8_t)(((v >> 5) & 0x3f) * 255 / 63);
        b = (uint8_t)((v & 0x1f) * 255 / 31);
      }
      else
      {
        r = pix[p]; g = pix[p + 1]; b = pix[p + 2];
        p += 3;
      }
      const uint16_t c565 = display->color565(r, g, b);
      if (!nativeOverlayActive) display->drawPixel(xOffset + x, yOffset + y, c565);
      if (nativeShadow) nativeShadow[(yOffset + y) * VPINBALL_DMD_TOTAL_WIDTH + xOffset + x] = c565;   // v15
    }
  }
}

// v1 -- decode une trame de zones DEJA DECOMPRESSEE (voir format documente
// dans DECISIONS.md : suite d'enregistrements, chacun 1 octet d'index puis,
// si idx<128, les pixels de la zone -- idx>=128 = effacer la zone idx-128).
static void vpinballDecodeZones(const uint8_t *buf, size_t len, bool isRgb565)
{
  const size_t zoneDataSize = isRgb565 ? VPINBALL_DMD_ZONE_SIZE_565 : VPINBALL_DMD_ZONE_SIZE_888;
  size_t pos = 0;
  while (pos < len)
  {
    const uint8_t raw = buf[pos++];
    if (raw >= 128)
    {
      const uint8_t zoneIdx = raw - 128;
      vpinballStatZoneClears++;
      if (zoneIdx < VPINBALL_DMD_NUM_ZONES) vpinballRenderZone(zoneIdx, isRgb565, nullptr);
      continue;
    }
    const uint8_t zoneIdx = raw;
    if (pos + zoneDataSize > len) break; // trame tronquee, on s'arrete proprement
    if (zoneIdx < VPINBALL_DMD_NUM_ZONES) vpinballRenderZone(zoneIdx, isRgb565, &buf[pos]);
    pos += zoneDataSize;
  }
}

// v1 -- traite UN message complet (deja localise/verifie par le scanner
// d'appelant) : command + payload brut (encore compresse le cas echeant).
static void vpinballHandleCommand(uint8_t command, const uint8_t *payload, uint16_t payloadSize, bool compressed)
{
  switch (command)
  {
    case 4:   // RGB888 Zones Stream
    case 5:   // RGB565 Zones Stream
    {
      const bool isRgb565 = (command == 5);
      if (isRgb565) vpinballStatRgb565++; else vpinballStatRgb888++;
      const uint8_t *zoneData = payload;
      size_t zoneDataLen = payloadSize;
      if (compressed)
      {
        // v4 - 2026-09-17 - safe-modify - decompression REELLEMENT
        // necessaire : test Phase 3 sur RB2 (vraie table Batman) montre que
        // le client reel (plugin DMDUtil de VPX) envoie 100% de ses zones
        // COMPRESSEES -- voir explication complete pres de la declaration
        // de vpinballTinflState plus haut (API bas niveau tinfl_decompress()
        // + etat global, evite le crash pile de l'ancien wrapper).
        if (!vpinballDecompBuf) return;
        size_t outLen = VPINBALL_DMD_DECOMP_BUF_SIZE;
        const int status = minf_zlib_inflate(vpinballDecompBuf, &outLen, payload, payloadSize);
        if (status != 0)
        {
          Serial.println("[VPINBALL] erreur decompression (status=" + String(status) + ")");
          vpinballStatInflateErr++;
          return;
        }
        zoneData = vpinballDecompBuf;
        zoneDataLen = outLen;
      }
      vpinballDecodeZones(zoneData, zoneDataLen, isRgb565);
      break;
    }
    case 6:   // Render -- rien a faire, chaque zone est deja dessinee
      vpinballStatRenders++;
              // directement (pas de double-buffering cote firmware ici,
              // contrairement a ZeDMD -- a revisiter si un scintillement
              // est observe en test reel).
      break;
    case 10:  // Clear screen
      vpinballStatClears++;
      if (display && !nativeOverlayActive) display->clearScreen();
      nativeShadowClear();   // v15
      break;
    case 11:  // KeepAlive -- rien a faire pour l'instant, pas de timeout
              // de connexion implemente cote firmware (a ajouter si utile).
      break;
    case 22:  // set brightness -- 1 octet, echelle 0-15 cote client ZeDMD.
      if (payloadSize >= 1 && display)
      {
        // v1 -- conversion grossiere 0-15 (echelle ZeDMD) -> 0-255 (echelle
        // native screenBrightness) : a affiner si le rendu est trop
        // sombre/clair en test reel.
        const uint8_t lvl = payload[0] > 15 ? 15 : payload[0];
        display->setBrightness8((uint8_t)(lvl * 255 / 15));
      }
      break;
    default:
    {
      // Commandes USB/menu de reglages ZeDMD (12, 23, 26-99...) : sans
      // objet sur notre canal WiFi minimal, ignorees. v8 : chaque valeur
      // inconnue est LOGGUEE UNE FOIS (exploration tables score seul / 256x64 :
      // savoir quelles commandes le client envoie reellement et qu'on ne gere
      // pas encore) -- un bitmap de 256 bits, aucun cout d'allocation.
      static uint8_t s_seenUnknownCmd[32] = {0};
      if (!(s_seenUnknownCmd[command >> 3] & (1 << (command & 7))))
      {
        s_seenUnknownCmd[command >> 3] |= (1 << (command & 7));
        Serial.println("[VPINBALL] commande ZeDMD non geree cmd=" + String(command) + " size=" + String(payloadSize) + " compressee=" + String(compressed ? 1 : 0));
      }
      break;
    }
  }
}

// v1 -- scanne un buffer (un paquet UDP recu en une fois) a la recherche
// d'un ou plusieurs messages complets consecutifs (voir hypothese de
// simplification en tete de fichier). Une synchro non trouvee a une
// position ne fait PAS avancer d'un seul octet a chaque essai (couteux) --
// recherche directe de la sequence sur le reste du buffer.
static void vpinballProcessPacket(const uint8_t *buf, int len)
{
  // v7 -- 1er paquet ZeDMD-WiFi recu EN MODE NORMAL = reboot cible vers le
  // mode vpinball (voir triggerVpinballBootReboot()) -- ne redemarre PAS si
  // deja en mode vpinball (boot cible reussi), chaque paquet repousse alors
  // simplement le timeout d'inactivite verifie dans pollVpinballUdp().
  if (!vpinballModeActive)
  {
    if ((long)(millis() - vpinballNoEnterUntilMs) < 0) return; // paquet retardataire apres vpinball_end
    if (raWindowGateMode())
    {
      // v14 -- mode normal + option fenetre RA : une trame d'ES n'est acceptee que pendant la fenetre
      if (raWindowOpen() && !g_pinballContext) { raWindowActive = true; Serial.println("[RAWIN] fenetre ouverte -- affichage de la trame d'ES"); }
      else if (g_pinballContext) { raWindowActive = false; Serial.println("[RAWIN] partie vpinball annoncee -- affichage du flux de la table"); }
      else { raWindowDropped++; return; }
    }
    enterVpinballModeInPlace();
  }
  vpinballLastPacketMs = millis();
  int pos = 0;
  // v11 -- suite d'un message coupe par le datagramme precedent (voir plus haut).
  if (vpinballCarryActive)
  {
    if ((len >= 5 && memcmp(buf, VPINBALL_FRAME, 5) == 0) || (millis() - vpinballCarryMs) > 300)
    {
      vpinballCarryActive = false; // le datagramme attendu s'est perdu : on abandonne ce message
      vpinballStatSplitLost++;
    }
    else
    {
      int take = (int)(vpinballCarrySize - vpinballCarryHave);
      if (take > len) take = len;
      memcpy(vpinballCarryBuf + vpinballCarryHave, buf, take);
      vpinballCarryHave += take;
      pos = take;
      if (vpinballCarryHave >= vpinballCarrySize)
      {
        vpinballCarryActive = false;
        vpinballStatSplitDone++;
        vpinballHandleCommand(vpinballCarryCmd, vpinballCarryBuf, vpinballCarrySize, vpinballCarryComp);
      }
    }
  }
  while (pos + 5 <= len)
  {
    if (memcmp(&buf[pos], VPINBALL_SYNC, 5) != 0) { pos++; continue; }
    pos += 5;
    if (pos + 4 > len) { vpinballStatSplitLost++; break; } // en-tete lui-meme coupe -- non gere
    const uint8_t command = buf[pos++];
    const uint16_t payloadSize = ((uint16_t)buf[pos] << 8) | buf[pos + 1];
    pos += 2;
    const bool compressed = buf[pos++] != 0;
    if (pos + payloadSize > len)
    {
      // payload coupe en fin de datagramme : on garde le debut, la suite est attendue
      if (vpinballCarryBuf && payloadSize <= VPINBALL_DMD_CARRY_BUF_SIZE)
      {
        const int have = len - pos;
        memcpy(vpinballCarryBuf, &buf[pos], have);
        vpinballCarryHave = (uint16_t)have;
        vpinballCarrySize = payloadSize;
        vpinballCarryCmd = command;
        vpinballCarryComp = compressed;
        vpinballCarryMs = millis();
        vpinballCarryActive = true;
      }
      else vpinballStatSplitLost++;
      break;
    }    vpinballHandleCommand(command, &buf[pos], payloadSize, compressed);
    pos += payloadSize;
  }
}

// v14b -- tampons de la fenetre RA : alloues a l'ouverture, liberes a la fermeture. false = tas insuffisant (la fenetre est alors abandonnee).
static bool raBorrowed = false;   // v14e -- les tampons pointent dans raw565FullBuf : ne JAMAIS les free()
static bool raBuffersAcquire()
{
  if (vpinballRecvBuf && vpinballDecompBuf) return true;
  if (raw565FullBuf && (VPINBALL_DMD_RECV_BUF_SIZE + VPINBALL_DMD_DECOMP_BUF_SIZE + VPINBALL_DMD_CARRY_BUF_SIZE) <= 128 * 32 * 2)
  {
    uint8_t *base = (uint8_t*)raw565FullBuf;
    vpinballRecvBuf = base;
    vpinballDecompBuf = base + VPINBALL_DMD_RECV_BUF_SIZE;
    vpinballCarryBuf = base + VPINBALL_DMD_RECV_BUF_SIZE + VPINBALL_DMD_DECOMP_BUF_SIZE;
    vpinballCarryActive = false;
    raBorrowed = true;
    return true;
  }
  if (!vpinballRecvBuf) vpinballRecvBuf = (uint8_t*)malloc(VPINBALL_DMD_RECV_BUF_SIZE);
  if (!vpinballDecompBuf) vpinballDecompBuf = (uint8_t*)malloc(VPINBALL_DMD_DECOMP_BUF_SIZE);
  if (!vpinballCarryBuf) vpinballCarryBuf = (uint8_t*)malloc(VPINBALL_DMD_CARRY_BUF_SIZE);   // absent = pas de reassemblage des messages coupes
  if (!vpinballRecvBuf || !vpinballDecompBuf)
  {
    Serial.printf("[RAWIN] tas insuffisant pour la fenetre (libre=%u maxalloc=%u) -- fenetre abandonnee\n", (unsigned)ESP.getFreeHeap(), (unsigned)ESP.getMaxAllocHeap());
    if (vpinballRecvBuf) { free(vpinballRecvBuf); vpinballRecvBuf = nullptr; }
    if (vpinballDecompBuf) { free(vpinballDecompBuf); vpinballDecompBuf = nullptr; }
    if (vpinballCarryBuf) { free(vpinballCarryBuf); vpinballCarryBuf = nullptr; }
    return false;
  }
  vpinballCarryActive = false;
  return true;
}
static void raBuffersRelease()
{
  if (raBorrowed)   // v14e -- emprunt : on rend simplement la memoire au pipeline (il relit tout depuis la SD au prochain dessin)
  {
    vpinballRecvBuf = vpinballDecompBuf = vpinballCarryBuf = nullptr;
    vpinballCarryActive = false;
    raBorrowed = false;
    return;
  }
  if (vpinballRecvBuf) { free(vpinballRecvBuf); vpinballRecvBuf = nullptr; }
  if (vpinballDecompBuf) { free(vpinballDecompBuf); vpinballDecompBuf = nullptr; }
  if (vpinballCarryBuf) { free(vpinballCarryBuf); vpinballCarryBuf = nullptr; }
  vpinballCarryActive = false;
}

// v14c -- machine d'etat de la fenetre RA (mode fenetre uniquement) : a l'ouverture -> tampons + socket ; a la fermeture -> retour a l'affichage normal (resync Recalbox via webDmdResume), socket et tampons liberes.
static void raWindowService()
{
  const bool open = raWindowOpen() || g_pinballContext;   // v14d -- fenetre RA OU partie vpinball annoncee
  if (open && !vpinballUdpStarted)
  {
    if (!raBuffersAcquire()) { raWindowUntilMs = 0; return; }
    if (vpinballUdp.begin(VPINBALL_DMD_UDP_PORT))
    {
      vpinballUdpStarted = true;
      Serial.printf("[RAWIN] fenetre ouverte : socket 3333 + tampons (libre=%u maxalloc=%u)\n", (unsigned)ESP.getFreeHeap(), (unsigned)ESP.getMaxAllocHeap());
    }
    else { Serial.println("[RAWIN] echec ouverture socket 3333 -- fenetre abandonnee"); raBuffersRelease(); raWindowUntilMs = 0; }
  }
  else if (!open && vpinballUdpStarted && !(vpinballModeActive && !raWindowActive))   // v14d -- ne coupe pas une table en cours (sortie par vpinball_end / silence)
  {
    if (vpinballModeActive && raWindowActive)
    {
      Serial.println("[RAWIN] fin de la fenetre -- retour a l'affichage normal");
      exitVpinballMode();
    }
    vpinballUdp.stop();
    vpinballUdpStarted = false;
    raBuffersRelease();
    Serial.printf("[RAWIN] socket 3333 et tampons liberes (libre=%u maxalloc=%u)\n", (unsigned)ESP.getFreeHeap(), (unsigned)ESP.getMaxAllocHeap());
  }
}

// v1 -- a appeler depuis loop() a chaque iteration (no-op si le flag est
// desactive ou si begin() a echoue) -- meme convention que le drainage
// dmdUdp existant plus haut dans ce fichier.
void pollVpinballUdp()
{
  if (raWindowGateMode()) raWindowService();   // v14c
  if (!vpinballUdpStarted) return;
  if (vpinballModeActive)
  {
    const unsigned long nowStat = millis();
    if (vpinballStatLastPollMs != 0)
    {
      const uint32_t gap = (uint32_t)(nowStat - vpinballStatLastPollMs);
      if (gap > vpinballStatMaxGapMs) vpinballStatMaxGapMs = gap;
    }
    vpinballStatLastPollMs = nowStat;
    if (nowStat - vpinballStatLastLogMs >= 5000)
    {
      vpinballStatLastLogMs = nowStat;
      Serial.printf("[VPINBALL] stats 5s: pkts=%u zones=%u octets=%u errInflate=%u tronques=%u maxTraitement=%ums maxIntervalleLoop=%ums rssi=%d heap=%u rendus=%u effacements=%u zonesVidees=%u rgb565=%u rgb888=%u recolles=%u perdus=%u\n",
        (unsigned)vpinballStatPkts, (unsigned)vpinballStatZones, (unsigned)vpinballStatBytes, (unsigned)vpinballStatInflateErr,
        (unsigned)vpinballStatTruncated, (unsigned)vpinballStatMaxHandleMs, (unsigned)vpinballStatMaxGapMs, (int)WiFi.RSSI(), (unsigned)ESP.getFreeHeap(),
        (unsigned)vpinballStatRenders, (unsigned)vpinballStatClears, (unsigned)vpinballStatZoneClears, (unsigned)vpinballStatRgb565, (unsigned)vpinballStatRgb888, (unsigned)vpinballStatSplitDone, (unsigned)vpinballStatSplitLost);
      vpinballStatPkts = vpinballStatZones = vpinballStatBytes = vpinballStatInflateErr = vpinballStatTruncated = 0;
      vpinballStatMaxHandleMs = vpinballStatMaxGapMs = 0;
      vpinballStatRenders = vpinballStatClears = vpinballStatZoneClears = vpinballStatRgb565 = vpinballStatRgb888 = 0;
      vpinballStatSplitDone = vpinballStatSplitLost = 0;
    }
  }
  else vpinballStatLastPollMs = 0;
  // v5 -- sortie du mode vpinball apres un silence prolonge (voir
  // enterVpinballMode()/exitVpinballMode() -- protocole ZeDMD sans signal
  // explicite de fin de partie, timeout = seule heuristique disponible).
  if (vpinballModeActive && !recalboxNativeMode && (millis() - vpinballLastPacketMs > VPINBALL_MODE_TIMEOUT_MS)) // v12 -- jamais de sortie sur silence en mode natif
  {
    exitVpinballMode();
  }
  if (raWindowGateMode()) raWindowService();   // v14c -- ouvre / ferme la socket et les tampons selon la fenetre
  if (raWindowDropped > 0 && (millis() - raWindowDroppedLogMs) >= 10000)
  {
    raWindowDroppedLogMs = millis();
    Serial.printf("[RAWIN] %u trames d'ES ignorees (fenetre fermee) heap=%u\n", (unsigned)raWindowDropped, (unsigned)ESP.getFreeHeap());
    raWindowDropped = 0;
  }
  int packetSize;
  const int MAX_DRAIN_PER_CALL = 10;
  int drained = 0;
  // v20 -- diagnostic + filet : /nstat montre parseCalls / parseHits / lastParse ; si AUCUN datagramme n'est lu pendant 12 s en mode natif (ES envoie un keep-alive toutes les ~3 s tant qu'il est connecte,
  // VPX envoie en continu : un tel silence est suspect), le socket est RECREE (stop + begin) -- constate le 2026-10-11 : la reception du port 3333 pouvait se bloquer apres les premiers paquets d'une table.
  if (vpinballParseOkMs == 0) vpinballParseOkMs = millis();
  if (recalboxNativeMode && (millis() - vpinballParseOkMs) > 30000UL && (millis() - vpinballRebindMs) > 30000UL)
  {
    vpinballRebindMs = millis();
    vpinballUdp.stop();
    const bool okb = vpinballUdp.begin(VPINBALL_DMD_UDP_PORT);
    vpinballRebinds++;
    Serial.printf("[VPINBALL] aucun datagramme depuis 30 s : socket %u recree (%s)\n", (unsigned)VPINBALL_DMD_UDP_PORT, okb ? "ok" : "ECHEC");
  }
  for (;;)
  {
    packetSize = vpinballUdp.parsePacket();
    vpinballParseCalls++; vpinballLastParse = packetSize;
    if (!(packetSize > 0 && drained < MAX_DRAIN_PER_CALL)) break;
    vpinballParseHits++; vpinballParseOkMs = millis();
    drained++;
    if (!vpinballRecvBuf || !vpinballDecompBuf)
    {
      // Repli (buffers absents) : en-tete de 5 octets sur la pile, un vrai
      // paquet ZeDMD declenche le reboot cible (mecanisme v7).
      uint8_t hdr[5];
      const int n = vpinballUdp.read(hdr, sizeof(hdr));
      vpinballUdp.flush();
      if (n == (int)sizeof(hdr) && (memcmp(hdr, VPINBALL_SYNC, sizeof(hdr)) == 0 || memcmp(hdr, VPINBALL_FRAME, sizeof(hdr)) == 0) && !vpinballModeActive)
        triggerVpinballBootReboot();
      continue;
    }
    const int len = vpinballUdp.read(vpinballRecvBuf, VPINBALL_DMD_RECV_BUF_SIZE);
    // v19 -- BUG REEL probable du flux fige (journal /nstat du 2026-10-11 : ~10 paquets d'une table puis plus rien, meme les paquets d'essai envoyes depuis le PC) : WiFiUDP::parsePacket() renvoie 0 TANT QUE
    // le datagramme precedent n'a pas ete lu en entier (rx_buffer jamais libere). Un datagramme plus grand que le tampon de reception laissait donc un reste et bloquait la reception pour toujours.
    // flush() libere le reste (le message coupe est perdu, mais le flux repart).
    if (packetSize > len) { vpinballStatTruncAll++; }
    vpinballUdp.flush();
    vpinballStatPkts++;
    if (len > 0) vpinballStatBytes += (uint32_t)len;
    if (packetSize > VPINBALL_DMD_RECV_BUF_SIZE) vpinballStatTruncated++;
    // v4 -- log hexadecimal des 3 PREMIERS paquets depuis le boot (1 ligne, cout
    // nul ensuite) : a permis de trouver le prefixe "FRAME" du client reel ; si
    // une mise a jour de libzedmd change encore le format, c'est ce qui montre
    // pourquoi le mode reste muet, sans reflasher.
    vpinballPktTotal++;
    if (vpinballPktTotal <= 3)
    {
      char hex[3 * 24 + 1];
      int hn = 0;
      for (int i = 0; i < len && i < 24; i++) hn += snprintf(hex + hn, sizeof(hex) - hn, "%02x ", vpinballRecvBuf[i]);
      Serial.printf("[VPINBALL] pkt #%u len=%d actif=%d hex=%s\n", (unsigned)vpinballPktTotal, len, vpinballModeActive ? 1 : 0, hex);
    }
    // BUG REEL v4 : le client reel (libzedmd recent) prefixe CHAQUE datagramme
    // de 5 octets "FRAME" avant les messages "ZeDMD..." (constate en test
    // reel, DMD2 + VPX/RB2) -- le filtre "commence par ZeDMD" rejetait donc
    // 100% des vrais paquets. vpinballProcessPacket() cherche deja la synchro
    // n'importe ou dans le buffer, le prefixe y est saute tout seul.
    if (!vpinballCarryActive && (len < 5 || (memcmp(vpinballRecvBuf, VPINBALL_SYNC, 5) != 0 && memcmp(vpinballRecvBuf, VPINBALL_FRAME, 5) != 0))) continue; // bruit (sauf suite d'un message coupe, v11)
    // v13 / v18 -- mode natif : detection d'un NOUVEAU CLIENT (IP + port source). Il part d'une base noire : on efface l'image precedente (reste du boot, copie restauree, dessin du client
    // d'avant), sauf si c'est le client qui a produit la copie restauree au boot (meme IP:port memorises dans le fichier) -- ES conserve son socket, donc son port, a travers un redemarrage du DMD.
    if (recalboxNativeMode && !nativeSessDisabled)
    {
      const uint32_t rip = (uint32_t)vpinballUdp.remoteIP();
      const uint16_t rport = vpinballUdp.remotePort();
      if (!nativeSessKnown || rip != nativeSessIp || rport != nativeSessPort)
      {
        const bool keep = !nativeSessKnown && nativeSnapRestored && nativeSavedSessPort != 0 && rip == nativeSavedSessIp && rport == nativeSavedSessPort;
        const unsigned long tn = millis();
        if (tn - nativeSessWindowMs > 3000UL) { nativeSessWindowMs = tn; nativeSessChanges = 0; }
        if (++nativeSessChanges > 4) { nativeSessDisabled = true; Serial.println("[NATSNAP] le port source change sans cesse : detection de nouveau client desactivee"); }
        nativeSessKnown = true; nativeSessIp = rip; nativeSessPort = rport;
        Serial.printf("[NATSNAP] client ZeDMD %u.%u.%u.%u:%u : %s\n", (unsigned)(rip & 255), (unsigned)((rip >> 8) & 255), (unsigned)((rip >> 16) & 255), (unsigned)(rip >> 24), (unsigned)rport, keep ? "meme client que la copie restauree, image conservee" : "nouveau client, ecran efface");
        if (!keep)
        {
          if (display && !nativeOverlayActive) display->clearScreen();
          nativeShadowClear();
        }
      }
    }
    else if (recalboxNativeMode && !nativeSessKnown)   // detection coupee : ancien comportement (1 seul clear au 1er paquet)
    {
      nativeSessKnown = true;
      if (display && !nativeSnapRestored) display->clearScreen();
    }
    const unsigned long tHandle = millis();
    vpinballProcessPacket(vpinballRecvBuf, len);
    const uint32_t dtHandle = (uint32_t)(millis() - tHandle);
    if (dtHandle > vpinballStatMaxHandleMs) vpinballStatMaxHandleMs = dtHandle;
  }
  nativeSnapService();   // v15 -- sauvegarde differee de la derniere image (mode natif)
}
