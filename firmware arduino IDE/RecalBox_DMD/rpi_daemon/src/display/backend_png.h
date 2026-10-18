// backend_png.h -- sortie fichier PNG (tests sans materiel, captures de rendu).
#pragma once
#include <string>

#include "display.h"

class PngBackend : public Backend {
 public:
  // zoom : agrandissement entier (1 = pixels exacts, pour la comparaison avec raw565_convert.py decode).
  explicit PngBackend(std::string path, int zoom = 1) : path_(std::move(path)), zoom_(zoom < 1 ? 1 : zoom) {}
  bool begin() override { return true; }
  void present(const uint16_t *fb, uint8_t brightness8) override;
  bool ok() const { return ok_; }

 private:
  std::string path_;
  int zoom_;
  bool ok_ = true;
};
