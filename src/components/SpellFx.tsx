import type { CSSProperties } from "react";

const FRAMES = 4;
const PALETTE_ROW: Record<string, number> = {
  fire: 0,
  thunder: 1,
  holy: 2,
  dark: 3,
  arcane: 4,
};

interface Props {
  palette: string;
  /** Display size in CSS px. */
  size?: number;
  className?: string;
}

/** CHR-based spell/projectile flash (bank001 orbs, palette-tinted). */
export function SpellFx({ palette, size = 48, className = "" }: Props) {
  const row = PALETTE_ROW[palette] ?? PALETTE_ROW.arcane!;
  const style: CSSProperties = {
    width: size,
    height: size,
    backgroundImage: "url(/art/spell-fx.png)",
    backgroundRepeat: "no-repeat",
    backgroundSize: `${FRAMES * size}px ${5 * size}px`,
    backgroundPositionY: `-${row * size}px`,
    imageRendering: "pixelated",
    // CSS anim steps through X
    ["--spell-fx-size" as string]: `${size}px`,
  };
  return (
    <span
      className={`spell-fx spell-fx--${palette} ${className}`.trim()}
      style={style}
      aria-hidden
    />
  );
}
