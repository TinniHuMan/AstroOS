#!/usr/bin/env bash
set -euo pipefail

PROJECT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
HTML_FILE="$PROJECT_DIR/index.html"
HTML_URL="file://$HTML_FILE"

if [[ ! -f "$HTML_FILE" ]]; then
  printf 'Не знайдено файл інтерфейсу: %s\n' "$HTML_FILE" >&2
  exit 1
fi

if command -v chromium >/dev/null 2>&1; then
  exec chromium --app="$HTML_URL"
elif command -v chromium-browser >/dev/null 2>&1; then
  exec chromium-browser --app="$HTML_URL"
elif command -v google-chrome-stable >/dev/null 2>&1; then
  exec google-chrome-stable --app="$HTML_URL"
elif command -v google-chrome >/dev/null 2>&1; then
  exec google-chrome --app="$HTML_URL"
elif command -v firefox >/dev/null 2>&1; then
  exec firefox --kiosk "$HTML_URL"
elif command -v xdg-open >/dev/null 2>&1; then
  exec xdg-open "$HTML_URL"
else
  printf 'Не знайдено браузер. Встанови Chromium або Firefox.\n' >&2
  exit 1
fi
