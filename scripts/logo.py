#!/usr/bin/env python3
"""Build every file of the Tenebris Forge logo, "the watching ember", with the shared brand kit.

The mark is an eye in the family's hexagon whose pupil is a flame burning past the upper lid,
with three sparks. The kit (tenebris-forge/brand-kit) gives the shapes, the paint and
write_kit(); this script draws only the symbol. Run from the repository root:

    BRAND_KIT=<path to brand-kit> python3 scripts/logo.py

BRAND_KIT defaults to the brand-kit checkout beside this repository. The files land in brand/
(brand/README.md lists them); the PNGs come from `node render.mjs brand` in the kit, and the
name's outlines in brand/wordmark.json from the kit's wordmark.py.
"""

import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, os.environ.get("BRAND_KIT", str(ROOT.parent / "brand-kit")))
import brandkit as bk  # noqa: E402

OUT = ROOT / "brand"
RING, BEVEL = "#7a2fd6", "#a155b9"
LID = "#e95904"
FLAME, CORE = "#e84fc0", "#ffc2ee"
SPARK_Y, SPARK_O, SPARK_M = bk.SPARKS


def lid(x0, x1, cy, h):
    """Return the upper lid: the top of the almond, closing on a flatter curve."""
    k = (x1 - x0) * 0.25
    return (
        f"M{x0} {cy} C{x0 + k} {cy - h} {x1 - k} {cy - h} {x1} {cy} "
        f"C{x1 - k} {cy - h * 0.35} {x0 + k} {cy - h * 0.35} {x0} {cy} Z"
    )


EYE = bk.almond(60, 196, 128, 44)
LID_SHAPE = lid(60, 196, 128, 44)
IRIS = bk.circle(128, 130, 30)
TIP = bk.flame(128, 66, 152, 22)
CORE_SHAPE = bk.flame(128, 104, 148, 11)
SPARKS = [
    (bk.diamond(146, 70, 5), SPARK_Y, 5),
    (bk.diamond(161, 81, 8), SPARK_O, 6),
    (bk.diamond(178, 91, 5), SPARK_M, 5),
]
GRADIENT = bk.gradient("tf-ember", 92, 166)


def colour(small=False):
    """Return the full-colour mark; small drops the bevel, core and sparks and thickens lines."""
    w = 14 if small else 10
    parts = [f'<path fill-rule="evenodd" fill="{RING}" d="{bk.ring()}"/>']
    if not small:
        parts.append(
            f'<path fill-rule="evenodd" fill="{BEVEL}" d="{bk.sub(bk.hexagon(102))} {bk.sub(bk.hexagon(94))}"/>'
        )
    parts += [
        f'<path fill="url(#tf-ember)" {bk.ink(w)} d="{EYE}"/>',
        f'<path fill="{LID}" d="{LID_SHAPE}"/>',
        f'<path fill="{bk.INK}" d="{bk.circle(128, 130, 34 if small else 30)}"/>',
        f'<path fill="{FLAME}" {bk.ink(w - 2)} d="{TIP if not small else bk.flame(128, 62, 154, 26)}"/>',
    ]
    if not small:
        parts.append(f'<path fill="{CORE}" d="{CORE_SHAPE}"/>')
        parts += [f'<path fill="{c}" {bk.ink(s)} d="{d}"/>' for d, c, s in SPARKS]
    return "".join(parts)


def mono(color):
    """Return the mark in one colour, the iris and a gap around the flame cut out with a mask."""
    cut = (
        f'<mask id="m"><rect width="256" height="256" fill="#fff"/>'
        f'<path d="{IRIS}" fill="#000"/><path d="{TIP}" fill="#000" stroke="#000" stroke-width="16" stroke-linejoin="round"/>'
        f"</mask>"
    )
    return (
        f'<defs>{cut}</defs><g fill="{color}">'
        f'<path fill-rule="evenodd" d="{bk.ring()}"/>'
        f'<path mask="url(#m)" d="{EYE}"/>'
        f'<path d="{TIP}"/>' + "".join(f'<path d="{d}"/>' for d, _, _ in SPARKS) + "</g>"
    )


if __name__ == "__main__":
    name = bk.Wordmark(OUT / "wordmark.json", [("Tenebris", "#ffffff"), ("Forge", FLAME)])
    files = bk.write_kit(
        OUT, "Tenebris Forge", colour, mono, defs=GRADIENT, name=name, signature=FLAME
    )
    print("brand/:", " ".join(files))
