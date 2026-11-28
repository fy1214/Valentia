import { ATLAS_COUNT, atlasIndexForClass } from "../data/sprites";

export const BATTLER_CELL = 48;
/** Idle + mid + strike rows in battler-atlas-*.png */
export const BATTLER_FRAMES = 3;

interface Props {
  classId: string;
  team: "player" | "enemy";
  /** Mirror horizontally so the right-side fighter faces inward. */
  faceLeft?: boolean;
  striking?: boolean;
  hitFlash?: boolean;
  size?: number;
}

/** Large NES class battler for the combat VS strip (idle + mid + strike). */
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
        backgroundPositionX: `-${idx * BATTLER_CELL}px`,
        backgroundPositionY: 0,
        backgroundSize: `${ATLAS_COUNT * BATTLER_CELL}px ${BATTLER_FRAMES * BATTLER_CELL}px`,
      }}
      aria-hidden
    />
  );
}
