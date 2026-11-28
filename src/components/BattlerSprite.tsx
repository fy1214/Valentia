import { ATLAS_COUNT, atlasIndexForClass } from "../data/sprites";

export const BATTLER_CELL = 48;

interface Props {
  classId: string;
  team: "player" | "enemy";
  /** Mirror horizontally so the right-side fighter faces inward. */
  faceLeft?: boolean;
  striking?: boolean;
  hitFlash?: boolean;
  size?: number;
}

/** Large NES class battler for the combat VS strip (idle + strike frames). */
export function BattlerSprite({
  classId,
  team,
  faceLeft,
  striking,
  hitFlash,
  size = BATTLER_CELL,
}: Props) {
  const idx = atlasIndexForClass(classId);
  const sheet =
    team === "player"
      ? "/art/battler-atlas-player.png"
      : "/art/battler-atlas-enemy.png";
  const frameY = striking ? BATTLER_CELL : 0;

  return (
    <span
      className={[
        "battler",
        `battler--${team}`,
        faceLeft ? "battler--face-left" : "",
        striking ? "battler--strike" : "",
        hitFlash ? "battler--hit" : "",
      ].join(" ")}
      style={{
        width: size,
        height: size,
        backgroundImage: `url(${sheet})`,
        backgroundPosition: `-${idx * BATTLER_CELL}px -${frameY}px`,
        backgroundSize: `${ATLAS_COUNT * BATTLER_CELL}px ${2 * BATTLER_CELL}px`,
      }}
      aria-hidden
    />
  );
}
