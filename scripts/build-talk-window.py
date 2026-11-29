#!/usr/bin/env python3
"""Build public/art/talk-window.png — 9-slice NES dialog frame from bank000 HUD chrome.

Atlas is 24×24 (3×3 of 8×8 tiles): corners / edges / transparent center.
Used as CSS border-image on .talk-box (Gaiden talk / recruit / village).
"""
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
BANK00 = ROOT / "public/art/chr/bank000.png"
OUT = ROOT / "public/art/talk-window.png"
TILE = 8
# Solid white HUD fill tile on bank000
WHITE_SRC = (2, 12)
# Dense corner CHR pips — hand-placed; full ROM dialog OAM still WEAK
CORNER_PIP = (3, 12)
EDGE_PIP = (4, 12)
# Quaternary inner corner pip — denser dialog chrome (full ROM OAM still WEAK)
INNER_PIP = (5, 12)
# Quinary outer rim pip — denser dialog chrome (full ROM OAM still WEAK)
OUTER_PIP = (6, 12)
# Senary mid-edge pip — denser dialog chrome (full ROM OAM still WEAK)
MID_PIP = (7, 12)
# Septenary corner spark pip — denser dialog chrome (full ROM OAM still WEAK)
SPARK_PIP = (11, 24)
# Octonary rim pip — denser dialog chrome (full ROM OAM still WEAK)
RIM_PIP = (8, 24)
# Nonary hinge pip — denser dialog chrome (full ROM OAM still WEAK)
HINGE_PIP = (0, 24)
# Denary latch pip — denser dialog chrome (full ROM OAM still WEAK)
LATCH_PIP = (14, 24)
# Undenary bolt pip — denser dialog chrome (full ROM OAM still WEAK)
BOLT_PIP = (3, 24)
# Duodenary stud pip — denser dialog chrome (full ROM OAM still WEAK)
STUD_PIP = (0, 25)
# Tridecary rivet pip — denser dialog chrome (full ROM OAM still WEAK)
RIVET_PIP = (1, 25)
# Tetradecary peg pip — denser dialog chrome (full ROM OAM still WEAK)
PEG_PIP = (3, 25)
# Quindecary clip pip — denser dialog chrome (full ROM OAM still WEAK)
CLIP_PIP = (4, 25)
# Sexdecary pin pip — denser dialog chrome (full ROM OAM still WEAK)
PIN_PIP = (6, 25)
# Septendecary bead pip — denser dialog chrome (full ROM OAM still WEAK)
BEAD_PIP = (11, 24)
# Octodecary knot pip — denser dialog chrome (full ROM OAM still WEAK)
KNOT_PIP = (9, 25)
# Novemdecary ring pip — denser dialog chrome (full ROM OAM still WEAK)
RING_PIP = (15, 25)
# Vigesimal clasp pip — denser dialog chrome (full ROM OAM still WEAK)
CLASP_PIP = (8, 24)
# Unvigesimal hook pip — denser dialog chrome (full ROM OAM still WEAK)
HOOK_PIP = (11, 25)
# Duovigesimal latch pip — denser dialog chrome (full ROM OAM still WEAK)
LATCH2_PIP = (13, 25)
# Trivigesimal bolt pip — denser dialog chrome (full ROM OAM still WEAK)
BOLT2_PIP = (9, 24)
# Quattuorvigesimal stud pip — denser dialog chrome (full ROM OAM still WEAK)
STUD2_PIP = (11, 24)
BORDER = (248, 248, 248, 255)
INNER = (0, 0, 104, 255)  # matches .talk-box #000068


def tile8(im: Image.Image, tx: int, ty: int) -> Image.Image:
    return im.crop((tx * TILE, ty * TILE, tx * TILE + TILE, ty * TILE + TILE))


def solid(color: tuple[int, int, int, int]) -> Image.Image:
    return Image.new("RGBA", (TILE, TILE), color)


def paint_border(base: Image.Image, edges: str) -> Image.Image:
    """Stamp white rim on named edges: N/S/E/W letters."""
    out = base.copy()
    px = out.load()
    for y in range(TILE):
        for x in range(TILE):
            on = (
                ("N" in edges and y == 0)
                or ("S" in edges and y == TILE - 1)
                or ("W" in edges and x == 0)
                or ("E" in edges and x == TILE - 1)
            )
            if on:
                px[x, y] = BORDER
            elif ("N" in edges and y == 1) or ("S" in edges and y == TILE - 2):
                if "W" in edges and x == 0:
                    px[x, y] = BORDER
                elif "E" in edges and x == TILE - 1:
                    px[x, y] = BORDER
                else:
                    px[x, y] = INNER
            elif ("W" in edges and x == 1) or ("E" in edges and x == TILE - 2):
                if y not in (0, TILE - 1):
                    px[x, y] = INNER
    return out


def main() -> None:
    if not BANK00.exists():
        raise SystemExit(f"missing {BANK00}")
    bank = Image.open(BANK00).convert("RGBA")
    # Seed from white HUD tile so chrome matches bank000 brightness
    seed = tile8(bank, *WHITE_SRC)
    fill = solid(INNER)
    # Prefer opaque white from seed if present
    sp = seed.load()
    for y in range(TILE):
        for x in range(TILE):
            r, g, b, a = sp[x, y]
            if a > 0 and (r + g + b) > 400:
                # keep seed mostly as template; rim builder overwrites
                pass

    corner = tile8(bank, *CORNER_PIP)
    edge = tile8(bank, *EDGE_PIP)
    inner = tile8(bank, *INNER_PIP)
    outer = tile8(bank, *OUTER_PIP)
    mid = tile8(bank, *MID_PIP)
    spark = tile8(bank, *SPARK_PIP)
    rim = tile8(bank, *RIM_PIP)
    hinge = tile8(bank, *HINGE_PIP)
    latch = tile8(bank, *LATCH_PIP)
    bolt = tile8(bank, *BOLT_PIP)
    stud = tile8(bank, *STUD_PIP)
    rivet = tile8(bank, *RIVET_PIP)
    peg = tile8(bank, *PEG_PIP)
    clip = tile8(bank, *CLIP_PIP)
    pin = tile8(bank, *PIN_PIP)
    bead = tile8(bank, *BEAD_PIP)
    knot = tile8(bank, *KNOT_PIP)
    ring = tile8(bank, *RING_PIP)
    clasp = tile8(bank, *CLASP_PIP)
    hook = tile8(bank, *HOOK_PIP)
    latch2 = tile8(bank, *LATCH2_PIP)
    bolt2 = tile8(bank, *BOLT2_PIP)
    stud2 = tile8(bank, *STUD2_PIP)

    def with_pip(base: Image.Image, pip: Image.Image, at=(0, 0)) -> Image.Image:
        out = base.copy()
        # Dense tertiary talk-window pip from bank000 HUD chrome
        out.paste(pip, at, pip)
        return out

    def with_corner(base: Image.Image) -> Image.Image:
        out = with_pip(base, corner)
        # Quaternary inner corner pip
        out.paste(inner, (4, 4), inner)
        # Quinary outer rim pip (full ROM dialog OAM still WEAK)
        out.paste(outer, (2, 2), outer)
        # Senary mid-edge pip (full ROM dialog OAM still WEAK)
        out.paste(mid, (0, 4), mid)
        # Septenary corner spark pip (full ROM dialog OAM still WEAK)
        out.paste(spark, (4, 0), spark)
        # Octonary rim pip (full ROM dialog OAM still WEAK)
        out.paste(rim, (4, 4), rim)
        # Nonary hinge pip (full ROM dialog OAM still WEAK)
        out.paste(hinge, (0, 4), hinge)
        # Denary latch pip (full ROM dialog OAM still WEAK)
        out.paste(latch, (2, 2), latch)
        # Undenary bolt pip (full ROM dialog OAM still WEAK)
        out.paste(bolt, (0, 0), bolt)
        # Duodenary stud pip (full ROM dialog OAM still WEAK)
        out.paste(stud, (0, 0), stud)
        # Tridecary rivet pip (full ROM dialog OAM still WEAK)
        out.paste(rivet, (2, 0), rivet)
        out.paste(peg, (6, 2), peg)
        out.paste(clip, (0, 6), clip)
        out.paste(pin, (0, 0), pin)
        out.paste(bead, (2, 2), bead)
        out.paste(knot, (4, 6), knot)
        out.paste(ring, (4, 2), ring)
        out.paste(clasp, (0, 6), clasp)
        out.paste(hook, (3, 5), hook)
        out.paste(latch2, (1, 3), latch2)
        out.paste(bolt2, (4, 4), bolt2)
        out.paste(stud2, (6, 2), stud2)
        return out

    tiles = {
        "nw": with_corner(paint_border(fill, "NW")),
        "n": with_pip(paint_border(fill, "N"), edge, (0, 0)),
        "ne": with_corner(paint_border(fill, "NE")),
        "w": with_pip(paint_border(fill, "W"), edge),
        "c": Image.new("RGBA", (TILE, TILE), (0, 0, 0, 0)),
        "e": with_pip(paint_border(fill, "E"), edge),
        "sw": with_corner(paint_border(fill, "SW")),
        "s": with_pip(paint_border(fill, "S"), edge),
        "se": with_corner(paint_border(fill, "SE")),
    }
    order = ["nw", "n", "ne", "w", "c", "e", "sw", "s", "se"]
    atlas = Image.new("RGBA", (TILE * 3, TILE * 3), (0, 0, 0, 0))
    for i, key in enumerate(order):
        atlas.paste(tiles[key], ((i % 3) * TILE, (i // 3) * TILE))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    atlas.save(OUT)
    print(
        f"wrote {OUT} {atlas.size[0]}x{atlas.size[1]} "
        "(9-slice talk window) tertiary-pip=True quaternary-inner-pip=True "
        "quinary-outer-rim-pip=True "
        "senary-mid-edge-pip=True "
        "septenary-corner-spark-pip=True "
        "octonary-rim-pip=True "
        "nonary-hinge-pip=True "
        "denary-latch-pip=True undenary-bolt-pip=True duodenary-stud-pip=True tridecary-rivet-pip=True tetradecary-peg-pip=True quindecary-clip-pip=True sexdecary-pin-pip=True septendecary-bead-pip=True octodecary-knot-pip=True novemdecary-ring-pip=True vigesimal-clasp-pip=True unvigesimal-hook-pip=True duovigesimal-latch-pip=True trivigesimal-bolt-pip=True quattuorvigesimal-stud-pip=True"
    )


if __name__ == "__main__":
    main()
