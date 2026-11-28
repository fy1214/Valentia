#!/usr/bin/env python3
"""Build public/art/combat-ui.png from bank000 NES Gaiden HUD CHR.

Atlas layout (8×8 tiles, 1 row of glyphs then label strips):
  cols 0–9   : digits 0–9 (white on transparent)
  col 10     : heart (HP)
  col 11     : HP pip (filled bar segment)
  col 12     : HP pip empty
  Then a second row of pre-baked label strips is stored as wider crops
  written beside the digit strip in a companion JSON-free layout:

  Row 0 (y=0):  [0-9][♥][pip][empty]  → 13 × 8px tiles = 104×8
  Row 1 (y=8):  HIT (3 tiles) ATC (3) DEF (3) EXP. (4) → 13 tiles = 104×8

BattleView.css indexes these via --combat-ui-tile.
"""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
BANK = ROOT / "public/art/chr/bank000.png"
OUT = ROOT / "public/art/combat-ui.png"
TILE = 8


def tile8(im: Image.Image, tx: int, ty: int) -> Image.Image:
    return im.crop((tx * TILE, ty * TILE, tx * TILE + TILE, ty * TILE + TILE))


def to_white(sprite: Image.Image) -> Image.Image:
    """Remap NES grey CHR to white/transparent for HUD overlays."""
    px = sprite.load()
    out = Image.new("RGBA", sprite.size, (0, 0, 0, 0))
    op = out.load()
    for y in range(sprite.size[1]):
        for x in range(sprite.size[0]):
            r, g, b, a = px[x, y]
            if a == 0:
                continue
            v = (r + g + b) // 3
            if v < 20:
                continue
            # Keep some mid grey for depth on labels/pips
            if v < 90:
                op[x, y] = (160, 160, 200, 255)
            elif v < 160:
                op[x, y] = (220, 220, 240, 255)
            else:
                op[x, y] = (248, 248, 248, 255)
    return out


def to_gold(sprite: Image.Image) -> Image.Image:
    px = sprite.load()
    out = Image.new("RGBA", sprite.size, (0, 0, 0, 0))
    op = out.load()
    for y in range(sprite.size[1]):
        for x in range(sprite.size[0]):
            r, g, b, a = px[x, y]
            if a == 0:
                continue
            v = (r + g + b) // 3
            if v < 20:
                continue
            if v < 90:
                op[x, y] = (168, 120, 0, 255)
            elif v < 160:
                op[x, y] = (232, 184, 48, 255)
            else:
                op[x, y] = (248, 216, 80, 255)
    return out


def to_red(sprite: Image.Image) -> Image.Image:
    px = sprite.load()
    out = Image.new("RGBA", sprite.size, (0, 0, 0, 0))
    op = out.load()
    for y in range(sprite.size[1]):
        for x in range(sprite.size[0]):
            r, g, b, a = px[x, y]
            if a == 0:
                continue
            v = (r + g + b) // 3
            if v < 20:
                continue
            if v < 90:
                op[x, y] = (160, 32, 48, 255)
            elif v < 160:
                op[x, y] = (216, 64, 80, 255)
            else:
                op[x, y] = (248, 120, 136, 255)
    return out


def paste_strip(dst: Image.Image, tiles: list[Image.Image], x0: int, y0: int) -> None:
    for i, t in enumerate(tiles):
        dst.paste(t, (x0 + i * TILE, y0))


def main() -> None:
    if not BANK.exists():
        raise SystemExit(f"missing {BANK}")
    bank = Image.open(BANK).convert("RGBA")

    # Digits 0-9 live at tile rows 6 (top half of meta row 3):
    # From bank000-digits: 0-9 across tx 0..9 on tile row 6.
    digits = [to_white(tile8(bank, tx, 6)) for tx in range(10)]
    heart = to_red(tile8(bank, 13, 14))
    pip = to_white(tile8(bank, 0, 14))
    pip_empty = to_white(tile8(bank, 1, 14))

    # Labels (tile row 13: HIT@3-5, ATC@6-8, DEF@9-11; EXP. on row 12 @7-10)
    hit = [to_gold(tile8(bank, tx, 13)) for tx in range(3, 6)]  # HIT
    atc = [to_gold(tile8(bank, tx, 13)) for tx in range(6, 9)]  # ATC
    deff = [to_gold(tile8(bank, tx, 13)) for tx in range(9, 12)]  # DEF
    exp = [to_gold(tile8(bank, tx, 12)) for tx in range(7, 11)]  # EXP.

    # Atlas: 26 tiles wide × 2 rows (digits+icons | labels packed)
    # Row0: digits(10) + heart + pip + empty = 13
    # Row1: HIT(3)+ATC(3)+DEF(3)+EXP(4) = 13
    cols = 13
    atlas = Image.new("RGBA", (cols * TILE, 2 * TILE), (0, 0, 0, 0))
    paste_strip(atlas, digits + [heart, pip, pip_empty], 0, 0)
    paste_strip(atlas, hit + atc + deff + exp, 0, TILE)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    atlas.save(OUT)
    print(f"wrote {OUT} {atlas.size[0]}x{atlas.size[1]} (NES bank000 HUD)")


if __name__ == "__main__":
    main()
