#pragma once
#include <cstdint>
#include <cstddef>
#include <vector>
struct GFXfont {};
class Display { public:
  Display(int w = 128, int h = 32) : w_(w), h_(h), fb_((size_t)w * h, 0) {}
  static uint16_t color565(uint8_t r, uint8_t g, uint8_t b) { return 0; }
  template <class... A> void fillScreen(A...) {} template <class... A> void setTextWrap(A...) {} template <class... A> void setTextSize(A...) {}
  template <class... A> void setTextColor(A...) {} template <class... A> void setCursor(A...) {} size_t print(const char *) { return 0; }
  template <class... A> void fillRect(A...) {} template <class... A> void drawPixel(A...) {} void setFont(const GFXfont *) {}
  template <class... A> void clearScreen(A...) {} template <class... A> void show(A...) {} template <class... A> void fillCircle(A...) {}
  const uint16_t *framebuffer() const { return fb_.data(); }
  int w_, h_; std::vector<uint16_t> fb_;
};

