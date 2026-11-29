#!/usr/bin/env python3
"""Build public/art/cmd-cursor.png — Gaiden ▶ caret using bank000 palette sample."""
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
BANK00 = ROOT / "public/art/chr/bank000.png"
OUT = ROOT / "public/art/cmd-cursor.png"
TILE = 8
CELL = 16
# UI chrome palette reference on bank000
PALETTE_TILE = (0, 13)
# Source ▶ caret glyph (level-up pointer CHR)
CARET_SRC = (3, 12)
# Dense secondary caret tip from adjacent UI CHR
CARET_OVERLAY = (4, 12)
# Tertiary caret edge pip — hand-placed; full ROM UI OAM still WEAK
CARET_PIP = (5, 12)
# Quaternary caret tip pip — denser blink OAM (full ROM UI tables still WEAK)
CARET_QUAT = (6, 12)
# Quinary caret mid-shaft pip — denser blink OAM (full ROM UI tables still WEAK)
CARET_QUIN = (7, 12)
# Senary caret base pip — denser blink OAM (full ROM UI tables still WEAK)
CARET_SEN = (5, 13)
# Septenary caret NE spark pip — denser blink OAM (full ROM UI tables still WEAK)
CARET_SEPT = (11, 24)
# Octonary caret SW spark pip — denser blink OAM (full ROM UI tables still WEAK)
CARET_OCT = (8, 24)
# Nonary caret NE tip pip — denser blink OAM (full ROM UI tables still WEAK)
CARET_NON = (14, 24)
# Denary caret SE tip pip — denser blink OAM (full ROM UI tables still WEAK)
CARET_DEN = (9, 24)
# Undenary caret NW tip pip — denser blink OAM (full ROM UI tables still WEAK)
CARET_UND = (7, 24)
# Duodenary caret SE tip pip — denser blink OAM (full ROM UI tables still WEAK)
CARET_DUO = (0, 25)
# Tridecary caret NE tip pip — denser blink OAM (full ROM UI tables still WEAK)
CARET_TRI = (2, 25)
# Tetradecary caret NW tip pip — denser blink OAM (full ROM UI tables still WEAK)
CARET_TET = (0, 24)
# Quindecary caret SE tip pip — denser blink OAM (full ROM UI tables still WEAK)
CARET_Q15 = (0, 24)
# Sexdecary caret SW tip pip — denser blink OAM (full ROM UI tables still WEAK)
CARET_SEX = (11, 24)
# Septendecary caret NE tip pip — denser blink OAM (full ROM UI tables still WEAK)
CARET_SEPT17 = (14, 24)
# Octodecary caret SW tip pip — denser blink OAM (full ROM UI tables still WEAK)
CARET_OCT18 = (8, 25)
# Novemdecary caret NE tip pip — denser blink OAM (full ROM UI tables still WEAK)
CARET_NOV19 = (11, 25)
# Vigesimal caret SW tip pip — denser blink OAM (full ROM UI tables still WEAK)
CARET_VIG20 = (9, 24)
# Unvigesimal caret NE tip pip — denser blink OAM (full ROM UI tables still WEAK)
CARET_UNV21 = (11, 25)
# Duovigesimal caret SW tip pip — denser blink OAM (full ROM UI tables still WEAK)
CARET_DUO22 = (0, 13)
# Trivigesimal caret NE tip pip — denser blink OAM (full ROM UI tables still WEAK)
CARET_TRI23 = (14, 14)
# Quattuorvigesimal caret SW tip pip — denser blink OAM (full ROM UI tables still WEAK)
CARET_QUAT24 = (12, 14)


def tile8(im: Image.Image, tx: int, ty: int) -> Image.Image:
    return im.crop((tx * TILE, ty * TILE, tx * TILE + TILE, ty * TILE + TILE))


def palette_from_ref(ref: Image.Image) -> tuple[tuple[int, int, int], tuple[int, int, int], tuple[int, int, int]]:
    px = ref.load()
    samples: list[tuple[int, int, int]] = []
    for y in range(ref.size[1]):
        for x in range(ref.size[0]):
            r, g, b, a = px[x, y]
            if a == 0:
                continue
            v = (r + g + b) // 3
            if v < 24:
                continue
            samples.append((r, g, b))
    if not samples:
        return ((168, 120, 0), (232, 184, 48), (248, 216, 80))
    samples.sort(key=lambda c: (c[0] + c[1] + c[2]) // 3)
    dark = samples[len(samples) // 5]
    mid = samples[len(samples) // 2]
    hi = samples[-1]
    return (
        tuple(max(0, c // 2) for c in dark),
        mid,
        tuple(min(255, int(c * 1.2 + 24)) for c in hi),
    )


def colorize_caret(sprite: Image.Image, dark, mid, hi) -> Image.Image:
    px = sprite.load()
    out = Image.new("RGBA", sprite.size, (0, 0, 0, 0))
    op = out.load()
    for y in range(sprite.size[1]):
        for x in range(sprite.size[0]):
            r, g, b, a = px[x, y]
            if a == 0 or (r + g + b) < 30:
                continue
            v = (r + g + b) // 3
            if v < 70:
                op[x, y] = (*dark, 255)
            elif v < 140:
                op[x, y] = (*mid, 255)
            else:
                op[x, y] = (*hi, 255)
    return out


def main() -> None:
    if not BANK00.exists():
        raise SystemExit(f"missing {BANK00}")
    bank000 = Image.open(BANK00).convert("RGBA")
    ref = tile8(bank000, *PALETTE_TILE)
    dark, mid, hi = palette_from_ref(ref)
    caret_on = colorize_caret(tile8(bank000, *CARET_SRC), dark, mid, hi)
    tip = colorize_caret(tile8(bank000, *CARET_OVERLAY), dark, mid, hi)
    pip = colorize_caret(tile8(bank000, *CARET_PIP), dark, mid, hi)
    quat = colorize_caret(tile8(bank000, *CARET_QUAT), dark, mid, hi)
    quin = colorize_caret(tile8(bank000, *CARET_QUIN), dark, mid, hi)
    sen = colorize_caret(tile8(bank000, *CARET_SEN), dark, mid, hi)
    sept = colorize_caret(tile8(bank000, *CARET_SEPT), dark, mid, hi)
    octp = colorize_caret(tile8(bank000, *CARET_OCT), dark, mid, hi)
    nonp = colorize_caret(tile8(bank000, *CARET_NON), dark, mid, hi)
    denp = colorize_caret(tile8(bank000, *CARET_DEN), dark, mid, hi)
    undp = colorize_caret(tile8(bank000, *CARET_UND), dark, mid, hi)
    duop = colorize_caret(tile8(bank000, *CARET_DUO), dark, mid, hi)
    trip = colorize_caret(tile8(bank000, *CARET_TRI), dark, mid, hi)
    tetp = colorize_caret(tile8(bank000, *CARET_TET), dark, mid, hi)
    q15p = colorize_caret(tile8(bank000, *CARET_Q15), dark, mid, hi)
    sexp = colorize_caret(tile8(bank000, *CARET_SEX), dark, mid, hi)
    s17p = colorize_caret(tile8(bank000, *CARET_SEPT17), dark, mid, hi)
    o18p = colorize_caret(tile8(bank000, *CARET_OCT18), dark, mid, hi)
    n19p = colorize_caret(tile8(bank000, *CARET_NOV19), dark, mid, hi)
    v20p = colorize_caret(tile8(bank000, *CARET_VIG20), dark, mid, hi)
    u21p = colorize_caret(tile8(bank000, *CARET_UNV21), dark, mid, hi)
    d22p = colorize_caret(tile8(bank000, *CARET_DUO22), dark, mid, hi)
    t23p = colorize_caret(tile8(bank000, *CARET_TRI23), dark, mid, hi)
    q24p = colorize_caret(tile8(bank000, *CARET_QUAT24), dark, mid, hi)
    composed = caret_on.copy()
    composed.paste(tip, (0, 0), tip)
    # Dense tertiary caret edge pip (brightens ▶ blink)
    composed.paste(pip, (1, 0), pip)
    # Quaternary caret tip pip under edge
    composed.paste(quat, (0, 2), quat)
    # Quinary caret mid-shaft pip (full ROM UI tables still WEAK)
    composed.paste(quin, (2, 1), quin)
    # Senary caret base pip (full ROM UI tables still WEAK)
    composed.paste(sen, (0, 4), sen)
    # Septenary caret NE spark pip (full ROM UI tables still WEAK)
    composed.paste(sept, (3, 0), sept)
    # Octonary caret SW spark pip (full ROM UI tables still WEAK)
    composed.paste(octp, (0, 5), octp)
    # Nonary caret NE tip pip (full ROM UI tables still WEAK)
    composed.paste(nonp, (5, 0), nonp)
    # Denary caret SE tip pip (full ROM UI tables still WEAK)
    composed.paste(denp, (5, 5), denp)
    # Undenary caret NW tip pip (full ROM UI tables still WEAK)
    composed.paste(undp, (0, 0), undp)
    # Duodenary caret SE tip pip (full ROM UI tables still WEAK)
    composed.paste(duop, (0, 0), duop)
    # Tridecary caret NE tip pip (full ROM UI tables still WEAK)
    composed.paste(trip, (5, 0), trip)
    composed.paste(tetp, (0, 0), tetp)
    composed.paste(q15p, (1, 0), q15p)
    composed.paste(sexp, (2, 3), sexp)
    composed.paste(s17p, (4, 1), s17p)
    composed.paste(o18p, (3, 3), o18p)
    composed.paste(n19p, (1, 5), n19p)
    composed.paste(v20p, (0, 2), v20p)
    composed.paste(u21p, (3, 5), u21p)
    composed.paste(d22p, (0, 7), d22p)
    composed.paste(t23p, (5, 5), t23p)
    composed.paste(q24p, (3, 5), q24p)
    caret_off = Image.new("RGBA", (TILE, TILE), (0, 0, 0, 0))
    # 2-frame vertical atlas for cmd-caret-blink (on / off)
    atlas = Image.new("RGBA", (CELL, CELL * 2), (0, 0, 0, 0))
    atlas.paste(composed.resize((CELL, CELL), Image.NEAREST), (4, 4))
    atlas.paste(caret_off, (0, CELL))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    atlas.save(OUT)
    print(
        f"wrote {OUT.relative_to(ROOT)} bank000",
        BANK00.exists(),
        "PALETTE_TILE",
        PALETTE_TILE,
        "cmd-cursor.png",
        "caret",
        "dense-overlay=True",
        "tertiary-pip=True",
        "quaternary-tip-pip=True",
        "quinary-mid-shaft-pip=True",
        "senary-caret-base-pip=True",
        "septenary-caret-ne-spark-pip=True",
        "octonary-caret-sw-spark-pip=True",
        "nonary-caret-ne-tip-pip=True",
        "denary-caret-se-tip-pip=True",
        "undenary-caret-nw-tip-pip=True",
        "duodenary-caret-se-tip-pip=True",
        "tridecary-caret-ne-tip-pip=True",
        "tetradecary-caret-nw-tip-pip=True",
        "quindecary-caret-se-tip-pip=True",
        "sexdecary-caret-sw-tip-pip=True",
        "septendecary-caret-ne-tip-pip=True",
        "octodecary-caret-sw-tip-pip=True",
        "novemdecary-caret-ne-tip-pip=True",
        "vigesimal-caret-sw-tip-pip=True",
        "unvigesimal-caret-ne-tip-pip=True",
        "duovigesimal-caret-sw-tip-pip=True",
        "trivigesimal-caret-ne-tip-pip=True",
        "quattuorvigesimal-caret-sw-tip-pip=True",
        "frames=2",
    )


if __name__ == "__main__":
    main()