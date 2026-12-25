#!/usr/bin/env python3
"""Download one Pexels video by ID without an API key, straight from the Pexels CDN.

Usage: python pexels_get.py <pexels_id> [out_dir]
Writes <out_dir>/<id>.mp4 and prints "OK id quality fps", "HAVE id" or "NONE id".
Prefers 1080x1920 portrait, then landscape HD, then other HD/UHD sizes. Works on Windows, Mac and Linux.
"""
import os, sys, shutil, urllib.request, urllib.error

QUALITIES = ["hd_1080_1920", "hd_1920_1080", "hd_1080_2048", "hd_2048_1080", "hd_1080_1350", "hd_1920_1012",
             "hd_1012_1920", "hd_1280_720", "hd_720_1280", "uhd_2160_3840", "uhd_3840_2160", "uhd_2560_1440",
             "uhd_1440_2560"]
FPS = ["30", "25", "24", "60", "50", "29.97", "23.98"]
UA = {"User-Agent": "Mozilla/5.0 (video-editor-skill)"}


def exists(url):
    req = urllib.request.Request(url, headers={**UA, "Range": "bytes=0-0"})
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            return r.status in (200, 206)
    except (urllib.error.URLError, OSError):
        return False


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    vid = sys.argv[1]
    out_dir = sys.argv[2] if len(sys.argv) > 2 else "px"
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, vid + ".mp4")
    if os.path.exists(out) and os.path.getsize(out) > 0:
        print("HAVE", vid)
        return
    for q in QUALITIES:
        for f in FPS:
            url = f"https://videos.pexels.com/video-files/{vid}/{vid}-{q}_{f}fps.mp4"
            if exists(url):
                tmp = out + ".part"
                with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=300) as r, open(tmp, "wb") as w:
                    shutil.copyfileobj(r, w)
                os.replace(tmp, out)
                print("OK", vid, q, f)
                return
    print("NONE", vid)


if __name__ == "__main__":
    main()
