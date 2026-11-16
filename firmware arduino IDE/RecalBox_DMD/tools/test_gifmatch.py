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
    # v422 : rang 1 = MOTS ENTIERS seulement (correspondances sures plutot que le mauvais jeu)
    ("Aliens", ["/gifs/a/ARCADE_AlienStorm01.gif", "/gifs/a/MD_AlienSoldier01.gif"], 0, []),
    ("Tron", ["/gifs/a/ARCADE_Robotron.gif"], 0, []),
    ("Darius", ["/gifs/a/ARCADE_Gdarius.gif"], 0, []),
    ("Bomber", ["/gifs/a/ARCADE_Bomberman.gif"], 0, []),
    ("Ship", ["/gifs/a/PINBALL_Starship.gif"], 0, []),
    ("Splat!", ["/gifs/a/PCE_SplatterHouse01.gif"], 0, []),
    ("Mortal Kombat", ["/gifs/a/ARCADE_MortalKombat05SubZero.gif"], 1, ["/gifs/a/ARCADE_MortalKombat05SubZero.gif"]),
    ("Cyber-Lip", ["/gifs/a/ARCADE_NEOGEO_Cyberlip01.gif", "/gifs/a/ARCADE_NEOGEO_Cyberlip02.gif"], 1, ["/gifs/a/ARCADE_NEOGEO_Cyberlip01.gif", "/gifs/a/ARCADE_NEOGEO_Cyberlip02.gif"]),
    ("Tetris", ["/gifs/a/SIGN_eLLuiGi07_ARCADE_Tetris.gif"], 1, ["/gifs/a/SIGN_eLLuiGi07_ARCADE_Tetris.gif"]),
    ("Sonic 2", ["/gifs/a/MD_Sonic2.gif", "/gifs/a/MD_Sonic205.gif"], 1, ["/gifs/a/MD_Sonic2.gif"]),
    ("Metal Slug", ["/gifs/a/ARCADE_NEOGEO_MetalSlugDie01.gif", "/gifs/a/ARCADE_NEOGEO_Metalslug3marspeople02.gif"], 1, ["/gifs/a/ARCADE_NEOGEO_MetalSlugDie01.gif", "/gifs/a/ARCADE_NEOGEO_Metalslug3marspeople02.gif"]),   # « Metalslug » = mot entier : les deux, la suite aussi (approximatif, a verifier dans le toolkit)
    ("Neo Turf Masters", ["/gifs/a/ARCADE_NEOGEO_NeoTurfMasters_ga12.gif"], 1, ["/gifs/a/ARCADE_NEOGEO_NeoTurfMasters_ga12.gif"]),
    ("Alien", ["/gifs/a/NEOGEOAlien.gif", "/gifs/a/ARCADE_NEOGEOMetal.gif"], 1, ["/gifs/a/NEOGEOAlien.gif"]),
]
# (nom de GIF sans .gif, mots attendus) : coupures aux separateurs, minuscule->Majuscule, lettre<->chiffre, fin de sigle
WORDS = [
    ("ARCADE_AlienStorm01", ["arcade", "alien", "storm", "01"]),
    ("NEOGEOMetal", ["neogeo", "metal"]),
    ("SIGN_eLLuiGi07_ARCADE_Tetris", ["sign", "e", "l", "lui", "gi", "07", "arcade", "tetris"]),
    ("MD_Sonic2", ["md", "sonic", "2"]),
    ("Pok\u00e9mon Rouge (USA)", ["pokemon", "rouge"]),
    ("R-Type II", ["r", "type", "ii"]),
]


# exclusions (v423) : (texte du fichier, titre, GIFs candidats, rang attendu, GIFs attendus)
EXCL_FILE = """# commentaire
Kong;ARCADE_DonkeyKong06.gif
Aliens ; arcade_alienstorm01
Jeu Sans GIF;*
*;ARCADE_1Player.gif
; sans titre
titre;
"""
EXCL = [
    ("Kong", ["/gifs/a/ARCADE_DonkeyKong06.gif", "/gifs/a/ARCADE_DonkeyKong07.gif"], 1, ["/gifs/a/ARCADE_DonkeyKong07.gif"]),   # le GIF exclu disparait, l'autre reste
    ("KONG", ["/gifs/a/ARCADE_DonkeyKong06.gif"], 0, []),                      # titre normalise : meme exclusion, plus aucun GIF
    ("Kong (USA)", ["/gifs/a/ARCADE_DonkeyKong06.gif"], 0, []),                # etiquette ignoree
    ("Aliens", ["/gifs/a/ARCADE_Aliens.gif"], 1, ["/gifs/a/ARCADE_Aliens.gif"]),         # regle « Aliens;arcade_alienstorm01 » : sans effet sur un autre GIF
    ("Jeu Sans GIF", ["/gifs/a/JeuSansGIF.gif"], 0, []),                       # « titre;* » : aucun GIF pour ce titre
    ("Tetris", ["/gifs/a/ARCADE_1Player.gif", "/gifs/a/ARCADE_Tetris.gif"], 1, ["/gifs/a/ARCADE_Tetris.gif"]),   # exclusion globale
    ("1Player", ["/gifs/a/ARCADE_1Player.gif"], 0, []),                        # exclusion globale aussi pour son propre titre
    ("Pang", ["/gifs/a/Pang.gif"], 3, ["/gifs/a/Pang.gif"]),                   # aucune regle pour ce titre
]


# mode auto strict (v424) : (titre, nom de GIF, attendu)
STRICT = [
    ("Pinball", "PINBALL_Pinball_01.gif", True),
    ("Pinball", "PINBALL_Short_Xyz.gif", False),
    ("Alien", "ARCADE_Alien_Storm_01.gif", False),
    ("Alien Storm", "ARCADE_Alien_Storm_01.gif", True),
    ("Halloween", "HALLOWEEN_Halloween.gif", False),      # collection : jamais en automatique
    ("Mario", "NES_Mario_Bros.gif", False),
    ("Sonic 2", "MD_Sonic2.gif", True),
    ("Sonic", "MD_Sonic205.gif", False),                   # 205 ne commence pas par 0 : ce n'est pas un numero de serie
    ("Alien", "SNES_Alien3.gif", False),                   # une suite n'est pas le jeu
    ("Alien", "ARCADE_Alien03.gif", True),                 # numero de serie zero-padde
    ("Sonic", "MD_Sonic2.gif", False),
    ("1942", "ARCADE_1942.gif", True),
    ("The Legend of Zelda", "The_Legend_of_Zelda.gif", True),
    ("Legend of Zelda", "The_Legend_of_Zelda.gif", True),
    ("1942", "ARCADE_1942_01.gif", True),
    ("Pang", "Super Pang.gif", False),
    ("ab", "ab.gif", False),
    ("Puzzle Bobble", "ARCADE_NEOGEO_PuzzleBobble01.gif", True),
    ("Tetris", "SIGN_eLLuiGi07_ARCADE_Tetris.gif", True),  # 3 prefixes retires
    ("Pang", "/gifs/Arcade/ARCADE_Pang.GIF", True),
    ("Pang", "ARCADE_Pang_clivefrog.gif", False),
    ("Quiz", "QUIZ_Quiz.gif", False),
]


def main():
    bad = 0
    for title, name, want in STRICT:
        got = gm.strict_match(gm.norm(title), name)
        if got != want:
            bad += 1
            print(f"STRICT ECHEC {title!r} / {name!r}: {got} != {want}")
    for title, gifs, wr, wp in EXCL:
        r, p = gm.best_matches_excl(title, gifs, EXCL_FILE)
        if r != wr or p != wp:
            bad += 1
            print(f"EXCL ECHEC {title!r}: rang {r} {p} != rang {wr} {wp}")
    for text, want in NORM:
        got = gm.norm(text)
        if got != want:
            bad += 1
            print(f"NORM ECHEC {text!r}: {got!r} != {want!r}")
    for name, want in WORDS:
        nb, wb = gm.norm_words(name)
        cuts = [i for i, b in enumerate(wb) if b] + [len(nb)]
        got = [nb[cuts[k]:cuts[k + 1]] for k in range(len(cuts) - 1)]
        if got != want:
            bad += 1
            print(f"WORDS ECHEC {name!r}: {got} != {want}")
    for title, gifs, wr, wp in MATCH:
        r, p = gm.best_matches(title, gifs)
        if r != wr or p != wp:
            bad += 1
            print(f"MATCH ECHEC {title!r}: rang {r} {p} != rang {wr} {wp}")
    print("OK" if not bad else f"{bad} echec(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
