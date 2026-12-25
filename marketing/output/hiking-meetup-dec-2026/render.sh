#!/bin/zsh
# usage: render.sh [files.html...]  → PNG @2x in ./png  (…-story.html renders 1080x1920)
cd "$(dirname "$0")"; mkdir -p png
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
for f in ${@:-0*.html}; do n=${f:r}; H=1080; [[ $n == *-story ]] && H=1920
  "$CH" --headless=new --disable-gpu --hide-scrollbars --allow-file-access-from-files --force-device-scale-factor=2 --window-size=1080,$H --screenshot="$PWD/png/$n.png" "file://$PWD/$n.html" >/dev/null 2>&1
  echo "$n $(sips -g pixelWidth -g pixelHeight png/$n.png | awk 'NR>1{printf $2" "}')"
done
