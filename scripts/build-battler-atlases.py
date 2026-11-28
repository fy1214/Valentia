#!/usr/bin/env python3
"""Build public/art/battler-atlas-{player,enemy}.png — idle + strike per class.

Idle frames: bank012 map-unit metas (class identity).
Strike frames: FE2 bank001 battle/walk animation metas by archetype,
falling back to a lunge of the idle sprite when no mapping exists.
"""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
BANK12 = ROOT / "public/art/chr/bank012.png"
BANK01 = ROOT / "public/art/chr/bank001.png"
CELL = 48
COUNT = 32

# Class order matches unit atlases / ATLAS_INDEX (0..31)
CLASS_ORDER = [
    "soldier",
    "knight",
    "mercenary",
    "cavalier",
    "paladin",
    "gold_knight",
    "archer",
    "sniper",
    "mage",
    "sage",
    "cleric",
    "saint",
    "fighter",
    "hero",
    "villager",
    "baron",
    "pegasus_knight",
    "falcon_knight",
    "priestess",
    "princess",
    "myrmidon",
    "dread_fighter",
    "bow_knight",
    "witch",
    "cantor",
    "gargoyle",
    "deathgoyle",
    "necrodragon",
    "mogall",
    "beast",
    "boss",
    "lord",
]

# bank001 (mx, my) idle / strike metas — curated from CHR dump
STRIKE_FRAMES: dict[str, tuple[tuple[int, int], tuple[int, int]]] = {
    "soldier": ((0, 0), (2, 0)),
    "knight": ((0, 2), (2, 2)),
    "mercenary": ((4, 0), (6, 0)),
    "cavalier": ((0, 4), (2, 4)),
    "paladin": ((0, 4), (4, 4)),
    "gold_knight": ((4, 4), (6, 4)),
    "archer": ((0, 6), (2, 6)),
    "sniper": ((2, 6), (4, 6)),
    "mage": ((0, 8), (2, 8)),
    "sage": ((2, 8), (4, 8)),
    "cleric": ((4, 8), (6, 8)),
    "saint": ((4, 8), (6, 8)),
    "fighter": ((4, 0), (6, 0)),
    "hero": ((4, 2), (6, 2)),
    "villager": ((0, 0), (1, 0)),
    "baron": ((0, 2), (4, 2)),
    "pegasus_knight": ((0, 10), (2, 10)),
    "falcon_knight": ((2, 10), (4, 10)),
    "priestess": ((4, 8), (6, 8)),
    "princess": ((4, 8), (6, 8)),
    "myrmidon": ((4, 0), (6, 0)),
    "dread_fighter": ((4, 2), (6, 2)),
    "bow_knight": ((4, 6), (6, 6)),
    "witch": ((0, 8), (4, 8)),
    "cantor": ((2, 8), (6, 8)),
    "gargoyle": ((0, 10), (4, 10)),
    "deathgoyle": ((2, 10), (6, 10)),
    "necrodragon": ((0, 12), (2, 12)),
    "mogall": ((4, 12), (6, 12)),
    "beast": ((0, 12), (4, 12)),
    "boss": ((0, 14), (2, 14)),
    "lord": ((4, 0), (6, 0)),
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


def strike_pose(idle: Image.Image) -> Image.Image:
    out = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    out.paste(idle, (2, -1))
    return out


def nonempty(im: Image.Image) -> bool:
    px = im.load()
    for y in range(im.size[1]):
        for x in range(im.size[0]):
            r, g, b, a = px[x, y]
            if a > 0 and (r + g + b) > 40:
                return True
    return False


def build(rgb: tuple[int, int, int]) -> Image.Image:
    bank12 = Image.open(BANK12).convert("RGBA")
    bank01 = Image.open(BANK01).convert("RGBA") if BANK01.exists() else None
    atlas = Image.new("RGBA", (COUNT * CELL, 2 * CELL), (0, 0, 0, 0))
    for i, name in enumerate(CLASS_ORDER):
        my, mx = divmod(i, 8)
        idle = meta16(bank12, mx, my)
        strike = None
        if bank01 and name in STRIKE_FRAMES:
            (_idle_xy, strike_xy) = STRIKE_FRAMES[name]
            sx, sy = strike_xy
            if 0 <= sx < 8 and 0 <= sy < 16:
                cand = meta16(bank01, sx, sy)
                if nonempty(cand):
                    strike = cand
        if strike is None:
            strike = strike_pose(idle)
        idle_c = colorize(idle, rgb).resize((CELL, CELL), Image.NEAREST)
        strike_c = colorize(strike, rgb).resize((CELL, CELL), Image.NEAREST)
        atlas.paste(idle_c, (i * CELL, 0))
        atlas.paste(strike_c, (i * CELL, CELL))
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
        "wrote battler atlases idle=bank012 strike=bank001",
        "cell",
        CELL,
        "bank001",
        BANK01.exists(),
    )


if __name__ == "__main__":
    main()
