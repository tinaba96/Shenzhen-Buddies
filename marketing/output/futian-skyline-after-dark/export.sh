#!/bin/sh
# Export the Instagram feed image (1080x1350 PNG) from 01-feed-instagram.html.
# Usage: sh export.sh
# Output: /Users/takahiroinaba/Downloads/ig-skyline-after-dark.png

set -e

HTML="/Users/takahiroinaba/src/github/tinaba96/Shenzhen-Buddies/marketing/output/futian-skyline-after-dark/01-feed-instagram.html"
OUT="/Users/takahiroinaba/Downloads/ig-skyline-after-dark.png"

CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
EDGE="/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"

if [ -x "$CHROME" ]; then
  BROWSER="$CHROME"
elif [ -x "$EDGE" ]; then
  BROWSER="$EDGE"
else
  BROWSER=""
fi

if [ -n "$BROWSER" ]; then
  "$BROWSER" \
    --headless \
    --disable-gpu \
    --hide-scrollbars \
    --force-device-scale-factor=1 \
    --window-size=1080,1350 \
    --virtual-time-budget=8000 \
    --screenshot="$OUT" \
    "file://$HTML"
else
  # Fallback: Playwright CLI (downloads Chromium on first run).
  npx -y playwright install chromium >/dev/null 2>&1 || true
  npx -y playwright screenshot \
    --viewport-size="1080,1350" \
    --wait-for-timeout=3000 \
    "file://$HTML" "$OUT"
fi

echo "Saved: $OUT"
