# CSS 3D Pop-Up Paper Mechanics & 3D Book Environment Manual

This guide details the exact mathematics, CSS rules, DOM hierarchies, and visual rendering techniques required to build genuine 3D pop-up origami paper models, dynamic shadows, and physical multi-slice page turning.

---

## 1. Natural Wood Desk Environment

The book rests on an organic light oak desk surface. Do NOT use flat brown hex colors. Procedural wood grain is generated via inline SVG filter textures:

```html
<svg style="display:none;">
  <defs>
    <filter id="wood-grain-texture" x="0%" y="0%" width="100%" height="100%">
      <feTurbulence type="fractalNoise" baseFrequency="0.04 0.005" numOctaves="4" result="noise" />
      <feColorMatrix type="matrix" values="
        0.82 0 0 0 0.12
        0 0.65 0 0 0.08
        0 0 0.45 0 0.04
        0 0 0 1 0" in="noise" result="coloredNoise" />
      <feComposite operator="in" in2="SourceGraphic" />
    </filter>
  </defs>
</svg>
```

### Ambient Room Lighting & Shadows
```css
body {
  background: radial-gradient(circle at 50% 25%, #f4e8d3 0%, #d8be9b 45%, #8d6235 85%, #422912 100%);
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  perspective: 2200px;
  overflow-x: hidden;
  margin: 0;
  padding: 15px;
}
```

---

## 2. 3D Book Anatomy & Preserve-3D Invariants

### The Golden Rule of 3D Stacking Contexts
Any CSS property that creates a new stacking context with clipping or flattening will **DESTROY** `transform-style: preserve-3d`. 
**NEVER** apply the following to the book stage, book shell, spread, or any parent of a 3D pop-up element:
- `overflow: hidden`
- `opacity` with a value less than 1.0
- `filter` (blur, drop-shadow, etc.)
- `clip-path`
- `mask`

### Stage and Book Structure
```html
<div class="book-viewport">
  <div class="book-binder">
    <div class="book-cover back-cover"></div>
    <div class="book-pages-stack">
      <div class="spread-container">
        <div class="page page-left"><!-- Content --></div>
        <div class="gutter-spine"></div>
        <div class="page page-right">
          <div class="popup-stage-3d">
            <!-- 3D Origami Panels -->
          </div>
        </div>
      </div>
    </div>
  </div>
</div>
```

### Essential 3D CSS Rules
```css
.book-viewport {
  width: min(96vw, 1100px);
  height: min(88vh, 760px);
  perspective: 2400px;
  perspective-origin: 50% 45%;
}

.book-binder {
  width: 100%;
  height: 100%;
  position: relative;
  transform-style: preserve-3d;
  transform: rotateX(8deg);
  transition: transform 0.6s cubic-bezier(0.25, 1, 0.5, 1);
}

.spread-container {
  width: 100%;
  height: 100%;
  display: flex;
  background: #fbf7ee;
  border-radius: 8px;
  position: relative;
  transform-style: preserve-3d;
  box-shadow: 
    0 30px 70px rgba(25, 15, 5, 0.45),
    0 10px 25px rgba(0, 0, 0, 0.25),
    inset 0 0 60px rgba(180, 150, 110, 0.15);
}

/* Central Book Spine Valley */
.gutter-spine {
  position: absolute;
  top: 0;
  bottom: 0;
  left: 50%;
  width: 50px;
  transform: translateX(-50%);
  background: linear-gradient(90deg, 
    rgba(30, 20, 10, 0.24) 0%, 
    rgba(30, 20, 10, 0.08) 30%, 
    rgba(30, 20, 10, 0.02) 50%, 
    rgba(30, 20, 10, 0.08) 70%, 
    rgba(30, 20, 10, 0.24) 100%);
  pointer-events: none;
  z-index: 20;
}
```

---

## 3. Pop-Up Origami Paper Physics (True CSS 3D)

Pop-up book illustrations rise from the flat page like real folding paper structures hinged along horizontal creaselines.

### The Two-Panel Fold Mechanism
When a page opens, a base tab is attached to the page surface (`transform-origin: bottom center`), and an upper facade rotates upward in counter-perspective.

```html
<div class="popup-stage-3d">
  <!-- Ground Shadow Plane -->
  <div class="popup-ground-shadow"></div>
  
  <!-- Hinge Base -->
  <div class="popup-assembly">
    <!-- Front Panel -->
    <div class="popup-panel popup-front">
      <div class="hand-drawn-sketch organ-sketch">
        <!-- SVG or Canvas Vector Artwork -->
      </div>
    </div>
    <!-- Depth Strut (Supports 3D Volume) -->
    <div class="popup-panel popup-strut"></div>
    <!-- Secondary Articulated Layer -->
    <div class="popup-panel popup-top-flange"></div>
  </div>
</div>
```

### Dynamic Spring Physics (Erection Keyframes)
```css
.popup-stage-3d {
  width: 100%;
  height: 280px;
  position: relative;
  perspective: 1200px;
  transform-style: preserve-3d;
  display: flex;
  align-items: center;
  justify-content: center;
}

.popup-assembly {
  position: absolute;
  bottom: 30px;
  width: 220px;
  height: 200px;
  transform-style: preserve-3d;
  transform-origin: bottom center;
  transform: rotateX(0deg);
  transition: transform 0.8s cubic-bezier(0.34, 1.56, 0.64, 1);
}

/* Page Open State: Panel rises to 72 degrees */
.page.active .popup-assembly {
  transform: rotateX(-72deg);
}

/* Hand-Drawn Pencil & Paper Texture for Pop-ups */
.popup-panel {
  position: absolute;
  width: 100%;
  height: 100%;
  background: #fbf9f2;
  border: 1.5px solid #635748;
  box-shadow: 2px 2px 0px rgba(99, 87, 72, 0.2);
  transform-style: preserve-3d;
  backface-visibility: hidden;
  border-radius: 4px;
}

/* Dynamic Paper Cast Shadow */
.popup-ground-shadow {
  position: absolute;
  bottom: 20px;
  width: 240px;
  height: 80px;
  background: radial-gradient(ellipse at center, rgba(60, 45, 30, 0.45) 0%, rgba(60, 45, 30, 0) 70%);
  transform: rotateX(90deg) translateZ(-10px) scale(0.2);
  transition: transform 0.8s ease, opacity 0.8s ease;
  opacity: 0.2;
}

.page.active .popup-ground-shadow {
  transform: rotateX(90deg) translateZ(-10px) scale(1);
  opacity: 0.65;
}
```

---

## 4. Multi-Segment Jointed Mesh Page Turning

Flat cardboard page flipping looks synthetic. Real book pages flex along the spine. We split the turning leaf into 4 or 5 vertical strips linked by nested `preserve-3d` hinges.

```html
<div class="turn-leaf-mesh">
  <div class="mesh-segment seg-1">
    <div class="mesh-segment seg-2">
      <div class="mesh-segment seg-3">
        <div class="mesh-segment seg-4">
          <!-- Page Face Content -->
        </div>
      </div>
    </div>
  </div>
</div>
```

```css
.turn-leaf-mesh {
  position: absolute;
  right: 0;
  top: 0;
  width: 50%;
  height: 100%;
  transform-style: preserve-3d;
  transform-origin: left center;
  z-index: 50;
  pointer-events: none;
}

.mesh-segment {
  width: 25%;
  height: 100%;
  position: absolute;
  left: 100%;
  top: 0;
  transform-style: preserve-3d;
  transform-origin: left center;
  transition: transform 0.85s cubic-bezier(0.25, 1, 0.5, 1);
}

/* Progressive curvature curl during transition */
.book.turning-forward .turn-leaf-mesh > .seg-1 {
  transform: rotateY(-35deg);
}
.book.turning-forward .seg-1 > .seg-2 {
  transform: rotateY(-25deg);
}
.book.turning-forward .seg-2 > .seg-3 {
  transform: rotateY(-20deg);
}
.book.turning-forward .seg-3 > .seg-4 {
  transform: rotateY(-15deg);
}
```
