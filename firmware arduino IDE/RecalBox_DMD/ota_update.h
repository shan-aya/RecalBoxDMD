// ============================================
// ota_update.h -- Mise a jour OTA du firmware DEPUIS GITHUB (branche dev/ota-github)
// ============================================
// Version actuelle : v1 (2026-10-04)
//
// v1 - 2026-10-04 - safe-modify - Creation. Le DMD telecharge LUI-MEME le firmware publie (manifest.json + RecalBoxDMD_v2.0_app.bin) en HTTPS et l'ecrit dans l'emplacement OTA inactif
//   (schema de partitions min_spiffs : 2 x 1,875 Mo). Declenchement : POST /ota/start (page web, boite a outils) -> config.ini force_ota_boot=1|2 -> redemarrage dans un
//   MODE MISE A JOUR dedie (setup() : ni caches, ni theme, ni playlist, ni serveur web : seulement WiFi + NTP + TLS, donc assez de tas pour mbedtls ~45 Ko).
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

void otaReleaseDisplay();   // defini avec showMessage()
void showMessage(const String &line1, const String &line2, uint16_t color);   // defini plus loin (valeur par defaut de color la-bas)

// URL du depot CODEES EN DUR (aucune surcharge a l'execution). Pour un essai : compiler avec -DOTA_MANIFEST_URL=\"...\" -DOTA_APP_URL=\"...\" (compiler.cpp.extra_flags).
#ifndef OTA_TEST
#define OTA_TEST 0
#endif
#ifndef OTA_MANIFEST_URL
#if OTA_TEST == 4
#define OTA_MANIFEST_URL "https://github.com/"
#else
#define OTA_MANIFEST_URL "https://shan-aya.github.io/RecalBoxDMD/install/manifest.json"
#endif
#endif
#ifndef OTA_APP_URL
#define OTA_APP_URL      "https://raw.githubusercontent.com/shan-aya/RecalBoxDMD/main/binaries/RecalBoxDMD_v2.0_app.bin"
#endif
#if OTA_TEST == 9
// diagnostic bascule/validation/retour arriere : manifeste + image servis par le PC en HTTP local (RIEN n'est publie), JAMAIS en production
#undef OTA_MANIFEST_URL
#undef OTA_APP_URL
#define OTA_MANIFEST_URL "http://192.168.0.2:8765/manifest.json"
#define OTA_APP_URL      "http://192.168.0.2:8765/app.bin"
#define OTA_HC plain
#else
#define OTA_HC client
#endif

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
#if OTA_TEST == 6
static const uint8_t OTA_DER0[] PROGMEM = {48,130,5,70,48,130,4,46,160,3,2,1,2,2,18,5,158,124,66,15,137,67,245,36,171,55,8,7,200,54,187,87,254,48,13,6,9,42,134,72,134,247,13,1,1,11,5,0,48,51,49,11,48,9,6,3,85,4,6,19,2,85,83,49,22,48,20,6,3,85,4,10,19,13,76,101,116,39,115,32,69,110,99,114,121,112,116,49,12,48,10,6,3,85,4,3,19,3,89,82,49,48,30,23,13,50,54,48,56,48,50,50,51,51,56,48,50,90,23,13,50,54,49,48,51,49,50,51,51,56,48,49,90,48,22,49,20,48,18,6,3,85,4,3,12,11,42,46,103,105,116,104,117,98,46,105,111,48,130,1,34,48,13,6,9,42,134,72,134,247,13,1,1,1,5,0,3,130,1,15,0,48,130,1,10,2,130,1,1,0,195,77,194,56,141,90,187,5,164,197,122,28,83,35,44,61,255,68,208,197,180,6,107,170,231,51,63,70,12,247,47,97,220,248,174,74,174,244,223,81,118,15,221,29,207,210,116,177,124,241,226,88,249,67,163,223,176,85,122,248,223,48,174,1,151,210,245,34,201,71,131,122,43,9,249,11,78,51,54,151,209,74,23,149,30,66,216,96,184,73,209,250,129,11,146,254,250,253,62,210,176,170,90,115,193,113,171,36,178,142,74,114,92,165,166,108,45,220,231,16,247,33,107,123,124,57,171,128,253,65,179,130,130,3,97,115,141,231,51,219,152,208,8,85,77,85,110,19,154,121,135,1,235,42,129,175,243,63,168,166,202,88,85,164,0,225,235,198,39,70,7,247,190,87,9,222,189,251,66,252,160,161,92,160,97,80,110,6,163,53,18,228,67,202,94,244,242,162,139,124,108,248,71,74,191,82,133,15,218,228,174,21,96,20,22,124,209,130,172,212,100,247,36,158,36,111,16,186,58,47,155,43,214,85,73,252,3,111,75,139,34,119,222,155,156,236,51,137,244,36,210,68,170,223,48,101,2,3,1,0,1,163,130,2,111,48,130,2,107,48,14,6,3,85,29,15,1,1,255,4,4,3,2,5,160,48,19,6,3,85,29,37,4,12,48,10,6,8,43,6,1,5,5,7,3,1,48,12,6,3,85,29,19,1,1,255,4,2,48,0,48,29,6,3,85,29,14,4,22,4,20,118,66,12,196,141,160,112,167,49,216,159,114,92,174,66,68,59,165,91,46,48,31,6,3,85,29,35,4,24,48,22,128,20,31,47,53,190,70,20,130,205,64,177,174,121,44,85,120,250,247,212,104,251,48,51,6,8,43,6,1,5,5,7,1,1,4,39,48,37,48,35,6,8,43,6,1,5,5,7,48,2,134,23,104,116,116,112,58,47,47,121,114,49,46,105,46,108,101,110,99,114,46,111,114,103,47,48,107,6,3,85,29,17,4,100,48,98,130,12,42,46,103,105,116,104,117,98,46,99,111,109,130,11,42,46,103,105,116,104,117,98,46,105,111,130,23,42,46,103,105,116,104,117,98,117,115,101,114,99,111,110,116,101,110,116,46,99,111,109,130,10,103,105,116,104,117,98,46,99,111,109,130,9,103,105,116,104,117,98,46,105,111,130,21,103,105,116,104,117,98,117,115,101,114,99,111,110,116,101,110,116,46,99,111,109,48,19,6,3,85,29,32,4,12,48,10,48,8,6,6,103,129,12,1,2,1,48,47,6,3,85,29,31,4,40,48,38,48,36,160,34,160,32,134,30,104,116,116,112,58,47,47,121,114,49,46,99,46,108,101,110,99,114,46,111,114,103,47,49,50,55,46,99,114,108,48,130,1,12,6,10,43,6,1,4,1,214,121,2,4,2,4,129,253,4,129,250,0,248,0,117,0,215,109,125,16,209,167,245,119,194,199,233,95,215,0,191,249,130,201,51,90,101,225,208,179,1,115,23,192,200,197,105,119,0,0,1,159,197,13,4,179,0,0,4,3,0,70,48,68,2,32,27,13,241,34,101,41,151,72,15,243,165,106,203,55,162,4,180,154,233,16,124,55,161,101,89,17,220,213,188,24,195,46,2,32,30,215,191,157,240,51,150,208,55,175,70,82,132,14,240,215,25,84,129,127,193,187,24,55,187,43,152,148,218,172,67,22,0,127,0,168,38,203,227,10,198,53,18,70,83,63,224,101,241,79,25,217,110,25,8,19,196,29,217,109,121,0,179,18,60,85,39,0,0,1,159,197,13,6,134,0,8,0,0,5,0,23,251,254,112,4,3,0,72,48,70,2,33,0,202,42,222,95,87,169,177,42,75,137,217,72,130,48,108,87,113,221,193,116,30,158,161,91,103,54,215,130,159,169,228,153,2,33,0,230,187,194,207,206,56,49,222,27,156,125,55,95,131,153,133,98,228,244,71,9,76,160,172,220,181,190,229,129,134,4,217,48,13,6,9,42,134,72,134,247,13,1,1,11,5,0,3,130,1,1,0,159,37,24,59,1,3,216,45,184,236,96,241,232,0,35,112,81,44,182,89,230,167,166,105,98,26,171,112,139,244,176,76,48,26,11,5,180,165,49,130,56,253,167,160,55,182,254,195,220,65,193,38,107,225,8,153,29,136,69,193,22,207,90,177,210,7,228,154,38,57,251,55,241,120,74,51,33,253,119,228,237,26,85,23,236,241,61,80,51,188,38,105,50,253,153,150,139,26,244,41,172,35,35,149,73,97,167,243,170,12,132,231,53,183,206,191,94,10,162,235,216,227,120,250,152,12,238,180,103,162,57,109,71,51,122,155,54,142,167,84,45,70,118,136,150,201,24,94,176,109,210,152,8,14,87,169,185,153,197,124,194,243,5,126,165,240,225,104,64,132,7,223,138,89,191,112,174,137,110,70,141,106,77,45,233,206,4,120,195,32,51,125,236,79,66,166,94,194,51,129,147,0,8,241,228,114,177,160,119,0,70,168,26,55,153,13,233,126,65,94,53,244,247,193,253,30,148,75,61,62,119,167,250,82,2,232,84,33,175,2,58,81,176,61,36,63,43,130,154,60,137,180,120,182,9,104};
static const uint8_t OTA_DER1[] PROGMEM = {48,130,4,219,48,130,2,195,160,3,2,1,2,2,17,0,162,2,83,241,95,38,145,192,93,193,206,19,185,188,202,78,48,13,6,9,42,134,72,134,247,13,1,1,11,5,0,48,46,49,11,48,9,6,3,85,4,6,19,2,85,83,49,13,48,11,6,3,85,4,10,19,4,73,83,82,71,49,16,48,14,6,3,85,4,3,19,7,82,111,111,116,32,89,82,48,30,23,13,50,53,48,57,48,51,48,48,48,48,48,48,90,23,13,50,56,48,57,48,50,50,51,53,57,53,57,90,48,51,49,11,48,9,6,3,85,4,6,19,2,85,83,49,22,48,20,6,3,85,4,10,19,13,76,101,116,39,115,32,69,110,99,114,121,112,116,49,12,48,10,6,3,85,4,3,19,3,89,82,49,48,130,1,34,48,13,6,9,42,134,72,134,247,13,1,1,1,5,0,3,130,1,15,0,48,130,1,10,2,130,1,1,0,161,88,188,95,108,66,98,3,23,188,156,77,60,170,127,160,93,119,80,200,38,60,0,65,211,181,66,44,208,237,161,121,173,246,91,132,100,210,82,5,93,116,87,36,245,63,62,139,15,198,106,213,221,160,115,141,214,54,93,64,117,26,227,226,193,39,107,54,206,139,61,39,62,153,134,6,157,161,186,46,61,161,155,67,33,142,176,116,167,153,2,46,65,108,213,54,208,33,250,69,32,65,48,180,144,245,197,235,31,199,113,118,254,15,0,158,57,178,193,140,47,175,20,72,77,193,178,48,182,107,167,0,55,210,249,10,5,213,33,8,185,181,243,98,76,250,5,101,157,210,208,233,87,168,185,166,181,213,125,230,231,86,1,190,91,233,239,197,227,208,226,10,193,244,99,77,0,131,189,129,84,134,245,135,60,167,152,167,190,95,73,132,68,20,237,177,189,193,194,106,85,246,42,94,6,51,11,161,31,195,245,193,241,29,0,150,162,46,101,78,101,240,99,77,121,39,154,198,122,92,245,157,152,201,187,23,54,146,42,26,95,111,87,36,25,225,50,67,249,223,90,210,116,110,110,51,2,3,1,0,1,163,129,238,48,129,235,48,14,6,3,85,29,15,1,1,255,4,4,3,2,1,134,48,19,6,3,85,29,37,4,12,48,10,6,8,43,6,1,5,5,7,3,1,48,18,6,3,85,29,19,1,1,255,4,8,48,6,1,1,255,2,1,0,48,29,6,3,85,29,14,4,22,4,20,31,47,53,190,70,20,130,205,64,177,174,121,44,85,120,250,247,212,104,251,48,31,6,3,85,29,35,4,24,48,22,128,20,222,231,91,96,208,34,109,64,40,125,63,13,1,254,164,181,82,180,81,148,48,50,6,8,43,6,1,5,5,7,1,1,4,38,48,36,48,34,6,8,43,6,1,5,5,7,48,2,134,22,104,116,116,112,58,47,47,121,114,46,105,46,108,101,110,99,114,46,111,114,103,47,48,19,6,3,85,29,32,4,12,48,10,48,8,6,6,103,129,12,1,2,1,48,39,6,3,85,29,31,4,32,48,30,48,28,160,26,160,24,134,22,104,116,116,112,58,47,47,121,114,46,99,46,108,101,110,99,114,46,111,114,103,47,48,13,6,9,42,134,72,134,247,13,1,1,11,5,0,3,130,2,1,0,211,236,239,50,173,228,30,40,53,117,212,230,154,111,145,137,180,235,247,244,105,95,185,56,110,230,167,48,196,106,109,95,242,34,243,252,219,48,7,55,121,175,107,15,156,1,43,149,177,218,93,210,41,35,134,190,33,158,18,80,45,3,179,58,157,156,112,170,236,116,99,128,130,141,47,117,215,136,72,80,42,17,97,21,226,89,148,51,123,197,23,191,122,186,159,155,74,9,137,214,238,145,186,144,194,51,16,224,23,195,55,120,187,198,186,62,139,210,91,183,206,68,52,42,228,11,156,172,75,180,29,40,66,169,245,33,216,57,10,235,134,164,203,208,206,77,189,61,173,195,254,161,238,173,205,4,32,207,82,198,233,16,184,154,170,235,121,113,177,140,145,64,85,60,200,192,78,134,173,112,228,182,223,105,99,81,175,61,110,146,83,159,35,250,88,144,6,246,19,99,19,102,176,12,66,64,72,19,100,188,38,221,69,242,4,92,247,170,63,196,235,43,130,244,164,107,206,0,138,197,250,198,173,101,207,86,123,140,107,235,157,119,56,76,199,35,197,148,227,137,54,162,133,198,8,212,146,23,102,34,237,16,196,130,107,153,119,114,239,24,89,222,179,116,180,80,150,164,93,114,85,99,185,7,205,29,172,17,39,161,150,150,66,180,64,154,44,138,244,202,193,208,112,220,172,68,183,49,168,243,35,7,17,22,236,203,158,224,63,85,23,28,227,28,153,150,16,11,72,45,201,29,210,197,247,167,32,207,204,196,45,200,107,102,41,105,191,228,67,240,147,158,82,39,216,164,57,37,64,186,53,138,198,9,184,69,55,214,233,230,82,137,74,209,48,9,73,203,166,123,92,173,121,57,93,80,194,54,255,249,71,37,169,69,56,100,24,229,123,25,235,74,145,13,42,1,143,33,11,53,138,234,138,167,2,16,217,114,57,88,85,213,159,168,236,55,12,131,151,232,64,205,6,0,42,29,170,209,87,28,133,245,6,93,57,165,210,200,242,116,185,224,246,5,130,68,6,6,130,25,15,43,1,165,63,65,205,118,221,94,75,77,112,217,91,128,156,176,240,67,202,28,184,191,231,60,132,41,64,203,15,200,144,153,95,6,172,65,244,63,191,194,242,12,30,1,2,103,138,109,63,170};
static const uint8_t OTA_DER2[] PROGMEM = {48,130,5,244,48,130,3,220,160,3,2,1,2,2,17,0,242,75,109,23,249,217,173,124,177,201,254,167,135,130,105,159,48,13,6,9,42,134,72,134,247,13,1,1,11,5,0,48,79,49,11,48,9,6,3,85,4,6,19,2,85,83,49,41,48,39,6,3,85,4,10,19,32,73,110,116,101,114,110,101,116,32,83,101,99,117,114,105,116,121,32,82,101,115,101,97,114,99,104,32,71,114,111,117,112,49,21,48,19,6,3,85,4,3,19,12,73,83,82,71,32,82,111,111,116,32,88,49,48,30,23,13,50,54,48,53,49,51,48,48,48,48,48,48,90,23,13,51,50,48,57,48,50,50,51,53,57,53,57,90,48,46,49,11,48,9,6,3,85,4,6,19,2,85,83,49,13,48,11,6,3,85,4,10,19,4,73,83,82,71,49,16,48,14,6,3,85,4,3,19,7,82,111,111,116,32,89,82,48,130,2,34,48,13,6,9,42,134,72,134,247,13,1,1,1,5,0,3,130,2,15,0,48,130,2,10,2,130,2,1,0,219,198,38,115,123,240,36,201,117,98,247,249,225,159,176,179,121,78,179,65,38,207,149,31,216,81,94,164,91,195,27,189,176,99,98,7,64,67,213,247,14,197,180,148,64,34,72,51,92,68,215,112,219,251,144,176,215,13,44,208,64,88,178,251,136,63,254,163,160,93,48,241,203,136,153,184,17,212,225,160,97,180,144,224,234,115,35,224,198,241,33,174,78,87,4,243,189,206,9,47,164,135,123,43,150,142,175,151,141,204,228,226,96,224,7,168,214,199,199,167,169,19,36,58,8,136,80,77,36,6,62,56,167,215,252,85,47,96,171,161,141,63,167,163,143,101,154,169,174,165,32,72,228,249,1,66,42,171,16,107,86,83,155,177,83,247,16,88,113,174,242,52,163,20,28,231,102,171,219,52,242,204,92,194,197,196,38,247,89,55,235,36,21,215,142,171,214,27,235,248,110,60,241,142,55,128,180,233,84,238,166,171,68,59,205,59,32,46,65,130,229,159,221,56,51,231,218,43,31,33,156,176,169,39,94,89,169,161,32,112,217,88,251,211,12,89,192,185,202,242,246,3,104,247,151,223,182,110,232,32,101,127,157,56,79,117,205,137,136,117,172,19,189,38,110,86,249,91,70,176,37,47,18,1,234,156,12,6,57,222,92,40,216,67,207,183,4,32,163,178,198,210,54,150,84,222,20,220,4,55,97,124,9,68,14,86,43,234,145,26,182,115,29,152,52,249,6,169,202,11,221,155,119,65,33,51,87,219,44,120,168,45,199,11,10,232,158,189,63,25,144,248,89,174,174,204,138,46,224,53,112,28,80,64,17,243,233,115,97,169,126,247,52,224,236,46,67,0,188,149,57,225,191,10,167,209,0,201,245,41,33,194,71,67,82,3,163,252,182,127,230,25,25,103,9,203,121,174,213,66,46,117,114,73,90,84,232,125,106,26,13,195,129,51,174,178,71,252,121,168,83,50,38,27,35,151,179,60,153,142,229,234,237,106,91,36,67,91,173,167,190,62,120,60,189,216,242,56,126,209,202,77,186,189,33,104,71,225,134,74,135,117,167,36,66,45,250,132,47,149,134,91,99,203,105,18,186,10,172,80,122,60,81,179,172,146,3,71,43,108,224,122,175,184,126,118,68,88,246,206,255,193,2,3,1,0,1,163,129,235,48,129,232,48,14,6,3,85,29,15,1,1,255,4,4,3,2,1,6,48,19,6,3,85,29,37,4,12,48,10,6,8,43,6,1,5,5,7,3,1,48,15,6,3,85,29,19,1,1,255,4,5,48,3,1,1,255,48,29,6,3,85,29,14,4,22,4,20,222,231,91,96,208,34,109,64,40,125,63,13,1,254,164,181,82,180,81,148,48,31,6,3,85,29,35,4,24,48,22,128,20,121,180,89,230,123,182,229,228,1,115,128,8,136,200,26,88,246,233,155,110,48,50,6,8,43,6,1,5,5,7,1,1,4,38,48,36,48,34,6,8,43,6,1,5,5,7,48,2,134,22,104,116,116,112,58,47,47,120,49,46,105,46,108,101,110,99,114,46,111,114,103,47,48,19,6,3,85,29,32,4,12,48,10,48,8,6,6,103,129,12,1,2,1,48,39,6,3,85,29,31,4,32,48,30,48,28,160,26,160,24,134,22,104,116,116,112,58,47,47,120,49,46,99,46,108,101,110,99,114,46,111,114,103,47,48,13,6,9,42,134,72,134,247,13,1,1,11,5,0,3,130,2,1,0,60,178,148,136,247,146,138,126,125,150,232,99,38,14,145,193,37,35,218,45,187,18,221,111,119,114,40,201,9,16,152,1,205,95,176,152,11,212,82,11,236,45,2,245,231,15,57,215,48,7,103,226,208,57,54,167,222,35,246,36,201,11,25,173,228,33,82,40,180,86,194,117,211,216,195,18,93,236,85,198,170,21,7,191,65,117,99,241,85,113,19,145,89,158,254,166,18,2,226,149,30,30,79,179,238,65,139,24,38,193,45,73,146,52,128,115,227,31,173,70,205,178,197,68,18,113,244,104,72,128,135,234,232,181,112,21,37,35,255,97,238,203,36,241,48,15,208,214,27,189,175,85,102,225,1,203,142,127,147,139,143,62,123,10,217,59,50,4,7,202,118,123,248,249,71,38,214,163,174,128,154,33,187,66,175,171,92,101,150,128,193,68,38,250,52,50,121,103,85,251,104,111,245,215,142,96,89,138,121,12,163,141,196,171,55,147,90,118,188,62,47,208,217,36,182,192,212,122,158,54,242,225,6,10,169,63,71,239,38,173,141,232,75,67,231,190,13,233,227,8,238,227,44,37,57,227,139,101,3,207,215,165,229,114,210,191,215,234,36,203,131,66,214,21,111,106,19,54,130,169,161,74,161,196,245,66,209,170,184,120,110,76,17,38,136,118,127,27,229,145,146,73,224,9,44,193,215,150,49,29,148,220,218,250,119,31,146,248,151,147,83,206,46,121,197,118,252,124,254,9,58,51,126,248,89,178,214,21,124,60,55,94,53,7,244,101,254,210,13,25,249,117,79,19,136,138,171,98,49,137,11,211,100,82,25,189,100,171,126,1,47,211,79,63,110,243,68,99,46,28,105,243,75,120,69,34,180,83,124,172,107,205,70,125,71,52,22,204,65,183,43,167,201,222,189,167,169,41,109,145,236,173,138,207,67,32,26,5,99,213,102,87,40,203,51,189,67,50,47,178,215,228,209,72,149,66,148,67,48,188,14,50,47,239,187,171,213,217,199,154,249,192,20,86,7,137,16,76,161,249,171,42,25,156,60,59,138,43,161,214,82,3,200,49,113,242,190,226,246,242,9,83,145,210,222,106,25,46,70,22,0,232,165,49,165,125,55,158,128,244,24,27,233,211,92,30,75,224,220,218,26,96};
#endif
// Essais de diagnostic (JAMAIS en production) : -DOTA_TEST=1 sans verification ; =2 X1 seul ; =3 YR seul. Defaut 0 : X1 + YR.
#ifndef OTA_TEST
#define OTA_TEST 0
#endif
#if OTA_TEST == 2
static const char OTA_ROOT_ONE[] PROGMEM = OTA_PEM_X1;
#elif OTA_TEST == 3
static const char OTA_ROOT_ONE[] PROGMEM = OTA_PEM_YR;
#endif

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

// Message de fin laisse au demarrage suivant (memoire RTC : survit a ESP.restart()) car la dalle est liberee pendant le TLS.
#define OTA_RTC_MAGIC 0x0DA7A244UL
RTC_NOINIT_ATTR static uint32_t g_otaRtcMagic;
RTC_NOINIT_ATTR static uint8_t  g_otaRtcOk;
RTC_NOINIT_ATTR static char     g_otaRtcLine[20];

static void otaFinish(const String &result, bool ok, const String &line2)
{
  g_otaLast = result;
  writeConfigFlag("ota_last", result);
  writeConfigFlag("force_ota_boot", "0");
  Serial.println("[OTA] " + result);
  g_otaRtcOk = ok ? 1 : 0;
  strlcpy(g_otaRtcLine, line2.c_str(), sizeof(g_otaRtcLine));
  g_otaRtcMagic = OTA_RTC_MAGIC;
  showMessage(ok ? "MISE A JOUR" : "MISE A JOUR KO", line2, ok ? 0x07E0 : 0xF800);   // sans effet si la dalle est deja liberee
  delay(1000);
  ESP.restart();
}

// Appelee par setup() juste apres l'initialisation de la dalle : affiche 4 s le resultat de la mise a jour qui vient d'avoir lieu.
void otaShowPendingResult()
{
  if (esp_reset_reason() != ESP_RST_SW || g_otaRtcMagic != OTA_RTC_MAGIC) return;
  g_otaRtcMagic = 0;
  g_otaRtcLine[sizeof(g_otaRtcLine) - 1] = 0;
  showMessage(g_otaRtcOk ? "MISE A JOUR" : "MISE A JOUR KO", String(g_otaRtcLine), g_otaRtcOk ? 0x07E0 : 0xF800);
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

// Diagnostic : journalise toute allocation refusee par le tas (taille, capacites, fonction appelante).
static void otaAllocFailCb(size_t size, uint32_t caps, const char *fn)
{
  Serial.printf("[OTA] ALLOC REFUSEE taille=%u caps=0x%x fn=%s libre=%u max=%u\n", (unsigned)size, (unsigned)caps, fn ? fn : "?", (unsigned)ESP.getFreeHeap(), (unsigned)ESP.getMaxAllocHeap());
  Serial.printf("[OTA]   DRAM 8bit libre=%u plusgrand=%u | INTERNAL libre=%u plusgrand=%u | DMA libre=%u plusgrand=%u | 32bit libre=%u\n",
    (unsigned)heap_caps_get_free_size(MALLOC_CAP_8BIT), (unsigned)heap_caps_get_largest_free_block(MALLOC_CAP_8BIT),
    (unsigned)heap_caps_get_free_size(MALLOC_CAP_INTERNAL), (unsigned)heap_caps_get_largest_free_block(MALLOC_CAP_INTERNAL),
    (unsigned)heap_caps_get_free_size(MALLOC_CAP_DMA), (unsigned)heap_caps_get_largest_free_block(MALLOC_CAP_DMA),
    (unsigned)heap_caps_get_free_size(MALLOC_CAP_32BIT));
}

// Mode MISE A JOUR : ne revient jamais (redemarre toujours). Appelee depuis setup() apres le WiFi et le NTP.
void runOtaUpdate()
{
  heap_caps_register_failed_alloc_callback(otaAllocFailCb);
  Serial.println("[OTA] mode mise a jour -- tas libre=" + String(ESP.getFreeHeap()) + " maxalloc=" + String(ESP.getMaxAllocHeap()));
  Serial.printf("[OTA] DEBUT DRAM 8bit libre=%u plusgrand=%u | INTERNAL libre=%u | DMA libre=%u | 32bit libre=%u\n",
    (unsigned)heap_caps_get_free_size(MALLOC_CAP_8BIT), (unsigned)heap_caps_get_largest_free_block(MALLOC_CAP_8BIT),
    (unsigned)heap_caps_get_free_size(MALLOC_CAP_INTERNAL), (unsigned)heap_caps_get_free_size(MALLOC_CAP_DMA),
    (unsigned)heap_caps_get_free_size(MALLOC_CAP_32BIT));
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
  Serial.printf("[OTA] APRES LIBERATION PANNEAU DRAM 8bit libre=%u plusgrand=%u\n", (unsigned)heap_caps_get_free_size(MALLOC_CAP_8BIT), (unsigned)heap_caps_get_largest_free_block(MALLOC_CAP_8BIT));
  NetworkClientSecure client;
#if OTA_TEST == 9
  NetworkClient plain;
#endif
#if OTA_TEST == 6
  {
    // diagnostic : analyse par mbedtls des 3 certificats ENVOYES par shan-aya.github.io (feuille, YR1, Root YR croise)
    const uint8_t *ders[3] = { OTA_DER0, OTA_DER1, OTA_DER2 };
    const size_t lens[3] = { sizeof(OTA_DER0), sizeof(OTA_DER1), sizeof(OTA_DER2) };
    const char *nm[3] = { "feuille", "YR1", "RootYR-croise" };
    for (int i = 0; i < 3; i++)
    {
      mbedtls_x509_crt c; mbedtls_x509_crt_init(&c);
      int r = mbedtls_x509_crt_parse_der(&c, ders[i], lens[i]);
      char eb[120]; mbedtls_strerror(r, eb, sizeof(eb));
      Serial.println("[OTA] test chaine " + String(nm[i]) + " (" + String((int)lens[i]) + " o) : ret=" + String(r) + " " + String(eb) + " tas=" + String(ESP.getFreeHeap()));
      mbedtls_x509_crt_free(&c);
    }
    otaFinish("diagnostic:chaine", true, "DIAG OK");
  }
#endif
#if OTA_TEST == 5
  {
    // diagnostic : analyse de chaque certificat racine par mbedtls, un par un
    const char *pems[2] = { OTA_PEM_X1, OTA_PEM_YR };
    for (int i = 0; i < 2; i++)
    {
      mbedtls_x509_crt c; mbedtls_x509_crt_init(&c);
      int r = mbedtls_x509_crt_parse(&c, (const unsigned char *)pems[i], strlen(pems[i]) + 1);
      char eb[120]; mbedtls_strerror(r, eb, sizeof(eb));
      Serial.println("[OTA] test racine " + String(i == 0 ? "X1" : "YR") + " : ret=" + String(r) + " " + String(eb) + " tas=" + String(ESP.getFreeHeap()));
      mbedtls_x509_crt_free(&c);
    }
    otaFinish("diagnostic:racines", true, "DIAG OK");
  }
#endif
#if OTA_TEST == 1 || OTA_TEST == 4
  client.setInsecure();
#elif OTA_TEST == 2 || OTA_TEST == 3
  client.setCACert(OTA_ROOT_ONE);
#else
  client.setCACert(OTA_ROOT_CAS);
#endif
  client.setTimeout(15);
  client.setHandshakeTimeout(20);

  // ---- 1. manifeste
  String manifest;
  {
    HTTPClient http;
    http.setConnectTimeout(15000);
    http.setTimeout(15000);
    http.setFollowRedirects(HTTPC_STRICT_FOLLOW_REDIRECTS);
    if (!http.begin(OTA_HC, OTA_MANIFEST_URL)) otaFinish("echec:manifeste(url)", false, "MANIFESTE");
    int code = http.GET();
    Serial.println("[OTA] manifeste HTTP " + String(code) + " tas=" + String(ESP.getFreeHeap()) + " minlibre=" + String(ESP.getMinFreeHeap()) + " maxalloc=" + String(ESP.getMaxAllocHeap()) + " tls=" + otaTlsErr(client));
    if (code != 200) { http.end(); otaFinish("echec:manifeste(http " + String(code) + " " + otaTlsErr(client) + ")", false, code < 0 ? "RESEAU/TLS" : "MANIFESTE"); }
    manifest = http.getString();
    http.end();
  }
#if OTA_TEST == 7
  // diagnostic de bout en bout SANS publier : telecharge un vrai binaire ESP32 public (RetroPixelLED-Lite docs/firmware.bin, 1 310 864 o) dans l'emplacement inactif, verifie taille+SHA-256, ne bascule PAS le demarrage
  const String verStr = "99.0";
  const String shaWant = "60032fa83f8ed3e60ec0cffa3522864c2d447eb7fe738e1b65cf1ef02bfcbafc";
  const long sizeWant = 1310864;
  #undef OTA_APP_URL
  #define OTA_APP_URL "https://raw.githubusercontent.com/fjgordillo86/RetroPixelLED-Lite/main/docs/firmware.bin"
#else
  const String verStr = otaJsonField(manifest, "version");
  const String shaWant = otaJsonField(manifest, "app_sha256");
  const long sizeWant = otaJsonField(manifest, "app_size").toInt();
#endif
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
  if (!http.begin(OTA_HC, OTA_APP_URL)) otaFinish("echec:firmware(url)", false, "FIRMWARE");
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
#if OTA_TEST == 7
  otaFinish("diagnostic:telechargement-ok(" + String(got) + " o, sha ok, SANS bascule)", true, "TEST OK");
#endif
  er = esp_ota_set_boot_partition(upd);
  if (er != ESP_OK) otaFinish("echec:set_boot(" + String((int)er) + ")", false, "BASCULE KO");
  otaFinish("ok:" + verStr, true, "v" + verStr + " OK");
}

// Demande de mise a jour recue par la page web (/ota/start) : pose le drapeau et redemarre.
void otaRequestFromWeb(bool force)
{
  g_otaLast = "en-cours";
  writeConfigFlag("ota_last", "en-cours");   // la page web interroge /load jusqu'a ce que cette valeur change
  writeConfigFlag("force_ota_boot", force ? "2" : "1");
  showMessage("MISE A JOUR", "Redemarrage", 0xFFE0);
  delay(600);
  ESP.restart();
}
