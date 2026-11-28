#!/usr/bin/env python3
"""Build public/art/battle-terrain.png — one 16×16 tile per battle terrain kind."""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ART = ROOT / "public" / "art"


def tile(im: Image.Image, tx: int, ty: int) -> Image.Image:
    return im.crop((tx * 16, ty * 16, tx * 16 + 16, ty * 16 + 16))


def compose_village(plains: Image.Image) -> Image.Image:
    """Small pitched-roof house on plains — distinct from fort/castle."""
    house = plains.copy()
    px = house.load()
    brown, white, gray = (168, 80, 0, 255), (252, 252, 252, 255), (180, 180, 180, 255)
    dkgray, black = (100, 100, 100, 255), (0, 0, 0, 255)
    for y in range(3, 7):
        for x in range(4 + (6 - y), 12 - (6 - y)):
            if 0 <= x < 16:
                px[x, y] = brown
    for y in range(7, 13):
        for x in range(5, 11):
            px[x, y] = gray if (x + y) % 2 == 0 else white
    for y in range(9, 13):
        for x in range(7, 9):
            px[x, y] = black
    px[10, 4] = dkgray
    px[10, 5] = dkgray
    return house


def compose_fort(base: Image.Image) -> Image.Image:
    """Keep NES fort silhouette but ensure battlements read as a fort."""
    out = base.copy()
    px = out.load()
    # Darken crenellations if tile is washed out
    for x in range(16):
        for y in range(0, 4):
            r, g, b, a = px[x, y]
            if a and (r + g + b) > 200:
                px[x, y] = (max(0, r - 40), max(0, g - 40), max(0, b - 40), 255)
    return out


def main() -> None:
    nes = Image.open(ART / "nes-tileset.png").convert("RGBA")
    world = Image.open(ART / "nes-worldtiles.png").convert("RGBA")
    bldg = Image.open(ART / "nes-buildings.png").convert("RGBA")
    # Index order must match BattleView.css .cell--* positions
    tiles = [
        tile(nes, 0, 3),  # plains
        tile(nes, 1, 3),  # forest (twin pines)
        tile(world, 0, 10),  # mountain
        compose_fort(tile(world, 1, 8)),  # fort
        compose_village(tile(nes, 0, 3)),  # village
        tile(nes, 1, 6),  # water
        tile(nes, 2, 15),  # sand
        tile(world, 8, 8),  # castle
        tile(bldg, 8, 8),  # shrine (stone)
    ]
    atlas = Image.new("RGBA", (16 * len(tiles), 16), (0, 0, 0, 0))
    for i, t in enumerate(tiles):
        atlas.paste(t, (i * 16, 0))
    out = ART / "battle-terrain.png"
    atlas.save(out)
    print(f"wrote {out} ({atlas.size[0]}x{atlas.size[1]}) kinds={len(tiles)}")


if __name__ == "__main__":
    main()
