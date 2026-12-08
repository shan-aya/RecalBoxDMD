// dmd_daemon -- le demon RecalBoxDMD pour Raspberry Pi : remplace l'ESP32.
//   dmd_daemon --sd /home/pi/dmd/sd [--udp-port 5005] [--hello-port 5006] [--no-panel] [--led-* ...]
// Boucle principale (equivalent de loop()) : applique les commandes recues par UDP, avance l'animation, entretient la
// presence (HELLO/PING). Le thread reseau ne fait que poster dans la file de commandes.
#include <unistd.h>

#include <csignal>
#include <chrono>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <thread>
#include <vector>

#include "backend_png.h"
#include "bootanim.h"
#include "commandqueue.h"
#include "config.h"
#include "display.h"
#include "engine.h"
#include "log.h"
#include "sdfs.h"
#include "udpserver.h"
#include "wifimanager.h"
#include "button.h"
#include "census.h"
#include "webconfig.h"
#include "webserver.h"
#ifdef WITH_HZELLER
#include "backend_hzeller.h"
#endif

namespace {
volatile std::sig_atomic_t g_stop = 0;
void onSignal(int) { g_stop = 1; }

// Backend « rien » pour les essais sans dalles
class NullBackend : public Backend {
 public:
  bool begin() override { return true; }
  void present(const uint16_t *, uint8_t) override {}
};

constexpr uint64_t OFFLINE_FALLBACK_MS = 60000;  // MQTT_OFFLINE_FALLBACK_MS : 60 s sans paquet -> reprise de la playlist
}  // namespace

int main(int argc, char **argv) {
  std::string exePath = "/proc/self/exe";  // chemin REEL : execv("/proc/self/exe") donnerait au processus le nom « exe » (pgrep / pkill ne le verraient plus)
  {
    char eb[512];
    const ssize_t en = readlink("/proc/self/exe", eb, sizeof(eb) - 1);
    if (en > 0) exePath.assign(eb, (size_t)en);
  }
  const std::vector<std::string> origArgs(argv, argv + argc);  // pour se relancer (CMD=reboot / « Enregistrer et redemarrer ») : hzeller retire ses options de argv
  std::string sd = "/home/pi/dmd/sd";
  int udpPort = 5005, helloPort = 5006, zedPort = 3333, webPort = 80;
  std::string webDir;  // pages de la configuration web (tools/port_web_assets.py) ; defaut : ../web a cote de l'executable
  bool noPanel = false;
  bool manageWifi = false;  // --wifi : garde-fous reseau (NetworkManager, point d'acces de configuration) ; le service systemd le passe, un lancement a la main non
  bool rxTrace = false, noSchedTune = false, noBootAnim = false;
  std::string pngOut;  // --png-out FICHIER : sans dalles, ecrit l'image courante (zoom 4) a chaque affichage (tests)

#ifdef WITH_HZELLER
  rgb_matrix::RGBMatrix::Options opt = HzellerBackend::defaultOptions();
  rgb_matrix::RuntimeOptions rt = HzellerBackend::defaultRuntime();
  bool cliSlowdown = false, cliRgbSeq = false;
  for (int i = 1; i < argc; i++) {
    if (!std::strncmp(argv[i], "--led-slowdown-gpio", 19)) cliSlowdown = true;
    if (!std::strncmp(argv[i], "--led-rgb-sequence", 18)) cliRgbSeq = true;
  }
  if (!rgb_matrix::ParseOptionsFromFlags(&argc, &argv, &opt, &rt)) return 2;
#endif
  for (int i = 1; i < argc; i++) {
    auto next = [&]() -> const char * {
      if (i + 1 >= argc) {
        std::fprintf(stderr, "%s attend une valeur\n", argv[i]);
        std::exit(2);
      }
      return argv[++i];
    };
    if (!std::strcmp(argv[i], "--sd")) sd = next();
    else if (!std::strcmp(argv[i], "--udp-port")) udpPort = std::atoi(next());
    else if (!std::strcmp(argv[i], "--hello-port")) helloPort = std::atoi(next());
    else if (!std::strcmp(argv[i], "--zedmd-port")) zedPort = std::atoi(next());
    else if (!std::strcmp(argv[i], "--web-port")) webPort = std::atoi(next());
    else if (!std::strcmp(argv[i], "--web-dir")) webDir = next();
    else if (!std::strcmp(argv[i], "--no-panel")) noPanel = true;
    else if (!std::strcmp(argv[i], "--wifi")) manageWifi = true;
    else if (!std::strcmp(argv[i], "--rx-trace")) rxTrace = true;
    else if (!std::strcmp(argv[i], "--no-sched-tune")) noSchedTune = true;
    else if (!std::strcmp(argv[i], "--no-boot-anim")) noBootAnim = true;
    else if (!std::strcmp(argv[i], "--png-out")) { pngOut = next(); noPanel = true; }
    else {
      std::fprintf(stderr, "option inconnue : %s\n", argv[i]);
      return 2;
    }
  }

  std::signal(SIGINT, onSignal);
  std::signal(SIGTERM, onSignal);

  SdFs fs(sd);
  Config cfg;
  cfg.load(fs);

  Backend *backend = nullptr;
#ifdef WITH_HZELLER
  if (!noPanel) {
    // gpio_slowdown : option de ligne de commande (--led-slowdown-gpio) > config.ini (gpio_slowdown=1..4) > defaut du modele
    // v3.94 : ordre des couleurs de la dalle (certaines dalles ont R/G/B inverses) : option de ligne de commande (--led-rgb-sequence) > config.ini (rgb_order=RGB|RBG|GRB|GBR|BRG|BGR) > RGB.
    // Meme sens que le firmware ESP32 (S[i] = canal logique envoye a l'entree i de la dalle). Applique a l'initialisation : tout changement redemarre le service.
    static std::string rgbSeq;
    {
      const std::string ro = cfg.get("rgb_order", "");
      static const char *const kOrders[6] = {"RGB", "RBG", "GRB", "GBR", "BRG", "BGR"};
      bool valid = false;
      for (const char *o : kOrders) if (ro == o) valid = true;
      if (!cliRgbSeq && valid) { rgbSeq = ro; opt.led_rgb_sequence = rgbSeq.c_str(); }
      std::fprintf(stderr, "[HZ] ordre des couleurs : %s (%s)\n", opt.led_rgb_sequence ? opt.led_rgb_sequence : "RGB",
                   cliRgbSeq ? "ligne de commande" : valid ? "config.ini" : "defaut");
    }
    int cfgSlow = cfg.getInt("gpio_slowdown", 0);
    if (cfgSlow >= 1 && cfgSlow <= 4 && !cliSlowdown) rt.gpio_slowdown = cfgSlow;
    std::fprintf(stderr, "[HZ] carte : %s ; gpio_slowdown=%d (%s)\n", HzellerBackend::boardModel().c_str(), rt.gpio_slowdown,
                 cliSlowdown ? "ligne de commande" : (cfgSlow >= 1 && cfgSlow <= 4) ? "config.ini" : "auto selon le modele");
    auto *hb = new HzellerBackend(opt, rt);
    hb->setSchedTune(cfg.getBool("sched_tune", true) && !noSchedTune);  // evite que l'affichage fige le WiFi
    backend = hb;
  }
#else
  noPanel = true;
#endif
  if (!backend) backend = pngOut.empty() ? static_cast<Backend *>(new NullBackend()) : new PngBackend(pngOut, 4);
  Display display(backend);
  if (!display.begin()) {
    std::fprintf(stderr, "initialisation de l'affichage impossible\n");
    return 1;
  }

  if (!noBootAnim) {  // animation de demarrage (6,5 s) : avant les caches, comme sur l'ESP32 ; luminosite du config.ini
    std::string edition = "Pi Edition";
    {
      const size_t cut = exePath.find_last_of('/');  // <prefixe>/bin/dmd_daemon -> <prefixe>/PI_VERSION
      const size_t cut2 = cut == std::string::npos ? cut : exePath.find_last_of('/', cut - 1);
      if (cut2 != std::string::npos) {
        std::FILE *pv = std::fopen((exePath.substr(0, cut2) + "/PI_VERSION").c_str(), "r");
        if (pv) {
          char vb[16] = {0};
          if (std::fgets(vb, sizeof(vb), pv)) {
            std::string v(vb);
            while (!v.empty() && (v.back() == '\n' || v.back() == '\r' || v.back() == ' ')) v.pop_back();
            if (!v.empty()) edition += " v" + v;
          }
          std::fclose(pv);
        }
        // v3.93 : build ALPHA = mention « ALPHA » sur le titre affiche sur la dalle (fichier PI_CHANNEL de la charge utile, verrouille par le build ; « Pi ALPHA v3.93 », en rouge)
        std::FILE *pc = std::fopen((exePath.substr(0, cut2) + "/PI_CHANNEL").c_str(), "r");
        if (pc) {
          char cb[16] = {0};
          const bool got = std::fgets(cb, sizeof(cb), pc) != nullptr;
          std::fclose(pc);
          if (got && std::strncmp(cb, "alpha", 5) == 0) edition.replace(0, 10, "Pi ALPHA");         // « Pi Edition » -> « Pi ALPHA » (14 car. x 6 px = 84 px < 128)
          else if (got && std::strncmp(cb, "stable", 6) == 0) edition.replace(0, 10, "Pi STABLE");   // « Pi STABLE v3.93 » (16 car. x 6 px = 96 px)
        }
      }
    }
    display.setBrightness8(cfg.brightness8());
    playBootAnimation(display, fs, cfg, edition, [] { return g_stop != 0; });
  }

  Engine engine(fs, display, cfg);
  engine.begin();
  engine.start();

  CommandQueue queue;
  queue.configure(cfg.getBool("nav_paced", true), cfg.getInt("nav_dwell_ms", 60), cfg.getInt("nav_backlog", 5));
  logf("BOOT", "navigation : %s (nav_dwell_ms=%d nav_backlog=%d)", queue.paced() ? "cadencee, aucun logo saute sauf gros retard" : "comme le firmware (dernier paquet gagne)",
       cfg.getInt("nav_dwell_ms", 60), cfg.getInt("nav_backlog", 5));
  UdpServer udp(queue, cfg, engine.inGameFlag(), engine.zedControl(), engine.themeControl(), engine.gameGifControl());
  engine.setGameGifDoneHook([&udp] { udp.sendGameGifDone(); });  // GIFs du jeu : fin du bloc -> « GGDONE » vers la Recalbox
  // un widget (bloquant) s'arrete des qu'une commande attend ; pendant ce temps la presence UDP (HELLO / PING) est entretenue
  // (SIGTERM / SIGINT arretent aussi le widget en cours : sans cela l'arret attend la fin de toute la sequence)
  engine.setWidgetHooks([&queue, &engine] { return queue.pending() || g_stop || engine.mainTaskPending(); }, [&udp, &engine] {
    udp.tickPresence(nowMs());
    engine.pumpRbw();
  });
  engine.setBrightPreviewStop([&queue, &udp, &engine] {   // v4.08 : apercu de luminosite (Engine::brightPreview)
    udp.tickPresence(nowMs());
    engine.pumpRbw();
    return queue.pendingGeneric() || g_stop;
  });
  engine.setDiagHooks({[&udp] { udp.sendPing(); }, [&udp] { return udp.pongCount(); }, [&udp] { return udp.lastPongMs(); }, [&udp] { return udp.lastPacketMs(); },
                       [&udp] { return udp.gapCount(); }, [&udp] { return udp.activeRecalbox(); }});  // mode diagnostic (action 12, page /config/diag)
  udp.setRxTrace(rxTrace);
  udp.setAlertGate([&engine] { return engine.mode() != Mode::PLAYLIST && !engine.configOpen(); });  // « hors ligne » : jamais pendant la playlist ni la page de configuration
  if (!udp.start(udpPort, helloPort)) logf("BOOT", "ATTENTION : serveur UDP indisponible, le DMD ne recevra aucune commande");

  // flux ZeDMD-WiFi (UDP 3333) + decouverte HTTP /handshake (EmulationStation / Visual Pinball)
  engine.zedmd().start(zedPort);
  WebServer web;
  if (webDir.empty()) {  // <executable>/../../web (build/ -> rpi_daemon/web), sinon ./web
    char exe[512];
    const ssize_t n = readlink("/proc/self/exe", exe, sizeof(exe) - 1);
    std::string base = n > 0 ? std::string(exe, (size_t)n) : std::string(".");
    base = base.substr(0, base.find_last_of('/'));
    webDir = base + "/../web";
  }
  WebConfig webcfg(engine, cfg, fs, udp, web, webDir);
  webcfg.registerRoutes();
  web.start(cfg.getInt("web_port", webPort));
  WifiManager wifi(engine, cfg, fs);
  web.setApProbe([&wifi] { return wifi.apActive(); });   // v4.03 : compteurs d'echecs d'envoi (type +4 en point d'acces)
  if (manageWifi) {
    webcfg.setWifi(&wifi);
    engine.setWifiRecoveryHook([&wifi] { wifi.requestRecovery(); });
    wifi.start();
  }

  // bouton physique (GPIO21) : l'action est executee par la boucle principale ; BTN_* relus a chaque rechargement de config.ini
  Button button([&engine](int a) { engine.postMain([&engine, a] { engine.buttonAction(a); }); });
  button.configure(cfg);
  engine.setReloadHook([&button, &cfg] { button.configure(cfg); });
  webcfg.setButton(&button);
  button.start();

  // v4.07 : recensement anonyme des DMD (nombre, version, branche) dans son propre fil ; config.ini anon_stats=0 : rien (voir census.h)
  Census census(cfg);
  census.start();

  logf("BOOT", "demon pret (carte = %s)", sd.c_str());
  uint64_t lastFallbackMs = 0;
  uint64_t prevLoopEnd = nowMs();
  while (!g_stop && !engine.restartRequested()) {
    const uint64_t loopStart = nowMs();
    if (loopStart - prevLoopEnd > 100) logf("PERF", "boucle principale non rendue pendant %llu ms", (unsigned long long)(loopStart - prevLoopEnd));
    engine.pumpMain();  // taches de la page web (affichage, configuration)
    Cmd c;
    while (queue.take(c, loopStart)) {
      const uint64_t t0 = nowMs();
      engine.handle(c.cmd, c.arg);
      const uint64_t t1 = nowMs();
      // latence = temps entre la reception du paquet et la fin du dessin ; traitement = duree de handle() (SD + dessin + affichage)
      logf("PERF", "%s %s : attente %llu ms, traitement %llu ms", c.cmd.c_str(), c.arg.substr(0, 40).c_str(),
           (unsigned long long)(t0 - c.postedMs), (unsigned long long)(t1 - t0));
    }
    engine.tick();
    const uint64_t now = nowMs();
    udp.tickPresence(now);
    if (engine.takeHelloRequest()) udp.sendHello();  // fin d'un flux ZeDMD : la Recalbox renvoie l'etat (webDmdResume)
    if (udp.takeConnectedEvent()) engine.onRecalboxConnected();  // « RecalBox connectee » 5 s sur l'image de secours, puis le logo seul
    if (udp.takeDisconnectedEvent()) engine.onRecalboxDisconnected();  // « RecalBox hors ligne » : 5 s clignotants, puis la playlist reprend
    if (udp.takePongEvent() && engine.takeDiscForcedPlaylist()) {  // la coupure est terminee : si la playlist a ete FORCEE par elle, resynchronisation de l'etat reel (HELLO)
      const Mode m = engine.mode();
      if (m == Mode::PLAYLIST || m == Mode::PNG || m == Mode::BLACK) {
        logf("CMD", "RecalBox reconnectee (pong recu) -- resync etat reel demande");
        udp.sendHello();
      }
    }

    // filet : Recalbox muette depuis 60 s alors qu'on affiche autre chose que la playlist -> reprise de la playlist
    const uint64_t seen = udp.lastPacketMs();
    // (l'horloge fait partie de la playlist : dans le firmware elle tourne DANS MODE_PLAYLIST, le filet ne doit pas la couper)
    if (seen > 0 && now - seen >= OFFLINE_FALLBACK_MS && engine.mode() != Mode::PLAYLIST && engine.mode() != Mode::CLOCK && engine.mode() != Mode::ZEDMD &&
        now - lastFallbackMs >= 5000 &&
        engine.playlistCount() > 0) {
      lastFallbackMs = now;
      logf("UDP", "injoignable (%llus sans paquet) -> reprise playlist", (unsigned long long)(OFFLINE_FALLBACK_MS / 1000));
      queue.post("default", "");
    }
    std::this_thread::sleep_for(std::chrono::milliseconds(1));
    prevLoopEnd = nowMs();
  }
  logf("BOOT", "arret (%s)", engine.restartRequested() ? "redemarrage demande" : "signal");
  button.stop();
  wifi.stop();
  web.stop();
  web.setApProbe(nullptr);   // wifi est detruit avant web : plus de sonde apres l'arret du serveur
  udp.stop();
  engine.zedmd().stop();
  const bool relaunch = engine.restartRequested();
  // image noire presentee AVANT de quitter. La destruction de la matrice hzeller (~RGBMatrix) peut rester bloquee a 100 % de CPU dans
  // WaitPulseFinished (constate le 19/10 : « Enregistrer et redemarrer » -> demon jamais relance, ecran vide) : en cas de relance on ne la
  // detruit PAS (exec remet tout a zero), sinon une alarme de 3 s tue le processus si elle ne rend pas la main.
  display.clearScreen();
  display.show();
  std::this_thread::sleep_for(std::chrono::milliseconds(60));
  if (!relaunch) {
    alarm(3);
    delete backend;  // efface les dalles
  }
  if (relaunch) {  // le demon se relance lui-meme (sans service systemd rien ne le ferait ; avec systemd le PID reste le meme, Restart= n'intervient pas)
    logf("BOOT", "relance du demon");
    for (int fd = 3; fd < 1024; fd++) close(fd);  // aucune socket heritee (le port 3333 / 5005 / 80 doit pouvoir etre relie)
    std::vector<char *> av;
    for (const std::string &a : origArgs) av.push_back(const_cast<char *>(a.c_str()));
    av.push_back(nullptr);
    execv(exePath.c_str(), av.data());
    logf("BOOT", "relance impossible (execv)");
  }
  return 0;
}
