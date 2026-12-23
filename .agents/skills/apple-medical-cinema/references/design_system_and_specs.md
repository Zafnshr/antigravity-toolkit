# Apple Medical Cinema — Design System, Pixel Geometry & Audio Specs

## 1. Color Palette (Apple Crisp Light Medical Theme)

| Role | Hex / RGBA | Usage |
|---|---|---|
| Primary Canvas | `#F5F5F7` (`rgb(245,245,247)`) | Full-canvas clinical light backdrop & chapter stingers |
| Elevated Card | `#FFFFFF` (`rgba(255,255,255,0.95)`) | Bento diagram cards, subtitles, header pill |
| Primary Ink | `#1D1D1F` | Headings, subtitles, primary numbers |
| Secondary Ink | `#515154` | Subtitles, annotations, axis labels |
| Clinical Blue | `#0071E3` | Normal physiology, English inline terms, APA 7 accent |
| Therapeutic Teal | `#0F9D8A` | Healthy status, checkmark pills, treatment targets, completed dots |
| Amber Caution | `#FF9F0A` / `#D97706` | Pathogenesis transition, warning chips, intermediate targets |
| Cardiovascular Red | `#FF3B30` | Hypertension threshold, organ damage, contraindications |
| Frosted Obsidian | `rgba(24,24,28,0.90)` / `0.78` | High-contrast presenter name cards over live camera footage |
| Tinted APA 7 Glass | `rgba(240,246,255,0.98)` + `border: 2px solid rgba(0,113,227,0.34)` | Prominent bottom reference card (`border-left: 8px solid #0071E3`) |

## 2. Typography Scale (`1080×1920` Vertical Canvas)

Google Fonts stack: `Inter` (500–900), `Cairo` (700–900 for Arabic), `IBM Plex Mono` (600–700 for indices/codes).

| Element | Size | Weight | Notes |
|---|---|---|---|
| Section Stinger Title | `84–90px` | `900` | Tracking `-3.0px`, line-height `1.04` |
| Hero Diagram Headline / Stat | `44–64px` | `900` | High visual punch |
| Broadcast Subtitles | `36px` | `800` | `Cairo` + `Inter`, `line-height: 1.38`, `text-wrap: balance` |
| Section Stinger Subtitle | `32px` | `600` | Max-width `880px` |
| Presenter Name (Bold 4s Card) | `27px` | `900` | White on frosted obsidian |
| Diagram Card Headers | `26–30px` | `800` | Never cramped |
| Clinical Pills / Descriptions / Badges | **`21–24px`** | `700–800` | **Hard minimum `20px` for phone readability!** |
| APA 7 Citation Body | `21px` | `500` | In-text author/year bold in `#0051A8` |
| Presenter Pill (Persistent Mini) | `20px` | `800` | Compact capsule |
| Header Pill Title | `20px` | `800` | Top-left floating pill |
| Monospace Eyebrows / Index Badges | `14–16px` | `700–800` | Uppercase tracked labels (`03a`, `APA 7 · 1/3`, `PRESENTER`) |

## 3. Exact `1080×1920` Layout Geometry & Safe Zones

### Header & Bottom Zones (Shared Across All Modes)
- **Top Header Bar:** `top: 40px; left: 40px; right: 40px` (cropped height `~115px`, visible bottom `~y=102px`).
- **Tinted APA 7 Citation Card:** `bottom: 28px; width: 1024px` (cropped `y=1751..1920`; visible border top `~y=1770px`).

### Mode A — Landscape-Top (`sub_mode="attach_below"`)
Used for all 16:9 / landscape clips (crop exact `1080×608` band if source is letterboxed inside vertical container):
- **Video Frame:** `x=16, y=108, w=1048, h=780` (or `h=602` for 2-person wide clinical roleplay), `radius=28px`, `4px` white ring + soft ambient shadow.
- **Glued Subtitles:** Positioned directly below video frame at `sy = vy + vh - 8` (~12px visible gap below card border, occupying `y≈888..970`).
- **Interactive Stage Zone:** `y=980..1764` (`784px` tall — cleanly above `y=1770` APA 7 card!).
- **Presenter Tag:** Bold (`0.25–4.30s`) at bottom-left inside video frame (`px = vx + 2, py = vy + vh - h + 18`); morphs in-place into Mini pill (`px = vx + 4, py = vy + vh - h + 12`).

### Mode B — Portrait 52% Bottom (`use_stage=True`, `sub_mode="bottom"`)
Used for vertical talking-head presenters alongside interactive diagrams:
- **Interactive Stage Zone:** Top half `y=118..838` (`720px` tall).
- **Video Frame:** Massive **`1040×1040` (`52.2%` of total canvas area)** at `x=20, y=856, radius=34px`.
- **Centering Rule:** Measure speaker nose/eye coordinates on source frame and set `(focus_x, focus_y, zoom)` (typically `zoom=1.04..1.26`) so face sits dead-center horizontally (`x=540`) and upper-middle vertically (`y≈1180–1250`).
- **Subtitles:** Anchored inside the bottom of the speaker frame (`bottom: 162px`, `y≈1600..1758`) — zero separation from the speaker!
- **Presenter Tag:** Bold (`0.25–4.30s`) at lower-left right above subtitles (`px = 20, py = 1592 - h`); morphs cleanly to Top-Left open corner inside the portrait frame (`px = vx + 6, py = vy + 6`), >130px clear of speaker's head.

### Mode C — Full-Screen Live Scene (`use_stage=False`)
Used for roleplay, demonstrations, safety callouts, and hooks:
- **Video Frame:** Full `1080×1920` with gentle living push-in (`1.00 → 1.045`).
- **Floating Callouts:** Strictly above speaker head line (`y=118..420`) or anatomically anchored HUD overlays.
- **Subtitles:** `bottom: 162px`.
- **Presenter Tag:** Bold at `(20, 1592 - h)` → Mini at `(20, 1602 - h)`.

## 4. Audio & Micro-SFX Gain Architecture (48 kHz Stereo)

| Audio Layer | Target Level | Rules |
|---|---|---|
| Presenter Speech | **`-16.0 LUFS`** (`TP ≤ -1.5 dBTP`) | Restore noisy/quiet clips first (`highpass=f=80`, `afftdn`, gentle `acompressor`, `loudnorm`). Always 100% dominant. |
| Intro / Outro Music | **`-21.5` to `-22.5 LUFS`** | ~6 dB quieter than speech. Smooth `0.25s` fade-in and `0.55s` fade-out. |
| Transition Whooshes / Whips | `-15.5` to `-16.5 dB` gain (`max 0.50s`) | Triggered at exact visual transition start frame; rotate 3–4 CC0 clips so cuts never feel repetitive. |
| Clinical Heartbeat (`lub-dub`) | `-10.5 dB` (chapter) / `-18.0 dB` (in-scene) | Reserve for pivotal cardiac / treatment transitions (`max 0.90–0.95s`). |
| In-Scene Micro-SFX (`pop`, `tick`, `whoosh`) | **`-19.5` to `-22.0 dB` gain** (`max 0.20–0.45s`) | Subtle tactile feedback on PiP glides and card reveals; never competes with voice. |
| Boundary Audio Fades | `0.10s` half-cosine ramp | Applied on clip edges across overlaps to guarantee zero digital clicks. |

## 5. Motion Physics & Timing Constants

- **PiP Glide Easing:** Critically-damped cubic `ease_io_cubic` over `0.50–0.55s`.
- **Whip-Glide / Zoom-Through:** Quintic ease `ease_io_quint` over `10` frames (`0.33s` @ 30fps) with 5-tap velocity-weighted directional blur (`vel = sin(pi * p)^1.4`, max `48px` horiz / `64px` vert) and subtle `5.5%` mid-whip scale dip.
- **Section Stinger Cadence:** `5f` whip-in → `7–9f` living micro-zoom hold (`1.00 → 1.03`) → `5f` whip-out (`0.57–0.70s` total per section card).
- **Subtitle Fade:** `0.14s` fade-in + `10px` upward glide; `0.07s` fade-out.
- **APA 7 Citation Flip:** `1.05s` per card (`≥ 3` refs) or `1.18s` (`1–2` refs), ending flush with scene end.
- **Target Duration Pacing:** Keep Intro/Outro at `1.00×`. Set uniform `SCENE_SPEED` (`1.02–1.05`) on body scenes (`setpts=PTS/S` + `atempo=S`) to land 1–2s safely below the hard duration cap.
