# -*- coding: utf-8 -*-
# ============================================
# safe-modify -- Historique des modifications
# ============================================
# Version actuelle : v4
#
# v4 -- 2026-12-24 -- Raspberry Pi : logos du theme par defaut par version de Recalbox, comme sur une carte SD (outil v136).
#
# v3 -- 2026-12-24 -- Logos du theme par defaut : profils des Recalbox inscrites sur la carte mise a jour (outil v135) ; Raspberry Pi : jamais de dossier <theme>__rb<N>.
#
# v2 -- 2026-12-24 -- Themes par version de Recalbox : un dossier <theme>__rb<N> n'est pas demande comme un theme a part (il accompagne le sien) ; le journal signale un
#      theme deja present mais plus ancien que le paquet (la mise a jour ne remplace jamais ses logos : page Themes).
#
# v1 -- 2026-12-24 -- Creation : moteur (sans fenetre) du parcours « Mettre a jour mon installation » et de l'extraction MULTI-SOURCES (plusieurs dossiers de
#      ROMs, chacun avec sa version de Recalbox ; l'ordre des sources = priorite par jeu). Complete une carte microSD / un dossier / un Raspberry Pi
#      EXISTANTS sans rien remplacer par defaut : extraction + conversion dans un dossier de travail, copie « uniquement les manquants » (ou « tout remplacer »
#      au choix), caches mis a jour par RecalBoxDMD_cachesync.update_systems (jamais regeneres). Pour une console NOUVELLE : images par defaut et logos de themes
#      copies seulement s'ils manquent (default.raw565, l'image de secours personnalisable, n'est jamais copie) ; instantane custom/games.json fusionne.
#
# Regles retenues (decisions utilisateur, 2026-12-24) :
#   - 1re source = priorite : extract_system() saute deja une image dont la destination existe, donc extraire A puis B dans le meme dossier = « A gagne » par jeu ;
#   - cartes texte en 2 passes quand il y a plusieurs sources (passe 1 : aucun carton ; passe 2 : cartons seulement pour les jeux restes sans image), sinon un carton
#     « jeu.png » de la source A bloquerait le vrai logo de la source B ;
#   - un seul dossier ROMs = exactement l'appel du Mode 1 (un seul passage, cartes comprises).
# ============================================
from __future__ import annotations

import json
import shutil
import tempfile
from collections import OrderedDict
from pathlib import Path
from typing import Callable, Dict, List, Optional, Sequence, Tuple

import RecalBoxDMD_tool as tool
import RecalBoxDMD_cachesync as cs

Source = Tuple[Path, str]           # (dossier ROMs, nom de profil Recalbox : cle de tool.RECALBOX_PROFILES)
DEFAULT_PROFILE = "11.x-10.x"
KEEP_FILES = ("default.raw565",)    # jamais copie sur une cible existante : image de secours personnalisable


def profile_tag(name: str) -> str:
    prof = tool.RECALBOX_PROFILES.get(name) or tool.RECALBOX_PROFILES[DEFAULT_PROFILE]
    return prof["tag"]


def list_consoles(root) -> "OrderedDict[str, Path]":
    """Dossiers de <root> qui ont un gamelist.xml (nom -> chemin), tries sans tenir compte de la casse."""
    out: "OrderedDict[str, Path]" = OrderedDict()
    p = Path(root)
    try:
        for d in sorted(p.iterdir(), key=lambda x: x.name.lower()):
            if d.is_dir() and (d / "gamelist.xml").is_file():
                out[d.name] = d
    except OSError:
        pass
    return out


def detect_systems(sources: Sequence[Source]) -> "OrderedDict[str, List[int]]":
    """Console -> indices (dans `sources`, par ordre de priorite) des sources qui la fournissent."""
    res: "OrderedDict[str, List[int]]" = OrderedDict()
    low: Dict[str, str] = {}
    for i, (root, _prof) in enumerate(sources):
        for name in list_consoles(root):
            key = low.setdefault(name.lower(), name)
            res.setdefault(key, []).append(i)
    return OrderedDict(sorted(res.items(), key=lambda kv: kv[0].lower()))


def plan_update(target_systems: Sequence[str], detected) -> "OrderedDict[str, str]":
    """Console -> « new » (absente de la cible) ou « present » (deja sur la cible : grisee mais cochable dans l'interface)."""
    have = {s.lower() for s in target_systems}
    return OrderedDict((n, "present" if n.lower() in have else "new") for n in detected)


def _console_dir(root: Path, name: str) -> Optional[Path]:
    for n, d in list_consoles(root).items():
        if n.lower() == name.lower():
            return d
    return None


def extract_sources(sources: Sequence[Source], names: Sequence[str], work_systems: Path, log=print, progress_cb=None,
                    cancelled: Callable[[], bool] = lambda: False, convert: bool = True, reset_state: bool = True, log_file=None) -> dict:
    """Extraction (+ conversion) des consoles `names` depuis plusieurs sources dans <work_systems>/<console>/. Renvoie {"extracted": [...], "missing": [...], "grand": {...}}.
    Plusieurs sources : 2 passes (voir en-tete). Une seule : un seul passage, comme le Mode 1.
    Appel depuis le Mode 1 : convert=False (le pipeline convertit lui-meme), reset_state=False (LOGO_MEMORY / CARDS_MADE sont a lui), log_file = son fichier de rapport."""
    work_systems = Path(work_systems)
    work_systems.mkdir(parents=True, exist_ok=True)
    if not tool.PIL_AVAILABLE:          # l'application le fait au demarrage ; garde pour un usage hors application (tests)
        tool.ensure_dependencies()
    if reset_state:
        tool.LOGO_MEMORY.clear()
        tool.CARDS_MADE.clear()
    grand = {"games": 0, "copied": 0, "skipped": 0, "missing": 0, "done": 0}
    providers: Dict[int, List[Path]] = {i: [] for i in range(len(sources))}
    for name in names:
        for i, (root, _p) in enumerate(sources):
            d = _console_dir(Path(root), name)
            if d is not None:
                providers[i].append(d)
    passes = [True] if len(sources) == 1 else [False, True]
    import contextlib
    own = None
    if log_file is None:
        own = open(work_systems.parent / "images_manquantes.txt", "w", encoding="utf-8")
        log_file = own
    try:
        for cards in passes:
            for i, (root, prof) in enumerate(sources):
                if cancelled():
                    break
                sel = providers[i]
                if not sel:
                    continue
                log(f"[Mise a jour] source {i + 1} ({root}, {prof}) : {len(sel)} console(s), cartes texte {'oui' if cards else 'non (1re passe)'}")
                g, _n = tool.run_extraction(Path(root), work_systems, [(profile_tag(prof), "")], log_file, selected_systems=sel,
                                            progress_cb=progress_cb, listen_keyboard=False, text_cards=cards)
                for k in grand:
                    grand[k] += g.get(k, 0)
                if tool.PAUSE.should_stop():
                    break
            if cancelled():
                break
    finally:
        if own is not None:
            own.close()
    if cancelled():
        return {"extracted": [], "missing": list(names), "cancelled": True, "grand": grand}
    if not convert:
        got0 = [n for n in names if (work_systems / n).is_dir()]
        return {"extracted": got0, "missing": [n for n in names if n not in got0], "cancelled": False, "grand": grand}
    tool.run_conversion(work_systems, progress_cb=progress_cb, listen_keyboard=False)
    for ext in ("*.png", "*.gif"):          # comme le Mode 1 : sources retirees une fois converties
        for f in work_systems.rglob(ext):
            twin = f.parent / (f.stem + (".raw565" if f.suffix.lower() == ".png" else ".raw565pack"))
            if twin.exists():
                try:
                    f.unlink()
                except OSError:
                    pass
    got = [n for n in names if (work_systems / n).is_dir() and any(p.is_file() for p in (work_systems / n).rglob("*"))]
    return {"extracted": got, "missing": [n for n in names if n not in got], "cancelled": False, "grand": grand}


def drop_cards_over_known(target, work_systems: Path, names: Sequence[str], log=print) -> int:
    """Mode « tout remplacer » : une carte texte (jeu sans logo dans le scrape) ne doit pas remplacer un logo DEJA present sur la cible -> retiree du dossier de travail."""
    n = 0
    listings = target.listing_all(list(names))
    for name in names:
        cards = tool.CARDS_MADE.get(name, set())
        if not cards:
            continue
        have = cs.stems_of(listings.get(name, []))
        base = Path(work_systems) / name
        for f in list(base.rglob("*")):
            if f.is_file() and cs.file_stem(f.name) in cards and cs.file_stem(f.name) in have:
                try:
                    f.unlink()
                    n += 1
                except OSError:
                    pass
    if n:
        log(f"[Mise a jour] {n} carte(s) texte non copiee(s) : un logo existe deja sur la cible")
    return n


def theme_names(target) -> List[str]:
    """Themes dont les logos sont deja sur la cible (dossiers de systems/_defaults/_themes)."""
    if target.kind == "local":
        d = target.root / "systems" / "_defaults" / "_themes"
        return sorted(p.name for p in d.iterdir() if p.is_dir()) if d.is_dir() else []
    out = target._run(f'ls -1 "{target.root}/systems/_defaults/_themes" 2>/dev/null', 60)
    return sorted(x.strip() for x in out.splitlines() if x.strip() and not x.startswith("["))


def outdated_themes(target, work: Path, themes: Sequence[str]) -> List[str]:
    """Themes de la carte dont la revision (_source.json) differe de celle qui vient d'etre telechargee dans le dossier de travail. Carte / dossier local seulement."""
    if target.kind != "local":
        return []

    def rev(root, name):
        try:
            return json.loads((Path(root) / "systems" / "_defaults" / "_themes" / name / "_source.json").read_text(encoding="utf-8")).get("package_rev")
        except (OSError, ValueError, AttributeError):
            return None
    return [n for n in themes if rev(work, n) and rev(target.root, n) != rev(work, n)]


def complete_new_systems(target, work: Path, sources: Sequence[Source], new_names: Sequence[str], lang: str = "en", log=print,
                         fetch_defaults: Optional[Callable] = None, fetch_themes: Optional[Callable] = None) -> dict:
    """Pour des consoles NOUVELLES : images par defaut et logos de themes MANQUANTS (jamais d'ecrasement ; default.raw565 exclu) + instantane des jeux (SD). Best-effort."""
    res = {"defaults": 0, "themes": 0, "snapshot": False}
    work = Path(work)
    try:
        if fetch_defaults is None:
            fetch_defaults = lambda w: tool.download_defaults(w, listen_keyboard=False, replace_existing=True, download_missing=True,   # noqa: E731
                                                              overwrite_existing_files=False, lang=lang)
        fetch_defaults(work)
        res["defaults"] = target.copy_absent(work / "systems", "_defaults", exclude=KEEP_FILES, log=log)
    except Exception as e:   # noqa: BLE001
        log(f"[Mise a jour] images par defaut non completees ({type(e).__name__}: {e})")
    try:
        themes = sorted({tool.theme_variant_split(n)[0] for n in theme_names(target)})      # v2 : <theme>__rb<N> suit son theme
        if themes:
            if fetch_themes is None:
                cfg = target.read("config.ini") or b""      # v3 / v4 : Recalbox inscrites sur le DMD mis a jour (carte SD ou Raspberry Pi)
                tool.follow_recalbox_profiles(tool.config_recalbox_hosts(cfg.decode("utf-8", "replace")), sd_names=theme_names(target))
                fetch_themes = lambda w, th: tool.download_theme_logos(w, listen_keyboard=False, lang=lang, themes=th)   # noqa: E731
            fetch_themes(work, themes)
            res["themes"] = target.copy_absent(work / "systems", "_defaults/_themes", log=log)
            old = outdated_themes(target, work, themes)
            if old:
                log(f"[Mise a jour] theme(s) plus ancien(s) que le paquet GitHub : {', '.join(old)} -> page « Themes » de la boite a outils pour les mettre a jour")
    except Exception as e:   # noqa: BLE001
        log(f"[Mise a jour] logos de themes non completes ({type(e).__name__}: {e})")
    if target.kind == "local":
        try:
            import custom_logos
            done = set()
            for i, (root, _p) in enumerate(sources):
                dirs = []
                for n in new_names:
                    d = _console_dir(Path(root), n)
                    if d is not None and n.lower() not in done:
                        dirs.append(d)
                        done.add(n.lower())
                if dirs:
                    custom_logos.write_snapshot(work, root, dirs, log=log)
            res["snapshot"] = bool(custom_logos.merge_snapshot_to_drive(work, target.root, log=log))
        except Exception as e:   # noqa: BLE001
            log(f"[Mise a jour] liste des jeux (onglet Personnalisation) non notee ({type(e).__name__}: {e})")
    return res


def run_update(target, sources: Sequence[Source], names: Sequence[str], policy: str = "missing", log=print, progress=None, cancelled=lambda: False,
               dry_run: bool = False, lang: str = "en", fetch_defaults=None, fetch_themes=None, keep_work: bool = False) -> dict:
    """Parcours complet « Mettre a jour mon installation » sur une cible (LocalTarget / PiTarget).
    policy « missing » (defaut) : aucun fichier existant n'est touche ; « replace » : les images de meme nom sont remplacees (nouveau scrape), sauf qu'une carte
    texte ne remplace jamais un vrai logo. Les caches sont MIS A JOUR (cachesync.update_systems), jamais regeneres."""
    assert policy in ("missing", "replace")
    names = list(names)
    detected = detect_systems(sources)
    have = {n.lower() for n in target.systems()}
    unknown = [n for n in names if n not in detected]
    todo = [n for n in names if n in detected]
    new = [n for n in todo if n.lower() not in have]
    res = {"policy": policy, "new": new, "present": [n for n in todo if n not in new], "unknown": unknown, "added": [], "updated": [], "skipped": [],
           "copied": 0, "defaults": 0, "themes": 0, "snapshot": False, "cancelled": False, "dry_run": dry_run}
    if dry_run or not todo:
        return res
    work = Path(tempfile.mkdtemp(prefix="rbdmd_update_"))
    try:
        wsys = work / "systems"
        ex = extract_sources(sources, todo, wsys, log=log, progress_cb=lambda *a: progress and progress(a[1], a[2]) if len(a) >= 3 else None, cancelled=cancelled)
        if ex.get("cancelled"):
            res["cancelled"] = True
            return res
        got = ex["extracted"]
        res["skipped"] = list(ex["missing"])
        if policy == "replace":
            drop_cards_over_known(target, wsys, got, log)
        new_got = [n for n in got if n in new]
        if new_got:
            res.update({k: v for k, v in complete_new_systems(target, work, sources, new_got, lang, log, fetch_defaults, fetch_themes).items()})
        if cancelled():
            res["cancelled"] = True
            return res
        r = cs.update_systems(target, got, wsys, log=log, progress=progress, cancelled=cancelled, policy=policy)
        res["added"], res["updated"], res["copied"] = r["added"], r["updated"], r["copied"]
        res["skipped"] = sorted(set(res["skipped"]) | set(r["skipped"]))
        return res
    finally:
        if not keep_work:
            shutil.rmtree(work, ignore_errors=True)
