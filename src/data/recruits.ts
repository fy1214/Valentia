/**
 * Hub / story recruit offers (Gaiden-style join at villages & fortresses).
 * Keys are campaign node ids; values are character ids not yet in roster.
 */
export const HUB_RECRUITS: Record<string, string[]> = {
  // Silque joins at the Thieves' Shrine (village/talk), not the starting hub.
  "alm-start": ["gray", "tobin", "kliff", "lukas"],
  "alm-thieves-shrine": ["silque"],
  "alm-hub-zofia": [
    "mycen",
    "python",
    "clair",
    "clive",
    "forsyth",
    "mathilda",
    "luthier",
    "delthea",
  ],
  "celica-start": ["saber", "valbar", "kamui", "mae", "boey", "genny"],
  "merge-ready": [
    "catria",
    "palla",
    "est",
    "nomah",
    "tatiana",
    "zeke",
    "jesse",
    "sonya",
    "deen",
    "atlas",
    "leo",
  ],
};

/** Chapter clear also auto-recruits characters who appear as player units. */
export function recruitsForHub(hubId: string): string[] {
  return HUB_RECRUITS[hubId] ?? [];
}
