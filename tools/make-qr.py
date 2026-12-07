#!/usr/bin/env python3
"""Regenerate the QR code that points at the site.

    pip install segno          # pure Python, no other dependencies
    python tools/make-qr.py    # run from the repo root

Writes, into assets/img/qr/:
  site-qr.svg  vector; use this for posters, badges and anything printed
  site-qr.png  1480 px square; use this for slides and documents

Choices, so they are not re-litigated later:
  * Lowercase URL in byte mode at error-correction level Q. Q recovers up to
    ~25% of codewords when the damaged spots are known, about half that when
    they aren't (the usual case: a smudge, a fold, glare). Tested with
    zxing-cpp: a blob covering ~10% of the symbol still decodes. That is
    version 3, 29x29 modules. An uppercase URL would allow the denser alphanumeric mode,
    but at the same symbol size it only buys level H, and the phone's scan
    preview would show the address in capitals.
  * Pure black on white with the standard 4-module quiet zone: maximum
    contrast for cheap printers and phone cameras in bad light.
  * Print it at least ~2.5 cm (1 in) wide; scale up roughly 1 cm per 10 cm
    of expected scanning distance (a poster read from 1.5 m wants ~15 cm).
"""
from pathlib import Path

import segno

URL = "https://shadmanamin.github.io/"  # keep in step with `url` in _config.yml
OUT = Path("assets/img/qr")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    qr = segno.make_qr(URL, error="q", boost_error=False)
    common = dict(border=4, dark="#000000", light="#ffffff")
    # omitsize=True makes segno emit a viewBox (so the SVG scales cleanly in
    # layouts and print software); width/height are added back so it still
    # has an intrinsic size when opened on its own.
    svg_path = OUT / "site-qr.svg"
    qr.save(svg_path, scale=10, xmldecl=False, omitsize=True,
            title="QR code: shadmanamin.github.io", **common)
    px = qr.symbol_size(scale=10, border=common["border"])[0]
    svg = svg_path.read_text(encoding="utf-8")
    svg = svg.replace("<svg ", f'<svg width="{px}" height="{px}" ', 1)
    svg_path.write_text(svg, encoding="utf-8")
    qr.save(OUT / "site-qr.png", scale=40, **common)
    size = qr.symbol_size(border=0)[0]
    print(f"{URL} -> version {qr.version}, ECC {qr.error}, {qr.mode} mode, "
          f"{size}x{size} modules")


if __name__ == "__main__":
    main()
