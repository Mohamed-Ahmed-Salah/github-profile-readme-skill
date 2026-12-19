#!/bin/bash
# Render one paused frame of an animated SVG to PNG.
# usage: frame.sh <in.svg> <seconds> <out.png> <width> <height>
set -e
OUTDIR="$(cd "$(dirname "$3")" && pwd)"
sed "s#</svg>#<style>*{animation-play-state:paused!important;animation-delay:-$2s!important}</style></svg>#" "$1" > "$OUTDIR/_frame.svg"
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --hide-scrollbars \
  --window-size=$4,$5 --screenshot="$OUTDIR/$(basename "$3")" "file://$OUTDIR/_frame.svg" >/dev/null 2>&1
rm -f "$OUTDIR/_frame.svg"
