#!/bin/sh
# Screenshots of a page: screenshot.sh <file or address> <folder> ["JS to run before the screenshot"] ["JS to run after a reload"]
# Writes phone.png and computer.png, measures the content and lists console errors.
# Needs Node 22+ and any Chromium-based browser; installs nothing. If either is missing: exit code 3.
[ $# -ge 2 ] || { echo 'usage: screenshot.sh <file or address> <folder> ["JS"] ["JS after reload"]'; exit 2; }
node -e 'process.exit(process.versions.node.split(".")[0] < 22 ? 1 : 0)' 2>/dev/null ||
  { echo "no Node 22 or newer for screenshots: the look was not checked, say so"; exit 3; }
B="$RIGHTFIRST_BROWSER"
for x in "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" "/Applications/Chromium.app/Contents/MacOS/Chromium" \
  "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge" "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser" \
  "$(command -v google-chrome || command -v chromium || command -v chromium-browser)" \
  "$HOME"/Library/Caches/ms-playwright/chromium*/*/chrome-headless-shell "$HOME"/.cache/ms-playwright/chromium*/*/*headless* \
  "$HOME"/.cache/puppeteer/chrome-headless-shell/*/*/chrome-headless-shell; do
  [ -z "$B" ] && [ -f "$x" ] && [ -x "$x" ] && B="$x"
done
[ -z "$B" ] && { echo "no browser for screenshots: the look was not checked, say so"; exit 3; }
case "$1" in
  http://*|https://*|file:*) U="$1";;
  *) [ -f "$1" ] || { echo "no such file: $1"; exit 2; }; U="file://$(cd "$(dirname "$1")" && pwd)/$(basename "$1")";;
esac
exec node "$(dirname "$0")/screenshot.mjs" "$B" "$U" "$2" "${3:-}" "${4:-}"
