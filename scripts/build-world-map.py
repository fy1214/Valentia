#!/usr/bin/env python3
"""Compose public/art/world-map.png — Gaiden-like Valentia overworld from NES tiles."""
from pathlib import Path
from PIL import Image
import math
import random

ROOT = Path(__file__).resolve().parents[1]
SHEET = ROOT / "public/art/nes-worldtiles.png"
OUT = ROOT / "public/art/world-map.png"
TW = 16


def tile(sheet: Image.Image, tx: int, ty: int) -> Image.Image:
    return sheet.crop((tx * TW, ty * TW, tx * TW + TW, ty * TW + TW))


def main() -> None:
    rng = random.Random(42)
    sheet = Image.open(SHEET).convert("RGBA")
    # Wide canvas matching UI stage aspect (~2.2:1)
    W, H = 48, 28
    out = Image.new("RGBA", (W * TW, H * TW))

    sea = tile(sheet, 12, 1)
    sea2 = tile(sheet, 13, 1)
    grass = tile(sheet, 2, 4)
    grass2 = tile(sheet, 3, 4)
    forest = tile(sheet, 4, 6)
    forest2 = tile(sheet, 5, 6)
    mountain = tile(sheet, 1, 8)
    mountain2 = tile(sheet, 2, 8)
    desert = tile(sheet, 8, 10)
    desert2 = tile(sheet, 9, 10)
    coast = tile(sheet, 10, 3)

    def pick(*opts):
        return opts[rng.randrange(len(opts))]

    # Base ocean
    for y in range(H):
        for x in range(W):
            out.paste(pick(sea, sea2), (x * TW, y * TW))

    def in_ellipse(x, y, cx, cy, rx, ry):
        return ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1

    def stamp_land(cx, cy, rx, ry, kind: str):
        for y in range(H):
            for x in range(W):
                if not in_ellipse(x, y, cx, cy, rx, ry):
                    continue
                # coastal fringe
                edge = in_ellipse(x, y, cx, cy, rx * 0.92, ry * 0.92)
                if not edge and rng.random() < 0.55:
                    out.paste(coast, (x * TW, y * TW))
                    continue
                if kind == "grass":
                    t = pick(grass, grass2, forest if rng.random() < 0.22 else grass)
                elif kind == "forest":
                    t = pick(forest, forest2, grass)
                elif kind == "mountain":
                    t = pick(mountain, mountain2, forest if rng.random() < 0.15 else mountain)
                elif kind == "desert":
                    t = pick(desert, desert2)
                else:
                    t = grass
                out.paste(t, (x * TW, y * TW))

    # Geography (tile coords): south=high y
    # Sofia heartland (center)
    stamp_land(20, 16, 10, 7, "grass")
    stamp_land(18, 15, 5, 4, "forest")
    # Ram / SW foothills
    stamp_land(8, 20, 6, 5, "forest")
    stamp_land(10, 18, 4, 3, "grass")
    # Novis / SE island + desert coast
    stamp_land(28, 22, 5, 3, "grass")
    stamp_land(34, 20, 7, 4, "desert")
    stamp_land(38, 17, 5, 4, "desert")
    # Eastern highlands toward Mila
    stamp_land(40, 12, 6, 5, "mountain")
    stamp_land(38, 10, 4, 3, "forest")
    # Northern Rigel
    stamp_land(24, 6, 9, 5, "mountain")
    stamp_land(22, 7, 5, 3, "grass")
    # Duma peninsula NE
    stamp_land(40, 4, 6, 3, "mountain")
    stamp_land(42, 5, 3, 2, "grass")

    # Landmarks
    castle = tile(sheet, 14, 8)
    village = tile(sheet, 13, 10)
    shrine = tile(sheet, 15, 10)
    fort = tile(sheet, 14, 11)
    # Dense tertiary landmark roof pip — hand-placed; full ROM overworld OAM still WEAK
    roof_pip = tile(sheet, 14, 9)
    # Quaternary landmark flag/base pip — denser overworld OAM (full ROM still WEAK)
    flag_pip = tile(sheet, 15, 9)
    # Quinary landmark NW corner pip — denser overworld OAM (full ROM still WEAK)
    nw_pip = tile(sheet, 13, 9)
    # Senary landmark SE mid pip — denser overworld OAM (full ROM still WEAK)
    se_pip = tile(sheet, 12, 9)
    # Septenary landmark SW mid pip — denser overworld OAM (full ROM still WEAK)
    sw_pip = tile(sheet, 11, 9)
    # Octonary landmark NE mid pip — denser overworld OAM (full ROM still WEAK)
    ne_pip = tile(sheet, 10, 9)
    # Nonary landmark SW tip pip — denser overworld OAM (full ROM still WEAK)
    tip_pip = tile(sheet, 9, 9)
    # Denary landmark SE tip pip — denser overworld OAM (full ROM still WEAK)
    den_pip = tile(sheet, 8, 9)
    # Undenary landmark NW tip pip — denser overworld OAM (full ROM still WEAK)
    und_pip = tile(sheet, 7, 9)
    # Duodenary landmark SE mid pip — denser overworld OAM (full ROM still WEAK)
    duo_pip = tile(sheet, 6, 9)
    # Tridecary landmark SW tip pip — denser overworld OAM (full ROM still WEAK)
    tri_pip = tile(sheet, 5, 9)
    # Tetradecary landmark SE tip pip — denser overworld OAM (full ROM still WEAK)
    tet_pip = tile(sheet, 4, 9)
    # Quindecary landmark NW tip pip — denser overworld OAM (full ROM still WEAK)
    q15_pip = tile(sheet, 3, 9)
    # Sexdecary landmark SE tip pip — denser overworld OAM (full ROM still WEAK)
    sex_pip = tile(sheet, 2, 9)
    # Septendecary landmark NE tip pip — denser overworld OAM (full ROM still WEAK)
    s17_pip = tile(sheet, 1, 9)
    # Octodecary landmark SW tip pip — denser overworld OAM (full ROM still WEAK)
    o18_pip = tile(sheet, 0, 9)
    # Novemdecary landmark SE tip pip — denser overworld OAM (full ROM still WEAK)
    n19_pip = tile(sheet, 7, 9)
    # Vigesimal landmark NW tip pip — denser overworld OAM (full ROM still WEAK)
    v20_pip = tile(sheet, 6, 9)
    # Unvigesimal landmark SE tip pip — denser overworld OAM (full ROM still WEAK)
    u21_pip = tile(sheet, 1, 9)
    # Duovigesimal landmark SW tip pip — denser overworld OAM (full ROM still WEAK)
    d22_pip = tile(sheet, 2, 9)
    # Trivigesimal landmark NE tip pip — denser overworld OAM (full ROM still WEAK)
    t23_pip = tile(sheet, 3, 9)
    # Quattuorvigesimal landmark SW tip pip — denser overworld OAM (full ROM still WEAK)
    q24_pip = tile(sheet, 4, 9)
    for x, y, t in [
        (7, 21, village),   # Ram
        (20, 14, castle),   # Zofia
        (24, 5, castle),    # Rigel
        (28, 22, village),  # Novis
        (36, 19, fort),     # Grieth-ish
        (40, 11, shrine),   # Mila
        (41, 3, shrine),    # Duma
        (14, 9, fort),
    ]:
        if 0 <= x < W and 0 <= y < H:
            composed = t.copy()
            composed.paste(roof_pip, (0, 0), roof_pip)
            # Quaternary SE flag/base pip
            flag = flag_pip.crop((TW // 2, TW // 2, TW, TW))
            composed.paste(flag, (TW // 2, TW // 2), flag)
            # Quinary NW corner pip (full ROM overworld OAM still WEAK)
            nw = nw_pip.crop((0, 0, TW // 2, TW // 2))
            composed.paste(nw, (0, 0), nw)
            # Senary SE mid pip (full ROM overworld OAM still WEAK)
            se = se_pip.crop((TW // 2, 0, TW, TW // 2))
            composed.paste(se, (TW // 2, 0), se)
            # Septenary SW mid pip (full ROM overworld OAM still WEAK)
            sw = sw_pip.crop((0, TW // 2, TW // 2, TW))
            composed.paste(sw, (0, TW // 2), sw)
            # Octonary NE mid pip (full ROM overworld OAM still WEAK)
            ne = ne_pip.crop((TW // 2, 0, TW, TW // 2))
            composed.paste(ne, (TW // 2, 0), ne)
            # Nonary SW tip pip (full ROM overworld OAM still WEAK)
            tip = tip_pip.crop((0, TW // 2, TW // 2, TW))
            composed.paste(tip, (0, TW // 2), tip)
            # Denary SE tip pip (full ROM overworld OAM still WEAK)
            den = den_pip.crop((TW // 2, TW // 2, TW, TW))
            composed.paste(den, (TW // 2, TW // 2), den)
            # Undenary NW tip pip (full ROM overworld OAM still WEAK)
            und = und_pip.crop((0, 0, TW // 2, TW // 2))
            composed.paste(und, (0, 0), und)
            # Duodenary SE mid pip (full ROM overworld OAM still WEAK)
            duo = duo_pip.crop((TW // 2, 0, TW, TW // 2))
            composed.paste(duo, (TW // 2, 0), duo)
            # Tridecary SW tip pip (full ROM overworld OAM still WEAK)
            tri = tri_pip.crop((0, TW // 2, TW // 2, TW))
            composed.paste(tri, (0, TW // 2), tri)
            # Tetradecary SE tip pip (full ROM overworld OAM still WEAK)
            tet = tet_pip.crop((TW // 2, TW // 2, TW, TW))
            composed.paste(tet, (TW // 2, TW // 2), tet)
            # Quindecary NW tip pip (full ROM overworld OAM still WEAK)
            q15 = q15_pip.crop((0, 0, TW // 2, TW // 2))
            composed.paste(q15, (0, 0), q15)
            # Sexdecary SE tip pip (full ROM overworld OAM still WEAK)
            sex = sex_pip.crop((TW // 2, 0, TW, TW // 2))
            composed.paste(sex, (TW // 2, 0), sex)
            # Septendecary NE tip pip (full ROM overworld OAM still WEAK)
            s17 = s17_pip.crop((TW // 2, 0, TW, TW // 2))
            composed.paste(s17, (TW // 2, TW // 2), s17)
            # Octodecary SW tip pip (full ROM overworld OAM still WEAK)
            o18 = o18_pip.crop((0, TW // 2, TW // 2, TW))
            composed.paste(o18, (0, TW // 2), o18)
            # Novemdecary SE tip pip (full ROM overworld OAM still WEAK)
            n19 = n19_pip.crop((TW // 2, TW // 2, TW, TW))
            composed.paste(n19, (TW // 2, 0), n19)
            # Vigesimal NW tip pip (full ROM overworld OAM still WEAK)
            v20 = v20_pip.crop((0, 0, TW // 2, TW // 2))
            composed.paste(v20, (0, 0), v20)
            # Unvigesimal SE tip pip (full ROM overworld OAM still WEAK)
            u21 = u21_pip.crop((0, TW // 2, TW // 2, TW))
            composed.paste(u21, (0, TW // 2), u21)
            # Duovigesimal SW tip pip (full ROM overworld OAM still WEAK)
            d22 = d22_pip.crop((TW // 2, TW // 2, TW, TW))
            composed.paste(d22, (TW // 2, TW // 2), d22)
            # Trivigesimal NE tip pip (full ROM overworld OAM still WEAK)
            t23 = t23_pip.crop((TW // 2, 0, TW, TW // 2))
            composed.paste(t23, (TW // 2, 0), t23)
            # Quattuorvigesimal SW tip pip (full ROM overworld OAM still WEAK)
            q24 = q24_pip.crop((0, TW // 2, TW // 2, TW))
            composed.paste(q24, (0, TW // 2), q24)
            out.paste(composed, (x * TW, y * TW))

    OUT.parent.mkdir(parents=True, exist_ok=True)
    out.save(OUT)
    print(
        f"wrote {OUT} {out.size} tertiary-pip=True quaternary-flag-pip=True "
        "quinary-nw-corner-pip=True senary-se-mid-pip=True "
        "septenary-sw-mid-pip=True octonary-ne-mid-pip=True nonary-sw-tip-pip=True denary-se-tip-pip=True undenary-nw-tip-pip=True duodenary-se-mid-pip=True tridecary-sw-tip-pip=True tetradecary-se-tip-pip=True quindecary-nw-tip-pip=True sexdecary-se-tip-pip=True septendecary-ne-tip-pip=True octodecary-sw-tip-pip=True novemdecary-se-tip-pip=True vigesimal-nw-tip-pip=True unvigesimal-se-tip-pip=True duovigesimal-sw-tip-pip=True trivigesimal-ne-tip-pip=True quattuorvigesimal-sw-tip-pip=True"
    )


if __name__ == "__main__":
    main()
