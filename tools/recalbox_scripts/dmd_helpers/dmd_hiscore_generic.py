#!/usr/bin/env python3
# ============================================
# safe-modify — Historique des modifications
# ============================================
# Version actuelle : v11
#
# v11 - 2026-12-31 - safe-modify - "variants" du manifeste : un jeu dont le .hi
#   change de taille selon le coeur (nemesis/gradius : 145 octets MAME, 146
#   FBNeo, 143 dans la description d'origine) est decode selon la taille.
#
# v10 - 2026-12-30 - safe-modify - Un .hi dont TOUS les scores sont a 0 (fichier
#   vide ecrit par l'emulateur) n'affiche plus rien : il masquait la table
#   verifiee (dariusg sur RB1 : cinq lignes "? 0").
#
# v9 - 2026-12-30 - safe-modify - Noms en base-40/base-32 et noms a bitmask
#   (illisibles jusque-la). Rang de depart "first_rank" (le .hi de certains
#   jeux ne contient que les rangs 4+, 21+... affiches a tort comme 1er).
#
# v8 - 2026-12-27 - safe-modify - Champs "int3" : demi-octets reordonnes
#   (nibble_order) et chiffres decales (char_add).
#
# v7 - 2026-12-27 - safe-modify - Champs "int2" du manifeste (hi2txt-xml) :
#   byte-swap, byte-skip, nibble-skip, operations de sortie, score reparti sur
#   2 champs ; noms : byte-skip/byte-swap/nibble-skip/ascii-step. Les champs
#   "int" gardent exactement l'ancien decodage.
#
# v6 - 2026-09-23 - safe-modify - Plus de numero de version MAME en dur
#   (demande utilisateur : "a chaque changement de set il faudra refaire une
#   modification"). Les dossiers saves/mame/mame0NNN/hiscore sont decouverts
#   a l'execution : coeur actif (mame.core de recalbox.conf) d'abord, puis
#   tous les mame0NNN presents du plus recent au plus ancien. Constate sur
#   RB2 : le dossier suit le COEUR (mame0278) et non le romset (mame0288).
#   Anciens coeurs a format "hi/" (mame2003-plus...) inchanges.
#
# v5 - 2026-09-14 - safe-modify - BUG REEL trouve en verifiant a la main le
#   decodage de plusieurs .hi frais issus de la campagne niveau1 mame0278
#   (galaxian/waterski) : `find_hi_file(rom)` ignorait TOTALEMENT
#   l'argument `system` (assigne dans main() mais jamais reutilise) et
#   parcourait HI_SEARCH_PATHS dans un ordre FIXE ou fbneo passe toujours
#   en premier -- des qu'un rom du meme nom existe cote fbneo ET cote mame
#   (confirme 183/413 sur l'etat actuel de la campagne niveau1 mame, ex.
#   galaxian/waterski/avspirit/cavelon/bongo...), le score fbneo (souvent
#   vide/zero) etait TOUJOURS affiche a la place du vrai score mame, quel
#   que soit le core reellement en train de tourner. Le commentaire de
#   build_score_payload() v27 (dmd_score.sh) affirmait a tort que ce
#   mecanisme "sait retrouver le bon .hi quel que soit le core" -- vrai
#   uniquement quand aucune collision de nom n'existe entre les 2 cores.
#   Fix : `find_hi_file(rom, system)` ne cherche plus que dans les chemins
#   du core demande (fbneo seul, ou la famille mame -- toutes generations,
#   `system` commence par "mame") ; si `system` est absent/inconnu, repli
#   sur l'ANCIEN comportement (parcours complet) plutot que de retourner
#   rien, pour ne rien casser d'un appelant qui ne passerait pas ce champ.
#
# v4 - 2026-09-01 - safe-modify - BUG REEL confirme sur materiel (retour
#   utilisateur : navigation turbo -> CPU sature 100% sur tous les coeurs,
#   temperature grimpant a 65C+, ralentissement generalise RB1 (video,
#   MQTT...) proportionnel a la duree de navigation). Cause trouvee par
#   monitoring `top` repete pendant une rafale reelle : ce script est
#   invoque directement par EmulationStation lui-meme (PPID = PID d'ES,
#   confirme par `ps`), a CHAQUE evenement gamelistbrowsing, avec la
#   convention d'arguments `-action gamelistbrowsing -statefile <path>
#   -param <path>` -- JAMAIS concue pour ce fichier (main() attend des
#   positionnels system/rom, convention de dmd_score.sh qui l'appelle
#   correctement en parallele). Consequence : sys.argv[1]="-action",
#   sys.argv[2]="gamelistbrowsing" -- resolve() echoue forcement (pas un
#   vrai rom), MAIS load_manifest() (parse de hiscore_manifest.json, 432Ko)
#   s'execute quand meme AVANT cet echec -- cout complet paye pour rien, a
#   CHAQUE survol de liste, sans la moindre limite de frequence. Pendant
#   une rafale de navigation rapide (dizaines d'evenements/s), ca produit
#   un essaim de dizaines de processus Python concurrents (confirme par
#   `top` : chaque invocation demarre un interprete + parse le manifeste),
#   cause probable dominante de la saturation CPU observee -- independante
#   de marquee.sh/dmd_score.sh (confirme par test d'isolation : meme
#   comportement avec les 2 completement arretes). Fix chirurgical : sortie
#   immediate en tete de main() si le 1er argument commence par "-"
#   (signature exclusive de l'appel natif ES, jamais utilisee par
#   dmd_score.sh) -- AVANT tout parsing de manifeste. Rend les appels ES
#   natifs quasi gratuits (juste le demarrage Python) sans toucher au
#   chemin legitime dmd_score.sh. Origine exacte de cet appel natif ES
#   (hook RecalBox officiel ?) non elucidee -- ce fix protege sans en
#   dependre.
# v3 - 2026-08-23 - safe-modify - decode_int() applique desormais un
#   facteur d'echelle optionnel (`field["scale"]`, defaut 1) apres decodage
#   BCD/binaire. Necessaire pour les jeux qui stockent le score sous forme
#   REDUITE (ex. en milliers, 1 seul octet BCD = 2 chiffres, x1000 pour
#   obtenir le score reel affiche) -- decouvert en verifiant `ikari` contre
#   une vraie capture d'ecran (RetroArch, commande reseau SCREENSHOT) :
#   l'ancienne heuristique statistique (Phase 2) ne testait jamais de champ
#   score aussi etroit (1-2 octets), se rabattait sur un champ 3-4 octets
#   mal aligne qui mordait sur le premier octet du NOM adjacent (lu comme
#   un chiffre BCD parasite) -- explique le motif "suffixe parasite apres
#   un score par ailleurs correct" observe sur plusieurs jeux cette nuit.
#   Nouvel outil `build_entry_from_truth.py` (scratchpad) : construit une
#   entree DIRECTEMENT a partir d'un score+nom verifies a l'ecran (recherche
#   exhaustive score/echelle + localisation du nom + stride par repetition
#   du nom), au lieu de deviner statistiquement puis corriger a posteriori.
#
# v2 - 2026-08-23 - safe-modify - Chemins MAME corriges (voir commentaire
#   HI_SEARCH_PATHS plus bas) + mame0278/mame0274/mame0258/mame2000 ajoutes
#   -- la version precedente ne trouvait AUCUN .hi MAME (chemins jamais
#   verifies en direct, structure reelle decouverte cette nuit en batissant
#   direct_harvest_mame0278.py). Branche par dmd_score.sh v27 (le gate
#   `[ "$sys" = "fbneo" ]` qui bloquait tout jeu MAME avant meme d'atteindre
#   ce script est retire).
#
# v1 - 2026-08-23 - safe-modify - Creation initiale. Phase 1 du chantier
#   hi-score generique MAME/FBNeo (demande utilisateur explicite : projet
#   destine a etre distribue a toute la communaute Recalbox, pas un usage
#   perso -- besoin d'une methode fiable a l'echelle plutot que du RAM
#   live jeu par jeu). Genere a partir de hiscore_manifest.json, lui-meme
#   produit par hi2txt_convert.py (voir ce fichier) a partir du depot
#   communautaire hi2txt-xml (GreatStoneEx/hi2txt-xml, ~3100 jeux
#   documentes, fige depuis fevrier 2022 mais reutilisable tel quel).
#   Valide contre 6 vrais fichiers .hi de jeux FBNeo reellement presents
#   sur la RB de l'utilisateur (afighter/aliens/avsp/bermudat/mslug2/
#   sonicwi2) -- tous decodent des scores/noms plausibles. PAS ENCORE
#   branche dans dmd_score.sh (round_robin()/publish_one_panel()) -- reste
#   un decodeur autonome pour l'instant, appelable en ligne de commande
#   comme dmd_challenge.py.
"""dmd_hiscore_generic.py <system> <rom>

Decode le hi-score d'un jeu via le manifeste hi2txt-xml converti
(hiscore_manifest.json, ~2758 jeux) + le fichier .hi sauvegarde localement
par l'emulateur -- AUCUNE lecture RAM live, uniquement le fichier ecrit a
la fin de partie (voir memoire projet 2026-08-23 : approche retenue pour
la Phase 1 "hi-score generique", plus fiable a l'echelle communautaire que
la RAM live qui demande une recette par jeu construite a la main).

Meme convention de sortie que les autres decodeurs (dmd_challenge.py,
decode_1941_topN() en dur dans dmd_score.sh) : une ligne "rang nom score"
par rang, jointes par "|", silencieux (rien affiche) si le jeu n'est pas
dans le manifeste, si le fichier .hi est absent, ou si la taille ne
correspond pas a la definition attendue (prudence : mieux vaut ne rien
afficher qu'afficher un decodage errone).
"""
import json
import os
import re
import sys
import unicodedata

MANIFEST_PATH = os.path.join(os.path.dirname(__file__), "hiscore_manifest.json")

# Chemins de sauvegarde .hi connus par core -- a completer au fil de l'eau
# si d'autres cores/emulateurs sont utilises.
# v2 (2026-08-23) -- BUG REEL corrige : les chemins MAME d'origine
# ("mame2003-plus/mame2003-plus/...") etaient FAUX (jamais verifies en
# direct) -- vrais chemins confirmes sur materiel cette nuit en construisant
# direct_harvest_mame0278.py : TOUS les cores MAME vivent sous
# "/recalbox/share/saves/mame/<core>/..." (pas "<core>/<core>/"), avec un
# sous-dossier "hiscore" pour les cores recents a plugin Lua (mame0278,
# confirme -- mame0274/mame0258 memes generations, memes plugins, motif
# identique par extrapolation) et "hi" pour les cores plus anciens
# (mame2003-plus confirme via find reel, 31 vrais .hi presents ; 2003/2010/
# 2015/2000 memes generation que 2003-plus, motif identique par
# extrapolation, pas individuellement reverifies). fbneo reste confirme et
# inchange.
FBNEO_HI_SEARCH_PATHS = [
    "/recalbox/share/saves/fbneo/fbneo/{rom}.hi",
]
# v6 -- les dossiers mame0NNN/hiscore ne sont plus listes en dur : voir
# _mame_modern_hi_patterns() (coeur actif de recalbox.conf d'abord, puis tout
# dossier mame0NNN/hiscore present, du plus recent au plus ancien). Cette
# liste ne garde que les anciens coeurs a format "hi/".
MAME_HI_SEARCH_PATHS = [
    "/recalbox/share/saves/mame/mame2003-plus/hi/{rom}.hi",
    "/recalbox/share/saves/mame/mame2010/hi/{rom}.hi",
    "/recalbox/share/saves/mame/mame2015/hi/{rom}.hi",
    "/recalbox/share/saves/mame/mame2003/hi/{rom}.hi",
    "/recalbox/share/saves/mame/mame2000/hi/{rom}.hi",
]
# v5 -- ancienne liste conservee telle quelle comme repli si `system` est
# absent/inconnu (comportement historique, jamais retirer sans casser un
# appelant qui ne passerait pas ce champ).
HI_SEARCH_PATHS = FBNEO_HI_SEARCH_PATHS + MAME_HI_SEARCH_PATHS

MAME_SAVES_ROOT = "/recalbox/share/saves/mame"
RECALBOX_CONF = "/recalbox/share/system/recalbox.conf"
_MAME_MODERN_RE = re.compile(r"^mame0\d{3}$")
# RB11 (GitLab package/libretro-mame, patch hiscore) : .hi dans saves/mame/<version>/hiscore ; mame_old = mame0278, mame_latest = mame0287
_MAME_CORE_ALIASES = {"mame_old": "mame0278", "mame_latest": "mame0287"}


def _active_mame_core():
    """Coeur MAME par defaut de Recalbox (cle mame.core de recalbox.conf,
    ex. "mame0278"), ou None. Le dossier de sauvegarde suit le COEUR, pas le
    romset (verifie sur RB2 le 23/09 : roms mame0288, coeur mame0278, .hi
    ecrits dans saves/mame/mame0278/hiscore)."""
    try:
        with open(RECALBOX_CONF, encoding="utf-8", errors="replace") as f:
            for line in f:
                line = line.strip()
                if line.startswith("mame.core="):
                    core = line.split("=", 1)[1].strip()
                    core = _MAME_CORE_ALIASES.get(core, core)
                    return core if _MAME_MODERN_RE.match(core) else None
    except OSError:
        pass
    return None


def _mame_modern_hi_patterns():
    """v6 -- motifs saves/mame/mame0NNN/hiscore/{rom}.hi sans version en dur :
    coeur actif d'abord, puis tous les autres dossiers mame0NNN presents, du
    plus recent au plus ancien. Un futur coeur (mame0288...) est pris en
    compte sans modifier ce script."""
    try:
        dirs = [d for d in os.listdir(MAME_SAVES_ROOT) if _MAME_MODERN_RE.match(d)]
    except OSError:
        dirs = []

    def _latest_hi(d):
        # dossier ou MAME a ecrit un .hi le plus recemment = coeur reellement
        # utilise (RB1 : pas de mame.core, defaut systemlist mame0258, mais
        # vrais .hi dans mame0278 -- constate le 23/09)
        try:
            return os.path.getmtime(f"{MAME_SAVES_ROOT}/{d}/hiscore")
        except OSError:
            return 0

    dirs.sort(key=lambda d: (_latest_hi(d), d), reverse=True)
    active = _active_mame_core()
    if active:
        dirs = [active] + [d for d in dirs if d != active]
    return [f"{MAME_SAVES_ROOT}/{d}/hiscore/{{rom}}.hi" for d in dirs]


MAX_ENTRIES = 9  # aligne avec dmd_challenge.py (3 pages x 3 lignes)


def find_hi_file(rom, system=None):
    # v5 -- BUG REEL corrige : ne plus parcourir TOUS les cores sans
    # distinction (fbneo toujours prioritaire dans l'ancien ordre fixe,
    # masquait silencieusement un vrai score mame des qu'un rom du meme
    # nom existe aussi cote fbneo -- confirme 183 collisions reelles sur
    # la campagne niveau1 mame0278 du 13-14/09). Restreint la recherche
    # au(x) chemin(s) du core REELLEMENT demande.
    if system == "fbneo":
        paths = FBNEO_HI_SEARCH_PATHS
    elif system and system.startswith("mame"):
        # v7 -- RB11 : deux coeurs (mame_old = mame0278, mame_latest = mame0287), un dossier .hi par version, le coeur
        # peut changer PAR JEU. Parmi les dossiers de version qui ont ce .hi, le plus recemment ECRIT l'emporte
        # (= coeur reellement joue en dernier) ; a egalite (pack identique installe partout) l'ordre de
        # _mame_modern_hi_patterns() decide (coeur par defaut d'abord).
        best, best_m = None, -1
        for pattern in _mame_modern_hi_patterns():
            path = pattern.format(rom=rom)
            try:
                m = os.path.getmtime(path) if os.path.isfile(path) else -1
            except OSError:
                m = -1
            if m > best_m:
                best, best_m = path, m
        if best:
            return best
        paths = MAME_HI_SEARCH_PATHS
    else:
        # system absent/inconnu -- repli prudent (ordre historique : fbneo d'abord)
        paths = FBNEO_HI_SEARCH_PATHS + _mame_modern_hi_patterns() + MAME_HI_SEARCH_PATHS
    for pattern in paths:
        path = pattern.format(rom=rom)
        if os.path.isfile(path):
            return path
    return None


def load_manifest():
    with open(MANIFEST_PATH, encoding="utf-8") as f:
        return json.load(f)


def resolve(manifest, rom, depth=0):
    """Suit une chaine <sameas> (max 5 sauts, largement suffisant --
    aucune chaine >1 saut observee dans l'echantillon converti)."""
    if depth > 5 or rom not in manifest:
        return None
    entry = manifest[rom]
    if "alias_of" in entry:
        return resolve(manifest, entry["alias_of"], depth + 1)
    return entry


def pick_variant(entry, size):
    """Entree a utiliser pour un .hi de `size` octets : l'entree elle-meme,
    une de ses "variants" (v11), ou None si aucune taille ne correspond."""
    if entry.get("expected_size") in (None, size):
        return entry
    for variant in entry.get("variants", []):
        if variant.get("expected_size") == size:
            return dict(entry, **variant)
    return None


def swap_bytes(raw, n):
    return b"".join(raw[i:i + n][::-1] for i in range(0, len(raw), n))


def skip_bytes(raw, rule):
    """byte-skip hi2txt : odd (1er, 3e...), even, 0xNN, ou motif 1000..0001."""
    if rule == "odd":
        return raw[1::2]
    if rule == "even":
        return raw[0::2]
    if rule.lower().startswith("0x"):
        return bytes(b for b in raw if b != int(rule, 16))
    return bytes(b for i, b in enumerate(raw) if rule[i % len(rule)] == "1")


def skip_nibbles(hexs, rule):
    return hexs[1::2] if rule == "odd" else hexs[0::2]


def shape_bytes(raw, field):
    """Ordre hi2txt : byte-swap puis byte-skip (l'endianness vient apres)."""
    if field.get("byte_swap"):
        raw = swap_bytes(raw, field["byte_swap"])
    if field.get("byte_skip"):
        raw = skip_bytes(raw, field["byte_skip"])
    return raw


def decode_int2(data, off, field):
    raw = data[off:off + field["size"]]
    if len(raw) < field["size"]:
        return None
    raw = shape_bytes(raw, field)
    if field.get("endian") == "little":
        raw = raw[::-1]
    trim = field.get("byte_trim")
    if trim is not None:
        raw = raw.lstrip(bytes([trim]))
    hexs = raw.hex()
    if field.get("nibble_order"):
        hexs = "".join(hexs[i] for i in field["nibble_order"] if i < len(hexs))
    if field.get("nibble_skip"):
        hexs = skip_nibbles(hexs, field["nibble_skip"])
    if field.get("char_add"):
        if field["char_add"] < 0:
            hexs = hexs.lstrip("0")  # cases vides en tete (airwolf)
        digits = [int(c, 16) + field["char_add"] for c in hexs]
        if any(d < 0 or d > 9 for d in digits):
            return None
        hexs = "".join(str(d) for d in digits)
    if field.get("format") == "bcd":
        if hexs and not hexs.isdigit():
            return None
        v = int(hexs or "0")
    else:
        v = int(hexs or "0", 16)
    for op, n in field.get("ops", []):
        if op == "add":
            v += n
        elif op == "sub":
            v -= n
        elif op == "mul":
            v *= n
        elif op == "div" and n:
            v //= n
        elif op == "rem" and n:
            v %= n
    return v


def decode_int(data, off, field):
    if field["kind"] in ("int2", "int3"):
        return decode_int2(data, off, field)
    size = field["size"]
    raw = data[off:off + size]
    if len(raw) < size:
        return None
    if field.get("endian") == "little":
        raw = raw[::-1]
    trim = field.get("byte_trim")
    if trim is not None:
        # v1 -- octet de "case vide" (ex. tuile blanc 0x24 sur galaga)
        # traite comme un chiffre "0" pour les positions non utilisees --
        # meme principe que decode_galaga_topscore() deja en prod dans
        # dmd_score.sh. Pas verifie sur tous les jeux utilisant byte-trim,
        # a affiner si un decodage errone est constate.
        raw = bytes(0 if b == trim else b for b in raw)
    scale = field.get("scale", 1)
    if field.get("format") == "bcd":
        digits = ""
        for b in raw:
            hi, lo = b >> 4, b & 0xF
            if hi > 9 or lo > 9:
                return None
            digits += str(hi) + str(lo)
        v = int(digits) if digits else 0
        return v * scale
    v = 0
    for b in raw:
        v = v * 256 + b
    return v * scale


def decode_packed_name(raw, field, cs):
    """v9 -- nom compacte : 3 lettres en base 40 ou 32 (gros poids d'abord),
    ou caracteres decoupes bit a bit (mask)."""
    cs = cs or {}
    out = []
    if field.get("base"):
        base = field["base"]
        v = int.from_bytes(raw, "big")
        for d in (v // (base * base) % base, v // base % base, v % base):
            if str(d) in cs:
                out.append(cs[str(d)])
            elif d <= 26:
                out.append(chr(64 + d) if d else " ")
        return "".join(out)
    bits = "".join(format(b, "08b") for b in raw)
    unit = field.get("unit", 8)
    step = field.get("ascii_step") or 1
    offset = field.get("ascii_offset", 0)
    for mask in field["mask"]:
        sel = "".join(b for b, m in zip(bits, mask) if m == "1")
        head = len(sel) % unit
        chunks = ([sel[:head]] if head else []) + [sel[i:i + unit] for i in range(head, len(sel), unit)]
        for chunk in chunks:
            v = int(chunk, 2)
            if str(v) in cs:
                out.append(cs[str(v)])
            else:
                c = v // step + offset
                out.append(chr(c) if 32 <= c < 127 else "")
    return "".join(out)


def decode_text(data, off, field, charsets):
    size = field["size"]
    raw = data[off:off + size]
    if len(raw) < size:
        return ""
    raw = shape_bytes(raw, field)
    if field.get("base") or field.get("mask"):
        return decode_packed_name(raw, field, charsets.get(field.get("charset")))
    if field.get("nibble_skip"):
        hexs = skip_nibbles(raw.hex(), field["nibble_skip"])
        raw = bytes.fromhex(hexs[:len(hexs) // 2 * 2])
    step = field.get("ascii_step") or 1
    cs = charsets.get(field.get("charset"))
    ascii_offset = field.get("ascii_offset", 0)
    out = []
    for b in raw:
        if cs is not None and str(b) in cs:
            # v1 -- BUG REEL corrige avant tout deploiement (teste contre
            # un vrai echantillon afighter.hi) : la table <charset> de
            # hi2txt-xml ne couvre souvent que quelques octets SPECIAUX
            # (espace/./? -- tuiles decoratives), PAS l'alphabet complet --
            # les lettres normales du nom (deja de l'ASCII standard cote
            # jeu) ne sont JAMAIS listees. Les traiter comme "absentes du
            # charset -> vide" faisait disparaitre le nom entier (vu :
            # "?" au lieu de "DA"). Fix : la table ne s'applique QUE sur
            # les octets qu'elle liste explicitement, tout le reste passe
            # en ASCII litteral (meme branche que "pas de charset").
            out.append(cs[str(b)])
        else:
            v = b // step + ascii_offset
            out.append(chr(v) if 32 <= v < 127 else "")
    return "".join(out)


def clean_name(raw):
    name = unicodedata.normalize("NFKD", raw or "").encode("ascii", "ignore").decode("ascii")
    name = name.upper()
    name = re.sub(r"[^A-Z0-9 ]", "", name).strip()
    return name[:10] if name else "?"


def decode_entry_group(data, group, charsets):
    """mode combined/score_only : un seul groupe de champs par rang,
    SCORE et (facultativement) NAME co-localises."""
    results = []
    for i in range(group["count"]):
        base = group["start_offset"] + i * group["stride"]
        score = None
        name = ""
        parts = []
        for f in group["fields"]:
            off = base + f["rel_offset"]
            fid = f["id"].upper()
            if f.get("part"):
                parts.append(decode_int(data, off, f))
            elif f["kind"] in ("int", "int2", "int3") and "SCORE" in fid:
                v = decode_int(data, off, f)
                if v is not None:
                    score = v
            elif f["kind"] == "text" and "NAME" in fid:
                name = decode_text(data, off, f, charsets)
        if parts:
            score = None if None in parts else sum(parts)
        if score is not None:
            results.append((score, name))
    return results


def decode_separate(data, entry, charsets):
    """mode separate : boucle SCORE et boucle NAME distinctes, meme
    nombre d'entrees (galaga : 2 <loop count="5"> successives)."""
    score_grp = entry["score"]
    name_grp = entry["name"]
    results = []
    for i in range(score_grp["count"]):
        sbase = score_grp["start_offset"] + i * score_grp["stride"]
        score = None
        parts = []
        # v6 -- un champ SCORE prime sur les autres entiers de la boucle
        # (niveau, etage...) ; a defaut, ancien comportement.
        ints = [f for f in score_grp["fields"] if f["kind"] in ("int", "int2", "int3")]
        ints = [f for f in ints if f.get("part") or "SCORE" in f["id"].upper()] or ints
        for f in ints:
            v = decode_int(data, sbase + f["rel_offset"], f)
            if f.get("part"):
                parts.append(v)
            elif v is not None:
                score = v
        if parts:
            score = None if None in parts else sum(parts)
        nbase = name_grp["start_offset"] + i * name_grp["stride"]
        name = ""
        for f in name_grp["fields"]:
            if f["kind"] == "text":
                name = decode_text(data, nbase + f["rel_offset"], f, charsets)
        if score is not None:
            results.append((score, name))
    return results


def main():
    if len(sys.argv) < 3:
        return
    # v4 -- voir changelog v4 en tete de fichier : sortie immediate si
    # invoque avec la convention native ES ("-action ..."), jamais celle de
    # dmd_score.sh (positionnels system/rom, jamais prefixes par "-") --
    # evite le cout complet de load_manifest() (parse 432Ko) pour un appel
    # structurellement voue a l'echec.
    if sys.argv[1].startswith("-"):
        return
    system, rom = sys.argv[1], sys.argv[2]
    try:
        manifest = load_manifest()
    except (OSError, json.JSONDecodeError):
        return
    entry = resolve(manifest, rom)
    if entry is None:
        return

    hi_path = find_hi_file(rom, system)
    if hi_path is None:
        return
    try:
        with open(hi_path, "rb") as f:
            data = f.read()
    except OSError:
        return

    entry = pick_variant(entry, len(data))
    if entry is None:
        return

    if entry.get("byte_swap"):
        data = swap_bytes(data, entry["byte_swap"])
    charsets = entry.get("charsets", {})
    all_results = []
    for group in entry["entries"]:
        mode = group["mode"]
        if mode in ("combined", "score_only"):
            all_results.extend(decode_entry_group(data, group, charsets))
        elif mode == "separate":
            all_results.extend(decode_separate(data, group, charsets))

    # v10 -- aucun score non nul : table pas encore installee, laisser le repli
    if not any(score for score, _ in all_results):
        return

    all_results.sort(key=lambda t: -t[0])
    lines = []
    for i, (score, name) in enumerate(all_results[:MAX_ENTRIES], start=entry.get("first_rank", 1)):
        lines.append(f"{i} {clean_name(name)} {score}")
    print("|".join(lines))


if __name__ == "__main__":
    main()
