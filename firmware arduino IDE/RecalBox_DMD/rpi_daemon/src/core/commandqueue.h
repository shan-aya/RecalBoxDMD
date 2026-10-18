// commandqueue.h -- file de commandes entre le thread reseau et la boucle principale. Meme principe que les
// « slots » du firmware : default / system / game ont chacun un emplacement dedie (le dernier ecrase le precedent du
// MEME type, jamais d'un autre type), toutes les autres commandes partagent UN emplacement generique (pendingCmd).
// Priorite de lecture : default, system, game, puis generique (processPendingMqttCommand, v96).
#pragma once
#include <mutex>
#include <string>

struct Cmd {
  std::string cmd, arg;
};

class CommandQueue {
 public:
  void post(const std::string &cmd, const std::string &arg) {
    std::lock_guard<std::mutex> lk(m_);
    if (cmd == "default") hasDefault_ = true;
    else if (cmd == "system") { hasSystem_ = true; systemArg_ = arg; }
    else if (cmd == "game") { hasGame_ = true; gameArg_ = arg; }
    else { hasGeneric_ = true; generic_ = {cmd, arg}; }
  }
  bool take(Cmd &out) {
    std::lock_guard<std::mutex> lk(m_);
    if (hasDefault_) { hasDefault_ = false; out = {"default", ""}; return true; }
    if (hasSystem_) { hasSystem_ = false; out = {"system", systemArg_}; return true; }
    if (hasGame_) { hasGame_ = false; out = {"game", gameArg_}; return true; }
    if (hasGeneric_) { hasGeneric_ = false; out = generic_; return true; }
    return false;
  }
  bool pending() {
    std::lock_guard<std::mutex> lk(m_);
    return hasDefault_ || hasSystem_ || hasGame_ || hasGeneric_;
  }

 private:
  std::mutex m_;
  bool hasDefault_ = false, hasSystem_ = false, hasGame_ = false, hasGeneric_ = false;
  std::string systemArg_, gameArg_;
  Cmd generic_;
};
