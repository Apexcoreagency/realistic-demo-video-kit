#!/usr/bin/env python3
"""Build the 32-second showcase video: downloads two Pexels clips and the fonts, renders, encodes.

Usage: python build.py [work_dir]      Output: <work_dir>/showcase.mp4 (silent) and preview.jpg
Needs: ffmpeg, Python 3, Node 20+ and Playwright (npm install -g playwright, then
npx playwright install chromium). Works on Windows, Mac and Linux.
"""
import os, sys, shutil, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.normpath(os.path.join(HERE, "..", ".."))
W = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "build"))
PY = sys.executable


def run(*cmd):
    subprocess.run(list(cmd), check=True)


os.makedirs(os.path.join(W, "demo", "yt"), exist_ok=True)
for src in (os.path.join(KIT, "templates", "overlay_template.html"), os.path.join(KIT, "templates", "screens.js"),
            os.path.join(HERE, "scenes.js")):
    shutil.copy(src, W)
run(PY, os.path.join(KIT, "scripts", "get_fonts.py"), W)
# Pexels clips (free licence, no credit needed): 3626148 = desk (blurred background), 6617461 = the "tutorial" on the laptop
px = os.path.join(W, "px")
for vid in ("3626148", "6617461"):
    run(PY, os.path.join(KIT, "scripts", "pexels_get.py"), vid, px)
run("ffmpeg", "-v", "error", "-y", "-ss", "3", "-i", os.path.join(px, "3626148.mp4"), "-frames:v", "1", "-vf",
    "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=24,eq=brightness=-0.12",
    os.path.join(W, "demo", "desk_bg.jpg"))
run("ffmpeg", "-v", "error", "-y", "-ss", "2", "-i", os.path.join(px, "6617461.mp4"), "-t", "4.2", "-vf",
    "fps=30,scale=880:-2", os.path.join(W, "demo", "yt", "%04d.jpg"))
run("node", os.path.join(KIT, "scripts", "render_frames.cjs"), os.path.join(W, "overlay_template.html"), "0", "960",
    os.path.join(W, "frames"), os.path.join(HERE, "captions.json"))
out = os.path.join(W, "showcase.mp4")
run("ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=0x05070F:s=1080x1920:r=30:d=32", "-framerate", "30",
    "-i", os.path.join(W, "frames", "f%05d.png"), "-filter_complex", "[0:v][1:v]overlay=0:0:format=auto,format=yuv420p",
    "-t", "32", "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-movflags", "+faststart", out)
sel = "+".join(f"eq(n\\,{n})" for n in (75, 190, 320, 450, 560, 700, 820, 940))
run("ffmpeg", "-v", "error", "-y", "-i", out, "-vf", f"select='{sel}',scale=270:-1,tile=8x1", "-frames:v", "1",
    os.path.join(W, "preview.jpg"))
print("done:", out)
