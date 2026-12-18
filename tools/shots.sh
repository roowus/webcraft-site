#!/usr/bin/env bash
# Screenshot helper: settled (virtual time advanced past the animation) shots.
# usage: shots.sh <width>x<height> <outfile> [--full]
set -euo pipefail
CHROME=/home/lewis/.cache/ms-playwright/chromium-1259/chrome-linux64/chrome
SIZE=$1
OUT=$2
FLAGS=(--headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1
  --window-size=$SIZE --virtual-time-budget=8000
  --screenshot="$OUT" "file:///tmp/webcraft-site/index.html")
if [ "${3:-}" = "--full" ]; then
  H=${SIZE#*x}
  FLAGS=(--headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1
    --window-size="${SIZE%x*},${H}" --virtual-time-budget=8000
    --screenshot="$OUT" "file:///tmp/webcraft-site/index.html")
fi
"${FLAGS[@]}" 2>/dev/null
echo "$OUT"
