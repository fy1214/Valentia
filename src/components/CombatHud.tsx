import type { StatGainKey } from "../engine/growth";
import {
  NesCaret,
  NesDigits,
  NesHeart,
  NesHpPips,
  NesLabel,
  glyphStyle,
} from "./NesHudGlyphs";

export { NesDigits, NesHeart, NesHpPips, NesLabel } from "./NesHudGlyphs";

interface CombatHudSideProps {
  name: string;
  className: string;
  hp: number;
  maxHp: number;
  hit: number;
  atc: number;
  def: number;
  align?: "left" | "right";
}

/** One side of the Gaiden combat strip: heart HP + HIT/ATC/DEF. */
export function CombatHudSide({
  name,
  className,
  hp,
  maxHp,
  hit,
  atc,
  def,
  align = "left",
}: CombatHudSideProps) {
  return (
    <div className={`combat-hud combat-hud--${align}`}>
      <p className="combat-hud__name">{name}</p>
      <p className="combat-hud__class">{className}</p>
      <div className="combat-hud__hp">
        <NesHeart scale={2} />
        <NesDigits value={hp} scale={2} pad={2} />
        <span className="combat-hud__slash">/</span>
        <NesDigits value={maxHp} scale={2} pad={2} />
        <NesHpPips hp={hp} maxHp={maxHp} scale={2} />
      </div>
      <ul className="combat-hud__stats">
        <li>
          <NesLabel kind="hit" />
          <NesDigits value={hit} scale={2} pad={3} />
        </li>
        <li>
          <NesLabel kind="atc" />
          <NesDigits value={atc} scale={2} pad={3} />
        </li>
        <li>
          <NesLabel kind="def" />
          <NesDigits value={def} scale={2} pad={3} />
        </li>
      </ul>
    </div>
  );
}

const GAIN_ORDER: StatGainKey[] = [
  "maxHp",
  "atk",
  "skl",
  "spd",
  "lck",
  "def",
  "res",
];

interface LevelUpPanelProps {
  name: string;
  level: number;
  gains: Partial<Record<StatGainKey, number>>;
  onDismiss: () => void;
}

/** NES Gaiden level-up flash — EXP label, caret gains, bank000 digits. */
export function LevelUpPanel({ name, level, gains, onDismiss }: LevelUpPanelProps) {
  const rows = GAIN_ORDER.filter((k) => (gains[k] ?? 0) > 0);
  return (
    <div className="battle__overlay battle__overlay--level">
      <div className="battle__modal battle__modal--level level-up">
        <div className="level-up__banner" aria-hidden>
          <NesLabel kind="exp" scale={3} />
        </div>
        <p className="level-up__title">レベルアップ</p>
        <h2 className="level-up__name">
          {name}
          <span className="level-up__lv">
            Lv
            <NesDigits value={level} scale={2} pad={2} />
          </span>
        </h2>
        <ul className="level-up__gains">
          {rows.length === 0 ? (
            <li className="level-up__none">——</li>
          ) : (
            rows.map((k) => (
              <li key={k}>
                <GainLabel stat={k} />
                <NesCaret scale={2} />
                <NesDigits value={gains[k] ?? 0} scale={2} />
              </li>
            ))
          )}
        </ul>
        <button type="button" className="title__cta" onClick={onDismiss}>
          继续
        </button>
      </div>
    </div>
  );
}

function GainLabel({ stat }: { stat: StatGainKey }) {
  // Prefer bank000 kanji / ATC / heart where they map cleanly.
  if (stat === "maxHp") return <NesHeart scale={2} />;
  if (stat === "atk") return <NesLabel kind="atc" scale={2} />;
  if (stat === "def") return <NesStatKanji kind="def" />;
  if (stat === "spd") return <NesStatKanji kind="spd" />;
  if (stat === "skl") return <NesStatKanji kind="skl" />;
  const fallback: Record<string, string> = { lck: "幸", res: "魔" };
  return <span className="level-up__fallback">{fallback[stat] ?? stat}</span>;
}

function NesStatKanji({ kind }: { kind: "def" | "spd" | "skl" }) {
  // Row 2 of combat-ui: col1=守 col2=速 col3=技
  const col = kind === "def" ? 1 : kind === "spd" ? 2 : 3;
  return <i className="nes-kanji" style={glyphStyle(col, 2, 2)} aria-hidden />;
}
