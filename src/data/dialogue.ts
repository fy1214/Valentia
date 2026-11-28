/**
 * Gaiden-style battle briefings and death / boss quotes.
 * Shown at chapter start and on unit defeat.
 */

export interface DialogueBeat {
  speaker: string;
  /** Optional portrait lookup — character id or class id */
  portraitId?: string;
  classId?: string;
  lines: string[];
}

/** Opening briefing when a battle begins (first overlay). */
export const CHAPTER_OPENINGS: Record<string, DialogueBeat[]> = {
  ch1: [
    {
      speaker: "迈森",
      portraitId: "mycen",
      lines: [
        "阿尔姆，剑术练完了——去玩吧。",
        "不过别出村。最近附近有山贼出没。",
      ],
    },
    {
      speaker: "阿尔姆",
      portraitId: "alm",
      lines: ["……可是，总得有人去保护村庄。", "格雷、托宾、克里夫——跟我来！"],
    },
  ],
  "alm-thieves-shrine": [
    {
      speaker: "托宾",
      portraitId: "tobin",
      lines: ["神殿里全是山贼……", "小心脚下，别被伏击。"],
    },
  ],
  "alm-ram-valley": [
    {
      speaker: "卢卡",
      portraitId: "lukas",
      lines: ["谷口有巡逻队。", "冲过去，打开南下之路。"],
    },
  ],
  "alm-deliverance": [
    {
      speaker: "克莱夫",
      portraitId: "clive",
      lines: ["欢迎来到解放军的隐匿处。", "从这里出发，我们夺回索菲亚城。"],
    },
  ],
  "celica-seabound": [
    {
      speaker: "赛莉卡",
      portraitId: "celica",
      lines: ["海上神殿……海盗把这里也玷污了。", "我们去净化它。"],
    },
  ],
  "celica-sylvan": [
    {
      speaker: "吉妮",
      portraitId: "genny",
      lines: ["这座神殿感觉很温暖……", "米拉大人的力量还在这里。"],
    },
  ],
  "alm-swamps": [
    {
      speaker: "阿尔姆",
      portraitId: "alm",
      lines: ["沼泽里的空气令人窒息。", "小心脚下，怪物随时会冒出来。"],
    },
  ],
  "merge-border": [
    {
      speaker: "阿尔姆",
      portraitId: "alm",
      lines: ["赛……赛莉卡？真的是你！", "离开拉姆村以后，我一直想见你。"],
    },
    {
      speaker: "赛莉卡",
      portraitId: "celica",
      lines: [
        "阿尔姆……终于又见面了。",
        "利格尔与索菲亚都是瓦伦西亚的子民——我们一起前进吧。",
      ],
    },
  ],
  "alm-zofia-castle": [
    {
      speaker: "德塞",
      lines: [
        "叛军的虫子！以为打得过我？",
        "斯雷德，指挥骑兵——把他们冲散！",
      ],
    },
    {
      speaker: "克莱夫",
      portraitId: "clive",
      lines: ["索菲亚城近在眼前。", "解放军的旗帜，今天必须升起。"],
    },
  ],
  "alm-desaix": [
    {
      speaker: "德塞",
      lines: [
        "叛军的虫子们攻来了？",
        "该死……弓箭手！处刑牢房里的那个丫头！！",
      ],
    },
    {
      speaker: "阿尔姆",
      portraitId: "alm",
      lines: ["德塞……你对索菲亚做的一切，今天了结。"],
    },
  ],
  "alm-nuibaba": [
    {
      speaker: "奴伊芭芭",
      lines: ["呵呵……踏入这座山的人，都会成为我的祭品。"],
    },
    {
      speaker: "琉希尔",
      portraitId: "luthier",
      lines: ["戴尔西娅……等等我。", "奴伊芭芭，放开她！"],
    },
  ],
  "alm-rigel-castle": [
    {
      speaker: "阿尔姆",
      portraitId: "alm",
      lines: ["利格尔城……父亲？不——我们先夺回这座城。"],
    },
  ],
  "celica-novis": [
    {
      speaker: "赛莉卡",
      portraitId: "celica",
      lines: [
        "诺玛神父……我必须去米拉神殿。",
        "三年颗粒无收，我要亲眼问清米拉大人发生了什么。",
      ],
    },
    {
      speaker: "梅伊",
      portraitId: "mae",
      lines: ["赛莉卡！港外有海盗——我们一起上！"],
    },
  ],
  "celica-grieth": [
    {
      speaker: "格里斯",
      lines: [
        "呵呵呵……蠢货。你们是来送死的吗？",
        "让你们见识见识——我格里斯大人的力量！",
      ],
    },
    {
      speaker: "赛莉卡",
      portraitId: "celica",
      lines: ["格里斯要塞里还有被奴役的人。", "我们不会袖手旁观。"],
    },
  ],
  "celica-mila": [
    {
      speaker: "赛莉卡",
      portraitId: "celica",
      lines: ["米拉神殿……雕像破碎了？", "究竟发生了什么……"],
    },
  ],
  "celica-duma-tower": [
    {
      speaker: "杰达",
      lines: [
        "呵呵，索菲亚的公主……我等你很久了。",
        "我是杜马第一使徒——教团之首杰达。",
      ],
    },
    {
      speaker: "赛莉卡",
      portraitId: "celica",
      lines: ["杰达把信徒关在塔里。", "我不会让教团继续亵渎信仰。"],
    },
  ],
  "final-duma": [
    {
      speaker: "杜马",
      lines: [
        "力量……才是真理……",
        "HP 低于 52 时，唯有法尔西昂能打破封印。",
      ],
    },
    {
      speaker: "杰达",
      lines: [
        "不知杜马之力的蠢货……",
        "结界每第4回合才会松动——尽管来吧。",
      ],
    },
    {
      speaker: "阿尔姆",
      portraitId: "alm",
      lines: ["杜马……瓦伦西亚的苦难到此为止。法尔西昂在此！"],
    },
    {
      speaker: "赛莉卡",
      portraitId: "celica",
      lines: ["我们一起。米拉与杜马，终将和解。"],
    },
  ],
  "alm-sofia-port": [
    {
      speaker: "卢卡",
      portraitId: "lukas",
      lines: ["前方是德塞军的南方前哨。", "拿下据点，南索菲亚就敞开了。"],
    },
  ],
  "alm-fleecer": [
    {
      speaker: "托宾",
      portraitId: "tobin",
      lines: ["剪羊毛者之林……山贼又在抢劫商人。", "我们去教训他们。"],
    },
  ],
  "alm-duma-gate": [
    {
      speaker: "阿尔姆",
      portraitId: "alm",
      lines: [
        "杜马之门……没有回头路了。",
        "穿过这扇门，就是邪神的领域。",
      ],
    },
  ],
  "celica-dragons-maw": [
    {
      speaker: "赛莉卡",
      portraitId: "celica",
      lines: [
        "龙之口……死灵龙的巢穴。",
        "没有天使之力很难取胜——带上勇气前进。",
      ],
    },
  ],
  "merge-ready": [
    {
      speaker: "迈森",
      portraitId: "mycen",
      lines: [
        "两军汇合。命运残酷——但你们必须走自己的路。",
        "阿尔姆、赛莉卡……超越我，为了瓦伦西亚。",
      ],
    },
  ],
  "alm-south-zofia-1": [
    {
      speaker: "阿尔姆",
      portraitId: "alm",
      lines: ["南索菲亚的道路并不平静。", "小心德塞的巡逻队。"],
    },
  ],
  "alm-south-zofia-2": [
    {
      speaker: "格雷",
      portraitId: "gray",
      lines: ["前面还有卡哨。", "一口气冲过去！"],
    },
  ],
  "alm-forest-cross": [
    {
      speaker: "克里夫",
      portraitId: "kliff",
      lines: ["岔路口……选错方向就麻烦了。"],
    },
  ],
  "alm-forest-skirmish": [
    {
      speaker: "鲁卡思",
      portraitId: "lukas",
      lines: ["帝国斥候在附近。", "别被发现包围。"],
    },
  ],
  "alm-zofia-forest": [
    {
      speaker: "克莱尔",
      portraitId: "clair",
      lines: ["城外森林里有埋伏。", "飞马可以从上空侦察。"],
    },
  ],
  "alm-northern-gate": [
    {
      speaker: "斯雷德",
      lines: ["死吧，叛军！德塞大人的骑兵会冲散你们！"],
    },
    {
      speaker: "克莱夫",
      portraitId: "clive",
      lines: ["北门一开，索菲亚就自由了。"],
    },
  ],
  "alm-sluice": [
    {
      speaker: "塔塔拉",
      lines: [
        "呵呵呵。戴尔西娅！用奥拉消灭这些蠢货！",
        "向他们展示神之怒！！",
      ],
    },
    {
      speaker: "福赛斯",
      portraitId: "forsyth",
      lines: ["切断水门，切断补给！小心术士塔塔拉。"],
    },
  ],
  "alm-rigel-forest": [
    {
      speaker: "阿尔姆",
      portraitId: "alm",
      lines: ["利格尔的森林……帝国的影子更浓了。"],
    },
  ],
  "alm-rigel-falls": [
    {
      speaker: "派森",
      portraitId: "python",
      lines: ["瀑布后面有巡逻。", "我可不想被浇成落汤鸡。"],
    },
  ],
  "alm-fear-mountain": [
    {
      speaker: "丝尔珂",
      portraitId: "silque",
      lines: ["恐惧之山……米拉的光也照不进这里。"],
    },
  ],
  "alm-fear-shrine": [
    {
      speaker: "阿尔姆",
      portraitId: "alm",
      lines: ["被污染的神殿……我们夺回来。"],
    },
  ],
  "alm-last-bastion": [
    {
      speaker: "玛希尔达",
      portraitId: "mathilda",
      lines: ["守住这座堡垒！", "解放军不能在这里倒下。"],
    },
  ],
  "alm-lost-treescape": [
    {
      speaker: "迈森",
      portraitId: "mycen",
      lines: ["迷失的树海会吞噬粗心的人。", "跟着彼此前进。"],
    },
  ],
  "celica-pirate": [
    {
      speaker: "赛莉卡",
      portraitId: "celica",
      lines: ["港口外有海盗。", "先救下被抓的人。"],
    },
  ],
  "celica-pirate-2": [
    {
      speaker: "赛巴",
      portraitId: "saber",
      lines: ["又是海盗？", "报酬可别少算。"],
    },
  ],
  "celica-pirate-throne": [
    {
      speaker: "海盗王",
      lines: ["敢来惹海盗王达哈的麻烦！我要把你们砍成碎片！"],
    },
    {
      speaker: "巴尔博",
      portraitId: "valbar",
      lines: ["打倒达哈，他的手下就会逃散——上！"],
    },
  ],
  "celica-desert": [
    {
      speaker: "博伊",
      portraitId: "boey",
      lines: ["沙漠行军……注意补给。"],
    },
  ],
  "celica-desert-keep": [
    {
      speaker: "梅伊",
      portraitId: "mae",
      lines: ["沙漠要塞里还有奴隶……快救人！"],
    },
  ],
  "celica-valley": [
    {
      speaker: "赛莉卡",
      portraitId: "celica",
      lines: ["峡谷埋伏着山贼。", "小心两侧峭壁。"],
    },
  ],
  "celica-dolth": [
    {
      speaker: "珍妮",
      portraitId: "genny",
      lines: ["多尔斯砦的魔物……米拉保佑。"],
    },
  ],
  "celica-mila-statue": [
    {
      speaker: "诺玛",
      portraitId: "nomah",
      lines: ["米拉的雕像……愿她仍在守望。"],
    },
  ],
  "celica-duma-tower-1": [
    {
      speaker: "赛莉卡",
      portraitId: "celica",
      lines: ["塔下有石像鬼。", "一层一层往上。"],
    },
  ],
  "celica-duma-tower-3": [
    {
      speaker: "赛莉卡",
      portraitId: "celica",
      lines: ["塔顶近了……杰达就在上面。"],
    },
  ],
  "celica-mire": [
    {
      speaker: "多尔斯",
      lines: [
        "……咯呵呵……污秽的生灵啊，",
        "遵从杰达大人的命令——击退他们！",
      ],
    },
    {
      speaker: "卡缪",
      portraitId: "kamui",
      lines: ["沼泽……别陷进去。死灵龙也在附近。"],
    },
  ],
  "celica-mouth": [
    {
      speaker: "雷欧",
      portraitId: "leo",
      lines: ["洞穴前面就是神殿入口。"],
    },
  ],
  "celica-beast-hunt": [
    {
      speaker: "阿特拉斯",
      portraitId: "atlas",
      lines: ["魔物从神殿方向涌来！"],
    },
  ],
  "celica-fire-skirmish": [
    {
      speaker: "杰西",
      portraitId: "jesse",
      lines: ["火焰魔法……小心脚下。"],
    },
  ],
  "celica-white-door": [
    {
      speaker: "帕奥拉",
      portraitId: "palla",
      lines: ["白之门后是禁地。", "三姐妹，一起上。"],
    },
  ],
  "duma-temple-1": [
    {
      speaker: "阿尔姆",
      portraitId: "alm",
      lines: ["杜马神殿……开始了。"],
    },
  ],
  "duma-temple-2": [
    {
      speaker: "赛莉卡",
      portraitId: "celica",
      lines: ["越往下，气息越重。"],
    },
  ],
  "duma-temple-3": [
    {
      speaker: "杰刚",
      portraitId: "zeke",
      lines: ["石像鬼的翅膀……抬头。"],
    },
  ],
  "duma-temple-4": [
    {
      speaker: "塔齐亚娜",
      portraitId: "tatiana",
      lines: ["……请小心。"],
    },
  ],
  "duma-temple-5": [
    {
      speaker: "阿尔姆",
      portraitId: "alm",
      lines: ["死灵龙……法尔西昂，拜托了。"],
    },
  ],
  "duma-temple-6": [
    {
      speaker: "赛莉卡",
      portraitId: "celica",
      lines: ["门后就是邪神。", "我们一起。"],
    },
  ],
  "celica-coast": [
    {
      speaker: "赛莉卡",
      portraitId: "celica",
      lines: ["索菲亚海岸……海盗封锁了航路。", "我们必须打开前往圣地的路。"],
    },
  ],
  "alm-rigel-plains": [
    {
      speaker: "阿尔姆",
      portraitId: "alm",
      lines: ["利格尔平原上布满帝国军。", "冲破他们，直取王城。"],
    },
  ],
  "alm-dragons-maw": [
    {
      speaker: "迈森",
      portraitId: "mycen",
      lines: ["龙之口有死灵龙盘踞。", "阿尔姆，握紧法尔西昂。"],
    },
  ],
  "alm-border": [
    {
      speaker: "阿尔姆",
      portraitId: "alm",
      lines: ["国境线……过了这里，就再也回不去索菲亚了。", "为了赛莉卡，也为了大家。"],
    },
  ],
  "alm-secret-shrine": [
    {
      speaker: "丝尔珂",
      portraitId: "silque",
      lines: ["秘密神殿回应勇者的祈祷。", "愿米拉赐福于你们。"],
    },
  ],
  "celica-arena": [
    {
      speaker: "赛巴",
      portraitId: "saber",
      lines: ["竞技场只认胜负。", "赢了有赏金——别丢命就行。"],
    },
  ],
  "overworld-skirmish": [
    {
      speaker: "斥候",
      lines: ["游荡敌军出现了！", "消灭他们，保护附近的村庄。"],
    },
  ],
};

/** Spoken when a unit is defeated (bosses get priority boss quotes). */
/** Death lines adapted from NES Gaiden script (Shimizu Hitomi / pegasusknight). */
export const DEATH_QUOTES: Record<string, string> = {
  alm: "可恶……再差一点……",
  celica: "我果然不行……大家，对不起……",
  lukas: "阿尔姆……原谅我……",
  gray: "啊……好人短命原来是真的……",
  tobin: "阿尔姆……我相信你……",
  kliff: "阿尔姆……对不起……",
  clair: "大家……保护好阿尔姆……",
  clive: "梦想还未实现……就倒下了吗……",
  forsyth: "真……真遗憾……",
  python: "啧……是我的错……",
  mathilda: "克莱夫……本想和你安稳度日……",
  silque: "对不起……大家……",
  saber: "切……见鬼……",
  mycen: "阿尔姆、赛莉卡……超越我，为了瓦伦西亚……",
  mae: "真是的！搞砸了……",
  boey: "赛莉卡大人，别为我消沉……",
  genny: "赛莉卡大人……我帮不上忙了……对不起……",
  luthier: "这……也是命运吗……",
  delthea: "不要～～我还不想死……",
  zeke: "原谅我，塔齐亚娜……",
  tatiana: "啊……杰刚大人……",
  nomah: "赛莉卡……还有未竟之事……不可放弃……",
  kamui: "……刀……折了……",
  valbar: "这一生……没有遗憾……",
  leo: "巴尔博……先走一步……",
  atlas: "……兄弟……抱歉……",
  jesse: "……佣金……免了……",
  sonya: "……有趣……就到这……",
  deen: "……刀刃……已钝……",
  catria: "艾丝特……姐姐……",
  palla: "艾丝特……卡秋娅……",
  est: "姐姐……对不起……",
};

/** Boss death / last words adapted from NES Gaiden script. */
export const BOSS_QUOTES: Record<string, string> = {
  德塞: "迈森那家伙……要把索菲亚卖给鲁道夫的小鬼？叛徒……！",
  奴伊芭芭: "巫术……不会……消亡……",
  "奴伊芭芭亲卫": "为主人……献上……",
  杰达: "不知杜马之力的蠢货……你们会后悔……",
  格里斯: "你们高兴去吧！我……居然……呃……",
  海盗王: "敢来惹海盗王达哈……我要把你们砍成碎片……",
  海盗头目: "达哈大人……报仇……",
  古龙: "……吼……",
  杜马: "力量……才是……真理……！",
  鲁道夫: "阿尔姆……我的儿子……原谅我……",
  多尔斯: "愿杜马……保佑……",
  "扉之守护": "白扉……不可……开启……",
  德塞亲信: "德塞大人……快逃……",
  斯雷德: "死吧，叛军……！",
  塔塔拉: "你们以为能打倒我塔塔拉大人……？",
  炎之祭司: "杜马的怒火……降临……",
  高阶祭司: "教团……不会……败给……小孩……",
  杜马卫士: "邪神……不灭……",
  杜马亲卫: "……门后……是……",
};

/** Spoken when a player first engages the boss in combat. */
export const BOSS_BATTLE_QUOTES: Record<string, string> = {
  德塞: "就这点本事？……不过，我德塞可不会轻易倒下！",
  奴伊芭芭: "呵呵……踏入我的领域，就别想活着出去。",
  杰达: "呵呵，索菲亚的公主……我等你很久了。",
  格里斯: "呵呵呵……蠢货。你们是来送死的吗？",
  海盗王: "敢来找海盗王达哈的麻烦！我要把你们砍成碎片！",
  古龙: "……吼————！",
  杜马: "力量……才是一切……！",
  鲁道夫: "阿尔姆……来吧。用你的剑，了结这一切。",
  多尔斯: "……咯呵呵……污秽的生灵啊，遵从杰达大人的命令！",
  斯雷德: "死吧，叛军！",
  塔塔拉: "呵呵呵。戴尔西娅！用奥拉消灭这些蠢货！",
  "扉之守护": "白扉……不可开启……",
};

export function openingForChapter(chapterId: string): DialogueBeat[] {
  return CHAPTER_OPENINGS[chapterId] ?? [];
}

export function deathQuoteFor(unit: {
  name: string;
  characterId?: string;
  boss?: boolean;
}): string | undefined {
  if (unit.boss) {
    const b = BOSS_QUOTES[unit.name];
    if (b) return b;
  }
  if (unit.characterId && DEATH_QUOTES[unit.characterId]) {
    return DEATH_QUOTES[unit.characterId];
  }
  if (unit.boss) return `${unit.name}：……不可……能……`;
  return undefined;
}

export function bossBattleQuoteFor(unit: {
  name: string;
  boss?: boolean;
}): string | undefined {
  if (!unit.boss) return undefined;
  return BOSS_BATTLE_QUOTES[unit.name] ?? `${unit.name}：来吧……！`;
}
