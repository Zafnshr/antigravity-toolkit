#!/usr/bin/env python3
"""
30fps Custom Motion-Blur Transition Assembler, Media Auditor & Director Review Slicer.

Subcommands:
  probe         Audit video dimensions, fps, duration, A/V drift, and integrated loudness (LUFS).
  assemble      Stream-composite clips with bespoke 5-tap directional motion-blur whip-glides,
                Apple spring zoom-throughs, section chapter stingers, pitch-preserved speed pacing
                (`setpts` + `atempo`), and sample-locked 48 kHz stereo audio + SFX mixing.
  slice-review  Slice a finished master into overlapping 432p review MP4s for mandatory full watch-through QA.
"""
import argparse
import json
import math
import re
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

W, H, FPS, SR = 1080, 1920, 30, 48000
FRAME_BYTES = W * H * 3


def clamp(x: float, a: float = 0.0, b: float = 1.0) -> float:
    return a if x < a else (b if x > b else x)


def ease_io_quint(x: float) -> float:
    t = clamp(x)
    return 16 * t**5 if t < 0.5 else 1.0 - ((-2 * t + 2) ** 5) / 2.0


def ease_out_quart(x: float) -> float:
    t = clamp(x)
    return 1.0 - (1.0 - t) ** 4


def scale_frame(img: np.ndarray, scale: float, blur_r: float = 0.0) -> np.ndarray:
    if abs(scale - 1.0) < 0.002 and blur_r < 0.3:
        return img
    im = Image.fromarray(img)
    if scale > 1.0:
        cw, ch = max(2, int(round(W / scale))), max(2, int(round(H / scale)))
        x0, y0 = (W - cw) // 2, (H - ch) // 2
        im = im.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.Resampling.BILINEAR)
    elif scale < 1.0:
        nw, nh = max(2, int(round(W * scale))), max(2, int(round(H * scale)))
        small = im.resize((nw, nh), Image.Resampling.BILINEAR)
        bg = Image.new("RGB", (W, H), (245, 245, 247))
        bg.paste(small, ((W - nw) // 2, (H - nh) // 2))
        im = bg
    if blur_r >= 0.4:
        im = im.filter(ImageFilter.GaussianBlur(radius=blur_r))
    return np.array(im, dtype=np.uint8)


def render_whip_glide_frame(fa: np.ndarray, fb: np.ndarray, p: float, vertical: bool = False) -> np.ndarray:
    """5-tap velocity-weighted directional motion-blur Apple whip-glide transition."""
    e = ease_io_quint(p)
    vel = clamp(math.sin(math.pi * p) ** 1.4)
    sc = 1.0 - 0.055 * vel
    a_s = scale_frame(fa, sc)
    b_s = scale_frame(fb, sc)
    base = np.empty((H, W, 3), dtype=np.uint8)
    if not vertical:
        dx = int(round(e * W))
        if dx < W:
            base[:, :W - dx] = a_s[:, dx:]
        if dx > 0:
            base[:, W - dx:] = b_s[:, :dx]
        blur_px = int(round(vel * 48))
        axis = 1
    else:
        dy = int(round(e * H))
        if dy < H:
            base[:H - dy, :] = a_s[dy:, :]
        if dy > 0:
            base[H - dy:, :] = b_s[:dy, :]
        blur_px = int(round(vel * 64))
        axis = 0
    if blur_px >= 4:
        acc = base.astype(np.float32) * 0.28
        for k, wt in [(-2, 0.14), (-1, 0.22), (1, 0.22), (2, 0.14)]:
            acc += np.roll(base, int(round(k * blur_px * 0.45)), axis=axis).astype(np.float32) * wt
        return np.clip(acc + 0.5, 0, 255).astype(np.uint8)
    return base


def render_zoom_through_frame(fa: np.ndarray, fb: np.ndarray, p: float) -> np.ndarray:
    """Apple Keynote spring zoom-through transition."""
    e = ease_io_quint(p)
    a_s = scale_frame(fa, 1.0 + 0.16 * e, blur_r=e * 9.0)
    b_s = scale_frame(fb, 0.90 + 0.10 * e, blur_r=(1.0 - e) * 8.0)
    return np.clip(a_s.astype(np.float32) * (1.0 - e) + b_s.astype(np.float32) * e + 0.5, 0, 255).astype(np.uint8)


def probe_media(path: Path) -> dict:
    info = json.loads(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)], text=True
    ))
    vs = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    as_ = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
    vdur = float(vs.get("duration") or info["format"]["duration"]) if vs else 0.0
    adur = float(as_.get("duration") or info["format"]["duration"]) if as_ else 0.0
    loud = subprocess.run(
        ["ffmpeg", "-i", str(path), "-af", "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
        capture_output=True, text=True,
    )
    m = re.search(r"\{\s*\"input_i\".*?\}", loud.stderr, re.S)
    lufs = json.loads(m.group(0)) if m else {}
    return {
        "file": str(path),
        "width": int(vs["width"]) if vs else 0,
        "height": int(vs["height"]) if vs else 0,
        "fps": vs.get("r_frame_rate") if vs else None,
        "video_dur": round(vdur, 4),
        "audio_dur": round(adur, 4),
        "av_drift_s": round(abs(vdur - adur), 4),
        "input_i_lufs": lufs.get("input_i"),
        "input_tp_dbtp": lufs.get("input_tp"),
        "size_mb": round(path.stat().st_size / 1e6, 2),
    }


def _load_clip_meta_and_audio(path: Path, pad_s: float, pad_e: float, speed: float):
    info = json.loads(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,duration", "-of", "json", str(path)], text=True
    ))
    vdur = float(next(s for s in info["streams"] if s["codec_type"] == "video")["duration"]) / speed
    n_orig = int(round(vdur * FPS))
    n_ps, n_pe = int(round(pad_s * FPS)), int(round(pad_e * FPS))
    n_tot = n_ps + n_orig + n_pe
    exact_d = n_tot / float(FPS)
    af = [f"aformat=sample_fmts=fltp:sample_rates={SR}:channel_layouts=stereo"]
    if abs(speed - 1.0) > 1e-4:
        af.append(f"atempo={speed:.6f}")
    if n_ps > 0:
        af.append(f"adelay={int(round((n_ps / FPS) * 1000))}:all=1")
    af.extend(["apad", f"atrim=0:{exact_d:.6f}"])
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(path), "-vn", "-af", ",".join(af), "-f", "f32le", "-"])
    aud = np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).copy()
    target_n = int(round(exact_d * SR))
    aud = np.pad(aud, ((0, max(0, target_n - len(aud))), (0, 0)))[:target_n]
    return n_ps, n_orig, n_pe, n_tot, aud, speed


def _load_sfx(path: Path, gain_db: float, max_dur: float = 0.95) -> np.ndarray:
    raw = subprocess.check_output([
        "ffmpeg", "-v", "error", "-i", str(path), "-vn", "-t", f"{max_dur:.3f}",
        "-ar", str(SR), "-ac", "2", "-f", "f32le", "-"
    ])
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2) * (10.0 ** (gain_db / 20.0))


def assemble_master(manifest_path: Path, out_mp4: Path):
    plan = json.loads(manifest_path.read_text(encoding="utf-8"))
    clips_cfg = plan["clips"]
    transitions = plan["transitions"]
    assert len(transitions) == len(clips_cfg) - 1, "transitions count must equal len(clips) - 1"

    meta = [
        _load_clip_meta_and_audio(Path(c["path"]), float(c.get("pad_start", 0.0)), float(c.get("pad_end", 0.0)), float(c.get("speed", 1.0)))
        for c in clips_cfg
    ]
    clip_starts = [0]
    tr_timeline = []
    cur_f = meta[0][3]
    for i, tr in enumerate(transitions):
        if tr["type"] == "chap":
            fin, fhold, fout = int(tr["fin"]), int(tr["fhold"]), int(tr["fout"])
            chap_start = cur_f - fin
            nxt_start = chap_start + fin + fhold
            tr_timeline.append({**tr, "idx": i, "start_f": chap_start})
            clip_starts.append(nxt_start)
            cur_f = nxt_start + meta[i + 1][3]
        else:
            nf = int(tr["nf"])
            t_start = cur_f - nf
            tr_timeline.append({**tr, "idx": i, "start_f": t_start})
            clip_starts.append(t_start)
            cur_f = t_start + meta[i + 1][3]

    total_dur = cur_f / float(FPS)
    print(f"Master Timeline: {cur_f}f = {total_dur:.3f}s ({int(total_dur//60)}m {total_dur%60:.2f}s)", flush=True)

    total_samples = int(round(total_dur * SR)) + SR // 2
    master_aud = np.zeros((total_samples, 2), dtype=np.float32)
    for i, (_, _, _, _, aud, _) in enumerate(meta):
        s0 = int(round((clip_starts[i] / FPS) * SR))
        a = aud.copy()
        if i > 0:
            fi = min(len(a), int(0.10 * SR))
            a[:fi] *= (0.5 * (1.0 - np.cos(np.linspace(0, np.pi, fi, dtype=np.float32))))[:, None]
        if i < len(meta) - 1:
            fo = min(len(a), int(0.10 * SR))
            a[-fo:] *= (0.5 * (1.0 + np.cos(np.linspace(0, np.pi, fo, dtype=np.float32))))[:, None]
        n = min(len(a), total_samples - s0)
        master_aud[s0:s0 + n] += a[:n]

    for tr in tr_timeline:
        t_s = tr["start_f"] / float(FPS)
        for key, default_db, offset_f in [("sfx_in", -15.5, 0), ("sfx_hit", -18.5, tr.get("fin", 0)), ("sfx", -16.5, 0)]:
            if tr.get(key):
                s = _load_sfx(Path(tr[key]), float(tr.get(f"{key}_db", default_db)))
                i0 = int(round((t_s + offset_f / FPS) * SR))
                n = min(len(s), total_samples - i0)
                if n > 0:
                    master_aud[i0:i0 + n] += s[:n]

    master_aud = master_aud[:int(round(total_dur * SR))]
    tmp_wav = Path(tempfile.mktemp(suffix="_amc_master.wav"))
    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    tmp_out = out_mp4.with_suffix(".tmp.mp4")

    with wave.open(str(tmp_wav), "wb") as wf:
        wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR)
        wf.writeframes((np.clip(master_aud, -0.96, 0.96) * 32767.0).astype(np.int16).tobytes())

    enc = subprocess.Popen([
        "ffmpeg", "-y", "-v", "error",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "pipe:0",
        "-i", str(tmp_wav), "-map", "0:v", "-map", "1:a",
        "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-pix_fmt", "yuv420p", "-r", str(FPS),
        "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-ac", "2", "-movflags", "+faststart",
        str(tmp_out),
    ], stdin=subprocess.PIPE)

    def open_reader(idx: int):
        n_ps, n_orig, _, n_tot, _, spd = meta[idx]
        vf = ([f"setpts=PTS/{spd:.6f}"] if abs(spd - 1.0) > 1e-4 else []) + [f"fps={FPS},scale={W}:{H}:flags=lanczos,setsar=1"]
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(clips_cfg[idx]["path"]), "-vf", ",".join(vf), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        return {"proc": p, "n_ps": n_ps, "n_orig": n_orig, "pos": 0, "first": None, "last": None}

    def read_frame(rd) -> np.ndarray:
        pos = rd["pos"]; rd["pos"] += 1
        if pos < rd["n_ps"]:
            if rd["first"] is None:
                rd["first"] = np.frombuffer(rd["proc"].stdout.read(FRAME_BYTES), dtype=np.uint8).reshape((H, W, 3)).copy()
                rd["last"] = rd["first"]
            return rd["first"]
        orig_idx = pos - rd["n_ps"]
        if orig_idx == 0 and rd["first"] is not None:
            return rd["first"]
        if orig_idx < rd["n_orig"]:
            raw = rd["proc"].stdout.read(FRAME_BYTES)
            if len(raw) == FRAME_BYTES:
                rd["last"] = np.frombuffer(raw, dtype=np.uint8).reshape((H, W, 3)).copy()
        return rd["last"]

    def close_reader(rd):
        try: rd["proc"].stdout.close()
        except Exception: pass
        try: rd["proc"].wait(timeout=5)
        except Exception: rd["proc"].kill()

    rd_cur = open_reader(0)
    try:
        for i in range(len(clips_cfg)):
            n_tot = meta[i][3]
            in_c = (tr_timeline[i - 1]["fout"] if tr_timeline[i - 1]["type"] == "chap" else tr_timeline[i - 1]["nf"]) if i > 0 else 0
            out_r = (tr_timeline[i]["fin"] if tr_timeline[i]["type"] == "chap" else tr_timeline[i]["nf"]) if i < len(clips_cfg) - 1 else 0
            for _ in range(max(0, n_tot - in_c - out_r)):
                enc.stdin.write(read_frame(rd_cur).tobytes())
            if i < len(clips_cfg) - 1:
                tr = tr_timeline[i]
                rd_nxt = open_reader(i + 1)
                if tr["type"] == "chap":
                    chap_rgb = np.array(Image.open(tr["chap_image"]).convert("RGB").resize((W, H)), dtype=np.uint8)
                    fin, fhold, fout = int(tr["fin"]), int(tr["fhold"]), int(tr["fout"])
                    for k in range(fin):
                        p = (k + 1) / float(fin + 1)
                        enc.stdin.write(render_whip_glide_frame(read_frame(rd_cur), scale_frame(chap_rgb, 0.94 + 0.06 * ease_out_quart(p)), p).tobytes())
                    for k in range(fhold):
                        hp = k / float(max(1, fhold - 1))
                        enc.stdin.write(scale_frame(chap_rgb, 1.00 + 0.03 * hp).tobytes())
                    for k in range(fout):
                        p = (k + 1) / float(fout + 1)
                        enc.stdin.write(render_whip_glide_frame(scale_frame(chap_rgb, 1.03), read_frame(rd_nxt), p).tobytes())
                else:
                    nf = int(tr["nf"])
                    for k in range(nf):
                        fa, fb = read_frame(rd_cur), read_frame(rd_nxt)
                        p = (k + 1) / float(nf + 1)
                        if tr["type"] == "whip_h":
                            f_out = render_whip_glide_frame(fa, fb, p, vertical=False)
                        elif tr["type"] == "whip_v":
                            f_out = render_whip_glide_frame(fa, fb, p, vertical=True)
                        else:
                            f_out = render_zoom_through_frame(fa, fb, p)
                        enc.stdin.write(f_out.tobytes())
                close_reader(rd_cur)
                rd_cur = rd_nxt
        close_reader(rd_cur)
    finally:
        enc.stdin.close()
        rc = enc.wait()
        tmp_wav.unlink(missing_ok=True)
        if rc != 0:
            raise RuntimeError(f"Master encode failed (rc={rc})")

    tmp_out.replace(out_mp4)
    print(f"Success! Assembled master ({total_dur:.2f}s, {out_mp4.stat().st_size/1e6:.2f} MB) -> {out_mp4}")


def slice_review(in_mp4: Path, out_dir: Path, seg_sec: float, overlap_sec: float, report_out: Path):
    out_dir.mkdir(parents=True, exist_ok=True)
    dur = probe_media(in_mp4)["video_dur"]
    step = max(5.0, seg_sec - overlap_sec)
    slices = []
    t = 0.0
    idx = 1
    while t < dur - 0.2:
        t_end = min(dur, t + seg_sec)
        out_p = out_dir / f"rev_{idx:02d}.mp4"
        subprocess.run([
            "ffmpeg", "-y", "-v", "error", "-ss", f"{t:.3f}", "-to", f"{t_end:.3f}", "-i", str(in_mp4),
            "-vf", "scale=432:768:flags=lanczos", "-r", "15",
            "-c:v", "libx264", "-crf", "24", "-preset", "fast", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "96k", "-ar", "44100", "-ac", "2",
            str(out_p),
        ], check=True)
        slices.append({"index": idx, "path": str(out_p.resolve()), "start_s": round(t, 2), "end_s": round(t_end, 2)})
        if t_end >= dur - 0.1:
            break
        t += step
        idx += 1
    report_out.parent.mkdir(parents=True, exist_ok=True)
    report_out.write_text(json.dumps({"source": str(in_mp4), "duration_s": dur, "slices": slices}, indent=2), encoding="utf-8")
    print(f"Success! Created {len(slices)} overlapping 432p review clips; manifest written to: {report_out}")


def main():
    ap = argparse.ArgumentParser(description="Media auditor, 30fps transition assembler & review slicer")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p1 = sub.add_parser("probe", help="Audit video streams and integrated LUFS loudness")
    p1.add_argument("--inputs", nargs="+", required=True, type=Path)
    p1.add_argument("--output", required=True, type=Path)

    p2 = sub.add_parser("assemble", help="Assemble clips with 30fps motion-blur transitions & audio mix")
    p2.add_argument("--manifest", required=True, type=Path)
    p2.add_argument("--output", required=True, type=Path)

    p3 = sub.add_parser("slice-review", help="Create lightweight 432p overlapping review clips for full QA")
    p3.add_argument("--input", required=True, type=Path)
    p3.add_argument("--output-dir", required=True, type=Path)
    p3.add_argument("--segment-sec", type=float, default=38.0)
    p3.add_argument("--overlap-sec", type=float, default=3.0)
    p3.add_argument("--output", required=True, type=Path)

    args = ap.parse_args()
    try:
        if args.cmd == "probe":
            res = [probe_media(p) for p in args.inputs]
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(json.dumps(res, indent=2), encoding="utf-8")
            print(f"Success! Probed {len(res)} files -> {args.output}")
        elif args.cmd == "assemble":
            assemble_master(args.manifest, args.output)
        elif args.cmd == "slice-review":
            slice_review(args.input, args.output_dir, args.segment_sec, args.overlap_sec, args.output)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
