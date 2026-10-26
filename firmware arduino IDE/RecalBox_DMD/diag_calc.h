// v391 -- type du mode diagnostic : defini dans un en-tete car les prototypes auto-generes de l'IDE Arduino precedent tout type declare dans le .ino
#pragma once
struct DiagCalc { int n, got, lossPct, mn, avg, mx, jit, last; };
