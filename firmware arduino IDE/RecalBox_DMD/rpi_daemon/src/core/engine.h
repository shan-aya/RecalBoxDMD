// engine.h -- coeur « marquee » : portage de la logique de RecalBox_DMD.ino (processPendingMqttCommand, openBestMedia,
// drawPng/drawRaw565, openGif, playlist, et les cases MODE_* de loop()). Les gardes de tas ESP32 disparaissent ; la
// structure de decision (rapide / lent, mask, replis) est conservee a l'identique pour obtenir les memes affichages.
//
// Mono-thread : le reseau poste les commandes (voir CommandQueue, jalon 2b), tick() les applique puis avance
// l'animation. tick() ne bloque jamais : l'attente du delai d'une image est un simple test d'horloge.
#pragma once
#include <atomic>
#include <cstdint>
#include <string>
#include <vector>

#include "config.h"
#include "display.h"
#include "gamescache.h"
#include "pack.h"
#include "paths.h"
#include "playlist.h"
#include "sdfs.h"
#include "stdgif.h"
#include "syscache.h"

enum class Mode { PLAYLIST, GIF, PNG, BLACK, CONFIG, SCORE };
const char *modeName(Mode m);

class Engine {
 public:
  Engine(SdFs &fs, Display &d, Config &cfg) : fs_(fs), d_(d), cfg_(cfg) {}

  // Charge config/caches/playlist. N'affiche rien.
  void begin();
  // Demarre la lecture (equivalent de resumePlaylist() au boot).
  void start() { resumePlaylist(); d_.show(); }

  // Commande « CMD=<cmd> ARG=<arg> » (cmd en minuscules) : stop, default, system, game, resumesys, startclip, ingame.
  void handle(const std::string &cmd, const std::string &arg);
  // Une iteration de loop() : avance l'animation si le delai de l'image est ecoule.
  void tick();

  Mode mode() const { return mode_; }
  bool inGame() const { return inGame_.load(); }
  std::atomic<bool> &inGameFlag() { return inGame_; }  // positionne tout de suite par le thread reseau (CMD=ingame)
  bool restartRequested() const { return restart_; }   // CMD=reboot : le service doit redemarrer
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
  uint64_t scoreUntilMs_ = 0;
  bool pngDrawn_ = false;
  std::string currentPngPath_;
  std::string displayedMaskSys_;
  std::atomic<bool> inGame_{false};
  bool restart_ = false;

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
