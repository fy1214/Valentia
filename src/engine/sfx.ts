/**
 * Minimal NES-like UI/combat blips + looping BGM via Web Audio (no asset files).
 * Failures are silent — browsers may block until a user gesture.
 */

type SfxKind = "select" | "move" | "hit" | "crit" | "levelup" | "ok" | "cancel";
type BgmKind = "map" | "battle" | "dungeon" | "none";

let ctx: AudioContext | null = null;
let bgmTimer: number | null = null;
let bgmKind: BgmKind = "none";
let bgmStep = 0;

function audio(): AudioContext | null {
  if (typeof window === "undefined") return null;
  try {
    if (!ctx) {
      const AC =
        window.AudioContext ||
        (window as unknown as { webkitAudioContext?: typeof AudioContext })
          .webkitAudioContext;
      if (!AC) return null;
      ctx = new AC();
    }
    if (ctx.state === "suspended") void ctx.resume();
    return ctx;
  } catch {
    return null;
  }
}

function tone(
  freq: number,
  dur: number,
  type: OscillatorType,
  gain = 0.05,
  slideTo?: number,
) {
  const ac = audio();
  if (!ac) return;
  const t0 = ac.currentTime;
  const osc = ac.createOscillator();
  const g = ac.createGain();
  osc.type = type;
  osc.frequency.setValueAtTime(freq, t0);
  if (slideTo != null) {
    osc.frequency.exponentialRampToValueAtTime(Math.max(20, slideTo), t0 + dur);
  }
  g.gain.setValueAtTime(gain, t0);
  g.gain.exponentialRampToValueAtTime(0.0001, t0 + dur);
  osc.connect(g);
  g.connect(ac.destination);
  osc.start(t0);
  osc.stop(t0 + dur + 0.02);
}

const PLAY: Record<SfxKind, () => void> = {
  select: () => tone(520, 0.05, "square", 0.04),
  move: () => tone(280, 0.04, "triangle", 0.035),
  hit: () => tone(160, 0.08, "sawtooth", 0.06, 80),
  crit: () => {
    tone(440, 0.06, "square", 0.05);
    tone(660, 0.1, "square", 0.04);
  },
  levelup: () => {
    tone(392, 0.08, "square", 0.045);
    setTimeout(() => tone(523, 0.08, "square", 0.045), 70);
    setTimeout(() => tone(659, 0.12, "square", 0.05), 140);
  },
  ok: () => tone(600, 0.07, "square", 0.04, 800),
  cancel: () => tone(220, 0.06, "triangle", 0.035, 140),
};

export function playSfx(kind: SfxKind) {
  try {
    PLAY[kind]();
  } catch {
    /* ignore */
  }
}

export function unlockAudio() {
  audio();
}

/** Simple square-wave loops approximating NES map / battle / dungeon themes. */
const MAP_PHRASE = [392, 440, 494, 523, 494, 440, 392, 330];
const BATTLE_PHRASE = [262, 330, 392, 330, 294, 349, 392, 523, 494, 440, 392, 330];
const DUNGEON_PHRASE = [220, 247, 262, 196, 220, 175, 196, 165];

function tickBgm() {
  if (bgmKind === "none") return;
  const phrase =
    bgmKind === "map"
      ? MAP_PHRASE
      : bgmKind === "dungeon"
        ? DUNGEON_PHRASE
        : BATTLE_PHRASE;
  const freq = phrase[bgmStep % phrase.length]!;
  const gain = bgmKind === "battle" ? 0.022 : bgmKind === "dungeon" ? 0.016 : 0.018;
  const dur = bgmKind === "battle" ? 0.12 : bgmKind === "dungeon" ? 0.2 : 0.16;
  tone(freq, dur, "square", gain);
  // soft bass every other step
  if (bgmStep % 2 === 0) {
    tone(freq / 2, dur + 0.02, "triangle", gain * 0.7);
  }
  bgmStep += 1;
}

export function stopBgm() {
  if (bgmTimer != null) {
    clearInterval(bgmTimer);
    bgmTimer = null;
  }
  bgmKind = "none";
  bgmStep = 0;
}

export function startBgm(kind: Exclude<BgmKind, "none">) {
  unlockAudio();
  if (bgmKind === kind && bgmTimer != null) return;
  stopBgm();
  bgmKind = kind;
  bgmStep = 0;
  tickBgm();
  const ms = kind === "map" ? 220 : kind === "dungeon" ? 280 : 160;
  bgmTimer = window.setInterval(tickBgm, ms);
}
