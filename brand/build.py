"""Generate the J17T marks. Run from the repo root: uv run --with resvg-py brand/build.py

The marks are monoline strokes on a 100-unit cap height (x-height at y=30, baseline at y=100), so no font is
involved. Wordmark: j17t_ with the 17 in pink and the cursor in gold. Square: 17_ on an ink tile.
"""

from pathlib import Path

import resvg_py

ROOT = Path(__file__).resolve().parent.parent
BRAND, SITE = ROOT / "brand", ROOT / "site"

INK, PAPER, INK_DARK = "#17191f", "#ffffff", "#eef0f3"
PINK, GOLD, GOLD_ON_LIGHT = "#d53369", "#daae51", "#c08a1e"


def stroke(d, w, color):
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linejoin="miter"/>'


def digits(w):
    """17: each digit a flat bar on the same line plus one downstroke; the 7 starts at x=66."""
    t = w / 2
    return f"M10 {t} H34 V100 M70 {t} H126 L{90 + (w - 14) / 3:.1f} 100"


def j(w, color):
    r = w * 0.68
    return (f'<circle cx="44" cy="{r - 1:.2f}" r="{r:.2f}" fill="{color}"/>'
            + stroke("M44 30 V108 A24 24 0 0 1 -4 108", w, color))


def t(w, color):
    return stroke("M22 4 V84 A16 16 0 0 0 38 100 H56 M2 30 H54", w, color)


def doc(viewbox, body, label="J17T"):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{viewbox}" role="img" aria-label="{label}">'
            f"<title>{label}</title>{body}</svg>\n")


def wordmark_body(ink, pink, gold, w=14):
    return (j(w, ink)
            + f'<g transform="translate(72 0)">{stroke(digits(w), w, pink)}</g>'
            + f'<g transform="translate(218 0)">{t(w, ink)}</g>'
            + f'<rect x="294" y="{132 - w}" width="44" height="{w}" fill="{gold}"/>')


WORDMARK_VIEWBOX = "-11 -1 349 140"


def wordmark(ink, pink, gold):
    return doc(WORDMARK_VIEWBOX, wordmark_body(ink, pink, gold))


def square(radius, size=512, w=22):
    """17_ centred on an ink tile; radius 0 is full-bleed for avatars that the host masks itself."""
    inner = stroke(digits(w), w, PINK) + f'<rect x="10" y="124" width="116" height="{w}" fill="{GOLD}"/>'
    bx, by, bw, bh = 8, -w / 2, 116 + 4 + w / 2, 124 + w + w / 2
    s = 312 / max(bw, bh)
    tx, ty = (512 - bw * s) / 2 - bx * s, (512 - bh * s) / 2 - by * s
    body = (f'<rect width="512" height="512" rx="{radius}" fill="{INK}"/>'
            f'<g transform="translate({tx:.2f} {ty:.2f}) scale({s:.4f})">{inner}</g>')
    return doc("0 0 512 512", body)


def og():
    """1200×630 social card: the wordmark on ink."""
    s = 2.0
    w, h = 349 * s, 140 * s
    body = (f'<rect width="1200" height="630" fill="{INK}"/>'
            f'<g transform="translate({(1200 - w) / 2 + 11 * s:.1f} {(630 - h) / 2 + 1 * s:.1f}) scale({s})">'
            f"{wordmark_body(INK_DARK, PINK, GOLD)}</g>")
    return doc("0 0 1200 630", body)


def png(svg, path, width):
    path.write_bytes(bytes(resvg_py.svg_to_bytes(svg_string=svg, width=width)))


def main():
    files = {
        BRAND / "logo-wide-light.svg": wordmark(INK, PINK, GOLD_ON_LIGHT),
        BRAND / "logo-wide-dark.svg": wordmark(INK_DARK, PINK, GOLD),
        BRAND / "logo-square.svg": square(104),
        BRAND / "avatar.svg": square(0),
        SITE / "logo-light.svg": wordmark(INK, PINK, GOLD_ON_LIGHT),
        SITE / "logo-dark.svg": wordmark(INK_DARK, PINK, GOLD),
        SITE / "favicon.svg": square(104),
    }
    for path, svg in files.items():
        path.write_text(svg)
    png(square(0), BRAND / "avatar-1024.png", 1024)
    png(square(0), SITE / "apple-touch-icon.png", 180)
    png(og(), SITE / "og.png", 1200)


if __name__ == "__main__":
    main()
