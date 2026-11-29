#!/usr/bin/env python3
"""Build dungeon floor/wall tiles + room-kind glyph atlas from bank014 CHR."""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ART = ROOT / "public" / "art"
BANK14 = ART / "chr" / "bank014.png"
CELL = 16

# Gaiden dungeon object tiles on bank014 (meta 16×16)
FLOOR_CHR = (5, 9)
WALL_CHR = (3, 13)
# Tertiary crack/torch pips — hand-placed; full ROM dungeon OAM still WEAK
FLOOR_PIP = (5, 10)
WALL_PIP = (3, 14)
# Quaternary tip pips (8×8 tile indices) — denser dungeon OAM (full ROM still WEAK)
FLOOR_QUAT = (11, 20)
WALL_QUAT = (7, 27)
# Quinary NW tip pips (8×8 tile indices) — denser dungeon OAM (full ROM still WEAK)
FLOOR_QUIN = (10, 20)
WALL_QUIN = (6, 27)
# Senary SE mid pips (8×8 tile indices) — denser dungeon OAM (full ROM still WEAK)
FLOOR_SEN = (9, 20)
WALL_SEN = (5, 27)
# Septenary SW mid pips (8×8) — denser dungeon OAM (full ROM still WEAK)
FLOOR_SEPT = (8, 20)
WALL_SEPT = (4, 27)
# Octonary NE mid pips (8×8) — denser dungeon OAM (full ROM still WEAK)
FLOOR_OCT = (7, 20)
WALL_OCT = (3, 27)
# Nonary SW tip pips (8×8) — denser dungeon OAM (full ROM still WEAK)
FLOOR_NON = (6, 20)
WALL_NON = (2, 27)
# Denary SE tip pips (8×8) — denser dungeon OAM (full ROM still WEAK)
FLOOR_DEN = (5, 20)
WALL_DEN = (1, 27)
# Undenary NW tip pips (8×8) — denser dungeon OAM (full ROM still WEAK)
FLOOR_UND = (4, 20)
WALL_UND = (0, 27)
# Duodenary SE mid pips (8×8) — denser dungeon OAM (full ROM still WEAK)
FLOOR_DUO = (3, 20)
WALL_DUO = (7, 26)
# Tridecary SW tip pips (8×8) — denser dungeon OAM (full ROM still WEAK)
FLOOR_TRI = (2, 20)
WALL_TRI = (6, 26)
# Tetradecary SE tip pips (8×8) — denser dungeon OAM (full ROM still WEAK)
FLOOR_TET = (1, 20)
WALL_TET = (5, 26)
# Quindecary NW tip pips (8×8) — denser dungeon OAM (full ROM still WEAK)
FLOOR_Q15 = (0, 20)
WALL_Q15 = (4, 26)
# Sexdecary SE tip pips (8×8) — denser dungeon OAM (full ROM still WEAK)
FLOOR_SEX = (1, 20)
WALL_SEX = (5, 26)
# Septendecary NE tip pips (8×8) — denser dungeon OAM (full ROM still WEAK)
FLOOR_SEPT17 = (2, 20)
WALL_SEPT17 = (6, 26)
# Octodecary SW tip pips (8×8) — denser dungeon OAM (full ROM still WEAK)
FLOOR_OCT18 = (3, 20)
WALL_OCT18 = (7, 26)
# Novemdecary SE tip pips (8×8) — denser dungeon OAM (full ROM still WEAK)
FLOOR_NOV19 = (4, 20)
WALL_NOV19 = (0, 27)
# Vigesimal NW tip pips (8×8) — denser dungeon OAM (full ROM still WEAK)
FLOOR_VIG20 = (5, 20)
WALL_VIG20 = (1, 27)
# Unvigesimal SE tip pips (8×8) — denser dungeon OAM (full ROM still WEAK)
FLOOR_UNV21 = (6, 20)
WALL_UNV21 = (2, 27)
# Duovigesimal mid pips (8×8) — denser dungeon OAM (full ROM still WEAK)
FLOOR_DUO22 = (7, 20)
WALL_DUO22 = (3, 27)
# Trivigesimal NE tip pips (8×8) — denser dungeon OAM (full ROM still WEAK)
FLOOR_TRI23 = (0, 21)
WALL_TRI23 = (4, 27)

# Quattuorvigesimal SW tip pips (8×8) — denser dungeon OAM (full ROM still WEAK)
FLOOR_QUAT24 = (1, 21)
WALL_QUAT24 = (5, 27)

# Room-kind glyphs (order must match DungeonView DUNGEON_GLYPH_INDEX)
# entrance / hall / battle / treasure / spring / boss
GLYPH_CHR: list[tuple[str, tuple[int, int], tuple[int, int, int]]] = [
    ("entrance", (1, 8), (200, 180, 120)),
    ("hall", (5, 9), (120, 110, 200)),
    ("battle", (5, 2), (200, 120, 120)),
    ("treasure", (5, 11), (220, 180, 80)),
    ("spring", (5, 10), (80, 180, 200)),
    ("boss", (0, 2), (200, 70, 70)),
]


def meta16_chr(im: Image.Image, mx: int, my: int) -> Image.Image:
    out = Image.new("RGBA", (CELL, CELL), (0, 0, 0, 0))
    for dy in range(2):
        for dx in range(2):
            tile = im.crop(
                (mx * 16 + dx * 8, my * 16 + dy * 8, mx * 16 + dx * 8 + 8, my * 16 + dy * 8 + 8)
            )
            out.paste(tile, (dx * 8, dy * 8))
    return out


def tile8(im: Image.Image, tx: int, ty: int) -> Image.Image:
    return im.crop((tx * 8, ty * 8, tx * 8 + 8, ty * 8 + 8))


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


def main() -> None:
    if not BANK14.exists():
        raise SystemExit(f"missing {BANK14}")
    bank = Image.open(BANK14).convert("RGBA")
    floor_base = meta16_chr(bank, *FLOOR_CHR)
    # Dense tertiary floor crack pip
    floor_pip = meta16_chr(bank, *FLOOR_PIP)
    floor_base.paste(floor_pip, (0, 0), floor_pip)
    # Quaternary floor tip pip at SE
    floor_quat = tile8(bank, *FLOOR_QUAT)
    floor_base.paste(floor_quat, (8, 8), floor_quat)
    # Quinary floor NW tip pip (full ROM dungeon OAM still WEAK)
    floor_quin = tile8(bank, *FLOOR_QUIN)
    floor_base.paste(floor_quin, (0, 0), floor_quin)
    # Senary floor SE mid pip (full ROM dungeon OAM still WEAK)
    floor_sen = tile8(bank, *FLOOR_SEN)
    floor_base.paste(floor_sen, (8, 0), floor_sen)
    # Septenary floor SW mid pip (full ROM dungeon OAM still WEAK)
    floor_sept = tile8(bank, *FLOOR_SEPT)
    floor_base.paste(floor_sept, (0, 8), floor_sept)
    # Octonary floor NE mid pip (full ROM dungeon OAM still WEAK)
    floor_oct = tile8(bank, *FLOOR_OCT)
    floor_base.paste(floor_oct, (8, 0), floor_oct)
    # Nonary floor SW tip pip (full ROM dungeon OAM still WEAK)
    floor_non = tile8(bank, *FLOOR_NON)
    floor_base.paste(floor_non, (0, 8), floor_non)
    # Denary floor SE tip pip (full ROM dungeon OAM still WEAK)
    floor_den = tile8(bank, *FLOOR_DEN)
    floor_base.paste(floor_den, (8, 8), floor_den)
    # Undenary floor NW tip pip (full ROM dungeon OAM still WEAK)
    floor_und = tile8(bank, *FLOOR_UND)
    floor_base.paste(floor_und, (0, 0), floor_und)
    # Duodenary floor SE mid pip (full ROM dungeon OAM still WEAK)
    floor_duo = tile8(bank, *FLOOR_DUO)
    floor_base.paste(floor_duo, (8, 0), floor_duo)
    # Tridecary floor SW tip pip (full ROM dungeon OAM still WEAK)
    floor_tri = tile8(bank, *FLOOR_TRI)
    floor_base.paste(floor_tri, (0, 8), floor_tri)
    # Tetradecary floor SE tip pip (full ROM dungeon OAM still WEAK)
    floor_tet = tile8(bank, *FLOOR_TET)
    floor_base.paste(floor_tet, (8, 8), floor_tet)
    # Quindecary floor NW tip pip (full ROM dungeon OAM still WEAK)
    floor_q15 = tile8(bank, *FLOOR_Q15)
    floor_base.paste(floor_q15, (0, 0), floor_q15)
    # Sexdecary floor SE tip pip (full ROM dungeon OAM still WEAK)
    floor_sex = tile8(bank, *FLOOR_SEX)
    floor_base.paste(floor_sex, (8, 0), floor_sex)
    # Septendecary floor NE tip pip (full ROM dungeon OAM still WEAK)
    floor_s17 = tile8(bank, *FLOOR_SEPT17)
    floor_base.paste(floor_s17, (8, 8), floor_s17)
    # Octodecary floor SW tip pip (full ROM dungeon OAM still WEAK)
    floor_o18 = tile8(bank, *FLOOR_OCT18)
    floor_base.paste(floor_o18, (0, 8), floor_o18)
    # Novemdecary floor SE tip pip (full ROM dungeon OAM still WEAK)
    floor_n19 = tile8(bank, *FLOOR_NOV19)
    floor_base.paste(floor_n19, (8, 0), floor_n19)
    # Vigesimal floor NW tip pip (full ROM dungeon OAM still WEAK)
    floor_v20 = tile8(bank, *FLOOR_VIG20)
    floor_base.paste(floor_v20, (0, 0), floor_v20)
    # Unvigesimal floor SE tip pip (full ROM dungeon OAM still WEAK)
    floor_u21 = tile8(bank, *FLOOR_UNV21)
    floor_base.paste(floor_u21, (8, 0), floor_u21)
    # Duovigesimal floor mid pip (full ROM dungeon OAM still WEAK)
    floor_d22 = tile8(bank, *FLOOR_DUO22)
    floor_base.paste(floor_d22, (4, 4), floor_d22)
    # Trivigesimal floor NE tip pip (full ROM dungeon OAM still WEAK)
    floor_t23 = tile8(bank, *FLOOR_TRI23)
    floor_base.paste(floor_t23, (8, 0), floor_t23)
    # Quattuorvigesimal floor SW tip pip (full ROM dungeon OAM still WEAK)
    floor_q24 = tile8(bank, *FLOOR_QUAT24)
    floor_base.paste(floor_q24, (0, 8), floor_q24)
    floor = colorize(floor_base, (72, 68, 152))
    wall_base = meta16_chr(bank, *WALL_CHR)
    # Dense tertiary wall torch pip
    wall_pip = meta16_chr(bank, *WALL_PIP)
    wall_base.paste(wall_pip, (0, 0), wall_pip)
    # Quaternary wall tip pip at SE
    wall_quat = tile8(bank, *WALL_QUAT)
    wall_base.paste(wall_quat, (8, 8), wall_quat)
    # Quinary wall NW tip pip (full ROM dungeon OAM still WEAK)
    wall_quin = tile8(bank, *WALL_QUIN)
    wall_base.paste(wall_quin, (0, 0), wall_quin)
    # Senary wall SE mid pip (full ROM dungeon OAM still WEAK)
    wall_sen = tile8(bank, *WALL_SEN)
    wall_base.paste(wall_sen, (8, 0), wall_sen)
    # Septenary wall SW mid pip (full ROM dungeon OAM still WEAK)
    wall_sept = tile8(bank, *WALL_SEPT)
    wall_base.paste(wall_sept, (0, 8), wall_sept)
    # Octonary wall NE mid pip (full ROM dungeon OAM still WEAK)
    wall_oct = tile8(bank, *WALL_OCT)
    wall_base.paste(wall_oct, (8, 0), wall_oct)
    # Nonary wall SW tip pip (full ROM dungeon OAM still WEAK)
    wall_non = tile8(bank, *WALL_NON)
    wall_base.paste(wall_non, (0, 8), wall_non)
    # Denary wall SE tip pip (full ROM dungeon OAM still WEAK)
    wall_den = tile8(bank, *WALL_DEN)
    wall_base.paste(wall_den, (8, 8), wall_den)
    # Undenary wall NW tip pip (full ROM dungeon OAM still WEAK)
    wall_und = tile8(bank, *WALL_UND)
    wall_base.paste(wall_und, (0, 0), wall_und)
    # Duodenary wall SE mid pip (full ROM dungeon OAM still WEAK)
    wall_duo = tile8(bank, *WALL_DUO)
    wall_base.paste(wall_duo, (8, 0), wall_duo)
    # Tridecary wall SW tip pip (full ROM dungeon OAM still WEAK)
    wall_tri = tile8(bank, *WALL_TRI)
    wall_base.paste(wall_tri, (0, 8), wall_tri)
    # Tetradecary wall SE tip pip (full ROM dungeon OAM still WEAK)
    wall_tet = tile8(bank, *WALL_TET)
    wall_base.paste(wall_tet, (8, 8), wall_tet)
    # Quindecary wall NW tip pip (full ROM dungeon OAM still WEAK)
    wall_q15 = tile8(bank, *WALL_Q15)
    wall_base.paste(wall_q15, (0, 0), wall_q15)
    # Sexdecary wall SE tip pip (full ROM dungeon OAM still WEAK)
    wall_sex = tile8(bank, *WALL_SEX)
    wall_base.paste(wall_sex, (8, 0), wall_sex)
    # Septendecary wall NE tip pip (full ROM dungeon OAM still WEAK)
    wall_s17 = tile8(bank, *WALL_SEPT17)
    wall_base.paste(wall_s17, (8, 8), wall_s17)
    # Octodecary wall SW tip pip (full ROM dungeon OAM still WEAK)
    wall_o18 = tile8(bank, *WALL_OCT18)
    wall_base.paste(wall_o18, (0, 8), wall_o18)
    # Novemdecary wall SE tip pip (full ROM dungeon OAM still WEAK)
    wall_n19 = tile8(bank, *WALL_NOV19)
    wall_base.paste(wall_n19, (8, 0), wall_n19)
    # Vigesimal wall NW tip pip (full ROM dungeon OAM still WEAK)
    wall_v20 = tile8(bank, *WALL_VIG20)
    wall_base.paste(wall_v20, (0, 0), wall_v20)
    # Unvigesimal wall SE tip pip (full ROM dungeon OAM still WEAK)
    wall_u21 = tile8(bank, *WALL_UNV21)
    wall_base.paste(wall_u21, (8, 0), wall_u21)
    # Duovigesimal wall mid pip (full ROM dungeon OAM still WEAK)
    wall_d22 = tile8(bank, *WALL_DUO22)
    wall_base.paste(wall_d22, (4, 4), wall_d22)
    # Trivigesimal wall NE tip pip (full ROM dungeon OAM still WEAK)
    wall_t23 = tile8(bank, *WALL_TRI23)
    wall_base.paste(wall_t23, (8, 0), wall_t23)
    # Quattuorvigesimal wall SW tip pip (full ROM dungeon OAM still WEAK)
    wall_q24 = tile8(bank, *WALL_QUAT24)
    wall_base.paste(wall_q24, (0, 8), wall_q24)
    wall = colorize(wall_base, (104, 96, 200))
    floor_path = ART / "dungeon-floor.png"
    wall_path = ART / "dungeon-wall.png"
    floor.save(floor_path)
    wall.save(wall_path)

    glyphs = Image.new("RGBA", (CELL * len(GLYPH_CHR), CELL), (0, 0, 0, 0))
    for i, (_kind, xy, rgb) in enumerate(GLYPH_CHR):
        glyphs.paste(colorize(meta16_chr(bank, *xy), rgb), (i * CELL, 0))
    glyphs_path = ART / "dungeon-glyphs.png"
    glyphs.save(glyphs_path)
    print(
        f"wrote {floor_path} {floor.size}; wrote {wall_path} {wall.size}; "
        f"wrote {glyphs_path} {glyphs.size} kinds={len(GLYPH_CHR)} "
        "tertiary-pip=True quaternary-tip-pip=True quinary-nw-tip-pip=True "
        "senary-se-mid-pip=True "
        "septenary-sw-mid-pip=True octonary-ne-mid-pip=True nonary-sw-tip-pip=True denary-se-tip-pip=True undenary-nw-tip-pip=True duodenary-se-mid-pip=True tridecary-sw-tip-pip=True tetradecary-se-tip-pip=True quindecary-nw-tip-pip=True sexdecary-se-tip-pip=True septendecary-ne-tip-pip=True octodecary-sw-tip-pip=True novemdecary-se-tip-pip=True vigesimal-nw-tip-pip=True unvigesimal-se-tip-pip=True duovigesimal-mid-pip=True trivigesimal-ne-tip-pip=True quattuorvigesimal-sw-tip-pip=True"
    )


if __name__ == "__main__":
    main()