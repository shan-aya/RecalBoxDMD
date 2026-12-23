// engine.h -- coeur « marquee » : portage de la logique de RecalBox_DMD.ino (processPendingMqttCommand, openBestMedia,
// drawPng/drawRaw565, openGif, playlist, et les cases MODE_* de loop()). Les gardes de tas ESP32 disparaissent ; la
// structure de decision (rapide / lent, mask, replis) est conservee a l'identique pour obtenir les memes affichages.
//
// Mono-thread : le reseau poste les commandes (voir CommandQueue, jalon 2b), tick() les applique puis avance
// l'animation. tick() ne bloque jamais : l'attente du delai d'une image est un simple test d'horloge.
#pragma once
#include <atomic>
#include <cstdint>
#include <deque>
#include <functional>
#include <future>
#include <memory>
#include <mutex>
#include <string>
#include <utility>
#include <vector>

#include "brightsched.h"
#include "clock.h"
#include "config.h"
#include "decowin.h"
#include "diag.h"
#include "netutil.h"
#include "display.h"
#include "gamegifcontrol.h"
#include "gamescache.h"
#include "gifmatch.h"
#include "pack.h"
#include "paths.h"
#include "playlist.h"
#include "sdfs.h"
#include "stdgif.h"
#include "syscache.h"
#include "widgets.h"
#include "themecontrol.h"
#include "themelogos.h"
#include "zedcontrol.h"
#include "zedmd.h"

enum class Mode { PLAYLIST, GIF, PNG, BLACK, CONFIG, SCORE, CLOCK, ZEDMD, GAMEGIF };   // GAMEGIF : GIF du jeu intercale dans la rotation (v3.83)
const char *modeName(Mode m);

class Engine {
 public:
  Engine(SdFs &fs, Display &d, Config &cfg) : fs_(fs), d_(d), cfg_(cfg), zed_(d, cfg, fs, zctl_) {}

  // Charge config/caches/playlist. N'affiche rien.
  void begin();
  // Demarre la lecture (equivalent de resumePlaylist() au boot).
  void start();

  // Commande « CMD=<cmd> ARG=<arg> » (cmd en minuscules) : stop, default, system, game, resumesys, startclip, ingame.
  void handle(const std::string &cmd, const std::string &arg);
  // Une iteration de loop() : avance l'animation si le delai de l'image est ecoule.
  void tick();

  Mode mode() const { return mode_; }
  bool inGame() const { return inGame_.load(); }
  bool configScreenActive() const { return configActive_; }  // ecran de configuration / point d'acces affiche (boucle principale seulement)
  std::atomic<bool> &inGameFlag() { return inGame_; }  // positionne tout de suite par le thread reseau (CMD=ingame)
  bool restartRequested() const { return restart_; }   // CMD=reboot : le service doit redemarrer
  void setWifiRecoveryHook(std::function<void()> fn) { wifiRecoveryHook_ = std::move(fn); }  // CMD=wifi_recovery / bouton : point d'acces de secours
  // horloge / decor : reglages lus dans [CLOCK] et [WIDGETS] de config.ini
  struct Deco {
    uint8_t mode[12] = {0};  // par identifiant : 0 desactive, 1 « a la place » (creneau principal), 2 « en plus »
    uint8_t dur[12] = {60, 10, 15, 10, 60, 15, 8, 1, 15, 30, 15, 15};   // v405 : 11 = scores en direct
    int trig = 0;        // 0 = tous les N GIF (clock_interval), 1 = toutes les M minutes (clock_interval_min)
    int mainOrder = 0;   // 0 aleatoire, 1 tourniquet
    int addMode = 0;     // 0 tous les widgets « en plus » dans l'ordre, 1 addCount tires au hasard
    int addCount = 1;
    int gifs = 10;
    int minutes = 0;
    uint32_t win[12][decowin::kSlots] = {{0}};  // periodes d'activation (3 plages par widget, 0 = toujours), voir decowin.h
    bool widgetsOnly = false;  // WIDGET_BG = 1 : aucun GIF, les widgets s'enchainent en continu
  };
  const Deco &deco() const { return deco_; }
  ThemeControl &themeControl() { return tctl_; }       // theme / langue / region annonces par la Recalbox (thread reseau -> boucle)
  ZedControl &zedControl() { return zctl_; }           // drapeaux poses a la reception par le thread reseau
  GameGifControl &gameGifControl() { return ggctl_; }  // CMD=gamegif : demandes de GIFs du jeu, posees a la reception par le thread reseau
  void setGameGifDoneHook(std::function<void()> fn) { ggDoneHook_ = std::move(fn); }  // fin d'un bloc de GIFs du jeu : « GGDONE » vers la Recalbox
  ZeDmd &zedmd() { return zed_; }                      // flux ZeDMD-WiFi (port 3333) : Pinball, mode natif, fenetre RA
  // pendant un widget (bloquant) : commande en attente (= interrompre) et entretien du reseau (HELLO / PING)
  void setWidgetHooks(std::function<bool()> commandPending, std::function<void()> service) { widgets_.setHooks(std::move(commandPending), std::move(service)); }
  // donnees de widgets Recalbox (CMD=rbw) recues : analysees tout de suite, y compris pendant un widget bloquant
  void pumpRbw() { for (const std::string &r : tctl_.takeRbw()) widgets_.feedRbw(r); }
  // --- page web (jalon 6) : les gestionnaires HTTP tournent dans d'autres threads ; tout ce qui touche l'affichage ou l'etat du moteur
  // passe par runOnMain() (execute dans la boucle principale, attend la fin, 8 s au plus)
  bool runOnMain(std::function<void()> fn);
  void postMain(std::function<void()> fn);                // idem sans attendre (apercus de widgets, longs)
  void pumpMain();
  bool mainTaskPending();
  void loadBrightSched();                                  // BRIGHT_SCHED* relus (demarrage, rechargement de config.ini)
  void reloadConfig();                                    // config.ini vient d'etre modifie : relit et applique en direct
  void ggInvalidateIndex() { ggIndexMs_ = 0; ggIndex_.clear(); ggAutoIndexMs_ = 0; ggAutoIndex_.clear(); ggNoneKey_.clear(); }  // v3.87 : /gifs ou /gifs_jeux viennent de changer (Mode 21 en Wi-Fi) : l'index des GIFs du jeu est refait a la prochaine demande
  void widenSystemTypes(const std::vector<std::pair<std::string, bool>> &need);  // v3.82 : (systeme, animation?) -> type p/g elargi a B (voir SysCache::widen)
  void gameLogosChanged(const std::vector<std::string> &games);  // v3.75 : logos de jeux envoyes/supprimes par le toolkit (« systeme/jeu ») : redessine l'ecran si le jeu affiche en fait partie
  void reelsRefresh();                                 // v3.74 : logos reels envoyes par le toolkit : recharge les index et redessine le logo a l'ecran
  void webPause(const std::string &msg, uint16_t color);
  // Page de configuration fermee (croix, fermeture du navigateur, plantage) : le DMD ne doit pas rester en mode config.
  // webTouch() = signe de vie (battement /dmd-hb, message, page ouverte) ; webLeaveSoon() = la page annonce son depart (/dmd-leave) : reprise dans delayMs sauf si une page se rouvre ;
  // tickWebWatchdog() (boucle principale) reprend aussi apres WEB_IDLE_MS sans signe de vie. Ne touche jamais l'ecran de premier demarrage / du point d'acces (configScreen).
  void webTouch();
  void webLeaveSoon(uint64_t delayMs);
  void tickWebWatchdog(uint64_t now);
  void setWebBusyHook(std::function<bool()> fn) { webBusy_ = std::move(fn); }  // operation longue en cours (generation de playlist) : pas de reprise automatique  // « ecran de configuration » : titre + message (page web ouverte / enregistrement)
  void webResume();                                       // « Reprendre DMD » : retour a l'affichage normal
  void webOpen(const std::string &msg, const std::string &ip);
  int widgetsRestoreQuotes(const std::string &lang) { return widgets_.restoreQuotes(lang); }
  // ecrans « configuration » propres au demon (premier demarrage, point d'acces de secours) : persistants, avec defilement
  void configScreen(const std::string &main, const std::string &sub, uint16_t subColor, int whiteFrom = -1);
  void configMainLine(const std::string &main);           // ligne 1 seule (compte a rebours) : ne remet pas le defilement de la ligne 2 a zero
  void configSubLine(const std::string &sub, uint16_t subColor, int whiteFrom);
  // QR code (point d'acces : QR Wi-Fi puis QR de la page ; premier demarrage : QR de la page) a gauche, texte alterne toutes les 5 s a droite. scr : 0 = QR Wi-Fi, 1 = QR de la page ;
  // countdownSec >= 0 : compte a rebours du secours (page 3 du texte). Retourne false si le QR ne tient pas (l'appelant affiche alors l'ecran de texte). Boucle principale seulement.
  // banner : bandeau « MAINTENANT ! » clignotant sur l'ecran 1 du point d'acces (signale le changement de QR)
  bool qrScreen(int scr, const std::string &payload, const std::string &ssid, const std::string &ip, long countdownSec, bool banner = false);
  void buttonAction(int a);                               // bouton physique (action 1..11), appelee dans la boucle principale (jalon 7)
  void setReloadHook(std::function<void()> fn) { reloadHook_ = std::move(fn); }  // appelee apres chaque reloadConfig() (le bouton relit BTN_*)
  void onRecalboxConnected();                             // 1re reponse de la Recalbox : image de secours + « RecalBox connectee » 5 s, puis le logo seul jusqu'a une instruction
  void onRecalboxDisconnected() { discPending_ = true; if (zed_.native()) zed_.requestRelease(); }  // en mode natif : l'ecran revient a la playlist ; PING sans PONG 2 cycles de suite : « RecalBox hors ligne » des que l'ecran le permet (voir UdpServer)
  bool configOpen() const { return configActive_; }
  bool takeDiscForcedPlaylist() { const bool f = discForced_; discForced_ = false; return f; }  // le passage en playlist a ete force par une coupure : resync a la reconnexion
  void showFirstBootScreen();                             // « Page de configuration » + adresse (ou attente du reseau) : premier demarrage
  void setConfigTitle(const std::string &t) { cfgMainMsg_ = t.empty() ? std::string("WEB DMD CONFIG") : t; }  // titre (ligne 1) de l'ecran de configuration, ex. « INSTALLATION »
  void webPage(const std::string &url);                   // une page est servie : « WEB DMD CONFIG » + adresse (triggerWebConfigModeSoft)
  void previewBrightness(int pct);                        // apercu live (RAM seulement)
  // v4.08 -- APERCU DE LUMINOSITE (firmware 4.42) : animation de demarrage pendant le reglage. brightPreviewTouch() (thread web) note la valeur et l'heure ;
  // renvoie true si le thread web doit poster brightPreview() (premier mouvement, aucun apercu en cours). Pendant l'apercu, la valeur est appliquee par sa boucle.
  bool brightPreviewTouch(int pct);
  bool brightPreviewOn() const { return brightPrevOn_.load(); }
  void brightPreview();                                   // boucle principale (postMain) : jusqu'a page suivante / enregistrement / reprise / 30 s sans mouvement
  void setBrightPreviewStop(std::function<bool()> fn) { brightStop_ = std::move(fn); }  // file UDP (emplacement generique) + service reseau, voir main.cpp
  void clockPreview(const std::string &theme);            // « -1 »..« 14 » ou « stop »
  bool takeHelloRequest() { return helloRequested_.exchange(false); }  // reprise apres un flux ZeDMD : annoncer le DMD a la Recalbox
  // --- mode diagnostic Wi-Fi / Recalbox (action 12 du bouton, page /config/diag) : voir diag.h ; non bloquant, avance dans tick()
  struct DiagHooks {
    std::function<void()> sendPing;                                          // PING vers la Recalbox active
    std::function<uint64_t()> pongCount, lastPongMs, lastPacketMs, gapCount;  // compteurs du serveur UDP
    std::function<std::string()> rbIp;                                       // Recalbox active (vide = aucune)
  };
  void setDiagHooks(DiagHooks h) { diagHooks_ = std::move(h); }
  void diagStart(bool fromWeb);
  void diagStop();
  bool diagActive() const { return diagActive_.load(); }
  void diagWebTouch();            // signe de vie de la page (GET /diag-data) : sans appel pendant 8 s le mode s'arrete
  std::string diagJson();         // memes cles que GET /diag-data du firmware ESP32 (la page web est partagee)
  int playlistCount() { return cfg_.playlistName.empty() ? 0 : playlist_.count(fs_); }
  bool pngDrawn() const { return pngDrawn_; }
  const std::string &currentPngPath() const { return currentPngPath_; }
  const std::string &displayedMask() const { return displayedMaskSys_; }

 private:
  // --- affichage de medias ---
  bool drawRaw565(const std::string &rawPath);
  bool drawDefaultRaw565Cached();
  bool ensureDefaultRaw565Cached();
  bool drawPng(const std::string &path);  // raw565 d'abord, puis replis (voir drawPng() du firmware)
  bool openGif(const std::string &path, bool clearBefore = true, bool skipProbe = false, bool skipRawPack = false);
  void closeGifAll();
  bool playFrame(bool first, int *delayMs);
  void gifReset();
  Mode openBestMedia(const std::string &basePath, const std::string &systemPath = "");

  // --- playlist ---
  void openNextGif();
  void resumePlaylist();

  // --- horloge et decor (sequence « horloge puis widgets ») ---
  void loadDecoConfig();
  bool decoAnyActive() const;
  bool decoIgnoreWin_ = false;           // sequence lancee au bouton : les plages sont ignorees
  void startDecoSequence(uint64_t now);  // constitue la file (creneau principal + widgets « en plus ») et lance le 1er element
  void advanceDeco(uint64_t now);        // element suivant, ou fin de sequence (retour au mode d'avant)
  void abortDeco();                      // une commande arrive : la sequence s'arrete
  void startClockPreview(const std::string &arg);  // outil de test (jamais appele par le reseau)
  void applyThemeControl();                         // CMD=theme / themeopt recus : applique, memorise dans config.ini, redessine le logo a l'ecran

  // --- GIFs du jeu (portage du firmware v421) : n GIFs dont le nom correspond au TITRE du jeu, enchaines a la demande de la rotation de la Recalbox ---
  void tickGameGif(uint64_t now);
  int ggStartOne();             // 0 = rien a jouer (rien touche), 1 = en lecture, 2 = ouverture ratee
  void ggFinish();              // fin d'un GIF : suivant s'il en reste, sinon retour au logo du jeu
  void ggRestore();             // retour au logo du jeu (fin normale, score, echec)
  void ggStopNoRestore();       // fin de partie / annulation : plus de GIF, plus de retour au logo (la navigation qui suit prend la main)
  bool ggPick(std::string &out);
  const std::string &ggKey() const { return ggTitle_.empty() ? ggArg_ : ggTitle_; }
  struct GgEntry { std::string path, key; std::vector<uint8_t> wb; };   // wb : debuts de mots de la cle (regle des mots entiers, v3.84)
  const std::vector<GgEntry> &ggAutoIndex();   // v3.90 : index de /gifs SEUL (repli du mode mixte quand le dossier /gifs_jeux est actif)
  const std::vector<GgEntry> &ggIndex();   // GIFs de /gifs/<dossier>/*.gif avec leur cle normalisee (reconstruit toutes les 2 min)

  // --- commandes ---
  void cmdStop();
  void cmdScore(const std::string &arg);
  void cmdDefault();
  void cmdSystem(const std::string &sys);
  void cmdGame(const std::string &arg);

  SdFs &fs_;
  Display &d_;
  Config &cfg_;
  SysCache sys_;
  GamesCache games_;
  Playlist playlist_;
  SubdirPref pref_;

  Mode mode_ = Mode::BLACK;
  Mode modeBeforeScore_ = Mode::BLACK;
  // GIFs du jeu
  GameGifControl ggctl_;
  std::function<void()> ggDoneHook_;
  std::string ggArg_, ggTitle_, ggNoneKey_, ggPath_;   // dernier « systeme/jeu » (CMD_GAME), titre de la demande, cle sans resultat, dernier GIF joue
  std::vector<std::string> ggPlayed_;                  // GIFs deja joues dans le bloc en cours : jamais rejoues dans le meme bloc
  int ggRemaining_ = 0;
  bool ggPlaying_ = false, ggEnded_ = false, ggPrevIn_ = false, ggReplay_ = false;
  Mode ggModeBefore_ = Mode::BLACK;
  uint64_t ggDeadlineMs_ = 0, ggIndexMs_ = 0;
  bool ggFolder_ = false;  // v3.86 : le dossier dedie /gifs_jeux existe -> on ne lit QUE lui (regle large) ; sinon mode auto strict sur /gifs
  std::vector<GgEntry> ggIndex_;
  std::vector<GgEntry> ggAutoIndex_;
  uint64_t ggAutoIndexMs_ = 0;
  uint64_t scoreUntilMs_ = 0;

  Deco deco_;
  Clock clock_;
  Widgets widgets_;
  std::vector<int> decoQueue_;
  Mode modeAfterDeco_ = Mode::BLACK;
  int clockGifCounter_ = 0;
  uint64_t widgetsOnlyMs_ = 0;
  uint64_t decoLastMs_ = 0;
  int lastMainId_ = -1, lastRandMain_ = -1;
  bool pngDrawn_ = false;
  std::string currentPngPath_;
  std::string displayedMaskSys_;
  std::atomic<bool> inGame_{false};
  bool restart_ = false;
  std::function<void()> wifiRecoveryHook_, reloadHook_;
  BrightSlots bs_;                                         // planificateur de luminosite : plages triees
  bool bsOn_ = false;
  int bsLastSlot_ = -2;
  uint64_t bsLastMs_ = 0;
  void tickBrightSched(uint64_t now);
  // v3.77 -- playlists SAISONNIERES : choisit la playlist effective (defaut, exclusive ou mixee, voir seasons.h) et configure Playlist ;
  // tickSeasonDay() refait le choix quand la date change (controle toutes les 60 s) : le changement se voit au prochain GIF, sans redemarrage.
  void applyPlaylist();
  void tickSeasonDay(uint64_t now);
  void showPlaylistInfo();     // ecran de playlist au demarrage (comme showPlaylistInfoScreen() du firmware ESP32) : 2 lignes, ou 3 si une playlist saisonniere est active
  std::string seasonAdd_;      // mixte : noms des playlists saisonnieres ajoutees (« Hiver+Ete »)
  std::string seasonKey_;      // cle du choix en cours ("" = playlist par defaut)
  uint32_t seasonYmd_ = 0;     // date utilisee pour ce choix (0 = aucune regle ou date inconnue)
  uint64_t seasonLastMs_ = 0;
  bool screenOff_ = false;                                 // action 5 du bouton : ecran eteint (luminosite 0), rien n'est ecrit dans config.ini
  uint64_t infoUntilMs_ = 0;                               // action 6 : ecran d'information affiche jusqu'a cette date
  // mode diagnostic
  void diagTick(uint64_t now);
  void diagShow(const std::string &l1, const std::string &l2, uint16_t color);
  DiagHooks diagHooks_;
  DiagStats diag_;
  std::atomic<bool> diagActive_{false};
  std::atomic<bool> brightPrevOn_{false};                  // v4.08 : apercu de luminosite demande ou en cours
  std::atomic<int> brightPrevPct_{-1};
  std::atomic<uint64_t> brightPrevLastMs_{0};
  std::function<bool()> brightStop_;
  bool diagFromWeb_ = false, diagPingOut_ = false, diagHaveLink_ = false, diagPrevUp_ = false;
  std::atomic<uint64_t> diagWebSeenMs_{0};
  uint64_t diagUntilMs_ = 0;  // echeance du diagnostic lance par la Recalbox (CMD=diag) ; 0 = aucune (bouton / page web)
  uint64_t diagLastTickMs_ = 0, diagSentMs_ = 0, diagPongBase_ = 0, diagPageAtMs_ = 0;
  int diagRssi_ = -127;
  std::string diagPrevBssid_, diagShown1_, diagShown2_;
  uint16_t diagShownColor_ = 0;
  std::mutex diagMu_;               // etat mis en cache pour les gestionnaires HTTP (autre thread)
  WifiLink diagLink_;
  NetInfo diagNet_;
  long diagMem_ = -1, diagMemMin_ = -1;
  std::mutex mainMu_;
  std::deque<std::pair<std::function<void()>, std::shared_ptr<std::promise<void>>>> mainTasks_;
  bool configActive_ = false;
  bool qrActive_ = false;                                  // un QR est a l'ecran : drawConfigScreen / configMainLine / configSubLine ne dessinent rien par-dessus
  int qrScr_ = 0, qrPage_ = 0, qrTx_ = 0;
  bool qrBanner_ = false, qrBlinkOn_ = true;               // bandeau clignotant actif / etat visible
  uint64_t qrBlinkMs_ = 0;                                 // dernier basculement du bandeau
  uint64_t qrNextMs_ = 0, qrEndMs_ = 0, qrLastDrawMs_ = 0;  // prochaine alternance du texte ; fin du compte a rebours (0 = aucun) ; dernier dessin du texte
  std::string qrSsid_, qrIp_;
  bool qrBoosted_ = false;                                 // luminosite 70 % minimum en vigueur pendant un QR
  void qrBrightness(bool on);                              // on : max(base, 70 %) ; off : retour a la base (planificateur sinon config.ini)
  void tickQr(uint64_t now);                              // alternance du texte de droite (toutes les 5 s) et compte a rebours
  bool webPaused_ = false;                                 // la pause vient d'une page web / du toolkit (pas du premier demarrage ni du point d'acces)
  std::atomic<uint64_t> webLastMs_{0}, webLeaveAtMs_{0}, webPausedAtMs_{0};   // dernier signe de vie des pages ; depart annonce (0 = aucun)
  std::function<bool()> webBusy_;                              // ecran de configuration affiche (page web)
  std::string cfgMainMsg_ = "WEB DMD CONFIG", cfgSubMsg_;
  uint16_t cfgSubColor_ = 0xFFFF;
  std::string cfgPersistentSub_;                           // adresse de la page (reste affichee) ; les messages transitoires expirent apres 5 s
  uint16_t cfgPersistentColor_ = 0xFFE0;
  uint64_t cfgSubSetMs_ = 0;
  void drawConfigScreen();                                 // redessin complet (defilements remis a zero)
  void drawSubAt(int x);                                   // ligne 2, en deux couleurs (prefixe / valeur blanche) a partir de cfgSubWhiteFrom_
  void tickConfigScroll(uint64_t now);                     // defilement horizontal des lignes plus larges que 128 px (comme loop() du firmware)
  int cfgSubWhiteFrom_ = -1, cfgPersistentWhite_ = -1;                               // index de debut de la valeur (SSID / adresse) affichee en blanc, -1 = tout d'une couleur
  int scroll1_ = 0, scroll2_ = 0;
  uint64_t lastScroll1Ms_ = 0, lastScroll2Ms_ = 0, subPauseUntilMs_ = 0;
  ZedControl zctl_;
  ZeDmd zed_;
  ThemeControl tctl_;
  ThemeLogos themes_;
  uint32_t themeSeen_ = 0;
  std::string lastGameArg_;  // dernier « game » recu (« systeme/jeu »), vide des qu'un « system » le remplace
  std::string lastSys_;  // lastSysName : dernier « system » recu (pour redessiner son logo quand le theme change)
  std::atomic<bool> helloRequested_{false};
  uint64_t connectedOverlayUntilMs_ = 0;                  // fin du message « RecalBox connectee » (0 = pas de message)
  uint64_t connectedBlinkMs_ = 0;                         // dernier clignotement du message (toutes les 400 ms)
  bool connectedVisible_ = true;
  void drawConnectedFrame(bool visible);                  // image de secours (assombrie + message si visible, sinon l'image seule)
  // alertes « ni wifi / ni recalbox » et « RecalBox hors ligne » : memes regles que le firmware (demande en attente, 5 s clignotantes sur l'image de secours, puis reprise de la playlist)
  bool noWifiPending_ = false, noWifiActive_ = false, noWifiVisible_ = true, discPending_ = false, discActive_ = false, discVisible_ = true, discForced_ = false, netUp_ = true;
  uint64_t noWifiUntilMs_ = 0, noWifiBlinkMs_ = 0, discUntilMs_ = 0, discBlinkMs_ = 0, wifiDownSinceMs_ = 0, lastNetPollMs_ = 0;
  int wifiAlertCount_ = 0;
  void drawOverlayFrame(bool visible, int kind);          // kind 0 = connectee (vert), 1 = ni wifi / ni recalbox (rouge), 2 = hors ligne (orange)
  void showNoWifiAlert();
  void showDisconnectedAlert();
  void clearAlerts();                                     // un vrai contenu prend la main : plus rien a afficher ni en attente
  void tickAlerts(uint64_t now);

  // animation courante
  bool gifOpened_ = false;
  bool rawMode_ = false;  // raw565pack (sinon GIF standard)
  Raw565Pack pack_;
  StdGif stdgif_;
  uint32_t packIdx_ = 0;
  uint64_t frameDueMs_ = 0;
  bool requestNextGif_ = false;
  uint64_t lastBlackRetryMs_ = 0;

  // image de secours en RAM
  std::vector<uint16_t> defaultBuf_;
  bool defaultCached_ = false;
  int64_t defaultMtime_ = -1;
};
