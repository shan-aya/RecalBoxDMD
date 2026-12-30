# -*- coding: utf-8 -*-
# ============================================
# safe-modify -- Historique des modifications
# ============================================
# Version actuelle : v2
#
# v2 -- 2026-12-24 -- Politique de copie policy="missing"|"replace" (copy_from : « uniquement les manquants » compare les radicaux de noms de jeux, tous dossiers #/A-Z confondus)
#      et copy_absent() (copie d'un sous-dossier SANS jamais ecraser : _defaults, logos de themes). Defaut de copy_from inchange : « replace ».
# v1 -- 2026-12-24 -- Creation : mise a jour INCREMENTALE des caches (systems_cache.dat, games_cache.bin) pour les Modes 22 (ajouter / mettre a
#      jour / retirer une console) et 23 (nettoyage / mise en coherence), et controle (lecture seule) a la fin des modes isoles. Aucune interface
#      graphique ici : tout est testable sans fenetre (voir tests/cachesync_bench.py). Cibles : une carte microSD / un dossier (LocalTarget) ou le
#      contenu du Raspberry Pi par SFTP (PiTarget).
#
# Principes (decisions utilisateur, 2026-12-24) :
#   - un mode avance fait UNE action precise : les modes 2 a 7 ne lancent rien d'autre, ils INFORMENT (controle) ;
#   - les caches sont MIS A JOUR, jamais remplaces : on repart de ceux de la cible, on ne touche que les consoles concernees ;
#   - le comportement du firmware n'est pas modifie : memes formats, memes regles (flag L par bucket, seuil = reglage « slow_threshold »).
# ============================================
from __future__ import annotations

import os
import shutil
import struct
import time
from collections import OrderedDict
from pathlib import Path
from typing import Callable, Dict, List, Optional, Tuple

import RecalBoxDMD_tool as tool

_STATIC = (".raw565", ".png")
_ANIM = (".raw565pack", ".gif")
_META = (".meta", ".gif")
SYSC = "systems_cache.dat"
GAMES = "games_cache.bin"

Listing = List[str]                      # chemins relatifs (separateur « / ») des FICHIERS d'une console
Games = "OrderedDict[str, Dict[int, List[Tuple[str, int]]]]"


# ─────────────────────────────────────────────────────────────────────────────
#  Regles pures (sur une liste de noms) -- equivalentes a build_systems_cache() / build_cache() du toolkit (verifie par le banc de test)
# ─────────────────────────────────────────────────────────────────────────────

def file_stem(name: str) -> str:
    """Radical d'un fichier image (nom sans sa DERNIERE extension, minuscule) : « Sonic.raw565pack » -> « sonic »."""
    base = name.rsplit("/", 1)[-1]
    return (base.rsplit(".", 1)[0] if "." in base else base).lower()


def stems_of(listing: Listing) -> set:
    """Ensemble des radicaux d'une console, tous sous-dossiers (#, A-Z) confondus."""
    return {file_stem(r) for r in listing}


def slow_threshold() -> int:
    """Meme lecture que build_systems_cache() : reglage « slow_threshold » de l'onglet Parametres."""
    try:
        return int(tool.prefs.get("slow_threshold") or 800)
    except (TypeError, ValueError):
        return 800


def sysc_type(listing: Listing) -> str:
    """'p' (images fixes), 'g' (animees), 'B' (les deux) ou '' (aucune image de jeu) -- comme _game_image_kinds()."""
    st = an = False
    for rel in listing:
        low = rel.rsplit("/", 1)[-1].lower()
        if low.endswith(_ANIM):
            an = True
        elif low.endswith(_STATIC):
            st = True
        if st and an:
            break
    return "B" if (st and an) else "g" if an else "p" if st else ""


def sysc_flags(listing: Listing, threshold: int) -> Tuple[str, str]:
    """(flag systeme, 27 flags par bucket) -- comme count_ext_over_per_bucket() : fichiers DIRECTEMENT dans <lettre>/ + residus « a plat » ranges
    par la lettre de leur nom ; un nom de jeu compte une fois par groupe d'extensions."""
    groups = (_STATIC, _ANIM, _META)
    stems = [{L: set() for L in tool.LETTERS} for _ in groups]
    for rel in listing:
        parts = rel.split("/")
        fn = parts[-1]
        low = fn.lower()
        stem = fn.rsplit(".", 1)[0] if "." in fn else fn
        if len(parts) == 2 and len(parts[0]) == 1 and parts[0].upper() in tool.LETTERS:
            letter = parts[0].upper()
        elif len(parts) == 1:
            letter = tool._bucket_letter_for_stem(stem)
        else:
            continue
        for gi, exts in enumerate(groups):
            if low.endswith(exts):
                stems[gi][letter].add(stem.lower())
    flags = "".join("L" if any(len(stems[gi][L]) > threshold for gi in range(3)) else "N" for L in tool.LETTERS)
    return ("L" if "L" in flags else "N"), flags


def sysc_line(name: str, listing: Listing, threshold: Optional[int] = None) -> Optional[str]:
    """Ligne de systems_cache.dat pour une console, ou None si elle n'a aucune image de jeu (comme build_systems_cache())."""
    t = sysc_type(listing)
    if not t:
        return None
    slow, buckets = sysc_flags(listing, slow_threshold() if threshold is None else threshold)
    return f"{t} {name} {slow} {buckets}"


def games_by_idx(listing: Listing) -> Dict[int, List[Tuple[str, int]]]:
    """Index bigramme d'une console pour games_cache.bin -- comme build_cache() (extensions de EXTENSIONS_CACHE, toutes profondeurs)."""
    by_idx: Dict[int, List[Tuple[str, int]]] = {}
    codes = tool.EXTENSIONS_CACHE
    for ext, code in codes.items():
        for rel in sorted(listing):
            fn = rel.rsplit("/", 1)[-1]
            if fn.lower().endswith(ext):
                stem = fn[: len(fn) - len(ext)]
                by_idx.setdefault(tool._calc_bigram_idx(stem), []).append((stem.lower(), code))   # le fichier ecrit est en minuscules (comme _write_cache_binary)
    return by_idx


# ─────────────────────────────────────────────────────────────────────────────
#  Lecture / ecriture des deux caches
# ─────────────────────────────────────────────────────────────────────────────

def parse_sysc(text: str) -> "OrderedDict[str, str]":
    """{nom (casse d'origine) : ligne}. Les lignes illisibles sont ignorees."""
    out: "OrderedDict[str, str]" = OrderedDict()
    for ln in text.splitlines():
        parts = ln.split()
        if len(parts) >= 2:
            out[parts[1]] = ln.strip()
    return out


def render_sysc(lines: "OrderedDict[str, str]") -> str:
    """Meme ordre que build_systems_cache() : tri sur le nom en minuscules."""
    return "".join(lines[k] + "\n" for k in sorted(lines, key=lambda s: s.lower()))


def parse_games(b: bytes) -> "OrderedDict[str, Dict[int, List[Tuple[str, int]]]]":
    """Relit un games_cache.bin (format de _write_cache_binary). Leve ValueError si le fichier est incoherent."""
    nb = tool.NB_IDX
    if len(b) < 4:
        raise ValueError("games_cache.bin : fichier trop court")
    n = struct.unpack_from("<I", b, 0)[0]
    if n > 5000 or 4 + n * 36 > len(b):
        raise ValueError("games_cache.bin : en-tete incoherent")
    heads = []
    for i in range(n):
        raw = b[4 + i * 36: 4 + i * 36 + 32]
        off = struct.unpack_from("<I", b, 4 + i * 36 + 32)[0]
        heads.append((raw.split(b"\x00", 1)[0].decode("utf-8", "replace"), off))
    offs = sorted(set(o for _n, o in heads)) + [len(b)]
    out: "OrderedDict[str, Dict[int, List[Tuple[str, int]]]]" = OrderedDict()
    for name, off in heads:
        if off + nb * 4 > len(b):
            raise ValueError(f"games_cache.bin : table de {name} hors du fichier")
        nxt = next((o for o in offs if o > off), len(b))
        table = struct.unpack_from("<%dI" % nb, b, off)
        starts = sorted(set(t for t in table if t))
        by_idx: Dict[int, List[Tuple[str, int]]] = {}
        for li, st in enumerate(table):
            if not st:
                continue
            end = next((s for s in starts if s > st), nxt)
            pos, recs = st, []
            while pos < end:
                code = b[pos]
                z = b.index(b"\x00", pos + 1, end + 1)
                recs.append((b[pos + 1: z].decode("utf-8", "replace"), code))
                pos = z + 1
            by_idx[li] = recs
        out[name] = by_idx
    return out


def render_games(data: "OrderedDict[str, Dict[int, List[Tuple[str, int]]]]", tmp: Path) -> bytes:
    """Octets d'un games_cache.bin : on reutilise l'ecrivain du toolkit (une seule definition du format)."""
    import contextlib
    import io
    try:
        Path(tmp).unlink()
    except OSError:
        pass
    with contextlib.redirect_stdout(io.StringIO()):
        tool._write_cache_binary(data, tmp, lower=False)   # noms deja en minuscules (games_by_idx) ou relus du cache : ne pas les retoucher
    if not Path(tmp).is_file():      # aucune console : le toolkit n'ecrit alors AUCUN fichier (comme build_cache) -> pas de games_cache.bin
        return b""
    b = Path(tmp).read_bytes()
    try:
        Path(tmp).unlink()
    except OSError:
        pass
    return b


def count_games(by_idx) -> int:
    return sum(len(v) for v in by_idx.values())


# ─────────────────────────────────────────────────────────────────────────────
#  Cibles
# ─────────────────────────────────────────────────────────────────────────────

class LocalTarget:
    """Une carte microSD (ou un dossier de travail) : <racine>/systems/..., <racine>/systems_cache.dat, <racine>/games_cache.bin."""
    kind = "local"

    def __init__(self, root):
        self.root = Path(root)

    def label(self) -> str:
        return str(self.root)

    def exists(self) -> bool:
        return (self.root / "systems").is_dir()

    def read(self, rel: str) -> Optional[bytes]:
        p = self.root / rel
        return p.read_bytes() if p.is_file() else None

    def write(self, rel: str, data: bytes, backup: bool = True) -> None:
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        if backup and p.is_file():
            shutil.copy2(p, p.with_name(p.name + ".bak"))
        part = p.with_name(p.name + ".part")
        part.write_bytes(data)
        os.replace(part, p)

    def delete(self, rel: str, backup: bool = True) -> None:
        p = self.root / rel
        if p.is_file():
            if backup:
                shutil.copy2(p, p.with_name(p.name + ".bak"))
            p.unlink()

    def systems(self) -> List[str]:
        base = self.root / "systems"
        if not base.is_dir():
            return []
        return sorted(d.name for d in base.iterdir() if d.is_dir() and d.name.lower() != "_defaults")

    def has_defaults(self) -> bool:
        return (self.root / "systems" / "_defaults").is_dir()

    def listing_all(self, names: Optional[List[str]] = None) -> Dict[str, Listing]:
        res: Dict[str, Listing] = {}
        for name in (names if names is not None else self.systems()):
            base = self.root / "systems" / name
            out: Listing = []
            if base.is_dir():
                for r, _d, files in os.walk(base):
                    rr = Path(r).relative_to(base).as_posix()
                    for f in files:
                        out.append(f if rr == "." else f"{rr}/{f}")
            res[name] = out
        return res

    def copy_from(self, work_systems: Path, names: List[str], log=None, progress=None, cancelled=lambda: False, policy: str = "replace") -> int:
        """Copie les dossiers des consoles de <work_systems>/<nom> vers <racine>/systems/<nom> (fusion). policy « replace » : remplace les fichiers de meme nom ;
        « missing » : ne copie pas un jeu dont le radical existe deja sur la cible (aucun fichier existant n'est touche)."""
        n = 0
        names = list(names)
        for i, name in enumerate(names):
            if cancelled():
                break
            src = Path(work_systems) / name
            if not src.is_dir():
                continue
            dst = self.root / "systems" / name
            have = stems_of(self.listing_all([name]).get(name, [])) if policy == "missing" else set()
            for r, _d, files in os.walk(src):
                rel = Path(r).relative_to(src)
                for f in files:
                    if have and file_stem(f) in have:
                        continue
                    (dst / rel).mkdir(parents=True, exist_ok=True)
                    shutil.copy2(Path(r) / f, dst / rel / f)
                    n += 1
            if progress:
                progress(i + 1, len(names))
            if log:
                log(f"  {name} : copie terminee")
        return n

    def copy_absent(self, work_systems: Path, rel_dir: str, exclude=(), log=None) -> int:
        """Copie <work_systems>/<rel_dir> vers <racine>/systems/<rel_dir> en n'ECRASANT JAMAIS : un fichier deja present (meme chemin, casse ignoree) est laisse tel quel.
        exclude : noms de fichiers a ne jamais copier (ex. default.raw565, l'image de secours personnalisable)."""
        src = Path(work_systems) / rel_dir
        if not src.is_dir():
            return 0
        dst = self.root / "systems" / rel_dir
        have = {p.relative_to(dst).as_posix().lower() for p in dst.rglob("*") if p.is_file()} if dst.is_dir() else set()
        ex = {e.lower() for e in exclude}
        n = 0
        for r, _d, files in os.walk(src):
            rel = Path(r).relative_to(src)
            for f in files:
                key = (rel / f).as_posix().lower()
                if f.lower() in ex or key in have:
                    continue
                (dst / rel).mkdir(parents=True, exist_ok=True)
                shutil.copy2(Path(r) / f, dst / rel / f)
                n += 1
        return n

    def remove_system_dir(self, name: str) -> int:
        d = self.root / "systems" / name
        if not d.is_dir():
            return 0
        n = sum(len(f) for _r, _d, f in os.walk(d))
        shutil.rmtree(d)
        return n


class PiTarget:
    """Le contenu du Raspberry Pi (<remote_root>/systems/..., caches a la racine) : SFTP + une commande find. `c` = client SSH paramiko deja ouvert."""
    kind = "pi"

    def __init__(self, c, remote_root: str = "/opt/recalboxdmd/sd", pi_module=None):
        self.c = c
        self.root = remote_root.rstrip("/")
        if pi_module is None:
            import RecalBoxDMD_pi as pi_module   # noqa: N813
        self.pi = pi_module
        self._sftp = None

    def label(self) -> str:
        return f"Raspberry Pi : {self.root}"

    def sftp(self):
        if self._sftp is None:
            self._sftp = self.c.open_sftp()
        return self._sftp

    def close(self) -> None:
        if self._sftp is not None:
            try:
                self._sftp.close()
            except Exception:   # noqa: BLE001
                pass
            self._sftp = None

    def _run(self, cmd: str, timeout: float = 120.0) -> str:
        _code, out = self.pi.run_remote(self.c, cmd, None, timeout=timeout)
        return out

    def exists(self) -> bool:
        return "YES" in self._run(f'[ -d "{self.root}/systems" ] && echo YES || echo NO', 30)

    def read(self, rel: str) -> Optional[bytes]:
        try:
            with self.sftp().open(f"{self.root}/{rel}", "rb") as f:
                return f.read()
        except IOError:
            return None

    def write(self, rel: str, data: bytes, backup: bool = True) -> None:
        r = f"{self.root}/{rel}"
        sf = self.sftp()
        self.pi._sftp_mkdirs(sf, r.rsplit("/", 1)[0])
        if backup:
            try:
                sf.stat(r)
                self._run(f'cp -p "{r}" "{r}.bak"', 60)
            except IOError:
                pass
        part = r + ".part"
        with sf.open(part, "wb") as f:
            f.write(data)
        sf.posix_rename(part, r)

    def delete(self, rel: str, backup: bool = True) -> None:
        r = f"{self.root}/{rel}"
        if backup:
            self._run(f'[ -f "{r}" ] && cp -p "{r}" "{r}.bak"; true', 60)
        self._run(f'rm -f "{r}"', 60)

    def systems(self) -> List[str]:
        out = self._run(f'ls -1 "{self.root}/systems" 2>/dev/null', 60)
        res = []
        for ln in out.splitlines():
            ln = ln.strip()
            if ln and ln.lower() != "_defaults" and not ln.startswith("["):
                res.append(ln)
        # ne garde que les dossiers
        dirs = self._run(f'cd "{self.root}/systems" 2>/dev/null && for d in */; do echo "${{d%/}}"; done', 60).split()
        return sorted(x for x in res if x in set(dirs))

    def has_defaults(self) -> bool:
        return "YES" in self._run(f'[ -d "{self.root}/systems/_defaults" ] && echo YES || echo NO', 30)

    def listing_all(self, names: Optional[List[str]] = None) -> Dict[str, Listing]:
        res: Dict[str, Listing] = {}
        which = names if names is not None else self.systems()
        for name in which:
            out = self._run(f'find "{self.root}/systems/{name}" -type f -printf "%P\\n" 2>/dev/null', 600)
            res[name] = [ln for ln in out.splitlines() if ln and not ln.startswith("[")]
        return res

    def copy_from(self, work_systems: Path, names: List[str], log=None, progress=None, cancelled=lambda: False, policy: str = "replace") -> int:
        sf = self.sftp()
        n = 0
        made = set()
        names = list(names)
        for i, name in enumerate(names):
            if cancelled():
                break
            src = Path(work_systems) / name
            have = stems_of(self.listing_all([name]).get(name, [])) if policy == "missing" else set()
            for r, _d, files in os.walk(src):
                rel = Path(r).relative_to(src).as_posix()
                for f in files:
                    if have and file_stem(f) in have:
                        continue
                    full = Path(r) / f
                    rr = f"{self.root}/systems/{name}" + ("" if rel == "." else f"/{rel}")
                    if rr not in made:
                        self.pi._sftp_mkdirs(sf, rr)
                        made.add(rr)
                    dst = f"{rr}/{f}"
                    st = full.stat()
                    try:
                        rs = sf.stat(dst)
                        if rs.st_size == st.st_size and abs(int(rs.st_mtime) - int(st.st_mtime)) <= 2:
                            continue
                    except IOError:
                        pass
                    sf.put(str(full), dst + ".part")
                    try:
                        sf.utime(dst + ".part", (int(st.st_atime), int(st.st_mtime)))
                    except IOError:
                        pass
                    sf.posix_rename(dst + ".part", dst)
                    n += 1
            if progress:
                progress(i + 1, len(names))
            if log:
                log(f"  {name} : envoye")
        return n

    def copy_absent(self, work_systems: Path, rel_dir: str, exclude=(), log=None) -> int:
        """Comme LocalTarget.copy_absent : copie sans JAMAIS ecraser (fichier deja present = laisse tel quel)."""
        src = Path(work_systems) / rel_dir
        if not src.is_dir():
            return 0
        sf = self.sftp()
        base = f"{self.root}/systems/{rel_dir}"
        out = self._run(f'find "{base}" -type f -printf "%P\\n" 2>/dev/null', 600)
        have = {ln.lower() for ln in out.splitlines() if ln and not ln.startswith("[")}
        ex = {e.lower() for e in exclude}
        n = 0
        made = set()
        for r, _d, files in os.walk(src):
            rel = Path(r).relative_to(src).as_posix()
            for f in files:
                key = (f if rel == "." else f"{rel}/{f}").lower()
                if f.lower() in ex or key in have:
                    continue
                rr = base + ("" if rel == "." else f"/{rel}")
                if rr not in made:
                    self.pi._sftp_mkdirs(sf, rr)
                    made.add(rr)
                dst = f"{rr}/{f}"
                sf.put(str(Path(r) / f), dst + ".part")
                sf.posix_rename(dst + ".part", dst)
                n += 1
        return n

    def remove_system_dir(self, name: str) -> int:
        d = f"{self.root}/systems/{name}"
        cnt = self._run(f'find "{d}" -type f 2>/dev/null | wc -l', 120).strip().split()[-1:] or ["0"]
        self._run(f'rm -rf "{d}"', 600)
        try:
            return int(cnt[0])
        except ValueError:
            return 0


# ─────────────────────────────────────────────────────────────────────────────
#  Etat des caches d'une cible, controle, mise en coherence
# ─────────────────────────────────────────────────────────────────────────────

class CacheState:
    def __init__(self, target):
        self.target = target
        raw = target.read(SYSC)
        self.sysc_present = raw is not None
        self.sysc: "OrderedDict[str, str]" = parse_sysc(raw.decode("utf-8", "replace")) if raw is not None else OrderedDict()
        rawg = target.read(GAMES)
        self.games_present = rawg is not None
        self.games_error = ""
        self.games: "OrderedDict[str, Dict[int, List[Tuple[str, int]]]]" = OrderedDict()
        if rawg is not None:
            try:
                self.games = parse_games(rawg)
            except (ValueError, struct.error, IndexError) as e:
                self.games_error = str(e)
        # etat d'ORIGINE : sert a verifier, apres ecriture, que les consoles non concernees n'ont pas change d'un octet de contenu
        self.orig_sysc = dict(self.sysc)
        self.orig_games = dict(self.games)


def _norm(names) -> Dict[str, str]:
    return {n.lower(): n for n in names}


def reconcile_plan(target, deep: bool = True, state: Optional[CacheState] = None, listings: Optional[Dict[str, Listing]] = None,
                   threshold: Optional[int] = None) -> dict:
    """Compare les consoles presentes sur la cible et les deux caches (lecture seule). Renvoie un plan :
       disk (consoles avec images), empty (dossiers sans image), sysc_add / sysc_remove / sysc_refresh, games_add / games_remove / games_refresh,
       files_missing (caches absents), games_error, ok (rien a faire)."""
    st = state or CacheState(target)
    thr = slow_threshold() if threshold is None else threshold
    lst = listings if listings is not None else target.listing_all()
    disk = {n: l for n, l in lst.items() if sysc_type(l)}
    empty = sorted(n for n, l in lst.items() if not sysc_type(l))
    dn = _norm(disk)
    sn = _norm(st.sysc)
    gn = _norm(st.games)
    plan = {
        "disk": sorted(disk), "empty": empty,
        "files_missing": [f for f, p in ((SYSC, st.sysc_present), (GAMES, st.games_present)) if not p and not (f == GAMES and not disk)],
        "games_error": st.games_error,
        "sysc_add": sorted(dn[k] for k in dn if k not in sn),
        # « default » est une entree virtuelle (image de _defaults) : jamais orpheline
        "sysc_remove": sorted(sn[k] for k in sn if k not in dn and k != "default"),
        "sysc_refresh": [], "games_add": sorted(dn[k] for k in dn if k not in gn) if (st.games_present and not st.games_error) else sorted(disk),
        "games_remove": sorted(gn[k] for k in gn if k not in dn), "games_refresh": [],
    }
    if deep:
        for k in dn:
            name = dn[k]
            if k in sn:
                want = sysc_line(name, disk[name], thr)
                if want and want != st.sysc[sn[k]]:
                    plan["sysc_refresh"].append(name)
            if k in gn and not st.games_error:
                if count_games(games_by_idx(disk[name])) != count_games(st.games[gn[k]]):
                    plan["games_refresh"].append(name)
    plan["ok"] = not any(plan[x] for x in ("files_missing", "sysc_add", "sysc_remove", "sysc_refresh", "games_add", "games_remove", "games_refresh")) and not plan["games_error"]
    return plan


def _write_caches(target, st: CacheState, touched: List[str], backup: bool = True, log=None) -> None:
    """Ecrit les deux caches (atomique, sauvegarde .bak) puis RELIT : les consoles non touchees doivent etre identiques, sinon on restaure."""
    old_sysc_lines = st.orig_sysc
    old_games = st.orig_games
    sysc_text = render_sysc(st.sysc)
    target.write(SYSC, sysc_text.encode("utf-8"), backup)
    tmp = Path(os.environ.get("TEMP", ".")) / "rbdmd_games_cache.part"
    gbytes = render_games(st.games, tmp)
    if gbytes:
        target.write(GAMES, gbytes, backup)
    else:
        target.delete(GAMES, backup)      # plus aucune console avec images : pas de games_cache.bin (etat deja connu du firmware)
    t = {x.lower() for x in touched}
    chk_s = parse_sysc((target.read(SYSC) or b"").decode("utf-8", "replace"))
    rg = target.read(GAMES)
    chk_g = parse_games(rg) if rg else {}
    bad = [k for k, v in old_sysc_lines.items() if k.lower() not in t and chk_s.get(k) != v]
    bad += [k for k, v in old_games.items() if k.lower() not in t and chk_g.get(k) != v]
    if bad:
        if backup:
            for rel in (SYSC, GAMES):
                bk = target.read(rel + ".bak")
                if bk is not None:
                    target.write(rel, bk, False)
        raise RuntimeError("verification : consoles non concernees modifiees (" + ", ".join(sorted(set(bad))[:5]) + ") : caches restaures")
    if log:
        log(f"  caches ecrits et verifies ({len(st.sysc)} console(s) dans systems_cache.dat, {len(st.games)} dans games_cache.bin)")


def _refresh_system(st: CacheState, name: str, listing: Listing, thr: int) -> None:
    line = sysc_line(name, listing, thr)
    for k in [k for k in st.sysc if k.lower() == name.lower()]:
        del st.sysc[k]
    for k in [k for k in st.games if k.lower() == name.lower()]:
        del st.games[k]
    if line:
        st.sysc[name] = line
    by = games_by_idx(listing)
    if by:
        st.games[name] = by


def update_systems(target, names: List[str], work_systems: Optional[Path] = None, log=None, progress=None, cancelled=lambda: False,
                   dry_run: bool = False, threshold: Optional[int] = None, policy: str = "replace") -> dict:
    """AJOUT / MISE A JOUR de consoles : copie leurs dossiers (work_systems/<nom>) sur la cible puis met a jour les deux caches pour ces seules consoles.
    dry_run : ne copie ni n'ecrit rien, renvoie ce qui serait fait. policy : « replace » (defaut) ou « missing » (jamais de fichier existant touche)."""
    log = log or (lambda m: None)
    thr = slow_threshold() if threshold is None else threshold
    st = CacheState(target)
    if st.games_error:
        raise RuntimeError("games_cache.bin illisible (" + st.games_error + ") : lancez d'abord le Mode 23 (nettoyage) ou le Mode 6.")
    res = {"copied": 0, "updated": [], "added": [], "skipped": []}
    names = list(names)
    if not dry_run and work_systems is not None:
        res["copied"] = target.copy_from(Path(work_systems), names, log, progress, cancelled, policy)
    if cancelled():
        return res
    lst = target.listing_all(names)
    for name in names:
        listing = lst.get(name, [])
        if not sysc_type(listing):
            res["skipped"].append(name)
            continue
        (res["updated"] if any(k.lower() == name.lower() for k in st.sysc) else res["added"]).append(name)
        if not dry_run:
            _refresh_system(st, name, listing, thr)
    if not dry_run and (res["updated"] or res["added"]):
        _write_caches(target, st, res["updated"] + res["added"], True, log)
    return res


def remove_systems(target, names: List[str], delete_files: bool = False, log=None, dry_run: bool = False) -> dict:
    """RETRAIT de consoles des deux caches ; delete_files : supprime aussi leur dossier sur la cible (irreversible)."""
    log = log or (lambda m: None)
    st = CacheState(target)
    if st.games_error:
        raise RuntimeError("games_cache.bin illisible (" + st.games_error + ") : lancez d'abord le Mode 23 (nettoyage) ou le Mode 6.")
    res = {"removed": [], "absent": [], "files_deleted": 0}
    for name in names:
        ks = [k for k in st.sysc if k.lower() == name.lower()]
        kg = [k for k in st.games if k.lower() == name.lower()]
        if not ks and not kg:
            res["absent"].append(name)
            continue
        res["removed"].append(name)
        if not dry_run:
            for k in ks:
                del st.sysc[k]
            for k in kg:
                del st.games[k]
    if not dry_run:
        if res["removed"]:
            _write_caches(target, st, res["removed"], True, log)
        if delete_files:
            for name in names:
                res["files_deleted"] += target.remove_system_dir(name)
    return res


def reconcile(target, fix: bool = True, deep: bool = True, log=None, threshold: Optional[int] = None) -> dict:
    """Mode 23 : met les caches en accord avec le contenu reel de la cible (suppression « sauvage » de consoles, ajouts a la main...)."""
    log = log or (lambda m: None)
    thr = slow_threshold() if threshold is None else threshold
    st = CacheState(target)
    lst = target.listing_all()
    plan = reconcile_plan(target, deep, st, lst, thr)
    if not fix or plan["ok"]:
        return plan
    if st.games_error:
        st.games = OrderedDict()          # illisible : on le reconstruit entierement depuis le disque
    changed = []
    for name in plan["sysc_remove"]:
        for k in [k for k in st.sysc if k.lower() == name.lower()]:
            del st.sysc[k]
        changed.append(name)
    for name in plan["games_remove"]:
        for k in [k for k in st.games if k.lower() == name.lower()]:
            del st.games[k]
        changed.append(name)
    todo = sorted(set(plan["sysc_add"] + plan["sysc_refresh"] + plan["games_add"] + plan["games_refresh"]))
    for name in todo:
        _refresh_system(st, name, lst[name], thr)
        changed.append(name)
    _write_caches(target, st, changed, True, log)
    return plan
