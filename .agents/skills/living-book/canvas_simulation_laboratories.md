# Canvas Simulation Laboratories: Dynamic Biomedical & Physical Engines

This guide details the implementation of high-performance Canvas 2D and 3D simulation engines for Living Books, covering Retina display scaling, particle micro-dynamics, mathematical differential equations, and interactive anatomical models.

---

## 1. High-DPI Display Calibration (Retina Sharpness)

Standard Canvas elements appear blurry on high-resolution displays unless calibrated against `window.devicePixelRatio`:

```javascript
function setupRetinaCanvas(canvas) {
  const dpr = window.devicePixelRatio || 1;
  const rect = canvas.getBoundingClientRect();

  // Set buffer resolution to match physical pixels
  canvas.width = rect.width * dpr;
  canvas.height = rect.height * dpr;

  const ctx = canvas.getContext('2d');
  ctx.scale(dpr, dpr);
  return { ctx, width: rect.width, height: rect.height };
}
```

---

## 2. Dynamic Anatomical Morphing: Ventricular Cavities

Rather than relying on static anatomical images, the simulation renders dynamic vector geometry that recalculates wall thickness, chamber volume, and contractile velocity in real time.

```javascript
class VentricleRenderer {
  constructor(canvas) {
    this.canvas = canvas;
    this.ctx = canvas.getContext('2d');
    this.phase = 0;
  }

  render(contractility, afterload, mode = 'HFrEF') {
    const { ctx } = this;
    const w = this.canvas.width / (window.devicePixelRatio || 1);
    const h = this.canvas.height / (window.devicePixelRatio || 1);
    ctx.clearRect(0, 0, w, h);

    this.phase += 0.04 + (contractility * 0.05);
    const beatCycle = Math.sin(this.phase);

    ctx.save();
    ctx.translate(w / 2, h / 2);

    let wallThickness, chamberWidth, chamberHeight;

    if (mode === 'HFrEF') {
      // Dilated, thin-walled ventricle failing in systole
      wallThickness = 6;
      chamberWidth = 85 + (beatCycle * 12 * contractility);
      chamberHeight = 110 + (beatCycle * 14 * contractility);
      ctx.strokeStyle = '#c0392b';
      ctx.fillStyle = 'rgba(231, 76, 60, 0.12)';
    } else {
      // Concentric hypertrophied, stiff-walled ventricle failing in diastole
      wallThickness = 22;
      chamberWidth = 52 + (beatCycle * 8 * contractility);
      chamberHeight = 75 + (beatCycle * 9 * contractility);
      ctx.strokeStyle = '#8e44ad';
      ctx.fillStyle = 'rgba(142, 68, 173, 0.14)';
    }

    // Outer Myocardial Wall
    ctx.lineWidth = wallThickness;
    ctx.beginPath();
    ctx.ellipse(0, 0, chamberWidth + wallThickness / 2, chamberHeight + wallThickness / 2, 0, 0, Math.PI * 2);
    ctx.stroke();

    // Endocardial Cavity Fill
    ctx.beginPath();
    ctx.ellipse(0, 0, chamberWidth, chamberHeight, 0, 0, Math.PI * 2);
    ctx.fill();

    // Wall Stress Force Vectors
    const numVectors = 8;
    ctx.strokeStyle = '#d35400';
    ctx.lineWidth = 1.5;
    for (let i = 0; i < numVectors; i++) {
      const angle = (i * Math.PI * 2) / numVectors;
      const xStart = Math.cos(angle) * chamberWidth;
      const yStart = Math.sin(angle) * chamberHeight;
      const stressLength = 10 * afterload;
      const xEnd = Math.cos(angle) * (chamberWidth + stressLength);
      const yEnd = Math.sin(angle) * (chamberHeight + stressLength);

      ctx.beginPath();
      ctx.moveTo(xStart, yStart);
      ctx.lineTo(xEnd, yEnd);
      ctx.stroke();
    }

    ctx.restore();
  }
}
```

---

## 3. Micro-Fluidics & Molecular Particle Pipelines

To visualize renal glomerular filtration, vascular blood flow, and receptor binding, particle physics pipelines simulate concentration gradients and flow rates in real time.

```javascript
class ParticleFlowSystem {
  constructor(maxParticles = 60) {
    this.particles = [];
    for (let i = 0; i < maxParticles; i++) {
      this.particles.push({
        x: Math.random() * 200,
        y: (Math.random() - 0.5) * 20,
        speed: 1 + Math.random() * 2,
        color: '#e74c3c',
        radius: 2.5
      });
    }
  }

  updateAndDraw(ctx, vesselWidth, flowVelocity, filtrationRate) {
    ctx.save();
    for (const p of this.particles) {
      p.x += p.speed * flowVelocity;
      if (p.x > 200) {
        p.x = 0;
        p.y = (Math.random() - 0.5) * (vesselWidth - 6);
      }

      // Filtered fluid branch
      if (p.x > 80 && p.x < 120 && Math.random() < filtrationRate * 0.05) {
        ctx.fillStyle = '#f1c40f'; // Filtered urinary solute
        ctx.beginPath();
        ctx.arc(p.x, p.y + 35, 1.8, 0, Math.PI * 2);
        ctx.fill();
      }

      ctx.fillStyle = p.color;
      ctx.beginPath();
      ctx.arc(p.x, p.y, p.radius, 0, Math.PI * 2);
      ctx.fill();
    }
    ctx.restore();
  }
}
```

---

## 4. Real-Time Telemetry & Mathematical Consistency

Every simulation must tie user controls to live physiological formulas. Display the formulas and their computed values directly in the interface:

```javascript
function calculateHemodynamicMetrics(contractility, svr, bloodVolume) {
  // Stroke Volume (SV) in mL
  const sv = (contractility * 1.2) * (140 / (svr * 0.8));
  
  // End-Diastolic Volume (EDV) in mL
  const edv = 110 + (bloodVolume * 0.6);
  
  // Left Ventricular Ejection Fraction (LVEF)
  const lvef = Math.min(75, Math.max(15, (sv / edv) * 100));
  
  // Cardiac Output (CO) in L/min at 75 bpm
  const co = (sv * 75) / 1000;
  
  // Mean Arterial Pressure (MAP) via Ohm's law: MAP = CO * SVR
  const map = (co * (svr / 80) * 18).toFixed(0);

  return {
    lvef: Math.round(lvef),
    co: co.toFixed(1),
    map: map,
    sv: Math.round(sv)
  };
}
```
