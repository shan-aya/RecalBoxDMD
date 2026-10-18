// dmd_daemon -- le demon RecalBoxDMD pour Raspberry Pi : remplace l'ESP32.
//   dmd_daemon --sd /home/pi/dmd/sd [--udp-port 5005] [--hello-port 5006] [--no-panel] [--led-* ...]
// Boucle principale (equivalent de loop()) : applique les commandes recues par UDP, avance l'animation, entretient la
// presence (HELLO/PING). Le thread reseau ne fait que poster dans la file de commandes.
#include <csignal>
#include <chrono>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <thread>

#include "backend_png.h"
#include "commandqueue.h"
#include "config.h"
#include "display.h"
#include "engine.h"
#include "log.h"
#include "sdfs.h"
#include "udpserver.h"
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
  std::string sd = "/home/pi/dmd/sd";
  int udpPort = 5005, helloPort = 5006;
  bool noPanel = false;
  std::string pngOut;  // --png-out FICHIER : sans dalles, ecrit l'image courante (zoom 4) a chaque affichage (tests)

#ifdef WITH_HZELLER
  rgb_matrix::RGBMatrix::Options opt = HzellerBackend::defaultOptions();
  rgb_matrix::RuntimeOptions rt = HzellerBackend::defaultRuntime();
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
    else if (!std::strcmp(argv[i], "--no-panel")) noPanel = true;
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
  if (!noPanel) backend = new HzellerBackend(opt, rt);
#else
  noPanel = true;
#endif
  if (!backend) backend = pngOut.empty() ? static_cast<Backend *>(new NullBackend()) : new PngBackend(pngOut, 4);
  Display display(backend);
  if (!display.begin()) {
    std::fprintf(stderr, "initialisation de l'affichage impossible\n");
    return 1;
  }

  Engine engine(fs, display, cfg);
  engine.begin();
  engine.start();

  CommandQueue queue;
  UdpServer udp(queue, cfg, engine.inGameFlag());
  if (!udp.start(udpPort, helloPort)) logf("BOOT", "ATTENTION : serveur UDP indisponible, le DMD ne recevra aucune commande");

  logf("BOOT", "demon pret (carte = %s)", sd.c_str());
  uint64_t lastFallbackMs = 0;
  while (!g_stop && !engine.restartRequested()) {
    Cmd c;
    while (queue.take(c)) engine.handle(c.cmd, c.arg);
    engine.tick();
    const uint64_t now = nowMs();
    udp.tickPresence(now);

    // filet : Recalbox muette depuis 60 s alors qu'on affiche autre chose que la playlist -> reprise de la playlist
    const uint64_t seen = udp.lastPacketMs();
    if (seen > 0 && now - seen >= OFFLINE_FALLBACK_MS && engine.mode() != Mode::PLAYLIST && now - lastFallbackMs >= 5000 &&
        engine.playlistCount() > 0) {
      lastFallbackMs = now;
      logf("UDP", "injoignable (%llus sans paquet) -> reprise playlist", (unsigned long long)(OFFLINE_FALLBACK_MS / 1000));
      queue.post("default", "");
    }
    std::this_thread::sleep_for(std::chrono::milliseconds(1));
  }
  logf("BOOT", "arret (%s)", engine.restartRequested() ? "redemarrage demande" : "signal");
  udp.stop();
  delete backend;  // efface les dalles
  return 0;
}
