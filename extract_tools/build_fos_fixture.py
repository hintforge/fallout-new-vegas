"""Builds SYNTHETIC Fallout: New Vegas .fos saves for the save_watcher tests.

IMPORTANT: this fixture is MODELLED ON save_schema.md, not copied from any real save (no real save
existed when it was written; the game had never been launched). A reader that passes tests built from
it has shown only that it agrees with the schema and with itself. It has NOT been shown to parse a real
save. Every value below (name "Courier", location "Goodsprings", the plugin list) is made up.

Separator styles, because the schema says only that "most" header fields are followed by 0x7C:
    "all"   a 0x7C after every header field (the layout the schema table describes)
    "none"  no separators at all
    "some"  a separator after the number fields only, none after the strings

Usage as a script (writes one fixture; the path must be outside the Saves folder and outside git):
    python extract_tools/build_fos_fixture.py OUT.fos [--style all|none|some]
"""
from __future__ import annotations

import argparse
import struct
import sys
from pathlib import Path

MASTERS = ["FalloutNV.esm", "DeadMoney.esm", "HonestHearts.esm", "OldWorldBlues.esm", "LonesomeRoad.esm",
           "GunRunnersArsenal.esm", "ClassicPack.esm", "MercenaryPack.esm", "TribalPack.esm",
           "CaravanPack.esm"]


def _sep(style: str, kind: str) -> bytes:
    if style == "all":
        return b"|"
    if style == "some" and kind == "num":
        return b"|"
    return b""


def _string(s: str, style: str) -> bytes:
    raw = s.encode("cp1252")
    return struct.pack("<H", len(raw)) + _sep(style, "num") + raw + _sep(style, "str")


def screenshot(width: int, height: int) -> bytes:
    """A made-up RGB gradient, W x H x 3 bytes, no padding."""
    out = bytearray()
    for y in range(height):
        for x in range(width):
            out += bytes(((x * 7) % 256, (y * 13) % 256, (x + y) % 256))
    return bytes(out)


def build_fos(*, style: str = "all", save_number: int = 7, player_name: str = "Courier", karma: str = "Drifter",
              level: int = 3, location: str = "Goodsprings", play_time: str = "000.11.50",
              width: int = 16, height: int = 9, version: int = 0x30, language: str = "ENGLISH",
              form_version: int = 0x1B, plugins=None, magic: bytes = b"FO3SAVEGAME",
              no_language: bool = False, tail: bytes | None = None) -> bytes:
    """One synthetic save. `no_language=True` builds a Fallout-3-shaped header (no language field)."""
    plugins = MASTERS if plugins is None else plugins
    num = lambda v: struct.pack("<I", v) + _sep(style, "num")          # noqa: E731
    body = _sep(style, "num")                                           # after the header-size field
    body += num(version)
    if not no_language:
        body += language.encode("ascii").ljust(64, b"\x00") + _sep(style, "num")
    body += num(width) + num(height) + num(save_number)
    body += _string(player_name, style) + _string(karma, style)
    body += num(level)
    body += _string(location, style) + _string(play_time, style)
    shot = screenshot(width, height)
    names = b"".join(_string(p, style) for p in plugins)
    block = struct.pack("<B", len(plugins)) + _sep(style, "num") + names
    plug = struct.pack("<B", form_version) + _sep(style, "num") + struct.pack("<I", len(block)) + _sep(style, "num") + block
    # bytes after the plugin list (location table and the rest) are zero filler: the reader stops before them
    rest = tail if tail is not None else b"\x00" * 110
    return magic + struct.pack("<I", len(body)) + body + shot + plug + rest


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="write one synthetic .fos fixture (modelled on save_schema.md)")
    ap.add_argument("out")
    ap.add_argument("--style", default="all", choices=("all", "none", "some"))
    a = ap.parse_args(argv)
    Path(a.out).write_bytes(build_fos(style=a.style))
    print("wrote synthetic fixture (modelled on the schema, not a real save): %s" % Path(a.out).name)
    return 0


if __name__ == "__main__":
    sys.exit(main())
