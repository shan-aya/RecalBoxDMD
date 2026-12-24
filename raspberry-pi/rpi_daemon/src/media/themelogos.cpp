#include "themelogos.h"

#include <cstdlib>
#include <cstring>

#include "log.h"
#include "themecontrol.h"

namespace {
const char *THEMES_DIR = "/systems/_defaults/_themes/";
const char *DEFAULTS_DIR = "/systems/_defaults/";

// ES nomme un systeme virtuel de genre « genre-<x> » mais cherche son logo de theme sous « auto-<x> » (v243) ; "" = pas d'alias
std::string autoAlias(const std::string &sys) {
  if (sys.compare(0, 6, "genre-") == 0) return "auto-" + sys.substr(6);
  if (sys.compare(0, 5, "auto-") != 0) return "auto-" + sys;
  return "";
}
}  // namespace

uint32_t ThemeLogos::hash(const std::string &s) {  // FNV-1a 32 bits sur le nom en minuscules
  uint32_t h = 2166136261u;
  for (unsigned char c : s) {
    h ^= (uint8_t)((c >= 'A' && c <= 'Z') ? c + 32 : c);
    h *= 16777619u;
  }
  return h;
}

bool ThemeLogos::Idx::has(const std::string &name) const {
  if (!loaded) return true;  // pas d'index => on ne sait pas => on essaie
  const uint32_t h = ThemeLogos::hash(name);
  size_t lo = 0, hi = v.size();
  while (lo < hi) {  // recherche dichotomique dans le tableau trie
    const size_t mid = (lo + hi) / 2;
    if (v[mid] == h) return true;
    if (v[mid] < h) lo = mid + 1;
    else hi = mid;
  }
  return false;
}

bool ThemeLogos::loadIdx(const SdFs &fs, const std::string &path, Idx &out) {
  out = Idx();
  std::vector<uint8_t> raw;
  if (!fs.readAll(path, raw) || raw.size() < 4 || raw.size() % 4 != 0) return false;
  out.v.resize(raw.size() / 4);
  for (size_t i = 0; i < out.v.size(); i++)  // petit-boutiste (uint32 de l'ESP32)
    out.v[i] = (uint32_t)raw[i * 4] | ((uint32_t)raw[i * 4 + 1] << 8) | ((uint32_t)raw[i * 4 + 2] << 16) | ((uint32_t)raw[i * 4 + 3] << 24);
  out.loaded = true;
  return true;
}

void ThemeLogos::begin(const Config &cfg, const SdFs &fs) {
  follow_ = cfg.getBool("feat_theme_follow", true);
  langPriority_ = cfg.get("feat_lang_priority", "0") == "1";
  wTheme_ = themeCleanName(cfg.get("theme_last"));
  wLang_ = themeTwoLetters(cfg.get("lang_last"));
  wRegion_ = themeTwoLetters(cfg.get("region_last"));
  pTheme_ = wTheme_;
  pLang_ = wLang_;
  pRegion_ = wRegion_;
  reelsMode_ = cfg.getInt("feat_reels_mode", 0);  // v398
  if (reelsMode_ < 0 || reelsMode_ > 2) reelsMode_ = 0;
  reelsAutoNew_ = cfg.get("reels_auto_new", "0") == "1";
  reelsChecked_ = cfg.get("reels_themes");
  reelsSeen_ = cfg.get("reels_seen");
  if (!wTheme_.empty() || !wLang_.empty() || !wRegion_.empty() || reelsMode_ != 0) {  // derniere selection reappliquee des le demarrage
    defaultsLangSelect(fs, wLang_);
    apply(fs);
  }
}

bool ThemeLogos::setWanted(const SdFs &fs, const std::string &theme, const std::string &lang, const std::string &region) {
  wTheme_ = theme;
  wLang_ = lang;
  wRegion_ = region;
  defaultsLangSelect(fs, wLang_);
  return apply(fs);
}

bool ThemeLogos::listHas(const std::string &list, const std::string &name) {
  return !name.empty() && list.find("," + name + ",") != std::string::npos;
}

bool ThemeLogos::reelsWanted() const { return reelsMode_ == 1 || (reelsMode_ == 2 && listHas(reelsChecked_, wTheme_)); }

bool ThemeLogos::setReels(const SdFs &fs, int mode, bool autoNew, const std::string &checked) {
  reelsMode_ = (mode < 0 || mode > 2) ? 0 : mode;
  reelsAutoNew_ = autoNew;
  reelsChecked_ = checked;
  return apply(fs);
}

bool ThemeLogos::noteSeen(const std::string &theme) {
  if (theme.empty() || listHas(reelsSeen_, theme)) return false;
  size_t n = 0;
  for (char ch : reelsSeen_) n += (ch == ',');
  if (n >= 25) {
    logf("THEME", "liste des themes vus pleine (24) : %s non ajoute", theme.c_str());
    return false;
  }
  reelsSeen_ = (reelsSeen_.empty() ? std::string(",") : reelsSeen_) + theme + ",";
  if (reelsAutoNew_) reelsChecked_ = (reelsChecked_.empty() ? std::string(",") : reelsChecked_) + theme + ",";
  logf("THEME", "theme vu pour la 1re fois : %s%s", theme.c_str(), reelsAutoNew_ ? " (logos reels coches d'office)" : "");
  return true;
}

bool ThemeLogos::setFollow(const SdFs &fs, bool follow) {
  follow_ = follow;
  return apply(fs);
}

bool ThemeLogos::takePersist() {
  if (wTheme_ == pTheme_ && wLang_ == pLang_ && wRegion_ == pRegion_) return false;
  pTheme_ = wTheme_;
  pLang_ = wLang_;
  pRegion_ = wRegion_;
  return true;
}

void ThemeLogos::defaultsLangSelect(const SdFs &fs, const std::string &lang) {
  if (lang == defLangRequested_) return;
  defLangRequested_ = lang;
  defLangIdx_ = Idx();
  defLang_.clear();
  defLangDirOk_ = false;
  if (lang.size() != 2 || lang == "en") {
    logf("LANG", "images par defaut : base (anglais)");
    return;
  }
  const std::string dir = std::string(DEFAULTS_DIR) + lang;
  if (!fs.isDir(dir)) {
    logf("LANG", "%s absent de la SD -> images par defaut en anglais", dir.c_str());
    return;
  }
  defLang_ = lang;
  defLangDirOk_ = true;
  loadIdx(fs, dir + "/_index.bin", defLangIdx_);
  logf("LANG", "images par defaut : %s%s", lang.c_str(),
       defLangIdx_.loaded ? (" (index " + std::to_string(defLangIdx_.v.size()) + ")").c_str() : " (sans index)");
}

// v4.23 : dossier de la SD pour ce theme : premier <theme>__rb<N> present, N = version annoncee .. +3 (meme regle que le firmware ESP32), sinon <theme>
std::string ThemeLogos::folderFor(const SdFs &fs, const std::string &theme) const {
  if (theme.empty() || rbMajor_.empty()) return theme;
  const int v = std::atoi(rbMajor_.c_str());
  for (int n = v; n <= v + 3; n++) {
    const std::string c = theme + "__rb" + std::to_string(n);
    if (fs.isDir(std::string(THEMES_DIR) + c)) return c;
  }
  return theme;
}

// Applique le theme voulu selon l'option : suivi actif -> theme de la Recalbox (+ langue / region annoncees), sinon logos par defaut
bool ThemeLogos::apply(const SdFs &fs) {
  const std::string clean = folderFor(fs, follow_ ? wTheme_ : std::string());  // v4.23 : la cle porte le DOSSIER, pas la version : rien n'est recharge s'il ne change pas
  const bool reels = reelsWanted();
  const std::string key = clean + "|" + wLang_ + "|" + wRegion_ + (reels ? "|R" : "");
  if (key == requested_) return false;  // HELLO / PING repetes : rien a refaire
  requested_ = key;
  themeIdx_ = langIdx_ = regionIdx_ = Idx();
  reelsIdx_ = reelsRegionIdx_ = Idx();
  langDir_.clear();
  regionDir_.clear();
  reelsDir_.clear();
  reelsRegionDir_.clear();
  if (reels) {  // v398 : independants du theme (charges meme si le dossier du theme est absent de la SD) ; region absente = us ; r_<region> absent = base seule
    const std::string rd = std::string(THEMES_DIR) + "logos-reels";
    if (fs.isDir(rd)) {
      reelsDir_ = rd;
      loadIdx(fs, rd + "/_index.bin", reelsIdx_);
      const std::string rc = "r_" + (wRegion_.size() == 2 ? wRegion_ : std::string("us"));
      if (fs.isDir(rd + "/" + rc)) {
        reelsRegionDir_ = rd + "/" + rc;
        loadIdx(fs, reelsRegionDir_ + "/_index.bin", reelsRegionIdx_);
      }
      logf("THEME", "logos reels : actifs (index %zu, region %s %zu)", reelsIdx_.v.size(), reelsRegionDir_.empty() ? "-" : rc.c_str(), reelsRegionIdx_.v.size());
    } else {
      logf("THEME", "logos reels demandes mais %s absent de la SD (Mode 1 / Mode 20 du toolkit)", rd.c_str());
    }
  }
  logoTheme_ = clean;
  if (clean.empty()) {
    logf("THEME", "logos systeme : (defaut)");
    return true;
  }
  const std::string dir = std::string(THEMES_DIR) + clean;
  if (!fs.isDir(dir)) {
    logf("THEME", "dossier %s absent de la SD -> logos par defaut", dir.c_str());
    logoTheme_.clear();
    return true;
  }
  loadIdx(fs, dir + "/_index.bin", themeIdx_);
  auto variant = [&](const std::string &code, std::string &vdir, Idx &vidx) {
    const std::string d = dir + "/" + code;
    if (!fs.isDir(d)) return;
    vdir = d;
    loadIdx(fs, d + "/_index.bin", vidx);
  };
  if (wLang_.size() == 2 && wLang_ != "en") variant("l_" + wLang_, langDir_, langIdx_);
  if (wRegion_.size() == 2 && wRegion_ != "us") variant("r_" + wRegion_, regionDir_, regionIdx_);
  logf("THEME", "logos systeme : %s%s variantes : langue=%s region=%s", clean.c_str(),
       themeIdx_.loaded ? (" (index " + std::to_string(themeIdx_.v.size()) + " logos)").c_str() : " (sans index -> recherche directe)",
       langDir_.empty() ? "-" : ("l_" + wLang_).c_str(), regionDir_.empty() ? "-" : ("r_" + wRegion_).c_str());
  return true;
}

bool ThemeLogos::anyLogo(const std::string &n) const {
  return (!langDir_.empty() && langIdx_.has(n)) || (!regionDir_.empty() && regionIdx_.has(n)) || themeIdx_.has(n);
}

std::vector<std::string> ThemeLogos::candidates(const std::string &sys) const {
  std::vector<std::string> cand;
  const bool hasTheme = !logoTheme_.empty();
  if (!hasTheme && reelsDir_.empty()) return cand;
  std::string tn = sys;  // nom cherche dans le theme (alias auto-<x> si le theme n'a pas le nom recu)
  if (hasTheme && !anyLogo(tn)) {
    const std::string alt = autoAlias(sys);
    if (!alt.empty() && anyLogo(alt)) tn = alt;
  }
  const bool themeLangHas = hasTheme && !langDir_.empty() && langIdx_.has(tn);
  // le DMD affiche ce que la Recalbox affiche (v246) : logo du theme (langue, region, base) AVANT toute image par defaut ;
  // sauf option feat_lang_priority : image par defaut TRADUITE disponible (index charge) et pas de variante de langue dans le theme
  const bool langDefaultWins = langPriority_ && !themeLangHas && defLangDirOk_ && defLangIdx_.loaded && defLangIdx_.has(sys);
  // v398 -- ordre avec les logos reels : langue du theme, reels (region puis base), region du theme, base du theme
  if (themeLangHas) cand.push_back(langDir_ + "/" + tn + ".raw565");
  if (!langDefaultWins && !reelsDir_.empty()) {
    if (!reelsRegionDir_.empty() && reelsRegionIdx_.has(sys)) cand.push_back(reelsRegionDir_ + "/" + sys + ".raw565");
    if (reelsIdx_.has(sys)) cand.push_back(reelsDir_ + "/" + sys + ".raw565");
  }
  if (hasTheme && !langDefaultWins && !regionDir_.empty() && regionIdx_.has(tn)) cand.push_back(regionDir_ + "/" + tn + ".raw565");
  if (hasTheme && !langDefaultWins && themeIdx_.has(tn)) cand.push_back(std::string(THEMES_DIR) + logoTheme_ + "/" + tn + ".raw565");
  return cand;
}

std::string ThemeLogos::defaultsLangPath(const std::string &rawPath) const {
  if (!defLangDirOk_) return "";
  const size_t pl = std::strlen(DEFAULTS_DIR);
  if (rawPath.compare(0, pl, DEFAULTS_DIR) != 0 || rawPath.size() < 7 || rawPath.compare(rawPath.size() - 7, 7, ".raw565") != 0) return "";
  const std::string name = rawPath.substr(pl);
  // default.raw565 et les fichiers « _* » ne sont jamais traduits
  if (name.empty() || name.find('/') != std::string::npos || name[0] == '_' || name == "default.raw565") return "";
  if (!defLangIdx_.has(name.substr(0, name.size() - 7))) return "";
  return std::string(DEFAULTS_DIR) + defLang_ + "/" + name;
}
