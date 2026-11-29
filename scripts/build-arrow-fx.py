#!/usr/bin/env python3
"""Build public/art/arrow-fx.png from bank003 bow-flight CHR (24×8)."""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
BANK03 = ROOT / "public/art/chr/bank003.png"
OUT = ROOT / "public/art/arrow-fx.png"

# Dense flight strip: tip + shaft + fletching (Gaiden bow projectile feel)
ARROW_TILES = [(11, 7), (12, 7), (13, 7)]
# Tertiary tip/fletch pips — hand-placed; full ROM arrow OAM still WEAK
ARROW_PIP_TILES = [(10, 7), (14, 7), (15, 7)]
# Quaternary shaft pips — denser flight OAM (full ROM arrow tables still WEAK)
ARROW_QUAT_TILES = [(8, 7), (9, 7), (8, 8)]
# Quinary mid-flight pips — denser flight OAM (full ROM arrow tables still WEAK)
ARROW_QUIN_TILES = [(9, 8), (10, 8), (11, 8)]
# Senary trail pips — denser flight OAM (full ROM arrow tables still WEAK)
ARROW_SEN_TILES = [(12, 8), (13, 8), (14, 8)]
# Septenary wake pips — denser flight OAM (full ROM arrow tables still WEAK)
ARROW_SEPT_TILES = [(15, 8), (8, 9), (9, 9)]
# Octonary tip-wake pips — denser flight OAM (full ROM arrow tables still WEAK)
ARROW_OCT_TILES = [(10, 9), (11, 9), (12, 9)]
# Nonary tip-flare pips — denser flight OAM (full ROM arrow tables still WEAK)
ARROW_NON_TILES = [(13, 9), (14, 9), (15, 9)]
# Denary shaft-flare pips — denser flight OAM (full ROM arrow tables still WEAK)
ARROW_DEN_TILES = [(8, 10), (9, 10), (10, 10)]
# Undenary tip-wake pips — denser flight OAM (full ROM arrow tables still WEAK)
ARROW_UND_TILES = [(11, 10), (12, 10), (13, 10)]
# Duodenary tip-flare pips — denser flight OAM (full ROM arrow tables still WEAK)
ARROW_DUO_TILES = [(14, 10), (15, 10), (8, 11)]
# Tridecary shaft-wake pips — denser flight OAM (full ROM arrow tables still WEAK)
ARROW_TRI_TILES = [(9, 11), (10, 11), (11, 11)]
# Tetradecary tip-flare pips — denser flight OAM (full ROM arrow tables still WEAK)
ARROW_TET_TILES = [(12, 11), (13, 11), (14, 11)]
# Quindecary shaft-flare pips — denser flight OAM (full ROM arrow tables still WEAK)
ARROW_Q15_TILES = [(15, 11), (8, 12), (9, 12)]
# Sexdecary tip-wake pips — denser flight OAM (full ROM arrow tables still WEAK)
ARROW_SEX_TILES = [(10, 12), (11, 12), (12, 12)]
# Septendecary tip-flare pips — denser flight OAM (full ROM arrow tables still WEAK)
ARROW_SEPT17_TILES = [(13, 12), (14, 12), (15, 12)]
# Octodecary shaft-wake pips — denser flight OAM (full ROM arrow tables still WEAK)
ARROW_OCT18_TILES = [(8, 13), (9, 13), (10, 13)]
# Novemdecary tip-flare pips — denser flight OAM (full ROM arrow tables still WEAK)
ARROW_NOV19_TILES = [(11, 13), (12, 13), (13, 13)]
# Vigesimal shaft-wake pips — denser flight OAM (full ROM arrow tables still WEAK)
ARROW_VIG20_TILES = [(14, 13), (15, 13), (8, 14)]
# Unvigesimal tip-flare pips — denser flight OAM (full ROM arrow tables still WEAK)
ARROW_UNV21_TILES = [(9, 14), (10, 14), (11, 14)]
# Duovigesimal shaft-wake pips — denser flight OAM (full ROM arrow tables still WEAK)
ARROW_DUO22_TILES = [(12, 14), (13, 14), (14, 14)]
# Trivigesimal tip-flare pips — denser flight OAM (full ROM arrow tables still WEAK)
ARROW_TRI23_TILES = [(15, 14), (8, 15), (9, 15)]
# Quattuorvigesimal shaft-wake pips — denser flight OAM (full ROM arrow tables still WEAK)
ARROW_QUAT24_TILES = [(10, 15), (11, 15), (12, 15)]
OUT_W, OUT_H = 32, 8
GOLD = ((40, 28, 8), (180, 130, 40), (248, 208, 48))


def tile8(im: Image.Image, tx: int, ty: int) -> Image.Image:
    return im.crop((tx * 8, ty * 8, tx * 8 + 8, ty * 8 + 8))


def colorize(sprite: Image.Image) -> Image.Image:
    dark, mid, hi = GOLD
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
    if not BANK03.exists():
        raise SystemExit(f"missing {BANK03}")
    b3 = Image.open(BANK03).convert("RGBA")
    strip = Image.new("RGBA", (len(ARROW_TILES) * 8, 8), (0, 0, 0, 0))
    for i, (tx, ty) in enumerate(ARROW_TILES):
        strip.paste(tile8(b3, tx, ty), (i * 8, 0))
    # Dense tertiary tip/fletch pips along the flight strip
    for i, (tx, ty) in enumerate(ARROW_PIP_TILES):
        pip = tile8(b3, tx, ty)
        strip.paste(pip, (min(i * 8, strip.size[0] - 8), 0), pip)
    # Quaternary shaft pips (tip / mid / fletch)
    for i, (tx, ty) in enumerate(ARROW_QUAT_TILES):
        quat = tile8(b3, tx, ty)
        strip.paste(quat, (min(i * 8, strip.size[0] - 8), 0), quat)
    # Quinary mid-flight pips (full ROM arrow tables still WEAK)
    for i, (tx, ty) in enumerate(ARROW_QUIN_TILES):
        quin = tile8(b3, tx, ty)
        strip.paste(quin, (min(i * 8, strip.size[0] - 8), 0), quin)
    # Senary trail pips (full ROM arrow tables still WEAK)
    for i, (tx, ty) in enumerate(ARROW_SEN_TILES):
        sen = tile8(b3, tx, ty)
        strip.paste(sen, (min(i * 8, strip.size[0] - 8), 0), sen)
    # Septenary wake pips (full ROM arrow tables still WEAK)
    for i, (tx, ty) in enumerate(ARROW_SEPT_TILES):
        sept = tile8(b3, tx, ty)
        strip.paste(sept, (min(i * 8, strip.size[0] - 8), 0), sept)
    # Octonary tip-wake pips (full ROM arrow tables still WEAK)
    for i, (tx, ty) in enumerate(ARROW_OCT_TILES):
        octp = tile8(b3, tx, ty)
        strip.paste(octp, (min(i * 8, strip.size[0] - 8), 0), octp)
    # Nonary tip-flare pips (full ROM arrow tables still WEAK)
    for i, (tx, ty) in enumerate(ARROW_NON_TILES):
        nonp = tile8(b3, tx, ty)
        strip.paste(nonp, (min(i * 8, strip.size[0] - 8), 0), nonp)
    # Denary shaft-flare pips (full ROM arrow tables still WEAK)
    for i, (tx, ty) in enumerate(ARROW_DEN_TILES):
        denp = tile8(b3, tx, ty)
        strip.paste(denp, (min(i * 8, strip.size[0] - 8), 0), denp)
    # Undenary tip-wake pips (full ROM arrow tables still WEAK)
    for i, (tx, ty) in enumerate(ARROW_UND_TILES):
        undp = tile8(b3, tx, ty)
        strip.paste(undp, (min(i * 8, strip.size[0] - 8), 0), undp)
    # Duodenary tip-flare pips (full ROM arrow tables still WEAK)
    for i, (tx, ty) in enumerate(ARROW_DUO_TILES):
        duop = tile8(b3, tx, ty)
        strip.paste(duop, (min(i * 8, strip.size[0] - 8), 0), duop)
    # Tridecary shaft-wake pips (full ROM arrow tables still WEAK)
    for i, (tx, ty) in enumerate(ARROW_TRI_TILES):
        trip = tile8(b3, tx, ty)
        strip.paste(trip, (min(i * 8, strip.size[0] - 8), 0), trip)
    # Tetradecary tip-flare pips (full ROM arrow tables still WEAK)
    for i, (tx, ty) in enumerate(ARROW_TET_TILES):
        tetp = tile8(b3, tx, ty)
        strip.paste(tetp, (min(i * 8, strip.size[0] - 8), 0), tetp)
    # Quindecary shaft-flare pips (full ROM arrow tables still WEAK)
    for i, (tx, ty) in enumerate(ARROW_Q15_TILES):
        q15p = tile8(b3, tx, ty)
        strip.paste(q15p, (min(i * 8, strip.size[0] - 8), 0), q15p)
    # Sexdecary tip-wake pips (full ROM arrow tables still WEAK)
    for i, (tx, ty) in enumerate(ARROW_SEX_TILES):
        sexp = tile8(b3, tx, ty)
        strip.paste(sexp, (min(i * 8, strip.size[0] - 8), 0), sexp)
    # Septendecary tip-flare pips (full ROM arrow tables still WEAK)
    for i, (tx, ty) in enumerate(ARROW_SEPT17_TILES):
        s17p = tile8(b3, tx, ty)
        strip.paste(s17p, (min(i * 8, strip.size[0] - 8), 0), s17p)
    # Octodecary shaft-wake pips (full ROM arrow tables still WEAK)
    for i, (tx, ty) in enumerate(ARROW_OCT18_TILES):
        o18p = tile8(b3, tx, ty)
        strip.paste(o18p, (min(i * 8, strip.size[0] - 8), 0), o18p)
    # Novemdecary tip-flare pips (full ROM arrow tables still WEAK)
    for i, (tx, ty) in enumerate(ARROW_NOV19_TILES):
        n19p = tile8(b3, tx, ty)
        strip.paste(n19p, (min(i * 8, strip.size[0] - 8), 0), n19p)
    # Vigesimal shaft-wake pips (full ROM arrow tables still WEAK)
    for i, (tx, ty) in enumerate(ARROW_VIG20_TILES):
        v20p = tile8(b3, tx, ty)
        strip.paste(v20p, (min(i * 8, strip.size[0] - 8), 0), v20p)
    # Unvigesimal tip-flare pips (full ROM arrow tables still WEAK)
    for i, (tx, ty) in enumerate(ARROW_UNV21_TILES):
        u21p = tile8(b3, tx, ty)
        strip.paste(u21p, (min(i * 8 + 4, strip.size[0] - 8), 0), u21p)
    # Duovigesimal shaft-wake pips (full ROM arrow tables still WEAK)
    for i, (tx, ty) in enumerate(ARROW_DUO22_TILES):
        d22p = tile8(b3, tx, ty)
        strip.paste(d22p, (min(i * 8 + 2, strip.size[0] - 8), 0), d22p)
    # Trivigesimal tip-flare pips (full ROM arrow tables still WEAK)
    for i, (tx, ty) in enumerate(ARROW_TRI23_TILES):
        t23p = tile8(b3, tx, ty)
        strip.paste(t23p, (min(i * 8 + 6, strip.size[0] - 8), 0), t23p)
    # Quattuorvigesimal shaft-wake pips (full ROM arrow tables still WEAK)
    for i, (tx, ty) in enumerate(ARROW_QUAT24_TILES):
        q24p = tile8(b3, tx, ty)
        strip.paste(q24p, (min(i * 8 + 1, strip.size[0] - 8), 0), q24p)
    arrow = colorize(strip.resize((OUT_W, OUT_H), Image.NEAREST))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    arrow.save(OUT)
    print(
        f"wrote {OUT.name} size={OUT_W}x{OUT_H} tiles={ARROW_TILES} "
        f"tertiary-pip=True quaternary-shaft-pip=True "
        f"quinary-mid-flight-pip=True senary-trail-pip=True "
        f"septenary-wake-pip=True octonary-tip-wake-pip=True nonary-tip-flare-pip=True denary-shaft-flare-pip=True undenary-tip-wake-pip=True duodenary-tip-flare-pip=True tridecary-shaft-wake-pip=True tetradecary-tip-flare-pip=True quindecary-shaft-flare-pip=True sexdecary-tip-wake-pip=True septendecary-tip-flare-pip=True octodecary-shaft-wake-pip=True novemdecary-tip-flare-pip=True vigesimal-shaft-wake-pip=True unvigesimal-tip-flare-pip=True duovigesimal-shaft-wake-pip=True trivigesimal-tip-flare-pip=True quattuorvigesimal-shaft-wake-pip=True "
        f"pips={ARROW_PIP_TILES} "
        f"quats={ARROW_QUAT_TILES} quins={ARROW_QUIN_TILES} sens={ARROW_SEN_TILES} "
        f"septs={ARROW_SEPT_TILES} octs={ARROW_OCT_TILES} nons={ARROW_NON_TILES} dens={ARROW_DEN_TILES} unds={ARROW_UND_TILES} duos={ARROW_DUO_TILES} tris={ARROW_TRI_TILES} tets={ARROW_TET_TILES} q15s={ARROW_Q15_TILES} sexs={ARROW_SEX_TILES} s17s={ARROW_SEPT17_TILES} o18s={ARROW_OCT18_TILES} n19s={ARROW_NOV19_TILES} v20s={ARROW_VIG20_TILES} u21s={ARROW_UNV21_TILES} d22s={ARROW_DUO22_TILES} t23s={ARROW_TRI23_TILES} q24s={ARROW_QUAT24_TILES}"
    )


if __name__ == "__main__":
    main()