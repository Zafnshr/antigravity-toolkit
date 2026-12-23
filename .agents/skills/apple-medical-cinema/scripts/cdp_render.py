#!/usr/bin/env python3
"""
Deterministic Hardware-GPU Chrome CDP Renderer for Apple Medical Cinema.

Subcommands:
  render-frames    Render an HTML stage exposing `window.seek(t)` to sequential JPEG/PNG frames.
  render-mp4       Render an HTML stage directly to an H.264/AAC MP4 (with optional audio track).
  render-overlays  Render a JSON manifest of transparent or opaque UI HTML snippets to cropped PNGs + meta JSON.

Reliability guarantees:
  - Uses n_tabs=1 + Page.bringToFront to prevent headless Chrome background-tab throttling.
  - Injects a 1x1 invisible #__nudge opacity toggler so static tail frames never hang captureScreenshot.
  - Automatically skips already-rendered valid frames on resume/retry.
"""
import argparse
import asyncio
import base64
import json
import os
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

from PIL import Image
import websockets

CHROME_CANDIDATES = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/usr/bin/google-chrome",
    "/usr/bin/chromium",
    "/usr/bin/chromium-browser",
]


def find_chrome() -> str:
    env_bin = os.environ.get("CHROME_BIN")
    if env_bin and os.path.exists(env_bin):
        return env_bin
    for c in CHROME_CANDIDATES:
        if os.path.exists(c):
            return c
    found = shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chrome")
    if found:
        return found
    raise FileNotFoundError("Chrome/Edge/Chromium not found. Set CHROME_BIN to the browser executable.")


def free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


async def cdp_call(ws, mid_box: list[int], method: str, params: dict | None = None, timeout: float = 20.0) -> dict:
    mid_box[0] += 1
    mid = mid_box[0]
    await ws.send(json.dumps({"id": mid, "method": method, "params": params or {}}))

    async def _wait():
        while True:
            msg = json.loads(await ws.recv())
            if msg.get("id") == mid:
                if "error" in msg:
                    raise RuntimeError(f"CDP {method} error: {msg['error']}")
                return msg.get("result", {})

    return await asyncio.wait_for(_wait(), timeout=timeout)


def _launch_chrome(width: int, height: int) -> tuple[subprocess.Popen, int, Path]:
    port = free_port()
    prof_dir = Path(tempfile.mkdtemp(prefix="amc_cdp_"))
    proc = subprocess.Popen(
        [
            find_chrome(),
            "--headless=new",
            f"--remote-debugging-port={port}",
            f"--user-data-dir={prof_dir}",
            f"--window-size={width},{height}",
            "--force-device-scale-factor=1",
            "--hide-scrollbars",
            "--disable-background-timer-throttling",
            "--disable-renderer-backgrounding",
            "--no-first-run",
            "--no-default-browser-check",
            "--autoplay-policy=no-user-gesture-required",
            "about:blank",
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    return proc, port, prof_dir


async def _wait_cdp_ready(port: int, timeout: float = 20.0):
    t0 = time.monotonic()
    while time.monotonic() - t0 < timeout:
        try:
            urllib.request.urlopen(f"http://127.0.0.1:{port}/json/version", timeout=1).read()
            return
        except Exception:
            await asyncio.sleep(0.15)
    raise RuntimeError(f"Chrome CDP did not become ready on port {port} within {timeout}s")


def _cleanup_chrome(proc: subprocess.Popen, prof_dir: Path):
    proc.terminate()
    try:
        proc.wait(timeout=5)
    except Exception:
        proc.kill()
    shutil.rmtree(prof_dir, ignore_errors=True)


async def render_html_sequence(
    html_path: Path,
    out_frames_dir: Path,
    duration_s: float,
    fps: int = 30,
    width: int = 1080,
    height: int = 1920,
    transparent: bool = False,
    times_override: list[float] | None = None,
    jpeg_quality: int = 92,
) -> list[Path]:
    out_frames_dir.mkdir(parents=True, exist_ok=True)
    times = times_override if times_override is not None else [i / fps for i in range(int(round(duration_s * fps)))]
    ext = "png" if transparent else "jpg"
    pending = []
    for idx, t_val in enumerate(times):
        out_p = out_frames_dir / f"f_{idx:05d}.{ext}"
        if not (out_p.exists() and out_p.stat().st_size > 1000):
            pending.append((idx, t_val))

    if not pending:
        return [out_frames_dir / f"f_{i:05d}.{ext}" for i in range(len(times))]

    proc, port, prof_dir = _launch_chrome(width, height)
    try:
        await _wait_cdp_ready(port)
        url = html_path.resolve().as_uri()
        req = urllib.request.Request(f"http://127.0.0.1:{port}/json/new?{url}", method="PUT")
        ws_url = json.loads(urllib.request.urlopen(req, timeout=5).read().decode())["webSocketDebuggerUrl"]

        mid = [0]
        t_start = time.monotonic()
        done = len(times) - len(pending)
        async with websockets.connect(ws_url, max_size=50 * 1024 * 1024) as ws:
            await cdp_call(ws, mid, "Page.enable")
            await cdp_call(ws, mid, "Page.bringToFront")
            await cdp_call(ws, mid, "Emulation.setDeviceMetricsOverride", {
                "width": width, "height": height, "deviceScaleFactor": 1, "mobile": False
            })
            if transparent:
                await cdp_call(ws, mid, "Emulation.setDefaultBackgroundColorOverride", {
                    "color": {"r": 0, "g": 0, "b": 0, "a": 0}
                })
            await cdp_call(ws, mid, "Page.navigate", {"url": url})
            for _ in range(250):
                r = await cdp_call(ws, mid, "Runtime.evaluate", {
                    "expression": "Boolean(window.__READY && typeof window.seek === 'function')",
                    "returnByValue": True,
                })
                if r.get("result", {}).get("value") is True:
                    break
                await asyncio.sleep(0.1)
            else:
                raise RuntimeError(f"window.__READY / window.seek never became ready in {html_path.name}")

            await cdp_call(ws, mid, "Runtime.evaluate", {
                "expression": (
                    "(function(){let e=document.getElementById('__nudge');"
                    "if(!e){e=document.createElement('div');e.id='__nudge';"
                    "e.style.cssText='position:fixed;right:0;bottom:0;width:1px;height:1px;"
                    "pointer-events:none;z-index:999999;background:#808080;opacity:0.004;';"
                    "document.body.appendChild(e);}})();"
                ),
                "awaitPromise": False,
            })

            fmt = "png" if transparent else "jpeg"
            for idx, t_val in pending:
                out_p = out_frames_dir / f"f_{idx:05d}.{ext}"
                op = "0.004" if (idx & 1) else "0.008"
                await cdp_call(ws, mid, "Runtime.evaluate", {
                    "expression": f"window.seek({t_val:.6f});document.getElementById('__nudge').style.opacity='{op}';",
                    "awaitPromise": False,
                }, timeout=15.0)
                shot_params = {"format": fmt, "fromSurface": True}
                if fmt == "jpeg":
                    shot_params["quality"] = jpeg_quality
                res = await cdp_call(ws, mid, "Page.captureScreenshot", shot_params, timeout=15.0)
                out_p.write_bytes(base64.b64decode(res["data"]))
                done += 1
                if done % 50 == 0 or done == len(times):
                    el = max(0.1, time.monotonic() - t_start)
                    print(f"  [{html_path.stem}] {done}/{len(times)} frames ({done/el:.1f} fps)", flush=True)
    finally:
        _cleanup_chrome(proc, prof_dir)

    return [out_frames_dir / f"f_{i:05d}.{ext}" for i in range(len(times))]


async def render_overlays_manifest(manifest_path: Path, out_dir: Path, meta_out: Path, width: int = 1080, height: int = 1920):
    items = json.loads(manifest_path.read_text(encoding="utf-8"))
    out_dir.mkdir(parents=True, exist_ok=True)
    meta = json.loads(meta_out.read_text(encoding="utf-8")) if meta_out.exists() else {}

    proc, port, prof_dir = _launch_chrome(width, height)
    try:
        await _wait_cdp_ready(port)
        req = urllib.request.Request(f"http://127.0.0.1:{port}/json/new?about:blank", method="PUT")
        ws_url = json.loads(urllib.request.urlopen(req, timeout=5).read().decode())["webSocketDebuggerUrl"]
        mid = [0]
        async with websockets.connect(ws_url, max_size=50 * 1024 * 1024) as ws:
            await cdp_call(ws, mid, "Page.enable")
            await cdp_call(ws, mid, "Page.bringToFront")
            await cdp_call(ws, mid, "Emulation.setDeviceMetricsOverride", {
                "width": width, "height": height, "deviceScaleFactor": 1, "mobile": False
            })
            for idx, item in enumerate(items, 1):
                aid = item["id"]
                html_str = item["html"]
                is_opaque = bool(item.get("opaque", False))
                bg = item.get("bg_rgba", [245, 245, 247, 1]) if is_opaque else [0, 0, 0, 0]
                await cdp_call(ws, mid, "Emulation.setDefaultBackgroundColorOverride", {
                    "color": {"r": bg[0], "g": bg[1], "b": bg[2], "a": bg[3]}
                })
                b64 = base64.b64encode(html_str.encode("utf-8")).decode("ascii")
                await cdp_call(ws, mid, "Page.navigate", {"url": f"data:text/html;charset=utf-8;base64,{b64}"})
                await cdp_call(ws, mid, "Runtime.evaluate", {"expression": "document.fonts.ready", "awaitPromise": True})
                await asyncio.sleep(0.03)
                shot = await cdp_call(ws, mid, "Page.captureScreenshot", {"format": "png", "fromSurface": True})
                out_p = out_dir / f"{aid}.png"
                tmp_p = out_p.with_suffix(".raw.png")
                tmp_p.write_bytes(base64.b64decode(shot["data"]))
                im = Image.open(tmp_p).convert("RGBA")
                if is_opaque:
                    im.save(out_p)
                    meta[aid] = {"path": str(out_p.resolve()), "x": 0, "y": 0, "w": width, "h": height}
                else:
                    bb = im.getbbox()
                    if bb:
                        crop = im.crop(bb)
                        crop.save(out_p)
                        meta[aid] = {"path": str(out_p.resolve()), "x": bb[0], "y": bb[1], "w": crop.width, "h": crop.height}
                tmp_p.unlink(missing_ok=True)
                if idx % 25 == 0 or idx == len(items):
                    print(f"  [OVERLAYS] {idx}/{len(items)} rendered", flush=True)
    finally:
        _cleanup_chrome(proc, prof_dir)

    meta_out.parent.mkdir(parents=True, exist_ok=True)
    meta_out.write_text(json.dumps(meta, indent=2), encoding="utf-8")
    print(f"Success! Wrote {len(meta)} overlay metadata entries to: {meta_out}")


def encode_frames_to_mp4(frames_dir: Path, audio_path: Path | None, out_mp4: Path, fps: int = 30, ext: str = "jpg", crf: int = 15):
    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["ffmpeg", "-y", "-v", "error", "-framerate", str(fps), "-i", str(frames_dir / f"f_%05d.{ext}")]
    if audio_path and audio_path.exists():
        cmd += ["-i", str(audio_path), "-map", "0:v", "-map", "1:a"]
    else:
        cmd += ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-map", "0:v", "-map", "1:a"]
    cmd += [
        "-c:v", "libx264", "-crf", str(crf), "-preset", "fast", "-pix_fmt", "yuv420p", "-r", str(fps),
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        "-shortest", "-movflags", "+faststart",
        str(out_mp4),
    ]
    subprocess.run(cmd, check=True)
    print(f"Success! Encoded MP4 ({out_mp4.stat().st_size/1e6:.2f} MB) to: {out_mp4}")


def main():
    ap = argparse.ArgumentParser(description="Deterministic Chrome CDP renderer for Apple Medical Cinema")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p1 = sub.add_parser("render-frames", help="Render an HTML stage to sequential frame images")
    p1.add_argument("--html", required=True, type=Path)
    p1.add_argument("--duration", required=True, type=float)
    p1.add_argument("--fps", type=int, default=30)
    p1.add_argument("--width", type=int, default=1080)
    p1.add_argument("--height", type=int, default=1920)
    p1.add_argument("--transparent", action="store_true")
    p1.add_argument("--output-dir", required=True, type=Path)
    p1.add_argument("--output", required=True, type=Path, help="JSON summary output path")

    p2 = sub.add_parser("render-mp4", help="Render an HTML stage directly to an H.264/AAC MP4")
    p2.add_argument("--html", required=True, type=Path)
    p2.add_argument("--duration", required=True, type=float)
    p2.add_argument("--fps", type=int, default=30)
    p2.add_argument("--width", type=int, default=1080)
    p2.add_argument("--height", type=int, default=1920)
    p2.add_argument("--audio", type=Path, default=None)
    p2.add_argument("--crf", type=int, default=15)
    p2.add_argument("--output", required=True, type=Path)

    p3 = sub.add_parser("render-overlays", help="Render UI overlay HTML manifest into cropped PNGs + meta JSON")
    p3.add_argument("--manifest", required=True, type=Path)
    p3.add_argument("--output-dir", required=True, type=Path)
    p3.add_argument("--output", required=True, type=Path, help="Output meta JSON path")
    p3.add_argument("--width", type=int, default=1080)
    p3.add_argument("--height", type=int, default=1920)

    args = ap.parse_args()
    try:
        if args.cmd == "render-frames":
            frames = asyncio.run(render_html_sequence(
                args.html, args.output_dir, args.duration, args.fps, args.width, args.height, args.transparent
            ))
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(json.dumps({
                "html": str(args.html), "frames_dir": str(args.output_dir),
                "count": len(frames), "fps": args.fps, "duration": args.duration
            }, indent=2), encoding="utf-8")
            print(f"Success! Rendered {len(frames)} frames; report written to: {args.output}")
        elif args.cmd == "render-mp4":
            tmp_frames = Path(tempfile.mkdtemp(prefix="amc_frames_"))
            try:
                asyncio.run(render_html_sequence(
                    args.html, tmp_frames, args.duration, args.fps, args.width, args.height, transparent=False
                ))
                encode_frames_to_mp4(tmp_frames, args.audio, args.output, fps=args.fps, ext="jpg", crf=args.crf)
            finally:
                shutil.rmtree(tmp_frames, ignore_errors=True)
        elif args.cmd == "render-overlays":
            asyncio.run(render_overlays_manifest(args.manifest, args.output_dir, args.output, args.width, args.height))
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
