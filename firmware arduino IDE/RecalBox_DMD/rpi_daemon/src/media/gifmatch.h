// gifmatch.h -- correspondance TITRE DU JEU <-> NOM DE GIF (GIFs du jeu, firmware v421).
// COPIE EXACTE de la regle du firmware ESP32 (RecalBox_DMD.ino : ggNorm / ggScanMaster) et de tools/gifmatch.py ; cas de test communs :
// tools/test_gifmatch.py (Python) et rpi_daemon/tools/test_gifmatch.cpp (celui-ci). Toute modification de la regle doit etre faite PARTOUT.
//
//  - normalisation : minuscules, lettres/chiffres ASCII seuls, accents latins courants replies sur la lettre de base (e, a, o, u... ; ae, oe, ss),
//    texte entre (...) et [...] ignore, tout autre caractere ignore ;
//  - rang 3 : nom du GIF identique au titre ; rang 2 : le nom du GIF est contenu dans le titre ; rang 1 : le titre est contenu dans le nom du GIF ;
//    le plus court des deux doit avoir au moins 4 caracteres (identite : 3) ; un GIF dont le nom normalise a moins de 3 caracteres est ignore ;
//  - seul le meilleur rang trouve est retenu (le DMD tire au hasard parmi eux).
#pragma once
#include <cstddef>
#include <string>

inline std::string ggNorm(const std::string &s) {
  static const char *const F[32] = {"a", "a", "a", "a", "a", "a", "ae", "c", "e", "e", "e", "e", "i", "i", "i", "i",
                                    "d", "n", "o", "o", "o", "o", "o",  "",  "o", "u", "u", "u", "u", "y", "",  "ss"};
  std::string out;
  int depth = 0;
  for (size_t i = 0; i < s.size(); i++) {
    unsigned char c = (unsigned char)s[i];
    if (c == '(' || c == '[') { depth++; continue; }
    if (c == ')' || c == ']') { if (depth > 0) depth--; continue; }
    if (depth > 0) continue;
    const char *fold = nullptr;
    if (c == 0xC3 && i + 1 < s.size()) {  // lettres accentuees latines U+00C0..U+00FF
      const unsigned char d = (unsigned char)s[i + 1];
      i++;
      if (d >= 0x80 && d <= 0xBF) {
        fold = F[(d >= 0xA0 ? d - 0xA0 : d - 0x80) & 31];
        if (d == 0xBF) fold = "y";  // ÿ
      } else {
        fold = "";
      }
    } else if (c == 0xC5 && i + 1 < s.size()) {
      const unsigned char d = (unsigned char)s[i + 1];
      i++;
      fold = (d == 0x92 || d == 0x93) ? "oe" : "";
    } else if (c >= 0x80) {
      continue;  // autre octet non ASCII : ignore
    }
    if (fold) { out += fold; continue; }
    if (c >= 'A' && c <= 'Z') c = (unsigned char)(c + 32);
    if ((c >= 'a' && c <= 'z') || (c >= '0' && c <= '9')) out += (char)c;
  }
  return out;
}

// Cle normalisee du nom de fichier d'un GIF (sans dossier ni .gif) ; "" si ce n'est pas un .gif exploitable (nom normalise < 3).
inline std::string ggGifKey(const std::string &path) {
  const size_t sl = path.find_last_of("/\\");
  const std::string base = (sl == std::string::npos) ? path : path.substr(sl + 1);
  if (base.size() < 5) return "";
  const std::string ext = base.substr(base.size() - 4);
  if (!(ext[0] == '.' && (ext[1] == 'g' || ext[1] == 'G') && (ext[2] == 'i' || ext[2] == 'I') && (ext[3] == 'f' || ext[3] == 'F'))) return "";
  const std::string g = ggNorm(base.substr(0, base.size() - 4));
  return g.size() >= 3 ? g : "";
}

// 3 identique, 2 le GIF est contenu dans le titre, 1 le titre est contenu dans le GIF, 0 aucun.
inline int ggRank(const std::string &t, const std::string &g) {
  const size_t tl = t.size(), gl = g.size();
  if (gl == tl && g == t) return 3;
  if (gl >= 4 && gl < tl && t.find(g) != std::string::npos) return 2;
  if (tl >= 4 && tl < gl && g.find(t) != std::string::npos) return 1;
  return 0;
}
