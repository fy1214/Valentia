import type { CSSProperties } from "react";

/** NES bank000 HUD atlas — see scripts/build-combat-ui.py */
const TILE = 8;
const SHEET = "/art/combat-ui.png";
const SHEET_W = 13 * TILE;
const SHEET_H = 2 * TILE;

type LabelKind = "hit" | "atc" | "def" | "exp";

const LABEL_COLS: Record<LabelKind, { start: number; len: number }> = {
  hit: { start: 0, len: 3 },
  atc: { start: 3, len: 3 },
  def: { start: 6, len: 3 },
  exp: { start: 9, len: 4 },
};

function glyphStyle(
  col: number,
  row: number,
  scale: number,
): CSSProperties {
  const s = TILE * scale;
  return {
    width: s,
    height: s,
    backgroundImage: `url(${SHEET})`,
    backgroundRepeat: "no-repeat",
    backgroundSize: `${SHEET_W * scale}px ${SHEET_H * scale}px`,
    backgroundPosition: `-${col * s}px -${row * s}px`,
    imageRendering: "pixelated",
    display: "inline-block",
    flexShrink: 0,
  };
}

/** NES digit string (0-9 only; other chars skipped). */
export function NesDigits({
  value,
  scale = 2,
  pad = 0,
}: {
  value: number | string;
  scale?: number;
  pad?: number;
}) {
  const raw = String(value).replace(/\D/g, "");
  const text = pad > 0 ? raw.padStart(pad, "0") : raw || "0";
  return (
    <span className="nes-digits" aria-hidden>
      {[...text].map((ch, i) => (
        <i key={`${i}-${ch}`} style={glyphStyle(Number(ch), 0, scale)} />
      ))}
    </span>
  );
}

export function NesLabel({
  kind,
  scale = 2,
}: {
  kind: LabelKind;
  scale?: number;
}) {
  const { start, len } = LABEL_COLS[kind];
  return (
    <span className="nes-label" aria-hidden>
      {Array.from({ length: len }, (_, i) => (
        <i key={i} style={glyphStyle(start + i, 1, scale)} />
      ))}
    </span>
  );
}

export function NesHeart({ scale = 2 }: { scale?: number }) {
  return <i className="nes-heart" style={glyphStyle(10, 0, scale)} aria-hidden />;
}

/** Pip HP bar using bank000 meter tiles. */
export function NesHpPips({
  hp,
  maxHp,
  scale = 2,
  maxPips = 10,
}: {
  hp: number;
  maxHp: number;
  scale?: number;
  maxPips?: number;
}) {
  const filled = Math.max(
    0,
    Math.min(maxPips, Math.round((hp / Math.max(1, maxHp)) * maxPips)),
  );
  return (
    <span className="nes-hp-pips" aria-hidden>
      {Array.from({ length: maxPips }, (_, i) => (
        <i key={i} style={glyphStyle(i < filled ? 11 : 12, 0, scale)} />
      ))}
    </span>
  );
}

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
