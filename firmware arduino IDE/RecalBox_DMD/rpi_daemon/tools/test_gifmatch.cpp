// test_gifmatch.cpp -- memes cas que tools/test_gifmatch.py (regle de correspondance titre <-> GIF, voir src/media/gifmatch.h).
// Build : g++ -std=c++17 -I src/media -o /tmp/test_gifmatch tools/test_gifmatch.cpp && /tmp/test_gifmatch
#include <cstdio>
#include <string>
#include <vector>

#include "gifmatch.h"

struct NormCase { const char *in, *want; };
struct MatchCase { const char *title; std::vector<const char *> gifs; int rank; std::vector<const char *> want; };

static int bestMatches(const std::string &title, const std::vector<const char *> &gifs, std::vector<std::string> &found) {
  const std::string t = ggNorm(title);
  found.clear();
  if (t.size() < 3) return 0;
  int best = 0;
  for (const char *p : gifs) {
    const std::string g = ggGifKey(p);
    if (g.empty()) continue;
    const int r = ggRank(t, g);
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
  };
  int bad = 0;
  for (const NormCase &c : norms) {
    const std::string got = ggNorm(c.in);
    if (got != c.want) { bad++; std::printf("NORM ECHEC '%s': '%s' != '%s'\n", c.in, got.c_str(), c.want); }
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
