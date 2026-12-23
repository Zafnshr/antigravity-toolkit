# Web Audio API Synthesis Manual: Zero-Dependency Acoustic Architecture

Living Books must never use external audio recordings (`.mp3` or `.wav` files). All soundscapes—cardiac cycles, valve acoustics, laminar and turbulent fluid flows, paper turns, tactile clicks, and warning sirens—are synthesized natively via the browser's `AudioContext`.

---

## 1. Safe Initialization & Browser Autoplay Handling

Modern browsers automatically suspend the `AudioContext` until the user performs an active touch or click gesture on the DOM.

```javascript
let audioCtx = null;

function getAudioContext() {
  if (!audioCtx) {
    const AudioContextClass = window.AudioContext || window.webkitAudioContext;
    audioCtx = new AudioContextClass();
  }
  if (audioCtx.state === 'suspended') {
    audioCtx.resume();
  }
  return audioCtx;
}

// Unlock audio context on the first user interaction
window.addEventListener('pointerdown', () => {
  getAudioContext();
}, { once: true });
```

---

## 2. Cardiac Acoustics: S1, S2, and Pathological Murmurs

The physiological heart sound comprises two primary valve closures:
- **$S_1$ (First heart sound):** Closure of mitral and tricuspid valves. Lower pitch, slightly longer duration, duller timbre.
- **$S_2$ (Second heart sound):** Closure of aortic and pulmonary valves. Shorter, sharper, higher pitch.

### Heart Sound Synthesizer Engine
```javascript
function playPhysiologicalBeat(heartRateBpm = 72, afterloadRatio = 1.0) {
  const ctx = getAudioContext();
  if (!ctx) return;

  const now = ctx.currentTime;
  const cycleDuration = 60 / heartRateBpm;
  const systolicInterval = Math.min(0.24, cycleDuration * 0.35);

  // --- S1 SOUND GENERATOR (Lub) ---
  const osc1 = ctx.createOscillator();
  const gain1 = ctx.createGain();
  const filter1 = ctx.createBiquadFilter();

  osc1.type = 'sine';
  osc1.frequency.setValueAtTime(68, now);
  osc1.frequency.exponentialRampToValueAtTime(38, now + 0.08);

  filter1.type = 'lowpass';
  filter1.frequency.setValueAtTime(110, now);

  gain1.gain.setValueAtTime(0.0001, now);
  gain1.gain.linearRampToValueAtTime(0.18, now + 0.015);
  gain1.gain.exponentialRampToValueAtTime(0.0001, now + 0.09);

  osc1.connect(filter1);
  filter1.connect(gain1);
  gain1.connect(ctx.destination);

  osc1.start(now);
  osc1.stop(now + 0.095);

  // --- S2 SOUND GENERATOR (Dub) ---
  const s2Start = now + systolicInterval;
  const osc2 = ctx.createOscillator();
  const gain2 = ctx.createGain();
  const filter2 = ctx.createBiquadFilter();

  osc2.type = 'sine';
  // Higher frequency closure under high afterload
  const baseS2Freq = 95 * afterloadRatio;
  osc2.frequency.setValueAtTime(baseS2Freq, s2Start);
  osc2.frequency.exponentialRampToValueAtTime(45, s2Start + 0.06);

  filter2.type = 'lowpass';
  filter2.frequency.setValueAtTime(160, s2Start);

  gain2.gain.setValueAtTime(0.0001, s2Start);
  gain2.gain.linearRampToValueAtTime(0.15, s2Start + 0.012);
  gain2.gain.exponentialRampToValueAtTime(0.0001, s2Start + 0.075);

  osc2.connect(filter2);
  filter2.connect(gain2);
  gain2.connect(ctx.destination);

  osc2.start(s2Start);
  osc2.stop(s2Start + 0.08);
}
```

---

## 3. Physical Paper Sound Synthesizers

### Realistic Multi-Slice Page Turn Rustle
A realistic page rustle combines shaped white noise with a moving bandpass filter that mimics paper friction:

```javascript
function playPageTurnAcoustic() {
  const ctx = getAudioContext();
  if (!ctx) return;

  const duration = 0.22;
  const bufferSize = ctx.sampleRate * duration;
  const buffer = ctx.createBuffer(1, bufferSize, ctx.sampleRate);
  const data = buffer.getChannelData(0);

  // Generate pinkish-white noise with exponential decay
  for (let i = 0; i < bufferSize; i++) {
    const decay = Math.exp(-i / (bufferSize * 0.35));
    data[i] = (Math.random() * 2 - 1) * decay;
  }

  const noise = ctx.createBufferSource();
  noise.buffer = buffer;

  const filter = ctx.createBiquadFilter();
  filter.type = 'bandpass';
  filter.Q.value = 1.8;
  filter.frequency.setValueAtTime(1400, ctx.currentTime);
  filter.frequency.exponentialRampToValueAtTime(260, ctx.currentTime + duration);

  const gain = ctx.createGain();
  gain.gain.setValueAtTime(0.14, ctx.currentTime);
  gain.gain.exponentialRampToValueAtTime(0.0001, ctx.currentTime + duration);

  noise.connect(filter);
  filter.connect(gain);
  gain.connect(ctx.destination);

  noise.start();
}
```

### Pop-up Paper Spring Sound
When the 3D paper model rises from the page, a soft friction click and wood-toned spring resonance are played:

```javascript
function playPopUpRiseAcoustic() {
  const ctx = getAudioContext();
  if (!ctx) return;

  const now = ctx.currentTime;
  const osc = ctx.createOscillator();
  const gain = ctx.createGain();

  osc.type = 'triangle';
  osc.frequency.setValueAtTime(220, now);
  osc.frequency.exponentialRampToValueAtTime(440, now + 0.12);
  osc.frequency.exponentialRampToValueAtTime(330, now + 0.25);

  gain.gain.setValueAtTime(0.08, now);
  gain.gain.exponentialRampToValueAtTime(0.0001, now + 0.25);

  osc.connect(gain);
  gain.connect(ctx.destination);

  osc.start(now);
  osc.stop(now + 0.25);
}
```

---

## 4. UI Tactile Feedback & Alarms

1. **Slider Drag Tick:** Micro-click played during parameter adjustments:
   ```javascript
   function playTick() {
     const ctx = getAudioContext();
     if (!ctx) return;
     const osc = ctx.createOscillator();
     const gain = ctx.createGain();
     osc.type = 'sine';
     osc.frequency.setValueAtTime(900, ctx.currentTime);
     gain.gain.setValueAtTime(0.04, ctx.currentTime);
     gain.gain.exponentialRampToValueAtTime(0.0001, ctx.currentTime + 0.02);
     osc.connect(gain);
     gain.connect(ctx.destination);
     osc.start();
     osc.stop(ctx.currentTime + 0.02);
   }
   ```

2. **Angioedema Warning Alarm:** Pulsing square wave indicating dangerous drug interactions:
   ```javascript
   function playAlarm() {
     const ctx = getAudioContext();
     if (!ctx) return;
     const osc = ctx.createOscillator();
     const gain = ctx.createGain();
     osc.type = 'sawtooth';
     osc.frequency.setValueAtTime(320, ctx.currentTime);
     osc.frequency.linearRampToValueAtTime(180, ctx.currentTime + 0.18);
     gain.gain.setValueAtTime(0.12, ctx.currentTime);
     gain.gain.exponentialRampToValueAtTime(0.0001, ctx.currentTime + 0.18);
     osc.connect(gain);
     gain.connect(ctx.destination);
     osc.start();
     osc.stop(ctx.currentTime + 0.18);
   }
   ```
