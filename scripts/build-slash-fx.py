#!/usr/bin/env python3
"""Build public/art/slash-fx.png — NES CHR melee slash / bow dart / hit spark frames.

Layout: 3 rows × 4 frames × 16×16
  Row 0 MELEE — bank002 diagonal slash metas
  Row 1 BOW    — bank001 / bank011 projectile-ish metas
  Row 2 SPARK  — bank007 row-3 impact spark metas
"""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ART = ROOT / "public/art/chr"
OUT = ROOT / "public/art/slash-fx.png"
CELL = 16
FRAMES = 4
ROWS = 3

MELEE = [
    ("bank002", 0, 8),
    ("bank002", 1, 8),
    ("bank002", 2, 8),
    ("bank002", 0, 12),
]
BOW = [
    ("bank001", 0, 6),
    ("bank001", 1, 6),
    ("bank001", 2, 6),
    ("bank011", 6, 2),
]
SPARK = [
    ("bank007", 0, 3),
    ("bank007", 1, 3),
    ("bank007", 2, 3),
    ("bank007", 3, 3),
]

# Dense CHR overlays (second meta) — full ROM slash OAM tables unavailable.
MELEE_OVERLAY = [
    ("bank002", 3, 8),
    ("bank002", 4, 8),
    ("bank002", 5, 8),
    ("bank002", 1, 12),
]
BOW_OVERLAY = [
    ("bank001", 3, 6),
    ("bank001", 4, 6),
    ("bank001", 5, 6),
    ("bank011", 7, 2),
]
SPARK_OVERLAY = [
    ("bank007", 4, 3),
    ("bank007", 5, 3),
    ("bank007", 6, 3),
    ("bank007", 7, 3),
]
# Tertiary edge pips — hand-placed; full ROM slash OAM tables still WEAK
MELEE_PIP = [
    ("bank002", 6, 8),
    ("bank002", 7, 8),
    ("bank002", 6, 12),
    ("bank002", 2, 12),
]
BOW_PIP = [
    ("bank001", 6, 6),
    ("bank001", 7, 6),
    ("bank001", 0, 7),
    ("bank011", 5, 2),
]
SPARK_PIP = [
    ("bank007", 0, 4),
    ("bank007", 1, 4),
    ("bank007", 2, 4),
    ("bank007", 3, 4),
]
# Quaternary tip pips (8×8 tile indices) — denser slash OAM (full ROM still WEAK)
MELEE_QUAT = [
    ("bank002", 14, 17),
    ("bank002", 15, 17),
    ("bank002", 14, 25),
    ("bank002", 15, 25),
]
BOW_QUAT = [
    ("bank001", 14, 13),
    ("bank001", 15, 13),
    ("bank001", 0, 15),
    ("bank011", 12, 5),
]
SPARK_QUAT = [
    ("bank007", 8, 9),
    ("bank007", 9, 9),
    ("bank007", 10, 9),
    ("bank007", 11, 9),
]
# Quinary NW tip pips (8×8) — denser slash OAM (full ROM still WEAK)
MELEE_QUIN = [
    ("bank002", 12, 17),
    ("bank002", 13, 17),
    ("bank002", 12, 25),
    ("bank002", 13, 25),
]
BOW_QUIN = [
    ("bank001", 12, 13),
    ("bank001", 13, 13),
    ("bank001", 1, 15),
    ("bank011", 13, 5),
]
SPARK_QUIN = [
    ("bank007", 4, 9),
    ("bank007", 5, 9),
    ("bank007", 6, 9),
    ("bank007", 7, 9),
]
# Senary SE mid pips (8×8) — denser slash OAM (full ROM still WEAK)
MELEE_SEN = [
    ("bank002", 14, 18),
    ("bank002", 15, 18),
    ("bank002", 14, 26),
    ("bank002", 15, 26),
]
BOW_SEN = [
    ("bank001", 14, 14),
    ("bank001", 15, 14),
    ("bank001", 2, 15),
    ("bank011", 14, 5),
]
SPARK_SEN = [
    ("bank007", 12, 9),
    ("bank007", 13, 9),
    ("bank007", 14, 9),
    ("bank007", 15, 9),
]
# Septenary SW mid pips (8×8) — denser slash OAM (full ROM still WEAK)
MELEE_SEPT = [
    ("bank002", 12, 18),
    ("bank002", 13, 18),
    ("bank002", 12, 26),
    ("bank002", 13, 26),
]
BOW_SEPT = [
    ("bank001", 12, 14),
    ("bank001", 13, 14),
    ("bank001", 3, 15),
    ("bank011", 15, 5),
]
SPARK_SEPT = [
    ("bank007", 8, 9),
    ("bank007", 9, 9),
    ("bank007", 10, 9),
    ("bank007", 11, 9),
]
# Octonary NE mid pips (8×8) — denser slash OAM (full ROM still WEAK)
MELEE_OCT = [
    ("bank002", 14, 18),
    ("bank002", 15, 18),
    ("bank002", 14, 26),
    ("bank002", 15, 26),
]
BOW_OCT = [
    ("bank001", 14, 14),
    ("bank001", 15, 14),
    ("bank001", 4, 15),
    ("bank011", 8, 6),
]
SPARK_OCT = [
    ("bank007", 12, 9),
    ("bank007", 13, 9),
    ("bank007", 14, 9),
    ("bank007", 15, 9),
]
# Nonary SW tip pips (8×8) — denser slash OAM (full ROM still WEAK)
MELEE_NON = [
    ("bank002", 12, 19),
    ("bank002", 13, 19),
    ("bank002", 12, 27),
    ("bank002", 13, 27),
]
BOW_NON = [
    ("bank001", 12, 15),
    ("bank001", 13, 15),
    ("bank001", 5, 15),
    ("bank011", 9, 6),
]
SPARK_NON = [
    ("bank007", 8, 10),
    ("bank007", 9, 10),
    ("bank007", 10, 10),
    ("bank007", 11, 10),
]

# Denary SE tip pips (8×8) — denser slash OAM (full ROM still WEAK)
MELEE_DEN = [
    ("bank002", 14, 19),
    ("bank002", 15, 19),
    ("bank002", 14, 27),
    ("bank002", 15, 27),
]
BOW_DEN = [
    ("bank001", 6, 15),
    ("bank001", 7, 15),
    ("bank011", 11, 6),
    ("bank011", 10, 6),
]
SPARK_DEN = [
    ("bank007", 12, 10),
    ("bank007", 13, 10),
    ("bank007", 14, 10),
    ("bank007", 15, 10),
]
# Undenary NW tip pips (8×8) — denser slash OAM (full ROM still WEAK)
MELEE_UND = [
    ("bank002", 10, 19),
    ("bank002", 11, 19),
    ("bank002", 10, 27),
    ("bank002", 11, 27),
]
BOW_UND = [
    ("bank001", 4, 15),
    ("bank011", 12, 6),
    ("bank011", 13, 6),
    ("bank011", 12, 6),
]
SPARK_UND = [
    ("bank007", 8, 11),
    ("bank007", 9, 11),
    ("bank007", 10, 11),
    ("bank007", 11, 11),
]
# Duodenary SE mid pips (8×8) — denser slash OAM (full ROM still WEAK)
MELEE_DUO = [
    ("bank002", 8, 19),
    ("bank002", 9, 19),
    ("bank002", 8, 27),
    ("bank002", 9, 27),
]
BOW_DUO = [
    ("bank011", 8, 6),
    ("bank011", 14, 6),
    ("bank011", 8, 6),
    ("bank011", 14, 6),
]
SPARK_DUO = [
    ("bank007", 12, 11),
    ("bank007", 13, 11),
    ("bank007", 14, 11),
    ("bank007", 15, 11),
]
# Tridecary SW tip pips (8×8) — denser slash OAM (full ROM still WEAK)
MELEE_TRI = [
    ("bank002", 10, 20),
    ("bank002", 11, 20),
    ("bank002", 10, 28),
    ("bank002", 11, 28),
]
BOW_TRI = [
    ("bank011", 9, 6),
    ("bank011", 15, 6),
    ("bank011", 9, 6),
    ("bank011", 15, 6),
]
SPARK_TRI = [
    ("bank007", 8, 12),
    ("bank007", 9, 12),
    ("bank007", 10, 12),
    ("bank007", 11, 12),
]
# Tetradecary SE tip pips (8×8) — denser slash OAM (full ROM still WEAK)
MELEE_TET = [
    ("bank002", 12, 20),
    ("bank002", 13, 20),
    ("bank002", 12, 28),
    ("bank002", 13, 28),
]
BOW_TET = [
    ("bank011", 8, 7),
    ("bank011", 14, 7),
    ("bank011", 8, 7),
    ("bank011", 14, 7),
]
SPARK_TET = [
    ("bank007", 12, 12),
    ("bank007", 13, 12),
    ("bank007", 14, 12),
    ("bank007", 15, 12),
]
# Quindecary NW tip pips (8×8) — denser slash OAM (full ROM still WEAK)
MELEE_Q15 = [
    ("bank002", 14, 20),
    ("bank002", 15, 20),
    ("bank002", 14, 28),
    ("bank002", 15, 28),
]
BOW_Q15 = [
    ("bank011", 9, 7),
    ("bank011", 15, 7),
    ("bank011", 9, 7),
    ("bank011", 15, 7),
]
SPARK_Q15 = [
    ("bank007", 8, 13),
    ("bank007", 9, 13),
    ("bank007", 10, 13),
    ("bank007", 11, 13),
]
# Sexdecary SE tip pips (8×8) — denser slash OAM (full ROM still WEAK)
MELEE_SEX = [
    ("bank002", 12, 20),
    ("bank002", 13, 20),
    ("bank002", 12, 28),
    ("bank002", 13, 28),
]
BOW_SEX = [
    ("bank011", 8, 7),
    ("bank011", 14, 7),
    ("bank011", 8, 7),
    ("bank011", 14, 7),
]
SPARK_SEX = [
    ("bank007", 12, 13),
    ("bank007", 13, 13),
    ("bank007", 14, 13),
    ("bank007", 15, 13),
]
# Septendecary NE tip pips (8×8) — denser slash OAM (full ROM still WEAK)
MELEE_SEPT17 = [
    ("bank002", 8, 20),
    ("bank002", 9, 20),
    ("bank002", 8, 28),
    ("bank002", 9, 28),
]
BOW_SEPT17 = [
    ("bank011", 10, 7),
    ("bank011", 11, 7),
    ("bank011", 10, 7),
    ("bank011", 11, 7),
]
SPARK_SEPT17 = [
    ("bank007", 8, 14),
    ("bank007", 9, 14),
    ("bank007", 10, 14),
    ("bank007", 11, 14),
]
# Octodecary SW tip pips (8×8) — denser slash OAM (full ROM still WEAK)
MELEE_OCT18 = [
    ("bank002", 10, 20),
    ("bank002", 11, 20),
    ("bank002", 10, 28),
    ("bank002", 11, 28),
]
BOW_OCT18 = [
    ("bank011", 12, 7),
    ("bank011", 13, 7),
    ("bank011", 12, 7),
    ("bank011", 13, 7),
]
SPARK_OCT18 = [
    ("bank007", 12, 14),
    ("bank007", 13, 14),
    ("bank007", 14, 14),
    ("bank007", 15, 14),
]
# Novemdecary SE tip pips (8×8) — denser slash OAM (full ROM still WEAK)
MELEE_NOV19 = [
    ("bank002", 12, 20),
    ("bank002", 13, 20),
    ("bank002", 12, 28),
    ("bank002", 13, 28),
]
BOW_NOV19 = [
    ("bank011", 14, 7),
    ("bank011", 15, 7),
    ("bank011", 14, 7),
    ("bank011", 15, 7),
]
SPARK_NOV19 = [
    ("bank007", 8, 15),
    ("bank007", 9, 15),
    ("bank007", 10, 15),
    ("bank007", 11, 15),
]
# Vigesimal NW tip pips (8×8) — denser slash OAM (full ROM still WEAK)
MELEE_VIG20 = [
    ("bank002", 14, 20),
    ("bank002", 15, 20),
    ("bank002", 14, 28),
    ("bank002", 15, 28),
]
BOW_VIG20 = [
    ("bank011", 8, 8),
    ("bank011", 9, 8),
    ("bank011", 8, 8),
    ("bank011", 9, 8),
]
SPARK_VIG20 = [
    ("bank007", 12, 15),
    ("bank007", 13, 15),
    ("bank007", 14, 15),
    ("bank007", 15, 15),
]
# Unvigesimal SE tip pips (8×8) — denser slash OAM (full ROM still WEAK)
MELEE_UNV21 = [
    ("bank002", 12, 20),
    ("bank002", 13, 20),
    ("bank002", 12, 28),
    ("bank002", 13, 28),
]
BOW_UNV21 = [
    ("bank011", 10, 8),
    ("bank011", 11, 8),
    ("bank011", 10, 8),
    ("bank011", 11, 8),
]
SPARK_UNV21 = [
    ("bank007", 8, 15),
    ("bank007", 9, 15),
    ("bank007", 10, 15),
    ("bank007", 11, 15),
]
# Duovigesimal NW mid pips (8×8) — denser slash OAM (full ROM still WEAK)
MELEE_DUO22 = [
    ("bank002", 10, 20),
    ("bank002", 11, 20),
    ("bank002", 10, 28),
    ("bank002", 11, 28),
]
BOW_DUO22 = [
    ("bank011", 12, 8),
    ("bank011", 13, 8),
    ("bank011", 12, 8),
    ("bank011", 13, 8),
]
SPARK_DUO22 = [
    ("bank007", 12, 14),
    ("bank007", 13, 14),
    ("bank007", 14, 14),
    ("bank007", 15, 14),
]
# Trivigesimal SE tip pips (8×8) — denser slash OAM (full ROM still WEAK)
MELEE_TRI23 = [
    ("bank002", 12, 20),
    ("bank002", 13, 20),
    ("bank002", 12, 28),
    ("bank002", 13, 28),
]
BOW_TRI23 = [
    ("bank011", 14, 8),
    ("bank011", 15, 8),
    ("bank011", 14, 8),
    ("bank011", 15, 8),
]
SPARK_TRI23 = [
    ("bank007", 8, 15),
    ("bank007", 9, 15),
    ("bank007", 10, 15),
    ("bank007", 11, 15),
]
# Quattuorvigesimal NW mid pips (8×8) — denser slash OAM (full ROM still WEAK)
MELEE_QUAT24 = [
    ("bank002", 14, 20),
    ("bank002", 15, 20),
    ("bank002", 14, 28),
    ("bank002", 15, 28),
]
BOW_QUAT24 = [
    ("bank011", 8, 9),
    ("bank011", 9, 9),
    ("bank011", 8, 9),
    ("bank011", 9, 9),
]
SPARK_QUAT24 = [
    ("bank007", 12, 15),
    ("bank007", 13, 15),
    ("bank007", 14, 15),
    ("bank007", 15, 15),
]

COLORS = {
    "melee": ((40, 40, 48), (200, 200, 216), (248, 248, 248)),
    "bow": ((48, 32, 16), (200, 140, 64), (248, 216, 120)),
    "spark": ((48, 24, 8), (248, 184, 48), (255, 248, 200)),
}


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


def tile8(im: Image.Image, tx: int, ty: int) -> Image.Image:
    return im.crop((tx * 8, ty * 8, tx * 8 + 8, ty * 8 + 8))


def colorize(
    sprite: Image.Image,
    dark: tuple[int, int, int],
    mid: tuple[int, int, int],
    hi: tuple[int, int, int],
) -> Image.Image:
    px = sprite.load()
    out = Image.new("RGBA", sprite.size, (0, 0, 0, 0))
    op = out.load()
    for y in range(sprite.size[1]):
        for x in range(sprite.size[0]):
            r, g, b, a = px[x, y]
            if a == 0:
                continue
            v = (r + g + b) // 3
            if v < 18:
                continue
            if v < 70:
                op[x, y] = (*dark, 255)
            elif v < 150:
                op[x, y] = (*mid, 255)
            else:
                op[x, y] = (*hi, 255)
    return out


def main() -> None:
    banks: dict[str, Image.Image] = {}
    atlas = Image.new("RGBA", (FRAMES * CELL, ROWS * CELL), (0, 0, 0, 0))
    rows = (
        ("melee", MELEE, MELEE_OVERLAY, MELEE_PIP, MELEE_QUAT, MELEE_QUIN, MELEE_SEN, MELEE_SEPT, MELEE_OCT, MELEE_NON, MELEE_DEN, MELEE_UND, MELEE_DUO, MELEE_TRI, MELEE_TET, MELEE_Q15, MELEE_SEX, MELEE_SEPT17, MELEE_OCT18, MELEE_NOV19, MELEE_VIG20, MELEE_UNV21, MELEE_DUO22, MELEE_TRI23, MELEE_QUAT24),
        ("bow", BOW, BOW_OVERLAY, BOW_PIP, BOW_QUAT, BOW_QUIN, BOW_SEN, BOW_SEPT, BOW_OCT, BOW_NON, BOW_DEN, BOW_UND, BOW_DUO, BOW_TRI, BOW_TET, BOW_Q15, BOW_SEX, BOW_SEPT17, BOW_OCT18, BOW_NOV19, BOW_VIG20, BOW_UNV21, BOW_DUO22, BOW_TRI23, BOW_QUAT24),
        ("spark", SPARK, SPARK_OVERLAY, SPARK_PIP, SPARK_QUAT, SPARK_QUIN, SPARK_SEN, SPARK_SEPT, SPARK_OCT, SPARK_NON, SPARK_DEN, SPARK_UND, SPARK_DUO, SPARK_TRI, SPARK_TET, SPARK_Q15, SPARK_SEX, SPARK_SEPT17, SPARK_OCT18, SPARK_NOV19, SPARK_VIG20, SPARK_UNV21, SPARK_DUO22, SPARK_TRI23, SPARK_QUAT24),
    )
    for row, (kind, srcs, overlays, pips, quats, quins, sens, septs, octs, nons, dens, unds, duos, tris, tets, q15s, sexs, s17s, o18s, n19s, v20s, u21s, d22s, t23s, q24s) in enumerate(rows):
        dark, mid, hi = COLORS[kind]
        for col, (bank, mx, my) in enumerate(srcs):
            if bank not in banks:
                banks[bank] = Image.open(ART / f"{bank}.png").convert("RGBA")
            base = meta16(banks[bank], mx, my)
            ob, ox, oy = overlays[col]
            if ob not in banks:
                banks[ob] = Image.open(ART / f"{ob}.png").convert("RGBA")
            overlay = meta16(banks[ob], ox, oy)
            pb, px, py = pips[col]
            if pb not in banks:
                banks[pb] = Image.open(ART / f"{pb}.png").convert("RGBA")
            pip = meta16(banks[pb], px, py)
            qb, qx, qy = quats[col]
            if qb not in banks:
                banks[qb] = Image.open(ART / f"{qb}.png").convert("RGBA")
            quat = tile8(banks[qb], qx, qy)
            nb, nx, ny = quins[col]
            if nb not in banks:
                banks[nb] = Image.open(ART / f"{nb}.png").convert("RGBA")
            quin = tile8(banks[nb], nx, ny)
            sb, sx, sy = sens[col]
            if sb not in banks:
                banks[sb] = Image.open(ART / f"{sb}.png").convert("RGBA")
            sen = tile8(banks[sb], sx, sy)
            composed = base.copy()
            composed.paste(overlay, (0, 0), overlay)
            # Dense tertiary slash pip — brightens impact arc
            composed.paste(pip, (0, 0), pip)
            # Quaternary tip pip at SE
            composed.paste(quat, (8, 8), quat)
            # Quinary NW tip pip (full ROM slash OAM still WEAK)
            composed.paste(quin, (0, 0), quin)
            # Senary SE mid pip (full ROM slash OAM still WEAK)
            composed.paste(sen, (8, 0), sen)
            zb, zx, zy = septs[col]
            if zb not in banks:
                banks[zb] = Image.open(ART / f"{zb}.png").convert("RGBA")
            sept = tile8(banks[zb], zx, zy)
            # Septenary SW mid pip (full ROM slash OAM still WEAK)
            composed.paste(sept, (0, 8), sept)
            ob, ox, oy = octs[col]
            if ob not in banks:
                banks[ob] = Image.open(ART / f"{ob}.png").convert("RGBA")
            octp = tile8(banks[ob], ox, oy)
            # Octonary NE mid pip (full ROM slash OAM still WEAK)
            composed.paste(octp, (8, 0), octp)
            nb, nx, ny = nons[col]
            if nb not in banks:
                banks[nb] = Image.open(ART / f"{nb}.png").convert("RGBA")
            nonp = tile8(banks[nb], nx, ny)
            # Nonary SW tip pip (full ROM slash OAM still WEAK)
            composed.paste(nonp, (0, 8), nonp)
            db, dx, dy = dens[col]
            if db not in banks:
                banks[db] = Image.open(ART / f"{db}.png").convert("RGBA")
            denp = tile8(banks[db], dx, dy)
            # Denary SE tip pip (full ROM slash OAM still WEAK)
            composed.paste(denp, (8, 8), denp)
            ub, ux, uy = unds[col]
            if ub not in banks:
                banks[ub] = Image.open(ART / f"{ub}.png").convert("RGBA")
            undp = tile8(banks[ub], ux, uy)
            # Undenary NW tip pip (full ROM slash OAM still WEAK)
            composed.paste(undp, (0, 0), undp)
            ob, ox, oy = duos[col]
            if ob not in banks:
                banks[ob] = Image.open(ART / f"{ob}.png").convert("RGBA")
            duop = tile8(banks[ob], ox, oy)
            # Duodenary SE mid pip (full ROM slash OAM still WEAK)
            composed.paste(duop, (8, 0), duop)
            tb, tx, ty = tris[col]
            if tb not in banks:
                banks[tb] = Image.open(ART / f"{tb}.png").convert("RGBA")
            trip = tile8(banks[tb], tx, ty)
            # Tridecary SW tip pip (full ROM slash OAM still WEAK)
            composed.paste(trip, (0, 8), trip)
            qb, qx, qy = tets[col]
            if qb not in banks:
                banks[qb] = Image.open(ART / f"{qb}.png").convert("RGBA")
            tetp = tile8(banks[qb], qx, qy)
            # Tetradecary SE tip pip (full ROM slash OAM still WEAK)
            composed.paste(tetp, (8, 8), tetp)
            fb, fx, fy = q15s[col]
            if fb not in banks:
                banks[fb] = Image.open(ART / f"{fb}.png").convert("RGBA")
            q15p = tile8(banks[fb], fx, fy)
            # Quindecary NW tip pip (full ROM slash OAM still WEAK)
            composed.paste(q15p, (0, 0), q15p)
            sb, sx, sy = sexs[col]
            if sb not in banks:
                banks[sb] = Image.open(ART / f"{sb}.png").convert("RGBA")
            sexp = tile8(banks[sb], sx, sy)
            # Sexdecary SE tip pip (full ROM slash OAM still WEAK)
            composed.paste(sexp, (8, 0), sexp)
            nb, nx, ny = s17s[col]
            if nb not in banks:
                banks[nb] = Image.open(ART / f"{nb}.png").convert("RGBA")
            s17p = tile8(banks[nb], nx, ny)
            # Septendecary NE tip pip (full ROM slash OAM still WEAK)
            composed.paste(s17p, (8, 8), s17p)
            ob18, ox18, oy18 = o18s[col]
            if ob18 not in banks:
                banks[ob18] = Image.open(ART / f"{ob18}.png").convert("RGBA")
            o18p = tile8(banks[ob18], ox18, oy18)
            # Octodecary SW tip pip (full ROM slash OAM still WEAK)
            composed.paste(o18p, (0, 8), o18p)
            nb19, nx19, ny19 = n19s[col]
            if nb19 not in banks:
                banks[nb19] = Image.open(ART / f"{nb19}.png").convert("RGBA")
            n19p = tile8(banks[nb19], nx19, ny19)
            # Novemdecary SE tip pip (full ROM slash OAM still WEAK)
            composed.paste(n19p, (8, 0), n19p)
            vb20, vx20, vy20 = v20s[col]
            if vb20 not in banks:
                banks[vb20] = Image.open(ART / f"{vb20}.png").convert("RGBA")
            v20p = tile8(banks[vb20], vx20, vy20)
            # Vigesimal NW tip pip (full ROM slash OAM still WEAK)
            composed.paste(v20p, (0, 0), v20p)
            ub21, ux21, uy21 = u21s[col]
            if ub21 not in banks:
                banks[ub21] = Image.open(ART / f"{ub21}.png").convert("RGBA")
            u21p = tile8(banks[ub21], ux21, uy21)
            # Unvigesimal SE tip pip (full ROM slash OAM still WEAK)
            composed.paste(u21p, (4, 4), u21p)
            db22, dx22, dy22 = d22s[col]
            if db22 not in banks:
                banks[db22] = Image.open(ART / f"{db22}.png").convert("RGBA")
            d22p = tile8(banks[db22], dx22, dy22)
            # Duovigesimal NW mid pip (full ROM slash OAM still WEAK)
            composed.paste(d22p, (8, 8), d22p)
            tb23, tx23, ty23 = t23s[col]
            if tb23 not in banks:
                banks[tb23] = Image.open(ART / f"{tb23}.png").convert("RGBA")
            t23p = tile8(banks[tb23], tx23, ty23)
            # Trivigesimal SE tip pip (full ROM slash OAM still WEAK)
            composed.paste(t23p, (12, 0), t23p)
            qb24, qx24, qy24 = q24s[col]
            if qb24 not in banks:
                banks[qb24] = Image.open(ART / f"{qb24}.png").convert("RGBA")
            q24p = tile8(banks[qb24], qx24, qy24)
            # Quattuorvigesimal NW mid pip (full ROM slash OAM still WEAK)
            composed.paste(q24p, (0, 12), q24p)
            fr = colorize(composed, dark, mid, hi)
            atlas.paste(fr, (col * CELL, row * CELL))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    atlas.save(OUT)
    print(
        f"wrote {OUT} {atlas.size[0]}x{atlas.size[1]} melee+bow+spark "
        "dense-overlay=True tertiary-pip=True quaternary-tip-pip=True "
        "quinary-nw-tip-pip=True senary-se-mid-pip=True "
        "septenary-sw-mid-pip=True octonary-ne-mid-pip=True nonary-sw-tip-pip=True denary-se-tip-pip=True undenary-nw-tip-pip=True duodenary-se-mid-pip=True tridecary-sw-tip-pip=True tetradecary-se-tip-pip=True quindecary-nw-tip-pip=True sexdecary-se-tip-pip=True septendecary-ne-tip-pip=True octodecary-sw-tip-pip=True novemdecary-se-tip-pip=True vigesimal-nw-tip-pip=True unvigesimal-se-tip-pip=True duovigesimal-nw-mid-pip=True trivigesimal-se-tip-pip=True quattuorvigesimal-nw-mid-pip=True "
        "bank002/001/011/007"
    )


if __name__ == "__main__":
    main()