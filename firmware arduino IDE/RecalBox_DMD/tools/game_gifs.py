# -*- coding: utf-8 -*-
"""GIFs du jeu (2026-11-15) : voir quel GIF le DMD jouera pour chaque jeu, corriger une detection fausse (renommer le GIF), importer un GIF pour un jeu.

Principe (decision utilisateur) : AUCUNE liste a maintenir. Le DMD cherche lui-meme, dans /gifs/<dossier>/*.gif, les GIFs dont le NOM correspond au TITRE du jeu
(<name> de la gamelist) ; la regle est dans gifmatch.py (copie exacte de celle du firmware v421 et du demon Pi 3.83). Corriger une detection = RENOMMER le GIF :
le nom du fichier est la seule donnee. Ce module (sans Tk, testable seul : test_game_gifs.py) fait le travail ; la fenetre est RecalBoxDMD_game_gifs_gui.py.

Bibliotheque de 500 000 roms : la detection est faite SYSTEME PAR SYSTEME, a la demande, avec des recherches de sous-chaines sur des textes concatenes (str.find en C)
au lieu d'un double parcours jeux x GIFs.
"""
import bisect
import os
import re
import shutil
import unicodedata
from collections import defaultdict
from pathlib import Path

import gifmatch as gm

GIFS_DIR = "gifs"
PLAYLIST_DIR = "playlists"
MASTER_NAME = "cache_master_gifs.dat"
PROTECTED_DIRS = {"_boot"}                 # animations de demarrage : jamais touchees (comme le firmware / les routes web)
_BAD_NAME = re.compile(r'[\\/:*?"<>|\x00-\x1f]')


def _tool():
    import RecalBoxDMD_tool
    return RecalBoxDMD_tool


# --------------------------------------------------------------------------- index des GIFs
def list_gif_files(sd_root) -> list:
    """GIFs de <SD>/gifs/<dossier>/*.gif (un seul niveau, comme le cache maitre du firmware), hors dossiers proteges :
    [{"sd": "/gifs/Arcade/x.gif", "file": Path, "folder": "Arcade", "name": "x.gif", "key": cle normalisee, "wb": debuts de mots}]. Les noms sans cle exploitable (< 3 car.) sont gardes avec key == ""."""
    base = Path(sd_root) / GIFS_DIR
    out = []
    if not base.is_dir():
        return out
    for d in sorted((p for p in base.iterdir() if p.is_dir() and p.name.lower() not in PROTECTED_DIRS), key=lambda p: p.name.lower()):
        for f in sorted(d.iterdir(), key=lambda p: p.name.lower()):
            if f.is_file() and f.suffix.lower() == ".gif":
                info = gm.gif_info(f.name)
                out.append({"sd": f"/{GIFS_DIR}/{d.name}/{f.name}", "file": f, "folder": d.name, "name": f.name, "key": info[0] if info else "", "wb": info[1] if info else []})
    return out


# --------------------------------------------------------------------------- detection
def detect(games: list, gifs: list, exclusions_text: str = "") -> dict:
    """Avec `exclusions_text` (contenu de /playlists/game_gifs_exclude.txt) : applique les exclusions COMME LE DMD (un GIF exclu est ecarte AVANT le choix du rang).
    Pour chaque jeu ({"name"|"stem"}), le meilleur rang et les GIFs que le DMD jouerait : {indice du jeu: (rang, [gif, ...])} ; les jeux sans GIF sont ABSENTS.
    Meme resultat que gifmatch.best_matches(titre, tous les chemins) (regle v422 : rang 1 = MOTS ENTIERS), calcule sans le double parcours.
    Chaque gif porte "key" et "wb" (debuts de mots, voir gifmatch.norm_words)."""
    if exclusions_text and exclusions_text.strip():
        return _detect_with_exclusions(games, gifs, exclusions_text)
    by_key = defaultdict(list)
    for g in gifs:
        if g.get("key"):
            by_key[g["key"]].append(g)
    titles = defaultdict(list)                 # titre normalise -> indices de jeux
    for i, game in enumerate(games):
        tn = gm.norm(game.get("name") or game.get("stem") or "")
        if len(tn) >= 3:
            titles[tn].append(i)
    best = {}                                  # titre normalise -> (rang, [gifs])
    for tn in titles:
        if tn in by_key:
            best[tn] = (3, list(by_key[tn]))
    t_list = sorted(titles)                    # parcours deterministe
    # rang 2 : le nom du GIF est contenu dans le titre (nom >= 4 car., strictement plus court)
    if t_list:
        big = "\x00".join(t_list)
        starts, pos = [], 0
        for t in t_list:
            starts.append(pos)
            pos += len(t) + 1
        rank2 = defaultdict(list)
        for gk in by_key:
            if len(gk) < 4:
                continue
            p = big.find(gk)
            while p != -1:
                tn = t_list[bisect.bisect_right(starts, p) - 1]
                if len(gk) < len(tn) and gk not in rank2[tn]:
                    rank2[tn].append(gk)
                p = big.find(gk, p + 1)
        for tn, keys in rank2.items():
            if tn not in best:             # un nom identique (rang 3) l'emporte
                best[tn] = (2, [g for k in keys for g in by_key[k]])
    # rang 1 : le titre est contenu dans le nom du GIF en MOTS ENTIERS (titre >= 4 car., strictement plus court), seulement si rien de mieux
    gkeys = sorted(by_key)
    if gkeys:
        gbig = "\x00".join(gkeys)
        gstarts, pos = [], 0
        for k in gkeys:
            gstarts.append(pos)
            pos += len(k) + 1
        for tn in t_list:
            if len(tn) < 4 or (tn in best and best[tn][0] >= 2):
                continue
            tl = len(tn)
            hits, seen = [], set()
            p = gbig.find(tn)
            while p != -1:
                gi = bisect.bisect_right(gstarts, p) - 1
                k, off = gkeys[gi], p - gstarts[gi]
                if tl < len(k):
                    for gif in by_key[k]:
                        wb = gif["wb"]
                        if wb[off] and (off + tl == len(k) or wb[off + tl]) and id(gif) not in seen:
                            seen.add(id(gif))
                            hits.append(gif)
                p = gbig.find(tn, p + 1)
            if hits:
                best[tn] = (1, hits)
    out = {}
    for tn, idxs in titles.items():
        if tn in best:
            for i in idxs:
                out[i] = best[tn]
    return out

# --------------------------------------------------------------------------- exclusions (v423)
EXCL_REL = Path(PLAYLIST_DIR) / gm.EXCLUDE_FILE
EXCL_HEADER = ("# Exclusions de GIFs du jeu (cree par le toolkit, Mode 21).\n"
               "# titre;GIF  : ce GIF n'est jamais joue pour ce titre   |   titre;*  : aucun GIF pour ce titre   |   *;GIF  : ce GIF n'est jamais joue en partie\n")


def exclusions_path(sd_root) -> Path:
    return Path(sd_root) / EXCL_REL


def read_exclusions_text(sd_root) -> str:
    try:
        return exclusions_path(sd_root).read_bytes().decode("utf-8", errors="replace").replace("\r\n", "\n")
    except OSError:
        return ""


def write_exclusions_text(sd_root, text: str) -> None:
    """Ecrit le fichier (UTF-8, fins de ligne LF) de facon atomique ; texte vide = fichier supprime."""
    p = exclusions_path(sd_root)
    text = text.replace("\r\n", "\n")
    if not text.strip():
        try:
            p.unlink()
        except OSError:
            pass
        return
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_name(p.name + ".tmp")
    tmp.write_bytes(text.encode("utf-8"))
    os.replace(tmp, p)


def parse_entries(text: str) -> list:
    """Regles du fichier : [{"title", "gif", "line"}] ('*' = tous / tous les jeux) ; commentaires et lignes invalides ignores."""
    out = []
    for i, raw in enumerate(text.splitlines()):
        ln = raw.strip()
        if not ln or ln.startswith("#") or ";" not in ln:
            continue
        left, right = (s.strip() for s in ln.split(";", 1))
        if left and right:
            out.append({"title": left, "gif": right, "line": i})
    return out


def _same_rule(e, title: str, gif: str) -> bool:
    gk = lambda s: s.replace("\\", "/").rsplit("/", 1)[-1].lower()
    t_e = e["title"] if e["title"] == "*" else gm.norm(e["title"])
    t_n = title if title == "*" else gm.norm(title)
    return t_e == t_n and (e["gif"] == "*" and gif == "*" or (e["gif"] != "*" and gif != "*" and gk(e["gif"]).removesuffix(".gif") == gk(gif).removesuffix(".gif")))


def add_exclusion(sd_root, title: str, gif: str = "*") -> bool:
    """Ajoute « titre;gif » (gif = nom de fichier du GIF, ou '*' = aucun GIF pour ce titre ; title = '*' + gif = jamais ce GIF en partie). False si la regle existait deja."""
    title = title.replace(";", " ").replace("\n", " ").strip()
    gif = gif.replace(";", " ").replace("\n", " ").strip().replace("\\", "/").rsplit("/", 1)[-1] if gif != "*" else "*"
    if not title or not gif or (title == "*" and gif == "*") or (title != "*" and len(gm.norm(title)) < 3):
        raise ValueError("regle invalide")
    text = read_exclusions_text(sd_root)
    if any(_same_rule(e, title, gif) for e in parse_entries(text)):
        return False
    if not text.strip():
        text = EXCL_HEADER
    if not text.endswith("\n"):
        text += "\n"
    write_exclusions_text(sd_root, text + f"{title};{gif}\n")
    return True


def remove_exclusion(sd_root, title: str, gif: str) -> bool:
    """Retire la regle « titre;gif » ; True si une ligne a ete retiree (les commentaires sont conserves)."""
    text = read_exclusions_text(sd_root)
    ents = [e for e in parse_entries(text) if _same_rule(e, title, gif)]
    if not ents:
        return False
    drop = {e["line"] for e in ents}
    lines = text.split("\n")
    kept = [ln for i, ln in enumerate(lines) if i not in drop]
    rest = "\n".join(kept)
    # il ne reste que l'en-tete et des commentaires : le fichier est supprime
    write_exclusions_text(sd_root, rest if parse_entries(rest) else "")
    return True


def _detect_with_exclusions(games: list, gifs: list, text: str) -> dict:
    """detect() avec exclusions : exclusions globales (« *;GIF ») retirees de la liste, puis detection rapide ; les titres qui ont une regle propre sont recalcules avec la
    reference gifmatch.best_matches sur les GIFs restants (un GIF exclu ne bloque pas un GIF de rang inferieur, comme le DMD)."""
    base = lambda s: s.replace("\\", "/").rsplit("/", 1)[-1].lower()
    glob_names, by_title = set(), {}
    for e in parse_entries(text):
        gname = e["gif"] if e["gif"] == "*" else base(e["gif"])
        if gname != "*" and not gname.endswith(".gif"):
            gname += ".gif"
        if e["title"] == "*":
            if gname != "*":
                glob_names.add(gname)
            continue
        tn = gm.norm(e["title"])
        if len(tn) < 3:
            continue
        ent = by_title.setdefault(tn, {"all": False, "names": set()})
        if gname == "*":
            ent["all"] = True
        else:
            ent["names"].add(gname)
    kept = [g for g in gifs if g["name"].lower() not in glob_names]
    out = detect(games, kept)
    if not by_title:
        return out
    by_path = {g["sd"]: g for g in kept}
    paths = list(by_path)
    for i, game in enumerate(games):
        tn = gm.norm(game.get("name") or game.get("stem") or "")
        ent = by_title.get(tn)
        if ent is None:
            continue
        if ent["all"]:
            out.pop(i, None)
            continue
        allowed = [p for p in paths if base(p) not in ent["names"]]
        rank, found = gm.best_matches(game.get("name") or game.get("stem") or "", allowed)
        if rank:
            out[i] = (rank, [by_path[p] for p in found])
        else:
            out.pop(i, None)
    return out


def send_exclusions(ip: str, text: str, timeout: float = 8.0):
    """Envoie le fichier d'exclusions au DMD (ESP32 >= 4.23 ou demon Pi >= 3.85) : POST /game-gifs-exclude. Retourne (ok, detail)."""
    import urllib.request
    try:
        req = urllib.request.Request(f"http://{ip}/game-gifs-exclude", data=text.encode("utf-8"), method="POST", headers={"Content-Type": "text/plain; charset=utf-8"})
        with urllib.request.urlopen(req, timeout=timeout) as r:
            body = r.read().decode("utf-8", "replace")
            return (200 <= r.status < 300), body[:200]
    except Exception as e:   # noqa: BLE001
        return False, f"{type(e).__name__}: {e}"

_PREFIX_RE = re.compile(r"^[A-Za-z0-9]{1,8}_")
_TAIL_NUM_RE = re.compile(r"\s*\d{1,3}$")


def confident_deep(title: str, gif_name: str) -> bool:
    """Comme confident(), mais accepte PLUSIEURS prefixes (ARCADE_NEOGEO_PuzzleBobble01 pour « Puzzle Bobble ») : le titre normalise est egal au nom une fois retires des mots de tete
    (jusqu'a 3) et le numero final."""
    if confident(title, gif_name):
        return True
    t = gm.norm(title)
    base = gif_name[:-4] if gif_name.lower().endswith(".gif") else gif_name
    base = base.replace("\\", "/").rsplit("/", 1)[-1]
    for _ in range(3):                         # prefixes « XXX_ » seulement (pas les mots collés : WormsArmageddon n'est pas Armageddon)
        base = _PREFIX_RE.sub("", base, count=1)
        if gm.norm(base) == t or gm.norm(_TAIL_NUM_RE.sub("", base)) == t:
            return True
    return False


def confident(title: str, gif_name: str) -> bool:
    """Correspondance SURE, pour l'AFFICHAGE seulement (la regle du DMD, elle, est dans gifmatch.py et ne change pas) : le nom du GIF est identique au titre, ou l'est une fois retires
    un prefixe « SYSTEME_ » (ARCADE_AfterBurner, MD_Sonic2) et un numero final (AfterBurner02). Sinon la detection est APPROXIMATIVE (ex. Pang.gif pour « Super Pang »)."""
    t = gm.norm(title)
    if not t:
        return False
    base = gif_name[:-4] if gif_name.lower().endswith(".gif") else gif_name
    base = base.replace("\\", "/").rsplit("/", 1)[-1]
    cands = {gm.norm(base)}
    stripped = _PREFIX_RE.sub("", base, count=1)
    cands.add(gm.norm(stripped))
    for b in (base, stripped):
        nb = _TAIL_NUM_RE.sub("", b)
        if nb and nb != b:
            cands.add(gm.norm(nb))
    return t in cands


# --------------------------------------------------------------------------- noms de fichiers
def clean_title_filename(title: str) -> str:
    """Nom de fichier propose pour un GIF de ce titre : accents replies (le DMD / le Pi lisent la FAT en ASCII), caracteres interdits retires, espaces normalises, sans .gif."""
    s = unicodedata.normalize("NFKD", title or "")
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = s.replace("’", "'").replace("–", "-").replace("—", "-")
    s0 = s
    s = re.sub(r"\([^)]*\)|\[[^\]]*\]", " ", s)         # etiquettes (USA), [!]... : ignorees par la regle, inutiles dans un nom
    if len(gm.norm(s)) < 3:
        s = s0
    s = _BAD_NAME.sub(" ", s)
    s = "".join(c for c in s if 32 <= ord(c) < 127)
    s = re.sub(r"\s+", " ", s).strip(" .")
    return s[:80]


def unique_name(folder_dir, stem: str, ext: str = ".gif") -> str:
    """`stem + ext`, ou `stem 2 + ext`... si le nom existe deja (comparaison SANS casse, comme la FAT)."""
    folder_dir = Path(folder_dir)
    taken = {p.name.lower() for p in folder_dir.iterdir()} if folder_dir.is_dir() else set()
    cand, n = stem + ext, 2
    while cand.lower() in taken:
        cand = f"{stem} {n}{ext}"
        n += 1
    return cand


def check_new_name(new_name: str) -> str:
    """'' si le nom convient, sinon la raison (FR) : .gif obligatoire, ASCII, caracteres interdits, longueur."""
    if not new_name.lower().endswith(".gif") or len(new_name) < 5:
        return "le nom doit se terminer par .gif"
    if _BAD_NAME.search(new_name):
        return "caracteres interdits : \\ / : * ? \" < > |"
    if any(ord(c) > 126 for c in new_name):
        return "caracteres accentues interdits (la carte SD est lue en ASCII)"
    if len(new_name) > 100:
        return "nom trop long"
    return ""


# --------------------------------------------------------------------------- controle d'un nom (ajout / renommage)
def all_titles(snap) -> dict:
    """Titres de TOUS les systemes de l'instantane : {titre normalise: (titre affiche, systeme)}. Un GIF est cherche par le DMD pour n'importe quel jeu, pas seulement
    pour ceux du systeme affiche : le controle des faux positifs doit porter sur toute la bibliotheque."""
    out = {}
    for system, ent in (snap or {}).get("systems", {}).items():
        for g in ent.get("games", []):
            if g.get("h"):
                continue
            name = str(g.get("n") or re.sub(r"\.[^.]*$", "", str(g.get("r", ""))))
            tn = gm.norm(name)
            if len(tn) >= 3 and tn not in out:
                out[tn] = (name, system)
    return out


def check_name(new_name: str, title: str, titles: dict = None, excl_text: str = "", limit: int = 8) -> dict:
    """Controle d'un nom de GIF (ajout ou renommage) pour le jeu `title` :
    {"rank": rang obtenu pour CE jeu (0 = le DMD ne le jouera pas), "excluded": le nom est exclu pour ce jeu,
     "collateral": [(titre, systeme, rang)] AUTRES jeux (titre normalise different) que ce nom ferait aussi correspondre (faux positifs), "collateral_n": leur nombre total}.
    `titles` = all_titles(snapshot) ; absent = pas de controle des autres jeux."""
    info = gm.gif_info(new_name)
    tn = gm.norm(title)
    rank = gm.rank(tn, info[0], info[1]) if (info and len(tn) >= 3) else 0
    excluded = False
    if excl_text and new_name:
        everything, names = gm.parse_exclusions(excl_text, title)
        excluded = everything or new_name.lower() in names
    coll = []
    n = 0
    if info and titles:
        key, wb = info
        for t2, (disp, system) in titles.items():
            if t2 == tn:
                continue
            r = gm.rank(t2, key, wb)
            if r:
                n += 1
                if len(coll) < limit:
                    coll.append((disp, system, r))
        coll.sort(key=lambda c: (-c[2], c[0].lower()))
    return {"rank": rank, "excluded": excluded, "collateral": coll, "collateral_n": n}


def suggest_name(title: str, titles: dict = None, excl_text: str = "", system: str = "", folder_dir=None, taken=None) -> str:
    """Nom de GIF propose pour ce jeu SANS faux positif : le premier candidat (titre, titre + numero, prefixe SYSTEME_) qui correspond au jeu, n'est pas exclu et ne correspond
    a aucun autre titre de `titles`. Un nom deja pris dans `folder_dir` recoit un numero. '' si aucun candidat n'est sur (ex. le titre contient le titre d'un autre jeu)."""
    stem = clean_title_filename(title)
    if len(gm.norm(stem)) < 3:
        return ""
    sysp = re.sub(r"[^A-Za-z0-9]", "", system or "").upper()
    cands = [stem] + [f"{stem} {n:02d}" for n in range(1, 6)]
    if sysp:
        cands += [f"{sysp}_{stem}"] + [f"{sysp}_{stem} {n:02d}" for n in range(1, 6)]
    used = {n.lower() for n in (taken or ())}
    if folder_dir and Path(folder_dir).is_dir():
        used |= {p.name.lower() for p in Path(folder_dir).iterdir()}
    for c in cands:
        name = c + ".gif"
        if name.lower() in used or check_new_name(name):
            continue
        r = check_name(name, title, titles, excl_text, limit=0)
        if r["rank"] and not r["excluded"] and not r["collateral_n"]:
            return name
    return ""


# --------------------------------------------------------------------------- renommage / import
def _replace_lines(path: Path, mapping: dict) -> int:
    """Remplace, ligne a ligne, les chemins de `mapping` dans un fichier texte (UTF-8, fins de ligne conservees). Retourne le nombre de lignes changees."""
    try:
        raw = path.read_bytes().decode("utf-8", errors="replace")
    except OSError:
        return 0
    n = 0
    out = []
    for ln in raw.splitlines(keepends=True):
        core = ln.rstrip("\r\n")
        if core.strip() in mapping:
            tail = ln[len(core):]
            out.append(mapping[core.strip()] + tail)
            n += 1
        else:
            out.append(ln)
    if n:
        tmp = path.with_name(path.name + ".tmp")
        tmp.write_bytes("".join(out).encode("utf-8"))
        os.replace(tmp, path)
    return n


def rename_gif(sd_root, sd_path: str, new_name: str, title: str = "") -> dict:
    """Renomme un GIF de la SD ET met a jour ce qui le reference : les playlists (/playlists/*.txt) et le cache maitre (cache_master_gifs.dat).
    Les .cache / .idx / .sig des playlists sont reconstruits par le firmware au demarrage (signature du .txt changee). Retourne {"ok", "error", "new_sd", "playlists", "master"}."""
    sd_root = Path(sd_root)
    m = re.fullmatch(r"/gifs/([^/]+)/([^/]+)", sd_path)
    if not m or m.group(1).lower() in PROTECTED_DIRS:
        return {"ok": False, "error": "GIF hors d'un dossier modifiable de /gifs"}
    folder, old_name = m.group(1), m.group(2)
    why = check_new_name(new_name)
    if why:
        return {"ok": False, "error": why}
    if title and check_name(new_name, title)["rank"] == 0:
        return {"ok": False, "error": "ce nom ne correspondrait pas au jeu : le DMD ne jouerait jamais ce GIF pour lui"}
    src = sd_root / GIFS_DIR / folder / old_name
    dst = sd_root / GIFS_DIR / folder / new_name
    if not src.is_file():
        return {"ok": False, "error": "fichier introuvable"}
    if dst.exists() and dst.name.lower() != src.name.lower():
        return {"ok": False, "error": "un GIF porte deja ce nom dans ce dossier"}
    new_sd = f"/{GIFS_DIR}/{folder}/{new_name}"
    if new_name == old_name:
        return {"ok": True, "error": "", "new_sd": new_sd, "playlists": 0, "master": 0}
    if dst.exists():                           # meme nom a la casse pres (FAT) : passage par un nom temporaire
        tmp = src.with_name(src.name + ".renaming")
        os.replace(src, tmp)
        os.replace(tmp, dst)
    else:
        os.replace(src, dst)
    mapping = {sd_path: new_sd}
    pl = 0
    pdir = sd_root / PLAYLIST_DIR
    if pdir.is_dir():
        for p in pdir.glob("*.txt"):
            pl += 1 if _replace_lines(p, mapping) else 0
    master = _replace_lines(pdir / MASTER_NAME, mapping) if (pdir / MASTER_NAME).is_file() else 0
    _rename_in_exclusions(sd_root, old_name, new_name)
    return {"ok": True, "error": "", "new_sd": new_sd, "playlists": pl, "master": master}


def _rename_in_exclusions(sd_root, old_name: str, new_name: str) -> int:
    """Les regles d'exclusion citent le GIF par son nom de fichier : elles suivent un renommage (« titre;ancien » -> « titre;nouveau »). Retourne le nombre de lignes changees."""
    text = read_exclusions_text(sd_root)
    if not text:
        return 0
    base = lambda s: s.replace("\\", "/").rsplit("/", 1)[-1].lower().removesuffix(".gif")
    n, out = 0, []
    for ln in text.split("\n"):
        s = ln.strip()
        if s and not s.startswith("#") and ";" in s:
            left, right = (x.strip() for x in s.split(";", 1))
            if right != "*" and base(right) == base(old_name):
                ln = f"{left};{new_name}"
                n += 1
        out.append(ln)
    if n:
        write_exclusions_text(sd_root, "\n".join(out))
    return n


JOURNAL_GLOB = "game_gifs_cleanup_*.json"


def _journal_dir(sd_root) -> Path:
    return Path(sd_root) / "custom"      # jamais /playlists : les .txt de ce dossier sont des playlists


def cleanup_size(sd_root, rows: list) -> int:
    """Octets a copier si les lignes cochees sont COPIEES dans un dossier (mode « copie »)."""
    total = 0
    for r in rows:
        if r.get("new"):
            try:
                total += (Path(sd_root) / r["sd"].lstrip("/")).stat().st_size
            except OSError:
                pass
    return total


def _remove_lines(path: Path, wanted: set) -> int:
    """Retire d'un fichier texte les lignes (chemins /gifs/...) de `wanted` ; retourne le nombre de lignes retirees."""
    try:
        raw = path.read_bytes().decode("utf-8", errors="replace")
    except OSError:
        return 0
    keep, n = [], 0
    for ln in raw.splitlines(keepends=True):
        if ln.rstrip("\r\n").strip() in wanted:
            n += 1
        else:
            keep.append(ln)
    if n:
        tmp = path.with_name(path.name + ".tmp")
        tmp.write_bytes("".join(keep).encode("utf-8"))
        os.replace(tmp, path)
    return n


def apply_cleanup(sd_root, rows: list, mode: str = "rename", folder: str = "", titles: dict = None) -> dict:
    """Applique les lignes choisies du plan et ecrit un JOURNAL (custom/game_gifs_cleanup_<date>.json) qui permet de revenir en arriere (undo_cleanup).
      mode « rename » : renomme les GIFs d'origine (rename_gif : playlists, cache maitre et exclusions suivent) ;
      mode « copy »   : COPIE chaque GIF sous son nouveau nom dans /gifs/<folder> (cree si besoin, ajoute au cache maitre) et exclut l'ORIGINAL de la lecture en partie
                        (« *;ancien nom » dans les exclusions : il reste dans /gifs et dans les playlists). Pour qui a la place sur la SD.
    Retourne {"done", "failed": [(row, raison)], "log": chemin du journal}."""
    import datetime
    import json
    sd_root = Path(sd_root)
    ops, failed = [], []
    created = False
    names = []
    if mode == "copy":
        if not folder or folder.lower() in PROTECTED_DIRS or _BAD_NAME.search(folder) or any(ord(c) > 126 for c in folder):
            return {"done": 0, "failed": [({"name": ""}, "dossier de destination invalide")], "log": ""}
        dest = sd_root / GIFS_DIR / folder
        created = not dest.is_dir()
        dest.mkdir(parents=True, exist_ok=True)
        taken = {p.name.lower() for p in dest.iterdir()}
    for r in rows:
        if not r.get("new"):
            continue
        if mode == "rename":
            res = rename_gif(sd_root, r["sd"], r["new"], title=r["title"])
            if res["ok"]:
                ops.append({"op": "rename", "old_sd": r["sd"], "new_sd": res["new_sd"], "title": r["title"]})
            else:
                failed.append((r, res["error"]))
            continue
        src = sd_root / r["sd"].lstrip("/")
        new = r["new"]
        if new.lower() in taken:      # meme nom propose depuis deux dossiers : on en cherche un autre, sans faux positif
            new = suggest_name(r["title"], titles, "", r.get("system", ""), None, taken) or ""
        if not new or not src.is_file():
            failed.append((r, "nom deja pris dans le dossier de destination" if src.is_file() else "fichier introuvable"))
            continue
        tmp = dest / (new + ".tmp")
        try:
            shutil.copyfile(src, tmp)
            os.replace(tmp, dest / new)
        except OSError as e:
            failed.append((r, str(e)))
            continue
        taken.add(new.lower())
        names.append(new)
        excl_added = False
        try:
            excl_added = add_exclusion(sd_root, "*", r["name"])
        except (ValueError, OSError):
            pass
        ops.append({"op": "copy", "src_sd": r["sd"], "new_sd": f"/{GIFS_DIR}/{folder}/{new}", "title": r["title"], "excl_name": r["name"], "excl_added": bool(excl_added)})
    if mode == "copy" and names:
        try:
            t = _tool()
            t.append_to_master_gifs_cache(sd_root, folder, names)
            t.update_playlists_referencing_folder(sd_root, folder, names)
        except Exception as e:   # noqa: BLE001 -- fichiers copies : le cache se reconstruira (Regenerer le cache playlist)
            failed.append(({"name": "cache"}, f"copie faite, cache non mis a jour : {e}"))
    log = ""
    if ops:
        d = _journal_dir(sd_root)
        d.mkdir(parents=True, exist_ok=True)
        stamp = datetime.datetime.now()
        log = str(d / f"game_gifs_cleanup_{stamp:%Y%m%d_%H%M%S}.json")
        Path(log).write_text(json.dumps({"version": 1, "date": stamp.isoformat(timespec="seconds"), "mode": mode, "folder": folder, "folder_created": created,
                                         "undone": None, "ops": ops}, ensure_ascii=False, indent=1), encoding="utf-8")
    return {"done": len(ops), "failed": failed, "log": log}


def list_journals(sd_root) -> list:
    """Journaux de nettoyage de la SD, du plus recent au plus ancien : [{"path", "date", "mode", "folder", "n", "undone"}]."""
    import json
    out = []
    d = _journal_dir(sd_root)
    for p in sorted(d.glob(JOURNAL_GLOB), reverse=True) if d.is_dir() else []:
        try:
            j = json.loads(p.read_text(encoding="utf-8"))
            out.append({"path": str(p), "date": j.get("date", ""), "mode": j.get("mode", ""), "folder": j.get("folder", ""), "n": len(j.get("ops", [])), "undone": j.get("undone")})
        except (OSError, ValueError):
            continue
    return out


def undo_cleanup(sd_root, journal_path) -> dict:
    """Annule un nettoyage d'apres son journal, dans l'ordre inverse. « rename » : le GIF reprend son ancien nom (playlists, cache maitre et exclusions suivent) ;
    « copy » : les copies sont supprimees (et retirees du cache maitre / des playlists), les exclusions d'originaux ajoutees par le nettoyage sont retirees, le dossier est
    supprime s'il a ete cree par le nettoyage et qu'il est vide. Ce qui ne peut pas etre annule (fichier deja modifie) est signale. Retourne {"ok", "restored", "skipped": [raison]}."""
    import datetime
    import json
    sd_root, jp = Path(sd_root), Path(journal_path)
    j = json.loads(jp.read_text(encoding="utf-8"))
    if j.get("undone"):
        return {"ok": False, "restored": 0, "skipped": ["ce nettoyage est deja annule"]}
    restored, skipped, gone = 0, [], set()
    for op in reversed(j.get("ops", [])):
        if op["op"] == "rename":
            old_name = op["old_sd"].rsplit("/", 1)[-1]
            res = rename_gif(sd_root, op["new_sd"], old_name)
            if res["ok"]:
                restored += 1
            else:
                skipped.append(f'{op["new_sd"]} : {res["error"]}')
        else:
            f = sd_root / op["new_sd"].lstrip("/")
            try:
                if f.is_file():
                    f.unlink()
                gone.add(op["new_sd"])
                restored += 1
            except OSError as e:
                skipped.append(f'{op["new_sd"]} : {e}')
            if op.get("excl_added"):
                try:
                    remove_exclusion(sd_root, "*", op["excl_name"])
                except OSError:
                    pass
    if gone:
        pdir = sd_root / PLAYLIST_DIR
        if pdir.is_dir():
            for p in pdir.glob("*.txt"):
                if p.name != gm.EXCLUDE_FILE:
                    _remove_lines(p, gone)
            if (pdir / MASTER_NAME).is_file():
                _remove_lines(pdir / MASTER_NAME, gone)
    if j.get("mode") == "copy" and j.get("folder_created") and j.get("folder"):
        d = sd_root / GIFS_DIR / j["folder"]
        try:
            if d.is_dir() and not any(d.iterdir()):
                d.rmdir()
        except OSError:
            pass
    j["undone"] = datetime.datetime.now().isoformat(timespec="seconds")
    jp.write_text(json.dumps(j, ensure_ascii=False, indent=1), encoding="utf-8")
    return {"ok": True, "restored": restored, "skipped": skipped}


def cleanup_plan(gifs: list, titles: dict, excl_text: str = "") -> list:
    """Nettoyage des noms de GIFs lies a un jeu de la bibliotheque (`titles` = all_titles(snapshot), tous systemes). Ne touche QUE les GIFs probleme :
      - « approx » : un seul jeu, mais correspondance approximative (nom different du titre) -> renomme d'apres le titre ;
      - « multi »  : le GIF serait joue pour plusieurs jeux (faux positifs) -> renomme d'apres son jeu proprietaire (nom identique, sinon meilleur rang) ;
      - « manual » : plusieurs jeux sans proprietaire evident, ou aucun nom sur possible -> a traiter a la main.
    Les GIFs a correspondance sure (nom identique au titre, au prefixe SYSTEME_ et au numero final pres) et ceux qui ne servent a aucun jeu ne sont pas touches.
    Retourne [{"sd","folder","name","new","title","system","kind","others":[titres]}] (new == "" pour « manual »)."""
    items = list(titles.values())
    games = [{"name": d, "system": s} for d, s in items]
    det = detect(games, gifs, excl_text)
    owners = defaultdict(list)
    for i, (rank, gl) in det.items():
        for g in gl:
            owners[g["sd"]].append((i, rank))
    taken = defaultdict(set)
    for g in gifs:
        taken[g["folder"]].add(g["name"].lower())
    plan = []
    for g in gifs:
        own = owners.get(g["sd"])
        if not own:
            continue
        if len(own) == 1:
            kind, o = "approx", own[0][0]
            if confident_deep(games[o]["name"], g["name"]):
                continue
        else:
            kind = "multi"
            conf = [i for i, _r in own if confident_deep(games[i]["name"], g["name"])]
            if len(conf) == 1:
                o = conf[0]
            else:
                best = max(r for _i, r in own)
                top = [i for i, r in own if r == best]
                o = top[0] if len(top) == 1 else None
        row = {"sd": g["sd"], "folder": g["folder"], "name": g["name"], "new": "", "kind": kind, "title": "", "system": "",
               "others": sorted({games[i]["name"] for i, _r in own if i != o})[:6]}
        if o is not None and not confident_deep(games[o]["name"], g["name"]) and dict(own).get(o, 0) < 2:
            o = None            # nom du GIF PLUS precis que le titre (rang 1) : il appartient sans doute a un autre jeu absent de la liste -> a la main (ex. exclusion)
        if o is None:
            row["kind"] = "manual"
            row["others"] = sorted({games[i]["name"] for i, _r in own})[:6]
        else:
            row["title"], row["system"] = games[o]["name"], games[o]["system"]
            new = suggest_name(row["title"], titles, excl_text, row["system"], None, taken[g["folder"]])
            if new and new.lower() != g["name"].lower():
                row["new"] = new
                taken[g["folder"]].add(new.lower())
            else:
                row["kind"] = "manual"
        plan.append(row)
    return plan


def import_gif(sd_root, src_file, folder: str, title: str, name: str = "") -> dict:
    """Copie un GIF du PC dans /gifs/<folder>/ sous un nom construit sur le TITRE du jeu (donc detecte automatiquement par le DMD), puis l'ajoute au cache maitre
    (et aux playlists qui prennent ce dossier en entier, comme le toolkit le fait deja). Retourne {"ok", "error", "new_sd"}."""
    sd_root, src_file = Path(sd_root), Path(src_file)
    if not src_file.is_file() or src_file.suffix.lower() != ".gif":
        return {"ok": False, "error": "choisissez un fichier .gif"}
    if not folder or folder.lower() in PROTECTED_DIRS or _BAD_NAME.search(folder) or any(ord(c) > 126 for c in folder):
        return {"ok": False, "error": "dossier de destination invalide"}
    stem = clean_title_filename(name or title)
    if len(gm.norm(stem)) < 3:
        return {"ok": False, "error": "titre trop court pour une detection fiable"}
    if title and check_name(stem + ".gif", title)["rank"] == 0:
        return {"ok": False, "error": "ce nom ne correspondrait pas au jeu : le DMD ne jouerait jamais ce GIF pour lui"}
    dest_dir = sd_root / GIFS_DIR / folder
    dest_dir.mkdir(parents=True, exist_ok=True)
    fname = unique_name(dest_dir, stem)
    tmp = dest_dir / (fname + ".tmp")
    shutil.copyfile(src_file, tmp)
    os.replace(tmp, dest_dir / fname)
    try:
        t = _tool()
        t.append_to_master_gifs_cache(sd_root, folder, [fname])
        t.update_playlists_referencing_folder(sd_root, folder, [fname])
    except Exception as e:   # noqa: BLE001 -- le fichier est copie : le cache se reconstruira (Regenerer le cache playlist)
        return {"ok": True, "error": f"copie faite, cache non mis a jour : {e}", "new_sd": f"/{GIFS_DIR}/{folder}/{fname}"}
    return {"ok": True, "error": "", "new_sd": f"/{GIFS_DIR}/{folder}/{fname}"}
