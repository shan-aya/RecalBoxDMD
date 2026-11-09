// ============================================
// safe-modify -- Historique des modifications
// ============================================
// Version actuelle : v1
//
// v1 -- 2026-11-09 -- Creation (branche dev/liquid-floaters, firmware v418) : chargeur de sprites .spr et echantillonneur du widget Liquide.
//                    Dans un .h (et non dans le .ino) : l'IDE Arduino genere les prototypes de fonctions AVANT les definitions de struct du .ino.
// ============================================
// v418 -- OBJETS FLOTTANTS du widget Liquide : sprites .spr sur la SD (/widgets/liquid/<nom>.spr, voir tools/gen_liquid_sprites.py), charges UNE FOIS au lancement du widget (un seul tampon de 3 a 5 Ko,
// libere a la sortie), jamais dans la boucle d'affichage. Fichier absent / invalide / tas insuffisant => le widget tourne sans objet (comportement d'avant).
// Format : en-tete de 12 octets 'L' 'S' version(1) 0 | sw sh (texels stockes) | lw lh (pixels a l'ecran) | draft% | sub% | yaw (couple de girouette, 0 = defaut 3) | 0, puis sw*sh*4 octets RGBA ; stocke en double resolution, tourne par echantillonnage bilineaire.
#pragma once

// reglages du widget (definis dans RecalBox_DMD.ino ; lus aussi par la route d'essai /liquid-test de web_config.h)
extern int decoLiqObj;     // 1 = avec objet flottant, 0 = sans
extern int decoLiqForce;   // -1 = type de liquide tire au hasard, 0..5 = type force (essais)

struct LqSpr { uint8_t sw = 0, sh = 0, lw = 0, lh = 0, draft = 30, sub = 25, yaw = 3; uint8_t *px = nullptr; };   // yaw : couple de girouette (x 0,001) : faible (3) = canard, ne se retourne que sur un evenement (choc, grosse vague) ; fort (8) = coque, suit les inversions du courant
struct LqSprFree { LqSpr *s; ~LqSprFree() { if (s->px) { free(s->px); s->px = nullptr; } } };

static bool lqLoadSpr(const char *name, LqSpr &s)
{
  char path[48]; snprintf(path, sizeof(path), "/widgets/liquid/%s.spr", name);
  File f = SD.open(path, FILE_READ);
  if (!f) return false;
  uint8_t hd[12];
  bool ok = (f.read(hd, 12) == 12) && hd[0] == 'L' && hd[1] == 'S' && hd[2] == 1 && hd[4] >= 8 && hd[4] <= 80 && hd[5] >= 8 && hd[5] <= 80 && hd[6] >= 4 && hd[7] >= 4;
  const size_t n = ok ? (size_t)hd[4] * hd[5] * 4 : 0;
  if (ok && (size_t)f.size() != 12 + n) ok = false;
  if (ok && ESP.getMaxAllocHeap() < n + 8192) ok = false;   // garde-fou : ne jamais entamer la marge du tas
  uint8_t *px = ok ? (uint8_t *)malloc(n) : nullptr;
  if (px && f.read(px, n) != n) { free(px); px = nullptr; }
  f.close();
  if (!px) return false;
  for (size_t i = 0; i < n; i += 4) { const uint32_t a = px[i + 3]; px[i] = (uint8_t)((px[i] * a + 127) / 255); px[i + 1] = (uint8_t)((px[i + 1] * a + 127) / 255); px[i + 2] = (uint8_t)((px[i + 2] * a + 127) / 255); }   // premultiplie
  s.sw = hd[4]; s.sh = hd[5]; s.lw = hd[6]; s.lh = hd[7]; s.draft = hd[8]; s.sub = hd[9]; s.yaw = hd[10] ? hd[10] : 3; s.px = px;
  return true;
}

// echantillon bilineaire du sprite (couleurs premultipliees, 0..255 ; o = r, g, b, a) au point (fx, fy) en texels ; hors sprite = transparent
static void lqSample(const LqSpr &s, float fx, float fy, float *o)
{
  fx -= 0.5f; fy -= 0.5f;
  const int x0 = (int)floorf(fx), y0 = (int)floorf(fy); const float tx = fx - x0, ty = fy - y0;
  o[0] = o[1] = o[2] = o[3] = 0.0f;
  for (int j = 0; j < 2; j++) for (int i = 0; i < 2; i++) {
    const int x = x0 + i, y = y0 + j;
    if (x < 0 || y < 0 || x >= s.sw || y >= s.sh) continue;
    const float w = (i ? tx : 1.0f - tx) * (j ? ty : 1.0f - ty);
    const uint8_t *p = s.px + ((size_t)y * s.sw + x) * 4;
    o[0] += w * p[0]; o[1] += w * p[1]; o[2] += w * p[2]; o[3] += w * p[3];
  }
}
