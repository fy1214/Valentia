#!/usr/bin/env python3
"""Rebuild public/art/unit-atlas-{player,enemy}.png from bank012 CHR PNG."""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
BANK = ROOT / "public/art/chr/bank012.png"


def meta16(im: Image.Image, mx: int, my: int) -> Image.Image:
    out = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    for dy in range(2):
        for dx in range(2):
            tile = im.crop((mx * 16 + dx * 8, my * 16 + dy * 8, mx * 16 + dx * 8 + 8, my * 16 + dy * 8 + 8))
            out.paste(tile, (dx * 8, dy * 8))
    return out


def colorize(sprite: Image.Image, rgb: tuple[int, int, int]) -> Image.Image:
    dark = tuple(max(0, c // 3) for c in rgb)
    mid = tuple((c + dark[i]) // 2 for i, c in enumerate(rgb))
    hi = tuple(min(255, int(c * 1.45 + 35)) for c in rgb)
    px = sprite.load()
    out = Image.new("RGBA", sprite.size)
    op = out.load()
    for y in range(16):
        for x in range(16):
            r, g, b, a = px[x, y]
            if a == 0:
                op[x, y] = (0, 0, 0, 0)
                continue
            v = (r + g + b) // 3
            if v < 18:
                op[x, y] = (0, 0, 0, 0)
            elif v < 70:
                op[x, y] = (*dark, 255)
            elif v < 130:
                op[x, y] = (*mid, 255)
            elif v < 190:
                op[x, y] = (*rgb, 255)
            else:
                op[x, y] = (*hi, 255)
    return out


def build(rgb: tuple[int, int, int]) -> Image.Image:
    bank = Image.open(BANK).convert("RGBA")
    atlas = Image.new("RGBA", (32 * 16, 16), (0, 0, 0, 0))
    i = 0
    for my in range(4):
        for mx in range(8):
            atlas.paste(colorize(meta16(bank, mx, my), rgb), (i * 16, 0))
            i += 1
    return atlas


def main() -> None:
    if not BANK.exists():
        raise SystemExit(f"missing {BANK}")
    player = build((70, 150, 210))
    enemy = build((200, 70, 70))
    player.save(ROOT / "public/art/unit-atlas-player.png")
    enemy.save(ROOT / "public/art/unit-atlas-enemy.png")
    print("wrote unit atlases from", BANK)


if __name__ == "__main__":
    main()
