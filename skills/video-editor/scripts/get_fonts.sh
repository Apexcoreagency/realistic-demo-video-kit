#!/usr/bin/env bash
# Download the two open-licence fonts the overlay uses (SIL Open Font License) into <dir>/fonts.
# Usage: get_fonts.sh [dir]     Emoji: install "Noto Color Emoji" on the system (e.g. apt install fonts-noto-color-emoji).
set -eu
d="${1:-.}/fonts"; mkdir -p "$d"
[ -s "$d/Montserrat.ttf" ] || curl -sfL -o "$d/Montserrat.ttf" "https://raw.githubusercontent.com/google/fonts/main/ofl/montserrat/Montserrat%5Bwght%5D.ttf"
[ -s "$d/Inter.ttf" ] || curl -sfL -o "$d/Inter.ttf" "https://raw.githubusercontent.com/google/fonts/main/ofl/inter/Inter%5Bopsz,wght%5D.ttf"
echo "fonts ready in $d"
