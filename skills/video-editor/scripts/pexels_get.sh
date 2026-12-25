#!/usr/bin/env bash
# Download one Pexels video by ID without an API key, straight from the Pexels CDN.
# Usage: pexels_get.sh <pexels_id> [out_dir]   -> writes <out_dir>/<id>.mp4, prints "OK id quality fps" or "NONE id"
# Prefers 1080x1920 portrait, then landscape HD, then other HD/UHD sizes. Needs videos.pexels.com allowed on the network.
set -u
id="$1"; out_dir="${2:-px}"; mkdir -p "$out_dir"; out="$out_dir/$id.mp4"
[ -s "$out" ] && { echo "HAVE $id"; exit 0; }
for q in hd_1080_1920 hd_1920_1080 hd_1080_2048 hd_2048_1080 hd_1080_1350 hd_1920_1012 hd_1012_1920 hd_1280_720 hd_720_1280 uhd_2160_3840 uhd_3840_2160 uhd_2560_1440 uhd_1440_2560; do
  for f in 30 25 24 60 50 29.97 23.98; do
    u="https://videos.pexels.com/video-files/$id/$id-${q}_${f}fps.mp4"
    c=$(curl -s -o /dev/null -w '%{http_code}' -r 0-0 --max-time 10 "$u")
    if [ "$c" = "206" ] || [ "$c" = "200" ]; then
      curl -s --max-time 300 -o "$out" "$u" && { echo "OK $id $q $f"; exit 0; }
    fi
  done
done
echo "NONE $id"
