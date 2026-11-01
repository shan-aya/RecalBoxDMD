// Test hote de playlist_seasons.h :  g++ -std=c++11 -I.. test_playlist_seasons.cpp -o test_ps && ./test_ps
#include <stdio.h>
#include "playlist_seasons.h"

static int fails = 0;
#define CHECK(c) do { if (!(c)) { printf("ECHEC l.%d : %s\n", __LINE__, #c); fails++; } } while (0)

static SeasonRule R(const char *line) { SeasonRule r; bool ok = psParseLine(line, r); if (!ok) printf("parse KO : %s\n", line); return r; }

int main()
{
  SeasonRule noel   = R("fete=noel|playlist=Noel.txt|mode=excl");
  SeasonRule nouvel = R("fete=nouvelan|playlist=NA.txt|mode=excl");
  SeasonRule hallo  = R("fete=halloween|playlist=H.txt|mode=excl");
  SeasonRule paques = R("fete=paques|playlist=P.txt|mode=excl");
  SeasonRule libre  = R("fete=|start=0301|end=0331|playlist=Mars.txt|mode=excl");
  SeasonRule hiver  = R("fete=|start=1201|end=0228|playlist=Hiver.txt|mode=mix");   // chevauche le 31/12

  // activite
  CHECK(psRuleActive(noel, 20261215));  CHECK(!psRuleActive(noel, 20261227));
  CHECK(psRuleActive(nouvel, 20261231)); CHECK(psRuleActive(nouvel, 20270102)); CHECK(!psRuleActive(nouvel, 20270104));
  CHECK(psRuleActive(paques, 20270321)); CHECK(!psRuleActive(paques, 20270201));   // Paques 2027 = 28/03 -> fenetre 21/03..29/03
  CHECK(psRuleActive(libre, 20260301)); CHECK(psRuleActive(libre, 20260331)); CHECK(!psRuleActive(libre, 20260401));
  CHECK(psRuleActive(hiver, 20261231)); CHECK(psRuleActive(hiver, 20270115)); CHECK(psRuleActive(hiver, 20270228)); CHECK(!psRuleActive(hiver, 20270301));
  CHECK(!psRuleActive(hallo, 0)); CHECK(!psRuleActive(hallo, 20260230 + 70));   // date invalide

  // chevauchements
  CHECK(psConflict(noel, nouvel, 2026) == 0);                  // 10/12-26/12 et 27/12-03/01 : se touchent sans se recouvrir
  CHECK(psConflict(noel, hiver, 2026) == 1);                   // hiver mixee : avertissement
  CHECK(psConflict(hallo, noel, 2026) == 0);
  CHECK(psConflict(libre, paques, 2026) == 2);                 // Paques tombe en mars certaines annees -> bloquant
  SeasonRule a = R("fete=|start=1220|end=0105|playlist=A.txt|mode=excl");
  CHECK(psConflict(a, nouvel, 2026) == 2);                     // fenetres a cheval sur le 31/12
  CHECK(psConflict(a, noel, 2026) == 2);
  SeasonRule hmix = R("fete=halloween|playlist=H2.txt|mode=mix");
  CHECK(psConflict(hallo, hmix, 2026) == 1);                   // exclusive + mixee : non bloquant
  SeasonRule list[3] = { noel, a, nouvel };
  CHECK(psBlockingPairs(list, 3, 2026) == 2);   // a/noel et a/nouvel ; noel/nouvel se touchent sans se recouvrir
  int other; CHECK(psWorstConflict(list, 3, 0, 2026, other) == 2 && other == 1);

  // choix
  SeasonRule rs[4] = { hiver, noel, libre, hmix };
  PsChoice c = psChoose(rs, 4, 20261215);
  CHECK(c.excl == 1 && c.mixMask == 0);                        // Noel exclusive prend le pas sur l'hiver mixee
  c = psChoose(rs, 4, 20270115);
  CHECK(c.excl == -1 && c.mixMask == 1);                       // seul l'hiver mixee
  c = psChoose(rs, 4, 20260615);
  CHECK(c.excl == -1 && c.mixMask == 0);                       // rien : playlist par defaut
  SeasonRule court = R("fete=|start=1212|end=1214|playlist=C.txt|mode=excl");
  SeasonRule rs2[2] = { noel, court };
  CHECK(psChoose(rs2, 2, 20261213).excl == 1);                 // fenetre la plus courte gagne
  CHECK(psChoose(rs2, 2, 20261220).excl == 0);

  // fichier : aller-retour
  char buf[200]; SeasonRule x = R("fete=noel|start=1205|end=1231|playlist=Fetes de fin.txt|mode=mix");
  CHECK(x.fete == 1 && x.startMD == 1205 && x.endMD == 1231 && x.mix == 1 && !strcmp(x.playlist, "Fetes de fin.txt"));
  CHECK(psFormatLine(x, buf, sizeof(buf)) > 0);
  SeasonRule y; CHECK(psParseLine(buf, y)); CHECK(y.fete == x.fete && y.startMD == x.startMD && y.endMD == x.endMD && y.mix == x.mix && !strcmp(y.playlist, x.playlist));
  SeasonRule z; CHECK(!psParseLine("# commentaire", z)); CHECK(!psParseLine("", z)); CHECK(!psParseLine("fete=noel|mode=excl", z));
  CHECK(psParseLine("fete=noel|playlist=Noel.txt|mode=excl\r\n", z) && !strcmp(z.playlist, "Noel.txt"));
  CHECK(!psRuleValid(R("fete=|start=1332|end=0101|playlist=X.txt")));

  printf(fails ? "%d echec(s)\n" : "OK : tous les tests passent\n", fails);
  return fails ? 1 : 0;
}
