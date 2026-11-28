/** Portrait atlas indices into /art/portrait-atlas.png (32×32 cells). */

export const PORTRAIT_CELL = 32;
export const PORTRAIT_COUNT = 32;

/**
 * Character → atlas index. Indices cycle NES CHR faces from bank009/010.
 * Order prioritizes protagonists and early-route cast.
 */
export const PORTRAIT_INDEX: Record<string, number> = {
  celica: 2,
  alm: 3,
  nomah: 1,
  lukas: 4,
  gray: 5,
  tobin: 6,
  kliff: 7,
  silque: 8,
  clair: 9,
  clive: 10,
  forsyth: 11,
  python: 12,
  mathilda: 13,
  mae: 14,
  boey: 15,
  genny: 0,
  saber: 16,
  kamui: 17,
  valbar: 18,
  leo: 19,
  atlas: 20,
  jesse: 21,
  sonya: 22,
  deen: 23,
  catria: 24,
  palla: 25,
  est: 26,
  luthier: 27,
  delthea: 28,
  tatiana: 29,
  zeke: 30,
  mycen: 31,
};

/** Generic enemy / boss faces by class archetype. */
export const CLASS_PORTRAIT: Record<string, number> = {
  soldier: 4,
  knight: 11,
  baron: 31,
  mercenary: 16,
  fighter: 5,
  archer: 6,
  cavalier: 10,
  mage_m: 27,
  mage_f: 22,
  mage: 27,
  sage: 1,
  witch: 22,
  cantor: 1,
  gargoyle: 23,
  deathgoyle: 23,
  necrodragon: 30,
  mogall: 28,
  cleric: 8,
  saint: 29,
  priestess: 2,
  princess: 2,
  hero: 3,
  dread_fighter: 23,
};

export function portraitIndexFor(
  characterId?: string,
  classId?: string,
): number {
  if (characterId && characterId in PORTRAIT_INDEX) {
    return PORTRAIT_INDEX[characterId]!;
  }
  if (classId && classId in CLASS_PORTRAIT) {
    return CLASS_PORTRAIT[classId]!;
  }
  return 4;
}
