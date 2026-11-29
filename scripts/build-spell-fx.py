#!/usr/bin/env python3
"""Build public/art/spell-fx.png — NES CHR spell/projectile + impact frames.

Layout: 6 palettes (fire/thunder/holy/dark/arcane/heal) × 6 frames, each 16×16.
Frames 0–1: bank001 orbs · 2–3: bank008 spirals · 4–5: bank008 impact burst.
"""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ART = ROOT / "public/art/chr"
OUT = ROOT / "public/art/spell-fx.png"
CELL = 16
FRAMES = 6
PALETTES = ("fire", "thunder", "holy", "dark", "arcane", "heal")

# (bank, mx, my) — fly-in orbs → spiral charge → impact burst
FRAME_SRC = [
    ("bank001", 4, 12),
    ("bank001", 5, 12),
    ("bank008", 1, 2),
    ("bank008", 2, 2),
    ("bank008", 3, 5),
    ("bank008", 4, 5),
]

# Dense CHR overlays (second meta pasted with alpha) — still hand-placed
# when full ROM spell OAM tables are unavailable.
FRAME_OVERLAY = [
    ("bank001", 6, 12),
    ("bank001", 7, 12),
    ("bank008", 0, 2),
    ("bank008", 3, 2),
    ("bank008", 5, 5),
    ("bank008", 6, 5),
]
# Tertiary core pip — hand-placed; full ROM spell OAM still WEAK
FRAME_PIP = [
    ("bank001", 4, 13),
    ("bank001", 5, 13),
    ("bank008", 4, 2),
    ("bank008", 5, 2),
    ("bank008", 7, 5),
    ("bank008", 0, 5),
]
# Quaternary tip pip (8×8) — denser spell OAM (full ROM tables still WEAK)
FRAME_QUAT = [
    ("bank001", 6, 13),
    ("bank001", 7, 13),
    ("bank008", 6, 2),
    ("bank008", 7, 2),
    ("bank008", 1, 5),
    ("bank008", 2, 5),
]
# Quinary NW tip pip (8×8) — denser spell OAM (full ROM tables still WEAK)
FRAME_QUIN = [
    ("bank001", 4, 14),
    ("bank001", 5, 14),
    ("bank008", 0, 3),
    ("bank008", 1, 3),
    ("bank008", 3, 5),
    ("bank008", 4, 5),
]
# Senary SE mid pip (8×8) — denser spell OAM (full ROM tables still WEAK)
FRAME_SEN = [
    ("bank001", 6, 14),
    ("bank001", 7, 14),
    ("bank008", 2, 3),
    ("bank008", 3, 3),
    ("bank008", 5, 5),
    ("bank008", 6, 5),
]
# Septenary SW mid pip (8×8) — denser spell OAM (full ROM tables still WEAK)
FRAME_SEPT = [
    ("bank001", 8, 14),
    ("bank001", 9, 14),
    ("bank008", 4, 3),
    ("bank008", 5, 3),
    ("bank008", 7, 5),
    ("bank008", 0, 6),
]
# Octonary NE mid pip (8×8) — denser spell OAM (full ROM tables still WEAK)
FRAME_OCT = [
    ("bank001", 10, 14),
    ("bank001", 11, 14),
    ("bank008", 6, 3),
    ("bank008", 7, 3),
    ("bank008", 1, 6),
    ("bank008", 2, 6),
]
# Nonary SW tip pip (8×8) — denser spell OAM (full ROM tables still WEAK)
FRAME_NON = [
    ("bank001", 12, 14),
    ("bank001", 13, 14),
    ("bank008", 0, 4),
    ("bank008", 1, 4),
    ("bank008", 3, 6),
    ("bank008", 4, 6),
]
# Denary SE tip pip (8×8) — denser spell OAM (full ROM tables still WEAK)
FRAME_DEN = [
    ("bank001", 14, 14),
    ("bank001", 15, 14),
    ("bank008", 2, 4),
    ("bank008", 3, 4),
    ("bank008", 5, 6),
    ("bank008", 6, 6),
]
# Undenary NW tip pip (8×8) — denser spell OAM (full ROM tables still WEAK)
FRAME_UND = [
    ("bank008", 7, 6),
    ("bank008", 0, 7),
    ("bank008", 1, 7),
    ("bank008", 2, 7),
    ("bank008", 7, 6),
    ("bank008", 1, 7),
]
# Duodenary SE mid pip (8×8) — denser spell OAM (full ROM tables still WEAK)
FRAME_DUO = [
    ("bank008", 3, 7),
    ("bank008", 4, 7),
    ("bank008", 5, 7),
    ("bank008", 6, 7),
    ("bank008", 3, 7),
    ("bank008", 5, 7),
]
# Tridecary SW tip pip (8×8) — denser spell OAM (full ROM tables still WEAK)
FRAME_TRI = [
    ("bank008", 7, 7),
    ("bank008", 0, 8),
    ("bank008", 1, 8),
    ("bank008", 2, 8),
    ("bank008", 7, 7),
    ("bank008", 1, 8),
]
# Tetradecary SE tip pip (8×8) — denser spell OAM (full ROM tables still WEAK)
FRAME_TET = [
    ("bank008", 3, 8),
    ("bank008", 4, 8),
    ("bank008", 5, 8),
    ("bank008", 6, 8),
    ("bank008", 3, 8),
    ("bank008", 5, 8),
]
# Quindecary NW tip pip (8×8) — denser spell OAM (full ROM tables still WEAK)
FRAME_Q15 = [
    ("bank008", 7, 8),
    ("bank008", 0, 9),
    ("bank008", 1, 9),
    ("bank008", 2, 9),
    ("bank008", 7, 8),
    ("bank008", 1, 9),
]
# Sexdecary SE tip pip (8×8) — denser spell OAM (full ROM tables still WEAK)
FRAME_SEX = [
    ("bank008", 3, 9),
    ("bank008", 4, 9),
    ("bank008", 5, 9),
    ("bank008", 6, 9),
    ("bank008", 3, 9),
    ("bank008", 5, 9),
]
# Septendecary NE tip pip (8×8) — denser spell OAM (full ROM tables still WEAK)
FRAME_SEPT17 = [
    ("bank008", 7, 9),
    ("bank008", 0, 10),
    ("bank008", 1, 10),
    ("bank008", 2, 10),
    ("bank008", 7, 9),
    ("bank008", 1, 10),
]
# Octodecary SW tip pip (8×8) — denser spell OAM (full ROM tables still WEAK)
FRAME_OCT18 = [
    ("bank008", 3, 10),
    ("bank008", 4, 10),
    ("bank008", 5, 10),
    ("bank008", 6, 10),
    ("bank008", 3, 10),
    ("bank008", 5, 10),
]
# Novemdecary SE tip pip (8×8) — denser spell OAM (full ROM tables still WEAK)
FRAME_NOV19 = [
    ("bank008", 7, 10),
    ("bank008", 0, 11),
    ("bank008", 1, 11),
    ("bank008", 2, 11),
    ("bank008", 7, 10),
    ("bank008", 1, 11),
]
# Vigesimal NW tip pip (8×8) — denser spell OAM (full ROM tables still WEAK)
FRAME_VIG20 = [
    ("bank008", 3, 11),
    ("bank008", 4, 11),
    ("bank008", 5, 11),
    ("bank008", 6, 11),
    ("bank008", 3, 11),
    ("bank008", 5, 11),
]
# Unvigesimal SE tip pip (8×8) — denser spell OAM (full ROM tables still WEAK)
FRAME_UNV21 = [
    ("bank008", 7, 11),
    ("bank008", 0, 12),
    ("bank008", 1, 12),
    ("bank008", 2, 12),
    ("bank008", 7, 11),
    ("bank008", 1, 12),
]
# Duovigesimal NW mid pip (8×8) — denser spell OAM (full ROM tables still WEAK)
FRAME_DUO22 = [
    ("bank008", 3, 12),
    ("bank008", 4, 12),
    ("bank008", 5, 12),
    ("bank008", 6, 12),
    ("bank008", 3, 12),
    ("bank008", 5, 12),
]
# Trivigesimal SE tip pip (8×8) — denser spell OAM (full ROM tables still WEAK)
FRAME_TRI23 = [
    ("bank008", 7, 12),
    ("bank008", 0, 13),
    ("bank008", 1, 13),
    ("bank008", 2, 13),
    ("bank008", 7, 12),
    ("bank008", 1, 13),
]
# Quattuorvigesimal NW mid pip (8×8) — denser spell OAM (full ROM tables still WEAK)
FRAME_QUAT24 = [
    ("bank008", 3, 13),
    ("bank008", 4, 13),
    ("bank008", 5, 13),
    ("bank008", 6, 13),
    ("bank008", 3, 13),
    ("bank008", 5, 13),
]

# RGB triples: dark, mid, hi
COLORS: dict[str, tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]]] = {
    "fire": ((120, 32, 8), (248, 104, 24), (248, 208, 48)),
    "thunder": ((24, 48, 120), (88, 168, 248), (248, 248, 0)),
    "holy": ((120, 96, 24), (248, 216, 80), (248, 248, 248)),
    "dark": ((40, 8, 64), (160, 80, 200), (200, 112, 232)),
    "arcane": ((32, 64, 120), (88, 168, 248), (248, 248, 248)),
    # Recover / Physic / Fortify — soft Gaiden heal green
    "heal": ((16, 88, 40), (64, 200, 96), (200, 248, 168)),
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
    frames: list[Image.Image] = []
    for i, (bank, mx, my) in enumerate(FRAME_SRC):
        if bank not in banks:
            banks[bank] = Image.open(ART / f"{bank}.png").convert("RGBA")
        base = meta16(banks[bank], mx, my)
        # Dense overlay: second CHR meta composited for Gaiden-er spell body
        ob, ox, oy = FRAME_OVERLAY[i]
        if ob not in banks:
            banks[ob] = Image.open(ART / f"{ob}.png").convert("RGBA")
        overlay = meta16(banks[ob], ox, oy)
        pb, px, py = FRAME_PIP[i]
        if pb not in banks:
            banks[pb] = Image.open(ART / f"{pb}.png").convert("RGBA")
        pip = meta16(banks[pb], px, py)
        qb, qx, qy = FRAME_QUAT[i]
        if qb not in banks:
            banks[qb] = Image.open(ART / f"{qb}.png").convert("RGBA")
        # FRAME_QUAT coords are 8×8 tile indices within the bank sheet
        quat = tile8(banks[qb], qx, qy)
        nb, nx, ny = FRAME_QUIN[i]
        if nb not in banks:
            banks[nb] = Image.open(ART / f"{nb}.png").convert("RGBA")
        quin = tile8(banks[nb], nx, ny)
        sb, sx, sy = FRAME_SEN[i]
        if sb not in banks:
            banks[sb] = Image.open(ART / f"{sb}.png").convert("RGBA")
        sen = tile8(banks[sb], sx, sy)
        zb, zx, zy = FRAME_SEPT[i]
        if zb not in banks:
            banks[zb] = Image.open(ART / f"{zb}.png").convert("RGBA")
        sept = tile8(banks[zb], zx, zy)
        ob, ox, oy = FRAME_OCT[i]
        if ob not in banks:
            banks[ob] = Image.open(ART / f"{ob}.png").convert("RGBA")
        octp = tile8(banks[ob], ox, oy)
        nb, nx, ny = FRAME_NON[i]
        if nb not in banks:
            banks[nb] = Image.open(ART / f"{nb}.png").convert("RGBA")
        nonp = tile8(banks[nb], nx, ny)
        composed = base.copy()
        composed.paste(overlay, (0, 0), overlay)
        # Dense tertiary spell core pip
        composed.paste(pip, (0, 0), pip)
        # Quaternary tip pip at SE
        composed.paste(quat, (8, 8), quat)
        # Quinary NW tip pip (full ROM spell OAM still WEAK)
        composed.paste(quin, (0, 0), quin)
        # Senary SE mid pip (full ROM spell OAM still WEAK)
        composed.paste(sen, (8, 0), sen)
        # Septenary SW mid pip (full ROM spell OAM still WEAK)
        composed.paste(sept, (0, 8), sept)
        # Octonary NE mid pip (full ROM spell OAM still WEAK)
        composed.paste(octp, (8, 0), octp)
        # Nonary SW tip pip (full ROM spell OAM still WEAK)
        composed.paste(nonp, (0, 8), nonp)
        db, dx, dy = FRAME_DEN[i]
        if db not in banks:
            banks[db] = Image.open(ART / f"{db}.png").convert("RGBA")
        denp = tile8(banks[db], dx, dy)
        # Denary SE tip pip (full ROM spell OAM still WEAK)
        composed.paste(denp, (8, 8), denp)
        ub, ux, uy = FRAME_UND[i]
        if ub not in banks:
            banks[ub] = Image.open(ART / f"{ub}.png").convert("RGBA")
        undp = tile8(banks[ub], ux, uy)
        # Undenary NW tip pip (full ROM spell OAM still WEAK)
        composed.paste(undp, (0, 0), undp)
        ob, ox, oy = FRAME_DUO[i]
        if ob not in banks:
            banks[ob] = Image.open(ART / f"{ob}.png").convert("RGBA")
        duop = tile8(banks[ob], ox, oy)
        # Duodenary SE mid pip (full ROM spell OAM still WEAK)
        composed.paste(duop, (8, 0), duop)
        tb, tx, ty = FRAME_TRI[i]
        if tb not in banks:
            banks[tb] = Image.open(ART / f"{tb}.png").convert("RGBA")
        trip = tile8(banks[tb], tx, ty)
        # Tridecary SW tip pip (full ROM spell OAM still WEAK)
        composed.paste(trip, (0, 8), trip)
        qb, qx, qy = FRAME_TET[i]
        if qb not in banks:
            banks[qb] = Image.open(ART / f"{qb}.png").convert("RGBA")
        tetp = tile8(banks[qb], qx, qy)
        # Tetradecary SE tip pip (full ROM spell OAM still WEAK)
        composed.paste(tetp, (8, 8), tetp)
        fb, fx, fy = FRAME_Q15[i]
        if fb not in banks:
            banks[fb] = Image.open(ART / f"{fb}.png").convert("RGBA")
        q15p = tile8(banks[fb], fx, fy)
        # Quindecary NW tip pip (full ROM spell OAM still WEAK)
        composed.paste(q15p, (0, 0), q15p)
        sb, sx, sy = FRAME_SEX[i]
        if sb not in banks:
            banks[sb] = Image.open(ART / f"{sb}.png").convert("RGBA")
        sexp = tile8(banks[sb], sx, sy)
        # Sexdecary SE tip pip (full ROM spell OAM still WEAK)
        composed.paste(sexp, (8, 0), sexp)
        nb, nx, ny = FRAME_SEPT17[i]
        if nb not in banks:
            banks[nb] = Image.open(ART / f"{nb}.png").convert("RGBA")
        s17p = tile8(banks[nb], nx, ny)
        # Septendecary NE tip pip (full ROM spell OAM still WEAK)
        composed.paste(s17p, (8, 8), s17p)
        ob18, ox18, oy18 = FRAME_OCT18[i]
        if ob18 not in banks:
            banks[ob18] = Image.open(ART / f"{ob18}.png").convert("RGBA")
        o18p = tile8(banks[ob18], ox18, oy18)
        # Octodecary SW tip pip (full ROM spell OAM still WEAK)
        composed.paste(o18p, (0, 8), o18p)
        nb19, nx19, ny19 = FRAME_NOV19[i]
        if nb19 not in banks:
            banks[nb19] = Image.open(ART / f"{nb19}.png").convert("RGBA")
        n19p = tile8(banks[nb19], nx19, ny19)
        # Novemdecary SE tip pip (full ROM spell OAM still WEAK)
        composed.paste(n19p, (8, 0), n19p)
        vb20, vx20, vy20 = FRAME_VIG20[i]
        if vb20 not in banks:
            banks[vb20] = Image.open(ART / f"{vb20}.png").convert("RGBA")
        v20p = tile8(banks[vb20], vx20, vy20)
        # Vigesimal NW tip pip (full ROM spell OAM still WEAK)
        composed.paste(v20p, (0, 0), v20p)
        ub21, ux21, uy21 = FRAME_UNV21[i]
        if ub21 not in banks:
            banks[ub21] = Image.open(ART / f"{ub21}.png").convert("RGBA")
        u21p = tile8(banks[ub21], ux21, uy21)
        # Unvigesimal SE tip pip (full ROM spell OAM still WEAK)
        composed.paste(u21p, (4, 4), u21p)
        db22, dx22, dy22 = FRAME_DUO22[i]
        if db22 not in banks:
            banks[db22] = Image.open(ART / f"{db22}.png").convert("RGBA")
        d22p = tile8(banks[db22], dx22, dy22)
        # Duovigesimal NW mid pip (full ROM spell OAM still WEAK)
        composed.paste(d22p, (8, 8), d22p)
        tb23, tx23, ty23 = FRAME_TRI23[i]
        if tb23 not in banks:
            banks[tb23] = Image.open(ART / f"{tb23}.png").convert("RGBA")
        t23p = tile8(banks[tb23], tx23, ty23)
        # Trivigesimal SE tip pip (full ROM spell OAM still WEAK)
        composed.paste(t23p, (12, 0), t23p)
        qb24, qx24, qy24 = FRAME_QUAT24[i]
        if qb24 not in banks:
            banks[qb24] = Image.open(ART / f"{qb24}.png").convert("RGBA")
        q24p = tile8(banks[qb24], qx24, qy24)
        # Quattuorvigesimal NW mid pip (full ROM spell OAM still WEAK)
        composed.paste(q24p, (0, 12), q24p)
        frames.append(composed)

    atlas = Image.new("RGBA", (FRAMES * CELL, len(PALETTES) * CELL), (0, 0, 0, 0))
    for row, name in enumerate(PALETTES):
        dark, mid, hi = COLORS[name]
        for col, fr in enumerate(frames):
            atlas.paste(colorize(fr, dark, mid, hi), (col * CELL, row * CELL))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    atlas.save(OUT)
    print(
        f"wrote {OUT} {atlas.size[0]}x{atlas.size[1]} "
        f"palettes={len(PALETTES)} frames={FRAMES} dense-overlay=True "
        "tertiary-pip=True quaternary-tip-pip=True quinary-nw-tip-pip=True "
        "senary-se-mid-pip=True septenary-sw-mid-pip=True octonary-ne-mid-pip=True "
        "nonary-sw-tip-pip=True denary-se-tip-pip=True undenary-nw-tip-pip=True duodenary-se-mid-pip=True tridecary-sw-tip-pip=True tetradecary-se-tip-pip=True quindecary-nw-tip-pip=True sexdecary-se-tip-pip=True septendecary-ne-tip-pip=True octodecary-sw-tip-pip=True novemdecary-se-tip-pip=True vigesimal-nw-tip-pip=True unvigesimal-se-tip-pip=True duovigesimal-nw-mid-pip=True trivigesimal-se-tip-pip=True quattuorvigesimal-nw-mid-pip=True "
        "bank008=impact"
    )


if __name__ == "__main__":
    main()
