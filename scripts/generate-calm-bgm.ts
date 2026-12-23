import { mkdirSync, writeFileSync } from "node:fs";
import { dirname, resolve } from "node:path";

type TrackDefinition = {
  filename: string;
  durationSecs: number;
  renderSample: (t: number) => number;
};

const SAMPLE_RATE = 22050;
const MASTER_GAIN = 0.32;

function clamp(value: number, min: number, max: number) {
  return Math.min(max, Math.max(min, value));
}

function envelope(t: number, duration: number) {
  const attack = Math.min(1, t / 2.5);
  const release = Math.min(1, (duration - t) / 2.5);
  return clamp(attack * release, 0, 1);
}

function mixSine(t: number, notes: number[]) {
  let signal = 0;
  for (const frequency of notes) {
    signal += Math.sin(2 * Math.PI * frequency * t);
  }
  return signal / Math.max(1, notes.length);
}

function writeMonoWav(outputPath: string, durationSecs: number, renderSample: (t: number) => number) {
  const sampleCount = Math.max(1, Math.floor(durationSecs * SAMPLE_RATE));
  const dataSize = sampleCount * 2;
  const buffer = Buffer.alloc(44 + dataSize);

  // RIFF header
  buffer.write("RIFF", 0);
  buffer.writeUInt32LE(36 + dataSize, 4);
  buffer.write("WAVE", 8);

  // fmt chunk
  buffer.write("fmt ", 12);
  buffer.writeUInt32LE(16, 16); // PCM
  buffer.writeUInt16LE(1, 20); // Audio format PCM
  buffer.writeUInt16LE(1, 22); // Mono
  buffer.writeUInt32LE(SAMPLE_RATE, 24);
  buffer.writeUInt32LE(SAMPLE_RATE * 2, 28); // Byte rate
  buffer.writeUInt16LE(2, 32); // Block align
  buffer.writeUInt16LE(16, 34); // Bits per sample

  // data chunk
  buffer.write("data", 36);
  buffer.writeUInt32LE(dataSize, 40);

  for (let index = 0; index < sampleCount; index += 1) {
    const t = index / SAMPLE_RATE;
    const sample = clamp(renderSample(t) * MASTER_GAIN, -1, 1);
    buffer.writeInt16LE(Math.round(sample * 32767), 44 + index * 2);
  }

  mkdirSync(dirname(outputPath), { recursive: true });
  writeFileSync(outputPath, buffer);
}

const tracks: TrackDefinition[] = [
  {
    filename: "pixel-dawn.wav",
    durationSecs: 22,
    renderSample: (t) => {
      const cycle = t % 11;
      const chord = cycle < 5.5 ? [261.63, 329.63, 392.0] : [293.66, 369.99, 440.0];
      const bed = mixSine(t, chord);
      const shimmer = 0.25 * Math.sin(2 * Math.PI * 2.1 * t) * Math.sin(2 * Math.PI * 523.25 * t);
      return (bed + shimmer) * envelope(t, 22);
    },
  },
  {
    filename: "meadow-loop.wav",
    durationSecs: 24,
    renderSample: (t) => {
      const cycle = t % 12;
      const bass = 0.6 * Math.sin(2 * Math.PI * 110 * t);
      const pad = 0.4 * mixSine(t, cycle < 6 ? [220, 277.18, 329.63] : [196, 246.94, 293.66]);
      const wind = 0.2 * Math.sin(2 * Math.PI * 0.35 * t) * Math.sin(2 * Math.PI * 660 * t);
      return (bass + pad + wind) * envelope(t, 24);
    },
  },
  {
    filename: "stadium-breeze.wav",
    durationSecs: 20,
    renderSample: (t) => {
      const pulse = 0.55 + 0.45 * Math.sin(2 * Math.PI * 0.12 * t);
      const pad = 0.5 * mixSine(t, [174.61, 220, 261.63]);
      const lead = 0.35 * Math.sin(2 * Math.PI * 349.23 * t + Math.sin(2 * Math.PI * 0.3 * t));
      return (pad + lead * pulse) * envelope(t, 20);
    },
  },
];

for (const track of tracks) {
  const outputPath = resolve(process.cwd(), "public", "audio", "bgm", track.filename);
  writeMonoWav(outputPath, track.durationSecs, track.renderSample);
  console.log(`Generated ${outputPath}`);
}
