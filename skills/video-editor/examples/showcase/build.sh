#!/usr/bin/env bash
# Build the 32-second showcase video: downloads two Pexels clips and the fonts, renders, encodes.
# Usage: bash build.sh [work_dir]      Output: <work_dir>/showcase.mp4 (silent) and preview.jpg
# Needs: bash, curl, ffmpeg, Python 3 with Pillow, Node 18+ with Playwright (npm i playwright && npx playwright install chromium)
set -eu
HERE="$(cd "$(dirname "$0")" && pwd)"; KIT="$HERE/../.."
W="${1:-$HERE/build}"; mkdir -p "$W/demo/yt"
cp "$KIT/templates/overlay_template.html" "$KIT/templates/screens.js" "$HERE/scenes.js" "$W/"
bash "$KIT/scripts/get_fonts.sh" "$W"
# Pexels clips (free licence, no credit needed): 3626148 = desk (blurred background), 6617461 = the "tutorial" playing on the laptop
bash "$KIT/scripts/pexels_get.sh" 3626148 "$W/px"
bash "$KIT/scripts/pexels_get.sh" 6617461 "$W/px"
ffmpeg -v error -y -ss 3 -i "$W/px/3626148.mp4" -frames:v 1 -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=24,eq=brightness=-0.12" "$W/demo/desk_bg.jpg"
ffmpeg -v error -y -ss 2 -i "$W/px/6617461.mp4" -t 4.2 -vf "fps=30,scale=880:-2" "$W/demo/yt/%04d.jpg"
node "$KIT/scripts/render_frames.cjs" "$W/overlay_template.html" 0 960 "$W/frames" "$HERE/captions.json"
ffmpeg -v error -y -f lavfi -i "color=c=#05070F:s=1080x1920:r=30:d=32" -framerate 30 -i "$W/frames/f%05d.png" \
  -filter_complex "[0:v][1:v]overlay=0:0:format=auto,format=yuv420p" -t 32 -c:v libx264 -crf 18 -preset medium -movflags +faststart "$W/showcase.mp4"
ffmpeg -v error -y -i "$W/showcase.mp4" -vf "select='eq(n\,75)+eq(n\,190)+eq(n\,320)+eq(n\,450)+eq(n\,560)+eq(n\,700)+eq(n\,820)+eq(n\,940)',scale=270:-1,tile=8x1" -frames:v 1 "$W/preview.jpg"
echo "done: $W/showcase.mp4"
