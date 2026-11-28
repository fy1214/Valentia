# VALENTIA

Web remake of *Fire Emblem Gaiden* (NES) — dual-route campaign, classes, cast, combat, shops.

**Work repository:** https://github.com/fy1214/Valentia

## Run

```bash
npm install
npm run dev
```

## Verify

```bash
node scripts/verify-campaign.mjs
node scripts/verify-systems.mjs
node scripts/verify-playthrough.mjs
npm run build
```

## Features (Gaiden systems)

- Dual-route campaign graph → merge → final Duma
- Dual armies on one overworld (park / switch / separate gold purses)
- Free-roam world map; shrine / tower / temple **dungeon room graphs** (treasure, springs, mid-skirmish, boss)
- Objectives: rout / boss / seize
- Villages / forts / shrines with talk scripts, gold, recruits
- Chapter openings + death / boss quotes
- Magic HP cost, heal rings, flying move, Falchion effective×3 vs dragons
- Class terrain move groups; swamp −5 HP; forest avoid 40
- Mid-battle adjacent free trade; Duma warp pads
- Bow/magic combat projectiles; weapon weight → attack speed
- Witch warp AI, cantor summons; fog of war on dungeon maps
- Shops / bags, villager multi-path promote; Alm story weapons
- NES CHR unit + portrait + battler + terrain atlases
- Procedural map / battle / dungeon BGM + UI SFX

## Goal

NES-parity: full flow, maps, art, features, characters, and classes — clearable start to ending.
