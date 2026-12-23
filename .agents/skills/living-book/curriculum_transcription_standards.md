# Curriculum Transcription Standards: Strict Zero-Summarization & Complete Extraction

This document establishes the binding protocols for transcribing academic lectures, medical slide decks, and scientific syllabi into a Living Book without information loss.

---

## 1. The Zero-Summarization Directive

### Absolute Prohibitions
1. **Never condense multi-point classifications into generic summaries.**
   - *Violation:* Writing "Heart failure drugs include various diuretics, vasodilators, and RAAS inhibitors."
   - *Requirement:* Explicitly listing every single class, subclass, and prototype drug present in the lecture:
     1. RAAS Inhibitors (ACEIs, ARBs, ARNI, MRAs e.g., Spironolactone, Eplerenone)
     2. Diuretics (Loop, Thiazides, Acetazolamide)
     3. $\beta$-Blockers & Ivabradine (acting on SA node only)
     4. Positive Inotropic Agents (Dopamine, Dobutamine, PDE-III inhibitors, Cardiac glycosides / Digoxin)
     5. Vasodilators
     6. SGLT2 Inhibitors (Sodium-Glucose Cotransporter 2 inhibitors)
     7. Others (IV Nesiritide, Vasopressin Antagonists / Vaptans)

2. **Never omit pharmacokinetic tables or clinical parameters.**
   - All half-lives ($t_{1/2} < 2\text{ h}$ for Captopril), active metabolites (Enalaprilat as the sole IV formulation), elimination routes (Fosinopril dual hepatic/renal clearance), and bioactivation states (Captopril & Lisinopril as active parent drugs, all others as prodrugs) must be retained verbatim.

3. **Never drop clinical stages or diagnostic classification frameworks.**
   - If the lecture features the ESC 2026 / ACC/AHA staging (Stage A: At risk, Stage B: Pre-HF, Stage C: Symptomatic HF, Stage D: Advanced HF), all diagnostic criteria, structural cardiac parameters, and biomarker requirements (elevated natriuretic peptides, persistent troponin elevations) must be fully documented.

---

## 2. Structural Mapping Strategy (Slides to Dual-Page Spreads)

To ensure 100% curriculum coverage without compressing concepts, map slides methodically across chapters:

| Spread / Chapter | Source Slide Allocation | Core Content Coverage | Interactive Lab Focus |
|---|---|---|---|
| **Chapter 1** | Slides 1 to 5 | • Definition of HF<br>• Reflex baroreceptor activation<br>• Sympathetic surge & RAAS trigger<br>• Acute Decompensated vs Chronic HF | **The Hemodynamic Vicious Cycle:**<br>Simulating baroreceptor reflex, falling cardiac output, peripheral vasoconstriction, and fluid congestion. |
| **Chapter 2** | Slides 6 to 8 | • HFrEF (Systolic, LVEF < 50%, thin walls)<br>• HFpEF (Diastolic, LVEF $\ge$ 50%, stiff walls)<br>• All 8 classic clinical symptoms<br>• ESC 2026 Stages A, B, C, D | **Bi-Ventricular Geometry & Staging Lab:**<br>Dynamic morphing between thin/dilated and thick/hypertrophic chambers; diagnostic biomarker stage mapper. |
| **Chapter 3** | Slides 9 to 13 | • Master 7 drug classes<br>• RAAS pathway biochemistry<br>• ACEIs: Mechanism, 5 benefits, 4 indications<br>• Full PK breakdown (Captopril, Lisinopril, Fosinopril, Enalaprilat)<br>• 7 adverse effects & contraindications | **ACE & Glomerular Micro-Hemodynamics:**<br>Efferent vs afferent arteriolar resistance, intraglomerular pressure, dry cough bradykinin threshold, and PK drug matcher. |
| **Chapter 4** | Slides 14 to 17 | • ARBs: $AT_1$ blockade, sparing $AT_2$<br>• ARB members (Old vs New)<br>• ARNI: Sacubitril + Valsartan mechanism<br>• Neprilysin role in ANP, BNP, CNP, BK, Ang II<br>• The 36-hour washout requirement | **Dual-Pathway ARNI & Kinin Reactor:**<br>Enzymatic inhibition of Neprilysin vs ACE, ANP/BNP natriuresis counter, and angioedema risk monitor. |
| **Chapter 5** | Slide 18 + Synthesis | • High-yield synthesis<br>• Complete comparative pharmacology matrix<br>• Clinical decision algorithms<br>• Black-box warnings | **Clinical Mastery & Board Examination:**<br>6 multi-tiered clinical case vignettes with immediate rationales, counter-analyses, and 3-star scoring. |

---

## 3. Left-Page Typography & Structural Components

Every left page must feature the following structural components in order:

### A. Academic Module Header
```html
<h2 class="academic-title">
  <span class="module-code">CVS-PHARM-202</span>
  <span class="main-heading">Pathophysiology of Heart Failure & Compensatory Mechanics</span>
</h2>
```

### B. Exposition Paragraphs
Written in clear, authoritative clinical language. Introduce each physiological principle in 2 to 3 well-crafted sentences.

### C. Unabridged Technical Points & Comparative Tables
Bullet points must never be truncated. When comparing two states (e.g., HFrEF vs HFpEF), use clear Markdown or HTML tables:

```html
<table class="clinical-spec-table">
  <thead>
    <tr>
      <th>Parameter</th>
      <th>HFrEF (Systolic HF)</th>
      <th>HFpEF (Diastolic HF)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Left Ventricular Ejection Fraction (LVEF)</strong></td>
      <td><bdi dir="ltr">&lt; 50%</bdi></td>
      <td><bdi dir="ltr">&ge; 50%</bdi></td>
    </tr>
    <tr>
      <td><strong>Chamber Anatomy</strong></td>
      <td>Stretched, dilated, thin ventricular walls</td>
      <td>Stiff, thickened, hypertrophied muscular walls</td>
    </tr>
    <tr>
      <td><strong>Primary Mechanical Defect</strong></td>
      <td>Inability to contract and eject blood effectively</td>
      <td>Inability to relax and fill adequately with venous return</td>
    </tr>
  </tbody>
</table>
```

### D. The Yellow Sticky Note ("Clinical Pearl")
Placed in the margin or following the text with a `-0.5deg` CSS rotation, golden-amber border, and warm yellow background:
```html
<div class="sticky-pearl-note">
  <div class="pearl-badge">Clinical Pearl (ASNU Faculty of Medicine)</div>
  <p>Compensatory sympathetic and RAAS mechanisms sustain mean arterial pressure during acute blood loss, but in chronic HF they drive cardiac remodeling, apoptosis, and progressive pump failure.</p>
</div>
```

### E. The Predict-then-Reveal Interactive Flap
Engineered directly to confront and resolve common misconceptions:
```html
<div class="flap-container" onclick="this.classList.toggle('revealed')">
  <div class="flap-cover">
    <span class="icon">🤔</span>
    <span class="question-text">Predict: Why does excessive venous volume expansion fail to rescue cardiac output?</span>
    <span class="instruction-cue">Tap to unfold paper</span>
  </div>
  <div class="flap-interior">
    <p><strong>Physiological Reality:</strong> The Frank-Starling law applies only up to the optimal sarcomere length (<bdi dir="ltr">L<sub>0</sub> &approx; 2.2 &mu;m</bdi>). Excessive filling overstretches myofilaments, decreasing cross-bridge formation while driving pulmonary capillary pressure above 20 mmHg, triggering acute pulmonary edema without increasing stroke volume.</p>
  </div>
</div>
```
