#!/data/data/com.termux/files/usr/bin/bash
set -e

echo "=== SUREYA GLOBAL AUTO PRESENTER ==="

python presenter.py

VIDEO="$HOME/sureya_ai/exports/SUREYA_GLOBAL_MONETIZATION_TRAINING.mp4"

if [ ! -s "$VIDEO" ]; then
  echo "ERROR: Video was not created."
  exit 1
fi

if command -v termux-setup-storage >/dev/null; then
  mkdir -p "$HOME/storage/shared/Movies"
  cp "$VIDEO" "$HOME/storage/shared/Movies/"
fi

echo "=================================="
echo "VIDEO CREATED AND COPIED"
echo "$VIDEO"
echo "=================================="
