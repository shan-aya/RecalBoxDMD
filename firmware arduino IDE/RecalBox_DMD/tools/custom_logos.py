"""Logos de jeux PERSONNALISES (2026-10-28) : importer une image, la controler, la convertir au format de la dalle et la rejouer apres tout ecrasement.

Pourquoi : un logo faux/manquant ne se corrigeait qu'en retouchant le scrape puis en relancant les Modes 1/8 ; aucune retouche manuelle ne survivait a un
nouveau scrape destructeur. Ici chaque remplacement est consigne dans UN SEUL fichier `custom/logos.json` a la racine de la SD (FAT32 : un petit fichier par
logo gaspillerait un cluster de 4-32 Ko chacun ; le PNG 128x32 est donc integre en base64, ~1-2 Ko par entree) et dans un miroir sur le PC
(%APPDATA%\\RecalBoxDMD\\custom\\logos.json, jamais dans Temp que Windows vide). `apply_store()` reecrit les .raw565 voulus : absents, ecrases par un nouveau
scrape, ou remplaces par un Mode 8 qui saute les fichiers de meme taille (tous les .raw565 font 8192 octets).

Cle d'une entree = `<systeme>/<stem>` ou stem = nom de fichier ROM sans extension, espaces supprimes, `\\/:*?"<>|` -> `_` : meme regle que marquee.sh, le
firmware et `sanitize_filename()` du toolkit. Cible = `systems/<systeme>/<Lettre|#>/<stem>.raw565`.

Module sans Tk : testable seul (test_custom_logos.py). Le moteur de conversion (`_fit_logo_rgb`) et le cache bigramme (`build_cache`) viennent du toolkit,
importes a l'usage. Dependances : Pillow + numpy.
"""
import base64
import hashlib
import io
import json
import os
import re
from datetime import datetime
from pathlib import Path

W, H = 128, 32
RAW_SIZE = W * H * 2
STORE_VERSION = 1
STORE_REL = Path("custom") / "logos.json"
MODES = ("pixel", "fit", "fill", "crop")
# jeu de noms de systeme Recalbox : lettres/chiffres/_/- (le `custom` du JSON peut venir d'un paquet partage : rien d'autre ne doit atteindre le disque)
_SYSTEM_RE = re.compile(r"^[A-Za-z0-9_-]+$")
# un logo est « presque noir » si rien n'est allume au-dessus de ce seuil de luminance, ou si moins de 1 % des LED le sont
DARK_MAX_LUMA = 60
DARK_LIT_LUMA = 24
DARK_LIT_SHARE = 0.01


def _tool():
    import RecalBoxDMD_tool as tool
    return tool


# --------------------------------------------------------------------------- cles / chemins
def rom_basename(rom: str) -> str:
    """Dernier composant d'un chemin de ROM, / ou \\ : pas de pathlib (sous Windows « a:b.zip » y devient lecteur « a: » + « b.zip »)."""
    return re.split(r"[\\/]", str(rom))[-1]


def stem_for_rom(rom: str) -> str:
    """Nom de fichier du visuel d'une ROM : exactement `basename | sed 's/\\.[^.]*$//; s/ //g'` de marquee.sh, puis sanitize_filename() du toolkit."""
    return _tool().sanitize_filename(re.sub(r"\.[^.]*$", "", rom_basename(rom)))


def make_key(system: str, rom: str) -> str:
    return f"{system}/{stem_for_rom(rom)}"


def split_key(key: str):
    """(systeme, stem) d'une cle, ou ValueError : refuse tout ce qui pourrait sortir de systems/<systeme>/ (« .. », separateurs, _defaults)."""
    if not isinstance(key, str) or key.count("/") != 1:
        raise ValueError(f"cle invalide : {key!r}")
    system, stem = key.split("/")
    if not _SYSTEM_RE.match(system) or system.lower() == "_defaults":
        raise ValueError(f"systeme invalide : {system!r}")
    if not stem or set(stem) <= {"."} or any(c in stem for c in '\\/:*?"<>|\x00') or stem != stem.strip():
        raise ValueError(f"nom de jeu invalide : {stem!r}")
    return system, stem


def target_path(sd_root, key: str) -> Path:
    system, stem = split_key(key)
    bucket = _tool()._bucket_letter_for_stem(stem)
    return Path(sd_root) / "systems" / system / bucket / f"{stem}.raw565"


def store_path(sd_root) -> Path:
    return Path(sd_root) / STORE_REL


def mirror_path() -> Path:
    base = os.environ.get("APPDATA") or str(Path.home())
    return Path(base) / "RecalBoxDMD" / "custom" / "logos.json"


# --------------------------------------------------------------------------- conversion
def rgb_to_raw565(img_rgb) -> bytes:
    """Image RGB 128x32 -> 8192 octets RGB565 petit-boutiste, ligne par ligne (meme encodage que le toolkit)."""
    import numpy as np

    if img_rgb.size != (W, H):
        raise ValueError(f"taille {img_rgb.size}, {W}x{H} attendu")
    a = np.asarray(img_rgb.convert("RGB"), dtype=np.uint16)
    v = ((a[..., 0] & 0xF8) << 8) | ((a[..., 1] & 0xFC) << 3) | (a[..., 2] >> 3)
    return v.astype("<u2").tobytes()


def _flatten(img_rgba, bg):
    from PIL import Image

    base = Image.new("RGBA", img_rgba.size, (*bg, 255))
    base.alpha_composite(img_rgba)
    return base


def render(img_rgba, mode: str = "pixel", bg=(0, 0, 0)):
    """Image RGBA quelconque -> RGB 128x32.
    pixel : moteur du toolkit (echelle entiere, NEAREST/BOX, fidele a l'original ; letterbox noir) ;
    fit : tient en entier (LANCZOS, bandes de la couleur de fond) ; fill : etire aux 128x32 ; crop : remplit la dalle et rogne le surplus."""
    from PIL import Image, ImageOps

    if mode not in MODES:
        raise ValueError(f"mode inconnu : {mode!r}")
    flat = _flatten(img_rgba.convert("RGBA"), bg)
    if mode == "pixel":
        return _tool()._fit_logo_rgb(flat)
    rgb = flat.convert("RGB")
    if mode == "fill":
        return rgb.resize((W, H), Image.LANCZOS)
    if mode == "crop":
        return ImageOps.fit(rgb, (W, H), Image.LANCZOS)
    ratio = min(W / rgb.width, H / rgb.height)
    small = rgb.resize((max(1, round(rgb.width * ratio)), max(1, round(rgb.height * ratio))), Image.LANCZOS)
    canvas = Image.new("RGB", (W, H), bg)
    canvas.paste(small, ((W - small.width) // 2, (H - small.height) // 2))
    return canvas


def analyze(src_rgba, out_rgb) -> dict:
    """Controles affiches avant validation. `warnings` = codes (le texte est a la charge de l'interface) :
    dark (presque noir sur la dalle), transparent (aplati sur le fond choisi), upscaled (source plus petite que la dalle), narrow (ratio tres eloigne de 4:1)."""
    import numpy as np

    out = np.asarray(out_rgb.convert("L"), dtype=np.float32)
    lit = float((out > DARK_LIT_LUMA).mean())
    max_luma = float(out.max())
    sw, sh = src_rgba.size
    alpha_min = int(np.asarray(src_rgba.getchannel("A")).min()) if "A" in src_rgba.getbands() else 255
    warnings = []
    if max_luma < DARK_MAX_LUMA or lit < DARK_LIT_SHARE:
        warnings.append("dark")
    if alpha_min < 255:
        warnings.append("transparent")
    if sw < W and sh < H:
        warnings.append("upscaled")
    if sw / sh > 12 or sw / sh < 1.2:
        warnings.append("narrow")
    return {"src_size": (sw, sh), "ratio": round(sw / sh, 3), "lit_share": round(lit, 4), "max_luma": round(max_luma, 1), "warnings": warnings}


def make_item(system: str, rom: str, src_path, name: str = "", mode: str = "pixel", bg=(0, 0, 0)):
    """Image sur disque -> (entree du store, rapport d'analyse, apercu RGB 128x32). Une image animee donne sa premiere image."""
    key = make_key(system, rom)
    split_key(key)
    tool = _tool()
    with tool._open_image_tolerant(Path(src_path)) as im:
        try:
            im.seek(0)
        except EOFError:
            pass
        src = im.convert("RGBA")
    out = render(src, mode, tuple(bg))
    report = analyze(src, out)
    buf = io.BytesIO()
    out.save(buf, "PNG", optimize=True)
    item = {
        "key": key,
        "rom": rom_basename(rom),
        "name": name or re.sub(r"\.[^.]*$", "", rom_basename(rom)),
        "mode": mode,
        "bg": "#%02x%02x%02x" % tuple(bg),
        "png_b64": base64.b64encode(buf.getvalue()).decode("ascii"),
        "sha1": hashlib.sha1(rgb_to_raw565(out)).hexdigest(),
        "src": Path(str(src_path)).name,
        "date": datetime.now().isoformat(timespec="seconds"),
    }
    return item, report, out


def item_raw(item: dict) -> bytes:
    """Octets raw565 d'une entree, reconstruits depuis son PNG ; ValueError si l'empreinte ne correspond plus (entree alteree)."""
    from PIL import Image

    with Image.open(io.BytesIO(base64.b64decode(item["png_b64"]))) as im:
        raw = rgb_to_raw565(im.convert("RGB"))
    if item.get("sha1") and hashlib.sha1(raw).hexdigest() != item["sha1"]:
        raise ValueError(f"empreinte differente pour {item.get('key')}")
    return raw


# --------------------------------------------------------------------------- store JSON
def new_store() -> dict:
    return {"version": STORE_VERSION, "panel": [W, H], "items": []}


def load_store(path) -> dict:
    """Store absent -> store vide. Store illisible -> ValueError : on ne l'ecrase JAMAIS en silence (il contient le travail de l'utilisateur)."""
    p = Path(path)
    if not p.exists():
        return new_store()
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        raise ValueError(f"{p} illisible : {e}") from None
    if not isinstance(data, dict) or not isinstance(data.get("items"), list):
        raise ValueError(f"{p} : structure inattendue")
    if data.get("version", 0) > STORE_VERSION:
        raise ValueError(f"{p} : version {data.get('version')} plus recente que ce toolkit")
    data.setdefault("version", STORE_VERSION)
    data.setdefault("panel", [W, H])
    return data


def _atomic_write(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    part = path.with_name(path.name + ".part")
    with open(part, "wb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    os.replace(part, path)


def save_store(path, store: dict) -> None:
    store["items"] = sorted(store["items"], key=lambda it: it["key"].lower())
    _atomic_write(Path(path), json.dumps(store, ensure_ascii=False, indent=1).encode("utf-8"))


def find_item(store: dict, key: str):
    for it in store["items"]:
        if it.get("key", "").lower() == key.lower():
            return it
    return None


def put_item(store: dict, item: dict) -> list:
    """Ajoute ou remplace une entree. Garde UNE version precedente (`prev`) pour annuler. Renvoie des codes d'avertissement :
    collision = une autre ROM (autre nom de fichier) donne la meme cle une fois les espaces retires."""
    warnings = []
    old = find_item(store, item["key"])
    if old is not None:
        if old.get("rom") and old["rom"] != item["rom"]:
            warnings.append("collision")
        item["prev"] = {k: old[k] for k in ("png_b64", "sha1", "date", "mode", "bg", "src") if k in old}
        store["items"].remove(old)
    store["items"].append(item)
    return warnings


def remove_item(store: dict, key: str) -> bool:
    it = find_item(store, key)
    if it is None:
        return False
    store["items"].remove(it)
    return True


def merge_stores(a: dict, b: dict) -> dict:
    """Fusion par cle, l'entree la plus RECENTE gagne (egalite : a). Une suppression faite d'un seul cote reapparait : l'interface ecrit toujours les deux."""
    out = new_store()
    best = {}
    for it in a["items"] + b["items"]:
        k = it["key"].lower()
        if k not in best or it.get("date", "") > best[k].get("date", ""):
            best[k] = it
    out["items"] = list(best.values())
    return out


def sync_stores(sd_root) -> dict:
    """Fusionne le store de la SD et le miroir PC, ecrit le resultat des deux cotes (si la SD n'est pas disponible, seul le miroir l'est)."""
    sd_p, mir_p = store_path(sd_root), mirror_path()
    merged = merge_stores(load_store(sd_p), load_store(mir_p))
    save_store(mir_p, merged)
    if Path(sd_root).is_dir():
        save_store(sd_p, merged)
    return merged


# --------------------------------------------------------------------------- application sur la SD
def _cache_lacks(sd: Path, pairs) -> bool:
    """True si games_cache.bin existe et ne liste pas l'un des (systeme, stem) : le firmware ecarte alors ce jeu sans lire la SD. Pas de cache = rien a
    contourner (False). Cache illisible = True (on reconstruit). Format : voir _write_cache_binary() du toolkit (entete u32 + 36 o/systeme, table de
    NB_IDX u32 par systeme, listes [type][nom minuscule]\\0 delimitees par l'offset non nul suivant)."""
    import struct

    try:
        data = (sd / "games_cache.bin").read_bytes()
    except OSError:
        return False
    tool = _tool()
    try:
        total = struct.unpack_from("<I", data, 0)[0]
        blocks = {}
        starts = []
        for i in range(total):
            base = 4 + i * 36
            name = data[base:base + 32].split(b"\0", 1)[0].decode("utf-8", "replace")
            off = struct.unpack_from("<I", data, base + 32)[0]
            blocks[name] = off
            starts.append(off)
        starts.sort()
        for system, stem in pairs:
            off = blocks.get(system)
            if off is None:
                return True
            table = struct.unpack_from(f"<{tool.NB_IDX}I", data, off)
            start = table[tool._calc_bigram_idx(stem)]
            if not start:
                return True
            nxt = [o for o in table if o > start] + [o for o in starts if o > off] + [len(data)]
            end = min(o for o in nxt if o > start)
            pos, want = start, stem.lower().encode("utf-8")
            found = False
            while pos < end:
                z = data.index(b"\0", pos + 1)
                if data[pos + 1:z] == want:
                    found = True
                    break
                pos = z + 1
            if not found:
                return True
        return False
    except (struct.error, ValueError, IndexError):
        return True


def apply_on_drive(drive_root, log=print):
    """Rejoue les personnalisations sur une SD (appele apres chaque copie du dossier de travail vers la SD, qui ecrase des logos).
    Fusionne le store de la SD et le miroir PC (la plus recente gagne) puis ecrit les .raw565. Ne cree rien si l'utilisateur n'a aucune personnalisation ;
    ne leve jamais : un souci ici ne doit pas faire echouer la copie. Renvoie le rapport d'apply_store(), ou None."""
    try:
        sd = Path(drive_root)
        sd_store, mirror = load_store(store_path(sd)), load_store(mirror_path())
        if not sd_store["items"] and not mirror["items"]:
            return None
        merged = sync_stores(sd)
        log(f"[Logos perso] {len(merged['items'])} personnalisation(s) a reappliquer sur {sd}")
        rep = apply_store(sd, merged, log=log)
        log(f"[Logos perso] reecrits {len(rep['written'])} - deja bons {len(rep['unchanged'])} - orphelins {len(rep['orphans'])} - "
            f"erreurs {len(rep['errors'])} - cache {'reconstruit' if rep['cache'] else 'inchange'}")
        for key, ext in rep["shadows"]:
            log(f"   ⚠ {key} : un fichier {ext} voisin peut masquer le logo personnalise")
        return rep
    except Exception as e:   # noqa: BLE001
        log(f"[Logos perso] reapplication impossible : {e}")
        return None


def apply_store(sd_root, store: dict, keys=None, rebuild_cache: bool = True, log=print) -> dict:
    """Reecrit sur la SD les .raw565 du store qui manquent ou different. keys : limiter a ces cles.
    Rapport : written / unchanged / orphans (systeme absent de la SD) / errors (entree invalide ou alteree) / shadows (fichiers freres que le firmware
    pourrait afficher a la place : .png, .gif, .raw565pack) / cache (games_cache.bin reconstruit).
    games_cache.bin n'est reconstruit que si un jeu SANS visuel en recoit un : le firmware ecarte sans lire la SD un jeu absent du cache."""
    sd = Path(sd_root)
    rep = {"written": [], "unchanged": [], "orphans": [], "errors": [], "shadows": [], "cache": False}
    wanted = {k.lower() for k in keys} if keys is not None else None
    new_files = 0
    present = []
    for it in store["items"]:
        key = it.get("key", "")
        if wanted is not None and key.lower() not in wanted:
            continue
        try:
            system, _stem = split_key(key)
            dst = target_path(sd, key)
            raw = item_raw(it)
        except (ValueError, KeyError, OSError) as e:
            rep["errors"].append((key, str(e)))
            log(f"   ✖ {key} : {e}")
            continue
        if not (sd / "systems" / system).is_dir():
            rep["orphans"].append(key)
            log(f"   ? {key} : systeme absent de la SD")
            continue
        existed = dst.exists()
        if existed and dst.read_bytes() == raw:
            rep["unchanged"].append(key)
        else:
            _atomic_write(dst, raw)
            rep["written"].append(key)
            if not existed:
                new_files += 1
            log(f"   ✔ {key}")
        present.append((system, dst.stem))
        for ext in (".png", ".gif", ".raw565pack"):
            if dst.with_suffix(ext).exists():
                rep["shadows"].append((key, ext))
    # le .raw565 peut deja exister (ecrit par un passage precedent) alors que le games_cache.bin, lui, vient d'etre recopie depuis le dossier de travail
    # et ignore ce jeu : on verifie donc le cache lui-meme, pas seulement les fichiers ecrits
    if rebuild_cache and present and (new_files or _cache_lacks(sd, present)):
        try:
            _tool().build_cache(sd / "systems", sd)
            rep["cache"] = True
        except Exception as e:   # noqa: BLE001
            rep["errors"].append(("games_cache.bin", str(e)))
            log(f"   ✖ games_cache.bin : {e}")
    return rep
