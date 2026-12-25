#!/usr/bin/env python3
"""Contact sheets for downloaded Pexels clips: 3 frames per clip with ID, size and length.
Usage: pexels_sheet.py <clips_dir> <out_dir> [font.ttf]
Writes <out_dir>/sheet_N.jpg (12 clips per sheet) and <clips_dir>/info.json {id: [w, h, seconds]}."""
import glob, json, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

clips, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
try:
    font = ImageFont.truetype(sys.argv[3] if len(sys.argv) > 3 else "DejaVuSans-Bold.ttf", 22)
except OSError:
    font = ImageFont.load_default()
tmp = os.path.join(tempfile.mkdtemp(), "f.jpg")
tiles, info = [], {}
for f in sorted(glob.glob(os.path.join(clips, "*.mp4"))):
    vid = os.path.basename(f)[:-4]
    pr = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                    "stream=width,height:format=duration", "-of", "json", f],
                                   capture_output=True, text=True).stdout)
    w, h, d = pr["streams"][0]["width"], pr["streams"][0]["height"], float(pr["format"]["duration"])
    info[vid] = [w, h, round(d, 1)]
    row = Image.new("RGB", (3 * 203, 230), "white")
    for i, k in enumerate([0.2, 0.5, 0.8]):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(d * k), "-i", f, "-frames:v", "1",
                        "-vf", "scale=200:200:force_original_aspect_ratio=decrease", tmp])
        row.paste(Image.open(tmp), (i * 203, 30))
    ImageDraw.Draw(row).text((4, 2), f"{vid} {w}x{h} {d:.0f}s", fill="black", font=font)
    tiles.append(row)
for p in range(0, len(tiles), 12):
    chunk = tiles[p:p + 12]
    sheet = Image.new("RGB", (3 * 620, ((len(chunk) + 2) // 3) * 235), "#ccc")
    for i, t in enumerate(chunk):
        sheet.paste(t, ((i % 3) * 620, (i // 3) * 235))
    sheet.save(os.path.join(out, f"sheet_{p // 12}.jpg"), quality=80)
json.dump(info, open(os.path.join(clips, "info.json"), "w"))
print(len(tiles), "clips")
