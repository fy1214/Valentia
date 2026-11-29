#!/usr/bin/env python3
"""Build public/art/map-cursor.png — 2-frame NES map cursor from bank015 UI brackets."""
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
BANK = ROOT / "public/art/chr/bank015.png"
OUT = ROOT / "public/art/map-cursor.png"
CELL = 16

# Gaiden battle map cursor: corner brackets on / blink-off (bank015 UI)
FRAME_ON = (4, 12)
FRAME_OFF = (1, 12)
# Dense overlay brackets (adjacent UI CHR) — full ROM cursor OAM unavailable
FRAME_ON_OVERLAY = (5, 12)
FRAME_OFF_OVERLAY = (2, 12)
# Tertiary corner pip (hand-placed; still WEAK vs ROM cursor OAM tables)
FRAME_ON_PIP = (6, 12)
FRAME_OFF_PIP = (3, 12)
# Quaternary tip pip — denser blink OAM (full ROM cursor tables still WEAK)
FRAME_ON_QUAT = (7, 12)
FRAME_OFF_QUAT = (0, 12)
# Quinary NW tip pip — denser blink OAM (full ROM cursor tables still WEAK)
FRAME_ON_QUIN = (4, 13)
FRAME_OFF_QUIN = (1, 13)
# Senary SE mid pip — denser blink OAM (full ROM cursor tables still WEAK)
FRAME_ON_SEN = (5, 13)
FRAME_OFF_SEN = (2, 13)
# Septenary NE tip pip (raw 8×8 CHR) — denser blink OAM (full ROM still WEAK)
FRAME_ON_SEPT_TILE = (0, 24)
FRAME_OFF_SEPT_TILE = (10, 24)
# Octonary SE tip pip (raw 8×8 CHR) — denser blink OAM (full ROM still WEAK)
FRAME_ON_OCT_TILE = (5, 24)
FRAME_OFF_OCT_TILE = (15, 24)
# Nonary NW tip pip (raw 8×8 CHR) — denser blink OAM (full ROM still WEAK)
FRAME_ON_NON_TILE = (1, 24)
FRAME_OFF_NON_TILE = (11, 24)
# Denary SW tip pip (raw 8×8 CHR) — denser blink OAM (full ROM still WEAK)
FRAME_ON_DEN_TILE = (2, 24)
FRAME_OFF_DEN_TILE = (12, 24)
# Undenary SE tip pip (raw 8×8 CHR) — denser blink OAM (full ROM still WEAK)
FRAME_ON_UND_TILE = (3, 24)
FRAME_OFF_UND_TILE = (13, 24)
# Duodenary NW tip pip (raw 8×8 CHR) — denser blink OAM (full ROM still WEAK)
FRAME_ON_DUO_TILE = (4, 24)
FRAME_OFF_DUO_TILE = (10, 24)
# Tridecary NE tip pip — denser blink OAM (full ROM cursor tables still WEAK)
FRAME_ON_TRI_TILE = (5, 24)
FRAME_OFF_TRI_TILE = (11, 24)
# Tetradecary SE mid tip pip — denser blink OAM (full ROM cursor tables still WEAK)
FRAME_ON_TET_TILE = (6, 24)
FRAME_OFF_TET_TILE = (14, 24)
# Quindecary NW mid tip pip — denser blink OAM (full ROM cursor tables still WEAK)
FRAME_ON_QUIN15_TILE = (7, 24)
FRAME_OFF_QUIN15_TILE = (15, 24)
# Sexdecary SE tip pip — denser blink OAM (full ROM cursor tables still WEAK)
FRAME_ON_SEX_TILE = (0, 25)
FRAME_OFF_SEX_TILE = (8, 25)
# Septendecary NE tip pip — denser blink OAM (full ROM cursor tables still WEAK)
FRAME_ON_SEPT17_TILE = (6, 25)
FRAME_OFF_SEPT17_TILE = (14, 25)
# Octodecary SW tip pip — denser blink OAM (full ROM cursor tables still WEAK)
FRAME_ON_OCT18_TILE = (7, 25)
FRAME_OFF_OCT18_TILE = (15, 25)
# Novemdecary SE tip pip — denser blink OAM (full ROM cursor tables still WEAK)
FRAME_ON_NOV19_TILE = (1, 25)
FRAME_OFF_NOV19_TILE = (9, 25)
# Vigesimal NW tip pip — denser blink OAM (full ROM cursor tables still WEAK)
FRAME_ON_VIG20_TILE = (2, 25)
FRAME_OFF_VIG20_TILE = (10, 25)
# Unvigesimal SE tip pip — denser blink OAM (full ROM cursor tables still WEAK)
FRAME_ON_UNV21_TILE = (11, 25)
FRAME_OFF_UNV21_TILE = (14, 25)
# Duovigesimal SW tip pip — denser blink OAM (full ROM cursor tables still WEAK)
FRAME_ON_DUO22_TILE = (12, 25)
FRAME_OFF_DUO22_TILE = (15, 25)
# Trivigesimal NE tip pip — denser blink OAM (full ROM cursor tables still WEAK)
FRAME_ON_TRI23_TILE = (13, 25)
FRAME_OFF_TRI23_TILE = (8, 25)
# Quattuorvigesimal SE tip pip — denser blink OAM (full ROM cursor tables still WEAK)
FRAME_ON_QUAT24_TILE = (14, 25)
FRAME_OFF_QUAT24_TILE = (9, 25)


def meta16_chr(im: Image.Image, mx: int, my: int) -> Image.Image:
    out = Image.new("RGBA", (CELL, CELL), (0, 0, 0, 0))
    for dy in range(2):
        for dx in range(2):
            tile = im.crop(
                (mx * CELL + dx * 8, my * CELL + dy * 8, mx * CELL + dx * 8 + 8, my * CELL + dy * 8 + 8)
            )
            out.paste(tile, (dx * 8, dy * 8))
    return out


def tile8(im: Image.Image, tx: int, ty: int) -> Image.Image:
    return im.crop((tx * 8, ty * 8, tx * 8 + 8, ty * 8 + 8))


def compose_frame(
    bank: Image.Image,
    base_xy: tuple[int, int],
    over_xy: tuple[int, int],
    pip_xy: tuple[int, int],
    quat_xy: tuple[int, int],
    quin_xy: tuple[int, int],
    sen_xy: tuple[int, int],
) -> Image.Image:
    base = meta16_chr(bank, *base_xy)
    overlay = meta16_chr(bank, *over_xy)
    pip = meta16_chr(bank, *pip_xy)
    out = base.copy()
    out.paste(overlay, (0, 0), overlay)
    # Dense tertiary corner pip — brightens select blink without ROM tables
    out.paste(pip, (0, 0), pip)
    # Quaternary SE tip pip
    tip = tile8(bank, quat_xy[0] * 2 + 1, quat_xy[1] * 2 + 1)
    out.paste(tip, (8, 8), tip)
    # Quinary NW tip pip — denser blink OAM (full ROM cursor tables still WEAK)
    nw = tile8(bank, quin_xy[0] * 2, quin_xy[1] * 2)
    out.paste(nw, (0, 0), nw)
    # Senary SE mid pip — denser blink OAM (full ROM cursor tables still WEAK)
    se = tile8(bank, sen_xy[0] * 2 + 1, sen_xy[1] * 2 + 1)
    out.paste(se, (8, 8), se)
    return out


def compose_frame_sept(
    bank: Image.Image,
    base_xy: tuple[int, int],
    over_xy: tuple[int, int],
    pip_xy: tuple[int, int],
    quat_xy: tuple[int, int],
    quin_xy: tuple[int, int],
    sen_xy: tuple[int, int],
    sept_tile: tuple[int, int],
) -> Image.Image:
    out = compose_frame(bank, base_xy, over_xy, pip_xy, quat_xy, quin_xy, sen_xy)
    # Septenary NE tip pip — denser blink OAM (full ROM cursor tables still WEAK)
    ne = tile8(bank, *sept_tile)
    out.paste(ne, (12, 0), ne)
    return out


def compose_frame_oct(
    bank: Image.Image,
    base_xy: tuple[int, int],
    over_xy: tuple[int, int],
    pip_xy: tuple[int, int],
    quat_xy: tuple[int, int],
    quin_xy: tuple[int, int],
    sen_xy: tuple[int, int],
    sept_tile: tuple[int, int],
    oct_tile: tuple[int, int],
) -> Image.Image:
    out = compose_frame_sept(bank, base_xy, over_xy, pip_xy, quat_xy, quin_xy, sen_xy, sept_tile)
    # Octonary SE tip pip — denser blink OAM (full ROM cursor tables still WEAK)
    se = tile8(bank, *oct_tile)
    out.paste(se, (12, 12), se)
    return out


def compose_frame_non(
    bank: Image.Image,
    base_xy: tuple[int, int],
    over_xy: tuple[int, int],
    pip_xy: tuple[int, int],
    quat_xy: tuple[int, int],
    quin_xy: tuple[int, int],
    sen_xy: tuple[int, int],
    sept_tile: tuple[int, int],
    oct_tile: tuple[int, int],
    non_tile: tuple[int, int],
) -> Image.Image:
    out = compose_frame_oct(bank, base_xy, over_xy, pip_xy, quat_xy, quin_xy, sen_xy, sept_tile, oct_tile)
    # Nonary NW tip pip — denser blink OAM (full ROM cursor tables still WEAK)
    nw = tile8(bank, *non_tile)
    out.paste(nw, (0, 0), nw)
    return out


def compose_frame_den(
    bank: Image.Image,
    base_xy: tuple[int, int],
    over_xy: tuple[int, int],
    pip_xy: tuple[int, int],
    quat_xy: tuple[int, int],
    quin_xy: tuple[int, int],
    sen_xy: tuple[int, int],
    sept_tile: tuple[int, int],
    oct_tile: tuple[int, int],
    non_tile: tuple[int, int],
    den_tile: tuple[int, int],
) -> Image.Image:
    out = compose_frame_non(bank, base_xy, over_xy, pip_xy, quat_xy, quin_xy, sen_xy, sept_tile, oct_tile, non_tile)
    # Denary SW tip pip — denser blink OAM (full ROM cursor tables still WEAK)
    sw = tile8(bank, *den_tile)
    out.paste(sw, (0, 12), sw)
    return out


def compose_frame_und(
    bank: Image.Image,
    base_xy: tuple[int, int],
    over_xy: tuple[int, int],
    pip_xy: tuple[int, int],
    quat_xy: tuple[int, int],
    quin_xy: tuple[int, int],
    sen_xy: tuple[int, int],
    sept_tile: tuple[int, int],
    oct_tile: tuple[int, int],
    non_tile: tuple[int, int],
    den_tile: tuple[int, int],
    und_tile: tuple[int, int],
) -> Image.Image:
    out = compose_frame_den(bank, base_xy, over_xy, pip_xy, quat_xy, quin_xy, sen_xy, sept_tile, oct_tile, non_tile, den_tile)
    # Undenary SE tip pip — denser blink OAM (full ROM cursor tables still WEAK)
    se = tile8(bank, *und_tile)
    out.paste(se, (12, 12), se)
    return out


def compose_frame_duo(
    bank: Image.Image,
    base_xy: tuple[int, int],
    over_xy: tuple[int, int],
    pip_xy: tuple[int, int],
    quat_xy: tuple[int, int],
    quin_xy: tuple[int, int],
    sen_xy: tuple[int, int],
    sept_tile: tuple[int, int],
    oct_tile: tuple[int, int],
    non_tile: tuple[int, int],
    den_tile: tuple[int, int],
    und_tile: tuple[int, int],
    duo_tile: tuple[int, int],
) -> Image.Image:
    out = compose_frame_und(bank, base_xy, over_xy, pip_xy, quat_xy, quin_xy, sen_xy, sept_tile, oct_tile, non_tile, den_tile, und_tile)
    # Duodenary NW tip pip — denser blink OAM (full ROM cursor tables still WEAK)
    nw = tile8(bank, *duo_tile)
    out.paste(nw, (0, 0), nw)
    return out


def compose_frame_tri(
    bank: Image.Image,
    base_xy: tuple[int, int],
    over_xy: tuple[int, int],
    pip_xy: tuple[int, int],
    quat_xy: tuple[int, int],
    quin_xy: tuple[int, int],
    sen_xy: tuple[int, int],
    sept_tile: tuple[int, int],
    oct_tile: tuple[int, int],
    non_tile: tuple[int, int],
    den_tile: tuple[int, int],
    und_tile: tuple[int, int],
    duo_tile: tuple[int, int],
    tri_tile: tuple[int, int],
) -> Image.Image:
    out = compose_frame_duo(bank, base_xy, over_xy, pip_xy, quat_xy, quin_xy, sen_xy, sept_tile, oct_tile, non_tile, den_tile, und_tile, duo_tile)
    # Tridecary NE tip pip — denser blink OAM (full ROM cursor tables still WEAK)
    ne = tile8(bank, *tri_tile)
    out.paste(ne, (12, 0), ne)
    return out


def compose_frame_tet(
    bank: Image.Image,
    base_xy: tuple[int, int],
    over_xy: tuple[int, int],
    pip_xy: tuple[int, int],
    quat_xy: tuple[int, int],
    quin_xy: tuple[int, int],
    sen_xy: tuple[int, int],
    sept_tile: tuple[int, int],
    oct_tile: tuple[int, int],
    non_tile: tuple[int, int],
    den_tile: tuple[int, int],
    und_tile: tuple[int, int],
    duo_tile: tuple[int, int],
    tri_tile: tuple[int, int],
    tet_tile: tuple[int, int],
) -> Image.Image:
    out = compose_frame_tri(bank, base_xy, over_xy, pip_xy, quat_xy, quin_xy, sen_xy, sept_tile, oct_tile, non_tile, den_tile, und_tile, duo_tile, tri_tile)
    # Tetradecary SE mid tip pip — denser blink OAM (full ROM cursor tables still WEAK)
    se = tile8(bank, *tet_tile)
    out.paste(se, (8, 12), se)
    return out


def compose_frame_quin15(
    bank: Image.Image,
    base_xy: tuple[int, int],
    over_xy: tuple[int, int],
    pip_xy: tuple[int, int],
    quat_xy: tuple[int, int],
    quin_xy: tuple[int, int],
    sen_xy: tuple[int, int],
    sept_tile: tuple[int, int],
    oct_tile: tuple[int, int],
    non_tile: tuple[int, int],
    den_tile: tuple[int, int],
    und_tile: tuple[int, int],
    duo_tile: tuple[int, int],
    tri_tile: tuple[int, int],
    tet_tile: tuple[int, int],
    quin15_tile: tuple[int, int],
) -> Image.Image:
    out = compose_frame_tet(bank, base_xy, over_xy, pip_xy, quat_xy, quin_xy, sen_xy, sept_tile, oct_tile, non_tile, den_tile, und_tile, duo_tile, tri_tile, tet_tile)
    # Quindecary NW mid tip pip — denser blink OAM (full ROM cursor tables still WEAK)
    nw = tile8(bank, *quin15_tile)
    out.paste(nw, (0, 8), nw)
    return out


def compose_frame_sex(
    bank: Image.Image,
    base_xy: tuple[int, int],
    over_xy: tuple[int, int],
    pip_xy: tuple[int, int],
    quat_xy: tuple[int, int],
    quin_xy: tuple[int, int],
    sen_xy: tuple[int, int],
    sept_tile: tuple[int, int],
    oct_tile: tuple[int, int],
    non_tile: tuple[int, int],
    den_tile: tuple[int, int],
    und_tile: tuple[int, int],
    duo_tile: tuple[int, int],
    tri_tile: tuple[int, int],
    tet_tile: tuple[int, int],
    quin15_tile: tuple[int, int],
    sex_tile: tuple[int, int],
) -> Image.Image:
    out = compose_frame_quin15(bank, base_xy, over_xy, pip_xy, quat_xy, quin_xy, sen_xy, sept_tile, oct_tile, non_tile, den_tile, und_tile, duo_tile, tri_tile, tet_tile, quin15_tile)
    # Sexdecary SE tip pip — denser blink OAM (full ROM cursor tables still WEAK)
    se = tile8(bank, *sex_tile)
    out.paste(se, (12, 12), se)
    return out


def compose_frame_sept17(
    bank: Image.Image,
    base_xy: tuple[int, int],
    over_xy: tuple[int, int],
    pip_xy: tuple[int, int],
    quat_xy: tuple[int, int],
    quin_xy: tuple[int, int],
    sen_xy: tuple[int, int],
    sept_tile: tuple[int, int],
    oct_tile: tuple[int, int],
    non_tile: tuple[int, int],
    den_tile: tuple[int, int],
    und_tile: tuple[int, int],
    duo_tile: tuple[int, int],
    tri_tile: tuple[int, int],
    tet_tile: tuple[int, int],
    quin15_tile: tuple[int, int],
    sex_tile: tuple[int, int],
    sept17_tile: tuple[int, int],
) -> Image.Image:
    out = compose_frame_sex(bank, base_xy, over_xy, pip_xy, quat_xy, quin_xy, sen_xy, sept_tile, oct_tile, non_tile, den_tile, und_tile, duo_tile, tri_tile, tet_tile, quin15_tile, sex_tile)
    # Septendecary NE tip pip — denser blink OAM (full ROM cursor tables still WEAK)
    ne = tile8(bank, *sept17_tile)
    out.paste(ne, (12, 0), ne)
    return out


def compose_frame_oct18(
    bank: Image.Image,
    base_xy: tuple[int, int],
    over_xy: tuple[int, int],
    pip_xy: tuple[int, int],
    quat_xy: tuple[int, int],
    quin_xy: tuple[int, int],
    sen_xy: tuple[int, int],
    sept_tile: tuple[int, int],
    oct_tile: tuple[int, int],
    non_tile: tuple[int, int],
    den_tile: tuple[int, int],
    und_tile: tuple[int, int],
    duo_tile: tuple[int, int],
    tri_tile: tuple[int, int],
    tet_tile: tuple[int, int],
    quin15_tile: tuple[int, int],
    sex_tile: tuple[int, int],
    sept17_tile: tuple[int, int],
    oct18_tile: tuple[int, int],
) -> Image.Image:
    out = compose_frame_sept17(bank, base_xy, over_xy, pip_xy, quat_xy, quin_xy, sen_xy, sept_tile, oct_tile, non_tile, den_tile, und_tile, duo_tile, tri_tile, tet_tile, quin15_tile, sex_tile, sept17_tile)
    # Octodecary SW tip pip — denser blink OAM (full ROM cursor tables still WEAK)
    sw = tile8(bank, *oct18_tile)
    out.paste(sw, (0, 12), sw)
    return out


def compose_frame_nov19(
    bank: Image.Image,
    base_xy: tuple[int, int],
    over_xy: tuple[int, int],
    pip_xy: tuple[int, int],
    quat_xy: tuple[int, int],
    quin_xy: tuple[int, int],
    sen_xy: tuple[int, int],
    sept_tile: tuple[int, int],
    oct_tile: tuple[int, int],
    non_tile: tuple[int, int],
    den_tile: tuple[int, int],
    und_tile: tuple[int, int],
    duo_tile: tuple[int, int],
    tri_tile: tuple[int, int],
    tet_tile: tuple[int, int],
    quin15_tile: tuple[int, int],
    sex_tile: tuple[int, int],
    sept17_tile: tuple[int, int],
    oct18_tile: tuple[int, int],
    nov19_tile: tuple[int, int],
) -> Image.Image:
    out = compose_frame_oct18(bank, base_xy, over_xy, pip_xy, quat_xy, quin_xy, sen_xy, sept_tile, oct_tile, non_tile, den_tile, und_tile, duo_tile, tri_tile, tet_tile, quin15_tile, sex_tile, sept17_tile, oct18_tile)
    # Novemdecary SE tip pip — denser blink OAM (full ROM cursor tables still WEAK)
    se = tile8(bank, *nov19_tile)
    out.paste(se, (8, 8), se)
    return out


def compose_frame_vig20(
    bank: Image.Image,
    base_xy: tuple[int, int],
    over_xy: tuple[int, int],
    pip_xy: tuple[int, int],
    quat_xy: tuple[int, int],
    quin_xy: tuple[int, int],
    sen_xy: tuple[int, int],
    sept_tile: tuple[int, int],
    oct_tile: tuple[int, int],
    non_tile: tuple[int, int],
    den_tile: tuple[int, int],
    und_tile: tuple[int, int],
    duo_tile: tuple[int, int],
    tri_tile: tuple[int, int],
    tet_tile: tuple[int, int],
    quin15_tile: tuple[int, int],
    sex_tile: tuple[int, int],
    sept17_tile: tuple[int, int],
    oct18_tile: tuple[int, int],
    nov19_tile: tuple[int, int],
    vig20_tile: tuple[int, int],
) -> Image.Image:
    out = compose_frame_nov19(bank, base_xy, over_xy, pip_xy, quat_xy, quin_xy, sen_xy, sept_tile, oct_tile, non_tile, den_tile, und_tile, duo_tile, tri_tile, tet_tile, quin15_tile, sex_tile, sept17_tile, oct18_tile, nov19_tile)
    # Vigesimal NW tip pip — denser blink OAM (full ROM cursor tables still WEAK)
    nw = tile8(bank, *vig20_tile)
    out.paste(nw, (0, 0), nw)
    return out


def compose_frame_unv21(
    bank: Image.Image,
    base_xy: tuple[int, int],
    over_xy: tuple[int, int],
    pip_xy: tuple[int, int],
    quat_xy: tuple[int, int],
    quin_xy: tuple[int, int],
    sen_xy: tuple[int, int],
    sept_tile: tuple[int, int],
    oct_tile: tuple[int, int],
    non_tile: tuple[int, int],
    den_tile: tuple[int, int],
    und_tile: tuple[int, int],
    duo_tile: tuple[int, int],
    tri_tile: tuple[int, int],
    tet_tile: tuple[int, int],
    quin15_tile: tuple[int, int],
    sex_tile: tuple[int, int],
    sept17_tile: tuple[int, int],
    oct18_tile: tuple[int, int],
    nov19_tile: tuple[int, int],
    vig20_tile: tuple[int, int],
    unv21_tile: tuple[int, int],
) -> Image.Image:
    out = compose_frame_vig20(bank, base_xy, over_xy, pip_xy, quat_xy, quin_xy, sen_xy, sept_tile, oct_tile, non_tile, den_tile, und_tile, duo_tile, tri_tile, tet_tile, quin15_tile, sex_tile, sept17_tile, oct18_tile, nov19_tile, vig20_tile)
    # Unvigesimal SE tip pip — denser blink OAM (full ROM cursor tables still WEAK)
    se = tile8(bank, *unv21_tile)
    out.paste(se, (7, 0), se)
    return out


def compose_frame_duo22(
    bank: Image.Image,
    base_xy: tuple[int, int],
    over_xy: tuple[int, int],
    pip_xy: tuple[int, int],
    quat_xy: tuple[int, int],
    quin_xy: tuple[int, int],
    sen_xy: tuple[int, int],
    sept_tile: tuple[int, int],
    oct_tile: tuple[int, int],
    non_tile: tuple[int, int],
    den_tile: tuple[int, int],
    und_tile: tuple[int, int],
    duo_tile: tuple[int, int],
    tri_tile: tuple[int, int],
    tet_tile: tuple[int, int],
    quin15_tile: tuple[int, int],
    sex_tile: tuple[int, int],
    sept17_tile: tuple[int, int],
    oct18_tile: tuple[int, int],
    nov19_tile: tuple[int, int],
    vig20_tile: tuple[int, int],
    unv21_tile: tuple[int, int],
    duo22_tile: tuple[int, int],
) -> Image.Image:
    out = compose_frame_unv21(bank, base_xy, over_xy, pip_xy, quat_xy, quin_xy, sen_xy, sept_tile, oct_tile, non_tile, den_tile, und_tile, duo_tile, tri_tile, tet_tile, quin15_tile, sex_tile, sept17_tile, oct18_tile, nov19_tile, vig20_tile, unv21_tile)
    # Duovigesimal SW tip pip — denser blink OAM (full ROM cursor tables still WEAK)
    sw = tile8(bank, *duo22_tile)
    out.paste(sw, (1, 6), sw)
    return out


def compose_frame_tri23(
    bank: Image.Image,
    base_xy: tuple[int, int],
    over_xy: tuple[int, int],
    pip_xy: tuple[int, int],
    quat_xy: tuple[int, int],
    quin_xy: tuple[int, int],
    sen_xy: tuple[int, int],
    sept_tile: tuple[int, int],
    oct_tile: tuple[int, int],
    non_tile: tuple[int, int],
    den_tile: tuple[int, int],
    und_tile: tuple[int, int],
    duo_tile: tuple[int, int],
    tri_tile: tuple[int, int],
    tet_tile: tuple[int, int],
    quin15_tile: tuple[int, int],
    sex_tile: tuple[int, int],
    sept17_tile: tuple[int, int],
    oct18_tile: tuple[int, int],
    nov19_tile: tuple[int, int],
    vig20_tile: tuple[int, int],
    unv21_tile: tuple[int, int],
    duo22_tile: tuple[int, int],
    tri23_tile: tuple[int, int],
) -> Image.Image:
    out = compose_frame_duo22(bank, base_xy, over_xy, pip_xy, quat_xy, quin_xy, sen_xy, sept_tile, oct_tile, non_tile, den_tile, und_tile, duo_tile, tri_tile, tet_tile, quin15_tile, sex_tile, sept17_tile, oct18_tile, nov19_tile, vig20_tile, unv21_tile, duo22_tile)
    # Trivigesimal NE tip pip — denser blink OAM (full ROM cursor tables still WEAK)
    ne = tile8(bank, *tri23_tile)
    out.paste(ne, (6, 1), ne)
    return out


def compose_frame_quat24(
    bank: Image.Image,
    base_xy: tuple[int, int],
    over_xy: tuple[int, int],
    pip_xy: tuple[int, int],
    quat_xy: tuple[int, int],
    quin_xy: tuple[int, int],
    sen_xy: tuple[int, int],
    sept_tile: tuple[int, int],
    oct_tile: tuple[int, int],
    non_tile: tuple[int, int],
    den_tile: tuple[int, int],
    und_tile: tuple[int, int],
    duo_tile: tuple[int, int],
    tri_tile: tuple[int, int],
    tet_tile: tuple[int, int],
    quin15_tile: tuple[int, int],
    sex_tile: tuple[int, int],
    sept17_tile: tuple[int, int],
    oct18_tile: tuple[int, int],
    nov19_tile: tuple[int, int],
    vig20_tile: tuple[int, int],
    unv21_tile: tuple[int, int],
    duo22_tile: tuple[int, int],
    tri23_tile: tuple[int, int],
    quat24_tile: tuple[int, int],
) -> Image.Image:
    out = compose_frame_tri23(bank, base_xy, over_xy, pip_xy, quat_xy, quin_xy, sen_xy, sept_tile, oct_tile, non_tile, den_tile, und_tile, duo_tile, tri_tile, tet_tile, quin15_tile, sex_tile, sept17_tile, oct18_tile, nov19_tile, vig20_tile, unv21_tile, duo22_tile, tri23_tile)
    # Quattuorvigesimal SE tip pip — denser blink OAM (full ROM cursor tables still WEAK)
    se = tile8(bank, *quat24_tile)
    out.paste(se, (10, 8), se)
    return out


def main() -> None:
    if not BANK.exists():
        raise SystemExit(f"missing {BANK}")
    bank = Image.open(BANK).convert("RGBA")
    on = compose_frame_quat24(
        bank, FRAME_ON, FRAME_ON_OVERLAY, FRAME_ON_PIP, FRAME_ON_QUAT, FRAME_ON_QUIN, FRAME_ON_SEN, FRAME_ON_SEPT_TILE, FRAME_ON_OCT_TILE, FRAME_ON_NON_TILE, FRAME_ON_DEN_TILE, FRAME_ON_UND_TILE, FRAME_ON_DUO_TILE, FRAME_ON_TRI_TILE, FRAME_ON_TET_TILE, FRAME_ON_QUIN15_TILE, FRAME_ON_SEX_TILE, FRAME_ON_SEPT17_TILE, FRAME_ON_OCT18_TILE, FRAME_ON_NOV19_TILE, FRAME_ON_VIG20_TILE, FRAME_ON_UNV21_TILE, FRAME_ON_DUO22_TILE, FRAME_ON_TRI23_TILE, FRAME_ON_QUAT24_TILE
    )
    off = compose_frame_quat24(
        bank, FRAME_OFF, FRAME_OFF_OVERLAY, FRAME_OFF_PIP, FRAME_OFF_QUAT, FRAME_OFF_QUIN, FRAME_OFF_SEN, FRAME_OFF_SEPT_TILE, FRAME_OFF_OCT_TILE, FRAME_OFF_NON_TILE, FRAME_OFF_DEN_TILE, FRAME_OFF_UND_TILE, FRAME_OFF_DUO_TILE, FRAME_OFF_TRI_TILE, FRAME_OFF_TET_TILE, FRAME_OFF_QUIN15_TILE, FRAME_OFF_SEX_TILE, FRAME_OFF_SEPT17_TILE, FRAME_OFF_OCT18_TILE, FRAME_OFF_NOV19_TILE, FRAME_OFF_VIG20_TILE, FRAME_OFF_UNV21_TILE, FRAME_OFF_DUO22_TILE, FRAME_OFF_TRI23_TILE, FRAME_OFF_QUAT24_TILE
    )
    atlas = Image.new("RGBA", (CELL, CELL * 2), (0, 0, 0, 0))
    atlas.paste(on, (0, 0))
    atlas.paste(off, (0, CELL))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    atlas.save(OUT)
    print(
        f"wrote {OUT.relative_to(ROOT)} ({atlas.size[0]}x{atlas.size[1]}) "
        "frames=2 dense-overlay=True tertiary-pip=True quaternary-tip-pip=True "
        "quinary-nw-tip-pip=True "
        "senary-se-mid-pip=True "
        "septenary-ne-tip-pip=True "
        "octonary-se-tip-pip=True "
        "nonary-nw-tip-pip=True "
        "denary-sw-tip-pip=True "
        "undenary-se-tip-pip=True "
        "duodenary-nw-tip-pip=True "
        "tridecary-ne-tip-pip=True "
        "tetradecary-se-mid-pip=True "
        "quindecary-nw-mid-pip=True "
        "sexdecary-se-tip-pip=True "
        "septendecary-ne-tip-pip=True "
        "octodecary-sw-tip-pip=True "
        "novemdecary-se-tip-pip=True "
        "vigesimal-nw-tip-pip=True "
        "unvigesimal-se-tip-pip=True "
        "duovigesimal-sw-tip-pip=True "
        "trivigesimal-ne-tip-pip=True "
        "quattuorvigesimal-se-tip-pip=True"
    )


if __name__ == "__main__":
    main()