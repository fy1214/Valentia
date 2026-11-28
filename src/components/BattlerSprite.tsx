import type { CSSProperties } from "react";
import { ATLAS_COUNT, atlasIndexForClass } from "../data/sprites";

export const BATTLER_CELL = 48;
/** Idle + windup + mid + strike + recover rows in battler-atlas-*.png */
export const BATTLER_FRAMES = 5;

interface Props {
  classId: string;
  team: "player" | "enemy";
  /** Mirror horizontally so the right-side fighter faces inward. */
  faceLeft?: boolean;
  striking?: boolean;
  hitFlash?: boolean;
  /** Display size in CSS px (atlas scales with this). */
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
  const cell = size;

  return (
    <span
      className={[
        "battler",
        `battler--${team}`,
        faceLeft ? "battler--face-left" : "",
        striking ? "battler--strike" : "",
        hitFlash ? "battler--hit" : "",
      ].join(" ")}
      style={
        {
          width: cell,
          height: cell,
          backgroundImage: `url(${sheet})`,
          backgroundPositionX: `-${idx * cell}px`,
          backgroundPositionY: 0,
          backgroundSize: `${ATLAS_COUNT * cell}px ${BATTLER_FRAMES * cell}px`,
          // Used by CSS strike frame animation (3 rows).
          ["--battler-cell" as string]: `${cell}px`,
        } as CSSProperties
      }
      aria-hidden
    />
  );
}
