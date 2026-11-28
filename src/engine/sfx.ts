/**
 * NES-like UI/combat blips + looping BGM via Web Audio (no asset files).
 * Square/triangle/noise channels approximate Gaiden's 2A03 feel.
 * Failures are silent — browsers may block until a user gesture.
 */

type SfxKind =
  | "select"
  | "move"
  | "hit"
  | "crit"
  | "levelup"
  | "ok"
  | "cancel"
  | "fanfare";
type BgmKind = "title" | "map" | "battle" | "dungeon" | "none";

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

/** Short noise burst (hit / crash) via detuned saw pair. */
function noiseBurst(dur = 0.08, gain = 0.04) {
  const ac = audio();
  if (!ac) return;
  const t0 = ac.currentTime;
  const buf = ac.createBuffer(1, ac.sampleRate * dur, ac.sampleRate);
  const data = buf.getChannelData(0);
  for (let i = 0; i < data.length; i++) data[i] = Math.random() * 2 - 1;
  const src = ac.createBufferSource();
  src.buffer = buf;
  const g = ac.createGain();
  const filter = ac.createBiquadFilter();
  filter.type = "bandpass";
  filter.frequency.value = 1200;
  g.gain.setValueAtTime(gain, t0);
  g.gain.exponentialRampToValueAtTime(0.0001, t0 + dur);
  src.connect(filter);
  filter.connect(g);
  g.connect(ac.destination);
  src.start(t0);
  src.stop(t0 + dur);
}

const PLAY: Record<SfxKind, () => void> = {
  select: () => tone(520, 0.05, "square", 0.04),
  move: () => tone(280, 0.04, "triangle", 0.035),
  hit: () => {
    tone(160, 0.08, "sawtooth", 0.05, 80);
    noiseBurst(0.06, 0.035);
  },
  crit: () => {
    tone(440, 0.06, "square", 0.05);
    tone(660, 0.1, "square", 0.04);
    noiseBurst(0.09, 0.04);
  },
  levelup: () => {
    tone(392, 0.08, "square", 0.045);
    setTimeout(() => tone(523, 0.08, "square", 0.045), 70);
    setTimeout(() => tone(659, 0.12, "square", 0.05), 140);
  },
  ok: () => tone(600, 0.07, "square", 0.04, 800),
  cancel: () => tone(220, 0.06, "triangle", 0.035, 140),
  fanfare: () => {
    [523, 659, 784, 1046].forEach((f, i) => {
      setTimeout(() => tone(f, 0.12, "square", 0.045), i * 90);
    });
  },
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

/**
 * Longer phrase loops in Gaiden's mood (original square-wave motifs —
 * not ROM dumps). Pulse lead + triangle bass.
 */
const TITLE_PHRASE = [
  392, 392, 440, 494, 523, 494, 440, 392, 349, 392, 330, 294, 262, 294, 330, 349,
];
const MAP_PHRASE = [
  392, 440, 494, 523, 587, 523, 494, 440, 392, 349, 330, 349, 392, 440, 392, 330,
  294, 330, 349, 392, 440, 494, 440, 392,
];
const BATTLE_PHRASE = [
  262, 330, 392, 523, 494, 440, 392, 330, 294, 349, 392, 440, 523, 494, 392, 330,
  262, 294, 330, 392, 349, 330, 294, 262,
];
const DUNGEON_PHRASE = [
  196, 220, 233, 247, 262, 247, 233, 220, 196, 175, 165, 175, 196, 220, 196, 147,
];

function tickBgm() {
  if (bgmKind === "none") return;
  const phrase =
    bgmKind === "title"
      ? TITLE_PHRASE
      : bgmKind === "map"
        ? MAP_PHRASE
        : bgmKind === "dungeon"
          ? DUNGEON_PHRASE
          : BATTLE_PHRASE;
  const freq = phrase[bgmStep % phrase.length]!;
  const gain =
    bgmKind === "battle"
      ? 0.024
      : bgmKind === "dungeon"
        ? 0.016
        : bgmKind === "title"
          ? 0.02
          : 0.018;
  const dur =
    bgmKind === "battle"
      ? 0.11
      : bgmKind === "dungeon"
        ? 0.2
        : bgmKind === "title"
          ? 0.15
          : 0.15;
  // Pulse lead (square) + soft triangle bass — 2A03-ish layering.
  tone(freq, dur, "square", gain);
  if (bgmStep % 2 === 0) {
    tone(freq / 2, dur + 0.03, "triangle", gain * 0.65);
  }
  // Battle: sparse noise hats
  if (bgmKind === "battle" && bgmStep % 4 === 3) {
    noiseBurst(0.04, 0.012);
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
  const ms =
    kind === "map" ? 200 : kind === "dungeon" ? 280 : kind === "title" ? 210 : 150;
  bgmTimer = window.setInterval(tickBgm, ms);
}
