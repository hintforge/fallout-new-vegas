"""Fallout: New Vegas save watcher -- CANDIDATE fields only, header of the .fos save.

Reads the newest save in the game's Saves folder and prints a short JSON summary
of what the save header holds: save number, player name, karma title, level,
location, play time, form version, plugin (load order) list, screenshot size.
Read-only: it never writes into the Saves folder or the game folder.

Every field is a CANDIDATE. The layout comes from public notes and code read on
2026-12-08 (see save_schema.md, same folder), and NO real save has been read yet:
the game had never been launched when this was written. The tests in
extract_tools/test_save_watcher.py run against a SYNTHETIC fixture
(extract_tools/build_fos_fixture.py) that is modelled on that same schema, so a
passing test proves self-consistency only, not that real saves parse. Treat
nothing here as authoritative and never gate anything on it.

Usage:
    python save_watcher.py                    # newest .fos in the Saves folder
    python save_watcher.py --file PATH        # one named save
    python save_watcher.py --all              # every .fos, newest first
    python save_watcher.py --screenshot       # also write the save's picture as a PNG
    python save_watcher.py --screenshot DIR   # ... into DIR (default save_state/screenshots, gitignored)

Saves folder: the environment variable FNV_SAVE_DIR if set, else
%USERPROFILE%\\Documents\\My Games\\FalloutNV\\Saves (and the Epic copy's
FalloutNV_Epic). A relocated Documents folder needs FNV_SAVE_DIR.
With no saves yet it prints one line saying so and exits 0.
Exit codes: 0 ok or no saves yet, 1 usage problem, 2 a save was not readable.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import struct
import sys
import zlib
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path

# === CONFIGURE ===

SAVE_GLOB = "*.fos"                      # .bak copies and xNVSE .nvse co-saves are not matched
SAVE_SUBPATHS = ("FalloutNV", "FalloutNV_Epic")   # under Documents\My Games
SCREENSHOT_DIR = Path(__file__).resolve().parent / "save_state" / "screenshots"

MAGIC = b"FO3SAVEGAME"                   # shared by Fallout 3 and New Vegas (candidate)
MAGIC_FO4 = b"FO4_SAVEGAME"
SEP = 0x7C                               # '|' separator after most header fields, carries no data
HEADER_START = 0x0F                      # header-size field is at 0x0B; header runs from 0x0F (candidate)
MAX_DIM = 4096
MAX_STRING = 512
MAX_STEPS = 200000                       # backtracking budget; a file that needs more is treated as not matching


class SaveError(Exception):
    """The file is not a save this reader understands (plain-words message)."""


# --- low-level walker ------------------------------------------------------------------------
#
# The schema says most header fields are followed by a 0x7C separator but not exactly which.
# So every separator position is OPTIONAL here: the walker tries "separator present" first when the
# byte is 0x7C, then "absent", and the header only counts when it lands exactly where the
# header-size field says the screenshot starts. That also covers a save number such as 124, whose
# first byte is 0x7C.

def _walk(data: bytes, off: int, toks: tuple):
    """Yield (values, end_offset) for every way `toks` can be read from `data` at `off`, preferred first.

    Tokens: ("sep",), ("mark", name) [records the current offset], and
    ("u8"|"u32"|"lang"|"len"|"bytes", name). "len" is a u16 string length; the following
    "bytes" token reads that many bytes. Iterative (no recursion): a plugin list can have
    hundreds of names.
    """
    n = len(data)
    stack = [(0, off, (), 0)]
    steps = 0
    while stack:
        steps += 1
        if steps > MAX_STEPS:
            return
        i, o, vals, pend = stack.pop()
        if i == len(toks):
            yield dict(vals), o
            continue
        t = toks[i]
        k = t[0]
        if k == "sep":
            stack.append((i + 1, o, vals, pend))             # absent: tried second (stack is LIFO)
            if o < n and data[o] == SEP:
                stack.append((i + 1, o + 1, vals, pend))     # present: tried first
            continue
        name = t[1]
        if k == "mark":
            stack.append((i + 1, o, vals + ((name, o),), pend))
        elif k == "u8":
            if o + 1 > n:
                continue
            stack.append((i + 1, o + 1, vals + ((name, data[o]),), pend))
        elif k == "u32":
            if o + 4 > n:
                continue
            v = struct.unpack_from("<I", data, o)[0]
            if name in ("width", "height") and not 1 <= v <= MAX_DIM:
                continue
            if name == "level" and v > 1000:
                continue
            if name == "header_size" and not 0 < v < 65536:
                continue
            stack.append((i + 1, o + 4, vals + ((name, v),), pend))
        elif k == "lang":
            if o + 64 > n:
                continue
            raw = data[o:o + 64]
            text = raw.split(b"\x00", 1)[0]
            if not all(0x20 <= b < 0x7F for b in text) or any(raw[len(text):]):
                continue
            stack.append((i + 1, o + 64, vals + ((name, text.decode("ascii")),), pend))
        elif k == "len":
            if o + 2 > n:
                continue
            ln = struct.unpack_from("<H", data, o)[0]
            if ln > MAX_STRING:
                continue
            stack.append((i + 1, o + 2, vals, ln))
        elif k == "bytes":
            if o + pend > n:
                continue
            s = data[o:o + pend].decode("cp1252", errors="replace")
            if any(ord(c) < 0x20 for c in s):
                continue
            stack.append((i + 1, o + pend, vals + ((name, s),), 0))
        else:
            raise ValueError("bad token %r" % (t,))


def _strtoks(name: str) -> tuple:
    return (("len", name), ("sep",), ("bytes", name), ("sep",))


HEADER_TOKS = (
    ("u32", "header_size"), ("sep",),
    ("u32", "version"), ("sep",),
    ("lang", "language"), ("sep",),
    ("u32", "width"), ("sep",),
    ("u32", "height"), ("sep",),
    ("u32", "save_number"), ("sep",),
) + _strtoks("player_name") + _strtoks("karma_title") + (
    ("u32", "level"), ("sep",),
) + _strtoks("location") + _strtoks("play_time")

PLUGIN_PREFIX_TOKS = (
    ("u8", "form_version"), ("sep",),
    ("u32", "plugin_size"), ("mark", "size_end"), ("sep",),
    ("u8", "plugin_count"), ("sep",),
)


def parse_header(data: bytes) -> dict:
    """Header fields of a .fos save as a plain dict, or SaveError. Candidate layout (save_schema.md)."""
    if data[:len(MAGIC_FO4)] == MAGIC_FO4:
        raise SaveError("this is a Fallout 4 save (FO4_SAVEGAME), not a Fallout: New Vegas save")
    if data[:len(MAGIC)] != MAGIC:
        if data[:13] == b"TESV_SAVEGAME":
            raise SaveError("this is a Skyrim save, not a Fallout: New Vegas save")
        raise SaveError("not a Fallout save (the FO3SAVEGAME marker is missing)")
    if len(data) < HEADER_START:
        raise SaveError("save is truncated (no header)")

    notes: list[str] = []
    found = None
    # pass 1: the parsed fields must end exactly where header_size says the screenshot starts;
    # pass 2 (fallback): accept the first plausible reading and say so.
    for exact in (True, False):
        for vals, end in _walk(data, len(MAGIC), HEADER_TOKS):
            if exact and end != HEADER_START + vals["header_size"]:
                continue
            found = (vals, end, exact)
            break
        if found:
            break
    if not found:
        size = struct.unpack_from("<I", data, len(MAGIC))[0]
        if len(data) < HEADER_START + size:
            raise SaveError("save is truncated (header ends early)")
        raise SaveError("header does not match the New Vegas layout in save_schema.md "
                        "(a Fallout 3 save has no language field, and a modded or newer layout may differ)")
    h, ss_start, exact = found
    if not exact:
        notes.append("header_size (%d) did not match where the parsed fields end (%d); screenshot start taken from "
                     "the fields" % (h["header_size"], ss_start - HEADER_START))

    w, ht = h["width"], h["height"]
    ss_end = ss_start + w * ht * 3
    if ss_end > len(data):
        raise SaveError("save is truncated (screenshot is cut off)")
    if ss_end == len(data):
        raise SaveError("save is truncated (nothing after the screenshot)")

    out = {
        "header_size": h["header_size"],
        "version": h["version"],
        "language": h["language"],
        "screenshot": {"width": w, "height": ht, "bytes": w * ht * 3, "offset": ss_start},
        "save_number": h["save_number"],
        "player_name": h["player_name"],
        "karma_title": h["karma_title"],
        "level": h["level"],
        "location": h["location"],
        "play_time": h["play_time"],
        "form_version": None,
        "plugins": None,
        "notes": notes,
    }
    pl = _parse_plugins(data, ss_end)
    if pl is None:
        notes.append("plugin list did not match the candidate layout (header fields above are still read)")
    else:
        out["form_version"] = pl["form_version"]
        out["plugins"] = pl["plugins"]
        notes.extend(pl["notes"])
    return out


def _parse_plugins(data: bytes, off: int):
    """Form version and plugin names after the screenshot, or None.

    Exact pass: the names must end where plugin_size says (counted from the end of the size field, with
    or without one separator byte right after it; the schema does not say). Fallback pass: take the
    first (separator-preferred) reading of the prefix only, and say the size did not match.
    """
    for exact in (True, False):
        for pre, pre_end in _walk(data, off, PLUGIN_PREFIX_TOKS):
            count = pre["plugin_count"]
            names_toks = tuple(t for i in range(count) for t in _strtoks("p%d" % i))
            ok_ends = (pre["size_end"] + pre["plugin_size"], pre["size_end"] + pre["plugin_size"] + 1)
            for vals, end in _walk(data, pre_end, names_toks):
                if exact and end not in ok_ends:
                    continue
                notes = [] if exact else ["plugin block size (%d) did not match where the names end; list taken as read"
                                          % pre["plugin_size"]]
                return {"form_version": pre["form_version"],
                        "plugins": [vals["p%d" % i] for i in range(count)], "notes": notes}
            if not exact:
                break
    return None


# --- summary ---------------------------------------------------------------------------------

_PLAY = re.compile(r"^(\d+)\.(\d{2})\.(\d{2})$")


def play_seconds(text: str):
    """Seconds from the NVForever-style `HHH.MM.SS` play-time text, or None if it is not that shape."""
    m = _PLAY.match(text or "")
    return int(m[1]) * 3600 + int(m[2]) * 60 + int(m[3]) if m else None


@dataclass
class SaveSummary:
    """Candidate summary of one save. Nothing here is confirmed against the game screen."""
    status: str
    file: str
    modified: str
    size_bytes: int
    game: str
    header_size: int
    version: int
    language: str
    screenshot: dict
    save_number: int
    player_name: str
    karma_title: str
    level: int
    location: str
    play_time: str
    play_time_seconds: int | None
    form_version: int | None
    plugins: list | None
    notes: list = field(default_factory=list)


def read_save(path: Path) -> tuple[SaveSummary, bytes, dict]:
    """(summary, raw bytes, parsed header). Anything unexpected is a SaveError, never a crash."""
    p = Path(path)
    if p.suffix.lower() != ".fos":
        raise SaveError("not a .fos save file")
    try:
        data = p.read_bytes()          # read-only
        st = p.stat()
    except OSError as e:
        raise SaveError("cannot read the file: %s" % e.strerror)
    try:
        h = parse_header(data)
    except SaveError:
        raise
    except (struct.error, ValueError, IndexError, UnicodeError) as e:
        raise SaveError("unexpected layout: %s" % type(e).__name__)
    s = SaveSummary(
        status="candidate",
        file=p.name,
        modified=datetime.fromtimestamp(st.st_mtime, tz=timezone.utc).isoformat(),
        size_bytes=st.st_size,
        game="Fallout 3 / New Vegas (shared FO3SAVEGAME marker; the file alone does not say which)",
        header_size=h["header_size"],
        version=h["version"],
        language=h["language"],
        screenshot=h["screenshot"],
        save_number=h["save_number"],
        player_name=h["player_name"],
        karma_title=h["karma_title"],
        level=h["level"],
        location=h["location"],
        play_time=h["play_time"],
        play_time_seconds=play_seconds(h["play_time"]),
        form_version=h["form_version"],
        plugins=h["plugins"],
        notes=h["notes"],
    )
    return s, data, h


def summarize(path: Path) -> SaveSummary:
    return read_save(path)[0]


def screenshot_rgb(data: bytes, header: dict) -> tuple[int, int, bytes]:
    ss = header["screenshot"]
    return ss["width"], ss["height"], data[ss["offset"]:ss["offset"] + ss["bytes"]]


def png_bytes(width: int, height: int, rgb: bytes) -> bytes:
    """Minimal PNG (8-bit RGB, no filter) from raw RGB rows, stdlib zlib only."""
    if len(rgb) != width * height * 3:
        raise SaveError("screenshot size does not match its width and height")
    stride = width * 3
    raw = b"".join(b"\x00" + rgb[y * stride:(y + 1) * stride] for y in range(height))

    def chunk(tag: bytes, body: bytes) -> bytes:
        return struct.pack(">I", len(body)) + tag + body + struct.pack(">I", zlib.crc32(tag + body) & 0xFFFFFFFF)

    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw, 6))
            + chunk(b"IEND", b""))


# --- find saves ------------------------------------------------------------------------------

def default_save_dirs() -> list[Path]:
    """Saves folders to look in. FNV_SAVE_DIR wins; otherwise built from the environment, never a literal user name."""
    env = os.environ.get("FNV_SAVE_DIR")
    if env:
        return [Path(env)]
    home = Path(os.environ.get("USERPROFILE") or Path.home())
    return [home / "Documents" / "My Games" / sub / "Saves" for sub in SAVE_SUBPATHS]


def game_saves(save_dirs=None) -> list[Path]:
    dirs = [Path(d) for d in save_dirs] if save_dirs else default_save_dirs()
    found = []
    for d in dirs:
        if d.is_dir():
            found.extend(p for p in d.glob(SAVE_GLOB) if p.is_file())
    return sorted(found, key=lambda p: p.stat().st_mtime, reverse=True)


def find_latest_save(save_dirs=None) -> Path | None:
    found = game_saves(save_dirs)
    return found[0] if found else None


def _inside(child: Path, parent: Path) -> bool:
    try:
        child.resolve().relative_to(parent.resolve())
        return True
    except ValueError:
        return False


def _safe_out_dir(out: Path, save_dirs) -> None:
    for d in save_dirs:
        if _inside(out, Path(d)):
            raise SaveError("refusing to write a screenshot inside the Saves folder")
    if "fallout new vegas" in str(out.resolve()).lower():
        raise SaveError("refusing to write a screenshot inside the game folder")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Candidate-field summary of a Fallout: New Vegas .fos save header")
    ap.add_argument("--file", help="read this save instead of the newest one")
    ap.add_argument("--save-dir", help="Saves folder (default: FNV_SAVE_DIR or the Documents\\My Games folder)")
    ap.add_argument("--all", action="store_true", help="summarise every .fos save, newest first")
    ap.add_argument("--screenshot", nargs="?", const="", metavar="DIR",
                    help="also write each save's picture as save_<number>.png (default save_state/screenshots)")
    a = ap.parse_args(argv)
    dirs = [Path(a.save_dir)] if a.save_dir else default_save_dirs()
    if a.file:
        paths = [Path(a.file)]
    elif a.all:
        paths = game_saves(dirs)
    else:
        latest = find_latest_save(dirs)
        paths = [latest] if latest else []
    if not paths:
        print("no saves yet (looked for .fos files in the Fallout: New Vegas Saves folder; "
              "set FNV_SAVE_DIR if your Documents folder is elsewhere)")
        return 0
    out_dir = None
    if a.screenshot is not None:
        out_dir = Path(a.screenshot) if a.screenshot else SCREENSHOT_DIR
        try:
            _safe_out_dir(out_dir, dirs)
        except SaveError as e:
            print("error: %s" % e)
            return 1
    out, errors = [], []
    for p in paths:
        try:
            s, data, h = read_save(p)
        except SaveError as e:
            errors.append({"file": Path(p).name, "error": str(e)})
            continue
        out.append(asdict(s))
        if out_dir is not None:
            w, ht, rgb = screenshot_rgb(data, h)
            out_dir.mkdir(parents=True, exist_ok=True)
            (out_dir / ("save_%d.png" % s.save_number)).write_bytes(png_bytes(w, ht, rgb))
            print("screenshot written: save_%d.png" % s.save_number, file=sys.stderr)
    if not a.all:
        if errors:
            print("save not readable: %s" % errors[0]["error"])
            return 2
        print(json.dumps(out[0], indent=2))
    else:
        if not out:
            print("no save was readable: %s" % json.dumps(errors))
            return 2
        print(json.dumps(out + errors, indent=2))   # one unreadable save must not hide the readable ones
    print("all fields are candidates (see save_schema.md)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
