#!/usr/bin/env python3
"""Cut Pexels B-roll into the talking-head video as a full-screen base layer.
Usage: broll_base.py <aroll.mov> <segments.json> <clips_dir> <out_base.mp4>
segments.json: [[start, end, "pexels_id", source_in_seconds, x_centre], ...]
  start/end   = seconds on the edited timeline where the clip covers the speaker
  x_centre    = 0..1, where to centre the 9:16 crop in a landscape source (0.5 = middle)
Each clip: 9:16 crop, 1080x1920, slow push-in 100->106 %, light sharpen and grade. Output has no audio."""
import json, os, subprocess, sys

aroll, seg_file, clips, out_base = sys.argv[1:5]
segs = json.load(open(seg_file))
work = os.path.join(os.path.dirname(os.path.abspath(out_base)), "broll")
os.makedirs(work, exist_ok=True)
parts = []
for i, (a, b, vid, ss, xc) in enumerate(segs):
    src = os.path.join(clips, f"{vid}.mp4")
    pr = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                    "stream=width,height", "-of", "json", src],
                                   capture_output=True, text=True).stdout)["streams"][0]
    w, h = pr["width"], pr["height"]
    d = round((b - a) * 30) / 30
    if w / h > 9 / 16:
        cw = int(h * 9 / 16) // 2 * 2
        cx = int(min(max(xc * w - cw / 2, 0), w - cw))
        crop = f"crop={cw}:{h}:{cx}:0"
    else:
        ch = int(w * 16 / 9) // 2 * 2
        crop = f"crop={w}:{ch}:0:{(h - ch) // 2}"
    zoom = f"scale=w='trunc(1080*(1+0.06*t/{d})/2)*2':h=-2:eval=frame:flags=lanczos,crop=1080:1920"
    fc = (f"[0:v]setpts=PTS-STARTPTS,fps=30,{crop},scale=1080:1920:flags=lanczos,{zoom},unsharp=5:5:0.5,"
          f"eq=contrast=1.04:saturation=0.92:brightness=-0.02,format=yuv420p,trim=duration={d}[v]")
    o = os.path.join(work, f"b{i:02d}.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-i", src, "-filter_complex", fc, "-map", "[v]",
                    "-t", str(d), "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "15", o], check=True)
    parts.append((a, b, o))

inputs = ["-i", aroll]
fc = "[0:v]eq=contrast=1.03:saturation=1.04,format=yuv420p[v0]"
last = "v0"
for i, (a, b, o) in enumerate(parts):
    inputs += ["-itsoffset", str(a), "-i", o]
    fc += (f";[{i + 1}:v]setpts=PTS[s{i}];[{last}][s{i}]overlay=0:0:"
           f"enable='between(t,{a},{b - 0.001})':eof_action=pass[v{i + 1}]")
    last = f"v{i + 1}"
subprocess.run(["ffmpeg", "-v", "error", "-y"] + inputs + ["-filter_complex", fc, "-map", f"[{last}]", "-an",
                "-c:v", "libx264", "-preset", "fast", "-crf", "14", "-pix_fmt", "yuv420p", out_base], check=True)
print("ok", len(parts), "clips ->", out_base)
