// decowin.h -- periodes d'activation des widgets (meme codage et memes regles que le firmware ESP32 v443) : une plage horaire + des jours par widget.
// 0 = toujours actif. Bits 0-10 : minute de debut, 11-21 : minute de fin, 22-28 : jours (bit 0 = lundi). Fin avant debut = la plage passe minuit et
// appartient au jour ou elle COMMENCE ; debut = fin = journee entiere. Texte : « HH:MM-HH:MM/12345 » (1 = lundi ... 7 = dimanche).
#pragma once
#include <cstdint>
#include <cstdio>
#include <ctime>
#include <string>

namespace decowin {

// S'arrete au 1er caractere qui n'est pas un jour. Invalide ou aucun jour = 0 (toujours).
inline uint32_t parse(const std::string &s) {
  if (s.size() < 13 || s[2] != ':' || s[5] != '-' || s[8] != ':' || s[11] != '/') return 0;
  static const int POS[8] = {0, 1, 3, 4, 6, 7, 9, 10};
  for (int i : POS)
    if (s[i] < '0' || s[i] > '9') return 0;
  auto two = [&s](int i) { return (s[i] - '0') * 10 + (s[i + 1] - '0'); };
  if (two(0) > 23 || two(3) > 59 || two(6) > 23 || two(9) > 59) return 0;
  uint32_t days = 0;
  for (size_t i = 12; i < s.size() && s[i] >= '1' && s[i] <= '7'; i++) days |= 1u << (s[i] - '1');
  const uint32_t a = two(0) * 60 + two(3), b = two(6) * 60 + two(9);
  if (!days || (a == b && days == 127)) return 0;
  return a | (b << 11) | (days << 22);
}

inline std::string format(uint32_t w) {  // inverse de parse() ; "" si 0
  if (!w) return std::string();
  const unsigned s = w & 0x7FF, e = (w >> 11) & 0x7FF;
  char b[24];
  std::snprintf(b, sizeof(b), "%02u:%02u-%02u:%02u/", s / 60, s % 60, e / 60, e % 60);
  std::string out = b;
  for (int i = 0; i < 7; i++)
    if (w & (1u << (22 + i))) out += (char)('1' + i);
  return out;
}

inline bool activeAt(uint32_t w, const struct tm &lt) {
  if (!w) return true;
  if (lt.tm_year <= 100) return true;  // heure inconnue : rien n'est filtre
  const int cur = lt.tm_hour * 60 + lt.tm_min, s = w & 0x7FF, e = (w >> 11) & 0x7FF;
  int day = (lt.tm_wday + 6) % 7;  // 0 = lundi
  if (s < e) {
    if (cur < s || cur >= e) return false;
  } else if (s > e && cur < s) {
    if (cur >= e) return false;
    day = (day + 6) % 7;  // apres minuit : jour de debut = la veille
  }
  return (w >> (22 + day)) & 1;
}

inline bool activeNow(uint32_t w) {
  if (!w) return true;
  const time_t t = std::time(nullptr);
  struct tm lt;
  localtime_r(&t, &lt);
  return activeAt(w, lt);
}

}  // namespace decowin
