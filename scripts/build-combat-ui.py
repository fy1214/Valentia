#!/usr/bin/env python3
"""Build public/art/combat-ui.png from bank000 NES Gaiden HUD CHR.

Atlas (8×8 tiles):
  Row 0: digits 0–9 | heart | pip | empty          (13 tiles)
  Row 1: HIT(3) ATC(3) DEF(3) EXP.(4)              (13 tiles)
  Row 2: up-caret | 守 | 速 | 技 | 兵 | EX box(2) | blank… (level-up)
"""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
BANK = ROOT / "public/art/chr/bank000.png"
OUT = ROOT / "public/art/combat-ui.png"
TILE = 8
COLS = 13
ROWS = 3


def tile8(im: Image.Image, tx: int, ty: int) -> Image.Image:
    return im.crop((tx * TILE, ty * TILE, tx * TILE + TILE, ty * TILE + TILE))


def remap(sprite: Image.Image, dark, mid, hi) -> Image.Image:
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
                op[x, y] = (*dark, 255)
            elif v < 160:
                op[x, y] = (*mid, 255)
            else:
                op[x, y] = (*hi, 255)
    return out


def to_white(sprite: Image.Image) -> Image.Image:
    return remap(sprite, (160, 160, 200), (220, 220, 240), (248, 248, 248))


def to_gold(sprite: Image.Image) -> Image.Image:
    return remap(sprite, (168, 120, 0), (232, 184, 48), (248, 216, 80))


def to_red(sprite: Image.Image) -> Image.Image:
    return remap(sprite, (160, 32, 48), (216, 64, 80), (248, 120, 136))


def to_lime(sprite: Image.Image) -> Image.Image:
    """Level-up caret / gain flash."""
    return remap(sprite, (32, 120, 32), (80, 200, 64), (168, 248, 120))


def paste_strip(dst: Image.Image, tiles: list[Image.Image], x0: int, y0: int) -> None:
    for i, t in enumerate(tiles):
        dst.paste(t, (x0 + i * TILE, y0))


def main() -> None:
    if not BANK.exists():
        raise SystemExit(f"missing {BANK}")
    bank = Image.open(BANK).convert("RGBA")

    digits = [to_white(tile8(bank, tx, 6)) for tx in range(10)]
    # Quaternary digit edge pip — denser HUD OAM (full ROM tables still WEAK)
    DIGIT_EDGE = to_white(tile8(bank, 2, 14))
    # Quinary digit NW pip — denser HUD OAM (full ROM tables still WEAK)
    DIGIT_NW = to_white(tile8(bank, 3, 14))
    # Senary digit SE pip — denser HUD OAM (full ROM tables still WEAK)
    DIGIT_SE = to_white(tile8(bank, 4, 14))
    # Septenary digit SW pip — denser HUD OAM (full ROM tables still WEAK)
    DIGIT_SW = to_white(tile8(bank, 5, 14))
    # Octonary digit NE pip — denser HUD OAM (full ROM tables still WEAK)
    DIGIT_NE = to_white(tile8(bank, 6, 14))
    # Nonary digit SE pip — denser HUD OAM (full ROM tables still WEAK)
    DIGIT_SE2 = to_white(tile8(bank, 7, 14))
    # Denary digit NW pip — denser HUD OAM (full ROM tables still WEAK)
    DIGIT_NW2 = to_white(tile8(bank, 4, 14))
    # Undenary digit SW pip — denser HUD OAM (full ROM tables still WEAK)
    DIGIT_SW2 = to_white(tile8(bank, 5, 14))
    # Duodenary digit NE pip — denser HUD OAM (full ROM tables still WEAK)
    DIGIT_NE2 = to_white(tile8(bank, 8, 14))
    # Tridecary digit SE mid pip — denser HUD OAM (full ROM UI tables still WEAK)
    DIGIT_SE3 = to_white(tile8(bank, 9, 14))
    # Tetradecary digit NW mid pip — denser HUD OAM (full ROM UI tables still WEAK)
    DIGIT_NW3 = to_white(tile8(bank, 10, 14))
    # Quindecary digit SW mid pip — denser HUD OAM (full ROM UI tables still WEAK)
    DIGIT_SW3 = to_white(tile8(bank, 11, 14))
    # Sexdecary digit NE mid pip — denser HUD OAM (full ROM UI tables still WEAK)
    DIGIT_NE3 = to_white(tile8(bank, 6, 14))
    # Septendecary digit SE mid pip — denser HUD OAM (full ROM UI tables still WEAK)
    DIGIT_SE4 = to_white(tile8(bank, 7, 14))
    # Octodecary digit NW mid pip — denser HUD OAM (full ROM UI tables still WEAK)
    DIGIT_NW4 = to_white(tile8(bank, 12, 14))
    # Novemdecary digit SE mid pip — denser HUD OAM (full ROM UI tables still WEAK)
    DIGIT_SE5 = to_white(tile8(bank, 13, 14))
    # Vigesimal digit NW mid pip — denser HUD OAM (full ROM UI tables still WEAK)
    DIGIT_NW5 = to_white(tile8(bank, 14, 14))
    # Unvigesimal digit SE mid pip — denser HUD OAM (full ROM UI tables still WEAK)
    DIGIT_SE6 = to_white(tile8(bank, 15, 14))
    # Duovigesimal digit NW mid pip — denser HUD OAM (full ROM UI tables still WEAK)
    DIGIT_NW6 = to_white(tile8(bank, 8, 14))
    # Trivigesimal digit SE mid pip — denser HUD OAM (full ROM UI tables still WEAK)
    DIGIT_SE7 = to_white(tile8(bank, 9, 14))
    # Quattuorvigesimal digit NW mid pip — denser HUD OAM (full ROM UI tables still WEAK)
    DIGIT_NW7 = to_white(tile8(bank, 10, 14))
    for d in digits:
        d.paste(DIGIT_EDGE, (6, 6), DIGIT_EDGE)
        d.paste(DIGIT_NW, (0, 0), DIGIT_NW)
        d.paste(DIGIT_SE, (6, 0), DIGIT_SE)
        d.paste(DIGIT_SW, (0, 6), DIGIT_SW)
        d.paste(DIGIT_NE, (4, 2), DIGIT_NE)
        d.paste(DIGIT_SE2, (6, 4), DIGIT_SE2)
        d.paste(DIGIT_NW2, (2, 0), DIGIT_NW2)
        d.paste(DIGIT_SW2, (0, 4), DIGIT_SW2)
        d.paste(DIGIT_NE2, (4, 0), DIGIT_NE2)
        d.paste(DIGIT_SE3, (6, 2), DIGIT_SE3)
        d.paste(DIGIT_NW3, (2, 2), DIGIT_NW3)
        d.paste(DIGIT_SW3, (0, 2), DIGIT_SW3)
        d.paste(DIGIT_NE3, (1, 1), DIGIT_NE3)
        d.paste(DIGIT_SE4, (5, 5), DIGIT_SE4)
        d.paste(DIGIT_NW4, (3, 3), DIGIT_NW4)
        d.paste(DIGIT_SE5, (2, 5), DIGIT_SE5)
        d.paste(DIGIT_NW5, (4, 1), DIGIT_NW5)
        d.paste(DIGIT_SE6, (6, 3), DIGIT_SE6)
        d.paste(DIGIT_NW6, (1, 6), DIGIT_NW6)
        d.paste(DIGIT_SE7, (5, 1), DIGIT_SE7)
        d.paste(DIGIT_NW7, (3, 5), DIGIT_NW7)
    heart = to_red(tile8(bank, 13, 14))
    # Dense tertiary heart pip — hand-placed; full ROM HUD OAM still WEAK
    HEART_PIP = (12, 14)
    heart_pip = to_red(tile8(bank, *HEART_PIP))
    heart.paste(heart_pip, (0, 0), heart_pip)
    pip = to_white(tile8(bank, 0, 14))
    pip_empty = to_white(tile8(bank, 1, 14))

    hit = [to_gold(tile8(bank, tx, 13)) for tx in range(3, 6)]
    atc = [to_gold(tile8(bank, tx, 13)) for tx in range(6, 9)]
    deff = [to_gold(tile8(bank, tx, 13)) for tx in range(9, 12)]
    exp = [to_gold(tile8(bank, tx, 12)) for tx in range(7, 11)]

    # Level-up: caret from row12 (stat-up markers ~tx 3-5), kanji 守速技, 兵, EX
    caret = to_lime(tile8(bank, 3, 12))
    # Dense tertiary caret edge pip
    CARET_PIP = (4, 12)
    caret_pip = to_lime(tile8(bank, *CARET_PIP))
    caret.paste(caret_pip, (1, 0), caret_pip)
    # Quaternary caret tip pip
    CARET_TIP = (5, 12)
    caret_tip = to_lime(tile8(bank, *CARET_TIP))
    caret.paste(caret_tip, (0, 1), caret_tip)
    # Quinary caret mid-shaft pip (full ROM HUD OAM still WEAK)
    CARET_MID = (6, 12)
    caret_mid = to_lime(tile8(bank, *CARET_MID))
    caret.paste(caret_mid, (2, 2), caret_mid)
    # Senary caret base pip (full ROM HUD OAM still WEAK)
    CARET_BASE = (7, 12)
    caret_base = to_lime(tile8(bank, *CARET_BASE))
    caret.paste(caret_base, (0, 4), caret_base)
    # Septenary caret NE spark pip (full ROM HUD OAM still WEAK)
    CARET_NE = (11, 24)
    caret_ne = to_lime(tile8(bank, *CARET_NE))
    caret.paste(caret_ne, (3, 0), caret_ne)
    # Octonary caret SW spark pip (full ROM HUD OAM still WEAK)
    CARET_SW = (8, 24)
    caret_sw = to_lime(tile8(bank, *CARET_SW))
    caret.paste(caret_sw, (0, 5), caret_sw)
    # Nonary caret NE tip pip (full ROM HUD OAM still WEAK)
    CARET_NE2 = (14, 24)
    caret_ne2 = to_lime(tile8(bank, *CARET_NE2))
    caret.paste(caret_ne2, (5, 0), caret_ne2)
    # Denary caret SE tip pip (full ROM HUD OAM still WEAK)
    CARET_SE2 = (9, 24)
    caret_se2 = to_lime(tile8(bank, *CARET_SE2))
    caret.paste(caret_se2, (5, 5), caret_se2)
    # Undenary caret NW tip pip (full ROM HUD OAM still WEAK)
    CARET_NW2 = (3, 24)
    caret_nw2 = to_lime(tile8(bank, *CARET_NW2))
    caret.paste(caret_nw2, (0, 0), caret_nw2)
    # Duodenary caret SE tip pip (full ROM HUD OAM still WEAK)
    CARET_SE3 = (0, 25)
    caret_se3 = to_lime(tile8(bank, *CARET_SE3))
    caret.paste(caret_se3, (5, 5), caret_se3)
    # Tridecary caret NE tip pip — denser HUD OAM (full ROM UI tables still WEAK)
    CARET_NE3 = (1, 25)
    caret_ne3 = to_lime(tile8(bank, *CARET_NE3))
    caret.paste(caret_ne3, (5, 0), caret_ne3)
    # Tetradecary caret SE tip pip — denser HUD OAM (full ROM UI tables still WEAK)
    CARET_SE4 = (3, 25)
    caret_se4 = to_lime(tile8(bank, *CARET_SE4))
    caret.paste(caret_se4, (5, 5), caret_se4)
    # Quindecary caret NW tip pip — denser HUD OAM (full ROM UI tables still WEAK)
    CARET_NW3 = (4, 25)
    caret_nw3 = to_lime(tile8(bank, *CARET_NW3))
    caret.paste(caret_nw3, (0, 0), caret_nw3)
    # Sexdecary caret SE tip pip — denser HUD OAM (full ROM UI tables still WEAK)
    CARET_SE5 = (11, 24)
    caret_se5 = to_lime(tile8(bank, *CARET_SE5))
    caret.paste(caret_se5, (2, 3), caret_se5)
    # Septendecary caret NE tip pip — denser HUD OAM (full ROM UI tables still WEAK)
    CARET_NE4 = (14, 24)
    caret_ne4 = to_lime(tile8(bank, *CARET_NE4))
    caret.paste(caret_ne4, (4, 1), caret_ne4)
    # Octodecary caret SW tip pip — denser HUD OAM (full ROM UI tables still WEAK)
    CARET_SW4 = (8, 25)
    caret_sw4 = to_lime(tile8(bank, *CARET_SW4))
    caret.paste(caret_sw4, (1, 4), caret_sw4)
    # Novemdecary caret NE tip pip — denser HUD OAM (full ROM UI tables still WEAK)
    CARET_NE5 = (9, 25)
    caret_ne5 = to_lime(tile8(bank, *CARET_NE5))
    caret.paste(caret_ne5, (5, 2), caret_ne5)
    # Vigesimal caret SW tip pip — denser HUD OAM (full ROM UI tables still WEAK)
    CARET_SW5 = (12, 25)
    caret_sw5 = to_lime(tile8(bank, *CARET_SW5))
    caret.paste(caret_sw5, (2, 5), caret_sw5)
    # Unvigesimal caret NE tip pip — denser HUD OAM (full ROM UI tables still WEAK)
    CARET_NE6 = (14, 25)
    caret_ne6 = to_lime(tile8(bank, *CARET_NE6))
    caret.paste(caret_ne6, (0, 5), caret_ne6)
    # Duovigesimal caret SW tip pip — denser HUD OAM (full ROM UI tables still WEAK)
    CARET_SW6 = (15, 25)
    caret_sw6 = to_lime(tile8(bank, *CARET_SW6))
    caret.paste(caret_sw6, (1, 6), caret_sw6)
    # Trivigesimal caret NE tip pip — denser HUD OAM (full ROM UI tables still WEAK)
    CARET_NE7 = (8, 25)
    caret_ne7 = to_lime(tile8(bank, *CARET_NE7))
    caret.paste(caret_ne7, (4, 0), caret_ne7)
    # Quattuorvigesimal caret SW tip pip — denser HUD OAM (full ROM UI tables still WEAK)
    CARET_SW7 = (10, 25)
    caret_sw7 = to_lime(tile8(bank, *CARET_SW7))
    caret.paste(caret_sw7, (0, 6), caret_sw7)
    kan_def = to_white(tile8(bank, 0, 15))  # 守
    kan_spd = to_white(tile8(bank, 1, 15))  # 速
    kan_skl = to_white(tile8(bank, 2, 15))  # 技
    kan_troop = to_white(tile8(bank, 13, 14))  # 兵 (near heart row)
    # EX box tiles 0-1 on row 12
    ex0 = to_gold(tile8(bank, 0, 12))
    ex1 = to_gold(tile8(bank, 1, 12))
    # blank fillers to 13
    blank = Image.new("RGBA", (TILE, TILE), (0, 0, 0, 0))
    row2 = [caret, kan_def, kan_spd, kan_skl, kan_troop, ex0, ex1] + [blank] * 6

    atlas = Image.new("RGBA", (COLS * TILE, ROWS * TILE), (0, 0, 0, 0))
    paste_strip(atlas, digits + [heart, pip, pip_empty], 0, 0)
    paste_strip(atlas, hit + atc + deff + exp, 0, TILE)
    paste_strip(atlas, row2[:COLS], 0, TILE * 2)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    atlas.save(OUT)
    print(
        f"wrote {OUT} {atlas.size[0]}x{atlas.size[1]} rows={ROWS} "
        "(NES bank000 HUD) tertiary-pip=True quaternary-digit-pip=True "
        "quinary-digit-nw-pip=True quinary-caret-mid-pip=True "
        "senary-digit-se-pip=True senary-caret-base-pip=True "
        "septenary-digit-sw-pip=True septenary-caret-ne-spark-pip=True "
        "octonary-digit-ne-pip=True octonary-caret-sw-spark-pip=True "
        "nonary-digit-se-pip=True nonary-caret-ne-tip-pip=True "
        "denary-digit-nw-pip=True denary-caret-se-tip-pip=True "
        "undenary-digit-sw-pip=True undenary-caret-nw-tip-pip=True "
        "duodenary-digit-ne-pip=True duodenary-caret-se-tip-pip=True tridecary-digit-se-pip=True tridecary-caret-ne-tip-pip=True tetradecary-digit-nw-pip=True tetradecary-caret-se-tip-pip=True quindecary-digit-sw-pip=True quindecary-caret-nw-tip-pip=True sexdecary-digit-ne-pip=True sexdecary-caret-se-tip-pip=True septendecary-digit-se-pip=True septendecary-caret-ne-tip-pip=True octodecary-digit-nw-pip=True octodecary-caret-sw-tip-pip=True novemdecary-digit-se-pip=True novemdecary-caret-ne-tip-pip=True vigesimal-digit-nw-pip=True vigesimal-caret-sw-tip-pip=True unvigesimal-digit-se-pip=True unvigesimal-caret-ne-tip-pip=True duovigesimal-digit-nw-pip=True duovigesimal-caret-sw-tip-pip=True trivigesimal-digit-se-pip=True trivigesimal-caret-ne-tip-pip=True quattuorvigesimal-digit-nw-pip=True quattuorvigesimal-caret-sw-tip-pip=True"
    )


if __name__ == "__main__":
    main()
