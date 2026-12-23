// ============================================
// safe-modify - Historique des modifications
// ============================================
// Version actuelle : v1
// v1 - 2026-12-23 - Creation (ESSAI, NON compile ni teste : compilation sur DMD1 a faire) : QR code du point d'acces et de la page de configuration sur l'ecran 128x32
//   du demon Pi, report de qr_dmd.h du firmware ESP32 (alpha 4.54 / stable 4.46). Bibliotheque QRCode de Richard Moore (licence MIT, copie locale rbx_qrcode.*).
// ============================================
// Dessin direct dans le framebuffer de Display, sans allocation de tas (QR calcule dans un tableau de 160 octets sur la pile).
// ATTENTION : la bibliotheque NE VERIFIE PAS la capacite de la version (elle retourne 0 meme si le texte deborde, produisant un QR invalide) : table de capacites ici.
// Hauteur de l'ecran = 32 : un QR « version 3 » (29 modules) a 1 point par module ne laisse que 1 point de marge claire ; lecture confirmee sur la dalle ESP32 (2026-12-23), A VERIFIER sur le Pi.
#pragma once

#include <cstdint>
#include <cstdio>
#include <cstring>
#include <string>

#include "display.h"
#include "rbx_qrcode.h"
#include "i18n.h"

namespace qrscreen {

// Dessine le QR a gauche (fond clair) apres avoir efface l'ecran. Retourne l'abscisse ou commence la zone de texte (a droite), ou -1 si le texte est trop long / trop grand.
inline int draw(Display &d, const char *payload) {
  QRCode qr;
  uint8_t buf[160];
  int8_t rc = -1;
  static const uint8_t capM[4] = {14, 26, 42, 62}, capL[4] = {17, 32, 53, 78};
  const size_t plen = strlen(payload);
  for (uint8_t v = 1; v <= 4 && rc != 0; v++) {
    if (plen <= capM[v - 1]) rc = qrcode_initText(&qr, buf, v, ECC_MEDIUM, payload);
    else if (plen <= capL[v - 1]) rc = qrcode_initText(&qr, buf, v, ECC_LOW, payload);
  }
  if (rc != 0) return -1;
  const int n = qr.size;
  if (n > 31) return -1;                                  // ne tient pas dans 32 points de haut
  const int m = (32 - n) / 2 < 3 ? (32 - n) / 2 : 3;      // marge claire : 3 points pour la version 2, 1 point pour la version 3
  const uint16_t light = Display::color565(235, 235, 235);
  d.clearScreen();
  d.fillRect(0, 0, n + 2 * m, 32, light);
  for (int y = 0; y < n; y++)
    for (int x = 0; x < n; x++)
      if (qrcode_getModule(&qr, x, y)) d.drawPixel((int16_t)(m + x), (int16_t)(m + y), 0);
  return n + 2 * m + 4;
}

// Texte de la partie droite : 4 lignes de 8 points (15 caracteres au plus). Efface seulement la zone de texte.
inline void lines(Display &d, int tx, const char *l1, const char *l2, const char *l3, const char *l4, uint16_t c1, uint16_t c2, uint16_t c3, uint16_t c4) {
  d.fillRect((int16_t)(tx - 2), 0, (int16_t)(128 - (tx - 2)), 32, 0);
  d.setFont(nullptr);
  d.setTextWrap(false);
  d.setTextSize(1);
  const char *l[4] = {l1, l2, l3, l4};
  const uint16_t c[4] = {c1, c2, c3, c4};
  for (int i = 0; i < 4; i++) {
    if (!l[i] || !l[i][0]) continue;
    d.setTextColor(c[i]);
    d.setCursor((int16_t)tx, (int16_t)(1 + i * 8));
    d.print(l[i]);
  }
}

// Bandeau clignotant en ligne 1 de l'ecran 1 (QR de la page) : signale que le QR vient de changer (demande utilisateur : sinon on attend sans voir que le texte a change). on = visible.
inline void now(Display &d, const std::string &lang, int tx, bool on) {
  d.fillRect((int16_t)(tx - 2), 0, (int16_t)(128 - (tx - 2)), 8, 0);
  if (!on) return;
  d.setFont(nullptr);
  d.setTextWrap(false);
  d.setTextSize(1);
  d.setTextColor(0xF800);
  d.setCursor((int16_t)tx, 1);
  d.print(lang == "en" ? "NOW!" : lang == "es" ? "AHORA !" : "MAINTENANT !");
}

// scr : 0 = QR Wi-Fi, 1 = QR de la page ; page : 0 = consigne, 1 = detail (nom du reseau ou adresse a taper), 2 = compte a rebours (seulement si remainingSec >= 0).
// banner : vrai = ecran 1 page 0 decale d'une ligne (la ligne 1 est reservee au bandeau now())
inline void right(Display &d, const std::string &lang, int scr, int page, int tx, long remainingSec, const char *ssid, const char *ip, bool banner = false) {
  const uint16_t Y = 0xFFE0, W = 0xFFFF;
  const bool en = (lang == "en"), es = (lang == "es");
  if (page == 2 && remainingSec >= 0) {
    char t[24];
    snprintf(t, sizeof(t), "%ld:%02ld", remainingSec / 60, remainingSec % 60);
    if (en) lines(d, tx, "Back to normal", "WiFi in", t, "", Y, Y, W, W);
    else if (es) lines(d, tx, "Vuelta al WiFi", "normal en", t, "", Y, Y, W, W);
    else lines(d, tx, "Retour au WiFi", "normal dans", t, "", Y, Y, W, W);
    return;
  }
  if (scr == 0) {
    if (page == 0) {
      if (en) lines(d, tx, "Scan to join", "the WiFi", "", "", Y, Y, Y, Y);
      else if (es) lines(d, tx, "Escanee para", "unirse al", "WiFi", "", Y, Y, Y, Y);
      else lines(d, tx, "Scannez pour", "rejoindre le", "WiFi", "", Y, Y, Y, Y);
    } else {
      // nom du reseau : coupe apres le dernier « - » s'il depasse 15 caracteres
      const std::string s = ssid;
      std::string a = s, b;
      if (s.size() > 15) {
        const size_t k = s.rfind('-', 14);
        if (k != std::string::npos && k > 0) { a = s.substr(0, k + 1); b = s.substr(k + 1); }
        else { a = s.substr(0, 15); b = s.substr(15); }
      }
      const char *lab = en ? "WiFi network:" : es ? "Red WiFi:" : "Reseau WiFi :";
      lines(d, tx, lab, a.c_str(), b.c_str(), "", Y, W, W, W);
    }
  } else {
    if (page == 0) {
      if (banner) {
        if (en) lines(d, tx, "", "Scan to open", "the setup", "page", Y, Y, Y, Y);
        else if (es) lines(d, tx, "", "Escanee para", "abrir la", "pagina", Y, Y, Y, Y);
        else lines(d, tx, "", "Scannez pour", "ouvrir la page", "de reglage", Y, Y, Y, Y);
      } else if (en) lines(d, tx, "Scan to open", "the setup", "page", "", Y, Y, Y, Y);
      else if (es) lines(d, tx, "Escanee para", "abrir la", "pagina", "", Y, Y, Y, Y);
      else lines(d, tx, "Scannez pour", "ouvrir la page", "de reglage", "", Y, Y, Y, Y);
    } else {
      lines(d, tx, en ? "Or type:" : es ? "O escriba:" : "Ou tapez :", ip, "", "", Y, W, W, W);
    }
  }
}

}  // namespace qrscreen
