# Third-party notices for the collectible map

## Map positions: srt4rulez/fallout-new-vegas-interactive-map (MIT)

`map_positions.json` and the position fields of `collectible_catalog.json` come from the marker file `src/Data/markers.json` in [github.com/srt4rulez/fallout-new-vegas-interactive-map](https://github.com/srt4rulez/fallout-new-vegas-interactive-map), commit `a03584e881579eec8b65802955da413da22768b9`. `build_fnv_map_data.py` converts it. The marker file itself is not shipped here.

That repository's licence, reproduced as it requires:

```
MIT License

Copyright (c) 2020 Jake Dennison

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## Base picture: not shipped

The map's base picture is the game's own world-map artwork, as used in the repository above. The MIT notice does not say it covers that artwork, so the picture is not part of this guide and is not in git. `fetch_fnv_map_image.py` downloads it onto your machine from the pinned commit and checks its SHA-256. Run it once before opening `artifacts/full_map.html`, which draws its dots over `artifacts/shots/mojave-wasteland-map.jpg`.

## Location wording: Fallout Wiki on Fandom (CC BY-SA 3.0)

The location text in `collectible_catalog.json` and in `artifacts/full_map.html` (where each skill book, snow globe, magazine, unique weapon and unique armour sits) is adapted from pages of the Fallout Wiki on Fandom, [fallout.fandom.com](https://fallout.fandom.com). Fandom states that text on its wikis is licensed under [Creative Commons Attribution-ShareAlike 3.0](https://creativecommons.org/licenses/by-sa/3.0/). Pages used are named per row in the catalog's `source_url` field where one was recorded. The wording was shortened and edited, and that adapted text is shared here under the same licence (CC BY-SA 3.0). Anyone who reuses it must keep this credit and share their changes under the same terms.

Fallout: New Vegas and its artwork belong to their owners; see `DISCLAIMER.md`.
