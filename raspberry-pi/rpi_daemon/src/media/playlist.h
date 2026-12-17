// playlist.h -- playlist de GIF : /playlists/<nom> (lignes commencant par '/'), lecture sequentielle ou aleatoire.
// Le firmware derive des fichiers .cache/.idx/.sig pour economiser la RAM ; ici la liste est simplement gardee en
// memoire (rechargee si le fichier change).
// Lecture aleatoire SANS REPETITION (comme le firmware ESP32) : chaque GIF passe une fois avant qu'un GIF revienne.
// L'ordre du cycle est une permutation calculee a partir d'une graine ; graine et position sont gardees dans un petit
// fichier (statePath) pour reprendre le cycle apres un redemarrage. Contenu de playlist different = nouveau cycle.
#pragma once
#include <cstdint>
#include <random>
#include <string>
#include <utility>
#include <vector>

#include "sdfs.h"

class Playlist {
 public:
  // name vide = aucune playlist. random : tirage aleatoire plutot que sequentiel.
  void configure(const std::string &name, bool random);
  int count(const SdFs &fs);
  std::string next(const SdFs &fs);  // "" si vide
  std::string name() const { return name_; }
  // Fichier d'etat du cycle aleatoire (defaut : /var/lib/recalboxdmd/shuffle.state).
  void setStatePath(std::string path) { statePath_ = std::move(path); }

 private:
  void reloadIfChanged(const SdFs &fs);
  void loadCycle();
  void saveCycle() const;
  void newCycle(int avoidIdx);
  std::string name_;
  bool random_ = true;
  std::vector<std::string> lines_;
  int64_t mtime_ = -1;
  size_t seq_ = 0;
  uint32_t sig_ = 0;    // empreinte des lignes
  bool cycleLoaded_ = false;
  uint32_t seed_ = 0;
  uint32_t pos_ = 0;
  std::string statePath_ = "/var/lib/recalboxdmd/shuffle.state";
  std::mt19937 rng_{std::random_device{}()};
};
