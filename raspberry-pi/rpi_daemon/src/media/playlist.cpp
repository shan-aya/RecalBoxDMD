#include "playlist.h"

#include <sys/stat.h>

#include <cstdio>
#include <sstream>

#include "log.h"

// Permutation de [0, n) parametree par seed (reseau de Feistel) -- identique a shufPermute() du firmware ESP32.
static uint32_t shufPermute(uint32_t i, uint32_t n, uint32_t seed) {
  uint8_t half = 2;
  while ((1UL << (2 * half)) < n) half++;
  const uint32_t mask = (1UL << half) - 1;
  do {  // le domaine (puissance de 4) depasse n : on reitere jusqu'a retomber dans [0, n)
    uint32_t l = i >> half, r = i & mask;
    for (uint32_t k = 0; k < 4; k++) {
      uint32_t x = r + seed + k * 0x9E3779B9u;
      x ^= x >> 16;
      x *= 0x85EBCA6Bu;
      x ^= x >> 13;
      x *= 0xC2B2AE35u;
      x ^= x >> 16;
      const uint32_t t = l ^ (x & mask);
      l = r;
      r = t;
    }
    i = (l << half) | r;
  } while (i >= n);
  return i;
}

void Playlist::configure(const std::string &name, bool random) {
  if (name != name_) {
    name_ = name;
    lines_.clear();
    mtime_ = -1;
    seq_ = 0;
    cycleLoaded_ = false;
  }
  random_ = random;
}

void Playlist::reloadIfChanged(const SdFs &fs) {
  if (name_.empty()) {
    lines_.clear();
    return;
  }
  const std::string path = "/playlists/" + name_;
  int64_t mt = fs.mtime(path);
  if (mt == mtime_ && !lines_.empty()) return;
  mtime_ = mt;
  lines_.clear();
  std::vector<uint8_t> data;
  if (!fs.readAll(path, data)) {
    logf("PLAYLIST", "%s absente", path.c_str());
    return;
  }
  std::istringstream in(std::string(data.begin(), data.end()));
  std::string line;
  while (std::getline(in, line)) {
    line = trim(line);
    // isValidPlaylistLine : non vide, ni '#' ni ';', et commence par '/'
    if (!line.empty() && line[0] == '/') lines_.push_back(line);
  }
  if (seq_ >= lines_.size()) seq_ = 0;
  sig_ = 2166136261u;  // FNV-1a des lignes retenues
  for (const std::string &l : lines_) {
    for (unsigned char c : l) sig_ = (sig_ ^ c) * 16777619u;
    sig_ = (sig_ ^ '\n') * 16777619u;
  }
  cycleLoaded_ = false;
  logf("PLAYLIST", "%s : %zu lignes valides", path.c_str(), lines_.size());
}

void Playlist::newCycle(int avoidIdx) {
  const uint32_t n = (uint32_t)lines_.size();
  for (int t = 0; t < 16; t++) {
    seed_ = (uint32_t)rng_();
    if (n <= 1 || (int)shufPermute(0, n, seed_) != avoidIdx) break;  // pas le dernier GIF du cycle precedent en tete
  }
  pos_ = 0;
}

void Playlist::saveCycle() const {
  const size_t slash = statePath_.find_last_of('/');
  if (slash != std::string::npos && slash > 0) ::mkdir(statePath_.substr(0, slash).c_str(), 0755);  // existe deja : sans effet
  const std::string tmp = statePath_ + ".tmp";
  FILE *f = std::fopen(tmp.c_str(), "w");
  if (!f) return;  // illisible / lecture seule : le cycle reste en memoire
  const bool ok = std::fprintf(f, "%u %zu %u %u\n", sig_, lines_.size(), seed_, pos_) > 0;
  if (std::fclose(f) == 0 && ok) std::rename(tmp.c_str(), statePath_.c_str());
}

void Playlist::loadCycle() {
  unsigned sig = 0, n = 0, seed = 0, pos = 0;
  FILE *f = std::fopen(statePath_.c_str(), "r");
  const bool read = f && std::fscanf(f, "%u %u %u %u", &sig, &n, &seed, &pos) == 4;
  if (f) std::fclose(f);
  if (read && sig == sig_ && n == lines_.size() && pos < n) {
    seed_ = seed;
    pos_ = pos;
  } else {
    newCycle(-1);
    saveCycle();
  }
  cycleLoaded_ = true;
  logf("PLAYLIST", "cycle aleatoire : %u/%zu deja joues", pos_, lines_.size());
}

int Playlist::count(const SdFs &fs) {
  reloadIfChanged(fs);
  return (int)lines_.size();
}

std::string Playlist::next(const SdFs &fs) {
  reloadIfChanged(fs);
  if (lines_.empty()) return "";
  if (random_) {
    if (!cycleLoaded_) loadCycle();
    const uint32_t n = (uint32_t)lines_.size();
    const uint32_t idx = shufPermute(pos_, n, seed_);
    if (pos_ + 1 < n) {
      pos_++;
    } else {
      newCycle((int)idx);
      logf("PLAYLIST", "tous les GIF ont ete joues : nouveau cycle aleatoire");
    }
    saveCycle();
    return lines_[idx];
  }
  if (seq_ >= lines_.size()) seq_ = 0;
  return lines_[seq_++];
}
