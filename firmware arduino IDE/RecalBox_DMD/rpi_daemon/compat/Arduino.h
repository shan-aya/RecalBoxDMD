// compat/Arduino.h -- couche de compatibilite MINIMALE pour compiler tels quels, sur le Pi, des fichiers du firmware
// (clock_themes.h, code des themes d'horloge extrait du .ino). Seuls les identifiants reellement utilises y figurent.
// Le dossier compat/ n'est mis sur le chemin d'inclusion que pour src/ui/clock.cpp.
#pragma once
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <cstring>
#include <random>

#include "log.h"

#define PROGMEM
#define pgm_read_byte(addr) (*(const uint8_t *)(addr))
#define pgm_read_word(addr) (*(const uint16_t *)(addr))
#define memcpy_P memcpy

// millis() : 32 bits non signe comme sur l'ESP32 (le code du firmware compare des differences d'entiers non signes)
inline unsigned long millis() { return (unsigned long)(uint32_t)nowMs(); }

inline std::mt19937 &arduinoRng() {
  static std::mt19937 rng{std::random_device{}()};
  return rng;
}
// random(a, b) d'Arduino : entier long dans [a, b[
inline long random(long a, long b) {
  if (b <= a) return a;
  return a + (long)(arduinoRng()() % (uint32_t)(b - a));
}
inline long random(long b) { return random(0, b); }
