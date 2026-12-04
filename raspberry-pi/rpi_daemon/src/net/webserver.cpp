#include "webserver.h"

#include <httplib.h>

#include <algorithm>
#include <cctype>
#include <cerrno>
#include <chrono>
#include <cstring>
#include <memory>
#include <mutex>

#include "log.h"
#include "netutil.h"

struct WebServer::Impl {
  httplib::Server svr;
  std::function<void(WebReply &)> filter;
};

WebServer::WebServer() : impl_(new Impl) {}
WebServer::~WebServer() { stop(); }

namespace {
// v4.03 -- COMPTEURS D'ECHECS D'ENVOI DES PAGES (port des compteurs du firmware ESP32 4.29 / 4.37) : le corps de chaque reponse part par
// blocs via un fournisseur de contenu cpp-httplib, dont l'ecriture renvoie false quand le client ne recoit plus (delai d'ecriture
// depasse = blocage, ou connexion perdue). Le premier refus est compte (type 1 blocage, 2 erreur TCP ; +4 si point d'acces) et garde
// dans les 3 derniers abandons. Pas de type 3 (lecture SD) : les pages sont deja en memoire quand l'envoi commence.
struct SendFail { uint64_t atS; uint64_t sent, total; int err, rssi, kind; char what[12]; };
std::mutex g_sfMu;
SendFail g_sf[3];
unsigned g_sfHead = 0, g_sfCount = 0, g_sfStall = 0, g_sfErr = 0;
std::function<bool()> g_apProbe;
uint64_t nowSec() { return (uint64_t)std::chrono::duration_cast<std::chrono::seconds>(std::chrono::steady_clock::now().time_since_epoch()).count(); }

void noteSendFail(const std::string &path, size_t sent, size_t total, int err) {
  const bool stall = (err == 0 || err == EAGAIN || err == EWOULDBLOCK || err == ETIMEDOUT);
  std::function<bool()> ap;
  {
    std::lock_guard<std::mutex> lk(g_sfMu);
    ap = g_apProbe;
  }
  const bool inAp = ap && ap();
  const WifiLink w = wifiLink();   // chemin d'echec seulement (lance `iw`)
  std::string what = path;
  const size_t sl = what.find_last_of('/');
  if (sl != std::string::npos && sl + 1 < what.size()) what = what.substr(sl + 1);
  if (what.empty() || what == "/") what = "index";
  for (char &c : what)
    if (c == '"' || c == '\\' || (unsigned char)c < 0x20) c = '_';   // va dans du JSON
  std::lock_guard<std::mutex> lk(g_sfMu);
  if (stall) g_sfStall++; else g_sfErr++;
  SendFail &f = g_sf[g_sfHead];
  f.atS = nowSec(); f.sent = sent; f.total = total; f.err = err; f.rssi = w.up ? w.rssi : 0; f.kind = (stall ? 1 : 2) | (inAp ? 4 : 0);
  std::strncpy(f.what, what.c_str(), sizeof(f.what) - 1); f.what[sizeof(f.what) - 1] = 0;
  g_sfHead = (g_sfHead + 1) % 3; if (g_sfCount < 3) g_sfCount++;
  logf("WEB", "envoi abandonne : %s a %zu/%zu octets, errno=%d (%s)", path.c_str(), sent, total, err, stall ? "blocage" : "erreur TCP");
}

// Types que cpp-httplib compresse (gzip / brotli) : pour ceux-la, quand le client accepte la compression, envoi par blocs successifs
// (fournisseur « chunked », compresse comme avant) ; sinon longueur annoncee (Content-Length conserve : toolkit, telechargements).
bool compressible(const std::string &ct) {
  return ct.rfind("text/", 0) == 0 || ct.find("json") != std::string::npos || ct.find("javascript") != std::string::npos ||
         ct.find("xml") != std::string::npos || ct.find("svg") != std::string::npos;
}
WebRequest toRequest(const httplib::Request &req) {
  WebRequest r;
  r.method = req.method;
  r.path = req.path;
  r.body = req.body;
  r.remoteAddr = req.remote_addr;
  r.localAddr = req.local_addr;
  for (const auto &p : req.params) r.params[p.first] = p.second;
  for (const auto &f : req.files) {
    if (f.second.filename.empty()) r.params[f.first] = f.second.content;  // champ texte d'un formulaire multipart
    else r.files.push_back({f.first, f.second.filename, f.second.content_type, f.second.content});
  }
  for (const auto &h : req.headers) {
    std::string k = h.first;
    for (char &c : k) c = (char)std::tolower((unsigned char)c);
    r.headers[k] = h.second;
  }
  return r;
}
void fill(const httplib::Request &req, const WebReply &rep, httplib::Response &res) {
  res.status = rep.status;
  res.set_header("Cache-Control", "no-cache");
  for (const auto &h : rep.headers) res.set_header(h.first.c_str(), h.second.c_str());
  if (rep.body.empty() || req.path == "/handshake") {   // corps vide, ou decouverte ZeDMD (client libzedmd) : envoi d'origine
    res.set_content(rep.body, rep.contentType);
    return;
  }
  auto body = std::make_shared<std::string>(rep.body);
  const std::string path = req.path;
  const std::string ae = req.get_header_value("Accept-Encoding");
  const bool chunked = compressible(rep.contentType) && (ae.find("gzip") != std::string::npos || ae.find("br") != std::string::npos);
  if (chunked) {
    auto off = std::make_shared<size_t>(0);
    res.set_chunked_content_provider(rep.contentType, [body, path, off](size_t, httplib::DataSink &sink) {
      if (*off >= body->size()) { sink.done(); return true; }
      const size_t n = std::min<size_t>(16384, body->size() - *off);
      errno = 0;
      if (!sink.write(body->data() + *off, n)) { noteSendFail(path, *off, body->size(), errno); return false; }
      *off += n;
      return true;
    });
  } else {
    res.set_content_provider(body->size(), rep.contentType, [body, path](size_t offset, size_t length, httplib::DataSink &sink) {
      const size_t n = std::min<size_t>(16384, length);
      errno = 0;
      if (!sink.write(body->data() + offset, n)) { noteSendFail(path, offset, body->size(), errno); return false; }
      return true;
    });
  }
}
}  // namespace

void WebServer::get(const std::string &path, WebHandler h) {
  impl_->svr.Get(path, [h, im = impl_.get()](const httplib::Request &req, httplib::Response &res) { WebReply rep = h(toRequest(req)); if (im->filter) im->filter(rep); fill(req, rep, res); });
}
void WebServer::post(const std::string &path, WebHandler h) {
  impl_->svr.Post(path, [h, im = impl_.get()](const httplib::Request &req, httplib::Response &res) { WebReply rep = h(toRequest(req)); if (im->filter) im->filter(rep); fill(req, rep, res); });
}

void WebServer::setReplyFilter(std::function<void(WebReply &)> f) { impl_->filter = std::move(f); }

void WebServer::setApProbe(std::function<bool()> f) {
  std::lock_guard<std::mutex> lk(g_sfMu);
  g_apProbe = std::move(f);
}

std::string WebServer::sendFailJson() {
  std::lock_guard<std::mutex> lk(g_sfMu);
  std::string o = ",\"wf\":[" + std::to_string(g_sfStall) + "," + std::to_string(g_sfErr) + ",0],\"wfl\":[";
  const uint64_t now = nowSec();
  for (unsigned i = 0; i < g_sfCount; i++) {
    const SendFail &f = g_sf[(g_sfHead + 3 - 1 - i) % 3];
    if (i) o += ",";
    o += "[" + std::to_string((unsigned long long)(now - f.atS)) + ",\"" + f.what + "\"," + std::to_string((unsigned long long)f.sent) + "," +
         std::to_string((unsigned long long)f.total) + "," + std::to_string(f.err) + "," + std::to_string(f.rssi) + "," + std::to_string(f.kind) + "]";
  }
  return o + "]";
}

bool WebServer::start(int port) {
  if (!impl_->svr.bind_to_port("0.0.0.0", port)) {
    logf("WEB", "port %d indisponible (deja utilise, ou droits insuffisants)", port);
    return false;
  }
  th_ = std::thread([this] { impl_->svr.listen_after_bind(); });
  logf("WEB", "serveur HTTP sur le port %d", port);
  return true;
}

void WebServer::stop() {
  impl_->svr.stop();
  if (th_.joinable()) th_.join();
}
