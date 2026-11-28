/** Join lines shown when a character first appears in a chapter battle. */

export const JOIN_LINES: Record<string, string> = {
  clair: "克莱尔加入了队伍！「让我们并肩作战。」",
  clive: "克莱夫加入了队伍！「为了索菲亚。」",
  forsyth: "福赛斯加入了队伍！",
  python: "派森加入了队伍！「别指望我冲在最前面。」",
  mathilda: "玛希尔达加入了队伍！",
  silque: "丝尔珂加入了队伍！「米拉与你同在。」",
  saber: "赛巴加入了队伍！「报酬别忘了。」",
  kamui: "卡缪加入了队伍！",
  valbar: "巴尔博加入了队伍！",
  leo: "雷欧加入了队伍！",
  atlas: "阿特拉斯加入了队伍！",
  jesse: "杰西加入了队伍！",
  nomah: "诺玛加入了队伍！「神殿不能就此荒废。」",
  deen: "迪恩加入了队伍！",
  sonya: "索尼娅加入了队伍！",
  catria: "卡秋娅加入了队伍！",
  palla: "帕奥拉加入了队伍！",
  est: "艾丝特加入了队伍！",
  mycen: "迈森加入了队伍！「阿尔姆，你已经长大了。」",
  luthier: "琉希尔加入了队伍！「……我在找妹妹。」",
  delthea: "戴尔西娅加入了队伍！「哼，看好了！」",
  tatiana: "塔齐亚娜加入了队伍！「杰刚……」",
  zeke: "杰刚加入了队伍！「我的枪为正义而挥。」",
  gray: "格雷加入了队伍！",
  tobin: "托宾加入了队伍！",
  kliff: "克里夫加入了队伍！",
  lukas: "鲁卡思加入了队伍！「解放军需要你们。」",
  mae: "梅伊加入了队伍！「赛莉卡，一起上！」",
  boey: "博伊加入了队伍！",
  genny: "珍妮加入了队伍！「米拉保佑……」",
};

export function joinLine(characterId: string): string | undefined {
  return JOIN_LINES[characterId];
}
