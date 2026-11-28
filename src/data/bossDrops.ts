/**
 * Gaiden-style boss loot — weapon/accessory granted when the chapter boss falls.
 * Killer's bag is preferred; otherwise the active army's lord bag.
 */

export const BOSS_DROPS: Record<string, string> = {
  ch1: "leather_shield",
  "alm-thieves-shrine": "steel_sword",
  "alm-deliverance": "steel_lance",
  "alm-desaix": "silver_lance",
  "alm-zofia-castle": "royal_sword",
  "alm-nuibaba": "angel_ring",
  "alm-fear-shrine": "blessed_sword",
  "celica-pirate": "steel_sword",
  "celica-seabound": "blessed_ring",
  "celica-grieth": "silver_sword",
  "celica-mila": "angel_ring",
  "celica-mila-statue": "blessed_bow",
  "celica-duma-tower": "excalibur",
  "celica-duma-tower-3": "gradivus",
  "duma-temple-5": "blessed_shield",
  "duma-temple-6": "falchion",
  "final-duma": "royal_sword",
};

export function bossDropForChapter(chapterId: string): string | undefined {
  return BOSS_DROPS[chapterId];
}
