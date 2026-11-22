// ============================================
// ota_update.h -- Mise a jour OTA du firmware DEPUIS GITHUB (branche dev/ota-github)
// ============================================
// Version actuelle : v4 (2026-10-22)
//
// v4 - 2026-10-22 - safe-modify - otaValidateOnDeliberateRestart() (appelee par rbRestart) : un redemarrage VOLONTAIRE >= 20 s apres le boot valide l'image « a verifier » au lieu de la laisser etre annulee ; otaReconcileResult() : ota_last « ok:<version plus recente que celle qui tourne> » = retour arriere -> remplace par un echec explicite.
// v3 - 2026-10-15 - safe-modify - NOM GENERIQUE sans version : OTA_APP_URL = binaries/RecalBoxDMD_app.bin (plus jamais de renommage, la version est lue dans le binaire / le manifeste). RecalBoxDMD_v2.0_app.bin reste publie (MEME CONTENU) pour les DMD en 2.44 a 2.64.
// v2 - 2026-10-15 - safe-modify - Binaire publie renomme RecalBoxDMD_v3.0_app.bin (OTA_APP_URL). L'ancien RecalBoxDMD_v2.0_app.bin reste publie (MEME CONTENU) pour les DMD en firmware 2.44 a 2.64, dont l'adresse est codee en dur.
// v1 - 2026-10-04 - safe-modify - Creation. Le DMD telecharge LUI-MEME le firmware publie (manifest.json + RecalBoxDMD_v2.0_app.bin) en HTTPS et l'ecrit dans l'emplacement OTA inactif
//   (schema de partitions min_spiffs : 2 x 1,875 Mo). Declenchement : POST /ota/start (page web, boite a outils) -> config.ini force_ota_boot=1|2 -> redemarrage dans un
//   MODE MISE A JOUR dedie (setup() : ni caches, ni theme, ni playlist, ni serveur web : seulement WiFi + NTP + TLS). La DALLE EST LIBEREE (otaReleaseDisplay : tampons DMA du HUB75) juste avant la poignee de main TLS : sans cela il ne restait que 50 Ko de DRAM et mbedtls (tampons 16+16 Ko + X509/BIGNUM) echouait en `Memory allocation failed` ; avec, 93 Ko. L'ecran reste donc eteint pendant la mise a jour ; le resultat (memoire RTC) est affiche au redemarrage par otaShowPendingResult().
//   Securite : le DMD n'accepte AUCUNE URL fournie par un client (URL du depot codees en dur ; surcharge possible seulement a la COMPILATION pour les essais) ; certificats racine ISRG X1 + ISRG Root YR embarques (chaine Let's Encrypt de github.io / raw.githubusercontent.com, controlee
//   au 2026-10-04), heure NTP exigee ; taille ET SHA-256 compares au manifeste AVANT de basculer sur la nouvelle image. Toute erreur : l'emplacement actif n'est jamais touche,
//   ota_last=echec:<cause> est ecrit dans config.ini (expose par GET /load) et le DMD redemarre sur l'ancien firmware.
//   Retour arriere : verifyRollbackLater() renvoie true -> la nouvelle image reste « a verifier » jusqu'a otaHealthTick() (60 s de boucle saine) ; un plantage avant = le bootloader
//   revient seul a l'ancienne image (CONFIG_BOOTLOADER_APP_ROLLBACK_ENABLE=y dans le core).
#pragma once
#include <NetworkClientSecure.h>
#include <HTTPClient.h>
#include <esp_ota_ops.h>
#include <esp_system.h>
#include <time.h>
#include "mbedtls/sha256.h"
#include "mbedtls/x509_crt.h"
#include "mbedtls/error.h"
#include "esp_heap_caps.h"
#include "boot_seasons.h"   // v5 -- table des fetes (animations de demarrage saisonnieres) utilisee par otaInstallBootAnim()

void otaReleaseDisplay();   // defini avec showMessage()
void showMessage(const String &line1, const String &line2, uint16_t color);   // defini plus loin (valeur par defaut de color la-bas)

// URL du depot CODEES EN DUR (aucune surcharge a l'execution). Pour un essai : compiler avec -DOTA_MANIFEST_URL=\"...\" -DOTA_APP_URL=\"...\" (compiler.cpp.extra_flags).
#include "fw_channel.h"   // v8 : canal du build (stable = main, alpha = alpha), verrouille a la compilation
// v8b -- CANAL CIBLE de la mise a jour : celui du build par defaut ; « ota_chan=alpha|stable » (config.ini, pose par /ota/start?chan=) pour UN changement de canal
// (consomme au demarrage comme force_ota_boot). Deux jeux d'adresses FIXES ; une valeur inconnue est ignoree. Compiler avec -DOTA_MANIFEST_URL / -DOTA_APP_URL (essais) les remplace.
static bool g_otaChanAlpha = (FW_ALPHA != 0);
static bool g_otaChanSet   = false;      // ota_chan present dans config.ini : a effacer apres lecture
static String otaRepoBase() { return String("https://raw.githubusercontent.com/shan-aya/RecalBoxDMD/") + (g_otaChanAlpha ? FW_BRANCH_ALPHA : FW_BRANCH_STABLE) + "/"; }
#ifdef OTA_MANIFEST_URL
static String otaManifestUrl() { return String(OTA_MANIFEST_URL); }
#else
static String otaManifestUrl() { return String(g_otaChanAlpha ? FW_MANIFEST_ALPHA : FW_MANIFEST_STABLE); }
#endif
#ifdef OTA_APP_URL
static String otaAppUrl() { return String(OTA_APP_URL); }
#else
static String otaAppUrl() { return otaRepoBase() + "binaries/RecalBoxDMD_app.bin"; }
#endif
#define client client

bool   g_bootForOta     = false;      // config.ini force_ota_boot=1|2 (lu tot dans setup(), consomme aussitot)
int    g_otaForce       = 0;          // 2 = reinstalle meme si la version publiee n'est pas plus recente
String g_otaLast        = "";         // resultat de la derniere tentative (config.ini ota_last=), expose par GET /load

// ISRG Root X1 (RSA 4096, jusqu'en 2035) + ISRG Root YR (RSA, jusqu'en 2045) : racines de la chaine Let's Encrypt servie par github.io et raw.githubusercontent.com.
#define OTA_PEM_X1 \
  "-----BEGIN CERTIFICATE-----\n" \
  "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\n" \
  "-----END CERTIFICATE-----\n"
#define OTA_PEM_YR \
  "-----BEGIN CERTIFICATE-----\n" \
  "MIIFKTCCAxGgAwIBAgIRAOxGNJNgz0sP+KmC2Tqpyj0wDQYJKoZIhvcNAQELBQAw\n" \
  "LjELMAkGA1UEBhMCVVMxDTALBgNVBAoTBElTUkcxEDAOBgNVBAMTB1Jvb3QgWVIw\n" \
  "HhcNMjUwOTAzMDAwMDAwWhcNNDUwOTAyMjM1OTU5WjAuMQswCQYDVQQGEwJVUzEN\n" \
  "MAsGA1UEChMESVNSRzEQMA4GA1UEAxMHUm9vdCBZUjCCAiIwDQYJKoZIhvcNAQEB\n" \
  "BQADggIPADCCAgoCggIBANvGJnN78CTJdWL3+eGfsLN5TrNBJs+VH9hRXqRbwxu9\n" \
  "sGNiB0BD1fcOxbSUQCJIM1xE13Db+5Cw1w0s0EBYsvuIP/6joF0w8cuImbgR1OGg\n" \
  "YbSQ4OpzI+DG8SGuTlcE873OCS+kh3srlo6vl43M5OJg4Aeo1sfHp6kTJDoIiFBN\n" \
  "JAY+OKfX/FUvYKuhjT+no49lmqmupSBI5PkBQiqrEGtWU5uxU/cQWHGu8jSjFBzn\n" \
  "ZqvbNPLMXMLFxCb3WTfrJBXXjqvWG+v4bjzxjjeAtOlU7qarRDvNOyAuQYLln904\n" \
  "M+faKx8hnLCpJ15ZqaEgcNlY+9MMWcC5yvL2A2j3l9+2buggZX+dOE91zYmIdawT\n" \
  "vSZuVvlbRrAlLxIB6pwMBjneXCjYQ8+3BCCjssbSNpZU3hTcBDdhfAlEDlYr6pEa\n" \
  "tnMdmDT5BqnKC92bd0EhM1fbLHioLccLCuievT8ZkPhZrq7Mii7gNXAcUEAR8+lz\n" \
  "Yal+9zTg7C5DALyVOeG/CqfRAMn1KSHCR0NSA6P8tn/mGRlnCct5rtVCLnVySVpU\n" \
  "6H1qGg3DgTOuskf8eahTMiYbI5ezPJmO5ertalskQ1utp74+eDy92PI4ftHKTbq9\n" \
  "IWhH4YZKh3WnJEIt+oQvlYZbY8tpEroKrFB6PFGzrJIDRyts4HqvuH52RFj2zv/B\n" \
  "AgMBAAGjQjBAMA4GA1UdDwEB/wQEAwIBBjAPBgNVHRMBAf8EBTADAQH/MB0GA1Ud\n" \
  "DgQWBBTe51tg0CJtQCh9Pw0B/qS1UrRRlDANBgkqhkiG9w0BAQsFAAOCAgEAWHnf\n" \
  "713Bdkq7t5yN2dNIgQakUb94X9WuyhMEHHkgx4oDpSUlnG0w4g94MoqaEUE31ZjR\n" \
  "LU7L5LD1g9ujFHTQu8AD215AHMVQFbm6j8hQxdXHAzDajFNQnOlDJrLjzIx176oy\n" \
  "AjvUtejZx2NNmdb5fd0WGVGsCdoAJ3N8ozo7ajE8t6vfxStZb4BQ9WYJGHUDrv2N\n" \
  "i5tJF6CNiPnlzs3BUfECRbE4JSk+jvy8+VoGiFE8qsH/j78x2fjgQhAQFV7P7Zxy\n" \
  "dBTZ1wEkNpZNW2qnaK1SKBLa+xf6E06YRIq5uaI+HWH8SY1y5VbRgzq40EKg3yxP\n" \
  "06fz+uYAUIFJoLNfhwRCc3Q6pQVuMX3yAjHAes4gk4moGcLQ5p7HAh39yeylZc1J\n" \
  "41sx/jKwLIkPE6Rr1Nf4pxdsxf9SA4yOEiAkDgq04DVxn8hgYFdUtBCuiuVC2heA\n" \
  "EiqVEa+8QZjuw8Gj0EbHXcRd1nInvGqRS1o9Is7YBdQN57X1AYveGBNNqjICSb7c\n" \
  "awuw1EawTDrs13VUlJVEsbQ0/O/1aaV73mCdOQ8azqL2KTv1Ewu1xbquE2S+kdQU\n" \
  "To9TUwat3wUA6cwXh1EfpS/3fJ0aGah5hdpRyoCLDlsSn8tkrjMfFFX0viC+GxHc\n" \
  "sI1ANRYvqSFC2X1VRZfDg+wD6E21BccmifG4yWc=\n" \
  "-----END CERTIFICATE-----\n"
static const char OTA_ROOT_CAS[] PROGMEM = OTA_PEM_X1 OTA_PEM_YR;

// Les images « a verifier » (apres une mise a jour) restent en attente de otaHealthTick() au lieu d'etre validees des l'init d'Arduino.
extern "C" bool verifyRollbackLater() { return true; }

// Validation de la nouvelle image apres 60 s de fonctionnement sain (appelee depuis loop()). Un plantage avant ce delai = retour arriere automatique.
static void otaHealthTick()
{
  static bool done = false;
  if (done || millis() < 60000UL) return;
  done = true;
  const esp_partition_t *run = esp_ota_get_running_partition();
  esp_ota_img_states_t st;
  if (run && esp_ota_get_state_partition(run, &st) == ESP_OK && st == ESP_OTA_IMG_PENDING_VERIFY)
  {
    esp_ota_mark_app_valid_cancel_rollback();
    Serial.println("[OTA] nouvelle image validee apres 60 s de fonctionnement");
  }
}

// v4 -- UN REDEMARRAGE VOLONTAIRE (rbRestart : page web, bouton, commande Recalbox) valide d'abord la nouvelle image : le DMD tourne et repond, ce n'est pas un plantage au demarrage.
// Garde : au moins 20 s de fonctionnement (une boucle de redemarrages volontaires juste apres le boot ne doit pas valider une image douteuse). Les plantages / watchdogs ne passent pas ici : retour arriere inchange.
void otaValidateOnDeliberateRestart()
{
  if (millis() < 20000UL) return;
  const esp_partition_t *run = esp_ota_get_running_partition();
  esp_ota_img_states_t st;
  if (run && esp_ota_get_state_partition(run, &st) == ESP_OK && st == ESP_OTA_IMG_PENDING_VERIFY)
  {
    esp_ota_mark_app_valid_cancel_rollback();
    Serial.println("[OTA] nouvelle image validee avant un redemarrage volontaire");
  }
}

// v4 -- apres un retour arriere (redemarrage / plantage avant la validation, ou reflash USB d'un firmware plus ancien), l'ancienne image redemarre alors que config.ini dit toujours « ok:<nouvelle version> ».
// Appelee juste apres loadConfig() : une version annoncee PLUS RECENTE que celle qui tourne est remplacee par un echec explicite (la page web l'affiche).
void otaReconcileResult()
{
  if (!g_otaLast.startsWith("ok:") || g_otaLast.startsWith("ok:deja")) return;
  int maj = 0, mnr = 0;
  if (sscanf(g_otaLast.c_str() + 3, "%d.%d", &maj, &mnr) != 2) return;
  if (maj * 100 + mnr <= (int)FW_VERSION_NUM) return;
  g_otaLast = "echec:version plus ancienne en service (retour arriere)";
  writeConfigFlag("ota_last", g_otaLast);
  Serial.println("[OTA] " + g_otaLast);
}

// Message de fin laisse au demarrage suivant (memoire RTC : survit a ESP.restart()) car la dalle est liberee pendant le TLS.
#define OTA_RTC_MAGIC 0x0DA7A244UL
RTC_NOINIT_ATTR static uint32_t g_otaRtcMagic;
RTC_NOINIT_ATTR static uint8_t  g_otaRtcOk;
RTC_NOINIT_ATTR static uint8_t  g_otaRtcLang;   // 0 fr / 1 en / 2 es : langue de l'affichage, memorisee avec le message (la SD n'est pas encore lue au boot suivant)

// Langue de l'interface -> 0/1/2 ; titres et libelles courts des messages OTA (ecrits en francais dans le code, traduits ici a l'affichage).
static uint8_t otaLangIdx() { return uiLanguage == "en" ? 1 : uiLanguage == "es" ? 2 : 0; }
static String otaTitle(uint8_t lg, bool ok)
{
  if (lg == 1) return ok ? "UPDATE" : "UPDATE FAILED";
  if (lg == 2) return ok ? "ACTUALIZAR" : "ACTUALIZ. KO";
  return ok ? "MISE A JOUR" : "MISE A JOUR KO";
}
static String otaLine(uint8_t lg, const String &fr)
{
  if (lg == 0) return fr;
  static const char *const T[][3] = {
    {"Connexion...", "Connecting...", "Conectando..."}, {"HEURE KO", "TIME FAIL", "HORA KO"}, {"MEMOIRE", "MEMORY", "MEMORIA"},
    {"ANIM MANIFESTE", "ANIM MANIFEST", "ANIM MANIFIESTO"}, {"MANIFESTE", "MANIFEST", "MANIFIESTO"}, {"RESEAU/TLS", "NETWORK/TLS", "RED/TLS"},
    {"DEJA A JOUR", "UP TO DATE", "AL DIA"}, {"TROP GROS", "TOO BIG", "DEMASIADO GRANDE"}, {"TAILLE", "SIZE", "TAMANO"},
    {"ECRITURE", "WRITE FAIL", "ESCRITURA KO"}, {"DELAI", "TIMEOUT", "TIEMPO AGOTADO"}, {"COUPURE", "LINK LOST", "CONEXION PERDIDA"},
    {"IMAGE KO", "IMAGE FAIL", "IMAGEN KO"}, {"BASCULE KO", "SWITCH FAIL", "CAMBIO KO"}, {"PAGES WEB KO", "WEB PAGES FAIL", "PAGINAS WEB KO"}};
  for (size_t i = 0; i < sizeof(T) / sizeof(T[0]); i++) if (fr == T[i][0]) return T[i][lg];
  return fr;   // WIFI KO, PARTITION, FIRMWARE, SHA-256 KO, ANIMATION OK, ANIM KO, vX OK : identiques dans les 3 langues
}
RTC_NOINIT_ATTR static char     g_otaRtcLine[20];
// v10 -- CAUSE du dernier echec de telechargement du PAQUET DE PAGES WEB, gardee en memoire RTC (survit aux redemarrages logiciels de la serie d'essais, pas a une coupure de courant) : la page de secours
// (/webpack-status, web_config.h) l'affiche au lieu de redemarrer sans rien dire. Avant, un echec n'etait visible que sur la liaison serie.
RTC_NOINIT_ATTR static uint32_t g_wpRtcMagic;
RTC_NOINIT_ATTR static char     g_wpRtcErr[56];
static const uint32_t WP_RTC_MAGIC = 0x57504552UL;
static bool g_wpFailed = false;   // le paquet de pages est la cause de l'echec de CETTE session de telechargement : le prochain demarrage normal affiche « PAGES WEB KO »
String webPackLastErr() { return g_wpRtcMagic == WP_RTC_MAGIC ? String(g_wpRtcErr) : String(""); }

static void otaFinish(const String &result, bool ok, const String &line2)
{
  g_otaLast = result;
  writeConfigFlag("ota_last", result);
  writeConfigFlag("force_ota_boot", "0");
  Serial.println("[OTA] " + result);
  g_otaRtcOk = ok ? 1 : 0;
  g_otaRtcLang = otaLangIdx();
  strlcpy(g_otaRtcLine, otaLine(g_otaRtcLang, line2).c_str(), sizeof(g_otaRtcLine));
  g_otaRtcMagic = OTA_RTC_MAGIC;
  showMessage(otaTitle(g_otaRtcLang, ok), otaLine(g_otaRtcLang, line2), ok ? 0x07E0 : 0xF800);   // sans effet si la dalle est deja liberee
  delay(1000);
  rbRestart("ota_up:142");
}

// Appelee par setup() juste apres l'initialisation de la dalle : affiche 4 s le resultat de la mise a jour qui vient d'avoir lieu.
void otaShowPendingResult()
{
  if (esp_reset_reason() != ESP_RST_SW || g_otaRtcMagic != OTA_RTC_MAGIC) return;
  g_otaRtcMagic = 0;
  g_otaRtcLine[sizeof(g_otaRtcLine) - 1] = 0;
  if (g_otaRtcLang > 2) g_otaRtcLang = 0;   // RTC_NOINIT : valeur d'une version precedente = francais
  showMessage(otaTitle(g_otaRtcLang, g_otaRtcOk), String(g_otaRtcLine), g_otaRtcOk ? 0x07E0 : 0xF800);
  delay(g_otaRtcOk ? 3000 : 5000);
}

// Detail de la derniere erreur TLS (mbedtls) pour le journal et ota_last.
static String otaTlsErr(NetworkClientSecure &c)
{
  char e[96] = {0};
  int ec = c.lastError(e, sizeof(e));
  return ec ? (String(ec) + " " + String(e)) : String("");
}

// Lit un champ « "cle": "valeur" » ou « "cle": nombre » du manifeste (JSON plat, pas de bibliotheque JSON : le tas est trop juste).
static String otaJsonField(const String &json, const char *key)
{
  int k = json.indexOf(String("\"") + key + "\"");
  if (k < 0) return "";
  int c = json.indexOf(':', k);
  if (c < 0) return "";
  int i = c + 1;
  while (i < (int)json.length() && (json[i] == ' ' || json[i] == '\n' || json[i] == '\r' || json[i] == '\t')) i++;
  if (i >= (int)json.length()) return "";
  if (json[i] == '"')
  {
    int e = json.indexOf('"', i + 1);
    return e < 0 ? String("") : json.substring(i + 1, e);
  }
  int e = i;
  while (e < (int)json.length() && json[e] != ',' && json[e] != '}' && json[e] != '\n' && json[e] != ' ') e++;
  return json.substring(i, e);
}

static int otaVersionNum(const String &v)   // "2.44" -> 244
{
  int dot = v.indexOf('.');
  if (dot < 1) return 0;
  return v.substring(0, dot).toInt() * 100 + v.substring(dot + 1).toInt();
}


// v4 -- ANIMATION DE DEMARRAGE telechargee en silence dans le MEME mode (g_otaForce == 3, pose par setup() quand l'animation manque ou est ancienne) : dalle liberee, TLS, fichier ecrit sur la SD
// (/gifs/_boot/boot_anim.raw565pack) puis redemarrage. Manifeste : boot_anim_ver / boot_anim_size / boot_anim_sha256. N'ecrase JAMAIS ota_last (la boite a outils lit « ok:<version> » apres une mise a jour du firmware).
/* v6 : dossier propre aux animations (« binaries/ » est reserve au firmware) ; v7 : ressources (fonds d'image des widgets) dans widget_assets/ ; v8b : branche = canal cible (otaRepoBase()) */
static String otaAnimBase()  { return otaRepoBase() + "boot_anim/"; }
static String otaAssetBase() { return otaRepoBase() + "widget_assets/"; }
extern int g_bootAnimWanted;     // version de l'animation par defaut compilee dans ce firmware (definie dans RecalBox_DMD.ino)
extern int g_bootSeasonWanted;   // idem pour les fichiers saisonniers
extern uint8_t g_bootAnimDlMask; // fichiers a telecharger (voir otaInstallBootAnim)

static void otaFinishAnim(const String &result, bool ok, const String &line2)
{
  Serial.println("[OTA] animation de demarrage : " + result);
  if (ok || g_wpFailed) {   // v5 -- un ECHEC d'animation reste silencieux (journal serie seulement) : une alerte rouge « MISE A JOUR KO » serait disproportionnee pour un logo ; reessai le lendemain (voir setup())
    // v10 -- mais l'echec du PAQUET DE PAGES WEB est annonce (au prochain demarrage normal) : sans lui l'interface web est inutilisable et rien ne disait pourquoi
    g_otaRtcOk = ok ? 1 : 0;
    g_otaRtcLang = otaLangIdx();
    strlcpy(g_otaRtcLine, otaLine(g_otaRtcLang, ok ? line2 : String("PAGES WEB KO")).c_str(), sizeof(g_otaRtcLine));
    g_otaRtcMagic = OTA_RTC_MAGIC;
  }
  delay(500);
  rbRestart("ota_anim");
}

static bool otaHttpBegin(HTTPClient &http, NetworkClientSecure &tls, NetworkClient &plain, const char *url)
{
  // URL du depot codees en dur (https) ; « http:// » n'existe que pour les essais compiles avec OTA_*_URL (serveur local, sans TLS).
  return strncmp(url, "http://", 7) == 0 ? http.begin(plain, url) : http.begin(tls, url);
}

// v5 -- telecharge UN fichier d'animation (manifeste : <keyBase>_ver / _size / _sha256) vers finalPath ; sha256 + taille RELUE sur la SD verifiees avant le renommage. true = ok, sinon err = cause.
// v7 -- `asset` = true : fichier de RESSOURCE (fonds d'image des widgets, /widgets/quotes/bg/) au lieu d'une animation : pas de version (fichier identifie par son nom, jamais re-telecharge s'il existe),
// taille libre (>= 1 octet), repertoire cree au besoin, aucune version notee dans config.ini.
static bool otaFetchBootFileOnce(NetworkClientSecure &client, NetworkClient &plain, const String &manifest, const String &keyBase, const String &url, const String &finalPath, const String &verCfgKey, int minVer, String &err, bool asset)
{
  const String shaWant = otaJsonField(manifest, (keyBase + "_sha256").c_str());
  const long sizeWant = otaJsonField(manifest, (keyBase + "_size").c_str()).toInt();
  const int verWant = asset ? 1 : otaJsonField(manifest, (keyBase + "_ver").c_str()).toInt();
  Serial.println("[OTA] " + keyBase + " : version=" + String(verWant) + " taille=" + String(sizeWant) + " sha=" + shaWant);
  if (asset) { if (shaWant.length() != 64 || sizeWant < 1 || sizeWant > 400000L) { err = "echec:manifeste(" + keyBase + ")"; return false; } }
  else if (shaWant.length() != 64 || sizeWant < 16384 || sizeWant > 4000000L || (sizeWant % 8192) != 0 || verWant <= 0) { err = "echec:manifeste(" + keyBase + ")"; return false; }
  if (verWant < minVer) { err = "echec:manifeste-trop-ancien(" + keyBase + ")"; return false; }

  HTTPClient http;
  http.setConnectTimeout(15000);
  http.setTimeout(20000);
  http.setFollowRedirects(HTTPC_STRICT_FOLLOW_REDIRECTS);
  if (!otaHttpBegin(http, client, plain, url.c_str())) { err = "echec:url(" + keyBase + ")"; return false; }
  int code = http.GET();
  Serial.println("[OTA] " + keyBase + " HTTP " + String(code) + " tls=" + otaTlsErr(client) + " taille=" + String(http.getSize()) + " tas=" + String(ESP.getFreeHeap()) + " maxalloc=" + String(ESP.getMaxAllocHeap()));
  if (code != 200) { http.end(); err = "echec:http(" + String(code) + " " + otaTlsErr(client) + ")"; return false; }
  const int contentLen = http.getSize();
  if (contentLen > 0 && contentLen != sizeWant) { http.end(); err = "echec:taille(" + String(contentLen) + "!=" + String(sizeWant) + ")"; return false; }

  if (asset) { if (finalPath.startsWith("/web/")) SD.mkdir("/web"); else if (finalPath.startsWith("/widgets/liquid/")) { SD.mkdir("/widgets"); SD.mkdir("/widgets/liquid"); } else { SD.mkdir("/widgets"); SD.mkdir("/widgets/quotes"); SD.mkdir("/widgets/quotes/bg"); } }   // v9 : sprites des objets flottants
  else { SD.mkdir("/gifs"); SD.mkdir("/gifs/_boot"); }
  const String tmpPath = finalPath.substring(0, finalPath.lastIndexOf('.')) + ".tmp";
  if (SD.exists(tmpPath.c_str())) SD.remove(tmpPath.c_str());
  File f = SD.open(tmpPath.c_str(), FILE_WRITE);
  if (!f) { http.end(); err = "echec:sd-ouverture"; return false; }
  mbedtls_sha256_context sha;
  mbedtls_sha256_init(&sha);
  mbedtls_sha256_starts(&sha, 0);
  uint8_t *buf = (uint8_t*)malloc(2048);
  if (!buf) { f.close(); SD.remove(tmpPath.c_str()); http.end(); mbedtls_sha256_free(&sha); err = "echec:memoire(buffer)"; return false; }
  NetworkClient *stream = http.getStreamPtr();
  long got = 0;
  unsigned long lastData = millis(), tStart = millis();
  while (got < sizeWant)
  {
    if (millis() - tStart > 300000UL) { free(buf); f.close(); SD.remove(tmpPath.c_str()); http.end(); mbedtls_sha256_free(&sha); err = "echec:delai(5 min)"; return false; }
    size_t av = stream->available();
    if (!av)
    {
      if (!stream->connected() || millis() - lastData > 20000UL) { free(buf); f.close(); SD.remove(tmpPath.c_str()); http.end(); mbedtls_sha256_free(&sha); err = "echec:coupure(" + String(got) + "/" + String(sizeWant) + ")"; return false; }
      delay(2);
      continue;
    }
    size_t want = av > 2048 ? 2048 : av;
    if ((long)want > sizeWant - got) want = sizeWant - got;
    int n = stream->readBytes(buf, want);
    if (n <= 0) { delay(2); continue; }
    lastData = millis();
    mbedtls_sha256_update(&sha, buf, n);
    if (f.write(buf, n) != (size_t)n) { free(buf); f.close(); SD.remove(tmpPath.c_str()); http.end(); mbedtls_sha256_free(&sha); err = "echec:sd-ecriture(" + String(got) + ")"; return false; }
    got += n;
  }
  free(buf);
  http.end();
  f.close();

  uint8_t digest[32];
  mbedtls_sha256_finish(&sha, digest);
  mbedtls_sha256_free(&sha);
  String shaGot;
  for (int i = 0; i < 32; i++) { char h[3]; snprintf(h, sizeof(h), "%02x", digest[i]); shaGot += h; }
  String shaExp = shaWant; shaExp.toLowerCase();
  if (shaGot != shaExp) { SD.remove(tmpPath.c_str()); err = "echec:sha256(" + shaGot.substring(0, 12) + "!=" + shaExp.substring(0, 12) + ")"; return false; }
  File chk = SD.open(tmpPath.c_str(), FILE_READ);   // relecture : la taille sur la SD doit etre exactement celle annoncee (un envoi web a deja ete tronque en repondant OK)
  const long onSd = chk ? (long)chk.size() : -1;
  if (chk) chk.close();
  if (onSd != sizeWant) { SD.remove(tmpPath.c_str()); err = "echec:sd-taille(" + String(onSd) + "!=" + String(sizeWant) + ")"; return false; }
  if (SD.exists(finalPath.c_str())) SD.remove(finalPath.c_str());
  if (!SD.rename(tmpPath.c_str(), finalPath.c_str())) { err = "echec:sd-renommage"; return false; }
  if (!asset) writeConfigFlag(verCfgKey, String(verWant));
  return true;
}

// v419 -- ECRITURES SD PERDUES PAR INTERMITTENCE (mesure sur DMD2 : 15 fichiers sur 75 incomplets dans une boucle d'essai, tailles multiples de 4096, aucune erreur FatFs ; meme defaut a l'envoi web) :
// un fichier qui echoue sur la SD (echec:sd-*) est RECOMMENCE jusqu'a 3 fois dans la meme session (nouvelle requete, pause 500 ms). Les echecs reseau / manifeste / sha256 ne sont pas rejoues ici.
// v432 -- ECHECS RESEAU PASSAGERS REJOUES (demande utilisateur : « l'installation du paquet de pages echoue trop souvent », ESP32 juge le plus fragile) : un echec TRANSITOIRE (liaison coupee en cours de transfert,
// handshake TLS / connexion refusee ou reponse 5xx, sha256 different = octets alteres en route) est RECOMMENCE jusqu'a 3 fois dans la meme session (pause 2 s puis 4 s) au lieu d'abandonner et d'attendre le
// prochain demarrage (2 essais par jour seulement). Jamais rejoues : 404 / 403 (paquet non publie), manifeste invalide, delai de 5 min, memoire. Mesure avant correctif : 15/15 telechargements isoles et 6/6 mises
// a jour completes sur reseau sain, donc ce correctif ne change rien quand tout va bien ; il ne sert qu'aux micro-coupures (Wi-Fi, TLS).
static bool otaTransientErr(const String &e, bool &sdErr)
{
  sdErr = e.startsWith("echec:sd-");
  if (sdErr || e.startsWith("echec:coupure") || e.startsWith("echec:sha256")) return true;
  if (e.startsWith("echec:http(")) { const int code = e.substring(11).toInt(); return code <= 0 || code >= 500; }
  return false;
}
static bool otaFetchBootFile(NetworkClientSecure &client, NetworkClient &plain, const String &manifest, const String &keyBase, const String &url, const String &finalPath, const String &verCfgKey, int minVer, String &err, bool asset = false)
{
  for (int attempt = 1; ; attempt++) {
    err = "";
#ifdef WBG_TEST_FAULT   // compilation d'ESSAI seulement (jamais publiee) : la 1re tentative de chaque fichier echoue comme une coupure, pour verifier le rejeu
    if (attempt == 1) { err = "echec:coupure(0/0 essai)"; }
    else
#endif
    if (otaFetchBootFileOnce(client, plain, manifest, keyBase, url, finalPath, verCfgKey, minVer, err, asset)) {
      if (attempt > 1) Serial.println("[OTA] " + keyBase + " : reussi a l'essai " + String(attempt) + "/3");
      return true;
    }
    bool sdErr = false;
    if (attempt >= 3 || !otaTransientErr(err, sdErr)) return false;
    Serial.println("[OTA] " + keyBase + " : " + err + " -> nouvel essai (" + String(attempt + 1) + "/3)");
    delay(sdErr ? 500 : 2000 * attempt);
  }
}

// v8 -- petit fichier texte (index.json du paquet de pages) en String ; borne 2 Ko.
static bool otaFetchTextOnce(NetworkClientSecure &client, NetworkClient &plain, const String &url, String &out, String &err, int &code)
{
  HTTPClient http;
  http.setConnectTimeout(15000); http.setTimeout(15000);
  http.setFollowRedirects(HTTPC_STRICT_FOLLOW_REDIRECTS);
  if (!otaHttpBegin(http, client, plain, url.c_str())) { err = "echec:url(index)"; code = 0; return false; }
  code = http.GET();
  if (code != 200) { http.end(); err = "echec:http(" + String(code) + ") index"; return false; }
  const int len = http.getSize();
  if (len > 2048) { http.end(); err = "echec:index-trop-grand"; return false; }
  out = http.getString(); http.end();
  return out.length() > 0;
}
// v432 -- meme rejeu que otaFetchBootFile : coupure / handshake (code <= 0) ou 5xx recommences jusqu'a 3 fois (pause 2 s puis 4 s) ; 404 et le reste : echec immediat.
static bool otaFetchText(NetworkClientSecure &client, NetworkClient &plain, const String &url, String &out, String &err)
{
  for (int attempt = 1; ; attempt++) {
    int code = 0;
    err = "";
    if (otaFetchTextOnce(client, plain, url, out, err, code)) return true;
    if (attempt >= 3 || !(code <= 0 || code >= 500)) return false;
    Serial.println("[OTA] index : " + err + " -> nouvel essai (" + String(attempt + 1) + "/3)");
    delay(2000 * attempt);
  }
}

// Mode « animation » (g_otaForce == 3) : telecharge TOUS les fichiers demandes par setup() (g_bootAnimDlMask : bit 0 = animation par defaut, bit 1+i = fete i de kBootSeasons) en une seule
// session (un seul redemarrage, dalle eteinte quelques secondes de plus par fichier), puis redemarre. Un echec n'annule pas les fichiers deja recus.
static void otaInstallBootAnim(NetworkClientSecure &client, NetworkClient &plain, const String &manifest)
{
  String firstErr; int okCount = 0, tried = 0;
  for (int bit = 0; bit <= BOOT_SEASON_COUNT; bit++) {
    if (!(g_bootAnimDlMask & (1u << bit))) continue;
    tried++;
    String err; bool ok;
    if (bit == 0) ok = otaFetchBootFile(client, plain, manifest, "boot_anim", otaAnimBase() + "boot_anim.raw565pack", "/gifs/_boot/boot_anim.raw565pack", "boot_anim_ver", g_bootAnimWanted, err);
    else {
      const String nm = kBootSeasons[bit - 1].name;
      ok = otaFetchBootFile(client, plain, manifest, "boot_" + nm, otaAnimBase() + "boot_" + nm + ".raw565pack", "/gifs/_boot/boot_" + nm + ".raw565pack", "boot_ver_" + nm, g_bootSeasonWanted, err);
    }
    if (ok) okCount++; else { Serial.println("[OTA] animation : " + err); if (!firstErr.length()) firstErr = err; }
  }
  // v7 -- FONDS D'IMAGE DES WIDGETS absents de la SD (g_widgetBgDlMask : bit i = kWidgetBgFiles[i]) : plus embarques dans le firmware (~74 Ko de flash), telecharges ici depuis OTA_ASSET_BASE
  // (manifeste : wbg_<fichier>_size / _sha256). Un fichier deja present n'est jamais touche.
  for (unsigned i = 0; i < WIDGET_BG_COUNT; i++) {
    if (!(g_widgetBgDlMask & (1u << i))) continue;
    tried++;
    String err;
    const String fn = kWidgetBgFiles[i];
    if (otaFetchBootFile(client, plain, manifest, "wbg_" + fn, otaAssetBase() + "bg/" + fn, "/widgets/quotes/bg/" + fn, "", 0, err, true)) okCount++;
    else { Serial.println("[OTA] fond " + fn + " : " + err); if (!firstErr.length()) firstErr = err; }
  }
  // v9 -- SPRITES DES OBJETS FLOTTANTS du widget Liquide absents de la SD (g_liqSprDlMask : bit i = kLiquidSprFiles[i]) : OTA_ASSET_BASE liq/<fichier> (manifeste : wspr_<fichier>_size / _sha256). Jamais d'ecrasement.
  for (unsigned i = 0; i < LIQ_SPR_COUNT; i++) {
    if (!(g_liqSprDlMask & (1u << i))) continue;
    tried++;
    String err;
    const String fn = kLiquidSprFiles[i];
    if (otaFetchBootFile(client, plain, manifest, "wspr_" + fn, otaAssetBase() + "liq/" + fn, "/widgets/liquid/" + fn, "", 0, err, true)) okCount++;
    else { Serial.println("[OTA] sprite " + fn + " : " + err); if (!firstErr.length()) firstErr = err; }
  }
  // v8 -- PAQUET DE PAGES WEB (g_webPackDl) : /web/pack_<hash>.bin, publie dans OTA_ASSET_BASE web/<hash>/ (index.json = taille + sha256). Les anciens paquets de /web sont supprimes une fois le nouveau valide.
  if (g_webPackDl) {
    tried++;
    String err, idx;
    const String base = otaAssetBase() + "web/" + WEB_PACK_HASH + "/";
    const String finalPath = String("/web/pack_") + WEB_PACK_HASH + ".bin";
    bool ok = otaFetchText(client, plain, base + "index.json", idx, err);
    if (ok && otaJsonField(idx, "pack_sha256") != WEB_PACK_SHA256) { ok = false; err = "echec:paquet-different(sha256 publie != firmware)"; }   // v406 : evite une boucle de retelechargement
    if (ok) ok = otaFetchBootFile(client, plain, idx, "pack", base + "pack.bin", finalPath, "", 0, err, true);
    if (ok) {
      File dir = SD.open("/web");
      if (dir) { for (File e = dir.openNextFile(); e; e = dir.openNextFile()) { String n = e.name(); e.close(); if (n.startsWith("pack_") && n.endsWith(".bin") && ("/web/" + n) != finalPath) SD.remove(("/web/" + n).c_str()); } dir.close(); }
      okCount++;
      g_wpRtcMagic = 0;   // v10 : plus d'erreur a signaler
    } else {
      Serial.println("[OTA] paquet de pages : " + err); if (!firstErr.length()) firstErr = err;
      strlcpy(g_wpRtcErr, err.c_str(), sizeof(g_wpRtcErr)); g_wpRtcMagic = WP_RTC_MAGIC; g_wpFailed = true;   // v10 : cause conservee pour la page de secours
    }
  }
  if (!firstErr.length()) { writeConfigFlag("boot_anim_try", "0"); otaFinishAnim("ok:" + String(okCount) + " fichier(s)", true, "ANIMATION OK"); }
  otaFinishAnim(firstErr + " (" + String(okCount) + "/" + String(tried) + ")", false, "ANIM KO");
}

// Mode MISE A JOUR : ne revient jamais (redemarre toujours). Appelee depuis setup() apres le WiFi et le NTP.
void runOtaUpdate()
{
  Serial.println("[OTA] mode mise a jour -- tas libre=" + String(ESP.getFreeHeap()) + " maxalloc=" + String(ESP.getMaxAllocHeap()));
  showMessage("MISE A JOUR", "Connexion...", 0xFFE0);
  if (WiFi.status() != WL_CONNECTED) otaFinish("echec:wifi", false, "WIFI KO");
  // heure valide (les certificats ont une date de validite) : initNTP() a deja essaye ; on laisse quelques secondes de plus
  for (int i = 0; i < 20 && time(nullptr) < 1700000000L; i++) delay(500);
  if (time(nullptr) < 1700000000L) otaFinish("echec:heure", false, "HEURE KO");
  if (ESP.getMaxAllocHeap() < 24000) otaFinish("echec:memoire(" + String(ESP.getMaxAllocHeap()) + ")", false, "MEMOIRE");

  const esp_partition_t *upd = esp_ota_get_next_update_partition(NULL);
  if (!upd) otaFinish("echec:partition(schema sans OTA : reflasher par USB)", false, "PARTITION");

  // la dalle ne sert plus : on libere ses tampons DMA pour laisser la DRAM au TLS (31+ Ko de tampons mbedtls + X509/BIGNUM)
  showMessage("MISE A JOUR", "Telechargement", 0xFFE0);
  delay(400);
  otaReleaseDisplay();
  Serial.printf("[OTA] panneau libere : DRAM 8bit libre=%u plusgrand=%u\n", (unsigned)heap_caps_get_free_size(MALLOC_CAP_8BIT), (unsigned)heap_caps_get_largest_free_block(MALLOC_CAP_8BIT));
  NetworkClientSecure client;
  NetworkClient plainClient;   // v4 -- seulement pour les essais avec une URL http:// compilee (voir otaHttpBegin)
  client.setCACert(OTA_ROOT_CAS);
  client.setTimeout(15);
  client.setHandshakeTimeout(20);

  // ---- 1. manifeste
  String manifest;
  {
    HTTPClient http;
    http.setConnectTimeout(15000);
    http.setTimeout(15000);
    http.setFollowRedirects(HTTPC_STRICT_FOLLOW_REDIRECTS);
    Serial.println(String("[OTA] canal cible=") + (g_otaChanAlpha ? "alpha" : "stable") + ((g_otaChanAlpha != (FW_ALPHA != 0)) ? " (CHANGEMENT DE CANAL)" : "") + " manifeste=" + otaManifestUrl());
    const String mUrl = otaManifestUrl();
    if (!otaHttpBegin(http, client, plainClient, mUrl.c_str())) { if (g_otaForce == 3) otaFinishAnim("echec:manifeste(url)", false, "ANIM MANIFESTE"); otaFinish("echec:manifeste(url)", false, "MANIFESTE"); }
    int code = http.GET();
    Serial.println("[OTA] manifeste HTTP " + String(code) + " tas=" + String(ESP.getFreeHeap()) + " minlibre=" + String(ESP.getMinFreeHeap()) + " maxalloc=" + String(ESP.getMaxAllocHeap()) + " tls=" + otaTlsErr(client));
    for (int mTry = 2; mTry <= 3 && (code <= 0 || code >= 500); mTry++) {   // v432 : coupure / handshake / 5xx : jusqu'a 3 essais (pause 2 s puis 4 s), 404 et le reste : echec immediat
      http.end(); delay(2000 * (mTry - 1));
      Serial.println("[OTA] manifeste : nouvel essai (" + String(mTry) + "/3)");
      if (!otaHttpBegin(http, client, plainClient, mUrl.c_str())) break;
      code = http.GET();
      Serial.println("[OTA] manifeste HTTP " + String(code) + " tls=" + otaTlsErr(client));
    }
    if (code != 200) { http.end(); if (g_otaForce == 3) otaFinishAnim("echec:manifeste(http " + String(code) + " " + otaTlsErr(client) + ")", false, code < 0 ? "RESEAU/TLS" : "ANIM MANIFESTE"); otaFinish("echec:manifeste(http " + String(code) + " " + otaTlsErr(client) + ")", false, code < 0 ? "RESEAU/TLS" : "MANIFESTE"); }
    manifest = http.getString();
    http.end();
  }
  if (g_otaForce == 3) otaInstallBootAnim(client, plainClient, manifest);   // v4 -- ne revient jamais
  const String verStr = otaJsonField(manifest, "version");
  const String shaWant = otaJsonField(manifest, "app_sha256");
  const long sizeWant = otaJsonField(manifest, "app_size").toInt();
  const int vNew = otaVersionNum(verStr), vCur = FW_VERSION_NUM;
  Serial.println("[OTA] publie=" + verStr + " (" + String(vNew) + ") actuel=" + String(vCur) + " taille=" + String(sizeWant) + " sha=" + shaWant);
  if (vNew <= 0) otaFinish("echec:manifeste(version)", false, "MANIFESTE");
  if (vNew <= vCur && g_otaForce < 2) otaFinish("ok:deja-a-jour(" + verStr + ")", true, "DEJA A JOUR");
  if (shaWant.length() != 64 || sizeWant <= 0) otaFinish("echec:manifeste(sha256/taille absents)", false, "MANIFESTE");
  if ((uint32_t)sizeWant > upd->size) otaFinish("echec:trop-gros(" + String(sizeWant) + ">" + String(upd->size) + ")", false, "TROP GROS");

  // ---- 2. firmware
  HTTPClient http;
  http.setConnectTimeout(15000);
  http.setTimeout(20000);
  http.setFollowRedirects(HTTPC_STRICT_FOLLOW_REDIRECTS);
  const String appUrl = otaAppUrl();
  if (!otaHttpBegin(http, client, plainClient, appUrl.c_str())) otaFinish("echec:firmware(url)", false, "FIRMWARE");
  int code = http.GET();
  Serial.println("[OTA] firmware HTTP " + String(code) + " tls=" + otaTlsErr(client) + " taille=" + String(http.getSize()) + " tas=" + String(ESP.getFreeHeap()) + " maxalloc=" + String(ESP.getMaxAllocHeap()));
  if (code != 200) { http.end(); otaFinish("echec:firmware(http " + String(code) + " " + otaTlsErr(client) + ")", false, code < 0 ? "RESEAU/TLS" : "FIRMWARE"); }
  const int contentLen = http.getSize();
  if (contentLen > 0 && contentLen != sizeWant) { http.end(); otaFinish("echec:taille(" + String(contentLen) + "!=" + String(sizeWant) + ")", false, "TAILLE"); }

  esp_ota_handle_t oh = 0;
  esp_err_t er = esp_ota_begin(upd, (size_t)sizeWant, &oh);
  if (er != ESP_OK) { http.end(); otaFinish("echec:ota_begin(" + String((int)er) + ")", false, "ECRITURE"); }

  mbedtls_sha256_context sha;
  mbedtls_sha256_init(&sha);
  mbedtls_sha256_starts(&sha, 0);
  uint8_t *buf = (uint8_t*)malloc(2048);
  if (!buf) { esp_ota_abort(oh); http.end(); otaFinish("echec:memoire(buffer)", false, "MEMOIRE"); }
  NetworkClient *stream = http.getStreamPtr();
  long got = 0;
  int lastPct = -1;
  unsigned long lastData = millis(), tStart = millis();
  while (got < sizeWant)
  {
    if (millis() - tStart > 300000UL) { free(buf); esp_ota_abort(oh); http.end(); otaFinish("echec:delai(5 min)", false, "DELAI"); }
    size_t av = stream->available();
    if (!av)
    {
      if (!stream->connected() || millis() - lastData > 20000UL) { free(buf); esp_ota_abort(oh); http.end(); otaFinish("echec:coupure(" + String(got) + "/" + String(sizeWant) + ")", false, "COUPURE"); }
      delay(2);
      continue;
    }
    size_t want = av > 2048 ? 2048 : av;
    if ((long)want > sizeWant - got) want = sizeWant - got;
    int n = stream->readBytes(buf, want);
    if (n <= 0) { delay(2); continue; }
    lastData = millis();
    mbedtls_sha256_update(&sha, buf, n);
    er = esp_ota_write(oh, buf, n);
    if (er != ESP_OK) { free(buf); esp_ota_abort(oh); http.end(); otaFinish("echec:ota_write(" + String((int)er) + ")", false, "ECRITURE"); }
    got += n;
    int pct = (int)((got * 100L) / sizeWant);
    if (pct >= lastPct + 5) { lastPct = pct; showMessage("MISE A JOUR", String(pct) + " %", 0xFFE0); Serial.println("[OTA] " + String(pct) + " % (" + String(got) + " o) tas=" + String(ESP.getFreeHeap())); }
  }
  free(buf);
  http.end();

  // ---- 3. verification puis bascule
  uint8_t digest[32];
  mbedtls_sha256_finish(&sha, digest);
  mbedtls_sha256_free(&sha);
  String shaGot;
  for (int i = 0; i < 32; i++) { char h[3]; snprintf(h, sizeof(h), "%02x", digest[i]); shaGot += h; }
  String shaExp = shaWant; shaExp.toLowerCase();
  if (shaGot != shaExp) { esp_ota_abort(oh); otaFinish("echec:sha256(" + shaGot.substring(0, 12) + "!=" + shaExp.substring(0, 12) + ")", false, "SHA-256 KO"); }
  er = esp_ota_end(oh);
  if (er != ESP_OK) otaFinish("echec:ota_end(" + String((int)er) + ")", false, "IMAGE KO");
  er = esp_ota_set_boot_partition(upd);
  if (er != ESP_OK) otaFinish("echec:set_boot(" + String((int)er) + ")", false, "BASCULE KO");
  otaFinish("ok:" + verStr, true, "v" + verStr + " OK");
}

// Demande de mise a jour recue par la page web (/ota/start) : pose le drapeau et redemarre.
void otaRequestFromWeb(bool force, const String &chan)
{
  g_otaLast = "en-cours";
  writeConfigFlag("ota_last", "en-cours");   // la page web interroge /load jusqu'a ce que cette valeur change
  // v8b : CHANGEMENT DE CANAL (chan = « alpha » | « stable », tout le reste est ignore) : pose ota_chan, consomme au demarrage ; la mise a jour est alors forcee (version possiblement plus ancienne)
  const bool chg = (chan == "alpha" || chan == "stable");
  if (chg) writeConfigFlag("ota_chan", chan);
  writeConfigFlag("force_ota_boot", (force || chg) ? "2" : "1");
  showMessage("MISE A JOUR", "Redemarrage", 0xFFE0);
  delay(600);
  rbRestart("ota_up:312");
}
