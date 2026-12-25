#!/usr/bin/env python3
"""Download the two open-licence fonts the overlay uses (SIL Open Font License) into <dir>/fonts.

Usage: python get_fonts.py [dir]
Emoji: Windows and Mac already have an emoji font; on Linux install "Noto Color Emoji".
"""
import os, sys, shutil, urllib.request

FONTS = {
    "Montserrat.ttf": "https://raw.githubusercontent.com/google/fonts/main/ofl/montserrat/Montserrat%5Bwght%5D.ttf",
    "Inter.ttf": "https://raw.githubusercontent.com/google/fonts/main/ofl/inter/Inter%5Bopsz,wght%5D.ttf",
}
d = os.path.join(sys.argv[1] if len(sys.argv) > 1 else ".", "fonts")
os.makedirs(d, exist_ok=True)
for name, url in FONTS.items():
    p = os.path.join(d, name)
    if not (os.path.exists(p) and os.path.getsize(p) > 0):
        with urllib.request.urlopen(url, timeout=120) as r, open(p, "wb") as w:
            shutil.copyfileobj(r, w)
print("fonts ready in", d)
