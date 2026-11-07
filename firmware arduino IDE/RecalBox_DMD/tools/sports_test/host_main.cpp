#include <unistd.h>
#include <chrono>
uint64_t nowMs() { using namespace std::chrono; return duration_cast<milliseconds>(steady_clock::now().time_since_epoch()).count(); }
#include "Arduino.h"
void delay(unsigned long ms) { usleep(ms * 1000); }
String sportsLeagues, sportsTeams, uiLanguage = "fr"; bool sportsNext = true;
static bool decoStop(bool) { return false; }
static long decoJdn(int y, int m, int d) { y -= (m <= 2); const long era = (y >= 0 ? y : y - 399) / 400; const unsigned yoe = (unsigned)(y - era * 400); const unsigned doy = (153 * (m + (m > 2 ? -3 : 9)) + 2) / 5 + d - 1; const unsigned doe = yoe * 365 + yoe / 4 - yoe / 100 + doy; return era * 146097L + (long)doe - 719468L; }
#include "core.inc"
int main(int argc, char **argv) {
  sportsLeagues = argc > 1 ? argv[1] : "soccer/fifa.world"; sportsTeams = argc > 2 ? argv[2] : ""; sportsNext = argc > 3 ? atoi(argv[3]) : 1;
  const bool ok = decoSportsFetch(false);
  printf("RESULT ok=%d n=%d live=%d\n", ok, s_spN, s_spAnyLive);
  for (int i = 0; i < s_spN; i++) { const SportsM &m = s_spM[i]; time_t t = m.t; struct tm u; gmtime_r(&t, &u); printf("  %-5s %3u - %-3u %-5s  st=%d det='%s' utc=%04d-%02d-%02d %02d:%02d key=%d\n", m.h, m.hs, m.sa, m.a, m.st, m.det, u.tm_year + 1900, u.tm_mon + 1, u.tm_mday, u.tm_hour, u.tm_min, s_spKey[i]); }
  return 0;
}