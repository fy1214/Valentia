#!/usr/bin/env python3
"""Build public/art/weapon-icons.png — NES bank011 weapon / item glyphs (8×16)."""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ART = ROOT / "public/art/chr"
OUT = ROOT / "public/art/weapon-icons.png"
CELL = 16
COUNT = 8

# (label, bank, meta-x, meta-y) — bank011 equipment menu CHR
ICONS = [
    ("sword", "bank011", 4, 2),
    ("lance", "bank011", 5, 2),
    ("axe", "bank011", 7, 2),
    ("bow", "bank011", 6, 2),
    ("magic", "bank011", 5, 3),
    ("shield", "bank011", 6, 3),
    ("ring", "bank011", 5, 3),
    ("item", "bank011", 7, 2),
]
# Tertiary edge pips — hand-placed; full ROM item OAM still WEAK.
ICON_PIPS = [
    ("bank011", 4, 3),
    ("bank011", 5, 4),
    ("bank011", 7, 3),
    ("bank011", 6, 4),
    ("bank011", 4, 4),
    ("bank011", 6, 4),
    ("bank011", 4, 3),
    ("bank011", 7, 3),
]
# Quaternary tip pips (8×8 tile indices) — denser item OAM (full ROM still WEAK)
ICON_QUATS = [
    ("bank011", 8, 4),
    ("bank011", 10, 4),
    ("bank011", 12, 4),
    ("bank011", 13, 4),
    ("bank011", 8, 4),
    ("bank011", 10, 4),
    ("bank011", 12, 4),
    ("bank011", 13, 4),
]
# Quinary NW tip pips (8×8 tile indices) — denser item OAM (full ROM still WEAK)
ICON_QUINS = [
    ("bank011", 9, 4),
    ("bank011", 11, 4),
    ("bank011", 14, 4),
    ("bank011", 15, 4),
    ("bank011", 9, 4),
    ("bank011", 11, 4),
    ("bank011", 14, 4),
    ("bank011", 15, 4),
]
# Senary SE mid pips (8×8 tile indices) — denser item OAM (full ROM still WEAK)
ICON_SENS = [
    ("bank011", 8, 5),
    ("bank011", 10, 5),
    ("bank011", 12, 5),
    ("bank011", 13, 5),
    ("bank011", 8, 5),
    ("bank011", 10, 5),
    ("bank011", 12, 5),
    ("bank011", 13, 5),
]
# Septenary SW mid pips (8×8) — denser item OAM (full ROM still WEAK)
ICON_SEPTS = [
    ("bank011", 9, 5),
    ("bank011", 11, 5),
    ("bank011", 14, 5),
    ("bank011", 15, 5),
    ("bank011", 9, 5),
    ("bank011", 11, 5),
    ("bank011", 14, 5),
    ("bank011", 15, 5),
]
# Octonary NE mid pips (8×8) — denser item OAM (full ROM still WEAK)
ICON_OCTS = [
    ("bank011", 8, 6),
    ("bank011", 10, 6),
    ("bank011", 12, 6),
    ("bank011", 13, 6),
    ("bank011", 8, 6),
    ("bank011", 10, 6),
    ("bank011", 12, 6),
    ("bank011", 13, 6),
]
# Nonary SW tip pips (8×8) — denser item OAM (full ROM still WEAK)
ICON_NONS = [
    ("bank011", 9, 6),
    ("bank011", 11, 6),
    ("bank011", 14, 6),
    ("bank011", 15, 6),
    ("bank011", 9, 6),
    ("bank011", 11, 6),
    ("bank011", 14, 6),
    ("bank011", 15, 6),
]
# Denary SE tip pips (8×8) — denser item OAM (full ROM still WEAK)
ICON_DENS = [
    ("bank011", 8, 7),
    ("bank011", 9, 7),
    ("bank011", 11, 7),
    ("bank011", 12, 7),
    ("bank011", 13, 7),
    ("bank011", 14, 7),
    ("bank011", 15, 7),
    ("bank011", 8, 5),
]
# Undenary NW tip pips (8×8) — denser item OAM (full ROM still WEAK)
ICON_UNDS = [
    ("bank011", 9, 5),
    ("bank011", 10, 5),
    ("bank011", 11, 5),
    ("bank011", 12, 5),
    ("bank011", 13, 5),
    ("bank011", 14, 5),
    ("bank011", 15, 5),
    ("bank011", 9, 5),
]
# Duodenary SE mid pips (8×8) — denser item OAM (full ROM still WEAK)
ICON_DUOS = [
    ("bank011", 10, 7),
    ("bank011", 11, 7),
    ("bank011", 12, 7),
    ("bank011", 13, 7),
    ("bank011", 14, 7),
    ("bank011", 15, 7),
    ("bank011", 8, 6),
    ("bank011", 9, 6),
]
# Tridecary SW tip pips (8×8) — denser item OAM (full ROM still WEAK)
ICON_TRIS = [
    ("bank011", 10, 6),
    ("bank011", 11, 6),
    ("bank011", 12, 6),
    ("bank011", 13, 6),
    ("bank011", 14, 6),
    ("bank011", 15, 6),
    ("bank011", 8, 8),
    ("bank011", 9, 8),
]
# Tetradecary SE tip pips (8×8) — denser item OAM (full ROM still WEAK)
ICON_TETS = [
    ("bank011", 10, 8),
    ("bank011", 11, 8),
    ("bank011", 12, 8),
    ("bank011", 13, 8),
    ("bank011", 14, 8),
    ("bank011", 15, 8),
    ("bank011", 8, 9),
    ("bank011", 9, 9),
]
# Quindecary NW tip pips (8×8) — denser item OAM (full ROM still WEAK)
ICON_Q15S = [
    ("bank011", 10, 9),
    ("bank011", 11, 9),
    ("bank011", 12, 9),
    ("bank011", 13, 9),
    ("bank011", 14, 9),
    ("bank011", 15, 9),
    ("bank011", 8, 10),
    ("bank011", 9, 10),
]
# Sexdecary SE tip pips (8×8) — denser item OAM (full ROM still WEAK)
ICON_SEXS = [
    ("bank011", 10, 10),
    ("bank011", 11, 10),
    ("bank011", 12, 10),
    ("bank011", 13, 10),
    ("bank011", 14, 10),
    ("bank011", 15, 10),
    ("bank011", 8, 11),
    ("bank011", 9, 11),
]
# Septendecary NE tip pips (8×8) — denser item OAM (full ROM still WEAK)
ICON_SEPT17S = [
    ("bank011", 10, 11),
    ("bank011", 11, 11),
    ("bank011", 12, 11),
    ("bank011", 13, 11),
    ("bank011", 14, 11),
    ("bank011", 15, 11),
    ("bank011", 8, 12),
    ("bank011", 9, 12),
]
# Octodecary SW tip pips (8×8) — denser item OAM (full ROM still WEAK)
ICON_OCT18S = [
    ("bank011", 10, 12),
    ("bank011", 11, 12),
    ("bank011", 12, 12),
    ("bank011", 13, 12),
    ("bank011", 14, 12),
    ("bank011", 15, 12),
    ("bank011", 8, 13),
    ("bank011", 9, 13),
]
# Novemdecary SE tip pips (8×8) — denser item OAM (full ROM still WEAK)
ICON_NOV19S = [
    ("bank011", 10, 13),
    ("bank011", 11, 13),
    ("bank011", 12, 13),
    ("bank011", 13, 13),
    ("bank011", 14, 13),
    ("bank011", 15, 13),
    ("bank011", 8, 14),
    ("bank011", 9, 14),
]
# Vigesimal NW tip pips (8×8) — denser item OAM (full ROM still WEAK)
ICON_VIG20S = [
    ("bank011", 10, 14),
    ("bank011", 11, 14),
    ("bank011", 12, 14),
    ("bank011", 13, 14),
    ("bank011", 14, 14),
    ("bank011", 15, 14),
    ("bank011", 8, 15),
    ("bank011", 9, 15),
]
# Unvigesimal SE tip pips (8×8) — denser item OAM (full ROM still WEAK)
ICON_UNV21S = [
    ("bank011", 10, 15),
    ("bank011", 11, 15),
    ("bank011", 12, 15),
    ("bank011", 13, 15),
    ("bank011", 14, 15),
    ("bank011", 15, 15),
    ("bank011", 8, 16),
    ("bank011", 9, 16),
]
# Duovigesimal NW mid pips (8×8) — denser item OAM (full ROM still WEAK)
ICON_DUO22S = [
    ("bank011", 10, 16),
    ("bank011", 11, 16),
    ("bank011", 12, 16),
    ("bank011", 13, 16),
    ("bank011", 14, 16),
    ("bank011", 15, 16),
    ("bank011", 8, 17),
    ("bank011", 9, 17),
]
# Trivigesimal SE tip pips (8×8) — denser item OAM (full ROM still WEAK)
ICON_TRI23S = [
    ("bank011", 10, 17),
    ("bank011", 11, 17),
    ("bank011", 12, 17),
    ("bank011", 13, 17),
    ("bank011", 14, 17),
    ("bank011", 15, 17),
    ("bank011", 8, 18),
    ("bank011", 9, 18),
]


# Quattuorvigesimal SW tip pips (8×8) — denser item OAM (full ROM still WEAK)
ICON_QUAT24S = [
    ("bank011", 10, 18),
    ("bank011", 11, 18),
    ("bank011", 12, 18),
    ("bank011", 13, 18),
    ("bank011", 14, 18),
    ("bank011", 15, 18),
    ("bank011", 8, 19),
    ("bank011", 9, 19),
]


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


def brighten(sprite: Image.Image) -> Image.Image:
    px = sprite.load()
    out = Image.new("RGBA", sprite.size, (0, 0, 0, 0))
    op = out.load()
    for y in range(sprite.size[1]):
        for x in range(sprite.size[0]):
            r, g, b, a = px[x, y]
            if a == 0:
                continue
            v = (r + g + b) // 3
            if v < 16:
                continue
            if v < 72:
                op[x, y] = (72, 72, 96, 255)
            elif v < 140:
                op[x, y] = (200, 200, 232, 255)
            else:
                op[x, y] = (248, 248, 255, 255)
    return out


def main() -> None:
    banks: dict[str, Image.Image] = {}
    atlas = Image.new("RGBA", (COUNT * CELL, CELL), (0, 0, 0, 0))
    for col, (_name, bank, mx, my) in enumerate(ICONS):
        if bank not in banks:
            banks[bank] = Image.open(ART / f"{bank}.png").convert("RGBA")
        base = meta16(banks[bank], mx, my)
        pb, px, py = ICON_PIPS[col]
        if pb not in banks:
            banks[pb] = Image.open(ART / f"{pb}.png").convert("RGBA")
        # Dense tertiary weapon-icon edge pip
        pip = meta16(banks[pb], px, py)
        qb, qx, qy = ICON_QUATS[col]
        if qb not in banks:
            banks[qb] = Image.open(ART / f"{qb}.png").convert("RGBA")
        quat = tile8(banks[qb], qx, qy)
        nb, nx, ny = ICON_QUINS[col]
        if nb not in banks:
            banks[nb] = Image.open(ART / f"{nb}.png").convert("RGBA")
        quin = tile8(banks[nb], nx, ny)
        sb, sx, sy = ICON_SENS[col]
        if sb not in banks:
            banks[sb] = Image.open(ART / f"{sb}.png").convert("RGBA")
        sen = tile8(banks[sb], sx, sy)
        zb, zx, zy = ICON_SEPTS[col]
        if zb not in banks:
            banks[zb] = Image.open(ART / f"{zb}.png").convert("RGBA")
        sept = tile8(banks[zb], zx, zy)
        ob, ox, oy = ICON_OCTS[col]
        if ob not in banks:
            banks[ob] = Image.open(ART / f"{ob}.png").convert("RGBA")
        octp = tile8(banks[ob], ox, oy)
        nb, nx, ny = ICON_NONS[col]
        if nb not in banks:
            banks[nb] = Image.open(ART / f"{nb}.png").convert("RGBA")
        nonp = tile8(banks[nb], nx, ny)
        composed = base.copy()
        composed.paste(pip, (0, 0), pip)
        # Quaternary tip pip at SE
        composed.paste(quat, (8, 8), quat)
        # Quinary NW tip pip (full ROM item OAM still WEAK)
        composed.paste(quin, (0, 0), quin)
        # Senary SE mid pip (full ROM item OAM still WEAK)
        composed.paste(sen, (8, 0), sen)
        # Septenary SW mid pip (full ROM item OAM still WEAK)
        composed.paste(sept, (0, 8), sept)
        # Octonary NE mid pip (full ROM item OAM still WEAK)
        composed.paste(octp, (8, 0), octp)
        # Nonary SW tip pip (full ROM item OAM still WEAK)
        composed.paste(nonp, (0, 8), nonp)
        db, dx, dy = ICON_DENS[col]
        if db not in banks:
            banks[db] = Image.open(ART / f"{db}.png").convert("RGBA")
        denp = tile8(banks[db], dx, dy)
        # Denary SE tip pip (full ROM item OAM still WEAK)
        composed.paste(denp, (8, 8), denp)
        ub, ux, uy = ICON_UNDS[col]
        if ub not in banks:
            banks[ub] = Image.open(ART / f"{ub}.png").convert("RGBA")
        undp = tile8(banks[ub], ux, uy)
        # Undenary NW tip pip (full ROM item OAM still WEAK)
        composed.paste(undp, (0, 0), undp)
        ob, ox, oy = ICON_DUOS[col]
        if ob not in banks:
            banks[ob] = Image.open(ART / f"{ob}.png").convert("RGBA")
        duop = tile8(banks[ob], ox, oy)
        # Duodenary SE mid pip (full ROM item OAM still WEAK)
        composed.paste(duop, (8, 0), duop)
        tb, tx, ty = ICON_TRIS[col]
        if tb not in banks:
            banks[tb] = Image.open(ART / f"{tb}.png").convert("RGBA")
        trip = tile8(banks[tb], tx, ty)
        # Tridecary SW tip pip (full ROM item OAM still WEAK)
        composed.paste(trip, (0, 8), trip)
        qb, qx, qy = ICON_TETS[col]
        if qb not in banks:
            banks[qb] = Image.open(ART / f"{qb}.png").convert("RGBA")
        tetp = tile8(banks[qb], qx, qy)
        # Tetradecary SE tip pip (full ROM item OAM still WEAK)
        composed.paste(tetp, (8, 8), tetp)
        fb, fx, fy = ICON_Q15S[col]
        if fb not in banks:
            banks[fb] = Image.open(ART / f"{fb}.png").convert("RGBA")
        q15p = tile8(banks[fb], fx, fy)
        # Quindecary NW tip pip (full ROM item OAM still WEAK)
        composed.paste(q15p, (0, 0), q15p)
        sb, sx, sy = ICON_SEXS[col]
        if sb not in banks:
            banks[sb] = Image.open(ART / f"{sb}.png").convert("RGBA")
        sexp = tile8(banks[sb], sx, sy)
        # Sexdecary SE tip pip (full ROM item OAM still WEAK)
        composed.paste(sexp, (8, 0), sexp)
        nb, nx, ny = ICON_SEPT17S[col]
        if nb not in banks:
            banks[nb] = Image.open(ART / f"{nb}.png").convert("RGBA")
        s17p = tile8(banks[nb], nx, ny)
        # Septendecary NE tip pip (full ROM item OAM still WEAK)
        composed.paste(s17p, (8, 8), s17p)
        ob18, ox18, oy18 = ICON_OCT18S[col]
        if ob18 not in banks:
            banks[ob18] = Image.open(ART / f"{ob18}.png").convert("RGBA")
        o18p = tile8(banks[ob18], ox18, oy18)
        # Octodecary SW tip pip (full ROM item OAM still WEAK)
        composed.paste(o18p, (0, 8), o18p)
        nb19, nx19, ny19 = ICON_NOV19S[col]
        if nb19 not in banks:
            banks[nb19] = Image.open(ART / f"{nb19}.png").convert("RGBA")
        n19p = tile8(banks[nb19], nx19, ny19)
        # Novemdecary SE tip pip (full ROM item OAM still WEAK)
        composed.paste(n19p, (8, 0), n19p)
        vb20, vx20, vy20 = ICON_VIG20S[col]
        if vb20 not in banks:
            banks[vb20] = Image.open(ART / f"{vb20}.png").convert("RGBA")
        v20p = tile8(banks[vb20], vx20, vy20)
        # Vigesimal NW tip pip (full ROM item OAM still WEAK)
        composed.paste(v20p, (0, 0), v20p)
        ub21, ux21, uy21 = ICON_UNV21S[col]
        if ub21 not in banks:
            banks[ub21] = Image.open(ART / f"{ub21}.png").convert("RGBA")
        u21p = tile8(banks[ub21], ux21, uy21)
        # Unvigesimal SE tip pip (full ROM item OAM still WEAK)
        composed.paste(u21p, (4, 4), u21p)
        db22, dx22, dy22 = ICON_DUO22S[col]
        if db22 not in banks:
            banks[db22] = Image.open(ART / f"{db22}.png").convert("RGBA")
        d22p = tile8(banks[db22], dx22, dy22)
        # Duovigesimal NW mid pip (full ROM item OAM still WEAK)
        composed.paste(d22p, (8, 8), d22p)
        tb23, tx23, ty23 = ICON_TRI23S[col]
        if tb23 not in banks:
            banks[tb23] = Image.open(ART / f"{tb23}.png").convert("RGBA")
        t23p = tile8(banks[tb23], tx23, ty23)
        # Trivigesimal SE tip pip (full ROM item OAM still WEAK)
        composed.paste(t23p, (12, 0), t23p)
        qb24, qx24, qy24 = ICON_QUAT24S[col]
        if qb24 not in banks:
            banks[qb24] = Image.open(ART / f"{qb24}.png").convert("RGBA")
        q24p = tile8(banks[qb24], qx24, qy24)
        # Quattuorvigesimal SW tip pip (full ROM item OAM still WEAK)
        composed.paste(q24p, (0, 12), q24p)
        atlas.paste(brighten(composed), (col * CELL, 0))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    atlas.save(OUT)
    print(
        f"wrote {OUT} {atlas.size[0]}x{atlas.size[1]} weapon-icons "
        f"COUNT={COUNT} tertiary-pip=True quaternary-tip-pip=True "
        f"quinary-nw-tip-pip=True senary-se-mid-pip=True "
        f"septenary-sw-mid-pip=True octonary-ne-mid-pip=True nonary-sw-tip-pip=True denary-se-tip-pip=True undenary-nw-tip-pip=True duodenary-se-mid-pip=True tridecary-sw-tip-pip=True tetradecary-se-tip-pip=True quindecary-nw-tip-pip=True sexdecary-se-tip-pip=True septendecary-ne-tip-pip=True octodecary-sw-tip-pip=True novemdecary-se-tip-pip=True vigesimal-nw-tip-pip=True unvigesimal-se-tip-pip=True duovigesimal-nw-mid-pip=True trivigesimal-se-tip-pip=True quattuorvigesimal-sw-tip-pip=True"
    )


if __name__ == "__main__":
    main()