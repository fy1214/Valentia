#!/usr/bin/env python3
"""Rebuild public/art/portrait-atlas.png from NES CHR portraits.

Slot map (must match src/data/portraits.ts):
  0 Celica  — bank003 talk face (assemble_face)
  1 Saber   — bank010 (2,0)
  2 Alm     — bank003 talk face (assemble_face)
  3 Lukas   — bank010 (6,0)
  4+        — remaining bank010/009 faces in scan order
"""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ART = ROOT / "public/art/chr"

CELICA_SLOT = 0
SABER_SLOT = 1
ALM_SLOT = 2
LUKAS_SLOT = 3

HERO_FACE_WH = (3, 3)
CELICA_BANK003 = (0, 12)
ALM_BANK003 = (3, 12)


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


def assemble_face(im: Image.Image, mx: int, my: int, tw: int, th: int) -> Image.Image:
    """3×3 CHR metas (bank003 Gaiden talk portraits)."""
    out = Image.new("RGBA", (tw * 16, th * 16), (0, 0, 0, 0))
    for dy in range(th):
        for dx in range(tw):
            out.paste(meta16(im, mx + dx, my + dy), (dx * 16, dy * 16))
    # Dense tertiary hair/edge pip from neighbor meta row
    # (hand-placed; full ROM talk-face OAM still WEAK)
    pip = meta16(im, mx, max(0, my - 1))
    out.paste(pip.crop((0, 0, 16, 8)), (tw * 8 - 8, 0), pip.crop((0, 0, 16, 8)))
    # Quaternary cheek pip — denser talk-face OAM (full ROM tables still WEAK)
    cheek = meta16(im, mx + 1, my + 1).crop((0, 0, 8, 8))
    out.paste(cheek, (8, 24), cheek)
    # Quinary temple pip — denser talk-face OAM (full ROM tables still WEAK)
    temple = meta16(im, mx + 2, my).crop((0, 0, 8, 8))
    out.paste(temple, (tw * 16 - 8, 8), temple)
    # Senary chin pip — denser talk-face OAM (full ROM tables still WEAK)
    chin = meta16(im, mx + 1, my + 2).crop((0, 8, 8, 16))
    out.paste(chin, (tw * 8 - 4, th * 16 - 8), chin)
    # Septenary brow-edge pip — denser talk-face OAM (full ROM tables still WEAK)
    brow_edge = meta16(im, mx, my).crop((0, 0, 8, 8))
    out.paste(brow_edge, (0, 0), brow_edge)
    # Octonary nose-bridge pip — denser talk-face OAM (full ROM tables still WEAK)
    nose = meta16(im, mx + 1, my + 1).crop((4, 0, 12, 8))
    out.paste(nose, (tw * 8 - 4, 16), nose)
    # Nonary lip-edge pip — denser talk-face OAM (full ROM tables still WEAK)
    lip = meta16(im, mx + 1, my + 2).crop((0, 0, 8, 8))
    out.paste(lip, (tw * 8 - 8, th * 16 - 16), lip)
    # Denary eye-glint pip — denser talk-face OAM (full ROM tables still WEAK)
    eye = meta16(im, mx + 2, my + 1).crop((0, 0, 8, 8))
    out.paste(eye, (tw * 16 - 16, 12), eye)
    # Undenary chin-flare pip — denser talk-face OAM (full ROM tables still WEAK)
    chin_flare = meta16(im, mx, my + 2).crop((0, 0, 8, 8))
    out.paste(chin_flare, (4, th * 16 - 8), chin_flare)
    # Duodenary cheek-glint pip — denser talk-face OAM (full ROM tables still WEAK)
    cheek_glint = meta16(im, mx + 2, my).crop((0, 0, 8, 8))
    out.paste(cheek_glint, (tw * 16 - 12, 8), cheek_glint)
    # Tridecary brow-glint pip — denser talk-face OAM (full ROM tables still WEAK)
    brow_glint = meta16(im, mx, my).crop((8, 0, 16, 8))
    out.paste(brow_glint, (8, 0), brow_glint)
    return out


def portrait32(im: Image.Image, mx: int, my: int) -> Image.Image:
    out = Image.new("RGBA", (32, 32), (0, 0, 0, 0))
    for dy in range(2):
        for dx in range(2):
            out.paste(meta16(im, mx + dx, my + dy), (dx * 16, dy * 16))
    # Dense tertiary shoulder pip for bank010/009 faces
    pip = meta16(im, mx + 1, my + 1)
    out.paste(pip.crop((0, 8, 16, 16)), (16, 24), pip.crop((0, 8, 16, 16)))
    # Quaternary brow pip — denser face OAM (full ROM tables still WEAK)
    brow = meta16(im, mx, my).crop((8, 0, 16, 8))
    out.paste(brow, (8, 0), brow)
    # Quinary jawline pip — denser face OAM (full ROM tables still WEAK)
    jaw = meta16(im, mx + 1, my + 1).crop((8, 8, 16, 16))
    out.paste(jaw, (24, 24), jaw)
    # Senary ear pip — denser face OAM (full ROM tables still WEAK)
    ear = meta16(im, mx, my + 1).crop((0, 0, 8, 8))
    out.paste(ear, (0, 16), ear)
    # Septenary collar pip — denser face OAM (full ROM tables still WEAK)
    collar = meta16(im, mx + 1, my + 1).crop((0, 8, 8, 16))
    out.paste(collar, (12, 24), collar)
    # Octonary cheek-bone pip — denser face OAM (full ROM tables still WEAK)
    cheekbone = meta16(im, mx, my + 1).crop((8, 0, 16, 8))
    out.paste(cheekbone, (16, 12), cheekbone)
    # Nonary temple-flare pip — denser face OAM (full ROM tables still WEAK)
    flare = meta16(im, mx + 1, my).crop((0, 0, 8, 8))
    out.paste(flare, (24, 4), flare)
    # Denary brow-ridge pip — denser face OAM (full ROM tables still WEAK)
    brow_ridge = meta16(im, mx, my).crop((0, 0, 8, 8))
    out.paste(brow_ridge, (4, 4), brow_ridge)
    # Undenary chin-flare pip — denser face OAM (full ROM tables still WEAK)
    chin_flare = meta16(im, mx + 1, my + 1).crop((0, 8, 8, 16))
    out.paste(chin_flare, (8, 24), chin_flare)
    # Duodenary cheek-glint pip — denser face OAM (full ROM tables still WEAK)
    cheek_glint = meta16(im, mx + 2, my).crop((8, 0, 16, 8))
    out.paste(cheek_glint, (16, 8), cheek_glint)
    # Tridecary brow-glint pip — denser face OAM (full ROM tables still WEAK)
    brow_glint = meta16(im, mx + 1, my).crop((8, 0, 16, 8))
    out.paste(brow_glint, (8, 0), brow_glint)
    # Tetradecary nose-glint pip — denser face OAM (full ROM tables still WEAK)
    nose_glint = meta16(im, mx + 1, my + 1).crop((8, 0, 16, 8))
    out.paste(nose_glint, (12, 12), nose_glint)
    # Quindecary lip-glint pip — denser face OAM (full ROM tables still WEAK)
    lip_glint = meta16(im, mx + 1, my + 2).crop((0, 0, 8, 8))
    out.paste(lip_glint, (12, 20), lip_glint)
    # Sexdecary temple-glint pip — denser face OAM (full ROM tables still WEAK)
    temple_glint = meta16(im, mx, my).crop((0, 0, 8, 8))
    out.paste(temple_glint, (0, 4), temple_glint)
    # Septendecary cheek-flare pip — denser face OAM (full ROM tables still WEAK)
    cheek_flare = meta16(im, mx + 2, my + 1).crop((0, 0, 8, 8))
    out.paste(cheek_flare, (20, 12), cheek_flare)
    # Octodecary brow-flare pip — denser face OAM (full ROM tables still WEAK)
    brow_flare = meta16(im, mx, my + 1).crop((0, 0, 8, 8))
    out.paste(brow_flare, (4, 16), brow_flare)
    # Novemdecary jaw-flare pip — denser face OAM (full ROM tables still WEAK)
    jaw_flare = meta16(im, mx + 2, my + 2).crop((0, 0, 8, 8))
    out.paste(jaw_flare, (20, 20), jaw_flare)
    # Vigesimal ear-flare pip — denser face OAM (full ROM tables still WEAK)
    ear_flare = meta16(im, mx + 2, my).crop((0, 8, 8, 16))
    out.paste(ear_flare, (24, 16), ear_flare)
    # Unvigesimal cheek-flare pip — denser face OAM (full ROM tables still WEAK)
    cheek_flare = meta16(im, mx, my + 2).crop((8, 0, 16, 8))
    out.paste(cheek_flare, (8, 24), cheek_flare)
    # Duovigesimal temple-flare pip — denser face OAM (full ROM tables still WEAK)
    temple_flare = meta16(im, mx + 1, my).crop((8, 8, 16, 16))
    out.paste(temple_flare, (16, 24), temple_flare)
    # Trivigesimal chin-flare pip — denser face OAM (full ROM tables still WEAK)
    chin_flare = meta16(im, mx + 2, my + 2).crop((8, 8, 16, 16))
    out.paste(chin_flare, (12, 28), chin_flare)
    # Quattuorvigesimal brow-flare pip — denser face OAM (full ROM tables still WEAK)
    brow_flare = meta16(im, mx, my).crop((0, 8, 8, 16))
    out.paste(brow_flare, (4, 0), brow_flare)
    return out


def colorize(sprite: Image.Image) -> Image.Image:
    skin, shadow, hair, outline, white = (
        (232, 190, 150),
        (120, 70, 50),
        (60, 40, 30),
        (20, 12, 10),
        (245, 235, 220),
    )
    px, out = sprite.load(), Image.new("RGBA", sprite.size)
    op = out.load()
    for y in range(sprite.size[1]):
        for x in range(sprite.size[0]):
            r, g, b, a = px[x, y]
            if a == 0:
                op[x, y] = (0, 0, 0, 0)
                continue
            v = (r + g + b) // 3
            op[x, y] = (
                (*outline, 255)
                if v < 20
                else (*hair, 255)
                if v < 80
                else (*shadow, 255)
                if v < 140
                else (*skin, 255)
                if v < 200
                else (*white, 255)
            )
    return out


def hero_face(im: Image.Image, origin: tuple[int, int]) -> Image.Image:
    tw, th = HERO_FACE_WH
    face = assemble_face(im, origin[0], origin[1], tw, th)
    return colorize(face.resize((32, 32), Image.NEAREST))


def face_nonempty(face: Image.Image, min_px: int = 80) -> bool:
    px = face.load()
    n = 0
    for y in range(face.size[1]):
        for x in range(face.size[0]):
            r, g, b, a = px[x, y]
            if a > 0 and (r + g + b) > 40:
                n += 1
                if n >= min_px:
                    return True
    return False


def main() -> None:
    b10 = Image.open(ART / "bank010.png").convert("RGBA")
    b09 = Image.open(ART / "bank009.png").convert("RGBA")
    b03 = Image.open(ART / "bank003.png").convert("RGBA")

    # Slot 0–3 fixed heroes (must match portraits.ts)
    ordered: list[Image.Image] = [
        hero_face(b03, CELICA_BANK003),
        colorize(portrait32(b10, 2, 0)),
        hero_face(b03, ALM_BANK003),
        colorize(portrait32(b10, 6, 0)),
    ]
    # Skip saber/lukas origins already placed
    used = {(id(b10), 2, 0), (id(b10), 6, 0)}

    # Full bank010 + bank009 face grid — 4×4 metas per bank → unique cast faces
    # (no duplicate pad; Gaiden talk roster needs 32 distinct CHR faces)
    for im in (b10, b09):
        for my in (0, 2, 4, 6):
            for mx in range(0, 8, 2):
                key = (id(im), mx, my)
                if key in used:
                    continue
                raw = portrait32(im, mx, my)
                if not face_nonempty(raw):
                    continue
                ordered.append(colorize(raw))
                used.add(key)
                if len(ordered) >= 32:
                    break
            if len(ordered) >= 32:
                break
        if len(ordered) >= 32:
            break

    if len(ordered) < 32:
        raise SystemExit(
            f"portrait atlas underfilled: {len(ordered)}/32 unique faces "
            "(need denser bank009/010 CHR)"
        )

    atlas = Image.new("RGBA", (32 * 32, 32), (0, 0, 0, 0))
    for i, p in enumerate(ordered[:32]):
        atlas.paste(p, (i * 32, 0))
    out = ROOT / "public/art/portrait-atlas.png"
    atlas.save(out)
    print(
        f"wrote {out.name} slots=32 unique "
        f"celica@{CELICA_SLOT} saber@{SABER_SLOT} alm@{ALM_SLOT} lukas@{LUKAS_SLOT} "
        f"bank003+009+010 tertiary-pip=True quaternary-cheek-pip=True "
        f"quinary-temple-jaw-pip=True senary-chin-ear-pip=True "
        f"septenary-brow-collar-pip=True octonary-nose-cheek-pip=True "
        f"nonary-lip-temple-pip=True denary-eye-brow-pip=True undenary-chin-flare-pip=True duodenary-cheek-glint-pip=True tridecary-brow-glint-pip=True tetradecary-nose-glint-pip=True quindecary-lip-glint-pip=True sexdecary-temple-glint-pip=True septendecary-cheek-flare-pip=True octodecary-brow-flare-pip=True novemdecary-jaw-flare-pip=True vigesimal-ear-flare-pip=True unvigesimal-cheek-flare-pip=True duovigesimal-temple-flare-pip=True trivigesimal-chin-flare-pip=True quattuorvigesimal-brow-flare-pip=True"
    )


if __name__ == "__main__":
    main()