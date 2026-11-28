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
  | "miss"
  | "combat"
  | "levelup"
  | "promote"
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

/** Duty-cycle-ish pulse: two detuned squares for thicker NES lead. */
function pulse(freq: number, dur: number, gain = 0.04) {
  tone(freq, dur, "square", gain);
  tone(freq * 1.002, dur, "square", gain * 0.35);
}

/** Short noise burst (hit / crash) via buffer noise. */
function noiseBurst(dur = 0.08, gain = 0.04, cutoff = 1200) {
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
  filter.frequency.value = cutoff;
  g.gain.setValueAtTime(gain, t0);
  g.gain.exponentialRampToValueAtTime(0.0001, t0 + dur);
  src.connect(filter);
  filter.connect(g);
  g.connect(ac.destination);
  src.start(t0);
  src.stop(t0 + dur);
}

const PLAY: Record<SfxKind, () => void> = {
  select: () => pulse(520, 0.05, 0.038),
  move: () => tone(280, 0.04, "triangle", 0.035),
  hit: () => {
    tone(160, 0.08, "sawtooth", 0.05, 80);
    noiseBurst(0.06, 0.035, 900);
  },
  crit: () => {
    pulse(440, 0.06, 0.048);
    pulse(660, 0.1, 0.04);
    noiseBurst(0.09, 0.04, 1600);
  },
  miss: () => {
    tone(220, 0.05, "triangle", 0.03, 110);
    noiseBurst(0.04, 0.02, 600);
  },
  /** VS scene open — short NES combat sting. */
  combat: () => {
    pulse(330, 0.06, 0.04);
    setTimeout(() => pulse(440, 0.07, 0.038), 45);
    setTimeout(() => noiseBurst(0.05, 0.02, 1400), 70);
  },
  levelup: () => {
    // Gaiden-ish ascending fanfare (not a ROM dump).
    [262, 330, 392, 523, 659, 784].forEach((f, i) => {
      setTimeout(() => pulse(f, 0.1, 0.04 + i * 0.002), i * 75);
    });
    setTimeout(() => noiseBurst(0.06, 0.015, 1800), 480);
  },
  /** Shrine class-change — brighter rising fifths than level-up. */
  promote: () => {
    [330, 392, 494, 659, 784, 988].forEach((f, i) => {
      setTimeout(() => pulse(f, 0.11, 0.045), i * 85);
    });
    setTimeout(() => {
      pulse(1175, 0.18, 0.05);
      noiseBurst(0.08, 0.02, 2000);
    }, 540);
  },
  ok: () => pulse(600, 0.07, 0.038),
  cancel: () => tone(220, 0.06, "triangle", 0.035, 140),
  fanfare: () => {
    [523, 659, 784, 1046].forEach((f, i) => {
      setTimeout(() => pulse(f, 0.12, 0.042), i * 90);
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
 * not ROM dumps). Pulse lead + triangle bass + sparse noise hats.
 */
const TITLE_PHRASE = [
  392, 392, 440, 494, 523, 494, 440, 392, 349, 392, 330, 294, 262, 294, 330, 349,
];
const TITLE_BASS = [
  196, 196, 220, 247, 262, 247, 220, 196, 175, 196, 165, 147, 131, 147, 165, 175,
];
const MAP_PHRASE = [
  392, 440, 494, 523, 587, 523, 494, 440, 392, 349, 330, 349, 392, 440, 392, 330,
  294, 330, 349, 392, 440, 494, 440, 392,
];
const MAP_BASS = [
  196, 220, 247, 262, 294, 262, 247, 220, 196, 175, 165, 175, 196, 220, 196, 165,
  147, 165, 175, 196, 220, 247, 220, 196,
];
/** Driving battle motif — syncopated pulses like FE2 map combat cues. */
const BATTLE_PHRASE = [
  392, 0, 392, 523, 494, 0, 440, 392, 330, 0, 349, 392, 440, 523, 0, 494,
  392, 330, 262, 0, 294, 330, 349, 392, 330, 0, 294, 262, 247, 262, 294, 330,
];
const BATTLE_BASS = [
  98, 98, 98, 131, 123, 123, 110, 98, 82, 82, 87, 98, 110, 131, 131, 123,
  98, 82, 65, 65, 73, 82, 87, 98, 82, 82, 73, 65, 61, 65, 73, 82,
];
const DUNGEON_PHRASE = [
  196, 220, 233, 247, 262, 247, 233, 220, 196, 175, 165, 175, 196, 220, 196, 147,
];
const DUNGEON_BASS = [
  98, 110, 116, 123, 131, 123, 116, 110, 98, 87, 82, 87, 98, 110, 98, 73,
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
  const bass =
    bgmKind === "title"
      ? TITLE_BASS
      : bgmKind === "map"
        ? MAP_BASS
        : bgmKind === "dungeon"
          ? DUNGEON_BASS
          : BATTLE_BASS;
  const i = bgmStep % phrase.length;
  const freq = phrase[i]!;
  const bassFreq = bass[i % bass.length]!;
  const gain =
    bgmKind === "battle"
      ? 0.026
      : bgmKind === "dungeon"
        ? 0.016
        : bgmKind === "title"
          ? 0.02
          : 0.018;
  const dur =
    bgmKind === "battle"
      ? 0.095
      : bgmKind === "dungeon"
        ? 0.2
        : bgmKind === "title"
          ? 0.15
          : 0.15;
  // Rest (0) = silence on lead; bass still anchors the bar.
  if (freq > 0) {
    pulse(freq, dur, gain);
  }
  if (bgmStep % 2 === 0 && bassFreq > 0) {
    tone(bassFreq, dur + 0.04, "triangle", gain * 0.7);
  }
  // Battle: sparse noise hats on off-beats
  if (bgmKind === "battle" && bgmStep % 4 === 3) {
    noiseBurst(0.035, 0.011, 2400);
  }
  // Dungeon: low rumble every bar
  if (bgmKind === "dungeon" && bgmStep % 8 === 0) {
    noiseBurst(0.12, 0.01, 280);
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
    kind === "map" ? 200 : kind === "dungeon" ? 280 : kind === "title" ? 210 : 130;
  bgmTimer = window.setInterval(tickBgm, ms);
}
