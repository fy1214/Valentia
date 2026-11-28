#!/usr/bin/env python3
"""Build public/art/battler-atlas-{player,enemy}.png — idle + mid + strike frames.

Atlas slot N matches ATLAS_INDEX / bank012 meta N (same as unit atlases).
Rows (top→bottom):
  0 idle   — bank012 map-unit meta
  1 mid    — bank001 curated wind-up / mid-swing
  2 strike — bank001 curated impact frame (else lunge of idle)
"""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
BANK12 = ROOT / "public/art/chr/bank012.png"
BANK01 = ROOT / "public/art/chr/bank001.png"
CELL = 48
COUNT = 32
FRAMES = 3

# Representative class for each bank012 atlas slot (matches src/data/sprites.ts).
SLOT_CLASS: dict[int, str] = {
    0: "fighter",
    1: "soldier",
    2: "cavalier",
    3: "paladin",
    4: "gold_knight",
    5: "archer",
    6: "sniper",
    7: "bow_knight",
    8: "mercenary",
    9: "myrmidon",
    10: "dread_fighter",
    11: "mage",
    12: "sage",
    13: "villager",
    14: "knight",
    15: "baron",
    16: "priestess",
    17: "cleric",
    18: "saint",
    19: "pegasus_knight",
    20: "falcon_knight",
    21: "witch",
    22: "revenant",
    23: "bonewalker",
    24: "gargoyle",
    25: "mogall",
    26: "brigand",
    27: "necrodragon",
    28: "mogall",
    29: "boss",
    30: "beast",
}

# bank001 (mx, my): idle-ref / mid / strike metas
STRIKE_FRAMES: dict[str, tuple[tuple[int, int], tuple[int, int], tuple[int, int]]] = {
    "soldier": ((0, 0), (1, 0), (2, 0)),
    "knight": ((0, 2), (1, 2), (2, 2)),
    "mercenary": ((4, 0), (5, 0), (6, 0)),
    "cavalier": ((0, 4), (1, 4), (2, 4)),
    "paladin": ((0, 4), (2, 4), (4, 4)),
    "gold_knight": ((4, 4), (5, 4), (6, 4)),
    "archer": ((0, 6), (1, 6), (2, 6)),
    "sniper": ((2, 6), (3, 6), (4, 6)),
    "mage": ((0, 8), (1, 8), (2, 8)),
    "sage": ((2, 8), (3, 8), (4, 8)),
    "cleric": ((4, 8), (5, 8), (6, 8)),
    "saint": ((4, 8), (5, 8), (6, 8)),
    "fighter": ((4, 0), (5, 0), (6, 0)),
    "hero": ((4, 2), (5, 2), (6, 2)),
    "villager": ((0, 0), (0, 0), (1, 0)),
    "baron": ((0, 2), (2, 2), (4, 2)),
    "pegasus_knight": ((0, 10), (1, 10), (2, 10)),
    "falcon_knight": ((2, 10), (3, 10), (4, 10)),
    "priestess": ((4, 8), (5, 8), (6, 8)),
    "princess": ((4, 8), (5, 8), (6, 8)),
    "myrmidon": ((4, 0), (5, 0), (6, 0)),
    "dread_fighter": ((4, 2), (5, 2), (6, 2)),
    "bow_knight": ((4, 6), (5, 6), (6, 6)),
    "witch": ((0, 8), (2, 8), (4, 8)),
    "cantor": ((2, 8), (4, 8), (6, 8)),
    "gargoyle": ((0, 10), (2, 10), (4, 10)),
    "deathgoyle": ((2, 10), (4, 10), (6, 10)),
    "necrodragon": ((0, 12), (1, 12), (2, 12)),
    "mogall": ((4, 12), (5, 12), (6, 12)),
    "beast": ((0, 12), (2, 12), (4, 12)),
    "boss": ((0, 14), (1, 14), (2, 14)),
    "lord": ((4, 0), (5, 0), (6, 0)),
    "brigand": ((4, 0), (5, 0), (6, 0)),
    "revenant": ((0, 12), (1, 12), (2, 12)),
    "bonewalker": ((4, 0), (5, 0), (6, 0)),
}


def meta16(im: Image.Image, mx: int, my: int) -> Image.Image:
    out = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    for dy in range(2):
        for dx in range(2):
            tile = im.crop(
                (mx * 16 + dx * 8, my * 16 + dy * 8, mx * 16 + dx * 8 + 8, my * 16 + dy * 8 + 8)
            )
            out.paste(tile, (dx * 8, dy * 8))
    return out


def colorize(sprite: Image.Image, rgb: tuple[int, int, int]) -> Image.Image:
    dark = tuple(max(0, c // 3) for c in rgb)
    mid = tuple((c + dark[i]) // 2 for i, c in enumerate(rgb))
    hi = tuple(min(255, int(c * 1.45 + 35)) for c in rgb)
    px = sprite.load()
    out = Image.new("RGBA", sprite.size)
    op = out.load()
    for y in range(sprite.size[1]):
        for x in range(sprite.size[0]):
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


def strike_pose(idle: Image.Image, dx: int = 2, dy: int = -1) -> Image.Image:
    out = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    out.paste(idle, (dx, dy))
    return out


def nonempty(im: Image.Image) -> bool:
    px = im.load()
    for y in range(im.size[1]):
        for x in range(im.size[0]):
            r, g, b, a = px[x, y]
            if a > 0 and (r + g + b) > 40:
                return True
    return False


def bank_frame(bank01: Image.Image | None, xy: tuple[int, int]) -> Image.Image | None:
    if bank01 is None:
        return None
    sx, sy = xy
    if not (0 <= sx < 8 and 0 <= sy < 16):
        return None
    cand = meta16(bank01, sx, sy)
    return cand if nonempty(cand) else None


def build(rgb: tuple[int, int, int]) -> Image.Image:
    bank12 = Image.open(BANK12).convert("RGBA")
    bank01 = Image.open(BANK01).convert("RGBA") if BANK01.exists() else None
    atlas = Image.new("RGBA", (COUNT * CELL, FRAMES * CELL), (0, 0, 0, 0))
    for slot in range(COUNT):
        mx, my = slot % 8, slot // 8
        idle = meta16(bank12, mx, my)
        name = SLOT_CLASS.get(slot, "fighter")
        mid = strike_pose(idle, 1, 0)
        strike = strike_pose(idle, 3, -1)
        if name in STRIKE_FRAMES:
            _ref, mid_xy, strike_xy = STRIKE_FRAMES[name]
            mid_c = bank_frame(bank01, mid_xy)
            strike_c = bank_frame(bank01, strike_xy)
            if mid_c is not None:
                mid = mid_c
            if strike_c is not None:
                strike = strike_c
        for row, frame in enumerate((idle, mid, strike)):
            colored = colorize(frame, rgb).resize((CELL, CELL), Image.NEAREST)
            atlas.paste(colored, (slot * CELL, row * CELL))
    return atlas


def main() -> None:
    if not BANK12.exists():
        raise SystemExit(f"missing {BANK12}")
    player = build((70, 150, 210))
    enemy = build((200, 70, 70))
    out = ROOT / "public" / "art"
    player.save(out / "battler-atlas-player.png")
    enemy.save(out / "battler-atlas-enemy.png")
    print(
        "wrote battler atlases 3-frame (idle/mid/strike)",
        "cell",
        CELL,
        "bank001",
        BANK01.exists(),
    )


if __name__ == "__main__":
    main()
