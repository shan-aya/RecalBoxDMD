// census.cpp -- recensement anonyme des DMD (voir census.h). Protocole : F:\RETROBOXLED_stats\README.md.
#include "census.h"

#include <dirent.h>
#include <sys/stat.h>
#include <unistd.h>

#include <algorithm>
#include <cctype>
#include <cstdint>
#include <cstdio>
#include <ctime>
#include <fstream>
#include <vector>

#include <httplib.h>

#include "config.h"
#include "log.h"

namespace {
constexpr const char *kHost = "rbdmd-stats.retroboxled.workers.dev";  // HTTP simple, comme l'ESP32
constexpr int kHour = 3600, kDay = 86400;

std::string readTrim(const std::string &path) {
  std::ifstream f(path);
  std::string s((std::istreambuf_iterator<char>(f)), std::istreambuf_iterator<char>());
  while (!s.empty() && (s.back() == '\n' || s.back() == '\r' || s.back() == ' ' || s.back() == '\0')) s.pop_back();
  return s;
}

std::string installPrefix() {
  char buf[4096];
  const ssize_t n = readlink("/proc/self/exe", buf, sizeof(buf) - 1);
  if (n <= 0) return "";
  std::string p(buf, (size_t)n);
  const size_t a = p.rfind('/');
  if (a == std::string::npos || a == 0) return "";
  p = p.substr(0, a);  // .../bin
  const size_t b = p.rfind('/');
  return b == std::string::npos ? std::string() : p.substr(0, b);
}

// Numero de serie du processeur : /proc/cpuinfo (« Serial : 00000000abcdef01 »), sinon l'arbre materiel (Pi 5).
std::string cpuSerial() {
  std::ifstream f("/proc/cpuinfo");
  std::string line;
  while (std::getline(f, line)) {
    if (line.compare(0, 6, "Serial") != 0) continue;
    const size_t c = line.find(':');
    if (c == std::string::npos) continue;
    std::string v = line.substr(c + 1);
    v.erase(0, v.find_first_not_of(" \t"));
    while (!v.empty() && std::isspace((unsigned char)v.back())) v.pop_back();
    std::transform(v.begin(), v.end(), v.begin(), [](unsigned char ch) { return (char)std::tolower(ch); });
    if (!v.empty() && v.find_first_not_of('0') != std::string::npos) return v;
  }
  std::string v = readTrim("/sys/firmware/devicetree/base/serial-number");
  std::transform(v.begin(), v.end(), v.begin(), [](unsigned char ch) { return (char)std::tolower(ch); });
  return v.find_first_not_of('0') != std::string::npos ? v : std::string();
}

// MAC des interfaces PHYSIQUES (celles qui ont un « device ») : majuscules « AA:BB:.. », triees, 4 au plus.
std::vector<std::string> physicalMacs() {
  std::vector<std::string> out;
  DIR *d = opendir("/sys/class/net");
  if (!d) return out;
  while (dirent *e = readdir(d)) {
    const std::string name = e->d_name;
    if (name == "." || name == ".." || name == "lo") continue;
    struct stat st;
    if (stat(("/sys/class/net/" + name + "/device").c_str(), &st) != 0) continue;  // virtuelle (docker, pont, tunnel...)
    std::string mac = readTrim("/sys/class/net/" + name + "/address");
    std::transform(mac.begin(), mac.end(), mac.begin(), [](unsigned char ch) { return (char)std::toupper(ch); });
    if (mac.size() == 17 && mac != "00:00:00:00:00:00") out.push_back(mac);
  }
  closedir(d);
  std::sort(out.begin(), out.end());
  out.erase(std::unique(out.begin(), out.end()), out.end());
  if (out.size() > 4) out.resize(4);
  return out;
}

// Une route par defaut existe (sinon le reseau n'est pas encore monte : on attend sans rien tenter).
bool hasDefaultRoute() {
  std::ifstream f("/proc/net/route");
  std::string line;
  std::getline(f, line);  // en-tete
  while (std::getline(f, line)) {
    char ifn[32] = {0};
    unsigned long dest = 1;
    if (std::sscanf(line.c_str(), "%31s %lx", ifn, &dest) == 2 && dest == 0) return true;
  }
  return false;
}

// --- SHA-256 (FIPS 180-4), autonome : le demon n'est lie a aucune bibliotheque de chiffrement ---
struct Sha256 {
  uint32_t h[8] = {0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19};
  static uint32_t ror(uint32_t x, int n) { return (x >> n) | (x << (32 - n)); }
  void block(const uint8_t *p) {
    static const uint32_t k[64] = {
        0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5, 0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74,
        0x80deb1fe, 0x9bdc06a7, 0xc19bf174, 0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da, 0x983e5152, 0xa831c66d,
        0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967, 0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e,
        0x92722c85, 0xa2bfe8a1, 0xa81a664b, 0xc24b8b70, 0xc76c51a3, 0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070, 0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5,
        0x391c0cb3, 0x4ed8aa4a, 0x5b9cca4f, 0x682e6ff3, 0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208, 0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2};
    uint32_t w[64];
    for (int i = 0; i < 16; i++) w[i] = (uint32_t)p[4 * i] << 24 | (uint32_t)p[4 * i + 1] << 16 | (uint32_t)p[4 * i + 2] << 8 | p[4 * i + 3];
    for (int i = 16; i < 64; i++) {
      const uint32_t s0 = ror(w[i - 15], 7) ^ ror(w[i - 15], 18) ^ (w[i - 15] >> 3);
      const uint32_t s1 = ror(w[i - 2], 17) ^ ror(w[i - 2], 19) ^ (w[i - 2] >> 10);
      w[i] = w[i - 16] + s0 + w[i - 7] + s1;
    }
    uint32_t a = h[0], b = h[1], c = h[2], d = h[3], e = h[4], f = h[5], g = h[6], hh = h[7];
    for (int i = 0; i < 64; i++) {
      const uint32_t t1 = hh + (ror(e, 6) ^ ror(e, 11) ^ ror(e, 25)) + ((e & f) ^ (~e & g)) + k[i] + w[i];
      const uint32_t t2 = (ror(a, 2) ^ ror(a, 13) ^ ror(a, 22)) + ((a & b) ^ (a & c) ^ (b & c));
      hh = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2;
    }
    h[0] += a; h[1] += b; h[2] += c; h[3] += d; h[4] += e; h[5] += f; h[6] += g; h[7] += hh;
  }
};
}  // namespace

std::string Census::sha256Hex16(const std::string &in) {
  Sha256 s;
  std::vector<uint8_t> m(in.begin(), in.end());
  const uint64_t bits = (uint64_t)in.size() * 8;
  m.push_back(0x80);
  while (m.size() % 64 != 56) m.push_back(0);
  for (int i = 7; i >= 0; i--) m.push_back((uint8_t)(bits >> (8 * i)));
  for (size_t i = 0; i < m.size(); i += 64) s.block(&m[i]);
  char out[33];
  for (int i = 0; i < 16; i++) std::snprintf(out + 2 * i, 3, "%02x", (unsigned)((s.h[i / 4] >> (24 - 8 * (i % 4))) & 0xff));
  return std::string(out, 32);
}

void Census::start() {
  prefix_ = installPrefix();
  stop_ = false;
  th_ = std::thread([this] { run(); });
}

void Census::stop() {
  {
    std::lock_guard<std::mutex> lk(m_);
    stop_ = true;
  }
  cv_.notify_all();
  if (th_.joinable()) th_.join();
}

bool Census::sleepFor(int seconds) {
  std::unique_lock<std::mutex> lk(m_);
  return !cv_.wait_for(lk, std::chrono::seconds(seconds), [this] { return stop_; });
}

void Census::run() {
  if (!sleepFor(10)) return;
  for (;;) {
    const int next = checkOnce();
    if (!sleepFor(next)) return;
  }
}

int Census::checkOnce() {
  if (!cfg_.getBool("anon_stats", true)) return kHour;  // coupe a la main dans config.ini : rien
  if (prefix_.empty()) return kDay;                      // lancement a la main (pas d'installation) : rien
  const std::string ver = readTrim(prefix_ + "/PI_VERSION");
  if (ver.size() != 4 || ver[1] != '.') return kDay;
  const std::string ch = readTrim(prefix_ + "/PI_CHANNEL") == "alpha" ? "alpha" : "stable";
  const time_t now = std::time(nullptr);
  if (now < 1700000000L || !hasDefaultRoute()) return 30;  // heure ou reseau pas encore la
  const std::string tag = ver + "/" + ch;
  const std::string statePath = prefix_ + "/census_state";
  {
    std::ifstream sf(statePath);
    std::string lastTag;
    long long lastTs = 0;
    if (sf >> lastTag >> lastTs && lastTag == tag && (long long)now - lastTs < 30LL * kDay) return kHour;  // rien de neuf : aucune connexion
  }
  const std::string serial = cpuSerial();
  const std::vector<std::string> macs = physicalMacs();
  if (serial.empty() && macs.empty()) return kDay;
  const std::string id = sha256Hex16("rbdmd:" + (serial.empty() ? macs.front() : serial));
  std::string body = "id=" + id + "&p=rpi&fw=" + ver + "&ch=" + ch;
  if (!macs.empty()) {
    body += "&al=";
    for (size_t i = 0; i < macs.size(); i++) body += (i ? "%2C" : "") + sha256Hex16("rbdmd:" + macs[i]);
  }
  const uint64_t t0 = nowMs();
  httplib::Client cli(kHost, 80);
  cli.set_connection_timeout(5, 0);
  cli.set_read_timeout(5, 0);
  cli.set_write_timeout(5, 0);
  auto res = cli.Post("/dmd", body, "application/x-www-form-urlencoded");
  const int status = res ? res->status : 0;
  const bool ok = status == 204;
  if (ok) {
    const std::string tmp = statePath + ".tmp";
    std::FILE *f = std::fopen(tmp.c_str(), "w");
    if (f) {
      std::fprintf(f, "%s %lld\n", tag.c_str(), (long long)now);
      std::fclose(f);
      std::rename(tmp.c_str(), statePath.c_str());
    }
    failStreak_ = 0;
  } else {
    failStreak_++;
  }
  // Echec juste apres le demarrage (DNS pas encore pret...) : 2 nouveaux essais a 2 min, puis le lendemain
  const int next = ok ? kHour : (failStreak_ <= 2 ? 120 : kDay);
  logf("CENSUS", "%s %s (%u alias, HTTP %d, %llu ms)%s", tag.c_str(), ok ? "envoye" : "echec", (unsigned)macs.size(), status,
       (unsigned long long)(nowMs() - t0), ok ? "" : (next == kDay ? ", nouvel essai dans 24 h" : ", nouvel essai dans 2 min"));
  if (!ok && next == kDay) failStreak_ = 0;
  return next;
}
