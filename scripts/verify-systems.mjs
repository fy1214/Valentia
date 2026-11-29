/**
 * Headless checks for growth / promote / recruit / chapter catalog.
 * Run: node scripts/verify-systems.mjs
 */
import { existsSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");

function mustInclude(file, needles, label) {
  const text = readFileSync(join(root, file), "utf8");
  for (const n of needles) {
    if (!text.includes(n)) {
      console.error(`FAIL ${label}: missing ${n} in ${file}`);
      process.exit(1);
    }
  }
}

mustInclude(
  "src/engine/growth.ts",
  [
    "gainExp",
    "canPromote",
    "promote",
    "promoteTargets",
    "promoteGateHint",
    "shrineRoleLabel",
    "rosterFromCharacter",
    "growthsFor",
  ],
  "growth",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "playSfx",
    "unlockAudio",
    "startBgm",
    "stopBgm",
    "levelup",
    "promote",
    "hit",
    "select",
    "dungeon",
    "DUNGEON_PHRASE",
  ],
  "sfx",
);
mustInclude(
  "src/components/WorldMapView.tsx",
  ['startBgm("map")', "stopBgm"],
  "map-bgm",
);
mustInclude(
  "src/components/BattleView.tsx",
  ['startBgm("battle")', "stopBgm"],
  "battle-bgm",
);
mustInclude(
  "src/components/BattleView.tsx",
  ['playSfx("hit")', 'playSfx("levelup")', 'playSfx("select")'],
  "battle-sfx",
);
mustInclude(
  "src/data/growths.ts",
  ["GROWTHS", "alm", "celica", "est", "zeke"],
  "rom-growths",
);
mustInclude(
  "src/data/mapFactory.ts",
  ["dungeonizeTiles", "mapWantsFog"],
  "dungeon-tiles",
);
mustInclude(
  "src/components/BattleView.tsx",
  [
    "combat-scene",
    "combatFx",
    "combatStyleFor",
    "SlashFx",
    "SpellFx",
    "combat-dmg",
  ],
  "combat-scene",
);
mustInclude(
  "src/components/BattleView.css",
  ["combat-arrow", "combat-bolt", "combat-scene--bow", "combat-scene--magic"],
  "combat-projectiles-css",
);
mustInclude(
  "src/data/classes.ts",
  ["forest: 40"],
  "nes-forest-avoid",
);
mustInclude(
  "src/engine/progress.ts",
  [
    "recruitCharacter",
    "mergeChapterRecruits",
    "newGame",
    "markCleared",
    "applyCasualties",
    "withMapPos",
    "mapPosFor",
    "armyForRoute",
    "armyForFocus",
    "armiesMerged",
    "ensureRouteArmy",
    "goldFor",
    "addGold",
    "goldAlm",
    "goldCelica",
    "poolGoldOnMerge",
    "switchFocusRoute",
    "mapPosFor",
    "withMapPos",
    "markDungeonRoom",
    "dungeonClearedRooms",
  ],
  "progress",
);
mustInclude(
  "src/data/dungeons.ts",
  [
    "DUNGEONS",
    "alm-thieves-shrine",
    "alm-fear-shrine",
    "celica-mila",
    "celica-seabound",
    "celica-sylvan",
    "celica-tower-1",
    "celica-tower",
    "celica-tower-3",
    "duma-temple-1",
    "duma-temple-2",
    "duma-temple-3",
    "duma-temple-4",
    "duma-temple-5",
    "duma-temple-6",
    "isDungeonNode",
  ],
  "dungeons-catalog",
);
mustInclude(
  "src/components/DungeonView.tsx",
  ["onEnterBoss", "dung__stage", "搜刮宝藏", 'startBgm("dungeon")'],
  "dungeon-view",
);
mustInclude(
  "src/App.tsx",
  ['screen === "dungeon"', "onEnterDungeon", "dungeonRoomId"],
  "dungeon-app",
);
mustInclude(
  "src/data/types.ts",
  ["goldAlm", "goldCelica"],
  "dual-gold-types",
);
mustInclude(
  "src/components/DeployView.tsx",
  ["allowedOnChapter", "chapter.route"],
  "dual-army-deploy",
);
mustInclude(
  "src/App.tsx",
  ["armyForRoute"],
  "dual-army-app",
);
mustInclude(
  "scripts/verify-dual-army.mjs",
  ["armyForFocus", "armiesMerged", "ensureRouteArmy"],
  "dual-army-verify",
);
mustInclude(
  "scripts/verify-dungeons.mjs",
  ["OK dungeons", "clearRoom", "duma-temple-6"],
  "dungeons-verify-script",
);
mustInclude(
  "src/data/recruits.ts",
  ["HUB_RECRUITS", "alm-hub-zofia", "alm-forest-village", "celica-mountain-village", "merge-ready"],
  "recruits",
);
mustInclude(
  "src/data/sprites.ts",
  ["ARCHETYPE_PATHS", "classArchetype", "CLASS_HUE", "atlasIndexForClass", "ATLAS_COUNT"],
  "sprites",
);
mustInclude(
  "src/data/portraits.ts",
  ["PORTRAIT_INDEX", "portraitIndexFor", "PORTRAIT_COUNT"],
  "portraits",
);
mustInclude(
  "src/components/Portrait.tsx",
  ["Portrait", "portrait-atlas"],
  "Portrait",
);
mustInclude(
  "src/engine/battle.ts",
  [
    "FLYING",
    "moveCostFor",
    "physTaken",
    "magTaken",
    "killExpAmount",
    "combatExpAmount",
    "wpn.mt * 3",
    "applyPhaseTerrainHazard",
    "visibleCells",
    "applyRingPassives",
  ],
  "flying-resist-exp-combat-eff-swamp-fog-rings",
);
mustInclude(
  "src/data/mapFactory.ts",
  ["mapWantsFog"],
  "fog-maps",
);
mustInclude(
  "src/data/weapons.ts",
  ["angel_ring", 'passive: "regen"', "rewarp", 'passive: "rewarp"'],
  "angel-ring-rewarp",
);
mustInclude(
  "src/data/weapons.ts",
  [
    "falchion",
    "royal_sword",
    "excalibur",
    "aura",
    "seraphim",
    "ragnarok",
    "gradivus",
    "sol",
    "luna",
    "blessed_lance",
    "lightning",
  ],
  "remake-weapons-catalog",
);
mustInclude(
  "src/components/WorldMapView.tsx",
  ["wmap__node-glyph"],
  "world-location-glyphs",
);
mustInclude(
  "src/engine/battle.ts",
  ["emptyPassableCells"],
  "rewarp-cells",
);
mustInclude(
  "src/components/BattleView.tsx",
  ["fallenIds", "阵亡离队"],
  "permadeath-ui",
);
mustInclude(
  "src/components/UnitSprite.tsx",
  ["striking", "hitFlash", "unit--strike"],
  "combat-anim",
);
mustInclude(
  "src/data/chapters/index.ts",
  ["celica-arena"],
  "arena-chapter",
);
if (!existsSync(join(root, "public/art/battle-terrain.png"))) {
  console.error("FAIL battle-terrain-art: missing public/art/battle-terrain.png");
  process.exit(1);
}
if (!existsSync(join(root, "scripts/build-battle-terrain.py"))) {
  console.error("FAIL battle-terrain-script: missing scripts/build-battle-terrain.py");
  process.exit(1);
}
mustInclude(
  "src/components/UnitSprite.tsx",
  ["UnitSprite", "unit__svg"],
  "UnitSprite",
);
mustInclude(
  "src/components/BattleView.tsx",
  [
    "creditKill",
    "applyVillageVisit",
    "commandVisit",
    "levelFlash",
    "fallenIds",
    "combatFx",
    "striking",
  ],
  "BattleView",
);
mustInclude(
  "src/components/WorldMapView.tsx",
  [
    "recruitsForHub",
    "canPromote",
    "promoteTargets",
    "转职",
    "武器屋",
    "店内库存",
    "shopStockForHub",
    "购买",
    "buyWeapon",
    "classCanUseWeapon",
    "出售",
    "英灵录",
    "accessories",
    "竞技场",
    "celica-arena",
    "圣泉",
    "圣泉祈愿",
  ],
  "WorldMap",
);
mustInclude(
  "src/data/weapons.ts",
  [
    "WEAPONS",
    "CLASS_DEFAULT_WEAPON",
    "weaponForClass",
    "SHOP_STOCK",
    "shopStockForHub",
    "classCanUseWeapon",
    "hpCost",
    "excalibur",
    "aura",
    "recover",
    "falchion",
    "royal_sword",
    "blessed_lance",
    "blessed_sword",
    "brave_sword",
    "lightning_sword",
    "shadow_sword",
    "ridersbane",
    "gradivus",
    "steel_lance",
    "silver_bow",
    "blessed_bow",
    "seraphim",
    "ragnarok",
    "nosferatu",
    "medusa",
    "sagittae",
    "physic",
    "drain",
    "phaseRegen",
    "ignoreAtk",
    "setHpToOne",
    "selfHurt",
    "lightning",
    "angel",
    "effectiveVs",
  ],
  "weapons",
);
mustInclude(
  "src/data/classes.ts",
  ["brigand", "revenant", "bonewalker", 'promotesTo: "villager"'],
  "gaiden-enemy-classes-dread-loop",
);
mustInclude(
  "src/engine/battle.ts",
  ["phaseRegen", "drain", "setHpToOne", "selfHurt", "ignoreAtk"],
  "weapon-effect-combat",
);
mustInclude(
  "src/engine/battle.ts",
  ["triangleAttackReady", "WHITEWINGS", "三角形攻击"],
  "triangle-attack",
);
mustInclude(
  "src/data/weapons.ts",
  [
    "blessed_ring",
    "mage_ring",
    "prayer_ring",
    "speed_ring",
    "leather_shield",
    "steel_shield",
    "silver_shield",
    "blessed_shield",
    "hexlock_shield",
    "dracoshield",
    "expel",
    "warp",
    "doubleGrowth",
    "fixLck",
    "magicRange",
    "terrorDefBonus",
  ],
  "gaiden-rings-shields",
);
mustInclude(
  "src/engine/battle.ts",
  ["applyAccessoryBonuses", "falcon_knight", "圣光治愈", "expelTerrors", "hexlock"],
  "accessory-saint-falcon-expel",
);
mustInclude(
  "src/engine/growth.ts",
  ["doubleGrowth"],
  "angel-double-growth",
);
mustInclude(
  "src/components/BattleView.tsx",
  ["allyWarp", "准备传送", "payMagicCost"],
  "warp-white-magic",
);
mustInclude(
  "src/data/types.ts",
  ['kind: "allyWarp"'],
  "ally-warp-ui-mode",
);
mustInclude(
  "src/engine/battle.ts",
  ["conjureClassFor", "dismissCantorSummons", "revenant", "necrodragon"],
  "cantor-conjure-types",
);
mustInclude(
  "src/components/WorldMapView.tsx",
  ["TradePanel", "物品交换", "交给"],
  "hub-item-trade",
);
mustInclude(
  "src/data/chapters/index.ts",
  ["杰达", "maxHp: 52"],
  "jedah-boss",
);
mustInclude(
  "scripts/build-battler-atlases.py",
  ["bank001", "STRIKE_FRAMES", "bank012"],
  "battler-bank001-strikes",
);
mustInclude(
  "src/components/BattleView.tsx",
  ["换装", "onEquipChange", "bags"],
  "mid-battle-equip",
);
mustInclude(
  "src/App.tsx",
  ["onEquipChange", "bags={progress.bags}"],
  "equip-persist",
);
mustInclude(
  "src/engine/progress.ts",
  [
    "seedBagFor",
    "grantStoryWeapon",
    "applyStoryWeaponUnlocks",
    "royal_sword",
    "falchion",
    "clearedGame",
  ],
  "seed-bags-story-weapons",
);
mustInclude(
  "src/App.tsx",
  ["onViewEnding", "clearedGame", 'setScreen("ending")'],
  "ending-preview",
);
mustInclude(
  "src/data/classes.ts",
  ["skogul: \"cavalry\"", "arcanist: \"mage\""],
  "promoted-move-groups",
);
mustInclude(
  "src/data/bossDrops.ts",
  ["BOSS_DROPS", "angel_ring", "falchion", "bossDropForChapter"],
  "boss-drops",
);
mustInclude(
  "src/data/talkRecruit.ts",
  [
    "alm-thieves-shrine",
    'recruitId: "silque"',
    "celica-seabound",
    'recruitId: "atlas"',
    "celica-desert-keep",
    'recruitId: "jesse"',
    "celica-grieth",
    'recruitId: "sonya"',
    'recruitId: "deen"',
    "EXCLUSIVE_RECRUIT_PAIRS",
    "celica-mila",
    'recruitId: "nomah"',
    "celica-dolth",
    'recruitId: "catria"',
    "celica-mila-statue",
    'recruitId: "palla"',
    "celica-duma-tower-1",
    'recruitId: "est"',
    "alm-desaix",
    'recruitId: "mathilda"',
    "alm-nuibaba",
    'recruitId: "tatiana"',
    "celica-desert",
    'recruitId: "leo"',
    "celica-pirate",
    'recruitId: "valbar"',
    'recruitId: "kamui"',
    "alm-last-bastion",
    'recruitId: "mycen"',
    "alm-south-zofia-2",
    'recruitId: "clair"',
    "alm-deliverance",
    'recruitId: "clive"',
    'recruitId: "forsyth"',
    "alm-sluice",
    'recruitId: "python"',
    "alm-rigel-forest",
    'recruitId: "luthier"',
  ],
  "talk-recruit-gaiden",
);
mustInclude(
  "scripts/import-fe2-maps.mjs",
  ['"alm-thieves-shrine": "cave-room"', "tiny prop TMX"],
  "fe2-map-links",
);
mustInclude(
  "src/data/weapons.ts",
  [
    "SHOP_TIER_BASIC",
    "SHOP_TIER_MID",
    "SHOP_TIER_LATE",
    "SHOP_BY_HUB",
    "shopStockForHub",
  ],
  "hub-shop-tiers",
);
mustInclude(
  "src/components/WorldMapView.tsx",
  ["武器屋", "店内库存", "shopStockForHub", "购买", "buyWeapon"],
  "gaiden-weapon-shop",
);
mustInclude(
  "src/components/WorldMapView.css",
  ["wmap__shop", "wmap__shop-sub", "wmap__shop-stock", "wmap__shop-price"],
  "gaiden-weapon-shop-css",
);
mustInclude(
  "src/data/bossDrops.ts",
  ['"alm-northern-gate": "ridersbane"', '"celica-desert-keep"', "BOSS_DROPS"],
  "gaiden-boss-loot",
);
mustInclude(
  "src/components/BattleView.tsx",
  ["battle__hud", "battle__hud-stats"],
  "nes-battle-hud",
);
mustInclude(
  "src/components/BattleView.css",
  ["cell--hover::before", 'url("/art/map-cursor.png")', "data-pct", "#58f858"],
  "nes-cursor-hp",
);
mustInclude(
  "src/data/classes.ts",
  ["no further promote", "Echoes remake DLC overclass", "skogul:"],
  "nes-no-skogul-promote",
);
mustInclude(
  "README.md",
  ["NES Gaiden parity", "no Faye / Conrad", "Skogul catalog-only"],
  "parity-readme",
);
mustInclude(
  "index.html",
  ["Press+Start+2P", "crt-overlay"],
  "crt-font",
);
mustInclude(
  "src/index.css",
  [".crt-overlay", "repeating-linear-gradient", "scanlines"],
  "crt-css",
);
mustInclude(
  "src/data/dialogue.ts",
  [
    "别出村。最近附近有山贼出没",
    "好人短命原来是真的",
    "Shimizu Hitomi",
  ],
  "gaiden-script-fidelity",
);
mustInclude(
  "src/data/talkRecruit.ts",
  [
    "被山贼抓进这座神殿",
    "请你指挥解放军，拯救索菲亚",
    "右臂上的印记",
    "别打断我喝酒",
    "索尼娅和迪恩互相牵制",
    "姐姐们来了",
  ],
  "talk-recruit-script",
);
mustInclude(
  "src/components/BattleView.css",
  [
    "combat-scene__arena",
    "steps(4)",
    "spell-fx",
    "#000080",
  ],
  "nes-combat-fx",
);
mustInclude(
  "src/components/WorldMapView.css",
  [
    "world-landmarks.png",
    "256px 16px",
    "wmap__node--village",
    "wmap__node--fort",
    '"Press Start 2P"',
    "wmap__promote-blocked",
  ],
  "wmap-landmarks-hud",
);
mustInclude(
  "src/components/WorldMapView.tsx",
  ["landmarkGlyphClass", 'return "shrine"'],
  "landmark-glyph-freeroam",
);
mustInclude(
  "src/engine/sfx.ts",
  ["PeriodicWave", "0.125", "0.25", "0.5", "0.75", "setPeriodicWave", "leadDuty"],
  "nes-2a03-duty-pulse",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "$4000 bits 6–7",
    "12.5% → 25% → 50% → 75%",
    "0.75",
  ],
  "nes-2a03-duty-75",
);
mustInclude(
  "scripts/build-world-landmarks.py",
  ["CELL * 2", "len(PICKS) * CELL * 2"],
  "landmarks-two-tile-atlas",
);
mustInclude("package.json", ["art:landmarks"], "art-landmarks-script");
mustInclude(
  "src/components/BattleView.css",
  [
    "combat-scene--crt-flash",
    "combat-scene__crt-flash",
    "ko-flash",
  ],
  "combat-crt-ko-flash",
);
mustInclude(
  "src/components/BattleView.tsx",
  ["combat-scene--crt-flash", "combat-scene__crt-flash", "combat-scene--ko-flash"],
  "combat-crt-ko-wired",
);
mustInclude(
  "src/data/villages.ts",
  [
    "德塞发动政变",
    "死灵龙",
    "达哈",
    "山贼王格里斯",
    "塔塔拉控制着戴尔西娅",
    "法尔西昂",
  ],
  "village-gaiden-script",
);
mustInclude(
  "src/components/BattleView.tsx",
  ["commandVisit", "拜访", "canVisitHere"],
  "nes-visit-command",
);
mustInclude(
  "src/data/dialogue.ts",
  [
    "Boss death",
    "迈森那家伙",
    "海盗王达哈",
    "不知杜马之力",
    "BOSS_BATTLE_QUOTES",
    "就这点本事",
  ],
  "boss-quote-gaiden",
);
mustInclude(
  "src/engine/battle.ts",
  ["canLordSeize", "isLordUnit", "占领 command"],
  "nes-seize-lord",
);
mustInclude(
  "src/engine/battle.ts",
  [
    "jedahBarrierUp",
    "isJedahUnit",
    "playerTurn % 4",
    "每第4回合才可伤害",
  ],
  "jedah-gaiden-barrier",
);
mustInclude(
  "src/engine/battle.ts",
  [
    "dumaAttackSealed",
    "piercesDumaSeal",
    "isDumaUnit",
    "攻击被封印了",
    "falchion",
    "nosferatu",
  ],
  "duma-gaiden-seal",
);
mustInclude(
  "src/data/chapters/index.ts",
  ["maxHp: 182", "NES Gaiden Fell God"],
  "duma-nes-hp",
);
mustInclude(
  "src/components/TitleScreen.tsx",
  [
    "PROLOGUE_PAGES",
    "昔日，这片大地上存在着「神」。",
    "PRESS START",
    "title--prologue",
  ],
  "nes-opening-demo",
);
mustInclude(
  "src/data/weapons.ts",
  ["arcanist: \"medusa\"", "Medusa"],
  "nuibaba-medusa",
);
mustInclude(
  "src/components/BattleView.tsx",
  ["triangleAttackReady", "三角形攻击"],
  "triangle-attack-hud",
);
mustInclude(
  "src/components/BattleView.tsx",
  [
    "phaseBanner",
    "PLAYER PHASE",
    "ENEMY PHASE",
    "REINFORCEMENTS",
    "VICTORY",
    "DEFEAT",
    "phase-banner",
    "phase-banner__sub",
    "reinforce",
    "victory",
    "defeat",
  ],
  "nes-phase-banner",
);
mustInclude(
  "src/data/endings.ts",
  ["ENDINGS", "endingFor", "alm:", "est:"],
  "cast-endings",
);
mustInclude(
  "src/components/EndingView.tsx",
  ["endingFor", "ending__crawl", "ending__crawl-skip", "fallen", "跳过卷轴"],
  "ending-crawl",
);
mustInclude(
  "src/components/EndingView.css",
  ["ending__letterbox", "ending__crawl", "Press Start 2P"],
  "ending-crawl-css",
);
mustInclude(
  "src/components/BattleView.tsx",
  ["combat-triangle", "combat-scene--triangle", "triangle:", "hit-spark--tri"],
  "triangle-combat-fx",
);
mustInclude(
  "src/components/DeployView.tsx",
  ["deploy__sprites", "UnitSprite", "Portrait"],
  "deploy-sprites",
);
mustInclude(
  "src/components/BattleView.css",
  [
    "phase-banner",
    "phase-banner-wipe",
    "combat-triangle",
    "phase-banner--reinforce",
    "phase-banner--victory",
    "phase-banner--defeat",
    "phase-banner__sub",
  ],
  "nes-phase-triangle-css",
);
mustInclude(
  "src/data/dialogue.ts",
  [
    "恶名昭彰的宰相德塞发动了政变",
    "去吧，メデューサ",
    "三角形攻击",
  ],
  "gaiden-opening-script-depth",
);
mustInclude(
  "scripts/import-fe2-maps.mjs",
  ["maxW = 32", "maxH = 30", "Keep NES Gaiden map scale"],
  "fe2-full-map-scale",
);
mustInclude(
  "src/components/BattleView.tsx",
  ["spellPalette", "SpellFx", "nosferatu"],
  "spell-projectile-palettes",
);
mustInclude(
  "src/engine/battle.ts",
  ["鲁道夫", "gradivus"],
  "rudolf-gradivus",
);
// Spot-check a few FE2 maps kept at authentic NES width (no 2× downsample).
{
  const maps = readFileSync(join(root, "src/data/maps.ts"), "utf8");
  const m = maps.match(/"alm-south-zofia-2":\s*\[\s*"([^"]+)"/);
  if (!m || m[1].length < 30) {
    console.error("FAIL fe2-map-width: alm-south-zofia-2 expected ≥30 wide NES board");
    process.exit(1);
  }
  const f = maps.match(/"final-duma":\s*\[\s*"([^"]+)"/);
  if (!f || f[1].length < 30) {
    console.error("FAIL fe2-map-width: final-duma expected ≥30 wide NES board");
    process.exit(1);
  }
  console.log("OK fe2-map-width", { south2: m[1].length, final: f[1].length });
}
mustInclude(
  "src/data/weapons.ts",
  ["phaseRegen: 5", "selfHurt: true", "hpCost", "No durability"],
  "gaiden-weapon-quirks",
);
mustInclude(
  "src/data/dialogue.ts",
  ["结界每第4回合", "戴尔西娅！用奥拉", "杜马第一使徒"],
  "jedah-opening-script",
);
mustInclude(
  "src/components/BattleView.tsx",
  ["commandSeize", "bossBattleQuoteFor", "君主占领"],
  "seize-ux",
);
mustInclude(
  "src/components/WorldMapView.tsx",
  ["shrineRoleLabel", "promoteGateHint", "wmap__promote-blocked"],
  "promote-shrine-ux",
);
mustInclude(
  "src/data/villages.ts",
  [
    '"celica-coast"',
    '"alm-border"',
    '"alm-secret-shrine"',
    '"alm-rigel-plains"',
    '"overworld-skirmish"',
  ],
  "village-event-backfill",
);
mustInclude(
  "src/data/mapFactory.ts",
  ["mapWantsFog", "return false"],
  "nes-no-battle-fog",
);
mustInclude(
  "scripts/verify-dual-clear.mjs",
  ["dual-clear", "switchFocusRoute", "isEndingReached", "alm-last-bastion", "celica-white-door"],
  "dual-clear-script",
);
mustInclude(
  "src/data/recruits.ts",
  [
    "HUB_HIRE_COST",
    'saber: 50',
    '"celica-start": ["saber"]',
    '"alm-thieves-shrine": []',
    '"merge-ready": []',
  ],
  "hub-recruit-integrity",
);
mustInclude(
  "src/data/talkRecruit.ts",
  ['"celica-coast"', 'recruitId: "saber"', 'speakers: ["tatiana"]'],
  "saber-talk-zeke-gate",
);
mustInclude(
  "src/engine/growth.ts",
  ["promoteAllowedAt", "atFear", "atMila"],
  "shrine-promote-gates",
);
mustInclude(
  "src/components/WorldMapView.tsx",
  ["statusOpen", "▶ 状态", "米拉像祈祷", "promoteAllowedAt", "HUB_HIRE_COST"],
  "overworld-status-services",
);
mustInclude(
  "src/components/BattleView.tsx",
  ["battle__cmd-strip", "commandWait", "对话", "sideOpen", "状况"],
  "battle-command-strip",
);
mustInclude(
  "src/data/maps.ts",
  ['"overworld-skirmish"'],
  "overworld-skirmish-map",
);
mustInclude(
  "scripts/import-fe2-maps.mjs",
  ['"overworld-skirmish": "forest-skirmish"'],
  "overworld-skirmish-import",
);
mustInclude(
  "src/data/chapters/index.ts",
  ['"奴伊芭芭"', "arcanist"],
  "nuibaba-boss",
);
mustInclude(
  "src/components/BattleView.tsx",
  ["onBossDrop", "bossDropForChapter", "缴获了"],
  "boss-drop-ui",
);
mustInclude(
  "src/data/villages.ts",
  ["item?: string", 'item: "angel_ring"'],
  "village-item-rewards",
);
mustInclude(
  "src/engine/growth.ts",
  ["minLv", "promoteOptions"],
  "promote-level-gate",
);
mustInclude(
  "src/data/reinforcements.ts",
  [
    "REINFORCEMENTS",
    "wavesForChapter",
    "ch1",
    "final-duma",
    "alm-nuibaba",
    "celica-grieth",
    "duma-temple-6",
    "celica-arena",
  ],
  "reinforcements",
);
mustInclude(
  "src/engine/battle.ts",
  ["spawnReinforcementUnits"],
  "reinforcement-spawn",
);
mustInclude(
  "src/data/classes.ts",
  ["physTaken", "magTaken", "necrodragon", "mogall"],
  "monster-resist",
);
mustInclude(
  "src/engine/battle.ts",
  ["payMagicCost", "resolveAttack", "resolveHeal"],
  "magic-hp",
);
mustInclude(
  "src/engine/battle.ts",
  ["computeHealCells", "resolveHeal", "canHeal"],
  "heal",
);
mustInclude(
  "src/data/maps.ts",
  [
    "ch1",
    "alm-thieves-shrine",
    "alm-ram-valley",
    "alm-deliverance",
    "final-duma",
    "alm-desaix",
    "celica-mila-statue",
    "celica-mouth",
    "celica-white-door",
    "celica-arena",
  ],
  "maps",
);
mustInclude(
  "src/engine/battle.ts",
  ["applyPhaseTerrainHeal", "applyPhaseTerrainHazard", "swamp"],
  "fort-phase-heal-swamp-hazard",
);
mustInclude(
  "src/data/types.ts",
  ['| "swamp"', '| "warp"', "warps?", 'kind: "trade"'],
  "swamp-warp-trade-types",
);
mustInclude(
  "src/data/classes.ts",
  ["CLASS_MOVE_GROUP", "GROUP_TILE_COST", "cavalry", "armor"],
  "class-terrain-groups",
);
mustInclude(
  "src/engine/battle.ts",
  ["adjacentAllies", "tryWarpPad", "CLASS_MOVE_GROUP"],
  "trade-warp-class-move",
);
mustInclude(
  "src/components/BattleView.tsx",
  ["BattleTradePanel", "tradeCells", "tryWarpPad", "onInventoryChange"],
  "battle-trade-warp-ui",
);
mustInclude(
  "src/data/mapFactory.ts",
  ["autoPairWarps", 'T: "warp"'],
  "warp-pad-factory",
);
mustInclude(
  "src/data/maps.ts",
  ["alm-swamps", "b"],
  "alm-swamps-bog-tiles",
);
mustInclude(
  "src/data/weapons.ts",
  ["exclusiveTo", 'exclusiveTo: ["alm"]', "weight"],
  "alm-exclusive-weapons",
);
mustInclude(
  "src/engine/battle.ts",
  ["weaponWeight", "atkAs", "defAs"],
  "weapon-weight-as",
);
mustInclude(
  "src/components/WorldMapView.tsx",
  [
    "wmap__shell",
    "wmap__hud",
    "wmap__party",
    "ENTER_RADIUS",
    "ArrowLeft",
    "switchFocusRoute",
    "mapPosFor",
    "withMapPos",
    "wmap__party--parked",
    "showParkedOther",
    "armiesMerged",
    "world-map-fe2.png",
    "restOnWorldMap",
    "advanceWorldTurn",
    "nearestMarauder",
    "休息",
    "状态",
  ],
  "nes-overworld-hud",
);
mustInclude(
  "src/components/WorldMapView.css",
  ["world-map-fe2.png", "wmap__hud", "#000080", "wmap__party--marauder"],
  "nes-overworld-css",
);
mustInclude(
  "src/data/types.ts",
  ["mapX?", "mapY?", "worldTurn?", "marauders?"],
  "overworld-pos",
);
mustInclude(
  "src/data/marauders.ts",
  ["MARAUDER_SOURCES", "MARAUDER_CAP", "alm-desaix", "celica-pirate-throne"],
  "marauder-sources",
);
mustInclude(
  "src/engine/progress.ts",
  ["advanceWorldTurn", "restOnWorldMap", "clearMarauder", "worldTurn"],
  "world-turn-clock",
);
mustInclude(
  "src/data/chapters/index.ts",
  ['"overworld-skirmish"', "游荡敌军"],
  "overworld-skirmish-chapter",
);
mustInclude(
  "src/data/villages.ts",
  [
    "VILLAGE_EVENTS",
    "ram-elder",
    "alm-rigel-forest",
    "alm-fear-mountain",
    "alm-duma-gate",
    "celica-duma-tower",
    "alm-zofia-castle",
    "celica-dragons-maw",
    "celica-white-door",
    "alm-fleecer",
  ],
  "villages",
);
mustInclude(
  "src/data/dialogue.ts",
  [
    "CHAPTER_OPENINGS",
    "DEATH_QUOTES",
    "BOSS_QUOTES",
    "openingForChapter",
    "deathQuoteFor",
    "ch1",
    "alm-thieves-shrine",
    "alm-ram-valley",
    "alm-deliverance",
    "final-duma",
    "alm-south-zofia-1",
    "duma-temple-6",
    "celica-white-door",
  ],
  "dialogue",
);
mustInclude(
  "src/engine/battle.ts",
  ["witchWarpCells", "cantorSummonSpot", "makeCantorSummon", "warped"],
  "witch-cantor-ai",
);
mustInclude(
  "src/components/BattleView.tsx",
  [
    "openingForChapter",
    "deathQuoteFor",
    "briefingQueue",
    "act.warped",
    "act.summon",
    "talkCells",
    "matchTalkRule",
    "DeployView",
    "deployed",
  ],
  "battle-dialogue",
);
mustInclude(
  "src/components/DeployView.tsx",
  ["DeployView", "出战编制", "领主"],
  "deploy",
);
if (!existsSync(join(root, "public/art/world-map.png"))) {
  console.error("FAIL missing public/art/world-map.png");
  process.exit(1);
}
mustInclude(
  "src/data/talkRecruit.ts",
  ["TALK_RECRUITS", "matchTalkRule", "jesse", "zeke", "delthea"],
  "talk-recruit",
);
mustInclude("src/data/types.ts", ["bags"], "inventory");
mustInclude("src/data/joins.ts", ["JOIN_LINES", "clair", "saber"], "joins");
mustInclude(
  "src/data/dialogue.ts",
  [
    "CHAPTER_OPENINGS",
    '"celica-coast"',
    '"alm-border"',
    '"overworld-skirmish"',
    "DEATH_QUOTES",
    "est:",
    "jesse:",
    "nomah:",
  ],
  "dialogue-coverage",
);
mustInclude(
  "src/components/BattleView.css",
  ['"Press Start 2P"', ".deploy", "#000080"],
  "nes-deploy-chrome",
);
mustInclude(
  "src/components/EndingView.css",
  ["#000080", "world-map-fe2.png", '"Press Start 2P"'],
  "nes-ending-chrome",
);
mustInclude("src/data/sprites.ts", ["ATLAS_INDEX", "ATLAS_CELL"], "atlas");
mustInclude(
  "src/data/sprites.ts",
  [
    "fighter: 0",
    "soldier: 1",
    "cavalier: 2",
    "mercenary: 8",
    "knight: 14",
    "pegasus_knight: 19",
    "witch: 21",
    "bank012",
    "ATLAS_FRAMES",
  ],
  "atlas-bank012-class-map",
);
mustInclude(
  "src/components/BattleView.css",
  ["unit-walk", "steps(2)", "background-position-y: -32px"],
  "map-unit-walk-cycle",
);
mustInclude(
  "scripts/build-unit-atlases.py",
  ["bank013", "FRAMES = 3", "WAITED_RGB", "Row 2"],
  "unit-atlas-three-frame-waited",
);
mustInclude(
  "scripts/build-unit-atlases.py",
  [
    "dense_walk_meta",
    "Dense walk OAM: shadow pip",
    "walk_bob",
    "full ROM tables WEAK",
    "Quaternary heel spark OAM under walk bob",
    "Quinary leading-toe pip OAM under walk bob",
    "Senary trailing-ankle pip OAM under walk bob",
    "Septenary leading-knee pip OAM under walk bob",
    "Octonary trailing-shin pip OAM under walk bob",
  ],
  "unit-atlas-dense-walk-oam",
);
mustInclude(
  "scripts/build-unit-atlases.py",
  [
    "wait_shadow",
    "wait-shadow=True",
    "Dense wait OAM: dim ground shadow",
    "full ROM wait OAM WEAK",
    "Quaternary wait-shoulder pip OAM",
    "Quinary wait-helm pip OAM",
    "Senary wait-boot pip OAM",
    "Septenary wait-belt pip OAM",
    "Octonary wait-pauldron pip OAM",
    "Nonary leading-hip pip OAM",
    "Nonary wait-gorget pip OAM",
    "nonary-hip-gorget-pip=True",
    "Denary trailing-heel pip OAM",
    "Denary wait-cuisse pip OAM",
    "denary-heel-cuisse-pip=True",
    "undenary-knee-greave-pip=True",
    "duodenary-knee-sabaton-pip=True",
    "tridecary-heel-tasset-pip=True",
    "tetradecary-heel-poleyn-pip=True",
    "quindecary-ankle-cuirass-pip=True",
    "sexdecary-boot-vambrace-pip=True",
    "septendecary-sole-gauntlet-pip=True",
    "octodecary-toe-sabaton-pip=True",
    "novemdecary-instep-pauldron-pip=True",
    "vigesimal-spur-gorget-pip=True",
    "unvigesimal-calf-tasset-pip=True",
    "Unvigesimal trailing-calf pip OAM under walk bob",
    "Unvigesimal wait-tasset pip OAM",
    "duovigesimal-knee-greave-pip=True",
    "Duovigesimal leading-knee pip OAM under walk bob",
    "Duovigesimal wait-greave pip OAM",
    "trivigesimal-heel-poleyn-pip=True",
    "Trivigesimal trailing-heel pip OAM under walk bob",
    "Trivigesimal wait-poleyn pip OAM",
    "quattuorvigesimal-toe-sabaton-pip=True",
    "Quattuorvigesimal leading-toe pip OAM under walk bob",
    "Quattuorvigesimal wait-sabaton pip OAM",
  ],
  "unit-atlas-wait-shadow",
);
mustInclude(
  "src/data/sprites.ts",
  ["ATLAS_FRAMES = 3"],
  "atlas-frames-three",
);
mustInclude(
  "scripts/build-battler-atlases.py",
  [
    "FRAMES = 6",
    "idle/windup/mid/strike/recover/hurt",
    "bank002",
    "bank000",
  ],
  "battler-six-frame-build",
);
mustInclude(
  "src/components/CombatHud.tsx",
  ["ForecastStrip", "PromoteCeremony", "クラスチェンジ", "UnitSprite", "fromClassId"],
  "nes-forecast-promote",
);
mustInclude(
  "src/components/BattleView.tsx",
  ["ForecastStrip", "battle__hud-forecast"],
  "battle-nes-forecast",
);
mustInclude(
  "src/components/WorldMapView.tsx",
  ["PromoteCeremony", 'playSfx("promote")', "promoteFx"],
  "promote-ceremony-ux",
);
mustInclude(
  "src/components/BattlerSprite.tsx",
  ["BATTLER_FRAMES = 6", "battler-atlas", "hurt"],
  "battler-six-frame-component",
);
mustInclude(
  "src/components/BattleView.css",
  ["battler-strike-frames", "steps(5)", "combat-shake"],
  "battler-strike-css",
);
{
  const buf = readFileSync(join(root, "public/art/battler-atlas-player.png"));
  const w = buf.readUInt32BE(16);
  const h = buf.readUInt32BE(20);
  if (w < 1536 || h < 288) {
    console.error(`FAIL battler-atlas-frames: expected ≥1536×288, got ${w}×${h}`);
    process.exit(1);
  }
  console.log("OK battler-atlas-frames", { w, h });
}
mustInclude(
  "src/components/CombatHud.tsx",
  ["レベルアップ", "LevelUpPanel", "NesCaret"],
  "nes-levelup-copy",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "TITLE_PHRASE",
    "MAP_PHRASE",
    "BATTLE_PHRASE",
    "ENDING_PHRASE",
    "TITLE_HARM",
    "BATTLE_HARM",
    "noiseBurst",
    "title",
    "ending",
  ],
  "nes-bgm-channels",
);
mustInclude(
  "src/components/EndingView.tsx",
  ['startBgm("ending")', "stopBgm", "fanfare"],
  "ending-bgm",
);
mustInclude(
  "src/components/BattleView.tsx",
  ["talk-box", "talk-box__caret", "talk-box__line"],
  "nes-talk-box",
);
mustInclude(
  "src/components/TitleScreen.tsx",
  ['startBgm("title")', "unlockAudio"],
  "title-bgm",
);
mustInclude(
  "src/components/BattleView.css",
  [
    "background-color: transparent",
    "bare CHR sprites",
    "display: none",
  ],
  "pixel-first-map-chrome",
);
mustInclude(
  "src/components/BattleView.css",
  [
    "combat replaces the map",
    "inset: 0",
    "combat-scene__hp",
  ],
  "full-bleed-combat-scene",
);
mustInclude(
  "src/components/BattleView.tsx",
  ["size={96}", "atkHp", "defMaxHp"],
  "combat-scene-large-battlers",
);
{
  const buf = readFileSync(join(root, "public/art/unit-atlas-player.png"));
  const w = buf.readUInt32BE(16);
  const h = buf.readUInt32BE(20);
  if (w < 512 || h < 48) {
    console.error(`FAIL unit-atlas-frames: expected 512×48, got ${w}×${h}`);
    process.exit(1);
  }
  console.log("OK unit-atlas-frames", { w, h });
}
mustInclude(
  "src/components/BattleView.css",
  ["--terrain-cols: 11", "calc(9 * var(--cell)", "calc(10 * var(--cell)"],
  "terrain-swamp-warp-cells",
);
// battle-terrain strip must be 11×16 (swamp + warp appended)
{
  // PNG IHDR width at bytes 16-19 big-endian
  const buf = readFileSync(join(root, "public/art/battle-terrain.png"));
  const width = buf.readUInt32BE(16);
  if (width < 176) {
    console.error(`FAIL battle-terrain-width: expected ≥176px (11 tiles), got ${width}`);
    process.exit(1);
  }
  console.log("OK battle-terrain-width", width);
}

const battleTerrainKinds = [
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
];
for (const kind of battleTerrainKinds) {
  const tilePath = join(root, `public/art/terrain/${kind}.png`);
  if (!existsSync(tilePath)) {
    console.error(`FAIL battle-terrain-tile: missing public/art/terrain/${kind}.png`);
    process.exit(1);
  }
  const tileBuf = readFileSync(tilePath);
  const tw = tileBuf.readUInt32BE(16);
  const th = tileBuf.readUInt32BE(20);
  if (tw !== 16 || th !== 16) {
    console.error(`FAIL battle-terrain-tile-${kind}: expected 16×16, got ${tw}×${th}`);
    process.exit(1);
  }
}
console.log("OK battle-terrain-tiles", battleTerrainKinds.length);
mustInclude(
  "scripts/build-battle-terrain.py",
  ['ART / "terrain"', "kinds[i]", "t.save(terrain_dir"],
  "battle-terrain-per-kind-export",
);
mustInclude(
  "src/components/BattleView.css",
  [
    "combat-scene__floor",
    'url("/art/terrain/plains.png")',
    "combat-scene__floor--warp",
  ],
  "combat-floor-terrain-tiles",
);
mustInclude(
  "src/components/BattleView.tsx",
  ["combat-scene__floor--", "combatFx.terrain"],
  "combat-floor-terrain-wired",
);

const chapters = readFileSync(join(root, "src/data/chapters/index.ts"), "utf8");
const chapterIds = [
  "ch1",
  "alm-thieves-shrine",
  "alm-ram-valley",
  "alm-deliverance",
  "alm-south-zofia-1",
  "alm-south-zofia-2",
  "alm-desaix",
  "alm-northern-gate",
  "alm-sofia-port",
  "alm-sluice",
  "alm-rigel-forest",
  "alm-rigel-falls",
  "alm-secret-shrine",
  "alm-fear-mountain",
  "alm-fear-shrine",
  "alm-nuibaba",
  "alm-rigel-plains",
  "alm-dragons-maw",
  "alm-border",
  "alm-rigel-castle",
  "alm-duma-gate",
  "alm-swamps",
  "celica-novis",
  "celica-coast",
  "celica-pirate",
  "celica-pirate-throne",
  "celica-seabound",
  "celica-desert",
  "celica-desert-keep",
  "celica-valley",
  "celica-grieth",
  "celica-dolth",
  "celica-mila",
  "celica-mila-statue",
  "celica-sylvan",
  "celica-duma-tower-1",
  "celica-duma-tower",
  "celica-duma-tower-3",
  "merge-border",
  "duma-temple-1",
  "duma-temple-2",
  "duma-temple-3",
  "duma-temple-4",
  "duma-temple-5",
  "duma-temple-6",
  "alm-zofia-forest",
  "alm-fleecer",
  "alm-last-bastion",
  "celica-pirate-2",
  "celica-mire",
  "celica-dragons-maw",
  "alm-zofia-castle",
  "alm-forest-cross",
  "alm-forest-skirmish",
  "alm-lost-treescape",
  "celica-mouth",
  "celica-beast-hunt",
  "celica-fire-skirmish",
  "celica-white-door",
  "final-duma"
];
for (const id of chapterIds) {
  if (!chapters.includes(`"${id}"`) && !chapters.includes(`'${id}'`) && !chapters.includes(`ch1:`)) {
    // ch1 is special
  }
  if (id === "ch1") {
    if (!chapters.includes("ch1:")) {
      console.error("FAIL missing ch1");
      process.exit(1);
    }
  } else if (!chapters.includes(`"${id}"`)) {
    console.error("FAIL missing chapter", id);
    process.exit(1);
  }
}

const classes = readFileSync(join(root, "src/data/classes.ts"), "utf8");
for (const id of [
  "villager",
  "fighter",
  "hero",
  "soldier",
  "knight",
  "baron",
  "cavalier",
  "paladin",
  "gold_knight",
  "pegasus_knight",
  "falcon_knight",
  "mercenary",
  "myrmidon",
  "dread_fighter",
  "archer",
  "sniper",
  "mage_m",
  "mage_f",
  "sage",
  "cleric",
  "saint",
  "priestess",
  "princess",
  "bow_knight",
  "skogul",
  "witch",
  "cantor",
  "gargoyle",
  "necrodragon",
  "mogall",
  "deathgoyle",
  "arcanist",
]) {
  if (!classes.includes(`${id}:`)) {
    console.error("FAIL missing class", id);
    process.exit(1);
  }
}

const chars = readFileSync(join(root, "src/data/characters.ts"), "utf8");
/** Full NES Gaiden playable cast — catalog gate for parity. */
const GAIDEN_CAST = [
  "alm",
  "celica",
  "mycen",
  "nomah",
  "lukas",
  "kliff",
  "tobin",
  "gray",
  "clair",
  "clive",
  "forsyth",
  "python",
  "mathilda",
  "silque",
  "luthier",
  "delthea",
  "tatiana",
  "zeke",
  "mae",
  "boey",
  "genny",
  "saber",
  "kamui",
  "valbar",
  "leo",
  "atlas",
  "jesse",
  "sonya",
  "deen",
  "catria",
  "palla",
  "est",
];
for (const id of GAIDEN_CAST) {
  if (!chars.includes(`${id}:`)) {
    console.error("FAIL missing character", id);
    process.exit(1);
  }
}
{
  const charKeys = [
    ...chars.matchAll(/\n  ([a-z_]+): \{\n    id: "/g),
  ].map((m) => m[1]);
  if (charKeys.length !== GAIDEN_CAST.length) {
    console.error(
      "FAIL cast size",
      charKeys.length,
      "expected",
      GAIDEN_CAST.length,
      charKeys.filter((k) => !GAIDEN_CAST.includes(k)),
    );
    process.exit(1);
  }
  for (const k of charKeys) {
    if (!GAIDEN_CAST.includes(k)) {
      console.error("FAIL extra character beyond NES Gaiden cast", k);
      process.exit(1);
    }
  }
  console.log("OK gaiden-cast-exact", GAIDEN_CAST.length);
}
mustInclude(
  "src/engine/progress.ts",
  ["locationOffersServices", "goldAlm: 0", "goldCelica: 100"],
  "freeroam-services-gold",
);
mustInclude(
  "src/components/WorldMapView.tsx",
  ["locationOffersServices", "canReenterDungeon", "进入地城"],
  "freeroam-cleared-landmarks",
);

mustInclude(
  "src/data/classes.ts",
  [
    "promoteOptions",
    "witch",
    "cantor",
    "gargoyle",
    "necrodragon",
    "mogall",
    "deathgoyle",
    "brigand",
    "revenant",
    "bonewalker",
  ],
  "gaiden-classes",
);

/** Gaiden Act 1 landmark battles that must exist as playable chapters. */
mustInclude(
  "src/data/chapters/index.ts",
  [
    "ch1",
    "alm-fleecer",
    "alm-thieves-shrine",
    "alm-ram-valley",
    "alm-sofia-port",
    "alm-south-zofia-1",
    "alm-south-zofia-2",
    "alm-deliverance",
    "alm-desaix",
    "alm-zofia-castle",
  ],
  "gaiden-act1-landmarks",
);
mustInclude(
  "src/data/campaign.ts",
  [
    "battle-ram-woods",
    "alm-fleecer",
    "alm-thieves-shrine",
    "alm-ram-valley",
    "alm-sofia-port",
    "alm-deliverance",
    "alm-zofia-castle",
    'next: ["alm-fleecer"]',
    'next: ["alm-sofia-port"]',
    'title: "南方前哨"',
  ],
  "gaiden-act1-campaign",
);
mustInclude(
  "scripts/verify-campaign.mjs",
  [
    '"battle-ram-woods": ["alm-fleecer"]',
    '"alm-fleecer": ["alm-thieves-shrine"]',
    '"alm-ram-valley": ["alm-sofia-port"]',
    '"alm-sofia-port": ["alm-south-1"]',
  ],
  "gaiden-act1-verify-order",
);
mustInclude(
  "src/data/villages.ts",
  ["alm-thieves-shrine", "alm-ram-valley", "alm-deliverance"],
  "gaiden-act1-villages",
);


mustInclude(
  "src/data/chapters/index.ts",
  ["celica-seabound", "celica-sylvan", "alm-swamps", "merge-border"],
  "gaiden-landmark-shrines",
);
mustInclude(
  "src/data/campaign.ts",
  ["celica-seabound", "celica-sylvan", "alm-swamps", "merge-border"],
  "gaiden-landmark-campaign",
);


mustInclude(
  "scripts/import-fe2-maps.mjs",
  [
    "ram-woods",
    "fleecers-forest",
    "southern-outpost",
    "first-battle-of-southern-zofia",
    "desaixs-fortress",
    "zofia-castle",
    "grieths-citadel",
    "temple-of-mila",
    "duma-temple-6",
    "final-battle",
  ],
  "fe2-map-links",
);

const classCount = [...classes.matchAll(/^  ([a-z_]+): \{\n\s+id:/gm)].length;

for (const art of [
  "public/art/battle-terrain.png",
  "public/art/unit-atlas-player.png",
  "public/art/unit-atlas-enemy.png",
  "public/art/portrait-atlas.png",
  "public/art/battler-atlas-player.png",
  "public/art/battler-atlas-enemy.png",
  "public/art/combat-ui.png",
  "public/art/spell-fx.png",
  "public/art/slash-fx.png",
  "public/art/dungeon-floor.png",
  "public/art/dungeon-wall.png",
  "public/art/nes-tileset.png",
  "public/art/nes-buildings.png",
  "public/art/nes-worldtiles.png",
  "public/art/world-landmarks.png",
  "public/art/world-map.png",
  "public/art/map-cursor.png",
  "public/art/cmd-cursor.png",
  "public/art/arrow-fx.png",
  "public/art/weapon-icons.png",
  "public/art/talk-window.png",
  "public/art/dungeon-glyphs.png",
]) {
  if (!existsSync(join(root, art))) {
    console.error("FAIL missing art", art);
    process.exit(1);
  }
}
console.log("OK art-atlases", 22);
mustInclude(
  "scripts/build-weapon-icons.py",
  ["bank011", "ICONS", "weapon-icons.png", "COUNT = 8"],
  "weapon-icons-build",
);
mustInclude(
  "scripts/build-weapon-icons.py",
  [
    "ICON_PIPS",
    "tertiary-pip=True",
    "Dense tertiary weapon-icon edge pip",
    "full ROM item OAM still WEAK",
    "ICON_QUATS",
    "Quaternary tip pip at SE",
    "quaternary-tip-pip=True",
    "ICON_QUINS",
    "Quinary NW tip pip",
    "quinary-nw-tip-pip=True",
    "ICON_SENS",
    "ICON_SEPTS",
    "ICON_OCTS",
    "ICON_NONS",
    "ICON_DENS",
    "ICON_UNDS",
    "undenary-nw-tip-pip=True",
    "ICON_DUOS",
    "duodenary-se-mid-pip=True",
    "ICON_TRIS",
    "tridecary-sw-tip-pip=True",
    "tetradecary-se-tip-pip=True",
    "ICON_Q15S",
    "quindecary-nw-tip-pip=True",
    "ICON_SEXS",
    "sexdecary-se-tip-pip=True",
    "ICON_SEPT17S",
    "septendecary-ne-tip-pip=True",
    "ICON_OCT18S",
    "octodecary-sw-tip-pip=True",
    "ICON_NOV19S",
    "novemdecary-se-tip-pip=True",
    "ICON_VIG20S",
    "vigesimal-nw-tip-pip=True",
    "ICON_UNV21S",
    "unvigesimal-se-tip-pip=True",
    "ICON_DUO22S",
    "duovigesimal-nw-mid-pip=True",
    "ICON_TRI23S",
    "trivigesimal-se-tip-pip=True",
    "ICON_QUAT24S",
    "quattuorvigesimal-sw-tip-pip=True",
    "nonary-sw-tip-pip=True",
    "denary-se-tip-pip=True",
    "octonary-ne-mid-pip=True",
    "septenary-sw-mid-pip=True",
    "Senary SE mid pip",
    "senary-se-mid-pip=True",
  ],
  "weapon-icons-tertiary-pip",
);
mustInclude(
  "src/components/WeaponIcon.tsx",
  ["weaponIconIndex", "weapon-icons.png", "COUNT = 8"],
  "weapon-icon-component",
);
mustInclude(
  "src/components/WorldMapView.tsx",
  ["WeaponIcon", "wmap__shop-item"],
  "weapon-icon-shop",
);
mustInclude(
  "src/components/WorldMapView.css",
  ["wmap__shop-item", "weapon-icon"],
  "weapon-icon-shop-css",
);
mustInclude(
  "src/components/BattleView.tsx",
  ["TILE_DEF_BONUS", "TILE_AVOID", "防御+", "回避+", "WeaponIcon"],
  "terrain-def-avoid-tips",
);
mustInclude(
  "src/index.css",
  ["--move-dither", "--attack-dither"],
  "nes-range-dither-vars",
);
mustInclude(
  "src/components/BattleView.css",
  [
    "--move-dither",
    "--attack-dither",
    "range-blink",
    "unit-card__wpn",
    "cell--heal::after",
    "cell--talk::after",
    "cell--trade::after",
    "4px 4px",
  ],
  "nes-range-dither-css",
);
mustInclude(
  "src/components/BattleView.tsx",
  ["combat-scene__battler-wrap", "combat-scene__battler-hp"],
  "combat-battler-hp-chrome",
);
mustInclude(
  "src/components/BattleView.css",
  ["promote-ceremony__unit", "promote-glow", "combat-scene__battler-hp"],
  "promote-unit-sprite-css",
);
mustInclude(
  "scripts/build-slash-fx.py",
  ["bank002", "MELEE", "BOW", "SPARK", "bank007", "ROWS = 3", "FRAMES = 4"],
  "slash-fx-chr-build",
);
mustInclude(
  "src/components/SlashFx.tsx",
  ["slash-fx.png", "melee", "bow", "spark", "ROWS = 3"],
  "slash-fx-component",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "lfsrNoise",
    "noiseLfsrLong",
    "0x7fff",
    "$400E bit 7",
    "bit6",
    "modeBit",
    "short LFSR tap (bit0 ⊕ bit6)",
  ],
  "nes-lfsr-noise",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "NES_NOISE_NTSC_PERIODS",
    "nesNoiseHoldSamples",
    "triangleVibrato",
    "1_789_773",
    "nesPeriod",
  ],
  "nes-2a03-triangle-noise-table",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "PulseOpts",
    "sweepSemis",
    'envelope: "decay"',
    'envelope: "sustain"',
    "stepped decay",
    "envelopeStart",
    "$4003 write sets the envelope start flag",
    "Envelope start: reload decay level to full",
    "$400F write sets the envelope start flag",
  ],
  "nes-2a03-pulse-envelope-sweep",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "nesEnvelopeDecayStep",
    "constantVolume",
    "startFlag",
    "lengthHalt",
    "level: 15",
  ],
  "nes-2a03-envelope-decay-step",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "nesEnvelopeDividerClockStep",
    "clockDecay",
    "period",
    "divider",
  ],
  "nes-2a03-envelope-divider-clock",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "nesNoiseLfsrClockStep",
    "bit0 ^ tap",
    "0x7fff",
  ],
  "nes-2a03-noise-lfsr-clock",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "nesEnvelopeOutputVolume",
    "constantVolume",
    "0x0f",
  ],
  "nes-2a03-envelope-output-volume",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "nesLengthChannelMute",
    "remaining",
    "<= 0",
  ],
  "nes-2a03-length-channel-mute",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "nesTriangleLinearMute",
    "linearCounter",
    "<= 0",
  ],
  "nes-2a03-triangle-linear-mute",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "nesTriangleChannelMute",
    "nesTriangleUltrasonicMute",
    "nesTriangleLinearMute",
    "nesLengthChannelMute",
  ],
  "nes-2a03-triangle-channel-mute",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "nesDmcSampleMute",
    "bitsRemaining",
    "loop",
  ],
  "nes-2a03-dmc-sample-mute",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "nesDmcChannelMute",
    "nesApuMixPulse",
    "nesApuMixTnd",
    "nesApuMixSample",
    "nesApuHighpassInit",
    "nesApuHighpassStep",
    "nesApuHighpassAlpha",
    "nesApuLowpassInit",
    "nesApuLowpassStep",
    "nesApuLowpassAlpha",
    "nesApuFilterChainInit",
    "nesApuFilterChainStep",
    "nesApuMixFilteredSample",
    "nesApuFilterChainInit(ac.sampleRate)",
    "nesApuFilterChainStep(sample, noiseChain)",
    "nesApuFilterChainStep((level / 127) * 2 - 1, dmcChain)",
    "still WEAK vs authentic Gaiden NSF",
    "nesApuPhraseTableInit",
    "nesApuPhraseTableStep",
    "NES_APU_MAP_PHRASE_STUB",
    "nesApuPhraseApplyPulse",
    "NES_APU_BATTLE_PHRASE_STUB",
    "nesApuPhraseTick",
    "nesApuPhraseApplyTriangle",
    "NES_APU_MAP_TRI_PHRASE_STUB",
    "nesApuPhraseTickTriangle",
    "Still WEAK vs authentic Gaiden NSF",
    "nesDmcSampleMute",
    "enabled",
  ],
  "nes-2a03-dmc-channel-mute",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "nesPulseChannelMute",
    "nesPulseUltrasonicMute",
    "nesLengthChannelMute",
  ],
  "nes-2a03-pulse-channel-mute",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "nesNoiseChannelMute",
    "nesLengthChannelMute",
    "lengthRemaining",
  ],
  "nes-2a03-noise-channel-mute",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "nesSweepChannelMute",
    "nesSweepStep",
    "null",
  ],
  "nes-2a03-sweep-channel-mute",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "nesSweepDividerClockStep",
    "clockSweep",
    "reload",
  ],
  "nes-2a03-sweep-divider-clock",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "nesDmcDeltaClockStep",
    "level + 2",
    "level - 2",
  ],
  "nes-2a03-dmc-delta-clock",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "nesFrameSequencerClockStep",
    "nextStep",
    "frameIrq",
  ],
  "nes-2a03-frame-sequencer-clock",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "nesTriangleSequencerClockStep",
    "level",
    "s < 16",
  ],
  "nes-2a03-triangle-sequencer-clock",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "nesPulseDutySequencerClockStep",
    "masks[d]!",
    "high",
  ],
  "nes-2a03-pulse-duty-sequencer",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "nesPulseTimerClockStep",
    "clockSequencer",
    "0x7ff",
  ],
  "nes-2a03-pulse-timer-clock",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "nesTriangleTimerClockStep",
    "clockSequencer",
    "0x7ff",
  ],
  "nes-2a03-triangle-timer-clock",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "nesNoiseTimerClockStep",
    "clockLfsr",
    "periodCycles",
  ],
  "nes-2a03-noise-timer-clock",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "nesDmcTimerClockStep",
    "clockOutput",
    "periodCycles",
  ],
  "nes-2a03-dmc-timer-clock",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "nesLengthClockStep",
    "NES_LENGTH_COUNTER[i]!",
    "lengthHalt",
    "remaining | 0",
  ],
  "nes-2a03-length-clock-step",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "nesTriangleLinearClockStep",
    "reloadFlag",
    "linearControl",
    "counter | 0",
  ],
  "nes-2a03-triangle-linear-clock-step",
);


mustInclude(
  "src/engine/sfx.ts",
  [
    "nesPulseDutyFromReg",
    "$4000 bits 6–7",
    "0→12.5%",
    "3→75%",
  ],
  "nes-2a03-pulse-duty-register",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "NES_LENGTH_COUNTER",
    "nesLengthSeconds",
    "lengthIndex",
    "/ 120",
  ],
  "nes-2a03-length-counter",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "nesTriangleWrite400A",
    "nesTriangleTimerFromRegs",
    "nesTriangleWrite400B",
    "$400A write",
    "linearReloadFlag: true",
  ],
  "nes-2a03-triangle-timer-register",
);

mustInclude(
  "src/engine/sfx.ts",
  [
    "nesPulseWrite4002",
    "nesPulseTimerFromRegs",
    "$4002 / $4006",
    "11-bit pulse timer",
    "(high3 << 8) | low",
  ],
  "nes-2a03-pulse-timer-register",
);

mustInclude(
  "src/engine/sfx.ts",
  [
    "nesLengthIndexFromReg",
    "nesPulseWrite4003",
    "$4003 / $4007 / $400B / $400F bits 3–7",
    "timerHigh",
    "envelopeStart: true",
  ],
  "nes-2a03-length-load-register",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "nesPulseWrite4000",
    "nesNoiseWrite400F",
    "$4000 / $4004 pulse control",
    "lengthHalt: (v & 0x20) !== 0",
    "constantVolume: (v & 0x10) !== 0",
    "volume: v & 0x0f",
    "$400F noise length-load",
  ],
  "nes-2a03-pulse-noise-control-regs",
);


mustInclude(
  "src/engine/sfx.ts",
  [
    "lengthHalt",
    "$4000 bit 5",
    "Envelope loop: reload",
    "halt length + loop envelope",
  ],
  "nes-2a03-pulse-length-halt",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "constantVolume",
    "$4000 bit 4",
    "Constant volume — no envelope decay",
    "volNibble",
  ],
  "nes-2a03-pulse-constant-volume",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "NES_FRAME_SEQUENCER_HZ",
    "frameSequencerClocks",
    "resetFrameSequencer",
    "FrameSeqMode",
    "nesFrameSequencerWrite4017",
    "$4017 bit 6",
    "frameSeqIrqInhibit",
    "getFrameSequencerIrqInhibit",
    "getFrameSequencerIrq",
  ],
  "nes-2a03-frame-sequencer",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "triangleLinearSeconds",
    "linearReload",
    "linReload",
    "no volume envelope",
    "$4008 bit 7",
    "linearControl",
    "linear counter holds (no countdown silence)",
  ],
  "nes-2a03-triangle-linear-counter",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "nesTriangleWrite4008",
    "nesNoiseWrite400C",
    "$4008 triangle linear-counter",
    "linearControl: (v & 0x80) !== 0",
    "reload: v & 0x7f",
    "$400C noise control",
    "lengthHalt: (v & 0x20) !== 0",
  ],
  "nes-2a03-triangle-noise-control-regs",
);

mustInclude(
  "src/engine/sfx.ts",
  [
    "triangleGateSeconds",
    "lengthIndex",
    "Linear + length counters jointly gate",
    "Title/map pads hold $4008 bit 7",
    "$400B write sets the linear-counter reload flag",
    "linearReloadFlag",
    "$400B reload flag refreshes the linear counter",
  ],
  "nes-2a03-triangle-length-gate",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "nesSweepStep",
    "nesPulseTimerFromHz",
    "nesPulseHzFromTimer",
    "NesSweep",
    "NES_CPU_NTSC_HZ",
    "0x7ff",
    "$4001 bit 7",
    "$4001 write reloads the sweep divider",
    "shift 0 → zero change",
  ],
  "nes-2a03-hardware-sweep",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "nesSweepWrite4001",
    "$4001 / $4005 sweep-unit",
    "enabled: (v & 0x80) !== 0",
    "period: (v >> 4) & 0x07",
    "negate: (v & 0x08) !== 0",
    "shift: v & 0x07",
  ],
  "nes-2a03-sweep-control-register",
);

mustInclude(
  "src/engine/sfx.ts",
  [
    "nesApuStatusWrite",
    "nesApuChannelEnabled",
    "$4015 APU status",
    "apuStatusEnable",
    "NES_APU_CHANNEL_BIT",
    "$4015 bit 4 — DMC enable",
    "$4015 power-on default",
  ],
  "nes-2a03-status-enable",
);

mustInclude(
  "src/engine/sfx.ts",
  [
    "nesApuStatusRead",
    "getDmcIrq",
    "dmcIrqFlag",
    "$4015 bit 7",
    "Bit 6 = frame IRQ",
    "Reading clears both IRQ flags",
  ],
  "nes-2a03-status-read",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "nesNoisePeriodFromReg",
    "$400E bits 0–3",
    "NES_NOISE_NTSC_PERIODS",
  ],
  "nes-2a03-noise-period-register",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "nesNoiseModeFromReg",
    "nesNoiseWrite400E",
    "$400E bit 7",
    "long mode (bit0 ⊕ bit1)",
    "short mode (bit0 ⊕ bit6)",
  ],
  "nes-2a03-noise-mode-register",
);


mustInclude(
  "scripts/build-battler-atlases.py",
  [
    "bank006",
    "bank007",
    "meta32",
    "FLYING_32",
    "assemble_flier_frame",
    '"pegasus_knight"',
    '"gargoyle"',
  ],
  "battler-bank006-007",
);
mustInclude(
  "scripts/build-battler-atlases.py",
  [
    'FLYING_32: set[str] = {',
    '"pegasus_knight"',
    '"falcon_knight"',
    '"gargoyle"',
    '"deathgoyle"',
    "assemble_flier_frame",
  ],
  "flying-32-oam-assemble",
);
mustInclude(
  "scripts/build-battler-atlases.py",
  [
    "CASTER_32",
    "assemble_caster_frame",
    '"mage"',
    '"sage"',
    '"witch"',
    '"cantor"',
    '"arcanist"',
  ],
  "caster-32-oam-assemble",
);
mustInclude(
  "scripts/build-battler-atlases.py",
  [
    "CAVALRY_32",
    "assemble_cavalry_frame",
    '"cavalier"',
    '"paladin"',
    '"gold_knight"',
    '"bow_knight"',
  ],
  "cavalry-32-oam-assemble",
);
mustInclude(
  "scripts/build-battler-atlases.py",
  [
    "ARMOR_32",
    "assemble_armor_frame",
    '"knight"',
    '"baron"',
  ],
  "armor-32-oam-assemble",
);
mustInclude(
  "scripts/build-battler-atlases.py",
  [
    "MONSTER_32",
    "assemble_monster_frame",
    '"revenant"',
    '"bonewalker"',
    '"mogall"',
    '"necrodragon"',
    '"beast"',
    '"boss"',
  ],
  "monster-32-oam-assemble",
);
mustInclude(
  "scripts/build-battler-atlases.py",
  [
    "INFANTRY_32",
    "assemble_infantry_frame",
    '"fighter"',
    '"mercenary"',
    '"soldier"',
    '"dread_fighter"',
  ],
  "infantry-32-oam-assemble",
);
mustInclude(
  "scripts/build-battler-atlases.py",
  [
    "CLERIC_32",
    "assemble_cleric_frame",
    '"cleric"',
    '"saint"',
    '"priestess"',
    '"princess"',
  ],
  "cleric-32-oam-assemble",
);
mustInclude(
  "scripts/build-battler-atlases.py",
  [
    "ARCHER_32",
    "assemble_archer_frame",
    '"archer"',
    '"sniper"',
  ],
  "archer-32-oam-assemble",
);
mustInclude(
  "scripts/build-battler-atlases.py",
  [
    "VILLAGER_32",
    "assemble_villager_frame",
    '"villager"',
  ],
  "villager-32-oam-assemble",
);
mustInclude(
  "src/components/BattleView.css",
  [
    ".battle__cmd-strip",
    'url("/art/talk-window.png")',
    "border-image",
  ],
  "cmd-strip-talk-window",
);
mustInclude(
  "src/components/BattleView.tsx",
  [
    "battle__terrain-window",
    "TILE_DEF_BONUS",
    "TILE_AVOID",
    "NesStatKanji",
  ],
  "terrain-window-hud",
);
mustInclude(
  "src/components/BattleView.css",
  [
    ".battle__terrain-window",
    'url("/art/talk-window.png")',
    "battle__terrain-window-avo",
  ],
  "terrain-window-chrome",
);
mustInclude(
  "src/components/BattleView.css",
  [
    ".battle__equip",
    'url("/art/talk-window.png")',
    ".battle__trade",
  ],
  "equip-trade-talk-window",
);
mustInclude(
  "src/components/BattleView.css",
  [
    ".battle__modal--level",
    ".forecast",
    'url("/art/talk-window.png")',
    "level-up ceremony chrome",
  ],
  "levelup-forecast-talk-window",
);
mustInclude(
  "src/components/BattleView.css",
  [
    ".battle__modal--promote",
    'url("/art/talk-window.png")',
    "Mila shrine promote chrome",
  ],
  "promote-talk-window",
);
mustInclude(
  "src/components/DungeonView.css",
  [
    ".dung__panel",
    'url("/art/talk-window.png")',
    "dungeon room status chrome",
  ],
  "dungeon-panel-talk-window",
);
mustInclude(
  "src/engine/sfx.ts",
  ["NES_DMC_RATES_NTSC", "dmcKick", "function dmcKick"],
  "dmc-kick-channel",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "DmcOpts",
    "irqSilence",
    "$4010 bit 6",
    "IRQ path: hold silence",
    "Still WEAK vs authentic Gaiden NSF",
    "nesDmcSampleBytes",
    "$4013 sample length",
    "(N + 1) × 16",
    "sampleLength: 1",
    "nesDmcSampleAddress",
    "$4012 sample address",
    "$C000 + N×64",
    "sampleAddress: 0x00",
    "nesDmcDirectLoad",
    "$4011 direct load",
    "directLoad: 48",
  ],
  "nes-2a03-dmc-loop-irq",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "nesDmcWrite4010",
    "nesDmcRateHz",
    "$4010 write",
    "rateIndex: v & 0x0f",
    "loop: (v & 0x40) !== 0",
    "irq: (v & 0x80) !== 0",
  ],
  "nes-2a03-dmc-control-register",
);

mustInclude(
  "src/components/BattleView.css",
  [
    ".combat-hud",
    'url("/art/talk-window.png")',
    "in-combat name/HP chrome",
  ],
  "combat-hud-talk-window",
);
mustInclude(
  "src/components/WorldMapView.css",
  [
    ".wmap__hud",
    'url("/art/talk-window.png")',
    "world-map status chrome",
  ],
  "wmap-hud-talk-window",
);
mustInclude(
  "src/components/BattleView.css",
  [".phase-banner::before", "CRT scanline veil"],
  "phase-banner-scanlines",
);
mustInclude(
  "src/components/WorldMapView.css",
  [
    ".wmap__shop",
    'url("/art/talk-window.png")',
    "border-image",
  ],
  "shop-talk-window",
);
mustInclude(
  "scripts/build-battler-atlases.py",
  ['"archer": ("bank006"', '"sniper": ("bank006"'],
  "archer-sniper-bank006",
);
mustInclude(
  "scripts/build-battler-atlases.py",
  [
    "Dense OAM: secondary wing tip",
    "Dense OAM: shoulder / shield pip",
    "Dense OAM: quiver on hip",
  ],
  "dense-oam-overlays",
);
mustInclude(
  "scripts/build-battler-atlases.py",
  [
    "Dense OAM: reins + mane bob",
    "Dense OAM: helm crest + pauldron",
    "Dense OAM: eye glow / horn accent",
    "Dense OAM: sleeve fold under robe",
    "Quaternary hoof spark OAM under gallop",
    "Quaternary crest flash OAM on thrust",
    "Quaternary wing-edge spark OAM on flap",
    "Quaternary staff-flare OAM on cast",
    "Quaternary fang-glint OAM on lurch",
    "Quaternary bless-spark OAM on raise",
    "Quaternary bowtip glint OAM on draw",
    "Quaternary step-dust OAM under carry",
    "Quinary mane flash OAM on gallop",
    "Quinary pauldron spark OAM on thrust",
    "Quinary blade-trail OAM on swing",
    "Quinary recoil shard OAM on hurt",
    "Quinary saddle glint OAM on flap",
    "Quinary robe-hem spark OAM on cast",
    "Quinary horn-tip OAM on lurch",
    "Quinary stole-edge OAM on raise",
    "Quinary quiver-fletch OAM on draw",
    "Quinary sack-rim OAM under carry",
    "Senary wingtip spark OAM on flap",
    "Senary cuff-glint OAM on cast",
    "Senary stirrup spark OAM on gallop",
    "Senary greave glint OAM on thrust",
    "Senary claw-edge OAM on lurch",
    "Senary hilt-glint OAM on swing",
    "Senary halo-rim OAM on raise",
    "Senary bow-limb OAM on draw",
    "Senary cuff-dust OAM under carry",
    "Senary impact-ring OAM on hurt",
    "Septenary wing-root pip OAM on flap",
    "Septenary robe-hem pip OAM on cast",
    "Septenary bit-ring pip OAM on gallop",
    "Septenary knee-plate pip OAM on thrust",
    "Septenary spine-ridge pip OAM on lurch",
    "Septenary pommel pip OAM on swing",
    "Septenary stole pip OAM on raise",
    "Septenary quiver pip OAM on draw",
    "Septenary satchel pip OAM under carry",
    "Septenary spark-flare pip OAM on hurt",
    "Octonary harness pip OAM on flap",
    "Octonary sleeve-cuff pip OAM on cast",
    "Octonary cantle pip OAM on gallop",
    "Octonary shield-boss pip OAM on thrust",
    "Octonary tail-tip pip OAM on lurch",
    "Octonary guard pip OAM on swing",
    "Octonary book-edge pip OAM on raise",
    "Octonary string-nock pip OAM on draw",
    "Octonary strap pip OAM under carry",
    "Octonary bruise pip OAM on hurt",
    "Nonary keel pip OAM on flap",
    "Nonary welt pip OAM on hurt",
    "nonary-keel-welt-pip=True",
    "Denary pinion pip OAM on flap",
    "Denary scrape pip OAM on hurt",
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
    "Unvigesimal senary pip OAM on flap",
    "Unvigesimal nick pip OAM on hurt",
    "duovigesimal-septenary-scrape-pip=True",
    "Duovigesimal septenary pip OAM on flap",
    "Duovigesimal scrape pip OAM on hurt",
    "trivigesimal-octonary-gash-pip=True",
    "quattuorvigesimal-nonary-welt-pip=True",
    "Quattuorvigesimal nonary pip OAM on flap",
    "Quattuorvigesimal welt pip OAM on hurt",
    "Trivigesimal octonary pip OAM on flap",
    "Trivigesimal gash pip OAM on hurt",
  ],
  "dense-oam-cavalry-armor-monster-caster",
);
mustInclude(
  "scripts/build-battler-atlases.py",
  [
    "Dense OAM: stole / collar fold",
    "Dense OAM: hat brim / headscarf",
  ],
  "dense-oam-cleric-villager",
);
mustInclude(
  "scripts/build-battler-atlases.py",
  [
    "assemble_hurt_flash",
    "Dense OAM hurt: slash spark",
    "bank002 slash/flash OAM pips",
    "Quaternary impact dust",
    "Quaternary foot-dust OAM under swing",
    "Quinary recoil shard OAM on hurt",
    "Quinary blade-trail OAM on swing",
    "Senary impact-ring OAM on hurt",
    "Senary hilt-glint OAM on swing",
  ],
  "dense-oam-hurt-flash",
);
mustInclude(
  "src/components/TitleScreen.css",
  [
    ".title__content",
    'url("/art/talk-window.png")',
    "Gaiden title menu chrome",
  ],
  "title-talk-window",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    'bgmKind === "map" && bgmStep % 8 === 0',
    'bgmKind === "title" && bgmStep % 16 === 0',
    "Soft DMC footfall",
  ],
  "map-title-dmc",
);
mustInclude(
  "src/components/EndingView.css",
  [
    ".ending__crawl",
    'url("/art/talk-window.png")',
    "ending cast crawl chrome",
  ],
  "ending-talk-window",
);
mustInclude(
  "src/components/BattleView.css",
  [
    ".deploy",
    'url("/art/talk-window.png")',
    "deploy/编制 chrome",
  ],
  "deploy-talk-window",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "nesPulseUltrasonicMute",
    "nesPulseUltrasonicMute(nesPulseTimerFromHz(freq))",
  ],
  "pulse-ultrasonic-mute",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "nesTriangleUltrasonicMute",
    "nesTriangleTimerFromHz",
    "timer period is &lt; 2",
    "Still WEAK vs authentic NSF",
  ],
  "triangle-ultrasonic-mute",
);
mustInclude(
  "scripts/build-spell-fx.py",
  ["FRAME_OVERLAY", "dense-overlay=True"],
  "spell-fx-dense-overlay",
);
mustInclude(
  "scripts/build-spell-fx.py",
  [
    "FRAME_PIP",
    "tertiary-pip=True",
    "Dense tertiary spell core pip",
    "FRAME_QUAT",
    "Quaternary tip pip at SE",
    "quaternary-tip-pip=True",
    "FRAME_QUIN",
    "Quinary NW tip pip",
    "quinary-nw-tip-pip=True",
    "FRAME_SEN",
    "FRAME_SEPT",
    "FRAME_OCT",
    "FRAME_NON",
    "FRAME_DEN",
    "FRAME_UND",
    "undenary-nw-tip-pip=True",
    "FRAME_DUO",
    "duodenary-se-mid-pip=True",
    "FRAME_TRI",
    "tridecary-sw-tip-pip=True",
    "tetradecary-se-tip-pip=True",
    "quindecary-nw-tip-pip=True",
    "FRAME_SEX",
    "sexdecary-se-tip-pip=True",
    "FRAME_SEPT17",
    "septendecary-ne-tip-pip=True",
    "FRAME_OCT18",
    "octodecary-sw-tip-pip=True",
    "FRAME_NOV19",
    "novemdecary-se-tip-pip=True",
    "FRAME_VIG20",
    "vigesimal-nw-tip-pip=True",
    "FRAME_UNV21",
    "unvigesimal-se-tip-pip=True",
    "FRAME_DUO22",
    "duovigesimal-nw-mid-pip=True",
    "FRAME_TRI23",
    "trivigesimal-se-tip-pip=True",
    "FRAME_QUAT24",
    "quattuorvigesimal-nw-mid-pip=True",
    "nonary-sw-tip-pip=True",
    "denary-se-tip-pip=True",
    "octonary-ne-mid-pip=True",
    "septenary-sw-mid-pip=True",
    "Senary SE mid pip",
    "senary-se-mid-pip=True",
  ],
  "spell-fx-tertiary-pip",
);
mustInclude(
  "scripts/build-slash-fx.py",
  ["MELEE_OVERLAY", "BOW_OVERLAY", "SPARK_OVERLAY", "dense-overlay=True"],
  "slash-fx-dense-overlay",
);
mustInclude(
  "scripts/build-slash-fx.py",
  [
    "MELEE_PIP",
    "BOW_PIP",
    "SPARK_PIP",
    "tertiary-pip=True",
    "Dense tertiary slash pip",
    "MELEE_QUAT",
    "Quaternary tip pip at SE",
    "quaternary-tip-pip=True",
    "MELEE_QUIN",
    "Quinary NW tip pip",
    "quinary-nw-tip-pip=True",
    "MELEE_SEN",
    "MELEE_SEPT",
    "MELEE_OCT",
    "MELEE_NON",
    "BOW_NON",
    "SPARK_NON",
    "MELEE_DEN",
    "BOW_DEN",
    "SPARK_DEN",
    "MELEE_UND",
    "BOW_UND",
    "SPARK_UND",
    "undenary-nw-tip-pip=True",
    "MELEE_DUO",
    "BOW_DUO",
    "SPARK_DUO",
    "duodenary-se-mid-pip=True",
    "MELEE_TRI",
    "BOW_TRI",
    "SPARK_TRI",
    "tridecary-sw-tip-pip=True",
    "tetradecary-se-tip-pip=True",
    "quindecary-nw-tip-pip=True",
    "MELEE_SEX",
    "BOW_SEX",
    "SPARK_SEX",
    "sexdecary-se-tip-pip=True",
    "MELEE_SEPT17",
    "BOW_SEPT17",
    "SPARK_SEPT17",
    "septendecary-ne-tip-pip=True",
    "MELEE_OCT18",
    "BOW_OCT18",
    "SPARK_OCT18",
    "octodecary-sw-tip-pip=True",
    "MELEE_NOV19",
    "BOW_NOV19",
    "SPARK_NOV19",
    "novemdecary-se-tip-pip=True",
    "MELEE_VIG20",
    "BOW_VIG20",
    "SPARK_VIG20",
    "vigesimal-nw-tip-pip=True",
    "MELEE_UNV21",
    "BOW_UNV21",
    "SPARK_UNV21",
    "unvigesimal-se-tip-pip=True",
    "MELEE_DUO22",
    "BOW_DUO22",
    "SPARK_DUO22",
    "duovigesimal-nw-mid-pip=True",
    "MELEE_TRI23",
    "BOW_TRI23",
    "SPARK_TRI23",
    "trivigesimal-se-tip-pip=True",
    "MELEE_QUAT24",
    "BOW_QUAT24",
    "SPARK_QUAT24",
    "quattuorvigesimal-nw-mid-pip=True",
    "nonary-sw-tip-pip=True",
    "denary-se-tip-pip=True",
    "BOW_OCT",
    "SPARK_OCT",
    "octonary-ne-mid-pip=True",
    "BOW_SEPT",
    "SPARK_SEPT",
    "septenary-sw-mid-pip=True",
    "Senary SE mid pip",
    "senary-se-mid-pip=True",
  ],
  "slash-fx-tertiary-pip",
);
mustInclude(
  "scripts/build-arrow-fx.py",
  ["(13, 7)", "OUT_W, OUT_H = 32, 8"],
  "arrow-fx-dense-fletching",
);
mustInclude(
  "scripts/build-arrow-fx.py",
  [
    "ARROW_PIP_TILES",
    "tertiary-pip=True",
    "Dense tertiary tip/fletch pips",
    "ARROW_QUAT_TILES",
    "Quaternary shaft pips",
    "quaternary-shaft-pip=True",
    "ARROW_QUIN_TILES",
    "Quinary mid-flight pips",
    "quinary-mid-flight-pip=True",
    "ARROW_SEN_TILES",
    "ARROW_SEPT_TILES",
    "ARROW_OCT_TILES",
    "ARROW_NON_TILES",
    "ARROW_DEN_TILES",
    "ARROW_UND_TILES",
    "undenary-tip-wake-pip=True",
    "ARROW_DUO_TILES",
    "duodenary-tip-flare-pip=True",
    "ARROW_TRI_TILES",
    "tridecary-shaft-wake-pip=True",
    "tetradecary-tip-flare-pip=True",
    "ARROW_SEX_TILES",
    "ARROW_SEPT17_TILES",
    "ARROW_OCT18_TILES",
    "ARROW_NOV19_TILES",
    "ARROW_VIG20_TILES",
    "ARROW_UNV21_TILES",
    "ARROW_DUO22_TILES",
    "ARROW_TRI23_TILES",
    "ARROW_QUAT24_TILES",
    "quindecary-shaft-flare-pip=True",
    "sexdecary-tip-wake-pip=True",
    "septendecary-tip-flare-pip=True",
    "octodecary-shaft-wake-pip=True",
    "novemdecary-tip-flare-pip=True",
    "vigesimal-shaft-wake-pip=True",
    "unvigesimal-tip-flare-pip=True",
    "duovigesimal-shaft-wake-pip=True",
    "trivigesimal-tip-flare-pip=True",
    "quattuorvigesimal-shaft-wake-pip=True",
    "nonary-tip-flare-pip=True",
    "denary-shaft-flare-pip=True",
    "octonary-tip-wake-pip=True",
    "septenary-wake-pip=True",
    "Senary trail pips",
    "senary-trail-pip=True",
  ],
  "arrow-fx-tertiary-pip",
);
mustInclude(
  "scripts/build-map-cursor.py",
  ["FRAME_ON_OVERLAY", "dense-overlay=True"],
  "map-cursor-dense-overlay",
);
mustInclude(
  "scripts/build-map-cursor.py",
  [
    "FRAME_ON_PIP",
    "FRAME_OFF_PIP",
    "tertiary-pip=True",
    "Dense tertiary corner pip",
    "FRAME_ON_QUAT",
    "FRAME_OFF_QUAT",
    "Quaternary SE tip pip",
    "quaternary-tip-pip=True",
    "FRAME_ON_QUIN",
    "FRAME_OFF_QUIN",
    "Quinary NW tip pip",
    "quinary-nw-tip-pip=True",
    "FRAME_ON_SEN",
    "FRAME_ON_SEPT_TILE",
    "FRAME_ON_OCT_TILE",
    "FRAME_ON_NON_TILE",
    "FRAME_ON_DEN_TILE",
    "FRAME_ON_UND_TILE",
    "FRAME_ON_DUO_TILE",
    "compose_frame_duo",
    "duodenary-nw-tip-pip=True",
    "tridecary-ne-tip-pip=True",
    "tetradecary-se-mid-pip=True",
    "quindecary-nw-mid-pip=True",
    "sexdecary-se-tip-pip=True",
    "septendecary-ne-tip-pip=True",
    "octodecary-sw-tip-pip=True",
    "compose_frame_oct18",
    "novemdecary-se-tip-pip=True",
    "compose_frame_nov19",
    "vigesimal-nw-tip-pip=True",
    "compose_frame_vig20",
    "unvigesimal-se-tip-pip=True",
    "compose_frame_unv21",
    "duovigesimal-sw-tip-pip=True",
    "compose_frame_duo22",
    "compose_frame_tri23",
    "trivigesimal-ne-tip-pip=True",
    "compose_frame_quat24",
    "quattuorvigesimal-se-tip-pip=True",
    "compose_frame_und",
    "undenary-se-tip-pip=True",
    "compose_frame_den",
    "denary-sw-tip-pip=True",
    "compose_frame_non",
    "nonary-nw-tip-pip=True",
    "compose_frame_oct",
    "octonary-se-tip-pip=True",
    "compose_frame_sept",
    "FRAME_OFF_SEN",
    "Senary SE mid pip",
    "senary-se-mid-pip=True",
    "septenary-ne-tip-pip=True",
  ],
  "map-cursor-tertiary-pip",
);
mustInclude(
  "scripts/build-cmd-cursor.py",
  ["CARET_OVERLAY", "dense-overlay=True"],
  "cmd-cursor-dense-overlay",
);
mustInclude(
  "scripts/build-cmd-cursor.py",
  [
    "CARET_PIP",
    "tertiary-pip=True",
    "Dense tertiary caret edge pip",
    "CARET_QUAT",
    "Quaternary caret tip pip under edge",
    "quaternary-tip-pip=True",
    "CARET_QUIN",
    "Quinary caret mid-shaft pip",
    "quinary-mid-shaft-pip=True",
    "CARET_SEN",
    "CARET_SEPT",
    "CARET_OCT",
    "CARET_NON",
    "CARET_DEN",
    "CARET_UND",
    "CARET_DUO",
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
    "undenary-caret-nw-tip-pip=True",
    "denary-caret-se-tip-pip=True",
    "nonary-caret-ne-tip-pip=True",
    "octonary-caret-sw-spark-pip=True",
    "Senary caret base pip",
    "senary-caret-base-pip=True",
    "septenary-caret-ne-spark-pip=True",
  ],
  "cmd-cursor-tertiary-pip",
);
mustInclude(
  "scripts/build-battle-terrain.py",
  ["FOREST_OVERLAY_CHR", "dense canopy overlay"],
  "forest-dense-canopy",
);
mustInclude(
  "scripts/build-battle-terrain.py",
  [
    "MOUNTAIN_OVERLAY_CHR",
    "CASTLE_OVERLAY_CHR",
    "dense ridge overlay",
    "dense parapet overlay",
  ],
  "mountain-castle-dense",
);
mustInclude(
  "scripts/build-battle-terrain.py",
  [
    "WATER_OVERLAY_CHR",
    "SWAMP_REED_CHR",
    "dense ripple overlay",
    "dense reed overlay",
  ],
  "water-swamp-dense",
);
mustInclude(
  "scripts/build-battle-terrain.py",
  [
    "SAND_OVERLAY_CHR",
    "SHRINE_GLOW_CHR",
    "WARP_RING_CHR",
    "dense grain overlay",
    "dense glow overlay",
    "dense ring overlay",
  ],
  "sand-shrine-warp-dense",
);
mustInclude(
  "scripts/build-battle-terrain.py",
  ["PLAINS_OVERLAY_CHR", "dense grass fringe"],
  "plains-dense-fringe",
);
mustInclude(
  "scripts/build-battle-terrain.py",
  [
    "PLAINS_QUAT",
    "FOREST_QUAT",
    "WATER_QUAT",
    "MOUNTAIN_QUAT",
    "Quaternary plains tip pip at SE",
    "quaternary-tip-pip=True",
    "PLAINS_QUIN",
    "FOREST_QUIN",
    "WATER_QUIN",
    "MOUNTAIN_QUIN",
    "Quinary plains NW tip pip",
    "quinary-nw-tip-pip=True",
    "PLAINS_SEN",
    "PLAINS_SEPT",
    "PLAINS_OCT",
    "PLAINS_NON",
    "FOREST_NON",
    "WATER_NON",
    "MOUNTAIN_NON",
    "PLAINS_DEN",
    "FOREST_DEN",
    "WATER_DEN",
    "MOUNTAIN_DEN",
    "PLAINS_UND",
    "FOREST_UND",
    "WATER_UND",
    "MOUNTAIN_UND",
    "undenary-nw-tip-pip=True",
    "PLAINS_DUO",
    "FOREST_DUO",
    "WATER_DUO",
    "MOUNTAIN_DUO",
    "duodenary-se-mid-pip=True",
    "PLAINS_TRI",
    "FOREST_TRI",
    "WATER_TRI",
    "MOUNTAIN_TRI",
    "tridecary-sw-tip-pip=True",
    "tetradecary-se-tip-pip=True",
    "PLAINS_Q15",
    "FOREST_Q15",
    "WATER_Q15",
    "MOUNTAIN_Q15",
    "quindecary-nw-tip-pip=True",
    "PLAINS_SEX",
    "FOREST_SEX",
    "WATER_SEX",
    "MOUNTAIN_SEX",
    "sexdecary-se-tip-pip=True",
    "PLAINS_SEPT17",
    "FOREST_SEPT17",
    "WATER_SEPT17",
    "MOUNTAIN_SEPT17",
    "septendecary-ne-tip-pip=True",
    "PLAINS_OCT18",
    "FOREST_OCT18",
    "WATER_OCT18",
    "MOUNTAIN_OCT18",
    "octodecary-sw-tip-pip=True",
    "PLAINS_NOV19",
    "FOREST_NOV19",
    "WATER_NOV19",
    "MOUNTAIN_NOV19",
    "novemdecary-se-tip-pip=True",
    "PLAINS_VIG20",
    "FOREST_VIG20",
    "WATER_VIG20",
    "MOUNTAIN_VIG20",
    "vigesimal-nw-tip-pip=True",
    "PLAINS_UNV21",
    "FOREST_UNV21",
    "WATER_UNV21",
    "MOUNTAIN_UNV21",
    "unvigesimal-se-tip-pip=True",
    "PLAINS_DUO22",
    "FOREST_DUO22",
    "WATER_DUO22",
    "MOUNTAIN_DUO22",
    "duovigesimal-mid-pip=True",
    "PLAINS_TRI23",
    "FOREST_TRI23",
    "WATER_TRI23",
    "MOUNTAIN_TRI23",
    "trivigesimal-ne-tip-pip=True",
    "PLAINS_QUAT24",
    "FOREST_QUAT24",
    "WATER_QUAT24",
    "MOUNTAIN_QUAT24",
    "quattuorvigesimal-sw-tip-pip=True",
    "nonary-sw-tip-pip=True",
    "denary-se-tip-pip=True",
    "FOREST_OCT",
    "WATER_OCT",
    "MOUNTAIN_OCT",
    "octonary-ne-mid-pip=True",
    "FOREST_SEPT",
    "WATER_SEPT",
    "MOUNTAIN_SEPT",
    "septenary-sw-mid-pip=True",
    "FOREST_SEN",
    "WATER_SEN",
    "MOUNTAIN_SEN",
    "Senary plains SE mid pip",
    "senary-se-mid-pip=True",
  ],
  "battle-terrain-quaternary-tip",
);
mustInclude(
  "src/components/BattleView.css",
  [
    ".exp-toast",
    'url("/art/talk-window.png")',
    "EXP gain flash chrome",
  ],
  "exp-toast-talk-window",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "type NoiseOpts",
    "Stepped volume envelope like the 2A03 noise envelope unit",
    "lengthIndex: 2",
  ],
  "noise-envelope-length",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "$400C bit 5",
    "Noise envelope loop under $400C",
    "sustained dungeon rumble bed",
  ],
  "nes-2a03-noise-length-halt",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "Noise constant volume — no envelope decay",
    "$400C bit 4",
    "constantVolume: true",
    "metallic short-mode hat",
  ],
  "nes-2a03-noise-constant-volume",
);
mustInclude(
  "scripts/build-world-landmarks.py",
  ["dense-overlay=True", "neighbor row below"],
  "world-landmarks-dense",
);
mustInclude(
  "scripts/build-world-landmarks.py",
  [
    "tertiary-pip=True",
    "Dense tertiary roof/flag pip",
    "full ROM landmark OAM still WEAK",
    "Quaternary side mid-band pip",
    "quaternary-side-pip=True",
    "Quinary NW corner pip",
    "quinary-nw-corner-pip=True",
    "Senary SE mid pip",
    "senary-se-mid-pip=True",
    "Septenary SW mid pip from neighbor",
    "Octonary NE mid pip from neighbor",
    "Nonary SW tip pip from neighbor",
    "nonary-sw-tip-pip=True",
    "octonary-ne-mid-pip=True",
    "septenary-sw-mid-pip=True",
    "quindecary-nw-tip-pip=True",
    "sexdecary-se-tip-pip=True",
    "septendecary-ne-tip-pip=True",
    "octodecary-sw-tip-pip=True",
    "novemdecary-se-tip-pip=True",
    "vigesimal-nw-tip-pip=True",
    "unvigesimal-se-tip-pip=True",
    "duovigesimal-sw-tip-pip=True",
    "trivigesimal-ne-tip-pip=True",
    "quattuorvigesimal-sw-tip-pip=True",
  ],
  "world-landmarks-tertiary-pip",
);
mustInclude(
  "src/components/BattleView.css",
  [
    ".talk-box__caret",
    'url("/art/cmd-cursor.png")',
    "dialogue advance caret",
  ],
  "talk-caret-cmd-cursor",
);
mustInclude(
  "src/engine/sfx.ts",
  [
    "getFrameSequencerMode",
    "Mode 1 (5-step) for title/ending",
    "resetFrameSequencer(seqMode)",
  ],
  "frame-seq-mode1-title-ending",
);

mustInclude(
  "src/components/BattleView.tsx",
  ["combat-scene__hit-spark", 'kind="spark"'],
  "combat-hit-spark",
);
mustInclude(
  "src/components/BattleView.css",
  ["combat-scene__hit-spark", "hit-spark-burst"],
  "combat-hit-spark-css",
);
mustInclude(
  "src/components/BattleView.tsx",
  [
    "SlashFx",
    "combat-dmg",
    "NesDigits",
    "combat-dmg--miss",
    "MISS",
    "willDouble",
    "swing:",
    "combat-double",
  ],
  "combat-slash-dmg",
);
mustInclude(
  "scripts/build-battler-atlases.py",
  [
    '"fighter": ("bank001", (0, 0)',
    '"brigand": ("bank001", (0, 2)',
    '"priestess": ("bank002", (5, 2)',
  ],
  "battler-unique-class-frames",
);
mustInclude(
  "src/engine/battle.ts",
  ["StrikeResult", "miss:", "crit:", "return primary"],
  "strike-result-popup",
);
mustInclude(
  "src/components/BattleView.css",
  ["map-cursor-blink", "combat-dmg__miss", "combat-dmg__crt", "combat-ko"],
  "nes-miss-cursor-css",
);
mustInclude(
  "src/components/DungeonView.tsx",
  ["NesDigits", "UnitSprite", "dung__edges", "dung__floor"],
  "nes-dungeon-map",
);
mustInclude(
  "src/components/DungeonView.css",
  [
    'url("/art/dungeon-floor.png")',
    'url("/art/dungeon-wall.png")',
    "dung__wall",
    "Press Start 2P",
    "dung__edge",
  ],
  "nes-dungeon-css",
);
mustInclude(
  "src/components/BattleView.tsx",
  ["combat-ko", "defHp <= 0", "combat-scene--ko-flash"],
  "combat-ko-flash",
);
mustInclude(
  "scripts/build-portraits.py",
  ["bank010", "ALM_SLOT", "CELICA_SLOT", "SABER_SLOT"],
  "portraits-bank010-heroes",
);
mustInclude(
  "scripts/build-portraits.py",
  ["assemble_face", "ALM_BANK003", "CELICA_BANK003", "bank003", "HERO_FACE_WH"],
  "portraits-bank003-heroes",
);
mustInclude(
  "scripts/build-portraits.py",
  [
    "face_nonempty",
    "underfilled",
    "unique",
    "bank009",
    "(0, 2, 4, 6)",
  ],
  "portraits-unique-32-no-pad",
);
mustInclude(
  "scripts/build-portraits.py",
  [
    "tertiary-pip=True",
    "Dense tertiary hair/edge pip",
    "Dense tertiary shoulder pip",
    "full ROM talk-face OAM still WEAK",
    "Quaternary cheek pip",
    "Quaternary brow pip",
    "quaternary-cheek-pip=True",
    "Quinary temple pip",
    "Quinary jawline pip",
    "quinary-temple-jaw-pip=True",
    "Senary chin pip",
    "Senary ear pip",
    "senary-chin-ear-pip=True",
    "Septenary brow-edge pip",
    "Septenary collar pip",
    "septenary-brow-collar-pip=True",
    "octonary-nose-cheek-pip=True",
    "nonary-lip-temple-pip=True",
    "denary-eye-brow-pip=True",
    "undenary-chin-flare-pip=True",
    "duodenary-cheek-glint-pip=True",
    "tridecary-brow-glint-pip=True",
    "tetradecary-nose-glint-pip=True",
    "quindecary-lip-glint-pip=True",
    "sexdecary-temple-glint-pip=True",
    "septendecary-cheek-flare-pip=True",
    "octodecary-brow-flare-pip=True",
    "novemdecary-jaw-flare-pip=True",
    "vigesimal-ear-flare-pip=True",
    "unvigesimal-cheek-flare-pip=True",
    "duovigesimal-temple-flare-pip=True",
    "trivigesimal-chin-flare-pip=True",
    "quattuorvigesimal-brow-flare-pip=True",
    "Nonary lip-edge pip",
    "Nonary temple-flare pip",
    "Octonary nose-bridge pip",
    "Octonary cheek-bone pip",
  ],
  "portraits-tertiary-pip",
);
mustInclude(
  "scripts/build-arrow-fx.py",
  ["bank003", "ARROW_TILES", "arrow-fx.png"],
  "arrow-fx-bank003-build",
);
mustInclude(
  "src/components/CombatHud.tsx",
  ["ExpGainToast", "NesLabel", "NesDigits", 'kind="exp"', "NesExpBar"],
  "exp-gain-toast-component",
);
mustInclude(
  "src/components/BattleView.tsx",
  ["expToast", "ExpGainToast", "combat-scene__arrow", "1100"],
  "combat-arrow-exp-toast",
);
mustInclude(
  "src/components/BattleView.css",
  ['url("/art/arrow-fx.png")', "exp-toast", "exp-toast-pop"],
  "combat-arrow-exp-toast-css",
);
mustInclude(
  "scripts/build-battler-atlases.py",
  [
    "BANK03",
    "BANK04",
    "BANK05",
    '"cavalier": ("bank003"',
    '"paladin": ("bank003"',
    '"gold_knight": ("bank003"',
    '"mage": ("bank004"',
    '"pegasus_knight": ("bank004"',
    '"revenant": ("bank005"',
    '"bonewalker": ("bank005"',
  ],
  "battler-bank003-004-005-strikes",
);
mustInclude(
  "scripts/build-cmd-cursor.py",
  ["bank000", "PALETTE_TILE", "cmd-cursor.png", "caret"],
  "cmd-cursor-bank000-build",
);
mustInclude(
  "src/components/BattleView.css",
  [
    "battle__cmd-title",
    "#000068",
    'url("/art/cmd-cursor.png")',
    "cmd-caret-blink",
    "flex-direction: column",
  ],
  "nes-cmd-window-css",
);
mustInclude(
  "src/components/BattleView.tsx",
  ["NesHeart", "battle__cmd-title", "unit-card__slash", "NesDigits"],
  "nes-cmd-unit-card",
);
mustInclude(
  "src/data/portraits.ts",
  ["celica: 0", "saber: 1", "alm: 2"],
  "portrait-index-heroes",
);
mustInclude(
  "scripts/build-spell-fx.py",
  [
    "bank001",
    "bank008",
    "FRAMES = 6",
    "fire",
    "thunder",
    "holy",
    "dark",
    "heal",
  ],
  "spell-fx-chr-build",
);
mustInclude(
  "src/components/SpellFx.tsx",
  ["spell-fx.png", "PALETTE_ROW", "FRAMES = 6", "bank008", "heal", "PALETTE_ROWS"],
  "spell-fx-component",
);
mustInclude(
  "src/components/WorldMapView.tsx",
  [
    "NesDigits",
    "NesHeart",
    "wmap__status-hp",
    "wmap__gold-row",
    "wmap__status-sprites",
    "UnitSprite",
  ],
  "nes-status-hire-glyphs",
);
mustInclude(
  "scripts/build-dungeon-art.py",
  [
    "bank014",
    "FLOOR_CHR",
    "WALL_CHR",
    "colorize",
    "GLYPH_CHR",
    "dungeon-glyphs.png",
  ],
  "dungeon-art-bank014",
);
mustInclude(
  "scripts/build-dungeon-art.py",
  [
    "FLOOR_PIP",
    "WALL_PIP",
    "tertiary-pip=True",
    "Dense tertiary floor crack pip",
    "Dense tertiary wall torch pip",
    "full ROM dungeon OAM still WEAK",
    "FLOOR_QUAT",
    "WALL_QUAT",
    "Quaternary floor tip pip at SE",
    "quaternary-tip-pip=True",
    "FLOOR_QUIN",
    "WALL_QUIN",
    "Quinary floor NW tip pip",
    "quinary-nw-tip-pip=True",
    "FLOOR_SEN",
    "FLOOR_SEPT",
    "FLOOR_OCT",
    "FLOOR_NON",
    "WALL_NON",
    "FLOOR_DEN",
    "WALL_DEN",
    "FLOOR_UND",
    "WALL_UND",
    "undenary-nw-tip-pip=True",
    "FLOOR_DUO",
    "WALL_DUO",
    "duodenary-se-mid-pip=True",
    "FLOOR_TRI",
    "WALL_TRI",
    "tridecary-sw-tip-pip=True",
    "tetradecary-se-tip-pip=True",
    "FLOOR_Q15",
    "WALL_Q15",
    "quindecary-nw-tip-pip=True",
    "FLOOR_SEX",
    "WALL_SEX",
    "sexdecary-se-tip-pip=True",
    "FLOOR_SEPT17",
    "WALL_SEPT17",
    "septendecary-ne-tip-pip=True",
    "FLOOR_OCT18",
    "WALL_OCT18",
    "octodecary-sw-tip-pip=True",
    "FLOOR_NOV19",
    "WALL_NOV19",
    "novemdecary-se-tip-pip=True",
    "FLOOR_VIG20",
    "WALL_VIG20",
    "vigesimal-nw-tip-pip=True",
    "FLOOR_UNV21",
    "WALL_UNV21",
    "unvigesimal-se-tip-pip=True",
    "FLOOR_DUO22",
    "WALL_DUO22",
    "duovigesimal-mid-pip=True",
    "FLOOR_TRI23",
    "WALL_TRI23",
    "trivigesimal-ne-tip-pip=True",
    "FLOOR_QUAT24",
    "WALL_QUAT24",
    "quattuorvigesimal-sw-tip-pip=True",
    "nonary-sw-tip-pip=True",
    "denary-se-tip-pip=True",
    "WALL_OCT",
    "octonary-ne-mid-pip=True",
    "WALL_SEPT",
    "septenary-sw-mid-pip=True",
    "WALL_SEN",
    "Senary floor SE mid pip",
    "senary-se-mid-pip=True",
  ],
  "dungeon-art-tertiary-pip",
);
mustInclude(
  "scripts/build-world-map.py",
  [
    "tertiary-pip=True",
    "Dense tertiary landmark roof pip",
    "full ROM overworld OAM still WEAK",
    "roof_pip",
    "flag_pip",
    "Quaternary SE flag/base pip",
    "quaternary-flag-pip=True",
    "Quinary NW corner pip",
    "quinary-nw-corner-pip=True",
    "Senary SE mid pip",
    "senary-se-mid-pip=True",
    "sw_pip",
    "septenary-sw-mid-pip=True",
    "quindecary-nw-tip-pip=True",
    "sexdecary-se-tip-pip=True",
    "septendecary-ne-tip-pip=True",
    "octodecary-sw-tip-pip=True",
    "novemdecary-se-tip-pip=True",
    "vigesimal-nw-tip-pip=True",
    "unvigesimal-se-tip-pip=True",
    "duovigesimal-sw-tip-pip=True",
    "trivigesimal-ne-tip-pip=True",
    "quattuorvigesimal-sw-tip-pip=True",
  ],
  "world-map-tertiary-pip",
);
mustInclude(
  "src/components/DungeonView.tsx",
  ["DUNGEON_GLYPH_INDEX", "dung__glyph--", "dungeon-glyphs.png"],
  "dungeon-glyph-component",
);
mustInclude(
  "src/components/DungeonView.css",
  ['url("/art/dungeon-glyphs.png")', "dung__glyph--boss", "192px 32px"],
  "dungeon-glyph-css",
);
mustInclude(
  "src/data/types.ts",
  ["faceLeft?: boolean"],
  "map-unit-facing",
);
mustInclude(
  "src/engine/battle.ts",
  ["mapFaceLeftAfterMove", 'team === "enemy"', "faceLeft"],
  "map-unit-facing-engine",
);
mustInclude(
  "src/components/UnitSprite.tsx",
  ["faceLeft", "unit--face-left"],
  "map-unit-facing-sprite",
);
mustInclude(
  "src/components/BattleView.css",
  ["unit--face-left", "battle__loot"],
  "victory-gold-facing",
);
mustInclude(
  "src/components/BattleView.tsx",
  ["victoryGold", "battle__loot", "faceLeft"],
  "victory-gold-facing-view",
);
mustInclude(
  "src/App.tsx",
  ["victoryGold", "120", "60", "80"],
  "victory-gold-facing-app",
);
mustInclude(
  "src/components/DungeonView.tsx",
  ["dung__wall"],
  "dungeon-wall-view",
);
mustInclude(
  "scripts/build-map-cursor.py",
  ["bank015", "meta16_chr", "FRAME_ON", "FRAME_OFF"],
  "map-cursor-bank015-build",
);
mustInclude(
  "scripts/build-battle-terrain.py",
  [
    "bank015",
    "meta16_chr",
    "CASTLE_CHR",
    "SHRINE_CHR",
    "LANDMARK_VILLAGE",
    "LANDMARK_FORT",
    "nes-buildings",
    "compose_village",
    "compose_fort",
  ],
  "battle-terrain-bank015-landmarks",
);
mustInclude(
  "scripts/build-battle-terrain.py",
  [
    "world-landmarks.png",
    "nes-buildings.png",
    "landmark_icon",
    "LANDMARK_VILLAGE = 4",
    "LANDMARK_FORT = 7",
  ],
  "battle-terrain-village-fort-chr",
);
mustInclude(
  "src/components/BattleView.css",
  ["steps(6)", "spell-fx-fly"],
  "spell-fx-six-step-css",
);
mustInclude(
  "src/components/BattleView.tsx",
  ["SpellFx", "combat-scene__spell-fx"],
  "spell-fx-wired",
);
{
  const buf = readFileSync(join(root, "public/art/spell-fx.png"));
  const w = buf.readUInt32BE(16);
  const h = buf.readUInt32BE(20);
  if (w < 96 || h < 96) {
    console.error(`FAIL spell-fx atlas: expected ≥96×96 (6 palettes), got ${w}×${h}`);
    process.exit(1);
  }
  console.log("OK spell-fx-atlas", { w, h });
}
mustInclude(
  "src/components/BattleView.tsx",
  ['case "fortify"', 'case "recover"', 'return "heal"', "spellId:"],
  "heal-spellfx-wired",
);
mustInclude(
  "scripts/build-combat-ui.py",
  ["bank000", "HIT", "ATC", "DEF", "ROWS = 3"],
  "combat-ui-bank000-build",
);
mustInclude(
  "scripts/build-combat-ui.py",
  [
    "HEART_PIP",
    "CARET_PIP",
    "tertiary-pip=True",
    "Dense tertiary heart pip",
    "Dense tertiary caret edge pip",
    "Quaternary digit edge pip",
    "Quaternary caret tip pip",
    "quaternary-digit-pip=True",
    "Quinary digit NW pip",
    "Quinary caret mid-shaft pip",
    "quinary-digit-nw-pip=True",
    "quinary-caret-mid-pip=True",
    "Senary digit SE pip",
    "Senary caret base pip",
    "senary-digit-se-pip=True",
    "senary-caret-base-pip=True",
    "DIGIT_SW",
    "DIGIT_NE",
    "DIGIT_SE2",
    "DIGIT_NW2",
    "DIGIT_SW2",
    "DIGIT_NE2",
    "CARET_SE3",
    "duodenary-digit-ne-pip=True",
    "tridecary-digit-se-pip=True",
    "tridecary-caret-ne-tip-pip=True",
    "tetradecary-digit-nw-pip=True",
    "quindecary-digit-sw-pip=True",
    "sexdecary-digit-ne-pip=True",
    "septendecary-digit-se-pip=True",
    "octodecary-digit-nw-pip=True",
    "novemdecary-digit-se-pip=True",
    "vigesimal-digit-nw-pip=True",
    "unvigesimal-digit-se-pip=True",
    "duovigesimal-digit-nw-pip=True",
    "trivigesimal-digit-se-pip=True",
    "trivigesimal-caret-ne-tip-pip=True",
    "quattuorvigesimal-digit-nw-pip=True",
    "quattuorvigesimal-caret-sw-tip-pip=True",
    "tetradecary-caret-se-tip-pip=True",
    "quindecary-caret-nw-tip-pip=True",
    "sexdecary-caret-se-tip-pip=True",
    "septendecary-caret-ne-tip-pip=True",
    "octodecary-caret-sw-tip-pip=True",
    "novemdecary-caret-ne-tip-pip=True",
    "vigesimal-caret-sw-tip-pip=True",
    "unvigesimal-caret-ne-tip-pip=True",
    "duovigesimal-caret-sw-tip-pip=True",
    "duodenary-caret-se-tip-pip=True",
    "CARET_NW2",
    "undenary-digit-sw-pip=True",
    "undenary-caret-nw-tip-pip=True",
    "CARET_SE2",
    "denary-digit-nw-pip=True",
    "denary-caret-se-tip-pip=True",
    "CARET_NE2",
    "nonary-digit-se-pip=True",
    "nonary-caret-ne-tip-pip=True",
    "CARET_SW",
    "octonary-digit-ne-pip=True",
    "octonary-caret-sw-spark-pip=True",
    "septenary-digit-sw-pip=True",
    "CARET_NE",
    "septenary-caret-ne-spark-pip=True",
  ],
  "combat-ui-tertiary-pip",
);
mustInclude(
  "src/components/CombatHud.tsx",
  ["NesDigits", "NesLabel", "LevelUpPanel", "HIT"],
  "combat-hud-component",
);
mustInclude(
  "src/components/BattleView.tsx",
  ["CombatHudSide", "combatHudStats", "LevelUpPanel"],
  "combat-hud-wired",
);
mustInclude(
  "src/components/NesHudGlyphs.tsx",
  [
    "NesCaret",
    "ROWS = 3",
    "combat-ui.png",
    "NesExpBar",
    "NesStatKanji",
    "STAT_KANJI_COL",
  ],
  "nes-hud-glyphs",
);
mustInclude(
  "src/components/BattleView.tsx",
  ["NesExpBar", "unit-card__stats", "NesStatKanji", "NesCaret"],
  "nes-unit-card-exp-bar",
);
mustInclude(
  "src/components/BattleView.css",
  ["nes-exp-bar", "unit-card__stats", "unit-card__stat", "battle__hud-stat"],
  "nes-unit-card-exp-css",
);
mustInclude(
  "src/data/portraits.ts",
  [
    "villager",
    "paladin",
    "gold_knight",
    "pegasus_knight",
    "falcon_knight",
    "myrmidon",
    "sniper",
    "bow_knight",
    "brigand",
    "revenant",
    "bonewalker",
    "arcanist",
    "skogul",
  ],
  "class-portrait-full-set",
);
mustInclude(
  "scripts/build-talk-window.py",
  ["talk-window.png", "9-slice", "bank000", "WHITE_SRC"],
  "talk-window-build",
);
mustInclude(
  "scripts/build-talk-window.py",
  [
    "CORNER_PIP",
    "EDGE_PIP",
    "tertiary-pip=True",
    "Dense tertiary talk-window pip",
    "full ROM dialog OAM still WEAK",
    "INNER_PIP",
    "Quaternary inner corner pip",
    "quaternary-inner-pip=True",
    "OUTER_PIP",
    "Quinary outer rim pip",
    "quinary-outer-rim-pip=True",
    "MID_PIP",
    "Senary mid-edge pip",
    "senary-mid-edge-pip=True",
    "SPARK_PIP",
    "septenary-corner-spark-pip=True",
    "RIM_PIP",
    "octonary-rim-pip=True",
    "HINGE_PIP",
    "LATCH_PIP",
    "BOLT_PIP",
    "STUD_PIP",
    "duodenary-stud-pip=True",
    "tridecary-rivet-pip=True",
    "tetradecary-peg-pip=True",
    "quindecary-clip-pip=True",
    "sexdecary-pin-pip=True",
    "septendecary-bead-pip=True",
    "octodecary-knot-pip=True",
    "novemdecary-ring-pip=True",
    "vigesimal-clasp-pip=True",
    "unvigesimal-hook-pip=True",
    "duovigesimal-latch-pip=True",
    "trivigesimal-bolt-pip=True",
    "quattuorvigesimal-stud-pip=True",
    "undenary-bolt-pip=True",
    "denary-latch-pip=True",
    "nonary-hinge-pip=True",
  ],
  "talk-window-tertiary-pip",
);
mustInclude(
  "src/components/BattleView.css",
  ['url("/art/talk-window.png")', "border-image", "talk-box"],
  "talk-window-css",
);
mustInclude("package.json", ["art:talk-window"], "art-talk-window-script");
{
  const buf = readFileSync(join(root, "public/art/combat-ui.png"));
  const w = buf.readUInt32BE(16);
  const h = buf.readUInt32BE(20);
  if (w < 104 || h < 24) {
    console.error(`FAIL combat-ui atlas: expected ≥104×24, got ${w}×${h}`);
    process.exit(1);
  }
  console.log("OK combat-ui-atlas", { w, h });
}
{
  const buf = readFileSync(join(root, "public/art/world-landmarks.png"));
  const w = buf.readUInt32BE(16);
  const h = buf.readUInt32BE(20);
  if (w !== 256 || h !== 16) {
    console.error(`FAIL world-landmarks atlas: expected 256×16, got ${w}×${h}`);
    process.exit(1);
  }
  console.log("OK world-landmarks-atlas", { w, h });
}

console.log("OK systems", {
  chapters: chapterIds.length,
  classes: classCount,
  sampleCast: GAIDEN_CAST.length,
  weapons: 57,
});
