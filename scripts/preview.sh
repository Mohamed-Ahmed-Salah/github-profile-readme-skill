#!/bin/bash
# Render README.md the way GitHub does (dark theme) into <profile>/../preview.html and open it.
# usage: preview.sh <profile-clone-dir> [--png]
set -e
P="$(cd "$1" && pwd)"; OUT="$(dirname "$P")/preview.html"
BODY=$(gh api markdown -f mode=gfm -f context=Mohamed-Ahmed-Salah/Mohamed-Ahmed-Salah -f text="$(cat "$P/README.md")")
cat > "$OUT" <<HTML
<html><head><link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/github-markdown-css/5.5.1/github-markdown-dark.min.css">
<style>body{background:#0d1117;margin:0}.markdown-body{max-width:900px;margin:24px auto;padding:32px;border:1px solid #30363d;border-radius:6px}</style>
<base href="file://$P/"></head><body><article class="markdown-body">$BODY</article></body></html>
HTML
if [ "$2" = "--png" ]; then
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --window-size=1000,1600 \
    --virtual-time-budget=5000 --screenshot="$(dirname "$P")/preview.png" "file://$OUT" >/dev/null 2>&1
  echo "$(dirname "$P")/preview.png"
else
  open -a "Google Chrome" "$OUT"; echo "$OUT"
fi
