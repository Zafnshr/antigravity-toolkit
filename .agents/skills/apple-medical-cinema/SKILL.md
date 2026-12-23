---
name: apple-medical-cinema
description: >-
  End-to-end production workflow for Apple-Keynote-grade 9:16 vertical clinical
  case, medical explainer, and academic presentation videos (1080x1920 @ 30fps).
  Combines live presenter footage with deterministic HTML/SVG/CSS medical motion
  graphics via Chrome CDP, dynamic rounded-corner PiP framing, Arabic/English
  BiDi broadcast subtitles, presenter name-tag morphing, rubric-aligned Table of
  Contents and section stingers, medically verified APA 7th Edition citations,
  custom 30fps motion-blur transitions, studio audio/SFX mixing, strict target
  duration pacing, and mandatory multimodal watch-through QA. Use when creating,
  editing, upgrading, or polishing multi-scene educational or medical presentation
  videos from raw student/speaker clips and scripts.
---

# Apple Medical Cinema — Vertical Video Production System

## Overview

Produces publication-grade **1080×1920 @ 30fps** vertical medical and academic presentation videos that fuse live presenter footage with bespoke interactive HTML/SVG/CSS medical animations—strictly avoiding generic "AI video slop" (no heavy neon dark boxes, no static backgrounds, no FFmpeg stock wipes, no unverified citations, no clipped voices).

Core philosophy:
1. **Aid, never distract:** Every visual element must directly illuminate what the presenter is saying right at that second, with frame-by-frame synced visual updates.
2. **Apple Crisp Light aesthetic (`#F5F5F7`):** Pure clinical daylight canvas (`#F5F5F7`), elevated white glass cards (`#FFFFFF`), deep graphite typography (`#1D1D1F`), and disciplined semantic accents (`#0071E3` clinical blue, `#0F9D8A` therapeutic teal, `#FF9F0A` amber caution, `#FF3B30` cardiovascular red).
3. **Human-first framing:** Presenters NEVER shrink below **50–55% screen area**. Portrait clips hold a massive bottom frame (`1040×1040`, 52.2% area) centered on the speaker; landscape clips anchor cleanly at the **top** (`1048×780` or `1048×602`) with subtitles glued directly underneath (`12px` gap).
4. **Director self-review before delivery:** You MUST slice, watch, and listen to every second of the finished master via `read_file` before presenting it to the user.

## Dependencies

Reference these installed skills instead of reimplementing their domains:
- **`frontend-design`**: Distinctive editorial typography, visual hierarchy, and anti-slop motion/layout craft when designing bespoke HTML/SVG stages.
- **`hyperframes`**: Reference patterns for deterministic HTML-to-video animation contracts (`window.seek(t)`).
- **`pubmed-database`**: Verify clinical guidelines, DOIs, or journal metadata when validating APA 7th Edition citations.
- **`pdf`**: Extract scripts, presenter assignments, rubrics, and reference lists from project `.pdf` briefs.
- **`powershell-windows`**: Safe quoting, `TEMP`/`TMP` redirection, and process management on Windows hosts.

System prerequisites: Python 3.10+ (`numpy`, `Pillow`, `websockets`), `ffmpeg`/`ffprobe` on `PATH`, and Google Chrome or Microsoft Edge for headless CDP rendering.

## Quick Start

```powershell
# 1. Inspect raw clip durations, aspect ratios, loudness, and speech bounds
python scripts/video_transitions.py probe --inputs "scene_01.mp4" "scene_02.mp4" --output audit.json

# 2. Generate Arabic/English BiDi subtitle + presenter + APA 7 overlay HTML bundle
python scripts/bidi_subtitles.py build-overlays --spec overlay_spec.json --output overlays_manifest.json

# 3. Render transparent UI PNG overlays via headless Chrome CDP (1 foreground tab)
python scripts/cdp_render.py render-overlays --manifest overlays_manifest.json --output-dir ui_assets --meta ui_meta.json

# 4. Render a deterministic HTML/SVG motion stage (`window.seek(t)`) to MP4
python scripts/cdp_render.py render-mp4 --html intro_toc.html --duration 7.5 --fps 30 --audio intro_music.wav --output intro_toc.mp4

# 5. Assemble scenes with 30fps custom motion-blur whip/zoom/chapter transitions + exact target-duration pacing
python scripts/video_transitions.py assemble --manifest master_plan.json --output final_master.mp4
```

## End-to-End Production Workflow

### Phase 1: Audit Footage, Script & Rubric (Before Writing Any Code)
1. **Extract ground truth:** Read the script PDF/DOCX, citation document, grading rubric/email requirements, and full presenter roster. Never invent facts, speaker names, or citations.
2. **Audit every raw clip** (`ffprobe` + loudness stats + Whisper/transcript timestamps):
   - Orientation (portrait vs. landscape / mixed-view letterboxed footage — detect exact active pixel crop rectangle, e.g. `1080×608` band).
   - Audio health: check LUFS, noise floor, clipping, abrupt cuts, or trailing silence (`silencedetect`). Restore damaged clips (denoise, EQ, gentle compression, silence trim) to clean **-16 LUFS** mono/stereo 48 kHz **before** video compositing.
   - Measure speaker face bounding box (`focus_x`, `focus_y`) on a frame grid so portrait crops keep every speaker dead-center.
3. **Simple Decision Interview (Grill Yourself First, Ask Simply):**
   - Resolve technical details yourself (easing curves, CSS grid alignment, codec flags).
   - Present the user with 3–5 **simple, visual, non-jargon multiple-choice decisions** (`ask_question` with recommended defaults) covering: visual mood/theme, scene ordering vs. grading rubric alignment, presenter name format (e.g., first two names only), duration cap strategy, and citation prominence.

### Phase 2: Structure, Rubric Alignment & Time Budget
1. **Exact Grading Rubric Alignment:** If the grading rubric defines points `1 → N`, align playback order and Table of Contents directly to `1 → N`:
   - If **1 scene** covers a rubric point → name the scene directly after the point (NO subpoint letter).
   - If **multiple scenes** share one rubric point → label them as subpoints (`03a`, `03b`, `03c`...) under that parent point.
   - Progress dots in the top-right header pill MUST advance strictly left-to-right `1 → total_scenes` in playback order.
2. **Intro + Table of Contents & Outro:**
   - **Intro + TOC (`5.0–7.5s`)**: Dynamic Apple glass opener → hero title → seamless morph into an animated `1 → N` Table of Contents card showing subpoints only under multi-scene points.
   - **Outro (`5.0s`)**: Top half = key clinical takeaway / animated outcome delta + core message; Bottom half = **Half-Screen APA 7th Edition References Spotlight** cycling all verified sources cleanly (`3 full citations per page`, ~1.1–1.2s per page).
   - **Music loudness**: Keep intro/outro background music silky and restrained (**`-21` to `-23 LUFS`**, ~6 dB quieter than spoken voice at `-16 LUFS`). Never leave intro/outro silent, and never let music blast louder than the presenters.
3. **Hard Duration Cap (e.g., `≤ 4:55`, strictly `< 5:00`):**
   - Keep Intro and Outro at `1.00×`.
   - If total timeline exceeds the target by 2–6%, apply a uniform, imperceptible pitch-preserved tempo factor (`SCENE_SPEED = 1.02–1.05` via FFmpeg `setpts=PTS/S` + `atempo=S`) across body scenes during final assembly. This preserves 100% of internal subtitle/animation/SFX sync while hitting the exact target runtime.

### Phase 3: Bespoke Motion Graphics & Layout System
See [references/design_system_and_specs.md](references/design_system_and_specs.md) for all exact coordinates, colors, and typography rules. Key non-negotiable rules:
1. **Deterministic HTML/SVG/CSS Stages (`window.seek(t)`):**
   - Every HTML stage exposes `window.seek(t)` and sets `window.__READY = true` ONLY after `document.fonts.ready` resolves.
   - Never rely on wall-clock `requestAnimationFrame` or CSS `animation` timelines; compute every transform, counter, SVG `stroke-dashoffset`, and opacity deterministically from `t`.
   - **Continuous living motion:** Every spoken beat triggers a smooth visual transition (highlight shift, live waveform, progressive counter, anatomical pulse, pill reveal). Zero static dead screens!
2. **Layout Modes (Zero Cramped Speakers, Zero Subtitle Gaps):**
   - **Landscape-Top (`sub_mode="attach_below"`):** Rounded video frame (`r=28px`, 4px white ring + soft ambient shadow) pinned cleanly at **TOP** (`x=16, y=108, w=1048, h=780` or `h=602`). Subtitles sit **glued `12px` directly below** the video frame (`sy = vy + vh - 8` accounting for shadow pad). Interactive diagrams occupy the lower canvas (`y=980..1764`).
   - **Portrait 52% Bottom (`use_stage=True`):** Full-screen speaker smoothly glides with critically-damped cubic ease into a massive **`1040×1040` (`52.2%` screen area)** bottom frame (`x=20, y=856, r=34px`) with measured `(focus_x, focus_y, zoom)` centering the speaker's face. Interactive diagrams fill the top half (`y=118..838`). Subtitles stay anchored inside the bottom of the speaker frame (`bottom: 162px`).
   - **Full-Screen Live Clinic (`use_stage=False`):** Full `1080×1920` with gentle living Ken Burns push-in (`1.00 → 1.045`), floating Apple glass callouts placed strictly above head height (`y=118..420`) or anchored to anatomical landmarks, and CSS-Grid locked multi-step cards (never manually positioned floating boxes that drift out of alignment!).
3. **Typography Floor (Phone Readability):**
   - **NEVER** render readable clinical labels, pill badges, descriptions, or citations below **`20px`** on a `1080×1920` canvas (`14–16px` ONLY for tiny monospace section codes like `03a` or `APA 7`).
   - Subtitles: **`36px` Bold/ExtraBold** (`Cairo` for Arabic, `Inter` for English), `text-wrap: balance`, wrapped in `<bdi dir="ltr">` for every English medical term/number, and non-breaking `&#x00A0;` binding Arabic prefixes (`الـ`, `بالـ`, `والـ`) to English words so prefixes never orphan across lines!
4. **Dynamic Presenter Name-Tag Morph:**
   - First `~4.0s` of each scene (or speaker cut): bold frosted obsidian card (`pres_big_<key>`) displaying `PRESENTER`, presenter name (first two names only unless requested otherwise), and concise role subtitle.
   - Morphs smoothly at `t = 4.05s` into a subtle persistent pill badge (`pres_mini_<key>`) tucked cleanly inside an open corner of the video frame (bottom-left on Landscape-Top, top-left on Portrait 52%, lower-left above subtitles on Full-Screen) with a `18–22px` symmetrical inset.
5. **Medically Verified APA 7th Edition Citations:**
   - Only cite scenes making actual guideline, physiological, epidemiological, or pharmacological claims (**0 citations on pure clinical history/roleplay scenes!**).
   - Render prominent cool-blue tinted glass APA 7 cards (`21px` body, `8px` blue left accent, pill index `APA 7 · 1/3`) at `bottom: 28px`, flipping cleanly (`1.05–1.18s` per citation) near the end of each scene without touching subtitles or diagrams (`y ≥ 1751px`).

### Phase 4: Visual Pre-Flight Before Full Render (Mandatory!)
Before launching a multi-minute render, run a 3-second preflight script that composites 8–12 representative frames (bold presenter, mini presenter, portrait 52% crop center, glued landscape subtitle, full-screen floating HUD, tallest 3-line APA 7 citation, and section stingers) into 3×2 contact sheets and inspect them via `read_file`. Fix any `4–10px` overlap or crop drift **before** committing to full scene renders.

### Phase 5: Parallel Scene Render, Custom 30fps Transitions & Audio Mixing
1. **Reliable Headless Chrome CDP:** Always use **`n_tabs=1`**, `Page.bringToFront`, pending-frame resume filtering, and the invisible `1×1px` `#__nudge` opacity-toggle div on every `window.seek(t)` call so Chrome's compositor never hangs on static tail frames. Run 2 independent Python worker processes in parallel (`01..05` and `06..11`) via `subprocess.Popen` (checking both `.wait()` return codes!).
2. **Micro-SFX Discipline:** Layer crisp CC0 studio micro-SFX (`whoosh`, `pop`, `tick`, `heartbeat`) **`18–22 dB` below** the `-16 LUFS` voice track (`-18 dB` to `-22 dB` gain) strictly on visual beats (PiP glide, card reveal, cardiac landmark).
3. **Bespoke 30fps Transitions (Zero Stock FFmpeg Wipes):**
   - **Section Stingers (`chap_01..N`):** Sleek `#F5F5F7` full-frame Apple section cards (`SECTION 03 OF 07`) with `5f` whip-in → `7–9f` living micro-zoom hold (`1.00 → 1.03`) → `5f` whip-out + whoosh/pop (or heartbeat `lub-dub` into clinical treatment!).
   - **Intra-Section Cuts:** Alternate between 5-tap velocity-weighted directional motion-blur **Apple Whip-Glide** (horizontal or vertical) and **Apple Spring Zoom-Through** (`10f` quintic ease).
   - **Speech-Safe Edge Padding:** Add `0.06–0.14s` freeze-frame + silence pads at speech-active scene boundaries with `0.10s` cosine audio fades so zero syllables are ever clipped or overlap across transitions.

### Phase 6: Mandatory Director Watch-Through & Ear-Check
Never ship a video based only on exit code 0 or static screenshots!
1. Run `ffprobe` to verify exact `1080×1920 @ 30fps`, `duration ≤ target_cap`, `0.000s` A/V stream drift, and `loudnorm` measurement (`I ≈ -16 LUFS`, `TP ≤ -1.5 dBTP`).
2. Slice the final master into overlapping 35–40s review clips (`432×768 @ 15fps`, `aac 96k`) and **watch & listen to EVERY SINGLE SECOND via `read_file`**.
3. Verify checklist:
   - [ ] Intro+TOC timing, legibility, and music volume (`~6 dB` under voice)
   - [ ] Exact rubric order & progress dots advancing `1 → N` cleanly
   - [ ] Every speaker dead-center in portrait crops; zero awkward subtitle gaps
   - [ ] Every presenter name spelling & bold→mini morph placement (zero face/subtitle collision)
   - [ ] Natural speech cadence (no clipped syllables at any cut, no robotic tempo artifacts)
   - [ ] Every clinical animation synced to spoken words; all text crisp & readable on phone
   - [ ] Every APA 7 citation accurate to that scene + full readable Outro references spotlight

## Utility Scripts

All reusable scripts live in `scripts/` and write structured results to `--output` files:
- **`scripts/cdp_render.py`**:
  - `render-frames --html <file> --duration <sec> --fps <n> --output-dir <dir> --output <report.json>`
  - `render-mp4 --html <file> --duration <sec> --fps <n> [--audio <wav>] --output <video.mp4>`
  - `render-overlays --manifest <json> --output-dir <dir> --output <meta.json>`
- **`scripts/bidi_subtitles.py`**:
  - `format-bidi --input <subs.json> --output <formatted.json>` — isolates English medical terms & numbers in `<bdi dir='ltr'>` and binds Arabic prefixes (`الـ`, `بالـ`, `والـ`).
  - `build-overlays --spec <project_spec.json> --output <overlays_manifest.json>` — generates complete Apple Light HTML specs for headers, subtitles, bold/mini presenter badges, tinted APA 7 cards, and section stingers.
- **`scripts/video_transitions.py`**:
  - `probe --inputs <mp4...> --output <audit.json>` — inspects dimensions, fps, duration, A/V drift, and integrated loudness (LUFS).
  - `assemble --manifest <master_plan.json> --output <final.mp4>` — single-pass low-RAM 30fps streaming compositor with 5-tap motion-blur whip-glide, spring zoom-through, section stingers, pitch-preserved `atempo`/`setpts` duration pacing, and sample-locked 48 kHz audio mix.
  - `slice-review --input <final.mp4> --output-dir <dir> --segment-sec 38 --overlap-sec 3 --output <slices.json>` — generates lightweight 432p review MP4s for mandatory full multimodal QA via `read_file`.

## Common Mistakes

1. **Multi-tab headless Chrome stalling on static frames:** Never use `n_tabs > 1` on one Chrome instance for `Page.captureScreenshot` — background tabs throttle GPU surface reads and hang on unchanged frames. Always use `n_tabs=1`, `Page.bringToFront`, and the `1×1px` `#__nudge` opacity toggler (`scripts/cdp_render.py` handles this automatically).
2. **PowerShell `$p.ExitCode` returning empty with `Start-Process -NoNewWindow`:** Launch parallel workers using Python `subprocess.Popen` + `.wait()`, never PowerShell `Start-Process -NoNewWindow -PassThru`. Also avoid quoting nested double-quotes inside `python -c "..."` in PowerShell — pipe via `@' ... '@ | python -` or run a `.py` file.
3. **Unintended `C:` drive exhaustion from frame caches:** Always redirect `TEMP`/`TMP` and intermediate frame caches to a spacious drive (e.g., `D:\`), delete per-scene JPEG caches immediately after each scene encodes, and check free disk space before copying the final master.
4. **Hard-coded box overlays drifting off-center over multi-column numbers:** Never draw floating highlight rectangles over text using magic pixel offsets — use CSS Grid columns with active state styling directly inside HTML so alignment is locked to `0.0px`.
5. **Forgetting transparent PNG drop-shadow padding:** `Image.getbbox()` crops around soft CSS `box-shadow` halos (~15–40px beyond the visible card border). Always run a 3-second visual preflight contact sheet to dial in corner insets (`+4 to +6px`) before full rendering.
