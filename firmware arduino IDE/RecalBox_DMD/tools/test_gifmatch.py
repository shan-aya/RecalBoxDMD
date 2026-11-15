# -*- coding: utf-8 -*-
"""Cas de test de la correspondance titre <-> GIF (voir gifmatch.py). A rejouer apres toute modification de la regle,
cote Python ET cote firmware (RecalBox_DMD.ino : ggNorm / ggScanMaster)."""
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gifmatch as gm

NORM = [
    ("Street Fighter II: The World Warrior (World 910522)", "streetfighteriitheworldwarrior"),
    ("Pokémon Rouge [!]", "pokemonrouge"),
    ("Q*bert", "qbert"),
    ("Œuvre Ærø ß", "oeuvreaeross"),
    ("(USA) Sonic 2", "sonic2"),
    ("日本語", ""),
]
# (titre, [chemins GIF], rang attendu, chemins attendus)
MATCH = [
    ("Alien Soldier", ["/gifs/Consoles/MD_AlienSoldier05.gif", "/gifs/Consoles/MD_Sonic01.gif"], 1, ["/gifs/Consoles/MD_AlienSoldier05.gif"]),
    ("Street Fighter II: The World Warrior", ["/gifs/a/Street Fighter II.gif", "/gifs/a/Street Fighter II Turbo.gif"], 2, ["/gifs/a/Street Fighter II.gif"]),
    ("R-Type", ["/gifs/a/R-Type.gif", "/gifs/a/R-Type II.gif"], 3, ["/gifs/a/R-Type.gif"]),
    ("R-Type", ["/gifs/a/R-Type II.gif"], 1, ["/gifs/a/R-Type II.gif"]),   # faux positif attendu : visible dans l'outil, corrigeable en renommant
    ("Pang", ["/gifs/a/Super Pang.gif", "/gifs/a/Pang.gif"], 3, ["/gifs/a/Pang.gif"]),
    ("Pokemon Rouge", ["/gifs/a/Pokémon Rouge.gif"], 3, ["/gifs/a/Pokémon Rouge.gif"]),
    ("Pac", ["/gifs/a/Pac-Man.gif"], 0, []),            # titre de 3 lettres : trop court pour une inclusion
    ("1942", ["/gifs/a/1942.gif", "/gifs/a/1942 Joint Strike.gif"], 3, ["/gifs/a/1942.gif"]),
    ("ab", ["/gifs/a/ab.gif"], 0, []),                 # titre normalise < 3
    ("Sonic The Hedgehog", ["/gifs/a/x.txt", "/gifs/a/Sonic.gif"], 2, ["/gifs/a/Sonic.gif"]),
]


def main():
    bad = 0
    for text, want in NORM:
        got = gm.norm(text)
        if got != want:
            bad += 1
            print(f"NORM ECHEC {text!r}: {got!r} != {want!r}")
    for title, gifs, wr, wp in MATCH:
        r, p = gm.best_matches(title, gifs)
        if r != wr or p != wp:
            bad += 1
            print(f"MATCH ECHEC {title!r}: rang {r} {p} != rang {wr} {wp}")
    print("OK" if not bad else f"{bad} echec(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
