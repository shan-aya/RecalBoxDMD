# -*- coding: utf-8 -*-
"""Correspondance titre de jeu <-> nom de GIF : COPIE EXACTE de la regle du firmware (RecalBox_DMD.ino v421 : ggNorm / ggScanMaster).

Le DMD recoit le titre du jeu (gamelist) et cherche dans /playlists/cache_master_gifs.dat les GIFs dont le nom correspond.
Le toolkit PC applique la MEME regle pour montrer ce que le DMD jouera. test_gifmatch.py verifie les cas communs
(gifmatch_cases.json) ; toute modification de la regle doit etre faite des DEUX cotes.

Regle :
  - normalisation : minuscules, lettres/chiffres ASCII seuls, accents latins courants replies sur la lettre de base
    (e, a, o, u... ; ae, oe, ss), texte entre (...) et [...] ignore, tout autre caractere ignore ;
  - rang 3 : nom du GIF (normalise) identique au titre ; rang 2 : le nom du GIF est contenu dans le titre ;
    rang 1 : le titre est contenu dans le nom du GIF ; le plus court des deux doit avoir au moins 4 caracteres
    (identite : 3) ; un GIF dont le nom normalise a moins de 3 caracteres est ignore ;
  - seul le meilleur rang trouve est retenu (le DMD tire au hasard parmi eux).
"""
import unicodedata

_FOLD = {  # U+00C0..U+00FF (comme la table du firmware)
    **{c: "a" for c in "àáâãäåÀÁÂÃÄÅ"}, "æ": "ae", "Æ": "ae", "ç": "c", "Ç": "c",
    **{c: "e" for c in "èéêëÈÉÊË"}, **{c: "i" for c in "ìíîïÌÍÎÏ"}, "ð": "d", "Ð": "d", "ñ": "n", "Ñ": "n",
    **{c: "o" for c in "òóôõöøÒÓÔÕÖØ"}, **{c: "u" for c in "ùúûüÙÚÛÜ"}, **{c: "y" for c in "ýÿÝ"},
    "ß": "ss", "×": "", "÷": "", "þ": "", "Þ": "", "œ": "oe", "Œ": "oe",
}


def norm(text):
    out, depth = [], 0
    for ch in unicodedata.normalize("NFC", text):
        if ch in "([":
            depth += 1
            continue
        if ch in ")]":
            depth = max(0, depth - 1)
            continue
        if depth:
            continue
        if ch in _FOLD:
            out.append(_FOLD[ch])
            continue
        if ord(ch) >= 0x80:
            continue
        ch = ch.lower()
        if ("a" <= ch <= "z") or ("0" <= ch <= "9"):
            out.append(ch)
    return "".join(out)


def gif_key(path):
    """Cle normalisee d'un chemin de GIF (nom de fichier sans .gif) ; None si ce n'est pas un .gif exploitable."""
    base = path.replace("\\", "/").rsplit("/", 1)[-1]
    if len(base) < 5 or base[-4:].lower() != ".gif":
        return None
    g = norm(base[:-4])
    return g if len(g) >= 3 else None


def rank(title_norm, gif_norm):
    """3 identique, 2 le GIF est contenu dans le titre, 1 le titre est contenu dans le GIF, 0 aucun."""
    tl, gl = len(title_norm), len(gif_norm)
    if gl == tl and gif_norm == title_norm:
        return 3
    if gl >= 4 and gl < tl and gif_norm in title_norm:
        return 2
    if tl >= 4 and tl < gl and title_norm in gif_norm:
        return 1
    return 0


def best_matches(title, gif_paths):
    """(rang, [chemins]) : les GIFs du meilleur rang pour ce titre (le DMD en tire un au hasard)."""
    t = norm(title)
    if len(t) < 3:
        return 0, []
    best, found = 0, []
    for p in gif_paths:
        g = gif_key(p)
        if g is None:
            continue
        r = rank(t, g)
        if r == 0 or r < best:
            continue
        if r > best:
            best, found = r, []
        found.append(p)
    return best, found
