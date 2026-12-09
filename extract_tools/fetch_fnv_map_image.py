"""Fetch the collectible map's base picture on this machine (the picture is not kept in git).

    python extract_tools/fetch_fnv_map_image.py            # from the guide folder
    python extract_tools/fetch_fnv_map_image.py --force    # fetch again

Source: the srt4rulez/fallout-new-vegas-interactive-map repository, pinned to the COMMIT below. Writes artifacts/shots/mojave-wasteland-map.jpg (1024 x 1024 px),
the path collectible_map.json names under `image`. The picture is the game's own world-map artwork; the repository's MIT
licence does not say it covers that artwork, so the picture stays out of git (see .gitignore) until its owner clears it.
Standard library only (Pillow, if installed, checks the size).
"""
import hashlib
import sys
import urllib.request
from pathlib import Path

COMMIT = "a03584e881579eec8b65802955da413da22768b9"
URL = ("https://raw.githubusercontent.com/srt4rulez/fallout-new-vegas-interactive-map/%s/"
       "src/Components/MojaveWastelandMap/mojave-wasteland-map.jpg" % COMMIT)
SHA256 = "c4f40f8d53a2f9939b408af03853b1978f99dada47f60936b3f122d6e7212e3f"
SIZE = (1024, 1024)

GUIDE = Path(__file__).resolve().parent.parent
OUT = GUIDE / "artifacts" / "shots" / "mojave-wasteland-map.jpg"


def main():
    if OUT.exists() and "--force" not in sys.argv:
        print("already there:", OUT)
        return 0
    req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        data = r.read()
    got = hashlib.sha256(data).hexdigest()
    if got != SHA256:
        print("FAIL: picture hash %s does not match the pinned %s" % (got, SHA256))
        return 1
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_bytes(data)
    try:
        from PIL import Image
        real = Image.open(OUT).size
        if tuple(real) != SIZE:
            print("WARNING: picture is %s, config expects %s" % (real, SIZE))
    except ImportError:
        pass
    print("wrote", OUT, len(data), "bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
