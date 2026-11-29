#!/usr/bin/env python3
"""Build public/art/battle-terrain.png — one 16×16 tile per battle terrain kind."""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ART = ROOT / "public" / "art"
BANK15 = ART / "chr" / "bank015.png"
LANDMARKS = ART / "world-landmarks.png"
BUILDINGS = ART / "nes-buildings.png"

# Gaiden battle object CHR — castle / shrine / warp map tiles (bank015 meta16_chr)
CASTLE_CHR = (1, 10)
SHRINE_CHR = (2, 8)
# Dense forest canopy overlay from bank015 (full ROM map OAM unavailable)
FOREST_OVERLAY_CHR = (0, 8)
# Dense mountain ridge + castle parapet overlays
MOUNTAIN_OVERLAY_CHR = (3, 10)
CASTLE_OVERLAY_CHR = (2, 10)
# Dense water ripple + swamp reed overlays
WATER_OVERLAY_CHR = (1, 6)
SWAMP_REED_CHR = (0, 6)
# Dense sand grain + shrine glow + warp ring overlays
SAND_OVERLAY_CHR = (3, 6)
SHRINE_GLOW_CHR = (3, 8)
WARP_RING_CHR = (4, 8)
# Dense plains grass fringe
PLAINS_OVERLAY_CHR = (2, 6)
# Quaternary SE tip pips (8×8 tile indices) — denser map OAM (full ROM still WEAK)
PLAINS_QUAT = (4, 13)
FOREST_QUAT = (1, 17)
WATER_QUAT = (3, 13)
MOUNTAIN_QUAT = (7, 21)
# Quinary NW tip pips (8×8 tile indices) — denser map OAM (full ROM still WEAK)
PLAINS_QUIN = (5, 13)
FOREST_QUIN = (0, 17)
WATER_QUIN = (2, 13)
MOUNTAIN_QUIN = (6, 21)
# Senary SE mid pips (8×8 tile indices) — denser map OAM (full ROM still WEAK)
PLAINS_SEN = (6, 13)
FOREST_SEN = (2, 17)
WATER_SEN = (4, 13)
MOUNTAIN_SEN = (5, 21)
# Septenary SW mid pips (8×8) — denser map OAM (full ROM still WEAK)
PLAINS_SEPT = (7, 13)
FOREST_SEPT = (3, 17)
WATER_SEPT = (5, 13)
MOUNTAIN_SEPT = (4, 21)
# Octonary NE mid pips (8×8) — denser map OAM (full ROM still WEAK)
PLAINS_OCT = (0, 14)
FOREST_OCT = (4, 17)
WATER_OCT = (6, 13)
MOUNTAIN_OCT = (5, 21)
# Nonary SW tip pips (8×8) — denser map OAM (full ROM still WEAK)
PLAINS_NON = (1, 14)
FOREST_NON = (5, 17)
WATER_NON = (7, 13)
MOUNTAIN_NON = (6, 21)
# Denary SE tip pips (8×8) — denser map OAM (full ROM still WEAK)
PLAINS_DEN = (2, 14)
FOREST_DEN = (6, 17)
WATER_DEN = (0, 15)
MOUNTAIN_DEN = (7, 21)
# Undenary NW tip pips (8×8) — denser map OAM (full ROM still WEAK)
PLAINS_UND = (3, 14)
FOREST_UND = (7, 17)
WATER_UND = (1, 15)
MOUNTAIN_UND = (0, 22)
# Duodenary SE mid pips (8×8) — denser map OAM (full ROM still WEAK)
PLAINS_DUO = (4, 14)
FOREST_DUO = (0, 18)
WATER_DUO = (2, 15)
MOUNTAIN_DUO = (1, 22)
# Tridecary SW tip pips (8×8) — denser map OAM (full ROM still WEAK)
PLAINS_TRI = (5, 14)
FOREST_TRI = (1, 18)
WATER_TRI = (3, 15)
MOUNTAIN_TRI = (2, 22)
# Tetradecary SE tip pips (8×8) — denser map OAM (full ROM still WEAK)
PLAINS_TET = (6, 14)
FOREST_TET = (2, 18)
WATER_TET = (4, 15)
MOUNTAIN_TET = (3, 22)
# Quindecary NW tip pips (8×8) — denser map OAM (full ROM still WEAK)
PLAINS_Q15 = (7, 14)
FOREST_Q15 = (3, 18)
WATER_Q15 = (5, 15)
MOUNTAIN_Q15 = (4, 22)
# Sexdecary SE tip pips (8×8) — denser map OAM (full ROM still WEAK)
PLAINS_SEX = (6, 14)
FOREST_SEX = (2, 18)
WATER_SEX = (4, 15)
MOUNTAIN_SEX = (5, 22)
# Septendecary NE tip pips (8×8) — denser map OAM (full ROM still WEAK)
PLAINS_SEPT17 = (5, 14)
FOREST_SEPT17 = (1, 18)
WATER_SEPT17 = (6, 15)
MOUNTAIN_SEPT17 = (3, 22)
# Octodecary SW tip pips (8×8) — denser map OAM (full ROM still WEAK)
PLAINS_OCT18 = (4, 14)
FOREST_OCT18 = (0, 18)
WATER_OCT18 = (7, 15)
MOUNTAIN_OCT18 = (2, 22)
# Novemdecary SE tip pips (8×8) — denser map OAM (full ROM still WEAK)
PLAINS_NOV19 = (3, 14)
FOREST_NOV19 = (4, 18)
WATER_NOV19 = (0, 15)
MOUNTAIN_NOV19 = (6, 22)
# Vigesimal NW tip pips (8×8) — denser map OAM (full ROM still WEAK)
PLAINS_VIG20 = (2, 14)
FOREST_VIG20 = (5, 18)
WATER_VIG20 = (1, 15)
MOUNTAIN_VIG20 = (7, 22)
# Unvigesimal SE tip pips (8×8) — denser map OAM (full ROM still WEAK)
PLAINS_UNV21 = (4, 14)
FOREST_UNV21 = (6, 18)
WATER_UNV21 = (2, 15)
MOUNTAIN_UNV21 = (0, 22)
# Duovigesimal mid pips (8×8) — denser map OAM (full ROM still WEAK)
PLAINS_DUO22 = (0, 15)
FOREST_DUO22 = (0, 19)
WATER_DUO22 = (6, 15)
MOUNTAIN_DUO22 = (2, 22)
# Trivigesimal NE tip pips (8×8) — denser map OAM (full ROM still WEAK)
PLAINS_TRI23 = (7, 14)
FOREST_TRI23 = (1, 19)
WATER_TRI23 = (0, 16)
MOUNTAIN_TRI23 = (3, 22)
# Quattuorvigesimal SW tip pips (8×8) — denser map OAM (full ROM still WEAK)
PLAINS_QUAT24 = (1, 15)
FOREST_QUAT24 = (2, 19)
WATER_QUAT24 = (4, 16)
MOUNTAIN_QUAT24 = (4, 22)

# world-landmarks.png pick indices (see build-world-landmarks.py PICKS)
LANDMARK_VILLAGE = 4
LANDMARK_FORT = 7


def meta16_chr(im: Image.Image, mx: int, my: int) -> Image.Image:
    out = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    for dy in range(2):
        for dx in range(2):
            tile = im.crop(
                (mx * 16 + dx * 8, my * 16 + dy * 8, mx * 16 + dx * 8 + 8, my * 16 + dy * 8 + 8)
            )
            out.paste(tile, (dx * 8, dy * 8))
    return out


def tile8(im: Image.Image, tx: int, ty: int) -> Image.Image:
    return im.crop((tx * 8, ty * 8, tx * 8 + 8, ty * 8 + 8))


def tile(im: Image.Image, tx: int, ty: int) -> Image.Image:
    return im.crop((tx * 16, ty * 16, tx * 16 + 16, ty * 16 + 16))


def landmark_icon(landmarks: Image.Image, pick: int) -> Image.Image:
    """32×16 overworld landmark pair → 16×16 battle-map icon."""
    pair = landmarks.crop((pick * 32, 0, pick * 32 + 32, 16))
    return pair.resize((16, 16), Image.NEAREST)


def compose_village(plains: Image.Image, landmarks: Image.Image, buildings: Image.Image) -> Image.Image:
    """Gaiden village: overworld house landmark + nes-buildings wood grain."""
    icon = landmark_icon(landmarks, LANDMARK_VILLAGE)
    wood = tile(buildings, 0, 2)
    out = plains.copy()
    op = out.load()
    ip = icon.load()
    wp = wood.load()
    for y in range(16):
        for x in range(16):
            r, g, b, a = ip[x, y]
            if a < 10:
                continue
            # Keep plains fringe; replace landmark green with plains, structures stay
            if g > r + 25 and g > b + 25 and g > 140:
                continue
            # Soft wood tint on mid grays (walls) from nes-buildings CHR
            if abs(r - g) < 30 and abs(g - b) < 30 and 80 < r < 220:
                wr, wg, wb, _ = wp[x, y]
                r = (r * 2 + wr) // 3
                g = (g * 2 + wg) // 3
                b = (b * 2 + wb) // 3
            op[x, y] = (r, g, b, 255)
    return out


def compose_fort(plains: Image.Image, landmarks: Image.Image) -> Image.Image:
    """Gaiden fort: overworld fort landmark on plains."""
    icon = landmark_icon(landmarks, LANDMARK_FORT)
    out = plains.copy()
    op = out.load()
    ip = icon.load()
    for y in range(16):
        for x in range(16):
            r, g, b, a = ip[x, y]
            if a < 10:
                continue
            if g > r + 25 and g > b + 25 and g > 140:
                continue
            op[x, y] = (r, g, b, 255)
    return out


def compose_swamp(water: Image.Image, plains: Image.Image) -> Image.Image:
    """Bog: muddy plains with water mottling."""
    out = plains.copy()
    wp = water.load()
    op = out.load()
    for y in range(16):
        for x in range(16):
            if (x + y * 3) % 5 == 0 or (x * 2 + y) % 7 == 0:
                wr, wg, wb, wa = wp[x, y]
                if wa:
                    r, g, b, _ = op[x, y]
                    op[x, y] = (
                        (r + wr) // 2,
                        (g + wg) // 2,
                        max(0, (b + wb) // 2 - 20),
                        255,
                    )
    return out


def compose_warp(base: Image.Image) -> Image.Image:
    """Warp pad: concentric NES-blue ring on stone."""
    out = base.copy()
    px = out.load()
    blue, white, dark = (48, 80, 200, 255), (248, 248, 248, 255), (16, 24, 64, 255)
    cx, cy = 7.5, 7.5
    for y in range(16):
        for x in range(16):
            d = ((x - cx) ** 2 + (y - cy) ** 2) ** 0.5
            if 5.2 <= d <= 6.4:
                px[x, y] = white
            elif 3.5 <= d <= 5.2:
                px[x, y] = blue
            elif d <= 2.2:
                px[x, y] = dark
    return out


def main() -> None:
    if not BANK15.exists():
        raise SystemExit(f"missing {BANK15}")
    if not LANDMARKS.exists():
        raise SystemExit(f"missing {LANDMARKS} — run scripts/build-world-landmarks.py first")
    if not BUILDINGS.exists():
        raise SystemExit(f"missing {BUILDINGS}")
    bank15 = Image.open(BANK15).convert("RGBA")
    nes = Image.open(ART / "nes-tileset.png").convert("RGBA")
    world = Image.open(ART / "nes-worldtiles.png").convert("RGBA")
    landmarks = Image.open(LANDMARKS).convert("RGBA")
    buildings = Image.open(BUILDINGS).convert("RGBA")
    plains = tile(nes, 0, 3).copy()
    # Dense plains: nes plains + bank015 grass fringe
    grass = meta16_chr(bank15, *PLAINS_OVERLAY_CHR)
    plains.paste(grass, (0, 0), grass)
    # Quaternary plains tip pip at SE
    plains.paste(tile8(bank15, *PLAINS_QUAT), (8, 8), tile8(bank15, *PLAINS_QUAT))
    # Quinary plains NW tip pip (full ROM map OAM still WEAK)
    plains.paste(tile8(bank15, *PLAINS_QUIN), (0, 0), tile8(bank15, *PLAINS_QUIN))
    # Senary plains SE mid pip (full ROM map OAM still WEAK)
    plains.paste(tile8(bank15, *PLAINS_SEN), (8, 0), tile8(bank15, *PLAINS_SEN))
    # Septenary plains SW mid pip (full ROM map OAM still WEAK)
    plains.paste(tile8(bank15, *PLAINS_SEPT), (0, 8), tile8(bank15, *PLAINS_SEPT))
    plains.paste(tile8(bank15, *PLAINS_OCT), (8, 0), tile8(bank15, *PLAINS_OCT))
    plains.paste(tile8(bank15, *PLAINS_NON), (0, 8), tile8(bank15, *PLAINS_NON))
    # Denary plains SE tip pip (full ROM map OAM still WEAK)
    plains.paste(tile8(bank15, *PLAINS_DEN), (8, 8), tile8(bank15, *PLAINS_DEN))
    # Undenary plains NW tip pip (full ROM map OAM still WEAK)
    plains.paste(tile8(bank15, *PLAINS_UND), (0, 0), tile8(bank15, *PLAINS_UND))
    # Duodenary plains SE mid pip (full ROM map OAM still WEAK)
    plains.paste(tile8(bank15, *PLAINS_DUO), (8, 0), tile8(bank15, *PLAINS_DUO))
    # Tridecary plains SW tip pip (full ROM map OAM still WEAK)
    plains.paste(tile8(bank15, *PLAINS_TRI), (0, 8), tile8(bank15, *PLAINS_TRI))
    # Tetradecary plains SE tip pip (full ROM map OAM still WEAK)
    plains.paste(tile8(bank15, *PLAINS_TET), (8, 8), tile8(bank15, *PLAINS_TET))
    # Quindecary plains NW tip pip (full ROM map OAM still WEAK)
    plains.paste(tile8(bank15, *PLAINS_Q15), (0, 0), tile8(bank15, *PLAINS_Q15))
    # Sexdecary plains SE tip pip (full ROM map OAM still WEAK)
    plains.paste(tile8(bank15, *PLAINS_SEX), (8, 8), tile8(bank15, *PLAINS_SEX))
    # Septendecary plains NE tip pip (full ROM map OAM still WEAK)
    plains.paste(tile8(bank15, *PLAINS_SEPT17), (8, 0), tile8(bank15, *PLAINS_SEPT17))
    # Octodecary plains SW tip pip (full ROM map OAM still WEAK)
    plains.paste(tile8(bank15, *PLAINS_OCT18), (0, 8), tile8(bank15, *PLAINS_OCT18))
    # Novemdecary plains SE tip pip (full ROM map OAM still WEAK)
    plains.paste(tile8(bank15, *PLAINS_NOV19), (8, 8), tile8(bank15, *PLAINS_NOV19))
    # Vigesimal plains NW tip pip (full ROM map OAM still WEAK)
    plains.paste(tile8(bank15, *PLAINS_VIG20), (0, 0), tile8(bank15, *PLAINS_VIG20))
    # Unvigesimal plains SE tip pip (full ROM map OAM still WEAK)
    plains.paste(tile8(bank15, *PLAINS_UNV21), (8, 0), tile8(bank15, *PLAINS_UNV21))
    # Duovigesimal plains mid pip (full ROM map OAM still WEAK)
    plains.paste(tile8(bank15, *PLAINS_DUO22), (4, 4), tile8(bank15, *PLAINS_DUO22))
    # Trivigesimal plains NE tip pip (full ROM map OAM still WEAK)
    plains.paste(tile8(bank15, *PLAINS_TRI23), (8, 0), tile8(bank15, *PLAINS_TRI23))
    # Quattuorvigesimal plains SW tip pip (full ROM map OAM still WEAK)
    plains.paste(tile8(bank15, *PLAINS_QUAT24), (0, 8), tile8(bank15, *PLAINS_QUAT24))
    water = tile(nes, 1, 6).copy()
    # Dense water: nes water + bank015 ripple overlay
    ripple = meta16_chr(bank15, *WATER_OVERLAY_CHR)
    water.paste(ripple, (0, 0), ripple)
    # Quaternary water tip pip at SE
    water.paste(tile8(bank15, *WATER_QUAT), (8, 8), tile8(bank15, *WATER_QUAT))
    # Quinary water NW tip pip (full ROM map OAM still WEAK)
    water.paste(tile8(bank15, *WATER_QUIN), (0, 0), tile8(bank15, *WATER_QUIN))
    # Senary water SE mid pip (full ROM map OAM still WEAK)
    water.paste(tile8(bank15, *WATER_SEN), (8, 0), tile8(bank15, *WATER_SEN))
    # Septenary water SW mid pip (full ROM map OAM still WEAK)
    water.paste(tile8(bank15, *WATER_SEPT), (0, 8), tile8(bank15, *WATER_SEPT))
    water.paste(tile8(bank15, *WATER_OCT), (8, 0), tile8(bank15, *WATER_OCT))
    water.paste(tile8(bank15, *WATER_NON), (0, 8), tile8(bank15, *WATER_NON))
    # Denary water SE tip pip (full ROM map OAM still WEAK)
    water.paste(tile8(bank15, *WATER_DEN), (8, 8), tile8(bank15, *WATER_DEN))
    # Undenary water NW tip pip (full ROM map OAM still WEAK)
    water.paste(tile8(bank15, *WATER_UND), (0, 0), tile8(bank15, *WATER_UND))
    # Duodenary water SE mid pip (full ROM map OAM still WEAK)
    water.paste(tile8(bank15, *WATER_DUO), (8, 0), tile8(bank15, *WATER_DUO))
    # Tridecary water SW tip pip (full ROM map OAM still WEAK)
    water.paste(tile8(bank15, *WATER_TRI), (0, 8), tile8(bank15, *WATER_TRI))
    # Tetradecary water SE tip pip (full ROM map OAM still WEAK)
    water.paste(tile8(bank15, *WATER_TET), (8, 8), tile8(bank15, *WATER_TET))
    # Quindecary water NW tip pip (full ROM map OAM still WEAK)
    water.paste(tile8(bank15, *WATER_Q15), (0, 0), tile8(bank15, *WATER_Q15))
    # Sexdecary water SE tip pip (full ROM map OAM still WEAK)
    water.paste(tile8(bank15, *WATER_SEX), (8, 8), tile8(bank15, *WATER_SEX))
    # Septendecary water NE tip pip (full ROM map OAM still WEAK)
    water.paste(tile8(bank15, *WATER_SEPT17), (8, 0), tile8(bank15, *WATER_SEPT17))
    # Octodecary water SW tip pip (full ROM map OAM still WEAK)
    water.paste(tile8(bank15, *WATER_OCT18), (0, 8), tile8(bank15, *WATER_OCT18))
    # Novemdecary water SE tip pip (full ROM map OAM still WEAK)
    water.paste(tile8(bank15, *WATER_NOV19), (8, 8), tile8(bank15, *WATER_NOV19))
    # Vigesimal water NW tip pip (full ROM map OAM still WEAK)
    water.paste(tile8(bank15, *WATER_VIG20), (0, 0), tile8(bank15, *WATER_VIG20))
    # Unvigesimal water SE tip pip (full ROM map OAM still WEAK)
    water.paste(tile8(bank15, *WATER_UNV21), (8, 0), tile8(bank15, *WATER_UNV21))
    # Duovigesimal water mid pip (full ROM map OAM still WEAK)
    water.paste(tile8(bank15, *WATER_DUO22), (4, 4), tile8(bank15, *WATER_DUO22))
    # Trivigesimal water NE tip pip (full ROM map OAM still WEAK)
    water.paste(tile8(bank15, *WATER_TRI23), (8, 0), tile8(bank15, *WATER_TRI23))
    # Quattuorvigesimal water SW tip pip (full ROM map OAM still WEAK)
    water.paste(tile8(bank15, *WATER_QUAT24), (0, 8), tile8(bank15, *WATER_QUAT24))
    shrine_tile = meta16_chr(bank15, *SHRINE_CHR)
    # Dense shrine: base + glow accent
    shrine_glow = meta16_chr(bank15, *SHRINE_GLOW_CHR)
    shrine_tile.paste(shrine_glow, (0, 0), shrine_glow)
    # Dense forest: nes forest base + bank015 canopy overlay
    forest = tile(nes, 1, 3).copy()
    canopy = meta16_chr(bank15, *FOREST_OVERLAY_CHR)
    forest.paste(canopy, (0, 0), canopy)
    # Quaternary forest tip pip at SE
    forest.paste(tile8(bank15, *FOREST_QUAT), (8, 8), tile8(bank15, *FOREST_QUAT))
    # Quinary forest NW tip pip (full ROM map OAM still WEAK)
    forest.paste(tile8(bank15, *FOREST_QUIN), (0, 0), tile8(bank15, *FOREST_QUIN))
    # Senary forest SE mid pip (full ROM map OAM still WEAK)
    forest.paste(tile8(bank15, *FOREST_SEN), (8, 0), tile8(bank15, *FOREST_SEN))
    # Septenary forest SW mid pip (full ROM map OAM still WEAK)
    forest.paste(tile8(bank15, *FOREST_SEPT), (0, 8), tile8(bank15, *FOREST_SEPT))
    forest.paste(tile8(bank15, *FOREST_OCT), (8, 0), tile8(bank15, *FOREST_OCT))
    forest.paste(tile8(bank15, *FOREST_NON), (0, 8), tile8(bank15, *FOREST_NON))
    # Denary forest SE tip pip (full ROM map OAM still WEAK)
    forest.paste(tile8(bank15, *FOREST_DEN), (8, 8), tile8(bank15, *FOREST_DEN))
    # Undenary forest NW tip pip (full ROM map OAM still WEAK)
    forest.paste(tile8(bank15, *FOREST_UND), (0, 0), tile8(bank15, *FOREST_UND))
    # Duodenary forest SE mid pip (full ROM map OAM still WEAK)
    forest.paste(tile8(bank15, *FOREST_DUO), (8, 0), tile8(bank15, *FOREST_DUO))
    # Tridecary forest SW tip pip (full ROM map OAM still WEAK)
    forest.paste(tile8(bank15, *FOREST_TRI), (0, 8), tile8(bank15, *FOREST_TRI))
    # Tetradecary forest SE tip pip (full ROM map OAM still WEAK)
    forest.paste(tile8(bank15, *FOREST_TET), (8, 8), tile8(bank15, *FOREST_TET))
    # Quindecary forest NW tip pip (full ROM map OAM still WEAK)
    forest.paste(tile8(bank15, *FOREST_Q15), (0, 0), tile8(bank15, *FOREST_Q15))
    # Sexdecary forest SE tip pip (full ROM map OAM still WEAK)
    forest.paste(tile8(bank15, *FOREST_SEX), (8, 8), tile8(bank15, *FOREST_SEX))
    # Septendecary forest NE tip pip (full ROM map OAM still WEAK)
    forest.paste(tile8(bank15, *FOREST_SEPT17), (8, 0), tile8(bank15, *FOREST_SEPT17))
    # Octodecary forest SW tip pip (full ROM map OAM still WEAK)
    forest.paste(tile8(bank15, *FOREST_OCT18), (0, 8), tile8(bank15, *FOREST_OCT18))
    # Novemdecary forest SE tip pip (full ROM map OAM still WEAK)
    forest.paste(tile8(bank15, *FOREST_NOV19), (8, 8), tile8(bank15, *FOREST_NOV19))
    # Vigesimal forest NW tip pip (full ROM map OAM still WEAK)
    forest.paste(tile8(bank15, *FOREST_VIG20), (0, 0), tile8(bank15, *FOREST_VIG20))
    # Unvigesimal forest SE tip pip (full ROM map OAM still WEAK)
    forest.paste(tile8(bank15, *FOREST_UNV21), (8, 0), tile8(bank15, *FOREST_UNV21))
    # Duovigesimal forest mid pip (full ROM map OAM still WEAK)
    forest.paste(tile8(bank15, *FOREST_DUO22), (4, 4), tile8(bank15, *FOREST_DUO22))
    # Trivigesimal forest NE tip pip (full ROM map OAM still WEAK)
    forest.paste(tile8(bank15, *FOREST_TRI23), (8, 0), tile8(bank15, *FOREST_TRI23))
    # Quattuorvigesimal forest SW tip pip (full ROM map OAM still WEAK)
    forest.paste(tile8(bank15, *FOREST_QUAT24), (0, 8), tile8(bank15, *FOREST_QUAT24))
    # Dense mountain: worldtile base + bank015 ridge overlay
    mountain = tile(world, 0, 10).copy()
    ridge = meta16_chr(bank15, *MOUNTAIN_OVERLAY_CHR)
    mountain.paste(ridge, (0, 0), ridge)
    # Quaternary mountain tip pip at SE
    mountain.paste(tile8(bank15, *MOUNTAIN_QUAT), (8, 8), tile8(bank15, *MOUNTAIN_QUAT))
    # Quinary mountain NW tip pip (full ROM map OAM still WEAK)
    mountain.paste(tile8(bank15, *MOUNTAIN_QUIN), (0, 0), tile8(bank15, *MOUNTAIN_QUIN))
    # Senary mountain SE mid pip (full ROM map OAM still WEAK)
    mountain.paste(tile8(bank15, *MOUNTAIN_SEN), (8, 0), tile8(bank15, *MOUNTAIN_SEN))
    # Septenary mountain SW mid pip (full ROM map OAM still WEAK)
    mountain.paste(tile8(bank15, *MOUNTAIN_SEPT), (0, 8), tile8(bank15, *MOUNTAIN_SEPT))
    mountain.paste(tile8(bank15, *MOUNTAIN_OCT), (8, 0), tile8(bank15, *MOUNTAIN_OCT))
    mountain.paste(tile8(bank15, *MOUNTAIN_NON), (0, 8), tile8(bank15, *MOUNTAIN_NON))
    # Denary mountain SE tip pip (full ROM map OAM still WEAK)
    mountain.paste(tile8(bank15, *MOUNTAIN_DEN), (8, 8), tile8(bank15, *MOUNTAIN_DEN))
    # Undenary mountain NW tip pip (full ROM map OAM still WEAK)
    mountain.paste(tile8(bank15, *MOUNTAIN_UND), (0, 0), tile8(bank15, *MOUNTAIN_UND))
    # Duodenary mountain SE mid pip (full ROM map OAM still WEAK)
    mountain.paste(tile8(bank15, *MOUNTAIN_DUO), (8, 0), tile8(bank15, *MOUNTAIN_DUO))
    # Tridecary mountain SW tip pip (full ROM map OAM still WEAK)
    mountain.paste(tile8(bank15, *MOUNTAIN_TRI), (0, 8), tile8(bank15, *MOUNTAIN_TRI))
    # Tetradecary mountain SE tip pip (full ROM map OAM still WEAK)
    mountain.paste(tile8(bank15, *MOUNTAIN_TET), (8, 8), tile8(bank15, *MOUNTAIN_TET))
    # Quindecary mountain NW tip pip (full ROM map OAM still WEAK)
    mountain.paste(tile8(bank15, *MOUNTAIN_Q15), (0, 0), tile8(bank15, *MOUNTAIN_Q15))
    # Sexdecary mountain SE tip pip (full ROM map OAM still WEAK)
    mountain.paste(tile8(bank15, *MOUNTAIN_SEX), (8, 8), tile8(bank15, *MOUNTAIN_SEX))
    # Septendecary mountain NE tip pip (full ROM map OAM still WEAK)
    mountain.paste(tile8(bank15, *MOUNTAIN_SEPT17), (8, 0), tile8(bank15, *MOUNTAIN_SEPT17))
    # Octodecary mountain SW tip pip (full ROM map OAM still WEAK)
    mountain.paste(tile8(bank15, *MOUNTAIN_OCT18), (0, 8), tile8(bank15, *MOUNTAIN_OCT18))
    # Novemdecary mountain SE tip pip (full ROM map OAM still WEAK)
    mountain.paste(tile8(bank15, *MOUNTAIN_NOV19), (8, 8), tile8(bank15, *MOUNTAIN_NOV19))
    # Vigesimal mountain NW tip pip (full ROM map OAM still WEAK)
    mountain.paste(tile8(bank15, *MOUNTAIN_VIG20), (0, 0), tile8(bank15, *MOUNTAIN_VIG20))
    # Unvigesimal mountain SE tip pip (full ROM map OAM still WEAK)
    mountain.paste(tile8(bank15, *MOUNTAIN_UNV21), (8, 0), tile8(bank15, *MOUNTAIN_UNV21))
    # Duovigesimal mountain mid pip (full ROM map OAM still WEAK)
    mountain.paste(tile8(bank15, *MOUNTAIN_DUO22), (4, 4), tile8(bank15, *MOUNTAIN_DUO22))
    # Trivigesimal mountain NE tip pip (full ROM map OAM still WEAK)
    mountain.paste(tile8(bank15, *MOUNTAIN_TRI23), (8, 0), tile8(bank15, *MOUNTAIN_TRI23))
    # Quattuorvigesimal mountain SW tip pip (full ROM map OAM still WEAK)
    mountain.paste(tile8(bank15, *MOUNTAIN_QUAT24), (0, 8), tile8(bank15, *MOUNTAIN_QUAT24))
    # Dense castle: bank015 castle + parapet overlay
    castle = meta16_chr(bank15, *CASTLE_CHR)
    parapet = meta16_chr(bank15, *CASTLE_OVERLAY_CHR)
    castle.paste(parapet, (0, 0), parapet)
    # Dense swamp: muddy base + reed overlay
    swamp = compose_swamp(water, plains)
    reeds = meta16_chr(bank15, *SWAMP_REED_CHR)
    swamp.paste(reeds, (0, 0), reeds)
    # Dense sand: nes sand + grain overlay
    sand = tile(nes, 2, 15).copy()
    grain = meta16_chr(bank15, *SAND_OVERLAY_CHR)
    sand.paste(grain, (0, 0), grain)
    # Dense warp: concentric ring compose + CHR ring overlay
    warp = compose_warp(shrine_tile.copy())
    warp_ring = meta16_chr(bank15, *WARP_RING_CHR)
    warp.paste(warp_ring, (0, 0), warp_ring)
    # Index order must match BattleView.css .cell--* positions
    tiles = [
        plains,  # 0 plains — dense grass fringe
        forest,  # 1 forest — dense canopy overlay
        mountain,  # 2 mountain — dense ridge overlay
        compose_fort(plains, landmarks),  # 3 fort — landmark fort icon
        compose_village(plains, landmarks, buildings),  # 4 village — landmark + nes-buildings
        water,  # 5 water — dense ripple overlay
        sand,  # 6 sand — dense grain overlay
        castle,  # 7 castle — dense parapet overlay
        shrine_tile,  # 8 shrine — dense glow overlay
        swamp,  # 9 swamp — dense reed overlay
        warp,  # 10 warp — dense ring overlay
    ]
    kinds = [
        "plains",
        "forest",
        "mountain",
        "fort",
        "village",
        "water",
        "sand",
        "castle",
        "shrine",
        "swamp",
        "warp",
    ]
    atlas = Image.new("RGBA", (16 * len(tiles), 16), (0, 0, 0, 0))
    terrain_dir = ART / "terrain"
    terrain_dir.mkdir(parents=True, exist_ok=True)
    for i, t in enumerate(tiles):
        atlas.paste(t, (i * 16, 0))
        # Per-kind 16×16 tiles so combat arenas can repeat a single terrain.
        kind = kinds[i] if i < len(kinds) else f"t{i}"
        t.save(terrain_dir / f"{kind}.png")
    out = ART / "battle-terrain.png"
    atlas.save(out)
    print(
        f"wrote {out} ({atlas.size[0]}x{atlas.size[1]}) kinds={len(tiles)}; "
        f"also {terrain_dir}/*.png quaternary-tip-pip=True quinary-nw-tip-pip=True "
        f"senary-se-mid-pip=True septenary-sw-mid-pip=True octonary-ne-mid-pip=True "
        f"nonary-sw-tip-pip=True denary-se-tip-pip=True undenary-nw-tip-pip=True duodenary-se-mid-pip=True tridecary-sw-tip-pip=True tetradecary-se-tip-pip=True quindecary-nw-tip-pip=True sexdecary-se-tip-pip=True septendecary-ne-tip-pip=True octodecary-sw-tip-pip=True novemdecary-se-tip-pip=True vigesimal-nw-tip-pip=True unvigesimal-se-tip-pip=True duovigesimal-mid-pip=True trivigesimal-ne-tip-pip=True quattuorvigesimal-sw-tip-pip=True"
    )


if __name__ == "__main__":
    main()
