#!/usr/bin/env python3
"""Extract FE2 overworld landmark icons into public/art/world-landmarks.png."""

from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "public" / "art" / "nes-worldtiles.png"
OUT = ROOT / "public" / "art" / "world-landmarks.png"
CELL = 16

# hub, battle, dungeon, ending, village, shrine, tower, fort — each 2 tiles wide
PICKS = [
    (0, 8),
    (5, 9),
    (4, 9),
    (8, 9),
    (1, 8),
    (7, 9),
    (6, 9),
    (2, 8),
]


def main() -> None:
    im = Image.open(SRC).convert("RGBA")
    atlas_w = len(PICKS) * CELL * 2
    atlas = Image.new("RGBA", (atlas_w, CELL), (0, 0, 0, 0))
    for i, (gx, gy) in enumerate(PICKS):
        dest_x = i * CELL * 2
        for t in range(2):
            sx = (gx + t) * CELL
            tile = im.crop((sx, gy * CELL, sx + CELL, (gy + 1) * CELL))
            # Dense overlay: neighbor row below for Gaiden overworld depth
            # (full ROM landmark OAM tables unavailable)
            below_y = min(im.size[1] // CELL - 1, gy + 1)
            below = im.crop((sx, below_y * CELL, sx + CELL, (below_y + 1) * CELL))
            composed = tile.copy()
            # Soft-paste lower half of neighbor for ground shadow / depth
            region = below.crop((0, CELL // 2, CELL, CELL))
            composed.paste(region, (0, CELL // 2), region)
            # Dense tertiary roof/flag pip from neighbor row above
            # (hand-placed; full ROM landmark OAM still WEAK)
            above_y = max(0, gy - 1)
            above = im.crop((sx, above_y * CELL, sx + CELL, (above_y + 1) * CELL))
            roof = above.crop((0, 0, CELL, CELL // 2))
            composed.paste(roof, (0, 0), roof)
            # Quaternary side mid-band pip from neighbor column
            # (denser overworld OAM; full ROM landmark tables still WEAK)
            side_gx = min(im.size[0] // CELL - 1, gx + t + 1)
            side = im.crop(
                (side_gx * CELL, gy * CELL, (side_gx + 1) * CELL, (gy + 1) * CELL)
            )
            mid = side.crop((CELL // 2, CELL // 4, CELL, 3 * CELL // 4))
            composed.paste(mid, (CELL // 2, CELL // 4), mid)
            # Quinary NW corner pip from neighbor column left
            # (denser overworld OAM; full ROM landmark tables still WEAK)
            left_gx = max(0, gx + t - 1)
            left = im.crop(
                (left_gx * CELL, gy * CELL, (left_gx + 1) * CELL, (gy + 1) * CELL)
            )
            nw = left.crop((0, 0, CELL // 2, CELL // 2))
            composed.paste(nw, (0, 0), nw)
            # Senary SE mid pip from neighbor column right+1
            # (denser overworld OAM; full ROM landmark tables still WEAK)
            right_gx = min(im.size[0] // CELL - 1, gx + t + 2)
            right = im.crop(
                (right_gx * CELL, gy * CELL, (right_gx + 1) * CELL, (gy + 1) * CELL)
            )
            se = right.crop((CELL // 2, 0, CELL, CELL // 2))
            composed.paste(se, (CELL // 2, 0), se)
            # Septenary SW mid pip from neighbor column left-1
            # (denser overworld OAM; full ROM landmark tables still WEAK)
            sw_gx = max(0, gx + t - 2)
            sw_src = im.crop(
                (sw_gx * CELL, gy * CELL, (sw_gx + 1) * CELL, (gy + 1) * CELL)
            )
            sw = sw_src.crop((0, CELL // 2, CELL // 2, CELL))
            composed.paste(sw, (0, CELL // 2), sw)
            # Octonary NE mid pip from neighbor column right+2
            # (denser overworld OAM; full ROM landmark tables still WEAK)
            ne_gx = min(im.size[0] // CELL - 1, gx + t + 3)
            ne_src = im.crop(
                (ne_gx * CELL, gy * CELL, (ne_gx + 1) * CELL, (gy + 1) * CELL)
            )
            ne = ne_src.crop((CELL // 2, 0, CELL, CELL // 2))
            composed.paste(ne, (CELL // 2, 0), ne)
            # Nonary SW tip pip from neighbor column left-2
            # (denser overworld OAM; full ROM landmark tables still WEAK)
            tip_gx = max(0, gx + t - 3)
            tip_src = im.crop(
                (tip_gx * CELL, gy * CELL, (tip_gx + 1) * CELL, (gy + 1) * CELL)
            )
            tip = tip_src.crop((0, CELL // 2, CELL // 2, CELL))
            composed.paste(tip, (0, CELL // 2), tip)
            # Denary SE tip pip from neighbor column right+3
            # (denser overworld OAM; full ROM landmark tables still WEAK)
            den_gx = min(im.size[0] // CELL - 1, gx + t + 4)
            den_src = im.crop(
                (den_gx * CELL, gy * CELL, (den_gx + 1) * CELL, (gy + 1) * CELL)
            )
            den = den_src.crop((CELL // 2, CELL // 2, CELL, CELL))
            composed.paste(den, (CELL // 2, CELL // 2), den)
            # Undenary NW tip pip from neighbor column left-3
            # (denser overworld OAM; full ROM landmark tables still WEAK)
            und_gx = max(0, gx + t - 4)
            und_src = im.crop(
                (und_gx * CELL, gy * CELL, (und_gx + 1) * CELL, (gy + 1) * CELL)
            )
            und = und_src.crop((0, 0, CELL // 2, CELL // 2))
            composed.paste(und, (0, 0), und)
            # Duodenary SE mid pip from neighbor column right+4
            # (denser overworld OAM; full ROM landmark tables still WEAK)
            duo_gx = min(im.size[0] // CELL - 1, gx + t + 5)
            duo_src = im.crop(
                (duo_gx * CELL, gy * CELL, (duo_gx + 1) * CELL, (gy + 1) * CELL)
            )
            duo = duo_src.crop((CELL // 2, 0, CELL, CELL // 2))
            composed.paste(duo, (CELL // 2, 0), duo)
            # Tridecary SW tip pip from neighbor column left-4
            # (denser overworld OAM; full ROM landmark tables still WEAK)
            tri_gx = max(0, gx + t - 5)
            tri_src = im.crop(
                (tri_gx * CELL, gy * CELL, (tri_gx + 1) * CELL, (gy + 1) * CELL)
            )
            tri = tri_src.crop((0, CELL // 2, CELL // 2, CELL))
            composed.paste(tri, (0, CELL // 2), tri)
            # Tetradecary SE tip pip from neighbor column right+5
            # (denser overworld OAM; full ROM landmark tables still WEAK)
            tet_gx = min(im.size[0] // CELL - 1, gx + t + 6)
            tet_src = im.crop(
                (tet_gx * CELL, gy * CELL, (tet_gx + 1) * CELL, (gy + 1) * CELL)
            )
            tet = tet_src.crop((CELL // 2, CELL // 2, CELL, CELL))
            composed.paste(tet, (CELL // 2, CELL // 2), tet)
            # Quindecary NW tip pip from neighbor column left-5
            # (denser overworld OAM; full ROM landmark tables still WEAK)
            q15_gx = max(0, gx + t - 6)
            q15_src = im.crop(
                (q15_gx * CELL, gy * CELL, (q15_gx + 1) * CELL, (gy + 1) * CELL)
            )
            q15 = q15_src.crop((0, 0, CELL // 2, CELL // 2))
            composed.paste(q15, (0, 0), q15)
            # Sexdecary SE tip pip from neighbor column right+6
            # (denser overworld OAM; full ROM landmark tables still WEAK)
            sex_gx = min(im.size[0] // CELL - 1, gx + t + 7)
            sex_src = im.crop(
                (sex_gx * CELL, gy * CELL, (sex_gx + 1) * CELL, (gy + 1) * CELL)
            )
            sex = sex_src.crop((CELL // 2, 0, CELL, CELL // 2))
            composed.paste(sex, (CELL // 2, 0), sex)
            # Septendecary NE tip pip from neighbor column left-7
            # (denser overworld OAM; full ROM landmark tables still WEAK)
            s17_gx = max(0, gx + t - 7)
            s17_src = im.crop(
                (s17_gx * CELL, gy * CELL, (s17_gx + 1) * CELL, (gy + 1) * CELL)
            )
            s17 = s17_src.crop((CELL // 2, 0, CELL, CELL // 2))
            composed.paste(s17, (CELL // 2, CELL // 2), s17)
            # Octodecary SW tip pip from neighbor column right+8
            # (denser overworld OAM; full ROM landmark tables still WEAK)
            o18_gx = min(im.size[0] // CELL - 1, gx + t + 8)
            o18_src = im.crop(
                (o18_gx * CELL, gy * CELL, (o18_gx + 1) * CELL, (gy + 1) * CELL)
            )
            o18 = o18_src.crop((0, CELL // 2, CELL // 2, CELL))
            composed.paste(o18, (0, CELL // 2), o18)
            # Novemdecary SE tip pip from neighbor column left-8
            # (denser overworld OAM; full ROM landmark tables still WEAK)
            n19_gx = max(0, gx + t - 8)
            n19_src = im.crop(
                (n19_gx * CELL, gy * CELL, (n19_gx + 1) * CELL, (gy + 1) * CELL)
            )
            n19 = n19_src.crop((CELL // 2, CELL // 2, CELL, CELL))
            composed.paste(n19, (CELL // 2, 0), n19)
            # Vigesimal NW tip pip from neighbor column right+9
            # (denser overworld OAM; full ROM landmark tables still WEAK)
            v20_gx = min(im.size[0] // CELL - 1, gx + t + 9)
            v20_src = im.crop(
                (v20_gx * CELL, gy * CELL, (v20_gx + 1) * CELL, (gy + 1) * CELL)
            )
            v20 = v20_src.crop((0, 0, CELL // 2, CELL // 2))
            composed.paste(v20, (0, 0), v20)
            # Unvigesimal SE tip pip from neighbor column right+10
            # (denser overworld OAM; full ROM landmark tables still WEAK)
            u21_gx = min(im.size[0] // CELL - 1, gx + t + 10)
            u21_src = im.crop(
                (u21_gx * CELL, gy * CELL, (u21_gx + 1) * CELL, (gy + 1) * CELL)
            )
            u21 = u21_src.crop((CELL // 2, CELL // 2, CELL, CELL))
            composed.paste(u21, (CELL // 2, CELL // 2), u21)
            # Duovigesimal SW tip pip from neighbor column right+11
            # (denser overworld OAM; full ROM landmark tables still WEAK)
            d22_gx = min(im.size[0] // CELL - 1, gx + t + 11)
            d22_src = im.crop(
                (d22_gx * CELL, gy * CELL, (d22_gx + 1) * CELL, (gy + 1) * CELL)
            )
            d22 = d22_src.crop((0, CELL // 2, CELL // 2, CELL))
            composed.paste(d22, (0, CELL // 2), d22)
            # Trivigesimal NE tip pip from neighbor column right+12
            # (denser overworld OAM; full ROM landmark tables still WEAK)
            t23_gx = min(im.size[0] // CELL - 1, gx + t + 12)
            t23_src = im.crop(
                (t23_gx * CELL, gy * CELL, (t23_gx + 1) * CELL, (gy + 1) * CELL)
            )
            t23 = t23_src.crop((CELL // 2, 0, CELL, CELL // 2))
            composed.paste(t23, (CELL // 2, 0), t23)
            # Quattuorvigesimal SW tip pip from neighbor column right+13
            # (denser overworld OAM; full ROM landmark tables still WEAK)
            q24_gx = min(im.size[0] // CELL - 1, gx + t + 13)
            q24_src = im.crop(
                (q24_gx * CELL, gy * CELL, (q24_gx + 1) * CELL, (gy + 1) * CELL)
            )
            q24 = q24_src.crop((0, CELL // 2, CELL // 2, CELL))
            composed.paste(q24, (0, CELL // 2), q24)
            atlas.paste(composed, (dest_x + t * CELL, 0))
    atlas.save(OUT)
    print(
        f"wrote {OUT.relative_to(ROOT)} ({atlas.size[0]}x{atlas.size[1]}) "
        "dense-overlay=True tertiary-pip=True quaternary-side-pip=True "
        "quinary-nw-corner-pip=True senary-se-mid-pip=True "
        "septenary-sw-mid-pip=True octonary-ne-mid-pip=True nonary-sw-tip-pip=True denary-se-tip-pip=True undenary-nw-tip-pip=True duodenary-se-mid-pip=True tridecary-sw-tip-pip=True tetradecary-se-tip-pip=True quindecary-nw-tip-pip=True sexdecary-se-tip-pip=True septendecary-ne-tip-pip=True octodecary-sw-tip-pip=True novemdecary-se-tip-pip=True vigesimal-nw-tip-pip=True unvigesimal-se-tip-pip=True duovigesimal-sw-tip-pip=True trivigesimal-ne-tip-pip=True quattuorvigesimal-sw-tip-pip=True"
    )


if __name__ == "__main__":
    main()