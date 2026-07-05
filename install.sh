#!/usr/bin/env bash
# install.sh — Install assisi-font locally
# Installs the built font files to the system fonts directory
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "Installing assisi-font..."
FONTS_DIR="$HOME/Library/Fonts"
if [[ "$(uname)" != "Darwin" ]]; then
    FONTS_DIR="$HOME/.local/share/fonts"
fi
mkdir -p "$FONTS_DIR"
find "$SCRIPT_DIR/fonts" -name "*.ttf" -o -name "*.otf" -o -name "*.woff2" 2>/dev/null | while read -r font; do
    cp "$font" "$FONTS_DIR/"
    echo "  Installed: $(basename "$font")"
done
echo "Done."
