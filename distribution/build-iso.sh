#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
RELENG="/usr/share/archiso/configs/releng"
PROFILE="$ROOT/build/astro-profile"
WORK="$ROOT/build/work"
OUT="$ROOT/out"

if [[ ! -f "$ROOT/native/main.py" ]]; then
  echo "Помилка: не знайдено native/main.py. Запусти скрипт із клонованого AstroOS."
  exit 1
fi

if [[ ! -d "$RELENG" ]]; then
  echo "Встановлюю Archiso..."
  sudo pacman -S --needed archiso
fi

if [[ ! -d "$RELENG" ]]; then
  echo "Помилка: Archiso profile не знайдено: $RELENG"
  exit 1
fi

mkdir -p "$ROOT/build" "$OUT"
rm -rf "$PROFILE"
cp -a "$RELENG" "$PROFILE"

# Add the native desktop and its graphical-session dependencies.
cat "$ROOT/distribution/packages.x86_64" >> "$PROFILE/packages.x86_64"

# Include the current native Astro Desktop in the live image.
mkdir -p "$PROFILE/airootfs/opt/astro-os"
install -m 0644 "$ROOT/native/main.py" "$PROFILE/airootfs/opt/astro-os/main.py"
mkdir -p "$PROFILE/airootfs/etc/skel"
install -m 0755 "$ROOT/distribution/airootfs/etc/skel/.xinitrc" "$PROFILE/airootfs/etc/skel/.xinitrc"

echo
echo "Збираю Astro OS ISO. Це може зайняти певний час..."
sudo mkarchiso -v -w "$WORK" -o "$OUT" "$PROFILE"
sudo chown -R "$(id -un):$(id -gn)" "$OUT"

echo
echo "Готово. ISO-файл(и) знаходяться в: $OUT"
