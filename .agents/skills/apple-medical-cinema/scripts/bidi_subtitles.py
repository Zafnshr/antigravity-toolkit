#!/usr/bin/env python3
"""
Arabic/English BiDi Subtitle Formatter & Apple Crisp Light UI Overlay Manifest Builder.

Subcommands:
  format-bidi     Convert plain mixed Arabic/English subtitle strings into BiDi-safe HTML spans.
  build-overlays  Generate a complete JSON manifest of headers, subtitles, bold/mini presenter badges,
                  prominent tinted APA 7th Edition citation cards, and full-frame section stingers
                  ready for `cdp_render.py render-overlays`.
"""
import argparse
import html
import json
import re
import sys
from pathlib import Path

BASE_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Cairo:wght@700;800;900&family=Inter:wght@500;600;700;800;900&family=IBM+Plex+Mono:wght@600;700&display=swap');
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body {
  width: 1080px; height: 1920px; overflow: hidden;
  background: transparent;
  font-family: -apple-system, BlinkMacSystemFont, 'Inter', 'Segoe UI', sans-serif;
  color: #1D1D1F; -webkit-font-smoothing: antialiased;
}
.hdr-bar { position: absolute; top: 40px; left: 40px; right: 40px; display: flex; justify-content: space-between; align-items: center; }
.hdr-pill {
  display: inline-flex; align-items: center; gap: 12px;
  background: rgba(255,255,255,0.90); border: 1.5px solid rgba(255,255,255,0.96);
  border-radius: 999px; padding: 10px 22px 10px 14px;
  box-shadow: 0 10px 28px rgba(29,29,31,0.14);
}
.hdr-dot {
  min-width: 34px; height: 32px; border-radius: 999px; padding: 0 9px;
  display: flex; align-items: center; justify-content: center;
  font-family: 'IBM Plex Mono', monospace; font-size: 14px; font-weight: 800; color: #FFFFFF;
}
.hdr-name { font-size: 20px; font-weight: 800; letter-spacing: -0.3px; color: #1D1D1F; }
.prog-pill {
  display: flex; align-items: center; gap: 5px;
  background: rgba(255,255,255,0.88); border: 1.5px solid rgba(255,255,255,0.95);
  border-radius: 999px; padding: 12px 18px; box-shadow: 0 10px 28px rgba(29,29,31,0.12);
}
.tick { width: 10px; height: 6px; border-radius: 999px; background: #D1D1D6; }
.tick.done { background: #0F9D8A; }
.tick.active { width: 28px; background: #1D1D1F; }
.sub-wrap { position: absolute; left: 32px; right: 32px; bottom: 162px; display: flex; justify-content: center; }
.sub-strip {
  background: rgba(255,255,255,0.95); border: 1.5px solid rgba(29,29,31,0.08);
  border-radius: 22px; padding: 14px 28px; max-width: 1010px;
  text-align: center; text-wrap: balance; direction: rtl;
  font-family: 'Cairo', 'Segoe UI', Tahoma, sans-serif;
  font-size: 36px; font-weight: 800; line-height: 1.38; color: #1D1D1F;
  box-shadow: 0 14px 36px rgba(29,29,31,0.18), 0 2px 8px rgba(29,29,31,0.06);
}
.sub-strip.ltr { direction: ltr; font-family: -apple-system, 'Inter', 'Segoe UI', sans-serif; }
.sub-strip .en { direction: ltr; unicode-bidi: isolate; font-family: -apple-system, 'Inter', 'Segoe UI', sans-serif; font-weight: 700; color: #0071E3; padding: 0 3px; }
.sub-strip .nowrap, .sub-strip .ar-en-pair { white-space: nowrap; }
.cit-wrap { position: absolute; left: 26px; right: 26px; bottom: 28px; display: flex; justify-content: center; }
.cit-bar {
  display: flex; align-items: center; gap: 18px;
  background: rgba(240,246,255,0.98); border: 2px solid rgba(0,113,227,0.34);
  border-left: 8px solid #0071E3; border-radius: 20px; padding: 13px 22px;
  box-shadow: 0 16px 38px rgba(0,113,227,0.18), 0 4px 12px rgba(29,29,31,0.12);
  width: 1024px;
}
.cit-meta { display: flex; flex-direction: column; align-items: flex-start; gap: 4px; padding-right: 16px; border-right: 2px solid rgba(0,113,227,0.22); flex-shrink: 0; }
.cit-idx { font-family: 'IBM Plex Mono', monospace; font-size: 15px; font-weight: 800; color: #FFFFFF; background: #0071E3; padding: 3px 10px; border-radius: 999px; }
.cit-lbl { font-size: 20px; font-weight: 900; color: #1D1D1F; letter-spacing: -0.3px; }
.cit-body { font-size: 21px; font-weight: 500; color: #2C2C2E; line-height: 1.32; }
.cit-intext { font-weight: 800; color: #0051A8; margin-right: 6px; }
"""


def wrap_html(body: str) -> str:
    return f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{BASE_CSS}</style></head><body>{body}</body></html>"


def highlight_english_in_arabic(text: str) -> str:
    """Isolate Latin medical terms & numbers in LTR <bdi> tags and bind Arabic prefixes with non-breaking spaces."""
    clean = re.sub(r"[\.،؛\s]+$", "", text.strip())
    pattern = re.compile(
        r"([A-Za-z][A-Za-z0-9\-\s/⁺²₁×=\(\)]*[A-Za-z0-9⁺²₁\)]|\([A-Za-z0-9]+\)|[A-Za-z]|\d+/\d+|\d+%|\b\d{2,3}\b)"
    )

    def repl(m):
        val = m.group(0)
        lead = len(val) - len(val.lstrip(" "))
        trail = len(val) - len(val.rstrip(" "))
        core = val.strip(" ")
        if not core:
            return val
        cls = "en nowrap" if len(core) <= 28 else "en"
        core_html = html.escape(core).replace(" (HF", "&#x00A0;(HF")
        return (" " * lead) + f"<bdi dir='ltr' class='{cls}'>{core_html}</bdi>" + (" " * trail)

    out = pattern.sub(repl, clean)
    out = re.sub(
        r"(والـ|بالـ|فالـ|للـ|الـ|لـ)\s+(<bdi dir='ltr' class='en nowrap'>[^<]+</bdi>)",
        r"<span class='ar-en-pair'>\1&#x00A0;\2</span>",
        out,
    )
    out = re.sub(r"(</bdi>|</span>)([،؛:])", r"\1&#x200F;\2", out)
    return out


def build_header_html(code: str, title: str, active_idx: int, total_scenes: int, accent: str) -> str:
    ticks = "".join(
        f"<span class='tick {'active' if i == active_idx else ('done' if i < active_idx else '')}'></span>"
        for i in range(1, total_scenes + 1)
    )
    return wrap_html(f"""
    <div class="hdr-bar">
      <div class="hdr-pill">
        <span class="hdr-dot" style="background:{accent};">{html.escape(code)}</span>
        <span class="hdr-name">{html.escape(title)}</span>
      </div>
      <div class="prog-pill">{ticks}</div>
    </div>""")


def build_presenter_pair(name: str, role: str, accent: str) -> tuple[str, str]:
    big = wrap_html(f"""
    <div style="position:absolute; top:40px; left:40px;">
      <div style="display:inline-flex; align-items:center; gap:14px;
        background:rgba(24,24,28,0.90); border:1.5px solid rgba(255,255,255,0.22);
        border-left:6px solid {accent}; border-radius:22px; padding:13px 24px 13px 18px;
        box-shadow:0 16px 40px rgba(0,0,0,0.34);">
        <div style="width:14px; height:14px; border-radius:50%; background:{accent}; flex-shrink:0;
          box-shadow:0 0 12px {accent};"></div>
        <div>
          <div style="font-family:'IBM Plex Mono',monospace; font-size:14px; font-weight:700;
            letter-spacing:1.4px; color:#A1A1A6; text-transform:uppercase;">Presenter</div>
          <div style="font-size:27px; font-weight:900; color:#FFFFFF; letter-spacing:-0.4px; line-height:1.15; white-space:nowrap;">{html.escape(name)}</div>
          <div style="font-size:17px; font-weight:600; color:#D1D1D6; margin-top:2px; white-space:nowrap;">{html.escape(role)}</div>
        </div>
      </div>
    </div>""")
    mini = wrap_html(f"""
    <div style="position:absolute; top:40px; left:40px;">
      <div style="display:inline-flex; align-items:center; gap:9px;
        background:rgba(24,24,28,0.78); border:1.5px solid rgba(255,255,255,0.22);
        border-radius:999px; padding:8px 18px 8px 13px;
        box-shadow:0 8px 22px rgba(0,0,0,0.26);">
        <span style="width:10px; height:10px; border-radius:50%; background:{accent}; flex-shrink:0;"></span>
        <span style="font-size:20px; font-weight:800; color:#FFFFFF; letter-spacing:-0.2px; white-space:nowrap;">{html.escape(name)}</span>
      </div>
    </div>""")
    return big, mini


def build_citation_html(intext: str, full_apa_html: str, idx: int, total: int) -> str:
    badge = f"APA 7 · {idx+1}/{total}" if total > 1 else "APA 7"
    return wrap_html(f"""
    <div class="cit-wrap">
      <div class="cit-bar">
        <div class="cit-meta">
          <span class="cit-idx">{badge}</span>
          <span class="cit-lbl">Source</span>
        </div>
        <div class="cit-body"><span class="cit-intext">{html.escape(intext)}</span> {full_apa_html}</div>
      </div>
    </div>""")


def build_chapter_stinger_html(num: str, total_sections: str, title: str, subtitle: str, accent: str) -> str:
    return wrap_html(f"""
    <div style="position:absolute; inset:0; background:
      radial-gradient(800px 800px at 80% 20%, {accent}1A, transparent 62%),
      radial-gradient(750px 750px at 20% 80%, #0071E314, transparent 62%),
      #F5F5F7;
      display:flex; flex-direction:column; align-items:center; justify-content:center; padding:80px; text-align:center;">
      <div style="padding:12px 26px; border-radius:999px; background:#FFFFFF; border:1.5px solid {accent}33;
        font-family:'IBM Plex Mono',monospace; font-size:22px; font-weight:700; color:{accent}; letter-spacing:2px;
        box-shadow:0 10px 28px rgba(29,29,31,0.08); margin-bottom:32px;">SECTION {html.escape(num)} OF {html.escape(total_sections)}</div>
      <div style="font-size:90px; font-weight:900; letter-spacing:-3.0px; line-height:1.04; color:#1D1D1F;">{html.escape(title)}</div>
      <div style="width:180px; height:7px; border-radius:999px; background:{accent}; margin:32px auto;"></div>
      <div style="font-size:32px; font-weight:600; color:#515154; max-width:880px; line-height:1.35;">{html.escape(subtitle)}</div>
    </div>""")


def main():
    ap = argparse.ArgumentParser(description="BiDi subtitle & Apple Light UI overlay manifest generator")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p1 = sub.add_parser("format-bidi", help="Format a JSON list of Arabic/English strings into BiDi-safe HTML")
    p1.add_argument("--input", required=True, type=Path)
    p1.add_argument("--output", required=True, type=Path)

    p2 = sub.add_parser("build-overlays", help="Build full CDP overlay manifest from project spec JSON")
    p2.add_argument("--spec", required=True, type=Path)
    p2.add_argument("--output", required=True, type=Path)

    args = ap.parse_args()
    try:
        if args.cmd == "format-bidi":
            items = json.loads(args.input.read_text(encoding="utf-8"))
            out = [highlight_english_in_arabic(s) for s in items]
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
            print(f"Success! Formatted {len(out)} BiDi lines to: {args.output}")
        elif args.cmd == "build-overlays":
            spec = json.loads(args.spec.read_text(encoding="utf-8"))
            manifest = []
            scenes = spec.get("scenes", [])
            n_scenes = len(scenes)
            sources = spec.get("apa7_sources", {})
            for sc in scenes:
                sid = sc["id"]
                accent = sc.get("accent", "#0071E3")
                manifest.append({
                    "id": f"hdr_{sid}",
                    "html": build_header_html(sc["code"], sc["title"], sc["order_idx"], n_scenes, accent),
                    "opaque": False,
                })
                for idx, txt in enumerate(sc.get("subtitles", [])):
                    ltr = bool(sc.get("ltr", False))
                    body_txt = html.escape(txt) if ltr else highlight_english_in_arabic(txt)
                    cls = "sub-strip ltr" if ltr else "sub-strip"
                    manifest.append({
                        "id": f"sub_{sid}_{idx:02d}",
                        "html": wrap_html(f"<div class='sub-wrap'><div class='{cls}'>{body_txt}</div></div>"),
                        "opaque": False,
                    })
                ckeys = sc.get("citations", [])
                for c_idx, ckey in enumerate(ckeys):
                    intext, full_apa = sources[ckey]["intext"], sources[ckey]["full_html"]
                    manifest.append({
                        "id": f"cit_{sid}_{c_idx}",
                        "html": build_citation_html(intext, full_apa, c_idx, len(ckeys)),
                        "opaque": False,
                    })
            for pkey, pinfo in spec.get("presenters", {}).items():
                big, mini = build_presenter_pair(pinfo["name"], pinfo["role"], pinfo.get("accent", "#0071E3"))
                manifest.append({"id": f"pres_big_{pkey}", "html": big, "opaque": False})
                manifest.append({"id": f"pres_mini_{pkey}", "html": mini, "opaque": False})
            chapters = spec.get("chapters", [])
            tot_sec = f"{len(chapters):02d}"
            for ch in chapters:
                manifest.append({
                    "id": ch["id"],
                    "html": build_chapter_stinger_html(ch["num"], tot_sec, ch["title"], ch["subtitle"], ch.get("accent", "#0071E3")),
                    "opaque": True,
                })
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
            print(f"Success! Built {len(manifest)} overlay jobs in: {args.output}")
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
