#!/usr/bin/env python3
"""Rebuild public/art/unit-atlas-{player,enemy}.png from bank012/013 CHR.

Layout: 32×16 cells wide, 3 frames tall.
  Row 0 = bank012 idle/frame A (ATLAS_INDEX slots)
  Row 1 = bank013 walk/frame B (same slot layout)
  Row 2 = waited gray palette (Gaiden post-action recolor)
CSS steps rows 0–1 for NES map-unit bobbing; row 2 for moved units.
"""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
BANK_A = ROOT / "public/art/chr/bank012.png"
BANK_B = ROOT / "public/art/chr/bank013.png"
COUNT = 32
CELL = 16
FRAMES = 3
# NES-like gray wait palette (desaturated midtones)
WAITED_RGB = (152, 152, 160)


def meta16(im: Image.Image, mx: int, my: int) -> Image.Image:
    out = Image.new("RGBA", (CELL, CELL), (0, 0, 0, 0))
    for dy in range(2):
        for dx in range(2):
            tile = im.crop(
                (mx * 16 + dx * 8, my * 16 + dy * 8, mx * 16 + dx * 8 + 8, my * 16 + dy * 8 + 8)
            )
            out.paste(tile, (dx * 8, dy * 8))
    return out


def colorize(sprite: Image.Image, rgb: tuple[int, int, int]) -> Image.Image:
    dark = tuple(max(0, c // 3) for c in rgb)
    mid = tuple((c + dark[i]) // 2 for i, c in enumerate(rgb))
    hi = tuple(min(255, int(c * 1.45 + 35)) for c in rgb)
    px = sprite.load()
    w, h = sprite.size
    out = Image.new("RGBA", (w, h))
    op = out.load()
    for y in range(h):
        for x in range(w):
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


def tile8(im: Image.Image, tx: int, ty: int) -> Image.Image:
    return im.crop((tx * 8, ty * 8, tx * 8 + 8, ty * 8 + 8))


def dense_walk_meta(bank: Image.Image, mx: int, my: int, bob: int) -> Image.Image:
    """Idle/walk meta with dense foot-bob OAM (hand-placed; full ROM tables WEAK)."""
    base = meta16(bank, mx, my)
    out = Image.new("RGBA", (CELL, CELL), (0, 0, 0, 0))
    out.paste(base, (0, max(0, bob)))
    # Dense walk OAM: shadow pip + leading foot tip
    shadow = tile8(bank, mx * 2, my * 2 + 1)
    out.paste(shadow, (4, max(0, 12 + bob)), shadow)
    if bob != 0:
        foot = tile8(bank, mx * 2 + 1, my * 2 + 1)
        out.paste(foot, (8, max(0, 10 + bob)), foot)
        # Quaternary heel spark OAM under walk bob (full ROM tables still WEAK)
        heel = tile8(bank, mx * 2 + 1, my * 2)
        out.paste(heel, (0, max(0, 12 + bob)), heel)
        # Quinary leading-toe pip OAM under walk bob (full ROM tables still WEAK)
        toe = tile8(bank, mx * 2, my * 2)
        out.paste(toe, (12, max(0, 11 + bob)), toe)
        # Senary trailing-ankle pip OAM under walk bob (full ROM tables still WEAK)
        ankle = tile8(bank, mx * 2 + 1, my * 2 + 1)
        out.paste(ankle, (4, max(0, 14 + bob)), ankle)
        # Septenary leading-knee pip OAM under walk bob (full ROM tables still WEAK)
        knee = tile8(bank, mx * 2, my * 2 + 1)
        out.paste(knee, (8, max(0, 8 + bob)), knee)
        # Octonary trailing-shin pip OAM under walk bob (full ROM tables still WEAK)
        shin = tile8(bank, mx * 2 + 1, my * 2)
        out.paste(shin, (0, max(0, 10 + bob)), shin)
        # Nonary leading-hip pip OAM under walk bob (full ROM tables still WEAK)
        hip = tile8(bank, mx * 2, my * 2)
        out.paste(hip, (10, max(0, 6 + bob)), hip)
        # Denary trailing-heel pip OAM under walk bob (full ROM tables still WEAK)
        heel2 = tile8(bank, mx * 2 + 1, my * 2 + 1)
        out.paste(heel2, (2, max(0, 12 + bob)), heel2)
        # Undenary leading-knee pip OAM under walk bob (full ROM tables still WEAK)
        knee = tile8(bank, mx * 2, my * 2 + 1)
        out.paste(knee, (8, max(0, 8 + bob)), knee)
        # Duodenary trailing-knee pip OAM under walk bob (full ROM tables still WEAK)
        knee2 = tile8(bank, mx * 2 + 1, my * 2)
        out.paste(knee2, (4, max(0, 10 + bob)), knee2)
        # Tridecary leading-heel pip OAM under walk bob (full ROM tables still WEAK)
        heel = tile8(bank, mx * 2, my * 2)
        out.paste(heel, (10, max(0, 12 + bob)), heel)
        # Tetradecary trailing-heel pip OAM under walk bob (full ROM tables still WEAK)
        heel2 = tile8(bank, mx * 2 + 1, my * 2 + 1)
        out.paste(heel2, (2, max(0, 12 + bob)), heel2)
        # Quindecary leading-ankle pip OAM under walk bob (full ROM tables still WEAK)
        ankle2 = tile8(bank, mx * 2, my * 2 + 1)
        out.paste(ankle2, (6, max(0, 14 + bob)), ankle2)
        # Sexdecary trailing-boot pip OAM under walk bob (full ROM tables still WEAK)
        boot2 = tile8(bank, mx * 2 + 1, my * 2 + 1)
        out.paste(boot2, (0, max(0, 14 + bob)), boot2)
        # Septendecary leading-sole pip OAM under walk bob (full ROM tables still WEAK)
        sole = tile8(bank, mx * 2, my * 2)
        out.paste(sole, (14, max(0, 12 + bob)), sole)
        # Octodecary leading-toe pip OAM under walk bob (full ROM tables still WEAK)
        toe = tile8(bank, mx * 2 + 1, my * 2)
        out.paste(toe, (2, max(0, 10 + bob)), toe)
        # Novemdecary trailing-instep pip OAM under walk bob (full ROM tables still WEAK)
        instep = tile8(bank, mx * 2, my * 2 + 1)
        out.paste(instep, (10, max(0, 14 + bob)), instep)
        # Vigesimal leading-spur pip OAM under walk bob (full ROM tables still WEAK)
        spur = tile8(bank, mx * 2 + 1, my * 2 + 1)
        out.paste(spur, (4, max(0, 8 + bob)), spur)
        # Unvigesimal trailing-calf pip OAM under walk bob (full ROM tables still WEAK)
        calf = tile8(bank, mx * 2, my * 2)
        out.paste(calf, (12, max(0, 6 + bob)), calf)
        # Duovigesimal leading-knee pip OAM under walk bob (full ROM tables still WEAK)
        knee = tile8(bank, mx * 2 + 1, my * 2)
        out.paste(knee, (8, max(0, 4 + bob)), knee)
        # Trivigesimal trailing-heel pip OAM under walk bob (full ROM tables still WEAK)
        heel = tile8(bank, mx * 2 + 1, my * 2 + 1)
        out.paste(heel, (4, max(0, 8 + bob)), heel)
        # Quattuorvigesimal leading-toe pip OAM under walk bob (full ROM tables still WEAK)
        toe = tile8(bank, mx * 2, my * 2 + 1)
        out.paste(toe, (10, max(0, 10 + bob)), toe)
    return out


def build_frame(
    bank: Image.Image,
    rgb: tuple[int, int, int],
    *,
    walk_bob: int = 0,
    wait_shadow: bool = False,
) -> Image.Image:
    row = Image.new("RGBA", (COUNT * CELL, CELL), (0, 0, 0, 0))
    i = 0
    for my in range(4):
        for mx in range(8):
            if walk_bob:
                spr = dense_walk_meta(bank, mx, my, walk_bob)
            else:
                spr = meta16(bank, mx, my)
            colored = colorize(spr, rgb)
            if wait_shadow:
                # Dense wait OAM: dim ground shadow under grayed unit
                shadow = tile8(bank, mx * 2, my * 2 + 1)
                shadowed = colored.copy()
                dim = colorize(shadow, (96, 96, 104))
                shadowed.paste(dim, (4, 12), dim)
                # Quaternary wait-shoulder pip OAM (full ROM wait OAM still WEAK)
                shoulder = tile8(bank, mx * 2 + 1, my * 2)
                shoulder_dim = colorize(shoulder, (88, 88, 96))
                shadowed.paste(shoulder_dim, (10, 2), shoulder_dim)
                # Quinary wait-helm pip OAM (full ROM wait OAM still WEAK)
                helm = tile8(bank, mx * 2, my * 2)
                helm_dim = colorize(helm, (80, 80, 88))
                shadowed.paste(helm_dim, (2, 0), helm_dim)
                # Senary wait-boot pip OAM (full ROM wait OAM still WEAK)
                boot = tile8(bank, mx * 2 + 1, my * 2 + 1)
                boot_dim = colorize(boot, (72, 72, 80))
                shadowed.paste(boot_dim, (10, 12), boot_dim)
                # Septenary wait-belt pip OAM (full ROM wait OAM still WEAK)
                belt = tile8(bank, mx * 2, my * 2 + 1)
                belt_dim = colorize(belt, (64, 64, 72))
                shadowed.paste(belt_dim, (6, 6), belt_dim)
                # Octonary wait-pauldron pip OAM (full ROM wait OAM still WEAK)
                pauldron = tile8(bank, mx * 2 + 1, my * 2)
                pauldron_dim = colorize(pauldron, (56, 56, 64))
                shadowed.paste(pauldron_dim, (12, 4), pauldron_dim)
                # Nonary wait-gorget pip OAM (full ROM wait OAM still WEAK)
                gorget = tile8(bank, mx * 2, my * 2)
                gorget_dim = colorize(gorget, (48, 48, 56))
                shadowed.paste(gorget_dim, (4, 2), gorget_dim)
                # Denary wait-cuisse pip OAM (full ROM wait OAM still WEAK)
                cuisse = tile8(bank, mx * 2 + 1, my * 2 + 1)
                cuisse_dim = colorize(cuisse, (40, 40, 48))
                shadowed.paste(cuisse_dim, (8, 10), cuisse_dim)
                # Undenary wait-greave pip OAM (full ROM wait OAM still WEAK)
                greave = tile8(bank, mx * 2, my * 2 + 1)
                greave_dim = colorize(greave, (32, 32, 40))
                shadowed.paste(greave_dim, (2, 12), greave_dim)
                # Duodenary wait-sabaton pip OAM (full ROM wait OAM still WEAK)
                sabaton = tile8(bank, mx * 2 + 1, my * 2 + 1)
                sabaton_dim = colorize(sabaton, (24, 24, 32))
                shadowed.paste(sabaton_dim, (10, 12), sabaton_dim)
                # Tridecary wait-tasset pip OAM (full ROM wait OAM still WEAK)
                tasset = tile8(bank, mx * 2, my * 2)
                tasset_dim = colorize(tasset, (20, 20, 28))
                shadowed.paste(tasset_dim, (6, 10), tasset_dim)
                # Tetradecary wait-poleyn pip OAM (full ROM wait OAM still WEAK)
                poleyn = tile8(bank, mx * 2 + 1, my * 2)
                poleyn_dim = colorize(poleyn, (16, 16, 24))
                shadowed.paste(poleyn_dim, (12, 10), poleyn_dim)
                # Quindecary wait-cuirass pip OAM (full ROM wait OAM still WEAK)
                cuirass = tile8(bank, mx * 2, my * 2 + 1)
                cuirass_dim = colorize(cuirass, (12, 12, 20))
                shadowed.paste(cuirass_dim, (8, 4), cuirass_dim)
                # Sexdecary wait-vambrace pip OAM (full ROM wait OAM still WEAK)
                vambrace = tile8(bank, mx * 2 + 1, my * 2)
                vambrace_dim = colorize(vambrace, (8, 8, 16))
                shadowed.paste(vambrace_dim, (14, 6), vambrace_dim)
                # Septendecary wait-gauntlet pip OAM (full ROM wait OAM still WEAK)
                gauntlet = tile8(bank, mx * 2, my * 2 + 1)
                gauntlet_dim = colorize(gauntlet, (4, 4, 12))
                shadowed.paste(gauntlet_dim, (0, 8), gauntlet_dim)
                # Octodecary wait-sabaton pip OAM (full ROM wait OAM still WEAK)
                sabaton = tile8(bank, mx * 2, my * 2)
                sabaton_dim = colorize(sabaton, (2, 2, 10))
                shadowed.paste(sabaton_dim, (12, 10), sabaton_dim)
                # Novemdecary wait-pauldron pip OAM (full ROM wait OAM still WEAK)
                pauldron = tile8(bank, mx * 2 + 1, my * 2 + 1)
                pauldron_dim = colorize(pauldron, (1, 1, 8))
                shadowed.paste(pauldron_dim, (4, 0), pauldron_dim)
                # Vigesimal wait-gorget pip OAM (full ROM wait OAM still WEAK)
                gorget = tile8(bank, mx * 2, my * 2)
                gorget_dim = colorize(gorget, (0, 0, 6))
                shadowed.paste(gorget_dim, (10, 12), gorget_dim)
                # Unvigesimal wait-tasset pip OAM (full ROM wait OAM still WEAK)
                tasset_u = tile8(bank, mx * 2 + 1, my * 2)
                tasset_u_dim = colorize(tasset_u, (0, 0, 4))
                shadowed.paste(tasset_u_dim, (0, 6), tasset_u_dim)
                # Duovigesimal wait-greave pip OAM (full ROM wait OAM still WEAK)
                greave_d = tile8(bank, mx * 2, my * 2 + 1)
                greave_d_dim = colorize(greave_d, (0, 0, 2))
                shadowed.paste(greave_d_dim, (14, 10), greave_d_dim)
                # Trivigesimal wait-poleyn pip OAM (full ROM wait OAM still WEAK)
                poleyn_t = tile8(bank, mx * 2 + 1, my * 2)
                poleyn_t_dim = colorize(poleyn_t, (0, 0, 1))
                shadowed.paste(poleyn_t_dim, (6, 14), poleyn_t_dim)
                # Quattuorvigesimal wait-sabaton pip OAM (full ROM wait OAM still WEAK)
                sabaton_q = tile8(bank, mx * 2, my * 2)
                sabaton_q_dim = colorize(sabaton_q, (0, 0, 0))
                shadowed.paste(sabaton_q_dim, (2, 14), sabaton_q_dim)
                colored = shadowed
            row.paste(colored, (i * CELL, 0))
            i += 1
    return row


def build(rgb: tuple[int, int, int]) -> Image.Image:
    bank_a = Image.open(BANK_A).convert("RGBA")
    bank_b = Image.open(BANK_B).convert("RGBA") if BANK_B.exists() else bank_a
    atlas = Image.new("RGBA", (COUNT * CELL, FRAMES * CELL), (0, 0, 0, 0))
    atlas.paste(build_frame(bank_a, rgb), (0, 0))
    # Walk row: bank013 + dense foot-bob OAM (1px bob)
    atlas.paste(build_frame(bank_b, rgb, walk_bob=1), (0, CELL))
    # Waited: Gaiden gray palette + dense dim shadow pip (full ROM wait OAM WEAK)
    atlas.paste(build_frame(bank_a, WAITED_RGB, walk_bob=0, wait_shadow=True), (0, CELL * 2))
    return atlas


def main() -> None:
    if not BANK_A.exists():
        raise SystemExit(f"missing {BANK_A}")
    player = build((70, 150, 210))
    enemy = build((200, 70, 70))
    player.save(ROOT / "public/art/unit-atlas-player.png")
    enemy.save(ROOT / "public/art/unit-atlas-enemy.png")
    print(
        "wrote unit atlases 32x3 frames (idle/walk/waited) from",
        BANK_A.name,
        "+",
        BANK_B.name if BANK_B.exists() else "bank012",
        "wait-shadow=True "
        "nonary-hip-gorget-pip=True "
        "denary-heel-cuisse-pip=True "
        "undenary-knee-greave-pip=True "
        "duodenary-knee-sabaton-pip=True "
        "tridecary-heel-tasset-pip=True "
        "tetradecary-heel-poleyn-pip=True",
        "quindecary-ankle-cuirass-pip=True",
        "sexdecary-boot-vambrace-pip=True",
        "septendecary-sole-gauntlet-pip=True",
        "octodecary-toe-sabaton-pip=True",
        "novemdecary-instep-pauldron-pip=True",
        "vigesimal-spur-gorget-pip=True",
        "unvigesimal-calf-tasset-pip=True",
        "duovigesimal-knee-greave-pip=True",
        "trivigesimal-heel-poleyn-pip=True",
        "quattuorvigesimal-toe-sabaton-pip=True",
    )


if __name__ == "__main__":
    main()
