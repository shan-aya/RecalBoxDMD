// widgets.cpp -- voir widgets.h. Le code d'affichage est celui du firmware (widgets_fw.inc, genere) compile derriere compat/Arduino.h.
#include "widgets.h"

#include <chrono>
#include <cmath>
#include <cstdlib>
#include <ctime>
#include <thread>

#include "log.h"

// Le code du firmware n'est pas ecrit pour nos options de compilation : on coupe ses avertissements, pas les notres.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wunused-function"
#pragma GCC diagnostic ignored "-Wunused-variable"
#pragma GCC diagnostic ignored "-Wunused-parameter"
#pragma GCC diagnostic ignored "-Wsign-compare"
#pragma GCC diagnostic ignored "-Wmisleading-indentation"
#pragma GCC diagnostic ignored "-Wunused-but-set-variable"
#pragma GCC diagnostic ignored "-Wimplicit-fallthrough"
#pragma GCC diagnostic ignored "-Wmaybe-uninitialized"
#pragma GCC diagnostic ignored "-Wparentheses"
#pragma GCC diagnostic ignored "-Wtype-limits"
#pragma GCC diagnostic ignored "-Wformat-truncation"
#pragma GCC diagnostic ignored "-Wdangling-else"

#include "Arduino.h"

// ----------------------------------------------------------------------------------------------------------------- etat (RecalBox_DMD.ino)
extern Display *display;                     // defini dans clock.cpp (la « matrice » du firmware)
extern int32_t clockAnimCol[5], clockDigitCol[5];
extern uint16_t g_clkColorVer;
extern bool clockNeonCustomColor;             // globaux attendus par clock_themes.h (definis dans clock.cpp)
extern uint8_t clockNeonR, clockNeonG, clockNeonB;

String uiLanguage = "fr";
uint8_t decoDur[11] = {60, 10, 15, 10, 60, 15, 8, 1, 15, 30, 15};   // 0 horloge, 1 date, 2 ephemeride, 3 compte a rebours, 4 ambiance, 5 meteo, 6 stats, 7 citations, 8-10 Recalbox
int32_t decoAmbCol[9][2] = {{-1, -1}, {-1, -1}, {-1, -1}, {-1, -1}, {-1, -1}, {-1, -1}, {-1, -1}, {-1, -1}, {-1, -1}};
float decoLat = 0.0f, decoLon = 0.0f;        // position de l'ephemeride (0,0 = non definie)
String decoPlace = "";
#define DECO_EV_COUNT 10
String decoEvName[DECO_EV_COUNT];
uint32_t decoEvDate[DECO_EV_COUNT] = {0};
uint8_t decoEvYearly[DECO_EV_COUNT] = {0};
uint8_t decoEvOn[DECO_EV_COUNT] = {1, 1, 1, 1, 1, 1, 1, 1, 1, 1};
uint8_t decoAmbStyle = 0;                    // 0 = aleatoire, 1 plasma, 2 pluie, 3 etoiles, 4 vie, 5 liquide, 6 sable, 7 sable 2, 8 lava lamp
String decoQuoteTheme = "";
int g_skyPass = 0;                           // numero de bande du ciel (une seule ici : toujours 0)

namespace {
std::function<bool()> g_cmdPending;
std::function<void()> g_service;
uint64_t g_lastFlushMs = 0;

// Presente l'image en cours (le firmware dessine directement sur la matrice DMA ; ici il faut un show()). Au plus un tous les 4 ms.
void flushDisplay() {
  const uint64_t n = nowMs();
  if (display && n - g_lastFlushMs >= 4) {
    g_lastFlushMs = n;
    display->show();
  }
}
}  // namespace

void delay(unsigned long ms) {
  flushDisplay();
  std::this_thread::sleep_for(std::chrono::milliseconds(ms));
}

#include "clock_themes.h"    // (copie corrigee, voir CMakeLists.txt) : police des chiffres utilisee par clock_ambient.inc
#include "clock_ambient.inc"   // plasma, lave... (deja utilises par les themes d'horloge ; static, donc sans conflit avec clock.cpp)

// Interruption commune des widgets : true = il faut s'arreter (une commande attend dans la file). Entretient le reseau (HELLO / PING).
static bool decoStop(bool preview) {
  flushDisplay();
  if (g_service) g_service();
  if (g_cmdPending && g_cmdPending()) return true;
  return false;
}
static bool decoWait(unsigned long durMs, bool preview) {
  const unsigned long t0 = millis();
  while (millis() - t0 < durMs) {
    if (decoStop(preview)) return false;
    delay(20);
  }
  return true;
}

static const uint16_t *g_skyBgImg = nullptr;   // fond image des widgets Recalbox (a la place du ciel)

#include "widgets_fw.inc"

// Boucle d'animation du ciel : fg(canevas, image, ctx) dessine l'avant-plan par-dessus le ciel. 1 termine, 0 interrompu.
// Le firmware dessine par BANDES de 1 a 4 Ko faute de tas ; le Pi a la place d'un canevas complet 128 x 32 (une seule bande).
static int decoSkyRun(unsigned long durMs, bool preview, int cls, void (*fg)(Adafruit_GFX &, int, void *), void *ctx) {
  static Display canvas(nullptr);
  time_t now0;
  time(&now0);
  struct tm t0t;
  localtime_r(&now0, &t0t);
  const float h0 = t0t.tm_hour + t0t.tm_min / 60.0f + t0t.tm_sec / 3600.0f;
  s_skyRise = 6.0f;
  s_skySet = 21.0f;
  if (!(decoLat == 0.0f && decoLon == 0.0f) && t0t.tm_year >= 100) {  // le ciel suit les heures reelles de lever / coucher du soleil
    time_t rs = 0, st = 0;
    bool pd = false;
    if (decoSunTimes(decoLat, decoLon, now0, rs, st, pd)) {
      struct tm ta, tb;
      localtime_r(&rs, &ta);
      localtime_r(&st, &tb);
      const float r = ta.tm_hour + ta.tm_min / 60.0f, s = tb.tm_hour + tb.tm_min / 60.0f;
      if (s > r + 4.0f) {
        s_skyRise = r;
        s_skySet = s;
      }
    }
  }
  const unsigned long t0 = millis();
  unsigned long last = 0;
  int f = 0;
  while (millis() - t0 < durMs) {
    if (decoStop(preview)) return 0;
    if (millis() - last < 50) {
      delay(2);
      continue;
    }
    last = millis();
    g_skyPass = 0;
    if (g_skyBgImg) canvas.drawRGBBitmap(0, 0, g_skyBgImg, 128, 32);
    else skyDraw(canvas, skyEffHour(h0 + (millis() - t0) / 3600000.0f), cls, f);
    fg(canvas, f, ctx);
    display->drawRGBBitmap(0, 0, canvas.framebuffer(), 128, 32);
    display->show();
    g_lastFlushMs = nowMs();
    f++;
  }
  return 1;
}

static void decoScratchRelease() {
  s_lvN = 0;
  if (s_lvBalls) {
    LavaBall *p = s_lvBalls;
    s_lvBalls = nullptr;
    free(p);
  }
  if (s_cdPts) {
    CdPt *p = s_cdPts;
    s_cdPts = nullptr;
    free(p);
  }
}

// Execute un widget (decoRunWidgetImpl du firmware). false = interrompu, true = termine ou saute faute de donnees.
static bool decoRunWidgetImpl(int id, bool preview) {
  auto skyOrSkip = [&](const char *name, unsigned long ms, int cls, void (*fg)(Adafruit_GFX &, int, void *), void *ctx) -> bool {
    const int r = decoSkyRun(ms, preview, cls, fg, ctx);
    display->clearScreen();
    display->show();
    return r == 1;
  };
  if (id == 1) {
    time_t now;
    struct tm ti;
    time(&now);
    localtime_r(&now, &ti);
    if (ti.tm_year < 100) { Serial.println("[DECO] date : heure non synchronisee, widget saute"); return true; }
    Serial.println("[DECO] widget date (" + String((int)decoDur[1]) + " s)");
    SkyDateCtx dc;
    dc.t = ti;
    return skyOrSkip("date", (unsigned long)decoDur[1] * 1000UL, decoSkyClass(), skyDateFg, &dc);
  }
  if (id == 2) {
    static SkyEphCtx ec;
    if (!decoEphCompute(&ec)) { Serial.println("[DECO] ephemeride : position ou heure non definie, widget saute"); return true; }
    Serial.println("[DECO] widget ephemeride (" + String((int)decoDur[2]) + " s)");
    return skyOrSkip("ephemeride", (unsigned long)decoDur[2] * 1000UL, decoSkyClass(), skyEphFg, &ec);
  }
  if (id == 3) {
    int idx, ey, em, ed;
    long days;
    if (!decoPickEvent(idx, days, ey, em, ed)) { Serial.println("[DECO] compte a rebours : aucun evenement a venir (ou heure non definie), widget saute"); return true; }
    static SkyCdCtx cc;
    cc.days = days;
    String nm = decoEvName[idx];
    nm.toUpperCase();
    if (nm.length() > 40) nm = nm.substring(0, 40);
    strncpy(cc.name, nm.c_str(), sizeof(cc.name) - 1);
    cc.name[sizeof(cc.name) - 1] = 0;
    if (uiLanguage == "en") snprintf(cc.ds, sizeof(cc.ds), "%02d/%02d", em, ed);
    else snprintf(cc.ds, sizeof(cc.ds), "%02d/%02d", ed, em);
    Serial.println("[DECO] widget compte a rebours (" + String((int)decoDur[3]) + " s)");
    return skyOrSkip("compte a rebours", (unsigned long)decoDur[3] * 1000UL, decoSkyClass(), skyCountFg, &cc);
  }
  if (id == 4) return decoRunAmbiance(preview);
  if (id == 5) {
    if (decoLat == 0.0f && decoLon == 0.0f) { Serial.println("[DECO] meteo : position non definie (page Lieu), widget saute"); return true; }
    const bool moved = s_wx.valid && (fabsf(s_wx.lat - decoLat) > 0.005f || fabsf(s_wx.lon - decoLon) > 0.005f);   // autre lieu = valeurs gardees inutilisables
    if (moved) s_wx.valid = false;
    const bool stale = !s_wx.valid || (millis() - s_wx.fetchedMs) > 30UL * 60000UL;
    if (stale && (preview || moved || !s_wxTried || (millis() - s_wxLastTry) > 120000UL)) {   // apres un echec : pas de nouvel essai avant 2 min (sauf apercu)
      display->clearScreen();
      display->setTextWrap(false);
      display->setTextSize(1);
      display->setTextColor(display->color565(150, 150, 150));
      display->setCursor(40, 12);
      display->print("METEO...");
      display->show();
      decoWeatherFetch();
    }
    Serial.println("[DECO] widget meteo (" + String((int)decoDur[5]) + " s)");
    return skyOrSkip("meteo", (unsigned long)decoDur[5] * 1000UL, decoSkyClass(), skyWxFg, nullptr);
  }
  if (id == 6) return true;  // widget « Statistiques Recalbox » retire du firmware : identifiant reserve, jamais joue
  Serial.println("[DECO] widget " + String(id) + " : non porte (citations / widgets Recalbox : etape suivante), saute");
  return true;
}

static bool decoRunWidget(int id, bool preview) {
  const bool r = decoRunWidgetImpl(id, preview);
  decoScratchRelease();
  return r;
}

#pragma GCC diagnostic pop

// ----------------------------------------------------------------------------------------------------------------- API
namespace {
int32_t hexColor(const std::string &s) {  // « #RRGGBB » -> 0xRRGGBB, sinon -1 (automatique)
  if (s.size() != 7 || s[0] != '#') return -1;
  return (int32_t)(std::strtoul(s.c_str() + 1, nullptr, 16) & 0xFFFFFF);
}
}  // namespace

void Widgets::attach(Display &d) { display = &d; }

void Widgets::setHooks(std::function<bool()> commandPending, std::function<void()> service) {
  g_cmdPending = std::move(commandPending);
  g_service = std::move(service);
}

void Widgets::configure(const Config &cfg, const uint8_t dur[11]) {
  for (int i = 0; i < 11; i++) decoDur[i] = dur[i];
  uiLanguage = cfg.uiLanguage.c_str();
  // anciennes cles DECO_* encore lues (le firmware les renomme en WIDGET_* : meme valeur ; la plus recente gagne)
  auto get = [&](const std::string &base, const std::string &def = "") -> std::string {
    return cfg.has("widget_" + base) ? cfg.get("widget_" + base, def) : cfg.get("deco_" + base, def);
  };
  auto has = [&](const std::string &base) { return cfg.has("widget_" + base) || cfg.has("deco_" + base); };
  decoLat = (float)std::atof(get("lat", "0").c_str());
  decoLon = (float)std::atof(get("lon", "0").c_str());
  std::string place = get("place");
  if (place.size() > 24) place.resize(24);
  decoPlace = place.c_str();
  decoPlace.trim();
  const int amb = std::atoi(get("amb", "0").c_str());
  decoAmbStyle = (uint8_t)((amb >= 0 && amb <= 8) ? amb : 0);
  for (int n = 1; n <= 8; n++)
    for (int k = 0; k < 2; k++) {
      const std::string base = std::string("ambc_") + char('0' + n) + "_" + (k ? "b" : "a");
      if (has(base)) decoAmbCol[n][k] = hexColor(get(base));
    }
  if (has("lava_oil")) decoAmbCol[8][0] = hexColor(get("lava_oil"));
  if (has("lava_wax")) decoAmbCol[8][1] = hexColor(get("lava_wax"));
  for (int id = 1; id <= DECO_EV_COUNT; id++) {  // DECO_EV_n = nom|AAAAMMJJ|annuel[|actif]
    const std::string v = get("ev_" + std::to_string(id));
    const size_t a = v.find('|');
    const size_t b = (a == std::string::npos) ? std::string::npos : v.find('|', a + 1);
    if (a == std::string::npos || b == std::string::npos || a == 0) continue;
    decoEvName[id - 1] = v.substr(0, a).c_str();
    decoEvDate[id - 1] = (uint32_t)std::strtoul(v.substr(a + 1, b - a - 1).c_str(), nullptr, 10);
    decoEvYearly[id - 1] = (std::atoi(v.substr(b + 1).c_str()) != 0) ? 1 : 0;
    const size_t c4 = v.find('|', b + 1);
    decoEvOn[id - 1] = (c4 != std::string::npos && std::atoi(v.substr(c4 + 1).c_str()) == 0) ? 0 : 1;
  }
  decoQuoteTheme = get("qtheme").c_str();
  logf("DECO", "lieu=%s (%.4f, %.4f), ambiance=%d, langue=%s", decoPlace.c_str(), decoLat, decoLon, decoAmbStyle, cfg.uiLanguage.c_str());
}

void Widgets::setDuration(int id, int sec) {
  if (id >= 0 && id < 11 && sec >= 1 && sec <= 120) decoDur[id] = (uint8_t)sec;
}
void Widgets::setAmbStyle(int style) { decoAmbStyle = (uint8_t)((style >= 0 && style <= 8) ? style : 0); }

bool Widgets::run(int id, bool preview) { return decoRunWidget(id, preview); }
