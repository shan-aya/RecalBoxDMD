// webserver.h -- serveur HTTP du demon (port 80 par defaut). Enveloppe fine sur cpp-httplib : le reste du code n'inclut jamais
// httplib.h (compilation lente sur le Pi 3B). Jalon 4 : GET /handshake (decouverte ZeDMD-WiFi). Jalon 6 : la page de
// configuration (~55 routes) s'enregistre ici, avec un pool de threads (le firmware etait mono-connexion).
#pragma once
#include <functional>
#include <map>
#include <memory>
#include <string>
#include <thread>

struct WebRequest {
  std::string method, path, body;
  std::map<std::string, std::string> params;  // requete + formulaire
};
struct WebReply {
  int status = 200;
  std::string contentType = "text/plain";
  std::string body;
};
using WebHandler = std::function<WebReply(const WebRequest &)>;

class WebServer {
 public:
  WebServer();
  ~WebServer();
  void get(const std::string &path, WebHandler h);
  void post(const std::string &path, WebHandler h);
  bool start(int port);  // thread dedie ; false si le port est indisponible
  void stop();

 private:
  struct Impl;
  std::unique_ptr<Impl> impl_;
  std::thread th_;
};
