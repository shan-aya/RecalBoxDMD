// webmedia.cpp -- routes « medias » de la configuration web : playlists, dossiers de GIF, televersement, citations, couleurs d'horloge en direct.
// Portage de handleWebConfigListPlaylists / ListGifDirs / GeneratePlaylist / PlaylistDirs / DeletePlaylist / AddToPlaylistsBatch / CreateFolder /
// Upload / DeleteFolders et des routes de citations du firmware. Le cache maitre cache_master_gifs.dat n'existe pas ici (le Pi relit les dossiers
// en quelques instants) ; la generation reste asynchrone (« STARTED » puis /generate-playlist-status) car la page attend ce contrat.
#include <algorithm>
#include <atomic>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <filesystem>
#include <fstream>
#include <mutex>
#include <set>
#include <sstream>
#include <thread>

#include <unistd.h>

#include "boot_seasons.h"
#include "log.h"
#include "seasons.h"
#include "webconfig.h"

namespace fs = std::filesystem;

namespace {
// v4.03 -- REECRITURE SURE D'UNE PLAYLIST (port de la lecon du firmware ESP32 4.29 / 4.37) : avant, /delete-folders et /delete-files
// reecrivaient la playlist PAR-DESSUS l'original sans verifier l'ecriture (carte pleine, erreur = playlist tronquee ou vide). Desormais :
// fichier temporaire, ecriture verifiee, fsync (une coupure de courant juste apres ne laisse pas un fichier vide sur la FAT), puis
// renommage. Le moindre echec laisse l'original intact et renvoie false.
bool writeFileAtomic(const std::string &realPath, const std::string &content) {
  const std::string tmp = realPath + ".tmp";
  FILE *f = std::fopen(tmp.c_str(), "wb");
  if (!f) return false;
  bool ok = std::fwrite(content.data(), 1, content.size(), f) == content.size();
  ok = (std::fflush(f) == 0) && ok;
  ok = (fsync(fileno(f)) == 0) && ok;
  ok = (std::fclose(f) == 0) && ok;
  if (!ok || std::rename(tmp.c_str(), realPath.c_str()) != 0) {
    std::remove(tmp.c_str());
    logf("WEB", "ABANDON reecriture %s (ecriture / remplacement impossible) : playlist inchangee", realPath.c_str());
    return false;
  }
  return true;
}

std::string jsonEsc(const std::string &s) {
  std::string out;
  for (char c : s) {
    if (c == '"') out += "\\\"";
    else if (c == '\\') out += "\\\\";
    else if (c == '\r') out += "\\r";
    else if (c == '\n') out += "\\n";
    else if (c == '\t') out += "\\t";
    else out += c;
  }
  return out;
}

// nom de dossier / de fichier sur : ni chemin, ni « .. », ni controle (le firmware ne verifiait rien ; ici le demon tourne en root sur le reseau)
bool safeName(const std::string &n) {
  if (n.empty() || n == "." || n == ".." || n.find('/') != std::string::npos || n.find('\\') != std::string::npos) return false;
  for (unsigned char c : n)
    if (c < 32) return false;
  return true;
}
std::string baseName(std::string n) {
  size_t p = n.find_last_of("/\\");
  if (p != std::string::npos) n = n.substr(p + 1);
  return n;
}
bool langOk(const std::string &l) { return l == "fr" || l == "en" || l == "es"; }
// /gifs/_boot/ (animations de demarrage) : dossier PROTEGE, comme sur le firmware v383 : masque dans la liste des dossiers, suppression refusee, et seuls les 6 fichiers d'animation connus
// peuvent y etre envoyes (Mode 19 de la boite a outils).
bool bootDirProtected(const std::string &d) { return toLower(trim(d)) == "_boot"; }
bool bootAnimNameOk(const std::string &n) {
  static const char *ok[] = {"boot_anim.raw565pack", "boot_halloween.raw565pack", "boot_noel.raw565pack", "boot_nouvelan.raw565pack", "boot_valentin.raw565pack", "boot_paques.raw565pack"};
  for (const char *k : ok)
    if (toLower(n) == k) return true;
  return false;
}
// v3.75 : logo personnalise d'un jeu (kind=logo). Systeme : [A-Za-z0-9_-], 48 max, jamais « _defaults » ni un dossier cache. Fichier : <jeu>.raw565 ou <jeu> = nom de la ROM sans extension
// deja assaini par le toolkit (espaces supprimes, \/:*?"<>| remplaces) ; ASCII imprimable seulement (la FAT du Pi est montee en iocharset=ascii), jamais de « . » ni de « _ » en tete.
bool logoSysOk(const std::string &s) {
  if (s.empty() || s.size() > 48 || s[0] == '_' || s[0] == '.') return false;
  for (char c : s)
    if (!((c >= 'a' && c <= 'z') || (c >= 'A' && c <= 'Z') || (c >= '0' && c <= '9') || c == '_' || c == '-')) return false;
  return true;
}
// v3.93 : noms non ASCII (accents, espace insecable U+00A0 des ROM vpinball) acceptes SEULEMENT si la partition est montee en iocharset=utf8 (positionne au demarrage, voir registerMediaRoutes) ;
// sinon la regle ASCII d'origine reste en vigueur (un nom non ASCII y serait ecrit en erreur ou introuvable). UTF-8 strict : pas de sequence tronquee/surlongue, pas de substitut, pas de C1 (U+0080-009F), 127 octets max.
bool g_fatUtf8 = false;
bool validUtf8(const std::string &s) {
  for (size_t i = 0; i < s.size();) {
    const unsigned char c = s[i];
    size_t len = c < 0x80 ? 1 : (c >= 0xC2 && c <= 0xDF) ? 2 : (c >= 0xE0 && c <= 0xEF) ? 3 : (c >= 0xF0 && c <= 0xF4) ? 4 : 0;
    if (!len || i + len > s.size()) return false;
    uint32_t cp = len == 1 ? c : len == 2 ? (c & 0x1F) : len == 3 ? (c & 0x0F) : (c & 0x07);
    for (size_t k = 1; k < len; k++) {
      const unsigned char d = s[i + k];
      if ((d & 0xC0) != 0x80) return false;
      cp = (cp << 6) | (d & 0x3F);
    }
    if ((len == 3 && cp < 0x800) || (len == 4 && (cp < 0x10000 || cp > 0x10FFFF)) || (cp >= 0xD800 && cp <= 0xDFFF) || (cp >= 0x80 && cp <= 0x9F)) return false;
    i += len;
  }
  return true;
}
bool logoNameOk(const std::string &n) {
  if (n.size() <= 7 || n.size() > 127 || n.compare(n.size() - 7, 7, ".raw565") != 0) return false;
  if (n[0] == '.' || n[0] == '_') return false;
  for (unsigned char c : n)
    if (c <= 32 || c == 127 || (c >= 128 && !g_fatUtf8) || (c < 128 && std::strchr("\\/:*?\"<>|", c))) return false;
  return !g_fatUtf8 || validUtf8(n);
}
// v3.82 (non publiee) : ANIMATION de navigation d'un jeu = <jeu>.raw565pack (2 a 600 images de 8192 octets) + <jeu>.meta (2 octets par image : delai en ms), memes regles de nom que le logo fixe ;
// le meta (si non nul) renseigne *meta. Ces deux fichiers passent par kind=logo comme le .raw565.
bool logoAnimNameOk(const std::string &n, bool *meta) {
  size_t ext = 0;
  bool m = false;
  if (n.size() > 11 && n.compare(n.size() - 11, 11, ".raw565pack") == 0) ext = 11;
  else if (n.size() > 5 && n.compare(n.size() - 5, 5, ".meta") == 0) { ext = 5; m = true; }
  else return false;
  if (meta) *meta = m;
  return logoNameOk(n.substr(0, n.size() - ext) + ".raw565");
}
// v3.84 : contenu de /systems/_defaults/ envoye par le toolkit (Wi-Fi) : themes de logos (_themes/<theme>/[l_xx|r_xx/]<systeme>.raw565, _index.bin, _source.json, _package.json), images par defaut, caches.
// rel = chemin RELATIF sous /systems/_defaults ("." = la racine) : 1 a 4 composants de [A-Za-z0-9._@-] (64 max), jamais « .. » ni composant cache. Les noms de fichiers suivent les memes regles.
bool defaultsNameOk(const std::string &n) {
  if (n.empty() || n.size() > 96 || n == "." || n == ".." || n[0] == '.') return false;
  for (char c : n)
    if (!((c >= 'a' && c <= 'z') || (c >= 'A' && c <= 'Z') || (c >= '0' && c <= '9') || c == '_' || c == '-' || c == '.' || c == '@' || c == '+')) return false;   // « + » : msx2+.raw565
  return true;
}
bool defaultsRelOk(const std::string &rel, std::string *norm) {
  std::string out;
  if (rel != ".") {
    size_t start = 0;
    int depth = 0;
    while (start <= rel.size()) {
      const size_t sl = rel.find('/', start);
      const std::string seg = sl == std::string::npos ? rel.substr(start) : rel.substr(start, sl - start);
      if (!defaultsNameOk(seg) || seg.size() > 64 || ++depth > 4) return false;
      out += "/" + seg;
      if (sl == std::string::npos) break;
      start = sl + 1;
    }
  }
  if (norm) *norm = out;
  return true;
}
// extensions admises dans _defaults et plafond de taille de chacune (octets)
bool endsWithNoCase(const std::string &s, const std::string &suf);
size_t defaultsLimit(const std::string &n) {
  if (endsWithNoCase(n, ".raw565")) return 16384;
  if (endsWithNoCase(n, ".raw565pack")) return 600u * 8192u;
  if (endsWithNoCase(n, ".bin") || endsWithNoCase(n, ".dat") || endsWithNoCase(n, ".json") || endsWithNoCase(n, ".txt")) return 262144;
  return 0;
}
std::string slug(const std::string &in) {  // minuscules, [a-z0-9_-], espaces -> '-', 24 car. max
  std::string o;
  for (size_t i = 0; i < in.size() && o.size() < 24; i++) {
    char c = in[i];
    if (c >= 'A' && c <= 'Z') c = (char)(c + 32);
    if ((c >= 'a' && c <= 'z') || (c >= '0' && c <= '9') || c == '-' || c == '_') o += c;
    else if (c == ' ') o += '-';
  }
  return o;
}
std::vector<std::string> splitCsv(const std::string &s) {
  std::vector<std::string> v;
  size_t start = 0;
  while (start <= s.size()) {
    const size_t c = s.find(',', start);
    std::string t = trim(c == std::string::npos ? s.substr(start) : s.substr(start, c - start));
    if (!t.empty()) v.push_back(t);
    if (c == std::string::npos) break;
    start = c + 1;
  }
  return v;
}
// v3.92 : liste de noms de fichiers d'une requete. sep=nl : UN NOM PAR LIGNE (accepte les virgules) ; sinon liste CSV comme avant.
std::vector<std::string> splitFileList(const WebRequest &r, const char *key) {
  const std::string v = r.arg(key);
  if (r.arg("sep") != "nl") return splitCsv(v);
  std::vector<std::string> out;
  std::istringstream in(v);
  std::string line;
  while (std::getline(in, line)) {
    while (!line.empty() && (line.back() == '\r')) line.pop_back();
    if (!line.empty()) out.push_back(line);
  }
  return out;
}
bool endsWithNoCase(const std::string &s, const std::string &suf) {
  if (s.size() < suf.size()) return false;
  for (size_t i = 0; i < suf.size(); i++)
    if (std::tolower((unsigned char)s[s.size() - suf.size() + i]) != std::tolower((unsigned char)suf[i])) return false;
  return true;
}
WebReply text(int status, const std::string &body) {
  WebReply r;
  r.status = status;
  r.body = body;
  return r;
}
WebReply json(const std::string &body) {
  WebReply r;
  r.contentType = "application/json";
  r.body = body;
  return r;
}
}  // namespace

// generation de playlist en tache de fond : la page l'interroge toutes les 700 ms
struct WebConfig::PlGen {
  std::atomic<bool> active{false}, done{false}, stop{false};
  std::mutex m;  // protege les chaines et compteurs ci-dessous
  std::string dir, result, name;
  int dirIdx = 0, totalDirs = 0, gifs = 0, curDirGifs = 0;
  std::thread th;
  ~PlGen() {
    if (th.joinable()) th.join();
  }
};

void WebConfig::registerMediaRoutes() {
  gen_ = std::make_shared<PlGen>();
  g_fatUtf8 = fs_.utf8Names();   // v3.93 : fixe pour la vie du processus (un changement de montage passe par un redemarrage du service)
  eng_.setWebBusyHook([gen = gen_] { return gen->active.load(); });  // generation de playlist en cours : le DMD ne reprend pas tout seul (Engine::tickWebWatchdog)

  // chemin reel (insensible a la casse pour ce qui existe, tel quel pour ce qu'on cree)
  auto real = [this](const std::string &sdPath) {
    const std::string r = fs_.resolve(sdPath);
    return r.empty() ? fs_.root() + sdPath : r;
  };
  auto ensureDir = [real](const std::string &sdPath) {
    std::error_code ec;
    fs::create_directories(real(sdPath), ec);
    return !ec;
  };

  web_.any("/lsplaylists", [this](const WebRequest &) {
    if (gen_->active) return json("[]");  // rafraichissement silencieux pendant une generation
    std::vector<std::string> names;
    for (const std::string &n : fs_.list("/playlists"))
      if (n.size() > 4 && n.compare(n.size() - 4, 4, ".txt") == 0 && n.compare(0, 8, "_saison_") != 0) names.push_back(n);  // v3.77 : sans la playlist mixee generee
    std::sort(names.begin(), names.end());
    std::string j = "[";
    for (size_t i = 0; i < names.size(); i++) j += (i ? "," : "") + std::string("\"") + jsonEsc(names[i]) + "\"";
    return json(j + "]");
  });
  web_.any("/lsgifdirs", [this](const WebRequest &) {
    if (gen_->active) return json("[]");
    std::vector<std::string> names;
    for (const std::string &n : fs_.list("/gifs"))
      if (fs_.isDir("/gifs/" + n) && !bootDirProtected(n)) names.push_back(n);
    std::sort(names.begin(), names.end());
    std::string j = "[";
    for (size_t i = 0; i < names.size(); i++) j += (i ? "," : "") + std::string("\"") + jsonEsc(names[i]) + "\"";
    return json(j + "]");
  });

  // --- generation d'une playlist : /gifs/<dossier>/*.gif de chaque dossier coche, precedee du marqueur « # FULL:<dossiers> »
  web_.post("/generate-playlist", [this, real, ensureDir](const WebRequest &r) {
    if (gen_->active) return text(409, "ERR: generation deja en cours");
    if (!r.has("name") || !r.has("dirs")) return text(400, "ERR: manque nom ou dirs");
    const std::string name = r.arg("name");
    if (!safeName(name)) return text(400, "ERR: nom de playlist invalide");
    std::vector<std::string> dirs;
    for (const std::string &d : splitCsv(r.arg("dirs")))
      if (safeName(d)) dirs.push_back(d);
    std::string marker;
    for (const std::string &d : dirs) marker += (marker.empty() ? "" : ",") + d;
    if (gen_->th.joinable()) gen_->th.join();
    {
      std::lock_guard<std::mutex> lk(gen_->m);
      gen_->name = name;
      gen_->dir.clear();
      gen_->result.clear();
      gen_->dirIdx = 0;
      gen_->totalDirs = (int)dirs.size();
      gen_->gifs = gen_->curDirGifs = 0;
    }
    gen_->stop = false;
    gen_->done = false;
    gen_->active = true;
    auto gen = gen_;
    gen_->th = std::thread([this, gen, dirs, marker, name, real, ensureDir] {
      ensureDir("/playlists");
      const std::string out = real("/playlists") + "/" + name + ".txt";
      std::ofstream f(out, std::ios::binary | std::ios::trunc);
      std::string msg;
      bool stopped = false;
      if (!f) {
        msg = "ERR: ecriture impossible";
      } else {
        f << "# FULL:" << marker << "\n";
        int total = 0;
        for (size_t i = 0; i < dirs.size() && !stopped; i++) {
          {
            std::lock_guard<std::mutex> lk(gen->m);
            gen->dir = dirs[i];
            gen->dirIdx = (int)i + 1;
            gen->curDirGifs = 0;
          }
          std::vector<std::string> files;
          for (const std::string &n : fs_.list("/gifs/" + dirs[i]))
            if (endsWithNoCase(n, ".gif") && !fs_.isDir("/gifs/" + dirs[i] + "/" + n)) files.push_back(n);
          std::sort(files.begin(), files.end());
          int cur = 0;
          for (const std::string &n : files) {
            if (gen->stop) { stopped = true; break; }
            f << "/gifs/" << dirs[i] << "/" << n << "\n";
            total++;
            cur++;
            std::lock_guard<std::mutex> lk(gen->m);
            gen->curDirGifs = cur;
            gen->gifs = total;
          }
        }
        f.close();
        if (stopped) {
          std::error_code ec;
          fs::remove(out, ec);
          msg = "Generation annulee, playlist supprimee";
        } else {
          msg = "OK: " + std::to_string(total) + " GIFs ajoutes dans la playlist " + name + ".txt";
        }
      }
      logf("WEB", "generate-playlist : %s", msg.c_str());
      {
        std::lock_guard<std::mutex> lk(gen->m);
        gen->result = msg;
      }
      gen->active = false;
      gen->done = true;
    });
    return text(200, "STARTED");
  });
  web_.any("/generate-playlist-status", [this](const WebRequest &) {
    std::lock_guard<std::mutex> lk(gen_->m);
    return json(std::string("{\"active\":") + (gen_->active ? "true" : "false") + ",\"done\":" + (gen_->done ? "true" : "false") + ",\"dir\":\"" +
                jsonEsc(gen_->dir) + "\",\"dirIdx\":" + std::to_string(gen_->dirIdx) + ",\"totalDirs\":" + std::to_string(gen_->totalDirs) +
                ",\"gifs\":" + std::to_string(gen_->gifs) + ",\"curDirGifs\":" + std::to_string(gen_->curDirGifs) + ",\"result\":\"" +
                jsonEsc(gen_->result) + "\"}");
  });
  web_.post("/generate-playlist-stop", [this](const WebRequest &) {
    const bool was = gen_->active;
    if (was) gen_->stop = true;
    return text(200, was ? "OK: arret demande" : "OK: rien a arreter");
  });

  // dossiers distincts references par une playlist (pre-cochage des cases quand on la modifie)
  web_.any("/playlist-dirs", [this](const WebRequest &r) {
    if (gen_->active) return json("[]");
    if (!r.has("name")) return text(400, "ERR: manque nom");
    std::string name = baseName(r.arg("name"));
    const size_t dot = name.find_last_of('.');
    if (dot != std::string::npos && dot > 0) name = name.substr(0, dot);
    if (!safeName(name)) return json("[]");
    std::vector<uint8_t> data;
    if (!fs_.readAll("/playlists/" + name + ".txt", data)) return json("[]");
    std::istringstream in(std::string(data.begin(), data.end()));
    std::string line, seen = ",", j = "[";
    bool first = true;
    while (std::getline(in, line)) {
      line = trim(line);
      if (line.compare(0, 6, "/gifs/") != 0) continue;
      const size_t s2 = line.find('/', 6);
      if (s2 == std::string::npos || s2 <= 6) continue;
      const std::string d = line.substr(6, s2 - 6);
      if (seen.find("," + d + ",") != std::string::npos) continue;
      seen += d + ",";
      j += (first ? "" : ",") + std::string("\"") + jsonEsc(d) + "\"";
      first = false;
    }
    return json(j + "]");
  });

  web_.post("/delete-playlist", [this, real](const WebRequest &r) {
    if (gen_->active) return text(409, "ERR: generation en cours");
    if (!r.has("name")) return text(400, "ERR: manque nom");
    std::string base = baseName(r.arg("name"));
    const size_t dot = base.find_last_of('.');
    if (dot != std::string::npos && dot > 0) base = base.substr(0, dot);
    if (!safeName(base)) return text(400, "ERR: nom invalide");
    int deleted = 0;
    for (const char *ext : {".txt", ".cache", ".sig", ".idx"}) {
      const std::string p = "/playlists/" + base + ext;
      if (fs_.exists(p)) {
        std::error_code ec;
        if (fs::remove(real(p), ec)) deleted++;
      }
    }
    return text(200, "OK: " + std::to_string(deleted) + " fichiers supprimes pour " + r.arg("name"));
  });

  // apres un televersement : ajoute les nouveaux GIF aux playlists qui referencent deja le dossier (ou qui l'ont demande en entier : « # FULL: »)
  web_.post("/add-to-playlists-batch", [this, real](const WebRequest &r) {
    if (gen_->active) return text(409, "ERR: generation de playlist en cours");
    if (!r.has("dir") || !r.has("files")) return text(200, "OK:0");
    const std::string folder = trim(r.arg("dir"));
    if (!safeName(folder)) return text(200, "OK:0");
    std::vector<std::string> cands;
    for (const std::string &f : splitFileList(r, "files"))
      if (safeName(f) && cands.size() < 64) cands.push_back("/gifs/" + folder + "/" + f);
    if (cands.empty()) return text(200, "OK:0");
    int appended = 0;
    for (const std::string &n : fs_.list("/playlists")) {
      if (n.size() <= 4 || n.compare(n.size() - 4, 4, ".txt") != 0) continue;
      const std::string sd = "/playlists/" + n;
      std::vector<uint8_t> data;
      if (!fs_.readAll(sd, data)) continue;
      const std::string all(data.begin(), data.end());
      std::istringstream in(all);
      std::string first, line;
      std::getline(in, first);
      first = trim(first);
      bool wants;
      if (first.compare(0, 7, "# FULL:") == 0) {
        const std::string list = "," + first.substr(7) + ",";
        wants = list.find("," + folder + ",") != std::string::npos;
      } else {
        wants = all.find("/gifs/" + folder + "/") != std::string::npos;  // ancien style : reference deja au moins un fichier du dossier
      }
      if (!wants) continue;
      std::set<std::string> present;
      {
        std::istringstream in2(all);
        while (std::getline(in2, line)) present.insert(trim(line));
      }
      std::string add;
      for (const std::string &c : cands)
        if (!present.count(c)) {
          add += c + "\n";
          appended++;
        }
      if (add.empty()) continue;
      std::ofstream f(real(sd), std::ios::binary | std::ios::app);
      if (!all.empty() && all.back() != '\n') f << "\n";
      f << add;
    }
    return text(200, "OK:" + std::to_string(appended));
  });

  web_.post("/create-folder", [this, real, ensureDir](const WebRequest &r) {
    if (gen_->active) return text(409, "ERR: generation de playlist en cours");
    const std::string d = trim(r.arg("dir"));
    if (d.empty()) return text(400, "ERR: dossier manquant");
    if (!safeName(d)) return text(400, "ERR: nom de dossier invalide");
    if (fs_.exists("/gifs/" + d)) return text(200, "OK: existant");
    const bool ok = ensureDir("/gifs/" + d) && fs_.exists("/gifs/" + d);
    return text(ok ? 200 : 500, ok ? "OK: cree" : "ERR: creation echouee");
  });

  web_.post("/prepare-upload", [](const WebRequest &) { return json("{\"reboot\":false}"); });  // pas de redemarrage pour liberer la memoire : le Pi n'en a pas besoin

  // televersement (multipart) : GIF dans /gifs/<dossier>/, theme de citations (kind=quote, 64 Ko max), fond d'image (kind=qbg : 8192 octets exactement)
  web_.post("/upload", [this, real, ensureDir](const WebRequest &r) {
    std::string results;
    int okCount = 0;
    for (const WebFile &wf : r.files) {
      std::string name = baseName(wf.filename), dir = trim(r.arg("dir"));
      std::string err, path, dirPath;
      const std::string kind = r.arg("kind");
      bool isBg = kind == "qbg", isQuote = kind == "quote", isDef = kind == "defimg", isReels = kind == "reels", isLogo = kind == "logo", isDefaults = kind == "defaults";
      const bool reelsRaw = isReels && name.size() > 7 && name.compare(name.size() - 7, 7, ".raw565") == 0;
      size_t limit = 0;
      bool animMeta = false;
      const bool animFile = isLogo && logoAnimNameOk(name, &animMeta);
      if (gen_->active) err = "ERR: generation de playlist en cours";
      else if (dir.empty()) err = "ERR: dossier cible manquant";
      else if (name.empty()) err = "ERR: nom fichier invalide";
      else if (isReels) {   // v3.74 : logos reels envoyes par le toolkit (Wi-Fi). dir = base | r_us | r_eu | r_jp ; fichiers : <systeme>.raw565 (8192 octets), _index.bin, LISEZMOI.txt
        const bool dirOk = dir == "base" || dir == "r_us" || dir == "r_eu" || dir == "r_jp";
        bool nameOk = name == "_index.bin" || (name == "LISEZMOI.txt" && dir == "base") || (reelsRaw && name.size() <= 48);
        for (size_t i = 0; nameOk && reelsRaw && i < name.size(); i++) {
          const char c = name[i];
          nameOk = (c >= 'a' && c <= 'z') || (c >= '0' && c <= '9') || c == '.' || c == '_' || c == '-';
        }
        if (!dirOk || !nameOk) err = "ERR: logo reel invalide";
        else {
          dirPath = "/systems/_defaults/_themes/logos-reels" + (dir == "base" ? std::string() : "/" + dir);
          limit = reelsRaw ? 8192 : 16384;
        }
      } else if (isDefaults) {   // v3.84 : contenu de systems/_defaults envoye par le toolkit (themes de logos...) ; dir = chemin relatif ("." = racine)
        std::string norm;
        if (!defaultsRelOk(dir, &norm) || !defaultsNameOk(name)) err = "ERR: chemin _defaults invalide";
        else if (!(limit = defaultsLimit(name))) err = "ERR: type de fichier non admis";
        else dirPath = "/systems/_defaults" + norm;
      } else if (isLogo) {   // v3.75 : logo d'un jeu envoye par le toolkit. dir = systeme (doit deja exister) ; ecrit la ou le logo du jeu est deja (plat ou sous-dossier de lettre), sinon dans <lettre|#>/
        if (!logoSysOk(dir) || !fs_.isDir("/systems/" + dir)) err = "ERR: systeme inconnu";
        else if (!animFile && !logoNameOk(name)) err = "ERR: nom de logo invalide";
        else {   // emplacement : la ou se trouve deja un des fichiers du jeu (logo fixe, animation, delais), a plat ou dans le sous-dossier de sa lettre
          const std::string stemName = name.substr(0, name.rfind('.'));
          bool inFlat = false, inSub = false;
          for (const char *e : {".raw565", ".raw565pack", ".meta"}) {
            const std::string fl = "/systems/" + dir + "/" + stemName + e;
            inFlat = inFlat || fs_.exists(fl);
            inSub = inSub || fs_.exists(alphaSubdirPath(fl));
          }
          const std::string sub = alphaSubdirPath("/systems/" + dir + "/" + name);
          dirPath = (!inSub && inFlat) ? "/systems/" + dir : sub.substr(0, sub.rfind('/'));
          limit = animFile ? (animMeta ? 1200u : 600u * 8192u) : 8192u;
        }
      } else if (isDef) {   // image de secours envoyee par le toolkit : nom impose, 8192 octets exactement
        name = "default.raw565";
        dirPath = "/systems/_defaults";
        limit = 8192;
      } else if (isBg) {
        const std::string th = slug(dir);
        if (th.empty()) err = "ERR: nom de fond invalide";
        else {
          name = th + (r.arg("ext") == "col" ? ".col" : ".raw565");
          dirPath = "/widgets/quotes/bg";
          limit = (name.size() > 4 && name.compare(name.size() - 4, 4, ".col") == 0) ? 32 : 8192;
        }
      } else if (isQuote) {
        const std::string lg = r.arg("lang"), th = slug(dir);
        if (!langOk(lg) || th.empty()) err = "ERR: theme invalide";
        else {
          name = th + ".txt";
          dirPath = "/widgets/quotes/" + lg;
          limit = 65536;
        }
      } else {
        if (!safeName(dir) || !safeName(name)) err = "ERR: nom invalide";
        else if (bootDirProtected(dir) && !bootAnimNameOk(name)) err = "ERR: dossier reserve aux animations de demarrage";
        else dirPath = "/gifs/" + dir;
      }
      if (err.empty()) {
        path = dirPath + "/" + name;
        ensureDir(dirPath);
        std::string data = wf.content;
        const size_t sent = data.size();
        if (limit && data.size() > limit) data.resize(limit);
        if (isDef && sent != 8192) {
          err = "ERR: l'image de secours doit faire 8192 octets (128x32 raw565)";
        } else if (isReels && reelsRaw && sent != 8192) {
          err = "ERR: un logo doit faire 8192 octets (128x32 raw565)";
        } else if (isReels && name == "_index.bin" && (sent == 0 || sent % 4 != 0 || sent > 16384)) {
          err = "ERR: index de logos invalide";
        } else if (animFile && (animMeta ? (sent < 4 || sent > limit || sent % 2 != 0) : (sent < 16384 || sent > limit || sent % 8192 != 0))) {
          err = animMeta ? "ERR: delais invalides (2 octets par image, 2 images au moins)" : "ERR: une animation fait 2 a 600 images de 8192 octets";
        } else if (isLogo && !animFile && sent != 8192) {
          err = "ERR: un logo doit faire 8192 octets (128x32 raw565)";
        } else if (isDefaults && sent > limit) {
          err = "ERR: fichier trop gros pour ce type";
        } else if (isReels || isLogo || isDefaults) {   // temporaire puis renommage : un envoi interrompu ne laisse jamais un logo tronque
          const std::string tmp = real(path) + ".tmp";
          {
            std::ofstream f(tmp, std::ios::binary | std::ios::trunc);
            if (!f || !f.write(data.data(), (std::streamsize)data.size())) err = "ERR: ecriture SD impossible";
          }
          if (err.empty() && std::rename(tmp.c_str(), real(path).c_str()) != 0) err = "ERR: remplacement du logo impossible";
          if (!err.empty()) std::remove(tmp.c_str());
        } else if (isDef) {   // temporaire puis renommage : un envoi interrompu ne laisse jamais une image tronquee ; le cache du demon suit la date du fichier
          const std::string tmp = real(path) + ".tmp";
          {
            std::ofstream f(tmp, std::ios::binary | std::ios::trunc);
            if (!f || !f.write(data.data(), (std::streamsize)data.size())) err = "ERR: ecriture SD impossible";
          }
          if (err.empty() && std::rename(tmp.c_str(), real(path).c_str()) != 0) err = "ERR: remplacement de l'image de secours impossible";
          if (!err.empty()) std::remove(tmp.c_str());
        } else if (isBg && name.size() > 7 && name.compare(name.size() - 7, 7, ".raw565") == 0 && data.size() != 8192) {
          err = "ERR: un fond doit faire 8192 octets (128x32 raw565)";
        } else {
          std::ofstream f(real(path), std::ios::binary | std::ios::trunc);
          if (!f || !f.write(data.data(), (std::streamsize)data.size())) err = "ERR: ecriture SD impossible";
        }
        if (err.empty()) logf("WEB", "upload : %s (%zu octets)", path.c_str(), data.size());
      }
      if (!results.empty()) results += ",";
      if (err.empty()) {
        results += "{\"name\":\"" + jsonEsc(name) + "\",\"ok\":true}";
        okCount++;
      } else {
        logf("WEB", "upload echec : %s (%s)", name.c_str(), err.c_str());
        results += "{\"name\":\"" + jsonEsc(name) + "\",\"ok\":false,\"err\":\"" + jsonEsc(err) + "\"}";
      }
    }
    if (results.empty()) return text(400, "ERR: aucun fichier recu");
    return json("{\"ok\":" + std::to_string(okCount) + ",\"files\":[" + results + "]}");
  });

  // v3.84 : lecture / suppression dans systems/_defaults pour le toolkit (Mode 12 : etat des themes d'un Pi en Wi-Fi). Memes regles de chemin que l'envoi (kind=defaults).
  // GET /defaults-list?dir=<rel|.>  -> {"dirs":["a","b"],"files":[{"n":"x.raw565","s":8192}]} (5000 entrees au plus ; dossier absent : listes vides)
  // GET /defaults-file?dir=&name=   -> les octets (404 si absent, 413 au-dela de 256 Ko : jamais de gros fichier lu en memoire)
  // POST /defaults-delete?dir=&name= -> supprime CE fichier (jamais un dossier)
  web_.get("/defaults-list", [this](const WebRequest &r) {
    std::string norm;
    if (!defaultsRelOk(trim(r.arg("dir")), &norm)) return text(400, "ERR: chemin _defaults invalide");
    const std::string base = "/systems/_defaults" + norm;
    std::string dirs, files;
    int n = 0;
    std::vector<std::string> names = fs_.list(base);
    std::sort(names.begin(), names.end());
    for (const std::string &e : names) {
      if (++n > 5000) break;
      if (fs_.isDir(base + "/" + e)) dirs += (dirs.empty() ? "" : ",") + std::string("\"") + jsonEsc(e) + "\"";
      else files += (files.empty() ? "" : ",") + std::string("{\"n\":\"") + jsonEsc(e) + "\",\"s\":" + std::to_string((long long)fs_.fileSize(base + "/" + e)) + "}";
    }
    return json("{\"dirs\":[" + dirs + "],\"files\":[" + files + "]}");
  });
  web_.get("/defaults-file", [this](const WebRequest &r) {
    std::string norm;
    const std::string name = baseName(r.arg("name"));
    if (!defaultsRelOk(trim(r.arg("dir")), &norm) || !defaultsNameOk(name)) return text(400, "ERR: chemin _defaults invalide");
    const std::string path = "/systems/_defaults" + norm + "/" + name;
    const int64_t sz = fs_.fileSize(path);
    if (sz < 0) return text(404, "ERR: fichier absent");
    if (sz > 262144) return text(413, "ERR: fichier trop gros");
    std::vector<uint8_t> data;
    if (!fs_.readAll(path, data)) return text(404, "ERR: fichier illisible");
    WebReply rep;
    rep.contentType = "application/octet-stream";
    rep.body.assign(reinterpret_cast<const char *>(data.data()), data.size());
    return rep;
  });
  web_.post("/defaults-delete", [this, real](const WebRequest &r) {
    std::string norm;
    const std::string name = baseName(r.arg("name"));
    if (!defaultsRelOk(trim(r.arg("dir")), &norm) || !defaultsNameOk(name) || !defaultsLimit(name)) return text(400, "ERR: chemin _defaults invalide");
    if (gen_->active) return text(409, "ERR: generation de playlist en cours");
    const std::string path = "/systems/_defaults" + norm + "/" + name;
    if (!fs_.exists(path) || fs_.isDir(path)) return text(404, "ERR: fichier absent");
    if (std::remove(real(path).c_str()) != 0) return text(500, "ERR: suppression impossible");
    logf("WEB", "defaults supprime : %s", path.c_str());
    return json("{\"deleted\":true}");
  });

  // v3.75 : lecture du logo d'un jeu (onglet Personnalisation du toolkit). Memes regles de nom que l'envoi (kind=logo) ; le logo est cherche dans le sous-dossier de sa lettre, puis a plat.
  // GET /logo-info?dir=<systeme>&name=<jeu>.raw565 -> {"exists":false} ou {"exists":true,"where":"letter"|"flat","size":N,"fnv":"xxxxxxxx"} (FNV-1a 32 bits du fichier entier, comme /boot-anim)
  // GET /logo?dir=<systeme>&name=<jeu>.raw565       -> les octets du fichier (404 si absent)
  auto logoExisting = [this](const std::string &dir, const std::string &name, bool *flatOut) -> std::string {
    if (!logoSysOk(dir) || !(logoNameOk(name) || logoAnimNameOk(name, nullptr))) return "";
    const std::string flat = "/systems/" + dir + "/" + name, sub = alphaSubdirPath(flat);
    *flatOut = !fs_.exists(sub) && fs_.exists(flat);
    return fs_.exists(sub) ? sub : (*flatOut ? flat : std::string());
  };
  web_.get("/logo-info", [this, logoExisting](const WebRequest &r) {
    const std::string dir = trim(r.arg("dir")), name = baseName(r.arg("name"));
    if (!logoSysOk(dir) || !(logoNameOk(name) || logoAnimNameOk(name, nullptr))) return text(400, "ERR: systeme ou nom de logo invalide");
    bool flat = false;
    const std::string path = logoExisting(dir, name, &flat);
    std::vector<uint8_t> data;
    if (path.empty() || !fs_.readAll(path, data)) return json("{\"exists\":false}");
    uint32_t h = 2166136261u;
    for (uint8_t b : data) {
      h ^= b;
      h *= 16777619u;
    }
    char out[144];
    std::snprintf(out, sizeof(out), "{\"exists\":true,\"where\":\"%s\",\"size\":%u,\"fnv\":\"%08x\",\"frames\":%u}", flat ? "flat" : "letter", (unsigned)data.size(), (unsigned)h, (unsigned)(data.size() / 8192));
    return json(out);
  });
  web_.get("/logo", [this, logoExisting](const WebRequest &r) {
    const std::string dir = trim(r.arg("dir")), name = baseName(r.arg("name"));
    if (!logoSysOk(dir) || !logoNameOk(name)) return text(400, "ERR: systeme ou nom de logo invalide");
    bool flat = false;
    const std::string path = logoExisting(dir, name, &flat);
    std::vector<uint8_t> data;
    if (path.empty() || !fs_.readAll(path, data)) return text(404, "ERR: logo absent");
    WebReply rep;
    rep.contentType = "application/octet-stream";
    rep.body.assign(reinterpret_cast<const char *>(data.data()), data.size());
    return rep;
  });

  // v3.91 (non publiee) : GET /logos-list?dir=<systeme> -> {"sys":true,"static":["jeu1",...],"anim":["jeu2",...]} : les jeux du systeme qui ont un logo (.raw565) ou une animation (.raw565pack) SUR LE PI,
  // a plat ou dans un sous-dossier de lettre (« A », « # »). {"sys":false,...} si le dossier du systeme n'existe pas (le Pi ne le possede pas : /upload?kind=logo le refuserait aussi). Un seul aller-retour
  // a la place d'un /logo-info par jeu : le toolkit (onglet Personnalisation) lisait jusqu'a 12 000 jeux un par un pour savoir lesquels avaient un logo. Lecture SEULE, 200 000 noms au plus.
  web_.get("/logos-list", [this](const WebRequest &r) {
    const std::string dir = trim(r.arg("dir"));
    if (!logoSysOk(dir)) return text(400, "ERR: systeme invalide");
    const std::string base = "/systems/" + dir;
    if (!fs_.isDir(base)) return json("{\"sys\":false,\"static\":[],\"anim\":[]}");
    std::string st, an;
    size_t count = 0;
    auto add = [&](const std::string &name) {
      std::string *dst = nullptr;
      size_t cut = 0;
      if (endsWithNoCase(name, ".raw565pack")) {
        dst = &an;
        cut = 11;
      } else if (endsWithNoCase(name, ".raw565")) {
        dst = &st;
        cut = 7;
      } else {
        return;
      }
      if (count++ >= 200000) return;
      if (!dst->empty()) *dst += ",";
      *dst += "\"" + jsonEsc(name.substr(0, name.size() - cut)) + "\"";
    };
    for (const std::string &e : fs_.list(base)) {
      if (fs_.isDir(base + "/" + e)) {
        if (e.size() <= 2)
          for (const std::string &f : fs_.list(base + "/" + e)) add(f);
      } else {
        add(e);
      }
    }
    return json("{\"sys\":true,\"static\":[" + st + "],\"anim\":[" + an + "]}");
  });

  // v3.81 (non publiee) : GET /games-snapshot -> les octets de /custom/games.json, la liste des jeux du dernier scrape (Mode 1) avec le drapeau « c » des cartes texte ; 404 si absent.
  // Lecture SEULE : l'onglet Personnalisation du toolkit s'en sert pour reconnaitre les cartes texte d'un Pi en Wi-Fi (une carte est un .raw565 comme un autre, rien d'autre ne la distingue d'un logo).
  // Plafond 16 Mo (environ 200 000 jeux) ; au-dela, 404 : le toolkit retombe sur son comportement sans instantane.
  web_.get("/games-snapshot", [this](const WebRequest &) {
    std::vector<uint8_t> data;
    if (!fs_.readAll("/custom/games.json", data) || data.empty() || data.size() > 16u * 1024u * 1024u) return text(404, "ERR: instantane absent");
    WebReply rep;
    rep.contentType = "application/json";
    rep.body.assign(reinterpret_cast<const char *>(data.data()), data.size());
    return rep;
  });
  // POST /logo-delete?dir=<systeme>&name=<jeu>.raw565 : supprime CE fichier de logo (jamais un dossier) -> {"deleted":true,"where":"letter"|"flat"} ; 404 si absent. Le toolkit s'en sert pour « Retablir l'original »
  // apres avoir garde l'original (GET /logo) : le jeu retombe sinon sur l'image par defaut du systeme.
  web_.post("/logo-delete", [this, real, logoExisting](const WebRequest &r) {
    const std::string dir = trim(r.arg("dir")), name = baseName(r.arg("name"));
    bool animMeta = false;
    const bool anim = logoAnimNameOk(name, &animMeta);
    if (!logoSysOk(dir) || !(logoNameOk(name) || anim)) return text(400, "ERR: systeme ou nom de logo invalide");
    if (gen_->active) return text(409, "ERR: generation de playlist en cours");
    bool flat = false;
    const std::string path = logoExisting(dir, name, &flat);
    if (path.empty()) return text(404, "ERR: logo absent");
    if (std::remove(real(path).c_str()) != 0) return text(500, "ERR: suppression impossible");
    logf("WEB", "logo supprime : %s", path.c_str());
    if (anim && !animMeta) {   // supprimer l'animation retire aussi ses delais (jamais un .meta orphelin)
      bool mflat = false;
      const std::string metaPath = logoExisting(dir, name.substr(0, name.size() - 11) + ".meta", &mflat);
      if (!metaPath.empty() && std::remove(real(metaPath).c_str()) == 0) logf("WEB", "delais supprimes : %s", metaPath.c_str());
    }
    const std::vector<std::string> gone{dir + "/" + name.substr(0, name.rfind('.'))};
    eng_.runOnMain([&] { eng_.gameLogosChanged(gone); });
    return json(std::string("{\"deleted\":true,\"where\":\"") + (flat ? "flat" : "letter") + "\"}");
  });

  // POST /logos-refresh?games=<sys>/<jeu>|<sys>/<jeu>...[&dry=1] : fin d'un lot d'envois (ou de suppressions) de logos de jeux. Complete games_cache.bin avec les jeux qui ont un logo sur la SD mais
  // pas dans l'index (sans lui, le Pi affiche l'image par defaut), puis redessine l'ecran si le jeu affiche en fait partie. dry=1 : ne rien ecrire, seulement compter.
  // -> {"added":N,"known":N,"nologo":N,"invalid":N,"cache":"ok"|"unavailable" (fichier absent, illisible ou non reproductible),"identical":bool}. « | » est interdit dans un nom de logo : il sert de separateur.
  web_.post("/logos-refresh", [this, logoExisting](const WebRequest &r) {
    const bool dry = r.arg("dry") == "1";
    std::vector<std::pair<std::string, std::string>> adds;
    std::vector<std::string> args;
    std::vector<std::pair<std::string, bool>> widen;   // v3.82 : (systeme, animation?) dont le type d'image doit couvrir ce qui vient d'arriver
    int invalid = 0, nologo = 0;
    const std::string all = r.arg("games");
    size_t start = 0;
    while (start <= all.size() && !all.empty() && args.size() + (size_t)invalid < 5000) {
      const size_t bar = all.find('|', start);
      const std::string item = trim(bar == std::string::npos ? all.substr(start) : all.substr(start, bar - start));
      start = bar == std::string::npos ? all.size() + 1 : bar + 1;
      const size_t sl = item.find('/');
      const std::string sys = sl == std::string::npos ? "" : item.substr(0, sl), stem = sl == std::string::npos ? "" : item.substr(sl + 1);
      bool flat = false;
      if (!logoSysOk(sys) || !logoNameOk(stem + ".raw565")) {
        invalid++;
      } else {
        const bool hasStatic = !logoExisting(sys, stem + ".raw565", &flat).empty(), hasAnim = !logoExisting(sys, stem + ".raw565pack", &flat).empty();
        if (!hasStatic && !hasAnim) {   // un jeu qui n'a qu'une animation a bien un visuel
          nologo++;
        } else {
          adds.push_back({sys, stem});
          args.push_back(sys + "/" + stem);
          if (hasAnim) widen.push_back({sys, true});
          if (hasStatic) widen.push_back({sys, false});
        }
      }
    }
    bool identical = false;
    const int added = GamesCache::addGames(fs_, adds, dry, &identical);
    if (!dry) eng_.runOnMain([&] {
      eng_.widenSystemTypes(widen);   // un systeme 'p' ne lit jamais un .raw565pack : il devient 'B' des qu'un jeu y recoit une animation
      eng_.gameLogosChanged(args);
    });
    const int known = added < 0 ? 0 : (int)adds.size() - added;
    return json(std::string("{\"added\":") + std::to_string(added < 0 ? 0 : added) + ",\"known\":" + std::to_string(known) + ",\"nologo\":" + std::to_string(nologo) + ",\"invalid\":" + std::to_string(invalid) +
                ",\"cache\":\"" + (added < 0 ? "unavailable" : "ok") + "\",\"identical\":" + (identical ? "true" : "false") + "}");
  });

  // GET /boot-anim[?s=<fete>] : taille + empreinte FNV-1a des images entieres (meme contrat que le firmware, v362 / v367) : le toolkit verifie ainsi la copie apres l'envoi
  // {"size":0} = fichier absent. ?s= : fichier d'une fete (halloween, noel, nouvelan, valentin, paques) au lieu de l'animation par defaut.
  web_.get("/boot-anim", [this](const WebRequest &r) {
    std::string path = "/gifs/_boot/boot_anim.raw565pack";
    if (r.has("s")) {
      const std::string s = r.arg("s");
      bool known = false;
      for (int i = 0; i < BOOT_SEASON_COUNT; i++)
        if (s == kBootSeasons[i].name) known = true;
      if (!known) return text(400, "ERR: fete inconnue");
      path = "/gifs/_boot/boot_" + s + ".raw565pack";
    }
    std::vector<uint8_t> data;
    if (!fs_.readAll(path, data)) return json("{\"size\":0}");
    const size_t FB = 128 * 32 * 2, whole = (data.size() / FB) * FB;
    uint32_t h = 2166136261u;
    for (size_t i = 0; i < whole; i++) {
      h ^= data[i];
      h *= 16777619u;
    }
    char out[112];
    std::snprintf(out, sizeof(out), "{\"size\":%u,\"frames\":%u,\"fnv\":\"%08x\"}", (unsigned)data.size(), (unsigned)(data.size() / FB), (unsigned)h);
    return json(out);
  });
  // GET /boot-season?d=AAAAMMJJ : quelle animation serait jouee a cette date, et quels fichiers saisonniers sont attendus (fonction pure : essais des fenetres de fetes)
  web_.get("/boot-season", [](const WebRequest &r) {
    const uint32_t d = (uint32_t)std::strtoul(r.arg("d").c_str(), nullptr, 10);
    const int si = bsSeasonAt(d);
    const uint8_t want = bsWantedMask(d);
    std::string out = "{\"d\":" + std::to_string(d) + ",\"fete\":\"" + (si >= 0 ? std::string(kBootSeasons[si].name) : std::string()) + "\",\"telecharger\":[";
    bool first = true;
    for (int i = 0; i < BOOT_SEASON_COUNT; i++)
      if (want & (1u << i)) {
        if (!first) out += ",";
        out += std::string("\"") + kBootSeasons[i].name + "\"";
        first = false;
      }
    return json(out + "]}");
  });

  // v3.77 -- PLAYLISTS SAISONNIERES : GET /season-rules = regles de /playlists/seasons.ini + gravite des chevauchements ; POST /season-rules (corps texte brut, une regle par ligne,
  // ou champ « rules ») = remplace tout le fichier, corps vide = supprime les regles. 400 ligne invalide / trop de regles, 409 deux regles EXCLUSIVES qui se recouvrent (un
  // chevauchement avec une mixee n'est qu'un avertissement). Memes contrats que le firmware ESP32 4.01. Contrairement a l'ESP32, la nouvelle liste est appliquee tout de suite.
  web_.get("/season-rules", [this](const WebRequest &) {
    SeasonRule rules[PS_MAX_RULES];
    const int n = seasons::loadRules(fs_, rules, PS_MAX_RULES);
    const int y = seasons::yearNow();
    std::string out = "{\"n\":" + std::to_string(n) + ",\"max\":" + std::to_string(PS_MAX_RULES) + ",\"blocking\":" + std::to_string(psBlockingPairs(rules, n, y)) + ",\"rules\":[";
    for (int i = 0; i < n; i++) {
      int other;
      const int worst = psWorstConflict(rules, n, i, y, other);
      if (i) out += ",";
      out += std::string("{\"fete\":\"") + (rules[i].fete >= 0 ? kBootSeasons[rules[i].fete].name : "") + "\",\"start\":" + std::to_string(rules[i].startMD) + ",\"end\":" + std::to_string(rules[i].endMD) +
             ",\"playlist\":\"" + jsonEsc(rules[i].playlist) + "\",\"mode\":\"" + (rules[i].mix ? "mix" : "excl") + "\",\"conflict\":" + std::to_string(worst) + ",\"with\":" + std::to_string(other) + "}";
    }
    return json(out + "]}");
  });
  web_.post("/season-rules", [this, real, ensureDir](const WebRequest &r) {
    auto err = [](int status, const std::string &body) {
      WebReply rep;
      rep.status = status;
      rep.contentType = "application/json";
      rep.body = body;
      return rep;
    };
    const std::string body = r.has("rules") ? r.arg("rules") : r.body;
    SeasonRule rules[PS_MAX_RULES];
    int n = 0, lineNo = 0;
    size_t start = 0;
    while (start <= body.size()) {
      size_t e = body.find('\n', start);
      if (e == std::string::npos) e = body.size();
      std::string ln = trim(body.substr(start, e - start));
      lineNo++;
      start = e + 1;
      if (ln.empty() || ln[0] == '#' || ln[0] == ';') continue;
      if (n >= PS_MAX_RULES) return err(400, "{\"error\":\"too_many\",\"max\":" + std::to_string(PS_MAX_RULES) + "}");
      if (!psParseLine(ln.c_str(), rules[n]) || !psRuleValid(rules[n])) return err(400, "{\"error\":\"bad_line\",\"line\":" + std::to_string(lineNo) + "}");
      n++;
    }
    const int y = seasons::yearNow();
    std::string pairs;
    int warn = 0;
    for (int i = 0; i < n; i++)
      for (int j = i + 1; j < n; j++) {
        const int c = psConflict(rules[i], rules[j], y);
        if (c == 2) pairs += (pairs.empty() ? "" : ",") + std::string("[") + std::to_string(i) + "," + std::to_string(j) + "]";
        else if (c == 1) warn++;
      }
    if (!pairs.empty()) return err(409, "{\"error\":\"overlap\",\"pairs\":[" + pairs + "]}");
    ensureDir("/playlists");
    const std::string path = real("/playlists/seasons.ini");
    std::error_code ec;
    if (n == 0) fs::remove(path, ec);
    else {
      std::ofstream o(path, std::ios::binary | std::ios::trunc);
      if (!o) return err(500, "{\"error\":\"sd_write\"}");
      o << "# Playlists saisonnieres (une regle par ligne) : fete=<noel|halloween|nouvelan|valentin|paques ou vide>|start=MMJJ|end=MMJJ|playlist=<fichier.txt>|mode=<excl|mix>\n";
      char buf[200];
      for (int i = 0; i < n; i++)
        if (psFormatLine(rules[i], buf, sizeof(buf))) o << buf << "\n";
    }
    logf("SEASON", "/season-rules enregistre : %d regle(s), %d avertissement(s)", n, warn);
    eng_.runOnMain([this] { eng_.reloadConfig(); });  // applique tout de suite (relit config.ini et refait le choix saisonnier)
    return json("{\"ok\":1,\"n\":" + std::to_string(n) + ",\"warn\":" + std::to_string(warn) + "}");
  });

  // v3.85 -- EXCLUSIONS DE GIFS (meme contrat que le firmware ESP32 v423) : GET /game-gifs-exclude = /playlists/game_gifs_exclude.txt ; POST (corps texte brut ou champ « rules », 8 000 octets au plus)
  // remplace tout le fichier (temporaire puis renommage ; corps vide = fichier supprime). Cree et gere par le toolkit (Mode 21) ; relu par le moteur a chaque recherche, prise en compte immediate.
  web_.get("/game-gifs-exclude", [this, real](const WebRequest &) {
    std::ifstream in(real("/playlists/game_gifs_exclude.txt"), std::ios::binary);
    std::string body((std::istreambuf_iterator<char>(in)), std::istreambuf_iterator<char>());
    return text(200, body);
  });
  web_.post("/game-gifs-exclude", [this, real, ensureDir](const WebRequest &r) {
    if (gen_->active) return text(409, "ERR: generation de playlist en cours");
    const std::string body = r.has("rules") ? r.arg("rules") : r.body;
    if (body.size() > 8000) return text(413, "ERR: fichier trop gros (8 000 octets au plus)");
    ensureDir("/playlists");
    const std::string path = real("/playlists/game_gifs_exclude.txt"), tmp = path + ".tmp";
    std::error_code ec;
    if (body.empty()) {
      fs::remove(path, ec);
      return json("{\"ok\":1,\"n\":0}");
    }
    {
      std::ofstream o(tmp, std::ios::binary | std::ios::trunc);
      if (!o) return text(500, "ERR: ecriture impossible");
      o << body;
    }
    fs::rename(tmp, path, ec);
    if (ec) return text(500, "ERR: renommage impossible");
    logf("GAMEGIF", "/game-gifs-exclude enregistre : %zu octets", body.size());
    return json("{\"ok\":1,\"bytes\":" + std::to_string(body.size()) + "}");
  });
  // v3.87 -- MODE 21 (GIFs du jeu) EN WI-FI : petite API de FICHIERS, limitee aux GIFs, pour que le toolkit gere /gifs_jeux sans retirer la carte. Lecture dans /gifs (hors _boot) et /gifs_jeux ;
  // ECRITURE seulement dans /gifs_jeux (jamais dans /gifs : les originaux ne sont pas touches) + /custom/game_gifs_state.json (memoire des nouveautes du toolkit). Chemins ASCII, sans « .. ».
  //   GET  /gg-ls?path=/gifs/Arcade   -> {"exists":true,"items":[["nom",0|1 (dossier),taille],...]}     GET /gg-get?path=...  -> octets du fichier (32 Mo au plus)
  //   POST /gg-put?path=/gifs_jeux/A/x.gif (corps = octets)    POST /gg-cp?src=/gifs/A/x.gif&dst=/gifs_jeux/A/y.gif    POST /gg-mv?src=...&dst=...    POST /gg-rm?path=...    GET /gg-info -> {"free":octets}
  // Chaque modification invalide l'index des GIFs du jeu (prise en compte a la demande suivante).
  auto ggPathOk = [](const std::string &p, bool write) -> bool {
    if (p.empty() || p.size() > 220 || p[0] != '/') return false;
    for (unsigned char c : p)
      if (c < 0x20 || c >= 0x7f || c == '\\') return false;
    if (p.find("..") != std::string::npos || p.find("//") != std::string::npos) return false;
    if (p == "/custom/game_gifs_state.json" || p == "/custom/games.json") return true;   // games.json : instantane recree par le toolkit sans Mode 1 (16 Mo au plus, voir /gg-put)
    const bool inJeux = p == "/gifs_jeux" || p.compare(0, 11, "/gifs_jeux/") == 0;
    if (write) return inJeux;
    const std::string lp = toLower(p);
    if (lp == "/gifs/_boot" || lp.compare(0, 12, "/gifs/_boot/") == 0) return false;  // animations de demarrage : protegees
    return inJeux || p == "/gifs" || p.compare(0, 6, "/gifs/") == 0;
  };
  auto ggNameOk = [](const std::string &p) {  // fichier ecrit dans /gifs_jeux : un .gif, l'index ou la memoire du toolkit
    const std::string b = baseName(p);
    return endsWithNoCase(b, ".gif") || b == "_index.dat" || b == "game_gifs_state.json" || b == "games.json";
  };
  auto ggDrop = [this] { eng_.runOnMain([this] { eng_.ggInvalidateIndex(); }); };
  auto ggPrune = [real](const std::string &sdFile) {  // supprime le sous-dossier de lettre devenu vide (jamais /gifs_jeux lui-meme)
    const size_t sl = sdFile.find_last_of('/');
    const std::string dir = sdFile.substr(0, sl);
    if (dir.size() > 11 && dir.compare(0, 11, "/gifs_jeux/") == 0) {
      std::error_code ec;
      if (fs::is_directory(real(dir), ec) && fs::is_empty(real(dir), ec)) fs::remove(real(dir), ec);
    }
  };
  web_.get("/gg-ls", [this, real, ggPathOk](const WebRequest &r) {
    const std::string p = r.arg("path");
    if (!ggPathOk(p, false)) return text(400, "ERR: chemin refuse");
    if (!fs_.isDir(p)) return json("{\"exists\":false,\"items\":[]}");
    std::string out = "{\"exists\":true,\"items\":[";
    bool first = true;
    for (const std::string &n : fs_.list(p)) {
      if (n.empty() || n[0] == '.' || (p == "/gifs" && bootDirProtected(n))) continue;
      const std::string q = p + "/" + n;
      const bool d = fs_.isDir(q);
      std::error_code ec;
      const uintmax_t sz = d ? 0 : fs::file_size(real(q), ec);
      out += std::string(first ? "" : ",") + "[\"" + jsonEsc(n) + "\"," + (d ? "1" : "0") + "," + std::to_string(ec ? 0 : (unsigned long long)sz) + "]";
      first = false;
    }
    return json(out + "]}");
  });
  web_.get("/gg-get", [this, ggPathOk](const WebRequest &r) {
    const std::string p = r.arg("path");
    if (!ggPathOk(p, false) || fs_.isDir(p)) return text(400, "ERR: chemin refuse");
    std::vector<uint8_t> data;
    if (!fs_.readAll(p, data, 32u * 1024u * 1024u)) return text(404, "ERR: fichier absent");
    WebReply rep;
    rep.contentType = "application/octet-stream";
    rep.body.assign(reinterpret_cast<const char *>(data.data()), data.size());
    return rep;
  });
  web_.get("/gg-info", [this](const WebRequest &) {
    std::error_code ec;
    const auto sp = fs::space(fs_.root(), ec);
    return json("{\"free\":" + std::to_string(ec ? 0ULL : (unsigned long long)sp.available) + "}");
  });
  web_.post("/gg-put", [this, real, ensureDir, ggPathOk, ggNameOk, ggDrop](const WebRequest &r) {
    if (gen_->active) return text(409, "ERR: generation de playlist en cours");
    const std::string p = r.arg("path");
    if (!ggPathOk(p, true) || !ggNameOk(p)) return text(400, "ERR: chemin refuse");
    if (r.body.size() > 32u * 1024u * 1024u) return text(413, "ERR: fichier trop gros");
    if (p == "/custom/games.json" && (r.body.empty() || r.body.size() > 16u * 1024u * 1024u)) return text(413, "ERR: instantane vide ou trop gros");   // meme plafond que GET /games-snapshot
    ensureDir(p.substr(0, p.find_last_of('/')));
    const std::string path = real(p), tmp = path + ".tmp";
    {
      std::ofstream o(tmp, std::ios::binary | std::ios::trunc);
      if (!o) return text(500, "ERR: ecriture impossible");
      o.write(r.body.data(), (std::streamsize)r.body.size());
    }
    std::error_code ec;
    fs::rename(tmp, path, ec);
    if (ec) return text(500, "ERR: renommage impossible");
    ggDrop();
    return json("{\"ok\":1,\"bytes\":" + std::to_string(r.body.size()) + "}");
  });
  web_.post("/gg-cp", [this, real, ensureDir, ggPathOk, ggNameOk, ggDrop](const WebRequest &r) {
    if (gen_->active) return text(409, "ERR: generation de playlist en cours");
    const std::string s = r.arg("src"), d = r.arg("dst");
    if (!ggPathOk(s, false) || !ggPathOk(d, true) || !ggNameOk(d) || fs_.isDir(s)) return text(400, "ERR: chemin refuse");
    if (!fs_.exists(s)) return text(404, "ERR: source absente");
    if (fs_.exists(d)) return text(409, "ERR: la destination existe deja");
    ensureDir(d.substr(0, d.find_last_of('/')));
    const std::string dst = real(d), tmp = dst + ".tmp";
    std::error_code ec;
    fs::copy_file(real(s), tmp, fs::copy_options::overwrite_existing, ec);
    if (!ec) fs::rename(tmp, dst, ec);
    if (ec) { std::error_code e2; fs::remove(tmp, e2); return text(500, "ERR: copie impossible"); }
    ggDrop();
    return json("{\"ok\":1}");
  });
  web_.post("/gg-mv", [this, real, ensureDir, ggPathOk, ggNameOk, ggDrop, ggPrune](const WebRequest &r) {
    if (gen_->active) return text(409, "ERR: generation de playlist en cours");
    const std::string s = r.arg("src"), d = r.arg("dst");
    if (!ggPathOk(s, true) || !ggPathOk(d, true) || !ggNameOk(d) || !ggNameOk(s) || fs_.isDir(s)) return text(400, "ERR: chemin refuse");
    if (!fs_.exists(s)) return text(404, "ERR: source absente");
    if (fs_.exists(d) && toLower(s) != toLower(d)) return text(409, "ERR: la destination existe deja");  // meme nom a la casse pres (FAT) : autorise
    ensureDir(d.substr(0, d.find_last_of('/')));
    std::error_code ec;
    fs::rename(real(s), real(d), ec);
    if (ec) return text(500, "ERR: renommage impossible");
    if (toLower(s.substr(0, s.find_last_of('/'))) != toLower(d.substr(0, d.find_last_of('/')))) ggPrune(s);
    ggDrop();
    return json("{\"ok\":1}");
  });
  web_.post("/gg-rm", [this, real, ggPathOk, ggNameOk, ggDrop, ggPrune](const WebRequest &r) {
    if (gen_->active) return text(409, "ERR: generation de playlist en cours");
    const std::string p = r.arg("path");
    if (!ggPathOk(p, true) || !ggNameOk(p) || fs_.isDir(p)) return text(400, "ERR: chemin refuse");
    if (!fs_.exists(p)) return text(404, "ERR: fichier absent");
    std::error_code ec;
    fs::remove(real(p), ec);
    if (ec) return text(500, "ERR: suppression impossible");
    ggPrune(p);
    ggDrop();
    return json("{\"ok\":1}");
  });
  // suppression de dossiers de GIF, puis nettoyage des playlists qui les referencaient
  web_.post("/delete-folders", [this, real](const WebRequest &r) {
    if (gen_->active) return text(409, "ERR: generation de playlist en cours");
    if (!r.has("dirs")) return text(400, "ERR: missing dirs");
    int count = 0, fail = 0;
    std::vector<std::string> deleted;
    for (const std::string &d : splitCsv(r.arg("dirs"))) {
      if (!safeName(d) || bootDirProtected(d)) { fail++; continue; }   // dossier des animations de demarrage : jamais supprime par la page
      const std::string p = "/gifs/" + d;
      if (!fs_.exists(p)) continue;
      std::error_code ec;
      fs::remove_all(real(p), ec);
      if (!ec && !fs_.exists(p)) { count++; deleted.push_back(d); }
      else fail++;
    }
    int plModified = 0, linesRemoved = 0;
    if (!deleted.empty()) {
      for (const std::string &n : fs_.list("/playlists")) {
        if (n.size() <= 4 || n.compare(n.size() - 4, 4, ".txt") != 0) continue;
        const std::string sd = "/playlists/" + n;
        std::vector<uint8_t> data;
        if (!fs_.readAll(sd, data)) continue;
        std::istringstream in(std::string(data.begin(), data.end()));
        std::string line, out;
        int removed = 0;
        while (std::getline(in, line)) {
          const std::string t = trim(line);
          bool drop = false;
          if (t.compare(0, 6, "/gifs/") == 0) {
            const size_t s2 = t.find('/', 6);
            if (s2 != std::string::npos && s2 > 6 && std::find(deleted.begin(), deleted.end(), t.substr(6, s2 - 6)) != deleted.end()) drop = true;
          }
          if (drop) removed++;
          else out += line + "\n";
        }
        if (!removed) continue;
        if (!writeFileAtomic(real(sd), out)) { fail++; continue; }   // v4.03 : playlist d'origine intacte en cas d'echec
        const std::string stem = "/playlists/" + n.substr(0, n.size() - 4);
        for (const char *ext : {".cache", ".sig", ".idx"}) {
          std::error_code ec;
          if (fs_.exists(stem + ext)) fs::remove(real(stem + ext), ec);
        }
        plModified++;
        linesRemoved += removed;
      }
    }
    std::string msg = "OK: " + std::to_string(count) + " supprime(s)" + (fail > 0 ? ", " + std::to_string(fail) + " echec(s)" : "");
    if (plModified > 0)
      msg += ", " + std::to_string(plModified) + " playlist(s) mise(s) a jour (" + std::to_string(linesRemoved) + " ligne(s) retiree(s)), redemarrage necessaire";
    return text(200, msg);
  });

  // --- v3.92 : onglet Playlist du toolkit par Wi-Fi (meme comportement que sur une carte : lecture / ecriture de playlists composees de fichiers individuels, suppression de GIF)
  // GET /playlist-get?name=<nom> : contenu brut de /playlists/<nom>.txt (pre-cochage des fichiers quand on modifie une playlist).
  web_.get("/playlist-get", [this](const WebRequest &r) {
    std::string name = baseName(r.arg("name"));
    const size_t dot = name.find_last_of('.');
    if (dot != std::string::npos && dot > 0) name = name.substr(0, dot);
    if (!safeName(name)) return text(400, "ERR: nom invalide");
    std::vector<uint8_t> data;
    if (!fs_.readAll("/playlists/" + name + ".txt", data, 4u * 1024u * 1024u)) return text(404, "ERR: playlist absente");
    WebReply rep;
    rep.contentType = "text/plain; charset=utf-8";
    rep.body.assign(reinterpret_cast<const char *>(data.data()), data.size());
    return rep;
  });
  // POST /playlist-write?name=<nom>[&full=<dossier,dossier>] : le CORPS est la liste, une entree /gifs/<dossier>/<fichier>.gif par ligne. Ecrit /playlists/<nom>.txt
  // (precede de « # FULL:<dossiers> » si full est donne) et supprime les fichiers .cache/.sig/.idx de cette playlist. Entrees invalides ignorees (comptees).
  web_.post("/playlist-write", [this, real, ensureDir](const WebRequest &r) {
    if (gen_->active) return text(409, "ERR: generation de playlist en cours");
    const std::string name = trim(r.arg("name"));
    if (!safeName(name) || name.size() > 80) return text(400, "ERR: nom de playlist invalide");
    if (r.body.size() > 4u * 1024u * 1024u) return text(413, "ERR: liste trop grosse");
    std::string full;
    for (const std::string &d : splitCsv(r.arg("full")))
      if (safeName(d) && !bootDirProtected(d)) full += (full.empty() ? "" : ",") + d;
    std::istringstream in(r.body);
    std::string line, out;
    int kept = 0, bad = 0;
    while (std::getline(in, line)) {
      const std::string t = trim(line);
      if (t.empty()) continue;
      bool ok = t.size() <= 220 && t.compare(0, 6, "/gifs/") == 0 && t.find("..") == std::string::npos && t.find('\\') == std::string::npos && t.find("//") == std::string::npos;
      for (unsigned char c : t)
        if (c < 0x20) ok = false;
      if (ok) {
        const size_t s2 = t.find('/', 6);
        ok = s2 != std::string::npos && s2 > 6 && !bootDirProtected(t.substr(6, s2 - 6)) && endsWithNoCase(t, ".gif");
      }
      if (!ok) { bad++; continue; }
      out += t + "\n";
      kept++;
    }
    ensureDir("/playlists");
    const std::string path = real("/playlists/" + name + ".txt"), tmp = path + ".tmp";
    {
      std::ofstream f(tmp, std::ios::binary | std::ios::trunc);
      if (!f) return text(500, "ERR: ecriture impossible");
      if (!full.empty()) f << "# FULL:" << full << "\n";
      f << out;
    }
    std::error_code ec;
    fs::rename(tmp, path, ec);
    if (ec) return text(500, "ERR: renommage impossible");
    for (const char *ext : {".cache", ".sig", ".idx"}) {
      const std::string sd = "/playlists/" + name + ext;
      if (fs_.exists(sd)) { std::error_code e2; fs::remove(real(sd), e2); }
    }
    return text(200, "OK: " + std::to_string(kept) + " entree(s)" + (bad ? ", " + std::to_string(bad) + " ignoree(s)" : ""));
  });
  // POST /delete-files  dir=<dossier>  files=<f1,f2,...> : supprime des .gif de /gifs/<dossier>/ puis retire leurs lignes des playlists (comme /delete-folders).
  web_.post("/delete-files", [this, real](const WebRequest &r) {
    if (gen_->active) return text(409, "ERR: generation de playlist en cours");
    const std::string dir = trim(r.arg("dir"));
    if (!safeName(dir) || bootDirProtected(dir) || !r.has("files")) return text(400, "ERR: parametres invalides");
    std::set<std::string> gone;
    int count = 0, fail = 0;
    for (const std::string &f : splitFileList(r, "files")) {
      if (!safeName(f) || !endsWithNoCase(f, ".gif")) { fail++; continue; }
      const std::string p = "/gifs/" + dir + "/" + f;
      if (!fs_.exists(p) || fs_.isDir(p)) continue;
      std::error_code ec;
      fs::remove(real(p), ec);
      if (!ec && !fs_.exists(p)) { count++; gone.insert(p); }
      else fail++;
    }
    int plModified = 0, linesRemoved = 0;
    if (!gone.empty()) {
      for (const std::string &n : fs_.list("/playlists")) {
        if (n.size() <= 4 || n.compare(n.size() - 4, 4, ".txt") != 0) continue;
        const std::string sd = "/playlists/" + n;
        std::vector<uint8_t> data;
        if (!fs_.readAll(sd, data)) continue;
        std::istringstream in(std::string(data.begin(), data.end()));
        std::string line, out;
        int removed = 0;
        while (std::getline(in, line)) {
          if (gone.count(trim(line))) removed++;
          else out += line + "\n";
        }
        if (!removed) continue;
        if (!writeFileAtomic(real(sd), out)) { fail++; continue; }   // v4.03 : playlist d'origine intacte en cas d'echec
        const std::string stem = "/playlists/" + n.substr(0, n.size() - 4);
        for (const char *ext : {".cache", ".sig", ".idx"}) {
          std::error_code ec;
          if (fs_.exists(stem + ext)) fs::remove(real(stem + ext), ec);
        }
        plModified++;
        linesRemoved += removed;
      }
    }
    return text(200, "OK: " + std::to_string(count) + " supprime(s)" + (fail > 0 ? ", " + std::to_string(fail) + " echec(s)" : "") +
                         (plModified > 0 ? ", " + std::to_string(plModified) + " playlist(s) mise(s) a jour (" + std::to_string(linesRemoved) + " ligne(s) retiree(s))" : ""));
  });

  // --- citations : /widgets/quotes/<langue>/<theme>.txt
  web_.any("/quotes-list", [this](const WebRequest &r) {
    const std::string lg = r.arg("lang");
    if (!langOk(lg)) return text(400, "ERR: langue");
    std::string j = "[";
    int n = 0;
    std::vector<std::string> names = fs_.list("/widgets/quotes/" + lg);
    std::sort(names.begin(), names.end());
    for (const std::string &e : names) {
      if (n >= 24) break;
      if (e.size() > 4 && e.compare(e.size() - 4, 4, ".txt") == 0 && !fs_.isDir("/widgets/quotes/" + lg + "/" + e)) {
        // v3.78 : « l » = nombre d'entrees (lignes ni vides ni « # »), « a » = auteur d'un theme communautaire (1re ligne « # auteur: X »)
        std::string author;
        int entries = 0;
        std::vector<uint8_t> body;
        if (fs_.readAll("/widgets/quotes/" + lg + "/" + e, body)) {
          size_t i = (body.size() >= 3 && body[0] == 0xEF && body[1] == 0xBB && body[2] == 0xBF) ? 3 : 0;   // BOM UTF-8 eventuel
          bool first = true;
          while (i < body.size()) {
            size_t k = i;
            while (k < body.size() && body[k] != '\n') k++;
            std::string ln((const char *)body.data() + i, k - i);
            while (!ln.empty() && (ln.back() == '\r' || ln.back() == ' ')) ln.pop_back();
            size_t b = ln.find_first_not_of(' ');
            if (b != std::string::npos) {
              if (ln[b] != '#') entries++;
              else if (first) {
                for (const char *key : {"# auteur:", "# author:", "# autor:"}) {
                  const size_t kl = strlen(key);
                  if (ln.compare(b, kl, key) == 0) { author = ln.substr(b + kl); const size_t a0 = author.find_first_not_of(' '); author = (a0 == std::string::npos) ? "" : author.substr(a0); if (author.size() > 40) author.resize(40); break; }
                }
              }
              first = false;
            }
            i = k + 1;
          }
        }
        j += (n++ ? "," : "") + std::string("{\"n\":\"") + jsonEsc(e.substr(0, e.size() - 4)) + "\",\"s\":" + std::to_string(fs_.fileSize("/widgets/quotes/" + lg + "/" + e)) + ",\"l\":" + std::to_string(entries) + (author.empty() ? "" : ",\"a\":\"" + jsonEsc(author) + "\"") + "}";
      }
    }
    return json(j + "]");
  });
  web_.any("/quotes-get", [this](const WebRequest &r) {
    const std::string lg = r.arg("lang"), nm = slug(r.arg("name"));
    if (!langOk(lg) || nm.empty()) return text(400, "ERR");
    std::vector<uint8_t> data;
    if (!fs_.readAll("/widgets/quotes/" + lg + "/" + nm + ".txt", data)) return text(404, "ERR: introuvable");
    WebReply out;
    out.contentType = "text/plain; charset=utf-8";
    out.body.assign(data.begin(), data.end());
    return out;
  });
  web_.post("/quotes-delete", [this, real](const WebRequest &r) {
    const std::string lg = r.arg("lang"), nm = slug(r.arg("name"));
    if (!langOk(lg) || nm.empty()) return text(400, "ERR");
    const std::string p = "/widgets/quotes/" + lg + "/" + nm + ".txt";
    std::error_code ec;
    const bool ok = fs_.exists(p) && fs::remove(real(p), ec);
    return text(ok ? 200 : 404, ok ? "OK" : "ERR: introuvable");
  });
  web_.post("/quotes-restore", [this](const WebRequest &r) {
    const std::string lg = r.arg("lang");
    if (!langOk(lg)) return text(400, "ERR: langue");
    int n = -1;
    eng_.runOnMain([&] { n = eng_.widgetsRestoreQuotes(lg); });
    return n >= 0 ? text(200, "OK " + std::to_string(n)) : text(503, "ERR");
  });

  // couleurs des horloges animees / du theme Neon en direct (page « couleurs »), sans ecriture sur la SD
  web_.post("/clock-color", [this](const WebRequest &r) {
    const std::string a = r.arg("a"), d = r.arg("d"), n = r.arg("n");
    const int slot = r.has("slot") ? std::atoi(r.arg("slot").c_str()) : -1;
    eng_.runOnMain([&] { Clock::setLiveColors(slot, r.has("a") ? &a : nullptr, r.has("d") ? &d : nullptr, r.has("n") ? &n : nullptr); });
    return text(200, "OK");
  });
  web_.post("/stats-reset", [](const WebRequest &) { return text(200, "OK"); });  // le widget « statistiques » n'existe plus
}
