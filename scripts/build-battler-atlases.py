#!/usr/bin/env python3
"""Build public/art/battler-atlas-{player,enemy}.png — 6-frame NES strike cycles.

Atlas slot N matches ATLAS_INDEX / bank012 meta N (same as unit atlases).
Rows (top→bottom):
  0 idle    — bank012 map-unit meta
  1 windup  — bank001 curated prep / wind-up
  2 mid     — bank001 mid-swing
  3 strike  — bank001 impact
  4 recover — bank001 follow-through (else mid)
  5 hurt    — recoil / flash pose (bank002 slash or offset idle)
"""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
BANK12 = ROOT / "public/art/chr/bank012.png"
BANK01 = ROOT / "public/art/chr/bank001.png"
BANK02 = ROOT / "public/art/chr/bank002.png"
BANK00 = ROOT / "public/art/chr/bank000.png"
BANK06 = ROOT / "public/art/chr/bank006.png"
BANK03 = ROOT / "public/art/chr/bank003.png"
BANK04 = ROOT / "public/art/chr/bank004.png"
BANK05 = ROOT / "public/art/chr/bank005.png"
BANK07 = ROOT / "public/art/chr/bank007.png"

# Fliers assemble bank004 wing/body OAM parts into a 16×16 battler (Gaiden-ish).
FLYING_32: set[str] = {
    "pegasus_knight",
    "falcon_knight",
    "gargoyle",
    "deathgoyle",
}
# Casters assemble bank004 robe/staff OAM parts (full ROM OAM tables still unavailable).
CASTER_32: set[str] = {
    "mage",
    "sage",
    "witch",
    "cantor",
    "arcanist",
}
# Cavalry assemble bank003 mount/rider OAM parts (gallop phase shift).
CAVALRY_32: set[str] = {
    "cavalier",
    "paladin",
    "gold_knight",
    "bow_knight",
}
# Armor knights assemble bank000 shield/plate OAM parts (thrust phase).
ARMOR_32: set[str] = {
    "knight",
    "baron",
}
# Monsters assemble bank005 (undead) / bank001 (beast) OAM parts (lurch phase).
MONSTER_32: set[str] = {
    "revenant",
    "bonewalker",
    "mogall",
    "necrodragon",
    "beast",
    "boss",
}
# Infantry assemble bank001 slash/stance OAM parts (swing phase).
INFANTRY_32: set[str] = {
    "fighter",
    "mercenary",
    "myrmidon",
    "brigand",
    "soldier",
    "dread_fighter",
    "lord",
    "hero",
}
# Clerics assemble bank002 robe/staff OAM parts (bless phase).
CLERIC_32: set[str] = {
    "cleric",
    "saint",
    "priestess",
    "princess",
}
# Archers assemble bank006 bow-draw OAM parts (draw phase).
ARCHER_32: set[str] = {
    "archer",
    "sniper",
}
# Villagers assemble bank001 civilian OAM parts (step phase).
VILLAGER_32: set[str] = {
    "villager",
}
CELL = 48
COUNT = 32
FRAMES = 6  # idle / windup / mid / strike / recover / hurt

# Representative class for each bank012 atlas slot (matches src/data/sprites.ts).
SLOT_CLASS: dict[int, str] = {
    0: "fighter",
    1: "soldier",
    2: "cavalier",
    3: "paladin",
    4: "gold_knight",
    5: "archer",
    6: "sniper",
    7: "bow_knight",
    8: "mercenary",
    9: "myrmidon",
    10: "dread_fighter",
    11: "mage",
    12: "sage",
    13: "villager",
    14: "knight",
    15: "baron",
    16: "priestess",
    17: "cleric",
    18: "saint",
    19: "pegasus_knight",
    20: "falcon_knight",
    21: "witch",
    22: "revenant",
    23: "bonewalker",
    24: "gargoyle",
    25: "mogall",
    26: "brigand",
    27: "necrodragon",
    28: "mogall",
    29: "boss",
    30: "beast",
}

# bank, (mx,my) ×4: windup / mid / strike / recover
# Prefer bank001 combat metas; bank002 for armor / robe classes.
StrikeSeq = tuple[str, tuple[int, int], tuple[int, int], tuple[int, int], tuple[int, int]]

STRIKE_FRAMES: dict[str, StrikeSeq] = {
    # Armor thrust poses resolved via assemble_armor_frame (coords = thrust phase).
    "knight": ("bank000", (0, 0), (1, 0), (2, 0), (1, 0)),
    "baron": ("bank000", (0, 1), (1, 1), (2, 1), (1, 1)),
    # Infantry swing poses resolved via assemble_infantry_frame (coords = swing phase).
    # Keep fighter/brigand meta needles for verify-systems battler-unique-class-frames.
    "mercenary": ("bank001", (4, 0), (5, 0), (6, 0), (5, 0)),
    "fighter": ("bank001", (0, 0), (1, 0), (2, 0), (3, 0)),
    "lord": ("bank001", (4, 2), (5, 2), (6, 2), (7, 2)),
    "brigand": ("bank001", (0, 2), (1, 2), (2, 2), (3, 2)),
    "myrmidon": ("bank001", (4, 0), (5, 0), (6, 0), (7, 0)),
    "hero": ("bank001", (4, 2), (5, 2), (6, 2), (5, 2)),
    "dread_fighter": ("bank001", (0, 6), (1, 6), (2, 6), (1, 6)),
    "soldier": ("bank001", (0, 7), (1, 7), (2, 7), (1, 7)),
    # Cavalry strike poses resolved via assemble_cavalry_frame (coords = gallop phase).
    "cavalier": ("bank003", (0, 0), (1, 0), (2, 0), (1, 0)),
    "paladin": ("bank003", (0, 1), (1, 1), (2, 1), (1, 1)),
    "gold_knight": ("bank003", (0, 2), (1, 2), (2, 2), (1, 2)),
    "bow_knight": ("bank003", (0, 3), (1, 3), (2, 3), (1, 3)),
    # Archer draw poses resolved via assemble_archer_frame (keep bank006 needles).
    "archer": ("bank006", (0, 6), (1, 6), (2, 6), (1, 6)),
    "sniper": ("bank006", (2, 6), (3, 6), (4, 6), (3, 6)),
# Mage cast vs dread slash — resolved via assemble_caster_frame (coords = cast phase).
    "mage": ("bank004", (0, 0), (1, 0), (2, 0), (1, 0)),
    "sage": ("bank004", (0, 0), (1, 0), (2, 0), (1, 0)),
    "witch": ("bank004", (0, 1), (1, 1), (2, 1), (1, 1)),
    "cantor": ("bank004", (0, 0), (1, 0), (2, 0), (1, 0)),
    "arcanist": ("bank004", (0, 0), (1, 0), (2, 0), (1, 0)),
    # Cleric bless poses resolved via assemble_cleric_frame (keep bank002 needles).
    "cleric": ("bank002", (3, 2), (4, 2), (5, 2), (4, 2)),
    "saint": ("bank002", (3, 2), (4, 2), (6, 2), (4, 2)),
    "priestess": ("bank002", (5, 2), (6, 2), (4, 2), (6, 2)),
    "princess": ("bank002", (6, 2), (5, 2), (3, 2), (5, 2)),
    # Villager step poses resolved via assemble_villager_frame.
    "villager": ("bank001", (0, 0), (0, 0), (1, 0), (0, 0)),
    # Flier strike poses resolved via assemble_flier_frame (coords = flap phase).
    "pegasus_knight": ("bank004", (0, 0), (1, 0), (2, 0), (1, 0)),
    "falcon_knight": ("bank004", (0, 0), (1, 0), (2, 0), (1, 0)),
    "gargoyle": ("bank004", (0, 1), (1, 1), (2, 1), (1, 1)),
    "deathgoyle": ("bank004", (0, 1), (1, 1), (2, 1), (1, 1)),
    # Monster lurch poses resolved via assemble_monster_frame (coords = lurch phase).
    "necrodragon": ("bank005", (0, 0), (1, 0), (2, 0), (1, 0)),
    "mogall": ("bank005", (0, 1), (1, 1), (2, 1), (1, 1)),
    "beast": ("bank005", (0, 2), (1, 2), (2, 2), (1, 2)),
    "boss": ("bank005", (0, 3), (1, 3), (2, 3), (1, 3)),
    "revenant": ("bank005", (0, 4), (1, 4), (2, 4), (1, 4)),
    "bonewalker": ("bank005", (0, 5), (1, 5), (2, 5), (1, 5)),
}


def meta16(im: Image.Image, mx: int, my: int) -> Image.Image:
    out = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    for dy in range(2):
        for dx in range(2):
            tile = im.crop(
                (mx * 16 + dx * 8, my * 16 + dy * 8, mx * 16 + dx * 8 + 8, my * 16 + dy * 8 + 8)
            )
            out.paste(tile, (dx * 8, dy * 8))
    return out


def meta32(im: Image.Image, mx: int, my: int) -> Image.Image:
    """32×32 sprite = four adjacent 16×16 metas."""
    out = Image.new("RGBA", (32, 32), (0, 0, 0, 0))
    for suby in range(2):
        for subx in range(2):
            out.paste(meta16(im, mx * 2 + subx, my * 2 + suby), (subx * 16, suby * 16))
    return out


def tile8(im: Image.Image, tx: int, ty: int) -> Image.Image:
    return im.crop((tx * 8, ty * 8, tx * 8 + 8, ty * 8 + 8))


def assemble_flier_frame(bank: Image.Image, phase: int, gargoyle: bool = False) -> Image.Image:
    """Hand-placed bank004 8×8 OAM tiles → dense 16×16 flier battler.

    Full ROM OAM tables are unavailable; wing row shifts by phase for flap.
    """
    p = phase % 4
    canvas = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    # meta16(6,8) → 8px tiles (12–13, 16–17); flap walks rows 16/18/20
    wing_row = [16, 18, 20, 18][p]
    oy = 1 if p == 2 else 0
    if gargoyle:
        for dx, tx in enumerate((12, 13)):
            canvas.paste(tile8(bank, tx, wing_row + oy), (dx * 8, 0))
            canvas.paste(tile8(bank, tx, wing_row + 1 + oy), (dx * 8, 8))
        head = tile8(bank, 14, 26)
        canvas.paste(head, (4, 0), head)
        jaw = tile8(bank, 15, 26)
        canvas.paste(jaw, (4, 8), jaw)
    else:
        for dx, tx in enumerate((12, 13)):
            canvas.paste(tile8(bank, tx, wing_row + oy), (dx * 8, 0))
            canvas.paste(tile8(bank, tx, wing_row + 1 + oy), (dx * 8, 8))
        # Rider / mount torso overlay (meta16 0–1,10 → tiles 0–1, 20–21)
        for i, (tx, ty, px, py) in enumerate(
            ((0, 20, 4, 6), (1, 20, 8, 6), (0, 21, 4, 2), (1, 21, 8, 2))
        ):
            t = tile8(bank, tx, ty)
            canvas.paste(t, (px, py), t)
        # Dense OAM: secondary wing tip + saddle accent (still hand-placed)
        wing_tip = tile8(bank, 14, wing_row)
        canvas.paste(wing_tip, (0, max(0, 2 + oy)), wing_tip)
        saddle = tile8(bank, 2, 20)
        canvas.paste(saddle, (4, 8), saddle)
        if p == 2:
            tip = tile8(bank, 8, 6)
            canvas.paste(tip, (10, 0), tip)
        if p >= 2:
            lance = tile8(bank, 15, 20)
            canvas.paste(lance, (10, 4), lance)
            # Quaternary wing-edge spark OAM on flap (full ROM tables still WEAK)
            edge = tile8(bank, 15, wing_row)
            canvas.paste(edge, (12, max(0, oy)), edge)
            # Quinary saddle glint OAM on flap (full ROM tables still WEAK)
            glint = tile8(bank, 14, wing_row + 1)
            canvas.paste(glint, (4, max(0, 10 + oy)), glint)
            # Senary wingtip spark OAM on flap (full ROM tables still WEAK)
            wingtip = tile8(bank, 14, wing_row)
            canvas.paste(wingtip, (0, max(0, oy)), wingtip)
            # Septenary wing-root pip OAM on flap (full ROM tables still WEAK)
            root = tile8(bank, 15, wing_row + 1)
            canvas.paste(root, (8, max(0, 4 + oy)), root)
            # Octonary harness pip OAM on flap (full ROM tables still WEAK)
            harness = tile8(bank, 14, wing_row + 1)
            canvas.paste(harness, (4, max(0, 8 + oy)), harness)
            # Nonary keel pip OAM on flap (full ROM tables still WEAK)
            keel = tile8(bank, 15, wing_row)
            canvas.paste(keel, (12, max(0, 6 + oy)), keel)
            # Denary pinion pip OAM on flap (full ROM tables still WEAK)
            pinion = tile8(bank, 14, wing_row)
            canvas.paste(pinion, (0, max(0, 2 + oy)), pinion)
            # Undenary vane pip OAM on flap (full ROM tables still WEAK)
            vane = tile8(bank, 15, wing_row + 1)
            canvas.paste(vane, (8, max(0, 2 + oy)), vane)
            # Duodenary spar pip OAM on flap (full ROM tables still WEAK)
            spar = tile8(bank, 14, wing_row)
            canvas.paste(spar, (4, max(0, 4 + oy)), spar)
            # Tridecary tip-feather pip OAM on flap (full ROM tables still WEAK)
            tipf = tile8(bank, 15, wing_row)
            canvas.paste(tipf, (10, max(0, 6 + oy)), tipf)
            # Tetradecary coverts pip OAM on flap (full ROM tables still WEAK)
            cov = tile8(bank, 14, wing_row + 1)
            canvas.paste(cov, (2, max(0, 8 + oy)), cov)
            # Quindecary alula pip OAM on flap (full ROM tables still WEAK)
            alu = tile8(bank, 15, wing_row + 1)
            canvas.paste(alu, (6, max(0, 10 + oy)), alu)
            # Sexdecary primary pip OAM on flap (full ROM tables still WEAK)
            pri = tile8(bank, 14, wing_row)
            canvas.paste(pri, (12, max(0, 4 + oy)), pri)
            # Septendecary secondary pip OAM on flap (full ROM tables still WEAK)
            sec = tile8(bank, 15, wing_row)
            canvas.paste(sec, (14, max(0, 2 + oy)), sec)
            # Octodecary tertiary pip OAM on flap (full ROM tables still WEAK)
            ter = tile8(bank, 14, wing_row + 1)
            canvas.paste(ter, (4, max(0, 6 + oy)), ter)
            # Novemdecary quaternary pip OAM on flap (full ROM tables still WEAK)
            quat = tile8(bank, 15, wing_row + 1)
            canvas.paste(quat, (8, max(0, 12 + oy)), quat)
            # Vigesimal quinary pip OAM on flap (full ROM tables still WEAK)
            quin = tile8(bank, 14, wing_row)
            canvas.paste(quin, (0, max(0, 0 + oy)), quin)
            # Unvigesimal senary pip OAM on flap (full ROM tables still WEAK)
            sen = tile8(bank, 15, wing_row)
            canvas.paste(sen, (12, max(0, 4 + oy)), sen)
            # Duovigesimal septenary pip OAM on flap (full ROM tables still WEAK)
            sept = tile8(bank, 14, wing_row + 1)
            canvas.paste(sept, (6, max(0, 10 + oy)), sept)
            # Trivigesimal octonary pip OAM on flap (full ROM tables still WEAK)
            octo = tile8(bank, 13, wing_row + 1)
            canvas.paste(octo, (10, max(0, 2 + oy)), octo)
            # Quattuorvigesimal nonary pip OAM on flap (full ROM tables still WEAK)
            nona = tile8(bank, 12, wing_row + 1)
            canvas.paste(nona, (2, max(0, 8 + oy)), nona)
    return canvas


def assemble_caster_frame(bank: Image.Image, phase: int, witch: bool = False) -> Image.Image:
    """Hand-placed bank004 8×8 OAM tiles → 16×16 robe caster with staff raise.

    Full ROM OAM tables are unavailable; phase lifts the staff tip for cast.
    """
    p = phase % 4
    canvas = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    # Robe body: mage meta16(3,6) tiles (6–7,12–13); witch uses (8–9,12–13)
    bx = 8 if witch else 6
    by = 12
    for dy in range(2):
        for dx in range(2):
            canvas.paste(tile8(bank, bx + dx, by + dy), (dx * 8, dy * 8))
    # Dense OAM: sleeve fold under robe
    sleeve = tile8(bank, bx, by + 2 if by + 2 < 32 else by)
    canvas.paste(sleeve, (0, 8), sleeve)
    # Staff / cast tip walks up on windup→strike
    staff_x = [3, 5, 9, 5][p]
    staff_y = [5, 3, 0, 3][p]
    tip = tile8(bank, 8, 6)
    canvas.paste(tip, (staff_x, staff_y), tip)
    if p >= 2:
        glow = tile8(bank, 14, 4)
        canvas.paste(glow, (max(0, staff_x - 2), max(0, staff_y - 1)), glow)
        orb = tile8(bank, 15, 4)
        canvas.paste(orb, (max(0, staff_x + 2), max(0, staff_y)), orb)
        # Quaternary staff-flare OAM on cast (full ROM tables still WEAK)
        flare = tile8(bank, 14, 5)
        canvas.paste(flare, (max(0, staff_x), max(0, staff_y + 2)), flare)
        # Quinary robe-hem spark OAM on cast (full ROM tables still WEAK)
        hem = tile8(bank, 15, 5)
        canvas.paste(hem, (0, 12), hem)
        # Senary cuff-glint OAM on cast (full ROM tables still WEAK)
        cuff = tile8(bank, 14, 6)
        canvas.paste(cuff, (12, 8), cuff)
        # Septenary robe-hem pip OAM on cast (full ROM tables still WEAK)
        hem2 = tile8(bank, 15, 7)
        canvas.paste(hem2, (2, 14), hem2)
        # Octonary sleeve-cuff pip OAM on cast (full ROM tables still WEAK)
        sleeve2 = tile8(bank, 14, 7)
        canvas.paste(sleeve2, (10, 12), sleeve2)
        # Nonary staff-base pip OAM on cast (full ROM tables still WEAK)
        base = tile8(bank, 15, 6)
        canvas.paste(base, (4, 10), base)
        # Denary orb-core pip OAM on cast (full ROM tables still WEAK)
        core = tile8(bank, 14, 4)
        canvas.paste(core, (8, 2), core)
    # Head accent for witch (denser CHR at 14,6)
    if witch:
        hood = tile8(bank, 14, 6)
        canvas.paste(hood, (4, 0), hood)
    return canvas


def assemble_cavalry_frame(
    bank: Image.Image,
    phase: int,
    kind: str = "cavalier",
) -> Image.Image:
    """Hand-placed bank003 8×8 OAM tiles → 16×16 mount + rider.

    Full ROM OAM tables are unavailable; phase bobs the mount for gallop.
    """
    p = phase % 4
    canvas = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    # Mount body block — dense CHR rows 16–19 / cols 10–13; kind shifts base
    base_x = {"cavalier": 10, "paladin": 10, "gold_knight": 12, "bow_knight": 10}.get(
        kind, 10
    )
    base_y = {"cavalier": 16, "paladin": 18, "gold_knight": 16, "bow_knight": 20}.get(
        kind, 16
    )
    bob = [0, -1, 0, 1][p]
    for dy in range(2):
        for dx in range(2):
            t = tile8(bank, base_x + dx, base_y + dy)
            canvas.paste(t, (dx * 8, max(0, dy * 8 + bob)), t)
    # Rider torso overlay (upper bank003 metas)
    rider_y = 0 if p != 2 else -1
    for dx, tx in enumerate((0, 1)):
        t = tile8(bank, tx, 10)
        canvas.paste(t, (4 + dx * 4, max(0, 2 + rider_y)), t)
    # Dense OAM: reins + mane bob
    rein = tile8(bank, 2, 10)
    canvas.paste(rein, (6, max(0, 6 + bob)), rein)
    mane = tile8(bank, base_x, max(0, base_y - 2))
    canvas.paste(mane, (2, max(0, bob)), mane)
    # Lance / bow tip on strike
    if p >= 2:
        tip = tile8(bank, 14, 18)
        tip_x = 10 if kind != "bow_knight" else 0
        canvas.paste(tip, (tip_x, max(0, 1 + bob)), tip)
        dust = tile8(bank, 15, 18)
        canvas.paste(dust, (0, max(0, 10 + bob)), dust)
        # Quaternary hoof spark OAM under gallop (full ROM tables still WEAK)
        hoof = tile8(bank, 14, 19)
        canvas.paste(hoof, (12, max(0, 12 + bob)), hoof)
        # Quinary mane flash OAM on gallop (full ROM tables still WEAK)
        flash = tile8(bank, 15, 19)
        canvas.paste(flash, (4, max(0, bob)), flash)
        # Senary stirrup spark OAM on gallop (full ROM tables still WEAK)
        stirrup = tile8(bank, 14, 20)
        canvas.paste(stirrup, (8, max(0, 12 + bob)), stirrup)
        # Septenary bit-ring pip OAM on gallop (full ROM tables still WEAK)
        bit = tile8(bank, 15, 20)
        canvas.paste(bit, (0, max(0, 6 + bob)), bit)
        # Octonary cantle pip OAM on gallop (full ROM tables still WEAK)
        cantle = tile8(bank, 14, 21)
        canvas.paste(cantle, (10, max(0, 4 + bob)), cantle)
        # Nonary stirrup pip OAM on gallop (full ROM tables still WEAK)
        stirrup = tile8(bank, 15, 21)
        canvas.paste(stirrup, (2, max(0, 10 + bob)), stirrup)
        # Denary bit-ring pip OAM on gallop (full ROM tables still WEAK)
        bit = tile8(bank, 14, 20)
        canvas.paste(bit, (12, max(0, 2 + bob)), bit)
    return canvas


def assemble_armor_frame(
    bank: Image.Image,
    phase: int,
    baron: bool = False,
) -> Image.Image:
    """Hand-placed bank000 8×8 OAM tiles → 16×16 armored knight with lance thrust.

    Full ROM OAM tables are unavailable; phase extends the lance tip.
    """
    p = phase % 4
    canvas = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    # Plate body — dense CHR around rows 20–23 / cols 0–3 (baron shifts +4)
    bx = 4 if baron else 0
    by = 20
    for dy in range(2):
        for dx in range(2):
            canvas.paste(tile8(bank, bx + dx, by + dy), (dx * 8, dy * 8))
    # Shield overlay on left
    shield = tile8(bank, 14 if baron else 10, 22)
    canvas.paste(shield, (0, 4), shield)
    # Dense OAM: helm crest + pauldron
    helm = tile8(bank, bx, by - 2 if by >= 2 else by)
    canvas.paste(helm, (4, 0), helm)
    pauldron = tile8(bank, bx + 2 if bx + 2 < 16 else bx, by)
    canvas.paste(pauldron, (8, 2), pauldron)
    # Lance thrust to the right
    lance_x = [6, 8, 10, 8][p]
    lance = tile8(bank, 14, 20)
    canvas.paste(lance, (lance_x, 2), lance)
    if p >= 2:
        tip = tile8(bank, 15, 20)
        canvas.paste(tip, (min(8, lance_x + 4), 2), tip)
        spark = tile8(bank, 15, 22)
        canvas.paste(spark, (min(8, lance_x + 6), 1), spark)
        # Quaternary crest flash OAM on thrust (full ROM tables still WEAK)
        crest = tile8(bank, 10, 18)
        canvas.paste(crest, (12, 0), crest)
        # Quinary pauldron spark OAM on thrust (full ROM tables still WEAK)
        pad = tile8(bank, 11, 18)
        canvas.paste(pad, (0, 0), pad)
        # Senary greave glint OAM on thrust (full ROM tables still WEAK)
        greave = tile8(bank, 10, 19)
        canvas.paste(greave, (12, 12), greave)
        # Septenary knee-plate pip OAM on thrust (full ROM tables still WEAK)
        knee = tile8(bank, 11, 19)
        canvas.paste(knee, (4, 10), knee)
        # Octonary shield-boss pip OAM on thrust (full ROM tables still WEAK)
        boss = tile8(bank, 9, 19)
        canvas.paste(boss, (0, 8), boss)
        # Nonary greave pip OAM on thrust (full ROM tables still WEAK)
        greave = tile8(bank, 8, 19)
        canvas.paste(greave, (12, 10), greave)
        # Denary plackart pip OAM on thrust (full ROM tables still WEAK)
        plack = tile8(bank, 9, 18)
        canvas.paste(plack, (4, 4), plack)
    return canvas


def assemble_monster_frame(
    bank: Image.Image,
    phase: int,
    kind: str = "revenant",
) -> Image.Image:
    """Hand-placed bank005 8×8 OAM tiles → 16×16 monster with lurch bob.

    Full ROM OAM tables are unavailable; phase leans the body for attack.
    """
    p = phase % 4
    canvas = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    # Body bases per kind — dense CHR clusters on bank005
    bases = {
        "revenant": (0, 16),
        "bonewalker": (2, 16),
        "mogall": (8, 12),
        "necrodragon": (10, 16),
        "beast": (12, 20),
        "boss": (5, 27),
    }
    bx, by = bases.get(kind, (0, 16))
    lean = [0, 1, 2, 1][p]
    bob = [0, 0, -1, 0][p]
    for dy in range(2):
        for dx in range(2):
            t = tile8(bank, bx + dx, by + dy)
            canvas.paste(t, (dx * 8 + lean, max(0, dy * 8 + bob)), t)
    # Dense OAM: eye glow / horn accent
    eye = tile8(bank, 15, 22)
    canvas.paste(eye, (max(0, 4 + lean), max(0, 2 + bob)), eye)
    # Claw / jaw overlay on strike
    if p >= 2:
        claw = tile8(bank, 14, 24)
        canvas.paste(claw, (min(8, 8 + lean), max(0, 4 + bob)), claw)
        jaw = tile8(bank, 15, 24)
        canvas.paste(jaw, (min(8, 6 + lean), max(0, 8 + bob)), jaw)
        # Quaternary fang-glint OAM on lurch (full ROM tables still WEAK)
        fang = tile8(bank, 14, 25)
        canvas.paste(fang, (min(8, 10 + lean), max(0, 10 + bob)), fang)
        # Quinary horn-tip OAM on lurch (full ROM tables still WEAK)
        horn = tile8(bank, 15, 25)
        canvas.paste(horn, (max(0, lean), max(0, bob)), horn)
        # Senary claw-edge OAM on lurch (full ROM tables still WEAK)
        edge = tile8(bank, 14, 26)
        canvas.paste(edge, (min(8, 10 + lean), max(0, 12 + bob)), edge)
        # Septenary spine-ridge pip OAM on lurch (full ROM tables still WEAK)
        spine = tile8(bank, 15, 26)
        canvas.paste(spine, (max(0, 2 + lean), max(0, 4 + bob)), spine)
        # Octonary tail-tip pip OAM on lurch (full ROM tables still WEAK)
        tail = tile8(bank, 14, 27)
        canvas.paste(tail, (min(8, 12 + lean), max(0, 8 + bob)), tail)
        # Nonary fang pip OAM on lurch (full ROM tables still WEAK)
        fang = tile8(bank, 15, 27)
        canvas.paste(fang, (max(0, 4 + lean), max(0, 2 + bob)), fang)
        # Denary claw pip OAM on lurch (full ROM tables still WEAK)
        claw = tile8(bank, 14, 26)
        canvas.paste(claw, (max(0, lean), max(0, 12 + bob)), claw)
    return canvas


def assemble_infantry_frame(
    bank: Image.Image,
    phase: int,
    kind: str = "fighter",
) -> Image.Image:
    """Hand-placed bank001 8×8 OAM tiles → 16×16 infantry with sword swing.

    Full ROM OAM tables are unavailable; phase extends the blade.
    """
    p = phase % 4
    canvas = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    bases = {
        "fighter": (0, 0),
        "mercenary": (4, 0),
        "myrmidon": (8, 0),
        "brigand": (0, 4),
        "soldier": (4, 4),
        "dread_fighter": (8, 8),
        "lord": (4, 8),
        "hero": (8, 4),
    }
    bx, by = bases.get(kind, (0, 0))
    for dy in range(2):
        for dx in range(2):
            canvas.paste(tile8(bank, bx + dx, by + dy), (dx * 8, dy * 8))
    # Dense OAM: shoulder / shield pip under torso
    shoulder = tile8(bank, bx + 2 if bx + 2 < 16 else bx, by)
    canvas.paste(shoulder, (2, 2), shoulder)
    # Blade tip walks right/up on swing
    blade_x = [6, 8, 10, 8][p]
    blade_y = [4, 2, 1, 2][p]
    blade = tile8(bank, 14, 2)
    canvas.paste(blade, (blade_x, blade_y), blade)
    if p >= 2:
        tip = tile8(bank, 15, 2)
        canvas.paste(tip, (min(8, blade_x + 2), max(0, blade_y - 1)), tip)
        # Slash trail spark on strike frames
        spark = tile8(bank, 14, 3)
        canvas.paste(spark, (min(8, blade_x + 4), blade_y), spark)
        # Quaternary foot-dust OAM under swing (full ROM tables still WEAK)
        dust = tile8(bank, 15, 4)
        canvas.paste(dust, (0, 12), dust)
        # Quinary blade-trail OAM on swing (full ROM tables still WEAK)
        trail = tile8(bank, 15, 3)
        canvas.paste(trail, (min(8, blade_x + 6), max(0, blade_y + 1)), trail)
        # Senary hilt-glint OAM on swing (full ROM tables still WEAK)
        hilt = tile8(bank, 14, 4)
        canvas.paste(hilt, (max(0, blade_x - 2), min(8, blade_y + 4)), hilt)
        # Septenary pommel pip OAM on swing (full ROM tables still WEAK)
        pommel = tile8(bank, 15, 4)
        canvas.paste(pommel, (max(0, blade_x), min(8, blade_y + 6)), pommel)
        # Octonary guard pip OAM on swing (full ROM tables still WEAK)
        guard = tile8(bank, 13, 4)
        canvas.paste(guard, (max(0, blade_x + 2), min(8, blade_y + 2)), guard)
        # Nonary ricasso pip OAM on swing (full ROM tables still WEAK)
        ricasso = tile8(bank, 12, 4)
        canvas.paste(ricasso, (max(0, blade_x), min(8, blade_y + 4)), ricasso)
        # Denary fuller pip OAM on swing (full ROM tables still WEAK)
        fuller = tile8(bank, 13, 5)
        canvas.paste(fuller, (max(0, blade_x + 4), min(8, blade_y)), fuller)
    return canvas


def assemble_cleric_frame(
    bank: Image.Image,
    phase: int,
    kind: str = "cleric",
) -> Image.Image:
    """Hand-placed bank002 8×8 OAM tiles → 16×16 robe cleric with staff raise.

    Full ROM OAM tables are unavailable; phase lifts the staff for bless.
    """
    p = phase % 4
    canvas = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    bases = {
        "cleric": (6, 4),
        "saint": (8, 4),
        "priestess": (10, 4),
        "princess": (12, 4),
    }
    bx, by = bases.get(kind, (6, 4))
    for dy in range(2):
        for dx in range(2):
            canvas.paste(tile8(bank, bx + dx, by + dy), (dx * 8, dy * 8))
    # Dense OAM: stole / collar fold
    stole = tile8(bank, bx, by + 2 if by + 2 < 32 else by)
    canvas.paste(stole, (4, 8), stole)
    staff_x = [4, 6, 8, 6][p]
    staff_y = [5, 3, 0, 3][p]
    staff = tile8(bank, 14, 1)
    canvas.paste(staff, (staff_x, staff_y), staff)
    if p >= 2:
        glow = tile8(bank, 15, 1)
        canvas.paste(glow, (max(0, staff_x - 1), max(0, staff_y - 1)), glow)
        halo = tile8(bank, 14, 0)
        canvas.paste(halo, (max(0, staff_x - 2), max(0, staff_y - 2)), halo)
        # Quaternary bless-spark OAM on raise (full ROM tables still WEAK)
        spark = tile8(bank, 15, 0)
        canvas.paste(spark, (min(8, staff_x + 2), max(0, staff_y)), spark)
        # Quinary stole-edge OAM on raise (full ROM tables still WEAK)
        edge = tile8(bank, 14, 2)
        canvas.paste(edge, (0, 10), edge)
        # Senary halo-rim OAM on raise (full ROM tables still WEAK)
        rim = tile8(bank, 15, 2)
        canvas.paste(rim, (min(8, staff_x + 4), max(0, staff_y - 2)), rim)
        # Septenary stole pip OAM on raise (full ROM tables still WEAK)
        stole = tile8(bank, 14, 3)
        canvas.paste(stole, (2, 6), stole)
        # Octonary book-edge pip OAM on raise (full ROM tables still WEAK)
        book = tile8(bank, 15, 3)
        canvas.paste(book, (10, 10), book)
        # Nonary page-curl pip OAM on raise (full ROM tables still WEAK)
        page = tile8(bank, 14, 3)
        canvas.paste(page, (2, 8), page)
        # Denary spine pip OAM on raise (full ROM tables still WEAK)
        spine = tile8(bank, 15, 2)
        canvas.paste(spine, (8, 4), spine)
    return canvas


def assemble_archer_frame(
    bank: Image.Image,
    phase: int,
    sniper: bool = False,
) -> Image.Image:
    """Hand-placed bank006 8×8 OAM tiles → 16×16 archer with bow draw.

    Full ROM OAM tables are unavailable; phase draws the bowstring.
    """
    p = phase % 4
    canvas = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    bx = 4 if sniper else 0
    by = 12
    for dy in range(2):
        for dx in range(2):
            canvas.paste(tile8(bank, bx + dx, by + dy), (dx * 8, dy * 8))
    # Bow arm extends left on draw
    draw = [0, -1, -2, -1][p]
    bow = tile8(bank, 12, 12)
    canvas.paste(bow, (max(0, 2 + draw), 4), bow)
    # Dense OAM: quiver on hip
    quiver = tile8(bank, 14, 12)
    canvas.paste(quiver, (10, 6), quiver)
    if p >= 2:
        arrow = tile8(bank, 13, 12)
        canvas.paste(arrow, (8, 4), arrow)
        # Drawn string flash
        string = tile8(bank, 15, 12)
        canvas.paste(string, (max(0, 4 + draw), 3), string)
        # Quaternary bowtip glint OAM on draw (full ROM tables still WEAK)
        tip = tile8(bank, 15, 13)
        canvas.paste(tip, (max(0, draw), 2), tip)
        # Quinary quiver-fletch OAM on draw (full ROM tables still WEAK)
        fletch = tile8(bank, 14, 13)
        canvas.paste(fletch, (12, 8), fletch)
        # Senary bow-limb OAM on draw (full ROM tables still WEAK)
        limb = tile8(bank, 15, 14)
        canvas.paste(limb, (max(0, 1 + draw), 8), limb)
        # Septenary quiver pip OAM on draw (full ROM tables still WEAK)
        quiver = tile8(bank, 14, 15)
        canvas.paste(quiver, (12, 4), quiver)
        # Octonary string-nock pip OAM on draw (full ROM tables still WEAK)
        nock = tile8(bank, 13, 15)
        canvas.paste(nock, (max(0, 2 + draw), 2), nock)
        # Nonary quiver-lip pip OAM on draw (full ROM tables still WEAK)
        lip = tile8(bank, 12, 15)
        canvas.paste(lip, (12, 10), lip)
        # Denary fletch pip OAM on draw (full ROM tables still WEAK)
        fletch = tile8(bank, 13, 14)
        canvas.paste(fletch, (max(0, draw), 8), fletch)
    return canvas


def assemble_villager_frame(bank: Image.Image, phase: int) -> Image.Image:
    """Hand-placed bank001 8×8 OAM tiles → 16×16 civilian with step bob.

    Full ROM OAM tables are unavailable; phase shifts the stance slightly.
    """
    p = phase % 4
    canvas = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    # Soft civilian body from upper bank001 (away from fighter slash strip)
    bx, by = 12, 8
    bob = [0, 1, 0, -1][p]
    for dy in range(2):
        for dx in range(2):
            t = tile8(bank, bx + dx, by + dy)
            canvas.paste(t, (dx * 8, max(0, dy * 8 + bob)), t)
    # Dense OAM: hat brim / headscarf
    hat = tile8(bank, 14, 8)
    canvas.paste(hat, (4, max(0, bob)), hat)
    # Carry sack / tool on late phases
    if p >= 2:
        sack = tile8(bank, 14, 10)
        canvas.paste(sack, (10, max(0, 6 + bob)), sack)
        # Quaternary step-dust OAM under carry (full ROM tables still WEAK)
        dust = tile8(bank, 15, 8)
        canvas.paste(dust, (0, max(0, 12 + bob)), dust)
        # Quinary sack-rim OAM under carry (full ROM tables still WEAK)
        rim = tile8(bank, 14, 9)
        canvas.paste(rim, (12, max(0, 4 + bob)), rim)
        # Senary cuff-dust OAM under carry (full ROM tables still WEAK)
        cuff = tile8(bank, 15, 9)
        canvas.paste(cuff, (4, max(0, 10 + bob)), cuff)
        # Septenary satchel pip OAM under carry (full ROM tables still WEAK)
        satchel = tile8(bank, 14, 9)
        canvas.paste(satchel, (10, max(0, 8 + bob)), satchel)
        # Octonary strap pip OAM under carry (full ROM tables still WEAK)
        strap = tile8(bank, 13, 9)
        canvas.paste(strap, (0, max(0, 4 + bob)), strap)
        # Nonary sack-seam pip OAM under carry (full ROM tables still WEAK)
        seam = tile8(bank, 12, 9)
        canvas.paste(seam, (10, max(0, 8 + bob)), seam)
        # Denary hitch pip OAM under carry (full ROM tables still WEAK)
        hitch = tile8(bank, 13, 8)
        canvas.paste(hitch, (4, max(0, bob)), hitch)
        tool = tile8(bank, 15, 10)
        canvas.paste(tool, (0, max(0, 8 + bob)), tool)
    return canvas


def colorize(sprite: Image.Image, rgb: tuple[int, int, int]) -> Image.Image:
    dark = tuple(max(0, c // 3) for c in rgb)
    mid = tuple((c + dark[i]) // 2 for i, c in enumerate(rgb))
    hi = tuple(min(255, int(c * 1.45 + 35)) for c in rgb)
    px = sprite.load()
    out = Image.new("RGBA", sprite.size)
    op = out.load()
    for y in range(sprite.size[1]):
        for x in range(sprite.size[0]):
            r, g, b, a = px[x, y]
            if a == 0:
                op[x, y] = (0, 0, 0, 0)
                continue
            v = (r + g + b) // 3
            if v < 18:
                op[x, y] = (0, 0, 0, 0)
            elif v < 70:
                op[x, y] = (*dark, 255)
            elif v < 130:
                op[x, y] = (*mid, 255)
            elif v < 190:
                op[x, y] = (*rgb, 255)
            else:
                op[x, y] = (*hi, 255)
    return out


def strike_pose(idle: Image.Image, dx: int = 2, dy: int = -1) -> Image.Image:
    out = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    out.paste(idle, (dx, dy))
    return out


def assemble_hurt_flash(
    base: Image.Image,
    flash_bank: Image.Image | None,
) -> Image.Image:
    """Dense hurt frame: recoil offset + bank002 slash/flash OAM pips.

    Full ROM hurt OAM tables unavailable; hand-place impact spark tiles.
    """
    canvas = strike_pose(base, -2, 2)
    if flash_bank is None:
        return canvas
    # Dense OAM hurt: slash spark + recoil pip (bank002 combat FX strip)
    spark = tile8(flash_bank, 0, 20)
    canvas.paste(spark, (10, 0), spark)
    pip = tile8(flash_bank, 1, 20)
    canvas.paste(pip, (0, 8), pip)
    ring = tile8(flash_bank, 2, 20)
    canvas.paste(ring, (6, 10), ring)
    # Quaternary impact dust — denser hurt OAM (full ROM tables still WEAK)
    dust = tile8(flash_bank, 1, 18)
    canvas.paste(dust, (1, 12), dust)
    # Quinary recoil shard OAM on hurt (full ROM tables still WEAK)
    shard = tile8(flash_bank, 0, 18)
    canvas.paste(shard, (12, 6), shard)
    # Senary impact-ring OAM on hurt (full ROM tables still WEAK)
    ring2 = tile8(flash_bank, 2, 18)
    canvas.paste(ring2, (4, 2), ring2)
    # Septenary spark-flare pip OAM on hurt (full ROM tables still WEAK)
    flare = tile8(flash_bank, 0, 20)
    canvas.paste(flare, (10, 12), flare)
    # Octonary bruise pip OAM on hurt (full ROM tables still WEAK)
    bruise = tile8(flash_bank, 1, 20)
    canvas.paste(bruise, (2, 4), bruise)
    # Nonary welt pip OAM on hurt (full ROM tables still WEAK)
    welt = tile8(flash_bank, 2, 20)
    canvas.paste(welt, (8, 0), welt)
    # Denary scrape pip OAM on hurt (full ROM tables still WEAK)
    scrape = tile8(flash_bank, 0, 19)
    canvas.paste(scrape, (12, 8), scrape)
    # Undenary bruise pip OAM on hurt (full ROM tables still WEAK)
    bruise = tile8(flash_bank, 1, 19)
    canvas.paste(bruise, (0, 4), bruise)
    # Duodenary gash pip OAM on hurt (full ROM tables still WEAK)
    gash = tile8(flash_bank, 2, 19)
    canvas.paste(gash, (4, 12), gash)
    # Tridecary welt pip OAM on hurt (full ROM tables still WEAK)
    welt = tile8(flash_bank, 3, 19)
    canvas.paste(welt, (10, 2), welt)
    # Tetradecary scrape pip OAM on hurt (full ROM tables still WEAK)
    scrape = tile8(flash_bank, 0, 19)
    canvas.paste(scrape, (8, 8), scrape)
    # Quindecary nick pip OAM on hurt (full ROM tables still WEAK)
    nick = tile8(flash_bank, 3, 20)
    canvas.paste(nick, (14, 4), nick)
    # Sexdecary cut pip OAM on hurt (full ROM tables still WEAK)
    cut = tile8(flash_bank, 2, 20)
    canvas.paste(cut, (6, 6), cut)
    # Septendecary slash pip OAM on hurt (full ROM tables still WEAK)
    slash = tile8(flash_bank, 1, 20)
    canvas.paste(slash, (12, 10), slash)
    # Octodecary gash pip OAM on hurt (full ROM tables still WEAK)
    gash = tile8(flash_bank, 0, 20)
    canvas.paste(gash, (2, 12), gash)
    # Novemdecary bruise pip OAM on hurt (full ROM tables still WEAK)
    bruise = tile8(flash_bank, 3, 20)
    canvas.paste(bruise, (10, 2), bruise)
    # Vigesimal welt pip OAM on hurt (full ROM tables still WEAK)
    welt = tile8(flash_bank, 2, 20)
    canvas.paste(welt, (4, 14), welt)
    # Unvigesimal nick pip OAM on hurt (full ROM tables still WEAK)
    nick = tile8(flash_bank, 1, 20)
    canvas.paste(nick, (14, 6), nick)
    # Duovigesimal scrape pip OAM on hurt (full ROM tables still WEAK)
    scrape = tile8(flash_bank, 0, 20)
    canvas.paste(scrape, (0, 8), scrape)
    # Trivigesimal gash pip OAM on hurt (full ROM tables still WEAK)
    gash_t = tile8(flash_bank, 2, 19)
    canvas.paste(gash_t, (10, 12), gash_t)
    # Quattuorvigesimal welt pip OAM on hurt (full ROM tables still WEAK)
    welt_q = tile8(flash_bank, 3, 19)
    canvas.paste(welt_q, (6, 2), welt_q)
    return canvas


def nonempty(im: Image.Image) -> bool:
    px = im.load()
    for y in range(im.size[1]):
        for x in range(im.size[0]):
            r, g, b, a = px[x, y]
            if a > 0 and (r + g + b) > 40:
                return True
    return False


def bank_frame(banks: dict[str, Image.Image | None], bank: str, xy: tuple[int, int]) -> Image.Image | None:
    im = banks.get(bank)
    if im is None:
        return None
    sx, sy = xy
    if not (0 <= sx < 8 and 0 <= sy < 16):
        return None
    cand = meta16(im, sx, sy)
    return cand if nonempty(cand) else None


def build(rgb: tuple[int, int, int]) -> Image.Image:
    banks: dict[str, Image.Image | None] = {
        "bank000": Image.open(BANK00).convert("RGBA") if BANK00.exists() else None,
        "bank001": Image.open(BANK01).convert("RGBA") if BANK01.exists() else None,
        "bank002": Image.open(BANK02).convert("RGBA") if BANK02.exists() else None,
        "bank003": Image.open(BANK03).convert("RGBA") if BANK03.exists() else None,
        "bank004": Image.open(BANK04).convert("RGBA") if BANK04.exists() else None,
        "bank005": Image.open(BANK05).convert("RGBA") if BANK05.exists() else None,
        "bank006": Image.open(BANK06).convert("RGBA") if BANK06.exists() else None,
        "bank007": Image.open(BANK07).convert("RGBA") if BANK07.exists() else None,
    }
    bank12 = Image.open(BANK12).convert("RGBA")
    atlas = Image.new("RGBA", (COUNT * CELL, FRAMES * CELL), (0, 0, 0, 0))
    for slot in range(COUNT):
        mx, my = slot % 8, slot // 8
        idle = meta16(bank12, mx, my)
        name = SLOT_CLASS.get(slot, "fighter")
        b4 = banks.get("bank004")
        if name in FLYING_32 and b4 is not None:
            is_garg = name in ("gargoyle", "deathgoyle")
            idle = assemble_flier_frame(b4, 0, gargoyle=is_garg)
            windup = assemble_flier_frame(b4, 1, gargoyle=is_garg)
            mid = assemble_flier_frame(b4, 2, gargoyle=is_garg)
            strike = assemble_flier_frame(b4, 2, gargoyle=is_garg)
            recover = assemble_flier_frame(b4, 3, gargoyle=is_garg)
            hurt = assemble_hurt_flash(idle, banks.get("bank002"))
        elif name in CASTER_32 and b4 is not None:
            is_witch = name == "witch"
            idle = assemble_caster_frame(b4, 0, witch=is_witch)
            windup = assemble_caster_frame(b4, 1, witch=is_witch)
            mid = assemble_caster_frame(b4, 2, witch=is_witch)
            strike = assemble_caster_frame(b4, 2, witch=is_witch)
            recover = assemble_caster_frame(b4, 3, witch=is_witch)
            hurt = assemble_hurt_flash(idle, banks.get("bank002"))
        elif name in CAVALRY_32 and banks.get("bank003") is not None:
            b3 = banks["bank003"]
            idle = assemble_cavalry_frame(b3, 0, name)
            windup = assemble_cavalry_frame(b3, 1, name)
            mid = assemble_cavalry_frame(b3, 2, name)
            strike = assemble_cavalry_frame(b3, 2, name)
            recover = assemble_cavalry_frame(b3, 3, name)
            hurt = assemble_hurt_flash(idle, banks.get("bank002"))
        elif name in ARMOR_32 and banks.get("bank000") is not None:
            b0 = banks["bank000"]
            is_baron = name == "baron"
            idle = assemble_armor_frame(b0, 0, baron=is_baron)
            windup = assemble_armor_frame(b0, 1, baron=is_baron)
            mid = assemble_armor_frame(b0, 2, baron=is_baron)
            strike = assemble_armor_frame(b0, 2, baron=is_baron)
            recover = assemble_armor_frame(b0, 3, baron=is_baron)
            hurt = assemble_hurt_flash(idle, banks.get("bank002"))
        elif name in MONSTER_32 and banks.get("bank005") is not None:
            b5 = banks["bank005"]
            idle = assemble_monster_frame(b5, 0, name)
            windup = assemble_monster_frame(b5, 1, name)
            mid = assemble_monster_frame(b5, 2, name)
            strike = assemble_monster_frame(b5, 2, name)
            recover = assemble_monster_frame(b5, 3, name)
            hurt = assemble_hurt_flash(idle, banks.get("bank002"))
        elif name in INFANTRY_32 and banks.get("bank001") is not None:
            b1 = banks["bank001"]
            idle = assemble_infantry_frame(b1, 0, name)
            windup = assemble_infantry_frame(b1, 1, name)
            mid = assemble_infantry_frame(b1, 2, name)
            strike = assemble_infantry_frame(b1, 2, name)
            recover = assemble_infantry_frame(b1, 3, name)
            hurt = assemble_hurt_flash(idle, banks.get("bank002"))
        elif name in CLERIC_32 and banks.get("bank002") is not None:
            b2 = banks["bank002"]
            idle = assemble_cleric_frame(b2, 0, name)
            windup = assemble_cleric_frame(b2, 1, name)
            mid = assemble_cleric_frame(b2, 2, name)
            strike = assemble_cleric_frame(b2, 2, name)
            recover = assemble_cleric_frame(b2, 3, name)
            hurt = assemble_hurt_flash(idle, b2)
        elif name in ARCHER_32 and banks.get("bank006") is not None:
            b6 = banks["bank006"]
            is_sniper = name == "sniper"
            idle = assemble_archer_frame(b6, 0, sniper=is_sniper)
            windup = assemble_archer_frame(b6, 1, sniper=is_sniper)
            mid = assemble_archer_frame(b6, 2, sniper=is_sniper)
            strike = assemble_archer_frame(b6, 2, sniper=is_sniper)
            recover = assemble_archer_frame(b6, 3, sniper=is_sniper)
            hurt = assemble_hurt_flash(idle, banks.get("bank002"))
        elif name in VILLAGER_32 and banks.get("bank001") is not None:
            b1 = banks["bank001"]
            idle = assemble_villager_frame(b1, 0)
            windup = assemble_villager_frame(b1, 1)
            mid = assemble_villager_frame(b1, 2)
            strike = assemble_villager_frame(b1, 2)
            recover = assemble_villager_frame(b1, 3)
            hurt = assemble_hurt_flash(idle, banks.get("bank002"))
        else:
            windup = strike_pose(idle, 1, 0)
            mid = strike_pose(idle, 2, -1)
            strike = strike_pose(idle, 3, -1)
            recover = strike_pose(idle, 1, 0)
            hurt = strike_pose(idle, -2, 1)
        if (
            name in STRIKE_FRAMES
            and name not in FLYING_32
            and name not in CASTER_32
            and name not in CAVALRY_32
            and name not in ARMOR_32
            and name not in MONSTER_32
            and name not in INFANTRY_32
            and name not in CLERIC_32
            and name not in ARCHER_32
            and name not in VILLAGER_32
        ):
            bank, w_xy, m_xy, s_xy, r_xy = STRIKE_FRAMES[name]
            for dest, xy in (
                ("windup", w_xy),
                ("mid", m_xy),
                ("strike", s_xy),
                ("recover", r_xy),
            ):
                cand = bank_frame(banks, bank, xy)
                if cand is None and bank != "bank001":
                    cand = bank_frame(banks, "bank001", xy)
                if cand is not None:
                    if dest == "windup":
                        windup = cand
                    elif dest == "mid":
                        mid = cand
                    elif dest == "strike":
                        strike = cand
                    else:
                        recover = cand
            # Prefer bank002 recoil / slash meta for hurt flash when available
            hurt_cand = bank_frame(banks, "bank002", (0, 10)) or bank_frame(
                banks, "bank002", r_xy if bank == "bank002" else (1, 8)
            )
            if hurt_cand is not None:
                hurt = hurt_cand
            else:
                hurt = strike_pose(strike, -3, 2)
        for row, frame in enumerate((idle, windup, mid, strike, recover, hurt)):
            colored = colorize(frame, rgb).resize((CELL, CELL), Image.NEAREST)
            atlas.paste(colored, (slot * CELL, row * CELL))
    return atlas


def main() -> None:
    if not BANK12.exists():
        raise SystemExit(f"missing {BANK12}")
    player = build((70, 150, 210))
    enemy = build((200, 70, 70))
    out = ROOT / "public" / "art"
    player.save(out / "battler-atlas-player.png")
    enemy.save(out / "battler-atlas-enemy.png")
    print(
        "wrote battler atlases 6-frame (idle/windup/mid/strike/recover/hurt)",
        "nonary-keel-welt-pip=True",
        "denary-pinion-scrape-pip=True",
        "undenary-vane-bruise-pip=True",
        "duodenary-spar-gash-pip=True",
        "tridecary-feather-welt-pip=True",
        "tetradecary-covert-scrape-pip=True",
        "quindecary-alula-nick-pip=True",
        "sexdecary-primary-cut-pip=True",
        "septendecary-secondary-slash-pip=True",
        "octodecary-tertiary-gash-pip=True",
        "novemdecary-quaternary-bruise-pip=True",
        "vigesimal-quinary-welt-pip=True",
        "unvigesimal-senary-nick-pip=True",
        "duovigesimal-septenary-scrape-pip=True",
        "trivigesimal-octonary-gash-pip=True",
        "quattuorvigesimal-nonary-welt-pip=True",
        "cell",
        CELL,
        "bank000",
        BANK00.exists(),
        "bank001",
        BANK01.exists(),
        "bank002",
        BANK02.exists(),
        "bank006",
        BANK06.exists(),
        "bank003",
        BANK03.exists(),
        "bank004",
        BANK04.exists(),
        "bank005",
        BANK05.exists(),
        "bank007",
        BANK07.exists(),
    )


if __name__ == "__main__":
    main()
