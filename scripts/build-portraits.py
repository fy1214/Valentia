#!/usr/bin/env python3
"""Rebuild public/art/portrait-atlas.png from NES CHR portraits.

Base faces: bank009/010 (32 slots).
Protagonist overrides: bank003 large Alm/Celica faces (NES Gaiden).
"""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ART = ROOT / "public/art/chr"

# Must match src/data/portraits.ts indices.
ALM_SLOT = 3
CELICA_SLOT = 2


def meta16(im: Image.Image, mx: int, my: int) -> Image.Image:
    out = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    for dy in range(2):
        for dx in range(2):
            out.paste(
                im.crop(
                    (mx * 16 + dx * 8, my * 16 + dy * 8, mx * 16 + dx * 8 + 8, my * 16 + dy * 8 + 8)
                ),
                (dx * 8, dy * 8),
            )
    return out


def portrait32(im: Image.Image, mx: int, my: int) -> Image.Image:
    out = Image.new("RGBA", (32, 32), (0, 0, 0, 0))
    for dy in range(2):
        for dx in range(2):
            out.paste(meta16(im, mx + dx, my + dy), (dx * 16, dy * 16))
    return out


def colorize(sprite: Image.Image) -> Image.Image:
    skin, shadow, hair, outline, white = (
        (232, 190, 150),
        (120, 70, 50),
        (60, 40, 30),
        (20, 12, 10),
        (245, 235, 220),
    )
    px, out = sprite.load(), Image.new("RGBA", sprite.size)
    op = out.load()
    for y in range(sprite.size[1]):
        for x in range(sprite.size[0]):
            r, g, b, a = px[x, y]
            if a == 0:
                op[x, y] = (0, 0, 0, 0)
                continue
            v = (r + g + b) // 3
            op[x, y] = (
                (*outline, 255)
                if v < 20
                else (*hair, 255)
                if v < 80
                else (*shadow, 255)
                if v < 140
                else (*skin, 255)
                if v < 200
                else (*white, 255)
            )
    return out


def main() -> None:
    ordered: list[Image.Image] = []
    for bi in (10, 9):
        b = Image.open(ART / f"bank{bi:03d}.png").convert("RGBA")
        for my in (0, 2):
            for mx in range(0, 8, 2):
                ordered.append(colorize(portrait32(b, mx, my)))
    while len(ordered) < 32:
        ordered.append(ordered[len(ordered) % 16])

    # bank003 rows 12–15: Celica (left) + Alm (right) cinematic faces
    b3 = Image.open(ART / "bank003.png").convert("RGBA")
    # Celica ~ metas (0,12); Alm ~ (4,12) — 2×2 of 16px metas → 32×32
    ordered[CELICA_SLOT] = colorize(portrait32(b3, 0, 12))
    ordered[ALM_SLOT] = colorize(portrait32(b3, 4, 12))

    atlas = Image.new("RGBA", (32 * 32, 32), (0, 0, 0, 0))
    for i, p in enumerate(ordered[:32]):
        atlas.paste(p, (i * 32, 0))
    out = ROOT / "public/art/portrait-atlas.png"
    atlas.save(out)
    print(
        f"wrote {out.name} slots=32 alm@{ALM_SLOT} celica@{CELICA_SLOT} from bank003"
    )


if __name__ == "__main__":
    main()
