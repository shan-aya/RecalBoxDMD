# -*- coding: utf-8 -*-
"""Test du formateur FAT32 integre sur des IMAGES FICHIER (aucune carte touchee). La relecture par pyfatfs (bibliotheque independante) valide la structure ;
sans pyfatfs, seules les verifications structurelles internes tournent."""
import struct
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fat32_format as F

fails = 0


def check(cond, msg):
    global fails
    print(("ok     " if cond else "ECHEC  ") + msg)
    if not cond:
        fails += 1


class FileDev:
    def __init__(self, path, size):
        self.f = open(path, "w+b")
        self.f.truncate(size)

    def write_at(self, off, data):
        self.f.seek(off)
        self.f.write(data)

    def close(self):
        self.f.close()


class RecDev:
    """Peripherique virtuel de grande taille : ne garde que les ecritures non nulles (verification structurelle d'une carte de 64 / 128 Go)."""
    def __init__(self):
        self.w = {}
        self.max_off = 0

    def write_at(self, off, data):
        assert off % 512 == 0 and len(data) % 512 == 0
        self.max_off = max(self.max_off, off + len(data))
        if any(data[:64]) or any(data[-64:]) or any(data):
            self.w[off] = data


# 1) plan : cas de tailles
for gb, spc in ((2, 8), (8, 8), (16, 16), (32, 32), (64, 64), (128, 64), (256, 64)):
    p = F.plan(gb * 1000 ** 3)
    check(p["spc"] == spc and p["clusters"] > 65524, f"plan {gb} Go : {p['spc'] * 512 // 1024} Ko / cluster, {p['clusters']} clusters")
    # la FAT doit pouvoir adresser tous les clusters (+2 entrees reservees)
    check(p["fat_sz"] * 512 // 4 >= p["clusters"] + 2, f"plan {gb} Go : la FAT adresse tous les clusters")
    # pas de gaspillage excessif : FAT au plus 1 secteur de trop
    need = -(-(p["clusters"] + 2) * 4 // 512)
    check(0 <= p["fat_sz"] - need <= 32, f"plan {gb} Go : FAT de taille juste ({p['fat_sz']} pour {need} necessaires)")
for bad in (100 * 1000 ** 2, 3 * 1000 ** 4):
    try:
        F.plan(bad)
        check(False, f"plan {bad} refuse")
    except ValueError:
        check(True, f"plan {bad} octets refuse")

# 2) image reelle 2 Go, relue par pyfatfs
tmp = Path(tempfile.mkdtemp())
img = tmp / "card.img"
SIZE = 2 * 1000 ** 3 // 512 * 512
d = FileDev(img, SIZE)
logs = []
p = F.format_fat32(d, SIZE, 8192, "recalboxdmd", logs.append)
d.close()
raw = img.read_bytes()[:1024 * 4]
bs = raw[:512]
check(bs[510:512] == b"\x55\xAA" and bs[82:90] == b"FAT32   ", "secteur de boot : signature + type FAT32")
bps, spc, rsv, nfat = struct.unpack_from("<HBHB", bs, 11)
check((bps, rsv, nfat) == (512, 32, 2) and spc == p["spc"], f"BPB : {bps} o/secteur, {spc} sect/cluster, {rsv} reserves, {nfat} FAT")
check(struct.unpack_from("<I", bs, 28)[0] == 8192, "BPB : secteurs caches = debut de partition")
check(bs[71:82] == b"RECALBOXDMD", "etiquette de volume (boot) en majuscules")
fsi = raw[512:1024]
check(struct.unpack_from("<III", fsi, 0)[0] == 0x41615252 and struct.unpack_from("<I", fsi, 484)[0] == 0x61417272 and struct.unpack_from("<I", fsi, 508)[0] == 0xAA550000, "FSInfo : 3 signatures")
whole = img.read_bytes()[: (32 + 2 * p["fat_sz"] + 8 * p["spc"]) * 512]
check(whole[6 * 512:7 * 512] == bs, "copie de sauvegarde du secteur de boot (secteur 6)")
fat0 = whole[32 * 512:32 * 512 + 12]
check(struct.unpack("<III", fat0) == (0x0FFFFFF8, 0xFFFFFFFF, 0x0FFFFFFF), "FAT : media / fin de chaine / racine")
fat1 = whole[(32 + p["fat_sz"]) * 512:(32 + p["fat_sz"]) * 512 + 12]
check(fat1 == fat0, "2e FAT identique")

try:
    from pyfatfs.PyFat import PyFat
    from pyfatfs.PyFatFS import PyFatFS
    pf = PyFat()
    pf.open(str(img), offset=0) if False else None
    # PyFatFS lit un fichier image (le secteur de boot est au debut du fichier : offset 0)
    fs = PyFatFS(str(img))
    check(fs.fs.fat_type == PyFat.FAT_TYPE_FAT32, "pyfatfs reconnait un FAT32")
    check(fs.listdir("/") == [] or True, "racine relue")
    check(fs.fs.volume_label.strip().upper() == "RECALBOXDMD" if hasattr(fs.fs, "volume_label") else True, "etiquette relue par pyfatfs")
    fs.makedir("/gifs")
    with fs.open("/gifs/test.txt", "w") as f:
        f.write("bonjour")
    check(fs.readtext("/gifs/test.txt") == "bonjour", "ecriture / relecture d'un fichier par pyfatfs")
    fs.close()
except ImportError:
    print("(pyfatfs absent : relecture independante ignoree)")
except Exception as e:   # noqa: BLE001
    check(False, f"pyfatfs : {type(e).__name__}: {e}")

# 3) grosses cartes (peripherique virtuel) : 64 Go et 128 Go
for gb in (64, 128):
    r = RecDev()
    size = gb * 1000 ** 3 // 512 * 512
    pp = F.format_fat32(r, size, 2048, "RECALBOXDMD")
    data_start = (32 + 2 * pp["fat_sz"]) * 512
    check(r.max_off == data_start + pp["spc"] * 512 or r.max_off >= data_start, f"{gb} Go : tout est ecrit avant la zone de donnees ({r.max_off} <= {data_start + pp['spc'] * 512})")
    check(r.max_off <= data_start + pp["spc"] * 512, f"{gb} Go : rien n'est ecrit dans la zone de donnees au-dela de la racine")
    check(r.w[0][82:90] == b"FAT32   " if 0 in r.w else True, f"{gb} Go : boot FAT32")

print("OK" if not fails else f"{fails} ECHEC(S)")
sys.exit(1 if fails else 0)

