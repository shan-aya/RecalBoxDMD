// census.h -- recensement anonyme des DMD (nombre, version, branche), meme protocole que le firmware ESP32 4.41 / 4.32
// (F:\RETROBOXLED_stats\README.md). Fil separe : aucun effet sur l'affichage ni sur la boucle principale.
//   id    = 16 premiers octets de SHA-256("rbdmd:" + numero de serie du processeur), en hexadecimal minuscule
//   al    = empreintes des MAC des interfaces physiques (meme forme que l'ESP32) : le serveur relie ainsi les lignes
//           creees par le toolkit (qui ne voit que la MAC) a ce Pi
// Envoi seulement si la version ou la branche a change depuis le dernier envoi reussi (204), ou si celui-ci date de plus
// de 30 jours ; etat dans <installation>/census_state (hors carte media). config.ini anon_stats=0 : rien.
#pragma once
#include <condition_variable>
#include <mutex>
#include <string>
#include <thread>

class Config;

class Census {
 public:
  explicit Census(const Config &cfg) : cfg_(cfg) {}  // installation = <prefixe>/bin/dmd_daemon -> <prefixe> (PI_VERSION, PI_CHANNEL)
  ~Census() { stop(); }
  void start();
  void stop();

  // Utilitaires exposes pour les essais
  static std::string sha256Hex16(const std::string &in);  // 32 caracteres hexadecimaux minuscules

 private:
  void run();
  int checkOnce();  // secondes avant la prochaine verification
  bool sleepFor(int seconds);  // false = arret demande

  const Config &cfg_;
  std::string prefix_;
  std::thread th_;
  std::mutex m_;
  std::condition_variable cv_;
  bool stop_ = false;
  int failStreak_ = 0;
};
