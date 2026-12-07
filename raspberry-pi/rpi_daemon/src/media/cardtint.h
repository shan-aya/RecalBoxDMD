// cardtint.h -- cartes texte teintees selon le theme de la Recalbox (portage de cardThemeColor / cardTintBuffer du firmware v440).
// Une carte porte un repere de 4 pixels quasi noirs (ligne 1, x 0..3) : 2 pixels fixes + la luminance de sa couleur de base.
// Couleurs : /systems/_defaults/_themes/<theme>/_colors.txt, une ligne « systeme=RRGGBB » (ecrit par le toolkit).
#pragma once
#include <cstddef>
#include <cstdint>
#include <cstdlib>
#include <string>

// Luminance de base de la carte (16..250), ou -1 si l'image n'est pas une carte.
inline int cardMarkLuma(const uint16_t *px, int width) {
  const uint16_t *m = px + width;
  if (m[0] != 0x0802 || m[1] != 0x1001 || (m[2] & ~0x1803) != 0x0020 || (m[3] & ~0x1803) != 0x0020) return -1;
  const int base = ((((m[2] >> 11) << 2) | (m[2] & 3)) << 4) | (((m[3] >> 11) << 2) | (m[3] & 3));
  return base < 16 ? 16 : (base > 250 ? 250 : base);
}

// Systeme d'un chemin « /systems/<systeme>/... » ("" sinon).
inline std::string cardSystemOf(const std::string &path) {
  if (path.compare(0, 9, "/systems/") != 0) return "";
  const size_t end = path.find('/', 9);
  return end == std::string::npos ? std::string() : path.substr(9, end - 9);
}

// Cherche « systeme=RRGGBB » dans le texte d'un _colors.txt.
inline bool cardColorLookup(const std::string &text, const std::string &system, uint8_t rgb[3]) {
  size_t start = 0;
  while (start < text.size()) {
    size_t end = text.find('\n', start);
    if (end == std::string::npos) end = text.size();
    size_t len = end - start;
    if (len && text[start + len - 1] == '\r') len--;
    if (len == system.size() + 7 && text.compare(start, system.size(), system) == 0 && text[start + system.size()] == '=') {
      const unsigned long v = std::strtoul(text.substr(start + system.size() + 1, 6).c_str(), nullptr, 16);
      rgb[0] = (uint8_t)(v >> 16);
      rgb[1] = (uint8_t)(v >> 8);
      rgb[2] = (uint8_t)v;
      return true;
    }
    start = end + 1;
  }
  return false;
}

// Reteinte : sous la luminance de base, noir -> couleur ; au-dessus, couleur -> blanc (reflets).
inline void cardTint(uint16_t *px, size_t count, int base, const uint8_t col[3]) {
  for (size_t i = 0; i < count; i++) {
    const uint16_t v = px[i];
    const int y = (((v >> 11) << 3) * 77 + (((v >> 5) & 63) << 2) * 150 + ((v & 31) << 3) * 29) >> 8;
    int c[3];
    for (int k = 0; k < 3; k++) c[k] = (y <= base) ? col[k] * y / base : col[k] + (255 - col[k]) * (y - base) / (255 - base);
    px[i] = (uint16_t)(((c[0] & 0xF8) << 8) | ((c[1] & 0xFC) << 3) | (c[2] >> 3));
  }
}
