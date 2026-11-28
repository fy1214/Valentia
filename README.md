# VALENTIA

Web remake of *Fire Emblem Gaiden* (NES) — dual-route campaign, classes, cast, combat, shops.

**Work repository:** https://github.com/fy1214/Valentia

## Run

```bash
git clone https://github.com/fy1214/Valentia.git
cd Valentia
git checkout cursor/battle-terrain-tiles-5367
npm install
npm run dev
```

Open the printed local URL (usually `http://localhost:5173`).

## How to play

1. **Title** — pick **阿尔姆线开局** or **赛莉卡线开局** (or **继续旅程** if you have a save).
2. **World map** — click a lit node to enter battle / dungeon / hub. Cleared nodes stay visit-able for shops and springs.
3. **Battle** — click your unit → blue tiles to move → red enemy to attack, or empty tile to wait. Use **交谈** when adjacent to a Talk recruit. **结束回合** ends your phase.
4. **Hubs** — villages/forts/castles: talk NPCs, recruit, buy from the shop (stock tiers by progress), use healing springs when available.
5. **Dual route** — park one army on the map, switch to the other line, clear both routes, then merge for Act 5 / final Duma.
6. Progress auto-saves in the browser; **清除存档** on the title wipes it.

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
- Witch warp AI, cantor summons (NES Gaiden has no battle fog — FOW hook disabled)
- No armories (NES Gaiden): equip/sell loot from boss drops & finds; hire gold; bags; villager multi-path promote; Alm story weapons
- NES CHR unit + portrait + battler + terrain atlases
- Procedural map / battle / dungeon BGM + UI SFX

## Goal

NES-parity: full flow, maps, art, features, characters, and classes — clearable start to ending.
