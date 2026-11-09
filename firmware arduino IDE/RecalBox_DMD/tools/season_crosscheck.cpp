// Harnais du test croise test_season_crosscheck.py : lit des lignes "regleA<TAB>regleB" (format seasons.ini), ecrit la gravite du chevauchement
// (0/1/2) calculee par playlist_seasons.h pour l'annee 2026. Compilation : g++ -std=c++11 -I.. season_crosscheck.cpp -o season_crosscheck
#include <stdio.h>
#include <string.h>
#include "playlist_seasons.h"

int main()
{
  char line[512];
  while (fgets(line, sizeof(line), stdin)) {
    char *tab = strchr(line, '\t');
    if (!tab) { printf("?\n"); continue; }
    *tab = 0;
    SeasonRule a, b;
    const bool okA = psParseLine(line, a), okB = psParseLine(tab + 1, b);
    printf("%d\n", (okA && okB) ? psConflict(a, b, 2026) : 0);
  }
  return 0;
}
