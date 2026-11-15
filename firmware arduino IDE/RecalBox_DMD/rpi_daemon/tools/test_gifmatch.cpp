// test_gifmatch.cpp -- memes cas que tools/test_gifmatch.py (regle de correspondance titre <-> GIF, voir src/media/gifmatch.h).
// Build : g++ -std=c++17 -I src/media -o /tmp/test_gifmatch tools/test_gifmatch.cpp && /tmp/test_gifmatch
#include <cstdio>
#include <string>
#include <vector>

#include "gifmatch.h"

struct NormCase { const char *in, *want; };
struct WordsCase { const char *in; std::vector<const char *> want; };
struct MatchCase { const char *title; std::vector<const char *> gifs; int rank; std::vector<const char *> want; };

static int bestMatches(const std::string &title, const std::vector<const char *> &gifs, std::vector<std::string> &found) {
  const std::string t = ggNorm(title);
  found.clear();
  if (t.size() < 3) return 0;
  int best = 0;
  for (const char *p : gifs) {
    std::string g;
    std::vector<uint8_t> wb;
    if (!ggGifInfo(p, g, wb)) continue;
    const int r = ggRank(t, g, wb);
    if (r == 0 || r < best) continue;
    if (r > best) { best = r; found.clear(); }
    found.push_back(p);
  }
  return best;
}

int main() {
  const NormCase norms[] = {
      {"Street Fighter II: The World Warrior (World 910522)", "streetfighteriitheworldwarrior"},
      {"Pok\xC3\xA9mon Rouge [!]", "pokemonrouge"},
      {"Q*bert", "qbert"},
      {"\xC5\x92uvre \xC3\x86r\xC3\xB8 \xC3\x9F", "oeuvreaeross"},
      {"(USA) Sonic 2", "sonic2"},
      {"\xE6\x97\xA5\xE6\x9C\xAC\xE8\xAA\x9E", ""},
  };
  const WordsCase words[] = {
      {"ARCADE_AlienStorm01", {"arcade", "alien", "storm", "01"}},
      {"NEOGEOMetal", {"neogeo", "metal"}},
      {"SIGN_eLLuiGi07_ARCADE_Tetris", {"sign", "e", "l", "lui", "gi", "07", "arcade", "tetris"}},
      {"MD_Sonic2", {"md", "sonic", "2"}},
      {"Pok\xC3\xA9mon Rouge (USA)", {"pokemon", "rouge"}},
      {"R-Type II", {"r", "type", "ii"}},
  };
  const MatchCase matches[] = {
      {"Alien Soldier", {"/gifs/Consoles/MD_AlienSoldier05.gif", "/gifs/Consoles/MD_Sonic01.gif"}, 1, {"/gifs/Consoles/MD_AlienSoldier05.gif"}},
      {"Street Fighter II: The World Warrior", {"/gifs/a/Street Fighter II.gif", "/gifs/a/Street Fighter II Turbo.gif"}, 2, {"/gifs/a/Street Fighter II.gif"}},
      {"R-Type", {"/gifs/a/R-Type.gif", "/gifs/a/R-Type II.gif"}, 3, {"/gifs/a/R-Type.gif"}},
      {"R-Type", {"/gifs/a/R-Type II.gif"}, 1, {"/gifs/a/R-Type II.gif"}},
      {"Pang", {"/gifs/a/Super Pang.gif", "/gifs/a/Pang.gif"}, 3, {"/gifs/a/Pang.gif"}},
      {"Pokemon Rouge", {"/gifs/a/Pok\xC3\xA9mon Rouge.gif"}, 3, {"/gifs/a/Pok\xC3\xA9mon Rouge.gif"}},
      {"Pac", {"/gifs/a/Pac-Man.gif"}, 0, {}},
      {"1942", {"/gifs/a/1942.gif", "/gifs/a/1942 Joint Strike.gif"}, 3, {"/gifs/a/1942.gif"}},
      {"ab", {"/gifs/a/ab.gif"}, 0, {}},
      {"Sonic The Hedgehog", {"/gifs/a/x.txt", "/gifs/a/Sonic.gif"}, 2, {"/gifs/a/Sonic.gif"}},
      // v422 : rang 1 = MOTS ENTIERS seulement
      {"Aliens", {"/gifs/a/ARCADE_AlienStorm01.gif", "/gifs/a/MD_AlienSoldier01.gif"}, 0, {}},
      {"Tron", {"/gifs/a/ARCADE_Robotron.gif"}, 0, {}},
      {"Darius", {"/gifs/a/ARCADE_Gdarius.gif"}, 0, {}},
      {"Bomber", {"/gifs/a/ARCADE_Bomberman.gif"}, 0, {}},
      {"Ship", {"/gifs/a/PINBALL_Starship.gif"}, 0, {}},
      {"Splat!", {"/gifs/a/PCE_SplatterHouse01.gif"}, 0, {}},
      {"Mortal Kombat", {"/gifs/a/ARCADE_MortalKombat05SubZero.gif"}, 1, {"/gifs/a/ARCADE_MortalKombat05SubZero.gif"}},
      {"Cyber-Lip", {"/gifs/a/ARCADE_NEOGEO_Cyberlip01.gif", "/gifs/a/ARCADE_NEOGEO_Cyberlip02.gif"}, 1, {"/gifs/a/ARCADE_NEOGEO_Cyberlip01.gif", "/gifs/a/ARCADE_NEOGEO_Cyberlip02.gif"}},
      {"Tetris", {"/gifs/a/SIGN_eLLuiGi07_ARCADE_Tetris.gif"}, 1, {"/gifs/a/SIGN_eLLuiGi07_ARCADE_Tetris.gif"}},
      {"Sonic 2", {"/gifs/a/MD_Sonic2.gif", "/gifs/a/MD_Sonic205.gif"}, 1, {"/gifs/a/MD_Sonic2.gif"}},
      {"Metal Slug", {"/gifs/a/ARCADE_NEOGEO_MetalSlugDie01.gif", "/gifs/a/ARCADE_NEOGEO_Metalslug3marspeople02.gif"}, 1,
       {"/gifs/a/ARCADE_NEOGEO_MetalSlugDie01.gif", "/gifs/a/ARCADE_NEOGEO_Metalslug3marspeople02.gif"}},
      {"Neo Turf Masters", {"/gifs/a/ARCADE_NEOGEO_NeoTurfMasters_ga12.gif"}, 1, {"/gifs/a/ARCADE_NEOGEO_NeoTurfMasters_ga12.gif"}},
      {"Alien", {"/gifs/a/NEOGEOAlien.gif", "/gifs/a/ARCADE_NEOGEOMetal.gif"}, 1, {"/gifs/a/NEOGEOAlien.gif"}},
  };
  int bad = 0;
  for (const NormCase &c : norms) {
    const std::string got = ggNorm(c.in);
    if (got != c.want) { bad++; std::printf("NORM ECHEC '%s': '%s' != '%s'\n", c.in, got.c_str(), c.want); }
  }
  for (const WordsCase &c : words) {
    std::vector<uint8_t> wb;
    const std::string nb = ggNormW(c.in, &wb);
    std::vector<size_t> cuts;
    for (size_t i = 0; i < wb.size(); i++) if (wb[i]) cuts.push_back(i);
    cuts.push_back(nb.size());
    bool same = (cuts.size() - 1) == c.want.size();
    std::string got;
    for (size_t k = 0; k + 1 < cuts.size(); k++) {
      const std::string w = nb.substr(cuts[k], cuts[k + 1] - cuts[k]);
      got += (k ? "," : "") + w;
      if (same && k < c.want.size() && w != c.want[k]) same = false;
    }
    if (!same) { bad++; std::printf("WORDS ECHEC '%s': %s\n", c.in, got.c_str()); }
  }
  for (const MatchCase &c : matches) {
    std::vector<std::string> found;
    const int r = bestMatches(c.title, c.gifs, found);
    bool same = r == c.rank && found.size() == c.want.size();
    for (size_t i = 0; same && i < found.size(); i++) same = found[i] == c.want[i];
    if (!same) { bad++; std::printf("MATCH ECHEC '%s': rang %d (%zu) != rang %d (%zu)\n", c.title, r, found.size(), c.rank, c.want.size()); }
  }
  std::printf(bad ? "%d echec(s)\n" : "OK\n", bad);
  return bad ? 1 : 0;
}
