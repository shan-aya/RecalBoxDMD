# -*- coding: utf-8 -*-
# RecalBoxDMD_flash.py -- flash du firmware ESP32 par USB depuis le toolkit (premiere installation / depannage). Aucune dependance Tk, testable seule.
#
# v1 - 2026-12-25 - safe-modify - Creation. esptool officiel Espressif (version figee, SHA-256 verifie) telecharge a la demande et lance en SOUS-PROCESSUS
#   (esptool est sous GPL : il n'est ni embarque ni importe) ; binaire fusionne publie par le manifeste du canal, controle par app_sha256 ; verification par le port serie.
#   Scope: toolkit
from __future__ import annotations

import hashlib
import os
import re
import subprocess
import sys
import time
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path

try:
    import serial                        # pyserial
except Exception:                        # noqa: BLE001
    serial = None

ESPTOOL_VERSION = "5.3.0"
ESPTOOL_URL = "https://github.com/espressif/esptool/releases/download/v%s/esptool-v%s-windows-amd64.zip" % (ESPTOOL_VERSION, ESPTOOL_VERSION)
ESPTOOL_SHA256 = "c86e30586e559f0ae5b41a828f21b4c69a7fc11a194e09391f5a2e31952b2471"
ESPTOOL_MB = 61
APP_OFFSET = 0x10000                     # position de l'application dans le binaire fusionne
BAUDS = (921600, 460800, 115200)         # repli si le cable / le pilote ne tient pas la vitesse
UA = {"User-Agent": "recalbox-toolkit", "Cache-Control": "no-cache"}

# ligne ecrite AVANT le montage de la carte SD (donc aussi sans carte) puis, avec carte, la banniere complete
_BOOT_RE = re.compile(r"\[BOOT\] (?:partition=\S+ etat=-?\d+ firmware=(\d+)|firmware .*\(build interne v(\d+))")
_PCT_RE = re.compile(r"(\d+(?:\.\d+)?)\s*%")


class FlashError(Exception):
    """code : no_port / port_busy / connect / wrong_chip / download / checksum / offline / cancelled / failed."""

    def __init__(self, code: str, detail: str = ""):
        super().__init__(f"{code}: {detail}" if detail else code)
        self.code, self.detail = code, detail


def _work_dir() -> Path:
    d = Path(os.environ.get("LOCALAPPDATA") or str(Path.home())) / "RecalBoxDMD" / "flash"
    d.mkdir(parents=True, exist_ok=True)
    return d


def version_number(version: str) -> int:
    """« 4.59 » -> 459, « 4.05 » -> 405 ; 0 si illisible."""
    m = re.fullmatch(r"\s*v?(\d+)\.(\d{1,2})\s*", str(version or ""))
    return int(m.group(1)) * 100 + int(m.group(2)) if m else 0


def version_text(num: int) -> str:
    return f"{num // 100}.{num % 100:02d}" if num else "?"


def list_ports() -> list:
    """Ports serie candidats, ceux d'un ESP32 (CP210x / CH340 / CH9102 / FTDI) en tete. Les ports sans identifiant USB (Bluetooth, port carte mere) sont ecartes."""
    from RecalBoxDMD_diag import list_serial_ports
    return [p for p in list_serial_ports() if p.get("vid_pid")]


def _download(url: str, dest: Path, progress=None, cancelled=lambda: False) -> None:
    tmp = dest.with_name(dest.name + ".part")
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r, open(tmp, "wb") as f:
            total = int(r.headers.get("Content-Length") or 0)
            done = 0
            while True:
                if cancelled():
                    raise FlashError("cancelled")
                chunk = r.read(65536)
                if not chunk:
                    break
                f.write(chunk)
                done += len(chunk)
                if progress and total:
                    progress(done / total)
        os.replace(tmp, dest)
    except FlashError:
        raise
    except Exception as e:   # noqa: BLE001
        raise FlashError("download", f"{type(e).__name__}: {e}") from e
    finally:
        if tmp.exists():
            try:
                tmp.unlink()
            except OSError:
                pass


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def ensure_esptool(progress=None, cancelled=lambda: False) -> Path:
    """esptool.exe de la version figee ; telecharge une seule fois, archive verifiee par SHA-256."""
    d = _work_dir() / f"esptool-{ESPTOOL_VERSION}"
    exe = d / "esptool.exe"
    if exe.is_file() and (d / "ok").is_file():
        return exe
    d.mkdir(parents=True, exist_ok=True)
    arc = d / "esptool.zip"
    _download(ESPTOOL_URL, arc, progress, cancelled)
    if _sha256(arc) != ESPTOOL_SHA256:
        arc.unlink()
        raise FlashError("checksum", "esptool")
    with zipfile.ZipFile(arc) as z:
        for name in z.namelist():
            base = name.rsplit("/", 1)[-1]
            if base in ("esptool.exe", "LICENSE"):
                (d / base).write_bytes(z.read(name))
    arc.unlink()
    if not exe.is_file():
        raise FlashError("download", "esptool.exe absent de l'archive")
    (d / "ok").write_text(ESPTOOL_VERSION, encoding="ascii")
    return exe


def check_image(data: bytes, manifest: dict) -> bool:
    """La partie « application » du binaire fusionne est-elle bien celle annoncee par le manifeste (app_size / app_sha256) ?"""
    size, sha = manifest.get("app_size"), str(manifest.get("app_sha256") or "").lower()
    if not isinstance(size, int) or size < 1 or len(sha) != 64 or len(data) < APP_OFFSET + size:
        return False
    return hashlib.sha256(data[APP_OFFSET:APP_OFFSET + size]).hexdigest() == sha


def fetch_firmware(manifest: dict, manifest_url: str, progress=None, cancelled=lambda: False) -> Path:
    """Binaire fusionne publie (builds[0].parts[0].path du manifeste), verifie. Garde en cache pour un second essai sans retelechargement."""
    if not manifest:
        raise FlashError("offline")
    try:
        part = manifest["builds"][0]["parts"][0]
        url = urllib.parse.urljoin(manifest_url, part["path"])
    except (KeyError, IndexError, TypeError) as e:
        raise FlashError("offline", "manifeste incomplet") from e
    dest = _work_dir() / "firmware_merged.bin"
    if dest.is_file() and check_image(dest.read_bytes(), manifest):
        return dest
    _download(url, dest, progress, cancelled)
    if not check_image(dest.read_bytes(), manifest):
        dest.unlink()
        raise FlashError("checksum", "firmware")
    return dest


def classify_error(text: str) -> str:
    low = (text or "").lower()
    if "could not open" in low or "access is denied" in low or "accès refusé" in low or "permissionerror" in low or "port is busy" in low:
        return "port_busy"
    if "this chip is" in low or "wrong chip" in low:
        return "wrong_chip"
    if "failed to connect" in low or "no serial data received" in low or "invalid head of packet" in low:
        return "connect"
    return "failed"


def _run_esptool(cmd: list, progress, log, cancelled) -> tuple:
    """(code retour, fin de sortie). Lit la sortie par morceaux : la barre d'esptool se termine par CR, pas LF."""
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, creationflags=(subprocess.CREATE_NO_WINDOW if sys.platform == "win32" else 0))
    tail, buf = [], b""
    try:
        while True:
            chunk = proc.stdout.read1(512)
            if cancelled():
                proc.kill()
                raise FlashError("cancelled")
            if not chunk:
                break
            buf += chunk
            parts = re.split(rb"[\r\n]+", buf)
            buf = parts.pop()
            for raw in parts:
                line = raw.decode("utf-8", "replace").strip()
                if not line:
                    continue
                m = _PCT_RE.search(line)
                if m and line.startswith("Writing"):
                    if progress:
                        progress(min(1.0, float(m.group(1)) / 100.0))
                    continue
                tail.append(line)
                del tail[:-40]
                if log:
                    log(line)
        if buf.strip():
            tail.append(buf.decode("utf-8", "replace").strip())
        return proc.wait(), "\n".join(tail)
    finally:
        if proc.poll() is None:
            proc.kill()


def flash_command(esptool: Path, port: str, baud: int, image: Path) -> list:
    return [str(esptool), "--chip", "esp32", "--port", port, "--baud", str(baud), "--before", "default-reset", "--after", "hard-reset",
            "write-flash", "-z", "--flash-mode", "keep", "--flash-freq", "keep", "--flash-size", "keep", "0x0", str(image)]


def flash(esptool: Path, port: str, image: Path, progress=None, log=None, cancelled=lambda: False) -> None:
    """Ecrit le binaire fusionne a 0x0 ; vitesses de repli si l'ecriture echoue. Leve FlashError."""
    code, detail = "failed", ""
    for baud in BAUDS:
        rc, detail = _run_esptool(flash_command(esptool, port, baud, image), progress, log, cancelled)
        if rc == 0:
            return
        code = classify_error(detail)
        if code in ("port_busy", "wrong_chip"):      # une vitesse plus lente n'y changerait rien
            break
        if log:
            log(f"[FLASH] echec a {baud} bauds, essai plus lent")
    raise FlashError(code, detail)


def parse_boot_version(text: str) -> int:
    """Numero de firmware (459) lu dans le journal de demarrage, 0 si absent."""
    m = _BOOT_RE.search(text or "")
    return int(m.group(1) or m.group(2)) if m else 0


def read_boot_version(port: str, timeout: float = 15.0, cancelled=lambda: False) -> int:
    """Redemarre le DMD (broche EN, via RTS) et lit la version annoncee au demarrage. 0 = rien de reconnu. Jamais d'exception."""
    if serial is None:
        return 0
    try:
        s = serial.Serial()
        s.port, s.baudrate, s.timeout = port, 115200, 0.2
        s.dtr = False                      # IO0 relache : demarrage normal, pas le mode de programmation
        s.rts = False
        s.open()
        try:
            s.rts = True
            time.sleep(0.15)
            s.reset_input_buffer()
            s.rts = False
            buf, end = b"", time.monotonic() + timeout
            while time.monotonic() < end and not cancelled():
                buf = (buf + s.read(256))[-8000:]
                text = buf.decode("utf-8", "replace")
                num = parse_boot_version(text[:text.rfind("\n") + 1])     # lignes completes seulement
                if num:
                    return num
        finally:
            s.close()
    except Exception as e:   # noqa: BLE001
        print(f"[FLASH] lecture du demarrage impossible ({type(e).__name__}: {e})")
    return 0
