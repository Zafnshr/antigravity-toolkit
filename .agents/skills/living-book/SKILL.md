---
name: living-book
description: Transforms any textbook chapter, academic syllabus, or lecture PDF into an interactive, zero-dependency, single-file HTML5 "Living Book" featuring genuine CSS 3D pop-up paper mechanics, realistic multi-slice 3D page turning, Web Audio API synthesis, real-time Canvas simulation laboratories, and unabridged, zero-summarization curriculum fidelity. Use whenever the user requests a "Living Book", "كتاب حي", or asks to convert lecture notes or textbook chapters into an interactive offline book experience.
---

# Living Book Master Architectural Manual

A master-level engineering and instructional design specification for constructing production-grade **"Living Books"** (الكتاب الحيّ) — single-file, zero-dependency HTML5 web applications that transform static academic, medical, and scientific curricula into physical-feel, three-dimensional digital book artifacts.

## Core Non-Negotiables & Guiding Principles

### 1. Unabridged Scientific Fidelity (Strict Zero-Summarization)
- **Zero Omission:** Never compress, abridge, or omit clinical classifications, stages, drug members, pharmacokinetic metrics ($t_{1/2}$, bioavailability, elimination pathways), adverse effects, contraindications, or molecular mechanisms found in the source material.
- **Verbatim Academic Rigor:** Preserve exact medical, pharmacological, and physical terminology. If the lecture classifies heart failure across 4 onset types, 2 ejection fraction classes, 4 ESC stages (A to D), and 7 distinct pharmacological classes, all of them must be present in full detail without merging or generic placeholders.
- **Equations & Numbers:** Every equation must be written explicitly with real variables and units isolated via `<bdi dir="ltr">`.

### 2. Physical 3D Book Experience & Pop-up Paper Mechanics
- **Natural Perspective & Environment:** The book rests on a light natural oak desk crafted via SVG procedural noise filters (`feTurbulence`) and directional lighting gradients.
- **Genuine 3D Page Turning:** Multi-slice jointed paper geometry that bends and curls along the spine with dynamic cast shadows and page-rustle acoustic synthesis.
- **Pop-Up Origami Mechanics (CSS 3D):** Models physically fold flat onto the paper surface prior to a page turn, then erect upward with spring dynamics (`cubic-bezier(0.34, 1.56, 0.64, 1)`) and cast realistic dynamic shadows onto the page.
- **Strict Rendering Preservation:** No `overflow: hidden`, `opacity < 1`, or CSS `filter` on ancestor elements of 3D objects, as these break browser `transform-style: preserve-3d` contexts.

### 3. Active Sensory Feedback & The "Aha!" Moment
- **Real-Time Interactive Laboratories:** The right page of every chapter features an active simulation lab. Sliders and toggles update mathematical models, graphics, and synthesized audio in real time during dragging.
- **Procedural Web Audio API:** Zero external audio files. Heartbeats ($S_1$, $S_2$, murmurs), page turns, receptor docks, and alert alarms are generated using native oscillators, noise buffers, and biquad filter envelopes.
- **No Autoplay Pitfalls:** Audio initializes smoothly upon the user's first interaction without throwing unhandled exceptions.

### 4. Dual-Page Architecture & Instructional Scaffolding
- **Left Page (Cognitive Anchor):**
  - Section title with academic module badge.
  - Rigorous prose in the student's register.
  - Comprehensive bulleted breakdowns and structured comparison tables.
  - Distinct yellow sticky note (**Clinical Pearl / Core Law**) tilted at -0.5°.
  - Interactive **"Predict then Reveal"** paper flap addressing widespread student misconceptions.
- **Right Page (Interactive Laboratory):**
  - Pop-up paper mechanism / Canvas 2D/3D visual simulation.
  - High-precision control deck (sliders, multi-state drug selectors, scenario switches).
  - Multi-card live telemetry banner (e.g., LVEF, GFR, SVR, Safety Warning).
- **Final Chapter (Clinical Board / Mastery Arena):** Multi-round case challenges adapted from authentic exam vignettes with instant scientific rationales and a 3-star scoring system.

## Modular Architectural References

Consult the supplementary files in this skill for exhaustive implementation details:
- `css_3d_engine_guide.md`: CSS 3D pop-up mathematics, jointed spine mesh page turning, and SVG desk rendering.
- `web_audio_synthesis_manual.md`: Zero-dependency Web Audio API sound generator implementations.
- `curriculum_transcription_standards.md`: Detailed protocol for ensuring 100% syllabus preservation with zero omissions.
- `canvas_simulation_laboratories.md`: Dynamic Canvas 2D/3D biomedical/physical rendering and particle dynamics.

## Standard Living Book Construction Workflow

```
1. Ingest Full Source Material (PDF / Slides / Textbook Chapter)
   └── Inventory every concept, classification, table, number, and diagram
2. Structure Chapters (3 to 6 Chapters + Final Assessment Arena)
   └── Map 100% of curriculum items to distinct dual-page spreads
3. Formulate the "Aha!" Moment for Each Chapter
   └── Define the core interactive laboratory and tactile feedback
4. Assemble Left Page Theory & Flap Misconceptions
   └── Draft unabridged clinical text, pearls, and predict-reveal flaps
5. Code Right Page Canvas / CSS 3D Simulation Engines
   └── Connect UI controls to live formulas and Web Audio synthesis
6. Wire Bilingual Architecture & Utilities
   └── Full English (LTR) ⇄ Arabic (RTL) mirroring + Teacher Mode
7. Validate Single-File Zero-Dependency Output
   └── Test in browser, verify zero CDN calls, verify responsive layout
```
