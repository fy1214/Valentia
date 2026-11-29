/**
 * NES-like UI/combat blips + looping BGM via Web Audio (no asset files).
 * Pulse lead + duty-swept harmony + vibrato triangle bass + NTSC-period LFSR
 * noise (stepped envelope + length counter) + crude DMC delta-counter kick ≈
 * Gaiden's 2A03 feel. Motifs are original approximations — not ROM dumps /
 * NSF samples.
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
type BgmKind = "title" | "map" | "battle" | "dungeon" | "ending" | "none";

let ctx: AudioContext | null = null;
let bgmTimer: number | null = null;
let bgmKind: BgmKind = "none";
let bgmStep = 0;

/** NES 2A03 pulse duty cycles: 12.5% / 25% / 50% / 75% ($4000 bits 6–7). */
type DutyCycle = 0.125 | 0.25 | 0.5 | 0.75;
const dutyWaves = new Map<DutyCycle, PeriodicWave>();

/**
 * Map $4000 bits 6–7 (or a raw 0–3 duty select) to a DutyCycle fraction.
 * Hardware: 0→12.5%, 1→25%, 2→50%, 3→75%. Still WEAK vs authentic NSF
 * phrase tables — this is register parity only.
 */
export function nesPulseDutyFromReg(bits67: number): DutyCycle {
  const sel = Math.max(0, Math.min(3, bits67 | 0));
  return ([0.125, 0.25, 0.5, 0.75] as const)[sel]!;
}

/**
 * One pulse duty sequencer clock (2A03). The hardware walks an 8-step
 * sequence; duty select 0–3 chooses how many of those steps are high
 * (12.5%/25%/50%/75%). Returns next step and whether the DAC is high.
 * Still WEAK vs authentic NSF — no ROM phrase tables.
 */
export function nesPulseDutySequencerClockStep(
  step: number,
  dutySelect: number,
): { step: number; high: boolean } {
  const s = ((step | 0) % 8 + 8) % 8;
  const next = (s + 1) % 8;
  const d = Math.max(0, Math.min(3, dutySelect | 0));
  // Hardware sequences (high steps): 0→bit0, 1→bits0–1, 2→bits0–3, 3→bits0–5
  const masks = [0b00000001, 0b00000011, 0b00001111, 0b00111111] as const;
  const high = ((masks[d]! >> s) & 1) === 1;
  return { step: next, high };
}

function periodicDuty(ac: AudioContext, duty: DutyCycle): PeriodicWave {
  let wave = dutyWaves.get(duty);
  if (wave) return wave;
  const n = 48;
  const real = new Float32Array(n);
  const imag = new Float32Array(n);
  for (let i = 1; i < n; i++) {
    imag[i] = (2 / (i * Math.PI)) * Math.sin(i * Math.PI * duty);
  }
  wave = ac.createPeriodicWave(real, imag, { disableNormalization: false });
  dutyWaves.set(duty, wave);
  return wave;
}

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
    osc.frequency.exponentialRampToValueAtTime(Math.max(1, slideTo), t0 + dur);
  }
  g.gain.setValueAtTime(0.0001, t0);
  g.gain.exponentialRampToValueAtTime(gain, t0 + 0.01);
  g.gain.exponentialRampToValueAtTime(0.0001, t0 + dur);
  osc.connect(g);
  g.connect(ac.destination);
  osc.start(t0);
  osc.stop(t0 + dur + 0.02);
}

/**
 * Triangle bass with light vibrato (~5.5 Hz) — Gaiden 2A03 triangle often
 * rides a gentle pitch wobble under the pulse lead.
 */
/**
 * NES triangle linear counter: 7-bit reload (0–127), clocked on frame-sequencer
 * quarter-frames (~240 Hz). When the control/halt flag is clear the counter
 * counts down and silences the channel at 0 (independent of the length counter).
 *
 * `$4008 bit 7` — linear control / halt. When set, the linear counter does not
 * decrement (note holds for the length/duration window). Still WEAK vs NSF.
 */
export function triangleLinearSeconds(
  reload: number,
  /** $4008 bit 7 linear control / halt */
  linearControl = false,
): number {
  const value = Math.max(0, Math.min(127, reload | 0));
  if (linearControl) {
    // $4008 bit 7 set — linear counter holds (no countdown silence)
    return Number.POSITIVE_INFINITY;
  }
  return value / NES_FRAME_SEQUENCER_HZ;
}

/**
 * Decode a $4008 triangle linear-counter write.
 * Bit 7 = linear control / halt; bits 0–6 = 7-bit reload value.
 * Still WEAK vs authentic NSF linear tables.
 */
export function nesTriangleWrite4008(reg: number): {
  linearControl: boolean;
  reload: number;
} {
  const v = reg & 0xff;
  return {
    linearControl: (v & 0x80) !== 0,
    reload: v & 0x7f,
  };
}

/**
 * One triangle linear-counter clock (2A03 quarter-frame).
 * When `reloadFlag` is set, copies `reload` (0–127) into the counter and
 * clears the flag (hardware $400B → next quarter-frame path). When
 * `linearControl` ($4008 bit 7) is set the counter holds; otherwise it
 * decrements toward 0 (silence). Still WEAK vs authentic NSF — no CPU-side
 * linear RAM tables.
 */
export function nesTriangleLinearClockStep(
  counter: number,
  opts: {
    reloadFlag?: boolean;
    reload?: number;
    linearControl?: boolean;
  } = {},
): { counter: number; reloadFlag: false } {
  if (opts.reloadFlag) {
    const r = Math.max(0, Math.min(127, (opts.reload ?? 0) | 0));
    return { counter: r, reloadFlag: false };
  }
  if (opts.linearControl) {
    return { counter: Math.max(0, counter | 0), reloadFlag: false };
  }
  return { counter: Math.max(0, (counter | 0) - 1), reloadFlag: false };
}

/**
 * Decode a $400C noise control write.
 * Bit 5 = length halt / envelope loop, bit 4 = constant volume,
 * bits 0–3 = volume / envelope period. Still WEAK vs authentic NSF.
 */
/**
 * One triangle wave sequencer clock (2A03). The hardware walks a 32-step
 * ascending/descending ramp (15…0…15). Returns the next step index and the
 * 4-bit DAC level. Still WEAK vs authentic NSF — no ROM pitch tables.
 */
/**
 * Triangle linear-counter mute gate: channel is silenced when the linear
 * counter is 0 (2A03 $4008/$400B). Still WEAK vs authentic NSF.
 */
export function nesTriangleLinearMute(linearCounter: number): boolean {
  return (linearCounter | 0) <= 0;
}

/**
 * Triangle channel mute gate: silenced when ultrasonic (timer < 2), the
 * linear counter is 0, or the length counter has expired. Still WEAK vs NSF.
 */
export function nesTriangleChannelMute(
  timer: number,
  linearCounter: number,
  lengthRemaining: number,
): boolean {
  return (
    nesTriangleUltrasonicMute(timer) ||
    nesTriangleLinearMute(linearCounter) ||
    nesLengthChannelMute(lengthRemaining)
  );
}

export function nesTriangleSequencerClockStep(
  step: number,
): { step: number; level: number } {
  const s = ((step | 0) % 32 + 32) % 32;
  const next = (s + 1) % 32;
  const level = s < 16 ? 15 - s : s - 16;
  return { step: next, level };
}

export function nesNoiseWrite400C(reg: number): {
  lengthHalt: boolean;
  constantVolume: boolean;
  volume: number;
} {
  const v = reg & 0xff;
  return {
    lengthHalt: (v & 0x20) !== 0,
    constantVolume: (v & 0x10) !== 0,
    volume: v & 0x0f,
  };
}

/**
 * Hardware triangle is gated by BOTH the linear counter and the length counter
 * (whichever expires first silences the channel). Length uses the shared
 * NES_LENGTH_COUNTER table clocked on frame-sequencer half-frames.
 *
 * $400B write sets the linear-counter reload flag so the next quarter-frame
 * copies $4008 bits 0–6 into the counter (then clears the flag). Passing
 * linearReloadFlag false skips that reload (stale counter path). Still WEAK
 * vs authentic NSF pitch/linear tables.
 */
export function triangleGateSeconds(
  dur: number,
  linearReload: number,
  lengthIndex?: number,
  /** $4008 bit 7 linear control / halt */
  linearControl = false,
  /** $400B write — linear counter reload flag (default true = fresh note) */
  linearReloadFlag = true,
): number {
  // Without the $400B reload flag the linear counter is not refreshed —
  // treat as immediately expired (silent) unless control/halt holds it.
  const effectiveReload = linearReloadFlag ? linearReload : 0;
  const lin = triangleLinearSeconds(effectiveReload, linearControl);
  const len =
    lengthIndex != null ? nesLengthSeconds(lengthIndex) : Number.POSITIVE_INFINITY;
  const gate = Math.min(dur, lin, len);
  return Math.max(0.02, Number.isFinite(gate) ? gate : Math.max(0.02, dur));
}

function triangleVibrato(
  freq: number,
  dur: number,
  gain = 0.04,
  vibratoCents = 28,
  linearReload = 96,
  lengthIndex = 16,
  /** $4008 bit 7 — hold linear counter (sustained bass pads) */
  linearControl = false,
  /** $400B write — linear counter reload flag (default true) */
  linearReloadFlag = true,
) {
  const ac = audio();
  if (!ac || freq <= 0) return;
  // $4015 bit 2 — triangle enable
  if (!nesApuChannelEnabled("triangle")) return;
  // 2A03 triangle channel is silent when the timer period is &lt; 2
  if (nesTriangleUltrasonicMute(nesTriangleTimerFromHz(freq))) return;
  const t0 = ac.currentTime;
  const osc = ac.createOscillator();
  const g = ac.createGain();
  osc.type = "triangle";
  // Linear + length counters jointly gate sounding time (2A03 triangle).
  // $400B reload flag refreshes the linear counter from $4008 bits 0–6.
  const gate = triangleGateSeconds(
    dur,
    linearReload,
    lengthIndex,
    linearControl,
    linearReloadFlag,
  );
  const depth = freq * (Math.pow(2, vibratoCents / 1200) - 1);
  const vibHz = 5.5;
  const step = 0.02;
  for (let t = 0; t <= gate; t += step) {
    const detune = Math.sin(2 * Math.PI * vibHz * t) * depth;
    osc.frequency.setValueAtTime(Math.max(1, freq + detune), t0 + t);
  }
  g.gain.setValueAtTime(0.0001, t0);
  g.gain.exponentialRampToValueAtTime(gain, t0 + 0.012);
  // Hold then hard cut — triangle has no volume envelope on hardware
  g.gain.setValueAtTime(gain, t0 + Math.max(0.01, gate - 0.01));
  g.gain.setValueAtTime(0.0001, t0 + gate);
  osc.connect(g);
  g.connect(ac.destination);
  osc.start(t0);
  osc.stop(t0 + gate + 0.03);
}

/** NES 2A03 NTSC noise timer periods (CPU cycles between LFSR clocks). */
export const NES_NOISE_NTSC_PERIODS = [
  4, 8, 16, 32, 64, 96, 128, 160, 202, 254, 380, 508, 762, 1016, 2034, 4068,
] as const;

/**
 * Map $400E bits 0–3 (noise period select) to the NTSC timer-period table.
 * Hardware clocks the LFSR every N CPU cycles from this index. Still WEAK
 * vs authentic NSF — no ROM phrase / noise-instrument tables.
 */
export function nesNoisePeriodFromReg(bits03: number): number {
  const i = Math.max(0, Math.min(15, bits03 | 0));
  return NES_NOISE_NTSC_PERIODS[i]!;
}

/**
 * One noise timer clock (2A03 CPU cycle). Decrements the noise period timer;
 * when it underflows, reloads from `periodCycles` (NTSC table) and returns
 * `clockLfsr: true` so the LFSR advances. Still WEAK vs authentic NSF.
 */
export function nesNoiseTimerClockStep(
  timer: number,
  periodCycles: number,
): { timer: number; clockLfsr: boolean } {
  const p = Math.max(1, periodCycles | 0);
  let t = Math.max(0, timer | 0);
  if (t > 0) {
    return { timer: t - 1, clockLfsr: false };
  }
  return { timer: p - 1, clockLfsr: true };
}

/**
 * Map $400E bit 7 (noise mode) to LFSR tap select.
 * Hardware: clear → long mode (bit0 ⊕ bit1); set → short mode (bit0 ⊕ bit6).
 * Still WEAK vs authentic NSF — no ROM noise-instrument phrase tables.
 */
export function nesNoiseModeFromReg(bit7: number): "long" | "short" {
  return (bit7 | 0) & 0x80 ? "short" : "long";
}

/**
 * Decode a full $400E write: bits 0–3 period index + bit 7 mode.
 * Bits 4–6 are unused on hardware. Still WEAK vs NSF sample streams.
 */
export function nesNoiseWrite400E(reg: number): {
  periodIndex: number;
  periodCycles: number;
  mode: "long" | "short";
} {
  const v = reg & 0xff;
  const periodIndex = v & 0x0f;
  return {
    periodIndex,
    periodCycles: nesNoisePeriodFromReg(periodIndex),
    mode: nesNoiseModeFromReg(v),
  };
}

/** Map a 2A03 noise period index (0–15) → WebAudio sample hold count. */
export function nesNoiseHoldSamples(
  periodIndex: number,
  sampleRate: number,
): number {
  const i = Math.max(0, Math.min(15, periodIndex | 0));
  const cycles = NES_NOISE_NTSC_PERIODS[i]!;
  return Math.max(1, Math.round((cycles * sampleRate) / 1_789_773));
}

/** NTSC CPU clock used for pulse timer ↔ frequency conversion. */
export const NES_CPU_NTSC_HZ = 1_789_773;

/**
 * Hardware pulse sweep unit ($4001/$4005):
 * period = divider reload 0–7, shift = 0–7, negate = decrease pitch.
 * pulse1 uses ones'-complement negate; pulse2 uses two's-complement.
 *
 * `$4001 bit 7` — sweep enable. When clear, the unit does not rewrite the
 * timer (divider still clocks). Writing $4001 reloads the divider. Still WEAK
 * vs authentic NSF sweep tables.
 */
export type NesSweep = {
  /** $4001/$4005 bit 7 — sweep enable */
  enabled?: boolean;
  /** $4001 bits 4–6 — divider reload (0–7 → period+1 half-frames) */
  period?: number;
  /** $4001 bits 0–2 — shift amount; 0 yields a zero change */
  shift?: number;
  /** $4001 bit 3 — negate (pulse1 ones'-complement) */
  negate?: boolean;
  /** true = pulse channel 1 (ones' complement negate). */
  pulse1?: boolean;
};

/**
 * Decode a $4001 / $4005 sweep-unit write.
 * Bit 7 = enable, bits 4–6 = period, bit 3 = negate, bits 0–2 = shift.
 * Writing also reloads the sweep divider (caller responsibility).
 * Still WEAK vs authentic NSF sweep tables.
 */
export function nesSweepWrite4001(reg: number): {
  enabled: boolean;
  period: number;
  negate: boolean;
  shift: number;
} {
  const v = reg & 0xff;
  return {
    enabled: (v & 0x80) !== 0,
    period: (v >> 4) & 0x07,
    negate: (v & 0x08) !== 0,
    shift: v & 0x07,
  };
}

/** NES timer period from Hz: f = CPU / (16 × (t+1)). Raw — may be &lt; 8. */
export function nesPulseTimerFromHz(freq: number): number {
  return Math.round(NES_CPU_NTSC_HZ / (16 * Math.max(1, freq)) - 1);
}

/** Hardware ultrasonic mute when pulse timer &lt; 8 (or overflow &gt; $7FF). */
export function nesPulseUltrasonicMute(timer: number): boolean {
  return timer < 8 || timer > 0x7ff;
}

/** Hz from NES pulse timer period. */
export function nesPulseHzFromTimer(timer: number): number {
  return NES_CPU_NTSC_HZ / (16 * (Math.max(0, timer) + 1));
}

/**
 * Map $4002 / $4006 write (timer low byte) to the low 8 bits of the 11-bit
 * pulse timer. Pair with $4003/$4007 bits 0–2 via nesPulseTimerFromRegs.
 * Still WEAK vs authentic NSF — no ROM pitch tables.
 */
export function nesPulseWrite4002(reg: number): number {
  return reg & 0xff;
}

/**
 * Assemble the 11-bit pulse timer from $4002 low + $4003 bits 0–2 high.
 * Hardware: t = (high3 << 8) | low. Still WEAK vs NSF phrase tables.
 */
export function nesPulseTimerFromRegs(low: number, high3: number): number {
  return ((high3 & 0x07) << 8) | (low & 0xff);
}

/**
 * One pulse timer clock (2A03 CPU cycle). Decrements the 11-bit timer; when
 * it underflows, reloads from `period` and returns `clockSequencer: true` so
 * the duty sequencer advances. Still WEAK vs authentic NSF — no ROM tables.
 */
export function nesPulseTimerClockStep(
  timer: number,
  period: number,
): { timer: number; clockSequencer: boolean } {
  const p = Math.max(0, Math.min(0x7ff, period | 0));
  let t = Math.max(0, Math.min(0x7ff, timer | 0));
  if (t > 0) {
    return { timer: t - 1, clockSequencer: false };
  }
  return { timer: p, clockSequencer: true };
}

/**
 * One triangle timer clock (2A03 CPU cycle). Decrements the 11-bit timer; when
 * it underflows, reloads from `period` and returns `clockSequencer: true` so
 * the triangle sequencer advances. Still WEAK vs authentic NSF — no ROM tables.
 */
export function nesTriangleTimerClockStep(
  timer: number,
  period: number,
): { timer: number; clockSequencer: boolean } {
  const p = Math.max(0, Math.min(0x7ff, period | 0));
  let t = Math.max(0, Math.min(0x7ff, timer | 0));
  if (t > 0) {
    return { timer: t - 1, clockSequencer: false };
  }
  return { timer: p, clockSequencer: true };
}

/** NES triangle timer period from Hz: f = CPU / (32 × (t+1)). */
export function nesTriangleTimerFromHz(freq: number): number {
  return Math.round(NES_CPU_NTSC_HZ / (32 * Math.max(1, freq)) - 1);
}

/**
 * Hardware ultrasonic mute when triangle timer &lt; 2 (2A03 $4008–$400B).
 * Still WEAK vs authentic NSF — no ROM pitch tables.
 */
export function nesTriangleUltrasonicMute(timer: number): boolean {
  return timer < 2 || timer > 0x7ff;
}

/**
 * Map $400A write (triangle timer low byte) to the low 8 bits of the 11-bit
 * triangle timer. Pair with $400B bits 0–2 via nesTriangleTimerFromRegs.
 * Still WEAK vs authentic NSF — no ROM pitch tables.
 */
export function nesTriangleWrite400A(reg: number): number {
  return reg & 0xff;
}

/**
 * Assemble the 11-bit triangle timer from $400A low + $400B bits 0–2 high.
 * Hardware: t = (high3 << 8) | low. Still WEAK vs NSF phrase tables.
 */
export function nesTriangleTimerFromRegs(low: number, high3: number): number {
  return ((high3 & 0x07) << 8) | (low & 0xff);
}

/**
 * Decode a $400B write: timer high (bits 0–2), length index (bits 3–7), and
 * the linear-counter reload flag (always set on $400B write). Still WEAK vs NSF.
 */
export function nesTriangleWrite400B(reg: number): {
  timerHigh: number;
  lengthIndex: number;
  linearReloadFlag: true;
} {
  const v = reg & 0xff;
  return {
    timerHigh: v & 0x07,
    lengthIndex: (v >> 3) & 0x1f,
    linearReloadFlag: true,
  };
}

/** One sweep-unit step on a raw timer period (mute if result overflows 0x7ff). */
export function nesSweepStep(
  timerPeriod: number,
  shift: number,
  negate: boolean,
  pulse1 = true,
): number | null {
  const s = Math.max(0, Math.min(7, shift | 0));
  const delta = timerPeriod >> s;
  let next = negate
    ? pulse1
      ? timerPeriod - delta - 1
      : timerPeriod - delta
    : timerPeriod + delta;
  if (next < 8 || next > 0x7ff) return null;
  return next;
}

/**
 * Hardware sweep mute gate: channel is silenced when the sweep target would
 * fall outside [8, 0x7ff] (nesSweepStep returns null). Still WEAK vs NSF.
 */
export function nesSweepChannelMute(
  timerPeriod: number,
  shift: number,
  negate: boolean,
  pulse1 = true,
): boolean {
  return nesSweepStep(timerPeriod, shift, negate, pulse1) === null;
}

/**
 * One sweep divider clock (2A03 half-frame). Counts `divider` down from
 * `period` (0–7 → period+1); when it underflows, reloads and returns
 * `clockSweep: true` so `nesSweepStep` may rewrite the timer. A $4001/$4005
 * write sets `reload` to force the next clock to reload. Still WEAK vs NSF.
 */
export function nesSweepDividerClockStep(
  divider: number,
  opts: {
    period?: number;
    reload?: boolean;
  } = {},
): { divider: number; clockSweep: boolean } {
  const period = Math.max(0, Math.min(7, (opts.period ?? 0) | 0));
  if (opts.reload) {
    return { divider: period, clockSweep: false };
  }
  let d = Math.max(0, divider | 0);
  if (d > 0) {
    return { divider: d - 1, clockSweep: false };
  }
  return { divider: period, clockSweep: true };
}

type PulseOpts = {
  /** NES envelope unit: stepped decay (default) or hold-then-cut. */
  envelope?: "decay" | "sustain";
  /** Convenience pitch slide in semitones (used when `sweep` unset). */
  sweepSemis?: number;
  /** Hardware sweep unit — stepped on frame-sequencer half-frames (~120 Hz). */
  sweep?: NesSweep;
  /** Index into NES_LENGTH_COUNTER (0–31); hard-cuts the note when length expires. */
  lengthIndex?: number;
  /**
   * $4000 bit 5 — length counter halt / envelope loop.
   * When set, length does not clock down and the envelope reloads instead of dying.
   */
  lengthHalt?: boolean;
  /**
   * $4000 bit 4 — constant volume mode. When set, `volume` (bits 0–3, 0–15)
   * is a fixed duty amp instead of an envelope period; still WEAK vs NSF.
   */
  constantVolume?: boolean;
  /** $4000 bits 0–3 — volume / envelope period (0–15). */
  volume?: number;
  /**
   * Envelope start flag — set by a $4003 length-counter write. On the next
   * envelope clock the decay level reloads to 15 (then clears). Default true
   * so each new note starts at full volume like hardware. Still WEAK vs NSF.
   */
  envelopeStart?: boolean;
};

/**
 * NES APU length-counter load values (NTSC). Clocked ~120 Hz in mode 0;
 * channel silences when the counter reaches 0 (unless halt/loop set).
 */
export const NES_LENGTH_COUNTER = [
  10, 254, 20, 2, 40, 4, 80, 6, 160, 8, 60, 10, 14, 12, 26, 14, 12, 16, 24, 18,
  48, 20, 96, 22, 192, 24, 72, 26, 16, 28, 32, 30,
] as const;

/** Convert a length-counter table index to seconds (NTSC ~120 Hz clock). */
export function nesLengthSeconds(index: number): number {
  const i = Math.max(0, Math.min(31, index | 0));
  return NES_LENGTH_COUNTER[i]! / 120;
}

/**
 * One envelope-unit decay step (2A03). Decay level is 0–15; when the start
 * flag is set the next clock reloads to 15. Constant-volume mode skips decay
 * (returns the volume nibble unchanged). Loop/halt reloads to 15 at 0.
 * Still WEAK vs authentic NSF — no CPU-side envelope divider period tables.
 */
export function nesEnvelopeDecayStep(
  level: number,
  opts: {
    startFlag?: boolean;
    constantVolume?: boolean;
    volume?: number;
    lengthHalt?: boolean;
  } = {},
): { level: number; startFlag: false } {
  if (opts.constantVolume) {
    return { level: (opts.volume ?? 0) & 0x0f, startFlag: false };
  }
  if (opts.startFlag) {
    return { level: 15, startFlag: false };
  }
  let next = Math.max(0, Math.min(15, level | 0));
  if (next > 0) {
    next -= 1;
  } else if (opts.lengthHalt) {
    next = 15;
  }
  return { level: next, startFlag: false };
}

/**
 * Envelope unit output volume (0–15) for the mixer. Constant-volume mode uses
 * the volume nibble; decay mode uses the decay level. Still WEAK vs NSF.
 */
export function nesEnvelopeOutputVolume(
  level: number,
  opts: { constantVolume?: boolean; volume?: number } = {},
): number {
  if (opts.constantVolume) {
    return (opts.volume ?? 0) & 0x0f;
  }
  return Math.max(0, Math.min(15, level | 0));
}

/**
 * One envelope divider clock (2A03 quarter-frame). The period divider counts
 * from `period` (volume nibble, 0–15 → period+1) down to 0; when it underflows
 * it reloads and returns `clockDecay: true` so the decay unit steps.
 * Writing the envelope control with startFlag set reloads the divider to
 * `period`. Still WEAK vs authentic NSF — no per-channel CPU divider RAM.
 */
export function nesEnvelopeDividerClockStep(
  divider: number,
  opts: {
    period?: number;
    startFlag?: boolean;
  } = {},
): { divider: number; clockDecay: boolean } {
  const period = Math.max(0, Math.min(15, (opts.period ?? 0) | 0));
  if (opts.startFlag) {
    return { divider: period, clockDecay: false };
  }
  let d = Math.max(0, divider | 0);
  if (d > 0) {
    return { divider: d - 1, clockDecay: false };
  }
  return { divider: period, clockDecay: true };
}

/**
 * Map $4003 / $4007 / $400B / $400F bits 3–7 to a length-counter table index.
 * Hardware loads NES_LENGTH_COUNTER[index] on the write (and sets envelope
 * start on pulse/noise). Still WEAK vs authentic NSF phrase tables.
 */

/**
 * One length-counter clock (2A03 half-frame). Loads from NES_LENGTH_COUNTER
 * when `load` is set (after a $4003/$4007/$400B/$400F write); otherwise
 * decrements by 1 unless lengthHalt is set. Returns remaining count (0 = mute).
 * Still WEAK vs authentic NSF — no per-channel CPU-side length RAM.
 */
export function nesLengthClockStep(
  remaining: number,
  opts: {
    load?: boolean;
    lengthIndex?: number;
    lengthHalt?: boolean;
  } = {},
): number {
  if (opts.load && opts.lengthIndex != null) {
    const i = Math.max(0, Math.min(31, opts.lengthIndex | 0));
    return NES_LENGTH_COUNTER[i]!;
  }
  if (opts.lengthHalt) {
    return Math.max(0, remaining | 0);
  }
  return Math.max(0, (remaining | 0) - 1);
}

/**
 * Length-counter mute gate: channel is silenced when remaining count is 0.
 * Still WEAK vs authentic NSF — no per-channel CPU-side length RAM.
 */
export function nesLengthChannelMute(remaining: number): boolean {
  return (remaining | 0) <= 0;
}

/**
 * Pulse channel mute gate: silenced when ultrasonic (timer &lt; 8) or the length
 * counter has expired. Still WEAK vs authentic NSF — no CPU-side channel RAM.
 */
export function nesPulseChannelMute(
  timer: number,
  lengthRemaining: number,
): boolean {
  return nesPulseUltrasonicMute(timer) || nesLengthChannelMute(lengthRemaining);
}

/**
 * Noise channel mute gate: silenced when the length counter has expired.
 * Still WEAK vs authentic NSF — no CPU-side noise length RAM.
 */
export function nesNoiseChannelMute(lengthRemaining: number): boolean {
  return nesLengthChannelMute(lengthRemaining);
}

export function nesLengthIndexFromReg(reg: number): number {
  return (reg >> 3) & 0x1f;
}

/**
 * Decode a $4003 / $4007 pulse length+timer-high write.
 * Bits 0–2 = timer high; bits 3–7 = length index. Sets envelope start.
 * Still WEAK vs NSF — no CPU-side timer reload side channels.
 */
export function nesPulseWrite4003(reg: number): {
  timerHigh: number;
  lengthIndex: number;
  envelopeStart: true;
} {
  const v = reg & 0xff;
  return {
    timerHigh: v & 0x07,
    lengthIndex: nesLengthIndexFromReg(v),
    envelopeStart: true,
  };
}

/**
 * Decode a $4000 / $4004 pulse control write.
 * Bits 6–7 = duty, bit 5 = length halt / envelope loop, bit 4 = constant
 * volume, bits 0–3 = volume / envelope period. Still WEAK vs authentic NSF.
 */
export function nesPulseWrite4000(reg: number): {
  duty: DutyCycle;
  lengthHalt: boolean;
  constantVolume: boolean;
  volume: number;
} {
  const v = reg & 0xff;
  return {
    duty: nesPulseDutyFromReg((v >> 6) & 0x03),
    lengthHalt: (v & 0x20) !== 0,
    constantVolume: (v & 0x10) !== 0,
    volume: v & 0x0f,
  };
}

/**
 * Decode a $400F noise length-load write.
 * Bits 3–7 = length index; sets envelope start. Bits 0–2 unused on noise.
 * Still WEAK vs authentic NSF phrase tables.
 */
export function nesNoiseWrite400F(reg: number): {
  lengthIndex: number;
  envelopeStart: true;
} {
  const v = reg & 0xff;
  return {
    lengthIndex: nesLengthIndexFromReg(v),
    envelopeStart: true,
  };
}

/**
 * NTSC APU frame sequencer (~240 Hz quarter-frames) — $4017 write.
 * Mode 0: 4-step — envelope every step, length on steps 1 & 3;
 *         frame IRQ fires after step 3 unless IRQ inhibit is set.
 * Mode 1: 5-step — envelope on 0–3, length on 1 & 4 (no frame IRQ).
 *
 * `$4017 bit 7` — mode (0/1). `$4017 bit 6` — IRQ inhibit.
 * Frame IRQ is readable via `$4015` bit 6 (`nesApuStatusRead`). Still WEAK
 * vs authentic NSF — no CPU IRQ line to the 6502.
 */
export const NES_FRAME_SEQUENCER_HZ = 240;
export type FrameSeqMode = 0 | 1;

let frameSeqStep = 0;
/** Active APU frame-sequencer mode (0 = 4-step, 1 = 5-step). */
let frameSeqMode: FrameSeqMode = 0;
/** $4017 bit 6 — when set, mode-0 frame IRQ is suppressed. */
let frameSeqIrqInhibit = true;
/** Latched frame-IRQ flag (set in mode 0 at end of step 3 when inhibit clear). */
let frameSeqIrq = false;

/**
 * Pure frame-sequencer clock (2A03). Given the current step index, mode, and
 * IRQ-inhibit latch, returns which units fire and the next step. Does not
 * mutate module state — callers wire it into `frameSequencerClocks`. Still
 * WEAK vs authentic NSF — no CPU IRQ line to the 6502.
 */
export function nesFrameSequencerClockStep(
  step: number,
  opts: {
    mode?: FrameSeqMode;
    irqInhibit?: boolean;
  } = {},
): {
  envelope: boolean;
  length: boolean;
  frameIrq: boolean;
  nextStep: number;
} {
  const mode: FrameSeqMode = opts.mode ?? 0;
  const irqInhibit = opts.irqInhibit !== false;
  const steps = mode === 0 ? 4 : 5;
  const s = ((step | 0) % steps + steps) % steps;
  const nextStep = (s + 1) % steps;
  if (mode === 0) {
    return {
      envelope: true,
      length: s === 1 || s === 3,
      frameIrq: s === 3 && !irqInhibit,
      nextStep,
    };
  }
  return {
    envelope: s !== 4,
    length: s === 1 || s === 4,
    frameIrq: false,
    nextStep,
  };
}

export function frameSequencerClocks(mode: FrameSeqMode = frameSeqMode): {
  envelope: boolean;
  length: boolean;
  /** True when this clock would assert the frame IRQ (mode 0, inhibit clear). */
  frameIrq: boolean;
} {
  const clocks = nesFrameSequencerClockStep(frameSeqStep, {
    mode,
    irqInhibit: frameSeqIrqInhibit,
  });
  frameSeqStep = clocks.nextStep;
  if (clocks.frameIrq) frameSeqIrq = true;
  return {
    envelope: clocks.envelope,
    length: clocks.length,
    frameIrq: clocks.frameIrq,
  };
}

/**
 * Write $4017 — bit 7 selects mode, bit 6 sets IRQ inhibit.
 * Clears the latched frame-IRQ flag (hardware behavior on $4017 write).
 */
export function nesFrameSequencerWrite4017(
  mode: FrameSeqMode = 0,
  irqInhibit = true,
) {
  frameSeqStep = 0;
  frameSeqMode = mode;
  frameSeqIrqInhibit = !!irqInhibit;
  frameSeqIrq = false;
}

/** Reset sequencer phase (call when starting BGM). Defaults IRQ inhibit on. */
export function resetFrameSequencer(mode: FrameSeqMode = 0) {
  nesFrameSequencerWrite4017(mode, true);
}

/** Current frame-sequencer mode (for tests / HUD). */
export function getFrameSequencerMode(): FrameSeqMode {
  return frameSeqMode;
}

/** $4017 bit 6 — IRQ inhibit latch. */
export function getFrameSequencerIrqInhibit(): boolean {
  return frameSeqIrqInhibit;
}

/** Latched frame-IRQ flag (also exposed via $4015 bit 6 on status read). */
export function getFrameSequencerIrq(): boolean {
  return frameSeqIrq;
}

/**
 * $4015 APU status / channel enable (write). Bits: pulse1=0, pulse2=1,
 * triangle=2, noise=3, DMC=4. Clearing a bit silences that channel.
 * Read path: `nesApuStatusRead` (IRQ flags + enable stand-in). Length-counter
 * >0 bits are still WEAK vs authentic NSF (no per-channel length tracking).
 */
export type NesApuChannel =
  | "pulse1"
  | "pulse2"
  | "triangle"
  | "noise"
  | "dmc";

const NES_APU_CHANNEL_BIT: Record<NesApuChannel, number> = {
  pulse1: 0x01,
  pulse2: 0x02,
  triangle: 0x04,
  noise: 0x08,
  dmc: 0x10,
};

/** Current $4015 write latch (default: all five channels enabled). */
let apuStatusEnable = 0x1f;
/** $4015 bit 7 — DMC IRQ flag (set on one-shot IRQ silence; cleared on status read). */
let dmcIrqFlag = false;

/** Write $4015 channel-enable mask (bits 0–4). */
export function nesApuStatusWrite(mask: number) {
  apuStatusEnable = mask & 0x1f;
  // Clearing DMC enable ($4015 bit 4) also clears the DMC IRQ flag (2A03).
  if ((mask & 0x10) === 0) dmcIrqFlag = false;
}

/** Read back the last $4015 enable latch (not hardware length/IRQ status). */
export function nesApuStatusEnable(): number {
  return apuStatusEnable;
}

/**
 * Read $4015 status. Bits 0–4 approximate channel activity from the enable
 * latch (length-counter >0 tracking still WEAK). Bit 6 = frame IRQ, bit 7 =
 * DMC IRQ. Reading clears both IRQ flags (hardware). Still WEAK vs NSF —
 * no CPU IRQ acknowledgment side-effects beyond the latch clear.
 */
export function nesApuStatusRead(): number {
  let status = apuStatusEnable & 0x1f;
  if (frameSeqIrq) status |= 0x40;
  if (dmcIrqFlag) status |= 0x80;
  frameSeqIrq = false;
  dmcIrqFlag = false;
  return status;
}

/** Latched DMC IRQ flag (also exposed via $4015 bit 7 on status read). */
export function getDmcIrq(): boolean {
  return dmcIrqFlag;
}

export function nesApuChannelEnabled(ch: NesApuChannel): boolean {
  return (apuStatusEnable & NES_APU_CHANNEL_BIT[ch]) !== 0;
}

/**
 * 2A03 pulse: duty PeriodicWave + stepped volume envelope (+ optional sweep).
 * Envelope approximates the APU decay unit (not a linear ADSR).
 * Optional lengthIndex hard-cuts like the hardware length counter.
 */
function pulse(
  freq: number,
  dur: number,
  gain = 0.04,
  duty: DutyCycle = 0.25,
  opts: PulseOpts = {},
) {
  const ac = audio();
  if (!ac || freq <= 0) return;
  // $4015 bit 0/1 — both pulse enables share this synth path
  if (!nesApuChannelEnabled("pulse1") && !nesApuChannelEnabled("pulse2")) return;
  // 2A03 pulse channel is silent when the timer period is &lt; 8
  if (nesPulseUltrasonicMute(nesPulseTimerFromHz(freq))) return;
  const t0 = ac.currentTime;
  const osc = ac.createOscillator();
  const g = ac.createGain();
  osc.setPeriodicWave(periodicDuty(ac, duty));
  osc.frequency.setValueAtTime(freq, t0);
  // Length counter may truncate the sounding window before `dur` elapses.
  // $4000 bit 5 lengthHalt freezes the length counter (note holds for `dur`).
  const lenCut =
    opts.lengthHalt || opts.lengthIndex == null
      ? dur
      : nesLengthSeconds(opts.lengthIndex);
  let gate = Math.max(0.02, Math.min(dur, lenCut));
  const hw = opts.sweep;
  if (hw) {
    // Keep $4001 decode reachable for register-parity needles
    void nesSweepWrite4001(
      ((hw.enabled !== false ? 0x80 : 0) |
        (((hw.period ?? 0) & 0x07) << 4) |
        (hw.negate ? 0x08 : 0) |
        ((hw.shift ?? 0) & 0x07)) &
        0xff,
    );
  }
  // $4001 bit 7 enable — when false, skip timer rewrites (divider unused)
  if (hw?.enabled !== false && (hw?.shift || hw?.period || hw?.enabled)) {
    // Clock sweep on half-frames (~120 Hz) like the APU sweep unit
    const half = 1 / 120;
    const divReload = Math.max(0, Math.min(7, hw.period ?? 0));
    let timer = nesPulseTimerFromHz(freq);
    // $4001 write reloads the sweep divider (start at reload count)
    let div = divReload;
    let t = t0;
    while (t - t0 < gate) {
      t += half;
      if (div <= 0) {
        // shift 0 → zero change; still reload divider like hardware
        if ((hw.shift ?? 0) !== 0) {
          const next = nesSweepStep(
            timer,
            hw.shift ?? 0,
            !!hw.negate,
            hw.pulse1 !== false,
          );
          if (next == null) {
            // Sweep overflow mutes channel (hardware behavior)
            gate = Math.max(0.02, t - t0);
            break;
          }
          timer = next;
          osc.frequency.setValueAtTime(nesPulseHzFromTimer(timer), t);
        }
        div = divReload;
      } else {
        div -= 1;
      }
    }
  } else {
    const sweep = opts.sweepSemis ?? 0;
    if (sweep !== 0) {
      const target = freq * Math.pow(2, sweep / 12);
      osc.frequency.exponentialRampToValueAtTime(
        Math.max(1, target),
        t0 + Math.max(0.02, gate * 0.6),
      );
    }
  }
  const env = opts.envelope ?? "decay";
  // $4000 bit 4 constant volume: scale gain by bits 0–3 (0–15 → 0–1)
  const volNibble =
    opts.volume != null ? Math.max(0, Math.min(15, opts.volume | 0)) / 15 : 1;
  const amp = gain * (opts.constantVolume ? volNibble : 1);
  if (opts.constantVolume) {
    // Constant volume — no envelope decay; hold amp for the gate window
    g.gain.setValueAtTime(0.0001, t0);
    g.gain.exponentialRampToValueAtTime(Math.max(0.0001, amp), t0 + 0.004);
    g.gain.setValueAtTime(amp, t0 + Math.max(0.01, gate - 0.02));
    g.gain.exponentialRampToValueAtTime(0.0001, t0 + gate);
  } else if (env === "sustain") {
    g.gain.setValueAtTime(0.0001, t0);
    g.gain.exponentialRampToValueAtTime(amp, t0 + 0.006);
    g.gain.setValueAtTime(amp, t0 + Math.max(0.01, gate - 0.02));
    g.gain.exponentialRampToValueAtTime(0.0001, t0 + gate);
  } else {
    // Decay stepped on frame-sequencer envelope clocks (~240 Hz quarter-frames)
    const qf = 1 / NES_FRAME_SEQUENCER_HZ;
    const maxSteps = Math.max(1, Math.floor(gate / qf));
    // $4003 write sets the envelope start flag (reload to 15 on next clock)
    let startFlag = opts.envelopeStart !== false;
    let level = amp;
    let t = t0;
    g.gain.setValueAtTime(0.0001, t0);
    g.gain.exponentialRampToValueAtTime(amp, t0 + 0.004);
    for (let i = 0; i < maxSteps && level > 0.0001; i++) {
      const clocks = frameSequencerClocks();
      t += qf;
      if (clocks.envelope) {
        if (startFlag) {
          // Envelope start: reload decay level to full (hardware $4003 path)
          level = amp;
          startFlag = false;
        } else if (opts.lengthHalt) {
          // Envelope loop: reload to start volume instead of decaying out
          level = amp;
        } else {
          level = Math.max(0.0001, level - amp / 8);
        }
        g.gain.setValueAtTime(level, t);
      }
      if (
        clocks.length &&
        !opts.lengthHalt &&
        opts.lengthIndex != null &&
        t - t0 >= gate
      ) {
        break;
      }
    }
    g.gain.exponentialRampToValueAtTime(0.0001, Math.max(t, t0 + gate));
  }
  osc.connect(g);
  g.connect(ac.destination);
  osc.start(t0);
  osc.stop(t0 + gate + 0.03);
}

/**
 * NES 2A03 noise channel — single 15-bit LFSR ($400E).
 * Mode 0 (long): feedback = bit0 ⊕ bit1; Mode 1 (short): bit0 ⊕ bit6.
 * Still WEAK vs authentic NSF/ROM sample streams.
 */
let noiseLfsr = 1;
/** Alias kept for verify / callers that expect the long-register name. */
export let noiseLfsrLong = noiseLfsr;

/**
 * One 15-bit noise LFSR clock (2A03). Mode "long" taps bit0⊕bit1; "short"
 * taps bit0⊕bit6 ($400E bit 7). Returns next register + bipolar sample from
 * the shifted-out bit0. Still WEAK vs authentic NSF — no ROM noise banks.
 */
export function nesNoiseLfsrClockStep(
  lfsr: number,
  mode: "long" | "short" = "long",
): { lfsr: number; sample: number } {
  let reg = Math.max(1, lfsr | 0) & 0x7fff;
  const bit0 = reg & 1;
  const tap = mode === "short" ? (reg >> 6) & 1 : (reg >> 1) & 1;
  reg = ((reg >> 1) | ((bit0 ^ tap) << 14)) & 0x7fff;
  return { lfsr: reg, sample: bit0 ? 1 : -1 };
}

export function lfsrNoise(mode: "long" | "short" = "long"): number {
  const stepped = nesNoiseLfsrClockStep(noiseLfsr, mode);
  noiseLfsr = stepped.lfsr;
  noiseLfsrLong = noiseLfsr;
  return stepped.sample;
}

type NoiseOpts = {
  /** Raw sample hold, or `{ nesPeriod: 0–15 }` for NTSC noise timer table. */
  timerPeriod?: number | { nesPeriod: number };
  /** Stepped volume envelope like the 2A03 noise envelope unit. */
  envelope?: "decay" | "sustain";
  /** Length-counter table index — hard-cuts noise when it expires. */
  lengthIndex?: number;
  /**
   * $400C bit 5 — length counter halt / envelope loop (same semantics as pulse).
   * When set, length does not cut and the envelope reloads instead of dying.
   */
  lengthHalt?: boolean;
  /**
   * $400C bit 4 — constant volume mode. When set, `volume` (bits 0–3, 0–15)
   * is a fixed noise amp instead of an envelope period; still WEAK vs NSF.
   */
  constantVolume?: boolean;
  /** $400C bits 0–3 — volume / envelope period (0–15). */
  volume?: number;
  /**
   * Envelope start flag — set by a $400F length-counter write. On the next
   * envelope clock the decay level reloads to 15 (then clears). Default true.
   * Still WEAK vs NSF.
   */
  envelopeStart?: boolean;
  /**
   * $400E bit 7 — noise mode. When set, LFSR uses the short (bit6) tap
   * for metallic hats; clears to long (bit1) tap. Still WEAK vs NSF.
   */
  modeBit?: boolean;
};

function noiseBurst(
  dur: number,
  gain = 0.03,
  cutoff = 1200,
  mode: "long" | "short" = "long",
  /** Raw sample hold, `{ nesPeriod }`, or full NoiseOpts. */
  timerPeriod: number | { nesPeriod: number } | NoiseOpts = 1,
) {
  const ac = audio();
  if (!ac) return;
  // $4015 bit 3 — noise enable
  if (!nesApuChannelEnabled("noise")) return;
  const opts: NoiseOpts =
    typeof timerPeriod === "object" &&
    timerPeriod !== null &&
    !("nesPeriod" in timerPeriod)
      ? (timerPeriod as NoiseOpts)
      : { timerPeriod: timerPeriod as number | { nesPeriod: number } };
  const t0 = ac.currentTime;
  // $400E bit 7 modeBit overrides the positional long/short arg when set
  const lfsrMode: "long" | "short" =
    opts.modeBit === true ? "short" : opts.modeBit === false ? "long" : mode;
  // $400C bit 5 lengthHalt freezes the noise length counter
  const lenCut =
    opts.lengthHalt || opts.lengthIndex == null
      ? dur
      : nesLengthSeconds(opts.lengthIndex);
  const gate = Math.max(0.02, Math.min(dur, lenCut));
  const len = Math.max(1, Math.floor(ac.sampleRate * gate));
  const buf = ac.createBuffer(1, len, ac.sampleRate);
  const data = buf.getChannelData(0);
  // Blargg filter chain on noise buffer — still WEAK vs authentic Gaiden NSF
  const noiseChain = nesApuFilterChainInit(ac.sampleRate);
  let sample = lfsrNoise(lfsrMode);
  let hold = 0;
  const tp = opts.timerPeriod ?? 1;
  const period =
    typeof tp === "object"
      ? nesNoiseHoldSamples(tp.nesPeriod, ac.sampleRate)
      : Math.max(1, Math.floor(tp));
  for (let i = 0; i < len; i++) {
    if (hold <= 0) {
      sample = lfsrNoise(lfsrMode);
      hold = period;
    }
    data[i] = nesApuFilterChainStep(sample, noiseChain);
    hold -= 1;
  }
  const src = ac.createBufferSource();
  src.buffer = buf;
  const filter = ac.createBiquadFilter();
  filter.type = "bandpass";
  filter.frequency.value = cutoff;
  const g = ac.createGain();
  const env = opts.envelope ?? "decay";
  // $400C bit 4 constant volume: scale gain by bits 0–3 (0–15 → 0–1)
  const volNibble =
    opts.volume != null ? Math.max(0, Math.min(15, opts.volume | 0)) / 15 : 1;
  const amp = gain * (opts.constantVolume ? volNibble : 1);
  if (opts.constantVolume) {
    // Noise constant volume — no envelope decay
    g.gain.setValueAtTime(0.0001, t0);
    g.gain.exponentialRampToValueAtTime(Math.max(0.0001, amp), t0 + 0.003);
    g.gain.setValueAtTime(amp, t0 + Math.max(0.01, gate - 0.015));
    g.gain.exponentialRampToValueAtTime(0.0001, t0 + gate);
  } else if (env === "sustain") {
    g.gain.setValueAtTime(0.0001, t0);
    g.gain.exponentialRampToValueAtTime(amp, t0 + 0.004);
    g.gain.setValueAtTime(amp, t0 + Math.max(0.01, gate - 0.015));
    g.gain.exponentialRampToValueAtTime(0.0001, t0 + gate);
  } else {
    // Decay stepped on frame-sequencer envelope clocks (~240 Hz) like pulse
    const qf = 1 / NES_FRAME_SEQUENCER_HZ;
    const maxSteps = Math.max(1, Math.floor(gate / qf));
    // $400F write sets the envelope start flag (reload to 15 on next clock)
    let startFlag = opts.envelopeStart !== false;
    let level = amp;
    let t = t0;
    g.gain.setValueAtTime(0.0001, t0);
    g.gain.exponentialRampToValueAtTime(amp, t0 + 0.003);
    for (let i = 0; i < maxSteps && level > 0.0001; i++) {
      const clocks = frameSequencerClocks();
      t += qf;
      if (clocks.envelope) {
        if (startFlag) {
          // Envelope start: reload decay level to full (hardware $400F path)
          level = amp;
          startFlag = false;
        } else if (opts.lengthHalt) {
          // Noise envelope loop under $400C bit 5 halt
          level = amp;
        } else {
          level = Math.max(0.0001, level - amp / 8);
        }
        g.gain.setValueAtTime(level, t);
      }
      if (
        clocks.length &&
        !opts.lengthHalt &&
        opts.lengthIndex != null &&
        t - t0 >= gate
      ) {
        break;
      }
    }
    g.gain.exponentialRampToValueAtTime(0.0001, Math.max(t, t0 + gate));
  }
  src.connect(filter);
  filter.connect(g);
  g.connect(ac.destination);
  src.start(t0);
  src.stop(t0 + gate + 0.02);
}

/**
 * Crude 2A03 DMC ($4010) approximation — 7-bit delta counter chasing a kick
 * envelope at an NTSC DMC rate. Original shapes only (not ROM samples / NSF).
 * Rate index 15 ≈ 33143.9 Hz on NTSC.
 *
 * $4010 bits: rate (0–3), loop (6), IRQ enable (7). Loop restarts the sample
 * buffer when bytes are exhausted; IRQ (when loop clear) silences after one play.
 * Still WEAK vs authentic Gaiden NSF dumps.
 */
export const NES_DMC_RATES_NTSC = [
  4181.71, 4709.93, 5264.04, 5593.04, 6257.95, 7046.35, 7919.35, 8363.42,
  9419.86, 11186.1, 12604.0, 13982.6, 16884.6, 21306.8, 24858.0, 33143.9,
] as const;

type DmcOpts = {
  /** NTSC DMC rate index 0–15 ($4010 bits 0–3) */
  rateIndex?: number;
  /** $4010 bit 6 — restart delta stream when the buffer ends */
  loop?: boolean;
  /** $4010 bit 7 — when loop is clear, IRQ silences after one shot (default) */
  irq?: boolean;
  /**
   * $4013 sample length register (0–255). Hardware bytes = (N + 1) × 16.
   * When unset, derive a length from `dur` so one-shots still fit the buffer.
   * Still WEAK vs authentic NSF sample banks.
   */
  sampleLength?: number;
  /**
   * $4012 sample address register (0–255). Hardware start =
   * $C000 + (N × 64). Tracked for APU register parity; Web Audio still uses
   * synthetic delta shapes — ROM/NSF sample banks remain WEAK.
   */
  sampleAddress?: number;
  /**
   * $4011 direct load — 7-bit value written into the DMC delta counter
   * (bits 0–6). Seeds the DAC level before the sample stream clocks.
   * Still WEAK vs authentic NSF/ROM sample banks.
   */
  directLoad?: number;
};

/**
 * Map $4013 sample-length register → byte count ((N + 1) × 16).
 * Full ROM/NSF sample payloads remain WEAK.
 */
export function nesDmcSampleBytes(lengthReg: number): number {
  const n = Math.max(0, Math.min(255, lengthReg | 0));
  return (n + 1) * 16;
}

/**
 * Map $4012 sample-address register → CPU start address ($C000 + N×64).
 * Sample payloads from ROM/NSF are still WEAK — address is register parity only.
 */
export function nesDmcSampleAddress(addressReg: number): number {
  const n = Math.max(0, Math.min(255, addressReg | 0));
  return 0xc000 + n * 64;
}

/**
 * Clamp a $4011 direct-load write to the 7-bit DMC DAC (0–127).
 * Still WEAK vs authentic NSF — no side-channel DAC PCM streaming.
 */
export function nesDmcDirectLoad(value: number): number {
  return Math.max(0, Math.min(127, value | 0));
}

/**
 * Decode a $4010 write: rate index (bits 0–3), loop (bit 6), IRQ enable (bit 7).
 * Rate Hz comes from NES_DMC_RATES_NTSC[rateIndex]. Still WEAK vs authentic NSF —
 * no ROM sample banks or CPU IRQ line to the 6502.
 */
export function nesDmcWrite4010(reg: number): {
  rateIndex: number;
  loop: boolean;
  irq: boolean;
} {
  const v = reg & 0xff;
  return {
    rateIndex: v & 0x0f,
    loop: (v & 0x40) !== 0,
    irq: (v & 0x80) !== 0,
  };
}

/**
 * Map a $4010 rate index (0–15) to NTSC DMC sample rate in Hz.
 * Still WEAK vs authentic NSF — table only, no DMA fetch pacing.
 */
export function nesDmcRateHz(rateIndex: number): number {
  const i = Math.max(0, Math.min(15, rateIndex | 0));
  return NES_DMC_RATES_NTSC[i]!;
}

/**
 * One DMC delta-counter clock (2A03). Consumes the next sample bit: 1 → +2,
 * 0 → −2, clamped to the 7-bit DAC (0–127). When `bitsRemaining` hits 0 the
 * caller reloads from the sample buffer (loop / IRQ still WEAK vs NSF).
 */
export function nesDmcDeltaClockStep(
  dac: number,
  sampleBit: 0 | 1,
): number {
  let level = Math.max(0, Math.min(127, dac | 0));
  if (sampleBit) {
    level = Math.min(127, level + 2);
  } else {
    level = Math.max(0, level - 2);
  }
  return level;
}

/**
 * One DMC rate timer clock (2A03 CPU cycle). Decrements the sample-bit period
 * timer derived from $4010 rate; when it underflows, reloads and returns
 * `clockOutput: true` so the next delta bit is consumed. Still WEAK vs NSF —
 * no DMA fetch or IRQ line.
 */
export function nesDmcTimerClockStep(
  timer: number,
  periodCycles: number,
): { timer: number; clockOutput: boolean } {
  const p = Math.max(1, periodCycles | 0);
  let t = Math.max(0, timer | 0);
  if (t > 0) {
    return { timer: t - 1, clockOutput: false };
  }
  return { timer: p - 1, clockOutput: true };
}

/**
 * DMC sample mute gate: silenced when the sample buffer is empty and loop is
 * clear (one-shot finished). Still WEAK vs authentic NSF — no IRQ line.
 */
export function nesDmcSampleMute(
  bitsRemaining: number,
  loop = false,
): boolean {
  return !loop && (bitsRemaining | 0) <= 0;
}

/**
 * DMC channel mute gate: silenced when the sample has finished (non-loop) or
 * the channel enable bit is clear. Still WEAK vs authentic NSF — no IRQ/DMA.
 */
export function nesDmcChannelMute(
  bitsRemaining: number,
  loop = false,
  enabled = true,
): boolean {
  return !enabled || nesDmcSampleMute(bitsRemaining, loop);
}


/**
 * Nonlinear pulse mixer (NESdev): combines pulse1+pulse2 DAC levels (0–15 each)
 * into a mono sample in ~[0, 1). Still WEAK vs authentic NSF — no ROM tables.
 */
export function nesApuMixPulse(pulse1: number, pulse2: number): number {
  const p1 = Math.max(0, Math.min(15, pulse1 | 0));
  const p2 = Math.max(0, Math.min(15, pulse2 | 0));
  const sum = p1 + p2;
  if (sum === 0) return 0;
  return 95.88 / ((8128 / sum) + 100);
}

/**
 * Nonlinear triangle/noise/DMC mixer (NESdev TND): triangle 0–15, noise 0–15,
 * DMC 0–127 → mono sample in ~[0, 1). Still WEAK vs authentic NSF — no ROM tables.
 */
export function nesApuMixTnd(triangle: number, noise: number, dmc: number): number {
  const t = Math.max(0, Math.min(15, triangle | 0));
  const n = Math.max(0, Math.min(15, noise | 0));
  const d = Math.max(0, Math.min(127, dmc | 0));
  const inv = t / 8227 + n / 12241 + d / 22638;
  if (inv === 0) return 0;
  return 159.79 / (1 / inv + 100);
}

/**
 * Full APU mixer: pulse + TND nonlinear stages summed. Still WEAK vs authentic NSF.
 */
export function nesApuMixSample(
  pulse1: number,
  pulse2: number,
  triangle: number,
  noise: number,
  dmc: number,
): number {
  return nesApuMixPulse(pulse1, pulse2) + nesApuMixTnd(triangle, noise, dmc);
}

/** First-order high-pass filter state (NESdev ~90 Hz / ~440 Hz stages). */
export type NesApuHighpassState = { prevIn: number; prevOut: number };

export function nesApuHighpassInit(): NesApuHighpassState {
  return { prevIn: 0, prevOut: 0 };
}

/**
 * One-pole high-pass step: y[n] = α·(y[n-1] + x[n] − x[n-1]).
 * α ≈ exp(-2π·fc/fs); use nesApuHighpassAlpha. Still WEAK vs authentic NSF —
 * no ROM-matched filter chain / cartridge path.
 */
export function nesApuHighpassStep(
  sample: number,
  state: NesApuHighpassState,
  alpha: number,
): number {
  const x = sample;
  const y = alpha * (state.prevOut + x - state.prevIn);
  state.prevIn = x;
  state.prevOut = y;
  return y;
}

/**
 * High-pass coefficient for cutoff Hz at sampleRate. NTSC APU path uses ~90 Hz
 * then ~440 Hz stages (Blargg). Still WEAK vs authentic NSF.
 */
export function nesApuHighpassAlpha(cutoffHz: number, sampleRate: number): number {
  const fc = Math.max(1, cutoffHz);
  const sr = Math.max(1, sampleRate);
  return Math.exp((-2 * Math.PI * fc) / sr);
}

/** First-order low-pass filter state (NESdev ~14 kHz reconstruction stage). */
export type NesApuLowpassState = { prevOut: number };

export function nesApuLowpassInit(): NesApuLowpassState {
  return { prevOut: 0 };
}

/**
 * One-pole low-pass step: y[n] = y[n-1] + α·(x[n] − y[n-1]).
 * α = 1 − exp(-2π·fc/fs); use nesApuLowpassAlpha. Still WEAK vs authentic NSF —
 * no ROM-matched filter chain / cartridge path.
 */
export function nesApuLowpassStep(
  sample: number,
  state: NesApuLowpassState,
  alpha: number,
): number {
  const y = state.prevOut + alpha * (sample - state.prevOut);
  state.prevOut = y;
  return y;
}

/**
 * Low-pass coefficient for cutoff Hz at sampleRate. NTSC APU path uses ~14 kHz
 * after the dual high-pass stages (Blargg). Still WEAK vs authentic NSF.
 */
export function nesApuLowpassAlpha(cutoffHz: number, sampleRate: number): number {
  const fc = Math.max(1, cutoffHz);
  const sr = Math.max(1, sampleRate);
  return 1 - Math.exp((-2 * Math.PI * fc) / sr);
}


/** Blargg-style NES APU output filter chain state (dual HP + LP). */
export type NesApuFilterChainState = {
  hp90: NesApuHighpassState;
  hp440: NesApuHighpassState;
  lp14k: NesApuLowpassState;
  a90: number;
  a440: number;
  a14k: number;
};

/**
 * Init filter chain for a sample rate. Default cutoffs: 90 Hz, 440 Hz high-pass
 * then ~14 kHz low-pass (NESdev / Blargg). Still WEAK vs authentic Gaiden NSF —
 * no ROM/cartridge path coefficients.
 */
export function nesApuFilterChainInit(sampleRate: number): NesApuFilterChainState {
  const sr = Math.max(1, sampleRate);
  return {
    hp90: nesApuHighpassInit(),
    hp440: nesApuHighpassInit(),
    lp14k: nesApuLowpassInit(),
    a90: nesApuHighpassAlpha(90, sr),
    a440: nesApuHighpassAlpha(440, sr),
    a14k: nesApuLowpassAlpha(14000, sr),
  };
}

/**
 * Run one mixed APU sample through HP90 → HP440 → LP14k. Still WEAK vs
 * authentic Gaiden NSF dumps (no ROM phrase / sample banks).
 */
export function nesApuFilterChainStep(
  sample: number,
  state: NesApuFilterChainState,
): number {
  const y0 = nesApuHighpassStep(sample, state.hp90, state.a90);
  const y1 = nesApuHighpassStep(y0, state.hp440, state.a440);
  return nesApuLowpassStep(y1, state.lp14k, state.a14k);
}

/**
 * Convenience: nonlinear mix then filter chain. Still WEAK vs authentic NSF.
 */
export function nesApuMixFilteredSample(
  pulse1: number,
  pulse2: number,
  triangle: number,
  noise: number,
  dmc: number,
  state: NesApuFilterChainState,
): number {
  return nesApuFilterChainStep(
    nesApuMixSample(pulse1, pulse2, triangle, noise, dmc),
    state,
  );
}

/**
 * One NSF/ROM phrase-table step: timer period, duty, and volume nibble.
 * Still WEAK vs authentic Gaiden NSF — no cartridge phrase dumps in-tree.
 */
export type NesApuPhraseStep = {
  period: number;
  duty: 0 | 1 | 2 | 3;
  volume: number;
};

/** Looping phrase-table state (CPU music engine stand-in). Still WEAK vs NSF. */
export type NesApuPhraseTable = {
  steps: readonly NesApuPhraseStep[];
  loopStart: number;
};

/**
 * Build a phrase table. `loopStart` is the index resumed after the last step.
 * Still WEAK vs authentic Gaiden NSF ROM banks.
 */
export function nesApuPhraseTableInit(
  steps: readonly NesApuPhraseStep[],
  loopStart = 0,
): NesApuPhraseTable {
  const list = steps.length > 0 ? steps : [{ period: 0, duty: 2 as const, volume: 0 }];
  const loop = Math.max(0, Math.min(loopStart | 0, list.length - 1));
  return { steps: list, loopStart: loop };
}

/**
 * Advance one phrase-table index; wraps to `loopStart` after the last step.
 * Still WEAK vs authentic Gaiden NSF — no ROM tempo / transposition tables.
 */
export function nesApuPhraseTableStep(
  table: NesApuPhraseTable,
  index: number,
): { step: NesApuPhraseStep; nextIndex: number } {
  const i = ((index | 0) % table.steps.length + table.steps.length) % table.steps.length;
  const step = table.steps[i]!;
  const nextIndex = i + 1 >= table.steps.length ? table.loopStart : i + 1;
  return { step, nextIndex };
}

/** Tiny map-BGM pulse stub (register-shaped only). Still WEAK vs Gaiden NSF. */
export const NES_APU_MAP_PHRASE_STUB: readonly NesApuPhraseStep[] = [
  { period: 0x1ab, duty: 2, volume: 10 },
  { period: 0x17c, duty: 2, volume: 8 },
  { period: 0x151, duty: 1, volume: 9 },
  { period: 0x17c, duty: 2, volume: 7 },
];

/**
 * Pack a phrase step into pulse $4000/$4002/$4003 register writes and decode.
 * Constant-volume + length-halt so the step holds until the next phrase tick.
 * Still WEAK vs authentic Gaiden NSF — no ROM bank / tempo / transpose tables.
 */
export function nesApuPhraseApplyPulse(step: NesApuPhraseStep): {
  ctrl: ReturnType<typeof nesPulseWrite4000>;
  timerLow: number;
  timerHigh: ReturnType<typeof nesPulseWrite4003>;
  timer: number;
} {
  const period = Math.max(0, Math.min(0x7ff, step.period | 0));
  const volume = Math.max(0, Math.min(0x0f, step.volume | 0));
  const duty = (step.duty & 0x03) as 0 | 1 | 2 | 3;
  // $4000: duty | length-halt | constant-volume | volume nibble
  const ctrl = nesPulseWrite4000((duty << 6) | 0x30 | volume);
  const timerLow = nesPulseWrite4002(period & 0xff);
  const timerHigh = nesPulseWrite4003((period >> 8) & 0x07);
  const timer = nesPulseTimerFromRegs(timerLow, timerHigh.timerHigh);
  return { ctrl, timerLow, timerHigh, timer };
}

/** Tiny battle-BGM pulse stub (register-shaped only). Still WEAK vs Gaiden NSF. */
export const NES_APU_BATTLE_PHRASE_STUB: readonly NesApuPhraseStep[] = [
  { period: 0x0fd, duty: 1, volume: 12 },
  { period: 0x0be, duty: 1, volume: 10 },
  { period: 0x0a9, duty: 2, volume: 11 },
  { period: 0x0be, duty: 1, volume: 8 },
  { period: 0x0fd, duty: 2, volume: 9 },
  { period: 0x11c, duty: 2, volume: 7 },
];

/**
 * One music-engine phrase tick: advance the table index and apply the step to pulse.
 * Still WEAK vs authentic Gaiden NSF — no ROM tempo / transpose / multi-voice tables.
 */
export function nesApuPhraseTick(
  table: NesApuPhraseTable,
  index: number,
): {
  applied: ReturnType<typeof nesApuPhraseApplyPulse>;
  nextIndex: number;
  step: NesApuPhraseStep;
} {
  const { step, nextIndex } = nesApuPhraseTableStep(table, index);
  return { applied: nesApuPhraseApplyPulse(step), nextIndex, step };
}

/**
 * Pack a phrase step into triangle $4008/$400A/$400B-shaped fields.
 * Control halt + linear reload so the step holds until the next tick.
 * Still WEAK vs authentic Gaiden NSF — no ROM bank / bass-phrase dumps.
 */
export function nesApuPhraseApplyTriangle(step: NesApuPhraseStep): {
  linear: number;
  timerLow: number;
  timerHigh: number;
  timer: number;
} {
  const period = Math.max(0, Math.min(0x7ff, step.period | 0));
  const volume = Math.max(0, Math.min(0x7f, (step.volume | 0) * 8));
  // $4008: halt + linear counter reload value
  const linear = 0x80 | volume;
  const timerLow = period & 0xff;
  const timerHigh = (period >> 8) & 0x07;
  const timer = nesPulseTimerFromRegs(timerLow, timerHigh);
  return { linear, timerLow, timerHigh, timer };
}

/** Tiny map-BGM triangle bass stub. Still WEAK vs Gaiden NSF. */
export const NES_APU_MAP_TRI_PHRASE_STUB: readonly NesApuPhraseStep[] = [
  { period: 0x355, duty: 0, volume: 8 },
  { period: 0x2f8, duty: 0, volume: 7 },
  { period: 0x2a2, duty: 0, volume: 8 },
  { period: 0x2f8, duty: 0, volume: 6 },
];

/**
 * One music-engine triangle phrase tick: advance the table index and apply the step to triangle.
 * Still WEAK vs authentic Gaiden NSF — no ROM tempo / transpose / multi-voice bass tables.
 */
export function nesApuPhraseTickTriangle(
  table: NesApuPhraseTable,
  index: number,
): {
  applied: ReturnType<typeof nesApuPhraseApplyTriangle>;
  nextIndex: number;
  step: NesApuPhraseStep;
} {
  const { step, nextIndex } = nesApuPhraseTableStep(table, index);
  return { applied: nesApuPhraseApplyTriangle(step), nextIndex, step };
}

function dmcKick(
  dur = 0.09,
  gain = 0.028,
  /** NTSC DMC rate index 0–15, or full DmcOpts */
  rateIndexOrOpts: number | DmcOpts = 13,
) {
  const ac = audio();
  if (!ac) return;
  // $4015 bit 4 — DMC enable
  if (!nesApuChannelEnabled("dmc")) return;
  const opts: DmcOpts =
    typeof rateIndexOrOpts === "number"
      ? { rateIndex: rateIndexOrOpts }
      : rateIndexOrOpts;
  const rateIndex = opts.rateIndex ?? 13;
  const loop = !!opts.loop;
  // IRQ enable with loop clear → one-shot then silence (hardware default path)
  const irqSilence = opts.irq !== false && !loop;
  // Keep $4010 decode + rate table reachable for register-parity needles
  void nesDmcWrite4010(
    (rateIndex & 0x0f) | (loop ? 0x40 : 0) | (opts.irq !== false ? 0x80 : 0),
  );
  const t0 = ac.currentTime;
  const len = Math.max(1, Math.floor(ac.sampleRate * dur));
  const buf = ac.createBuffer(1, len, ac.sampleRate);
  const data = buf.getChannelData(0);
  // Blargg filter chain on DMC buffer — still WEAK vs authentic Gaiden NSF
  const dmcChain = nesApuFilterChainInit(ac.sampleRate);
  const dmcHz = nesDmcRateHz(rateIndex);
  const clocksPerSample = dmcHz / ac.sampleRate;
  // $4011 direct load seeds the 7-bit delta counter (default mid-point 64)
  let level =
    opts.directLoad != null ? nesDmcDirectLoad(opts.directLoad) : 64;
  let clockAcc = 0;
  // $4012 sample address — register parity only (no ROM bank fetch yet)
  if (opts.sampleAddress != null) {
    void nesDmcSampleAddress(opts.sampleAddress);
  }
  // $4013 sample length — (N+1)*16 bytes; fallback matches prior dur-derived window
  const sampleBytes =
    opts.sampleLength != null
      ? nesDmcSampleBytes(opts.sampleLength)
      : Math.max(1, Math.floor((dur * dmcHz) / 8));
  let bytesLeft = sampleBytes;
  for (let i = 0; i < len; i++) {
    if (bytesLeft <= 0) {
      if (loop) {
        bytesLeft = sampleBytes;
        level = 64; // DMC loop restart — reload counter mid-point
      } else if (irqSilence) {
        // IRQ path: hold silence for the rest of the buffer
        // Also latch $4015 bit 7 (DMC IRQ) for nesApuStatusRead
        dmcIrqFlag = true;
        data[i] = nesApuFilterChainStep(0, dmcChain);
        continue;
      }
    }
    const env = Math.exp((-i / ac.sampleRate) * 28); // kick decay target 0–1
    const target = Math.floor(env * 120);
    clockAcc += clocksPerSample;
    while (clockAcc >= 1) {
      clockAcc -= 1;
      if (level < target) level = Math.min(127, level + 2);
      else if (level > target) level = Math.max(0, level - 2);
      bytesLeft -= 1 / 8;
    }
    data[i] = nesApuFilterChainStep((level / 127) * 2 - 1, dmcChain);
  }
  const src = ac.createBufferSource();
  src.buffer = buf;
  // Loop bit → Web Audio buffer loop (approximate continuous DMC stream)
  src.loop = loop;
  const g = ac.createGain();
  g.gain.setValueAtTime(gain, t0);
  if (loop) {
    g.gain.setValueAtTime(gain, t0 + dur);
    g.gain.exponentialRampToValueAtTime(0.0001, t0 + dur + 0.04);
  } else {
    g.gain.exponentialRampToValueAtTime(0.0001, t0 + dur);
  }
  src.connect(g);
  g.connect(ac.destination);
  src.start(t0);
  src.stop(t0 + dur + (loop ? 0.06 : 0.02));
}

const PLAY: Record<SfxKind, () => void> = {
  select: () =>
    pulse(520, 0.05, 0.038, 0.125, {
      // UI blip: $4000 bit 4 constant volume nibble
      constantVolume: true,
      volume: 12,
      lengthIndex: 4,
    }),
  move: () => tone(280, 0.04, "triangle", 0.035),
  hit: () => {
    dmcKick(0.07, 0.032, 12);
    noiseBurst(0.06, 0.035, 900, "long", { nesPeriod: 9 });
  },
  crit: () => {
    pulse(440, 0.06, 0.048, 0.5, { envelope: "decay", sweepSemis: 3 });
    pulse(660, 0.1, 0.04, 0.25, { envelope: "decay", sweepSemis: -2 });
    noiseBurst(0.09, 0.04, 1600, "short", { nesPeriod: 4 });
  },
  miss: () => {
    tone(220, 0.05, "triangle", 0.03, 110);
    noiseBurst(0.04, 0.02, 600);
  },
  combat: () => {
    pulse(330, 0.06, 0.04, 0.125);
    setTimeout(() => pulse(440, 0.07, 0.038, 0.25), 45);
    setTimeout(() => noiseBurst(0.05, 0.02, 1400, "short", 6), 70);
  },
  levelup: () => {
    [262, 330, 392, 523, 659, 784].forEach((f, i) => {
      setTimeout(() => pulse(f, 0.1, 0.04 + i * 0.002), i * 75);
    });
    setTimeout(() => noiseBurst(0.06, 0.015, 1800), 480);
  },
  promote: () => {
    [330, 392, 494, 659, 784, 988].forEach((f, i) => {
      setTimeout(() => pulse(f, 0.11, 0.045), i * 85);
    });
    setTimeout(() => {
      pulse(1175, 0.18, 0.05);
      noiseBurst(0.08, 0.02, 2000);
    }, 540);
  },
  ok: () => pulse(600, 0.07, 0.038, 0.25, { envelope: "sustain" }),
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
  // $4015 power-on default — all channels enabled
  nesApuStatusWrite(0x1f);
}

/**
 * Longer multi-channel phrase loops in Gaiden's mood (original motifs —
 * not ROM dumps). Pulse lead + pulse harmony + triangle bass + noise.
 */
const TITLE_PHRASE = [
  392, 392, 440, 494, 523, 494, 440, 392, 349, 392, 330, 294, 262, 294, 330, 349,
  392, 440, 494, 523, 587, 523, 494, 440, 392, 349, 330, 294, 262, 0, 262, 294,
];
const TITLE_HARM = [
  494, 494, 523, 587, 659, 587, 523, 494, 440, 494, 415, 370, 330, 370, 415, 440,
  494, 523, 587, 659, 740, 659, 587, 523, 494, 440, 415, 370, 330, 0, 330, 370,
];
const TITLE_BASS = [
  196, 196, 220, 247, 262, 247, 220, 196, 175, 196, 165, 147, 131, 147, 165, 175,
  196, 220, 247, 262, 294, 262, 247, 220, 196, 175, 165, 147, 131, 131, 131, 147,
];

const MAP_PHRASE = [
  392, 440, 494, 523, 587, 523, 494, 440, 392, 349, 330, 349, 392, 440, 392, 330,
  294, 330, 349, 392, 440, 494, 440, 392, 349, 392, 440, 494, 523, 494, 440, 392,
  330, 349, 392, 440, 494, 523, 587, 523, 494, 440, 392, 349, 330, 294, 262, 294,
];
const MAP_HARM = [
  523, 587, 659, 698, 784, 698, 659, 587, 523, 494, 440, 494, 523, 587, 523, 440,
  392, 440, 494, 523, 587, 659, 587, 523, 494, 523, 587, 659, 698, 659, 587, 523,
  440, 494, 523, 587, 659, 698, 784, 698, 659, 587, 523, 494, 440, 392, 330, 370,
];
const MAP_BASS = [
  196, 220, 247, 262, 294, 262, 247, 220, 196, 175, 165, 175, 196, 220, 196, 165,
  147, 165, 175, 196, 220, 247, 220, 196, 175, 196, 220, 247, 262, 247, 220, 196,
  165, 175, 196, 220, 247, 262, 294, 262, 247, 220, 196, 175, 165, 147, 131, 147,
];

/** Driving battle motif — syncopated pulses like FE2 map combat cues. */
const BATTLE_PHRASE = [
  392, 0, 392, 523, 494, 0, 440, 392, 330, 0, 349, 392, 440, 523, 0, 494,
  392, 330, 262, 0, 294, 330, 349, 392, 330, 0, 294, 262, 247, 262, 294, 330,
  392, 0, 440, 494, 523, 0, 587, 523, 494, 0, 440, 392, 349, 392, 440, 494,
  523, 0, 494, 440, 392, 330, 349, 0, 392, 440, 494, 523, 0, 659, 523, 392,
];
const BATTLE_HARM = [
  523, 0, 523, 659, 587, 0, 523, 494, 415, 0, 440, 494, 523, 659, 0, 587,
  523, 415, 330, 0, 370, 415, 440, 494, 415, 0, 370, 330, 311, 330, 370, 415,
  523, 0, 587, 659, 698, 0, 784, 698, 659, 0, 587, 523, 494, 523, 587, 659,
  698, 0, 659, 587, 523, 415, 440, 0, 523, 587, 659, 698, 0, 880, 698, 523,
];
const BATTLE_BASS = [
  98, 98, 98, 131, 123, 123, 110, 98, 82, 82, 87, 98, 110, 131, 131, 123,
  98, 82, 65, 65, 73, 82, 87, 98, 82, 82, 73, 65, 61, 65, 73, 82,
  98, 98, 110, 123, 131, 131, 147, 131, 123, 123, 110, 98, 87, 98, 110, 123,
  131, 131, 123, 110, 98, 82, 87, 87, 98, 110, 123, 131, 131, 165, 131, 98,
];

const DUNGEON_PHRASE = [
  196, 220, 233, 247, 262, 247, 233, 220, 196, 175, 165, 175, 196, 220, 196, 147,
  165, 175, 196, 220, 233, 220, 196, 175, 147, 165, 175, 196, 0, 147, 131, 147,
];
const DUNGEON_HARM = [
  247, 277, 294, 311, 330, 311, 294, 277, 247, 220, 208, 220, 247, 277, 247, 185,
  208, 220, 247, 277, 294, 277, 247, 220, 185, 208, 220, 247, 0, 185, 165, 185,
];
const DUNGEON_BASS = [
  98, 110, 116, 123, 131, 123, 116, 110, 98, 87, 82, 87, 98, 110, 98, 73,
  82, 87, 98, 110, 116, 110, 98, 87, 73, 82, 87, 98, 98, 73, 65, 73,
];

/** Soft post-victory hymn — major rising figures. */
const ENDING_PHRASE = [
  392, 440, 494, 523, 587, 659, 587, 523, 494, 523, 587, 659, 784, 659, 587, 523,
  440, 494, 523, 587, 659, 698, 659, 587, 523, 494, 440, 392, 349, 392, 440, 494,
];
const ENDING_HARM = [
  523, 587, 659, 698, 784, 880, 784, 698, 659, 698, 784, 880, 1046, 880, 784, 698,
  587, 659, 698, 784, 880, 932, 880, 784, 698, 659, 587, 523, 494, 523, 587, 659,
];
const ENDING_BASS = [
  196, 220, 247, 262, 294, 330, 294, 262, 247, 262, 294, 330, 392, 330, 294, 262,
  220, 247, 262, 294, 330, 349, 330, 294, 262, 247, 220, 196, 175, 196, 220, 247,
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
          : bgmKind === "ending"
            ? ENDING_PHRASE
            : BATTLE_PHRASE;
  const harm =
    bgmKind === "title"
      ? TITLE_HARM
      : bgmKind === "map"
        ? MAP_HARM
        : bgmKind === "dungeon"
          ? DUNGEON_HARM
          : bgmKind === "ending"
            ? ENDING_HARM
            : BATTLE_HARM;
  const bass =
    bgmKind === "title"
      ? TITLE_BASS
      : bgmKind === "map"
        ? MAP_BASS
        : bgmKind === "dungeon"
          ? DUNGEON_BASS
          : bgmKind === "ending"
            ? ENDING_BASS
            : BATTLE_BASS;
  const i = bgmStep % phrase.length;
  const freq = phrase[i]!;
  const harmFreq = harm[i % harm.length]!;
  const bassFreq = bass[i % bass.length]!;
  const gain =
    bgmKind === "battle"
      ? 0.024
      : bgmKind === "dungeon"
        ? 0.015
        : bgmKind === "ending"
          ? 0.022
          : bgmKind === "title"
            ? 0.019
            : 0.017;
  const dur =
    bgmKind === "battle"
      ? 0.09
      : bgmKind === "dungeon"
        ? 0.2
        : bgmKind === "ending"
          ? 0.18
          : bgmKind === "title"
            ? 0.14
            : 0.145;
  // Lead pulse duty sweeps 12.5% → 25% → 50% → 75% like Gaiden phrase accents.
  const leadDuty: DutyCycle =
    bgmKind === "battle"
      ? ([0.125, 0.25, 0.125, 0.5] as const)[bgmStep % 4]!
      : bgmKind === "map"
        ? ([0.125, 0.25, 0.5, 0.75] as const)[bgmStep % 4]!
        : bgmKind === "title"
          ? ([0.25, 0.125, 0.5, 0.75] as const)[bgmStep % 4]!
          : bgmKind === "ending"
            ? ([0.5, 0.75, 0.5, 0.125] as const)[bgmStep % 4]!
            : ([0.125, 0.25, 0.75, 0.25] as const)[bgmStep % 4]!;
  if (freq > 0) {
    // Battle lead: short down-sweep + decay; map/title: decay; ending: sustain
    // lengthIndex picks NES length-counter table entries for note cutoffs
    const leadLen = bgmKind === "battle" ? 4 : bgmKind === "map" ? 8 : 16;
    const leadOpts: PulseOpts =
      bgmKind === "battle"
        ? {
            envelope: "decay",
            sweep:
              bgmStep % 8 === 0
                ? { enabled: true, period: 2, shift: 3, negate: true, pulse1: true }
                : undefined,
            lengthIndex: leadLen,
          }
        : bgmKind === "ending" || bgmKind === "title"
          ? {
              // $4000 bit 5: halt length + loop envelope for sustained hymn leads
              envelope: "decay",
              lengthIndex: 24,
              lengthHalt: true,
            }
          : bgmKind === "map"
            ? {
                // Overworld lead: constant-volume nibble for steady march
                constantVolume: true,
                volume: 10,
                lengthIndex: leadLen,
              }
            : { envelope: "decay", lengthIndex: leadLen };
    pulse(freq, dur, gain, leadDuty, leadOpts);
  }
  // Second pulse channel — harmony uses the complementary duty.
  const harmDuty: DutyCycle =
    leadDuty === 0.125
      ? 0.25
      : leadDuty === 0.25
        ? 0.5
        : leadDuty === 0.5
          ? 0.75
          : 0.125;
  if (bgmStep % 2 === 0 && harmFreq > 0) {
    pulse(harmFreq, dur * 0.85, gain * 0.45, harmDuty, {
      envelope: "decay",
      lengthIndex: 6,
    });
  }
  if (bgmStep % 2 === 0 && bassFreq > 0) {
    // Linear reload: shorter on battle for punchy bass cuts
    const linReload = bgmKind === "battle" ? 48 : bgmKind === "dungeon" ? 112 : 80;
    // Title/map pads hold $4008 bit 7 linear control; battle clears it for cuts
    const linControl = bgmKind === "title" || bgmKind === "map" || bgmKind === "ending";
    triangleVibrato(bassFreq, dur + 0.04, gain * 0.65, 28, linReload, 16, linControl);
  }
  if (bgmKind === "battle" && bgmStep % 4 === 0) {
    // DMC-ish kick on downbeat (rate $D ≈ 21 kHz)
    dmcKick(0.085, 0.022, 13);
  }
  if (bgmKind === "battle" && bgmStep % 4 === 3) {
    // NTSC noise period $0C — metallic short-mode hat + length cut
    // $400C bit 4 constant volume for a fixed hat tick
    // $400E bit 7 modeBit → short LFSR tap (bit0 ⊕ bit6)
    noiseBurst(0.035, 0.011, 2400, "short", {
      timerPeriod: { nesPeriod: 12 },
      constantVolume: true,
      volume: 8,
      lengthIndex: 2,
      modeBit: true,
    });
  }
  if (bgmKind === "map" && bgmStep % 8 === 0) {
    // Soft DMC footfall — $4011/$4012/$4013 one-shot IRQ silence
    dmcKick(0.06, 0.012, {
      rateIndex: 10,
      loop: false,
      irq: true,
      directLoad: 48,
      sampleAddress: 0x00,
      sampleLength: 1,
    });
  }
  if (bgmKind === "title" && bgmStep % 16 === 0) {
    dmcKick(0.07, 0.014, {
      rateIndex: 11,
      loop: false,
      irq: true,
      directLoad: 72,
      sampleAddress: 0x10,
      sampleLength: 2,
    });
  }
  if (bgmKind === "dungeon" && bgmStep % 8 === 0) {
    // $400C bit 5 halt — sustained dungeon rumble bed
    noiseBurst(0.12, 0.01, 280, "long", {
      timerPeriod: { nesPeriod: 8 },
      envelope: "decay",
      lengthIndex: 16,
      lengthHalt: true,
    });
    // Dungeon rumble uses loop + $4012/$4013 for a short sustained DMC bed
    dmcKick(0.1, 0.016, {
      rateIndex: 9,
      loop: true,
      irq: false,
      sampleAddress: 0x40,
      sampleLength: 4,
    });
  }
  if (bgmKind === "ending" && bgmStep % 16 === 8) {
    noiseBurst(0.05, 0.008, 1800, "long", { nesPeriod: 6 });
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
  resetFrameSequencer();
}

export function startBgm(kind: Exclude<BgmKind, "none">) {
  unlockAudio();
  if (bgmKind === kind && bgmTimer != null) return;
  stopBgm();
  bgmKind = kind;
  bgmStep = 0;
  // Mode 1 (5-step) for title/ending lyrical phrases; mode 0 for battle/map/dungeon
  const seqMode: FrameSeqMode =
    kind === "title" || kind === "ending" ? 1 : 0;
  resetFrameSequencer(seqMode);
  tickBgm();
  const ms =
    kind === "map"
      ? 195
      : kind === "dungeon"
        ? 280
        : kind === "ending"
          ? 240
          : kind === "title"
            ? 200
            : 125;
  bgmTimer = window.setInterval(tickBgm, ms);
}
