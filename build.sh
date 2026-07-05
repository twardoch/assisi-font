#!/usr/bin/env bash
# build.sh — Build assisi-font
# assisi-font is a font project built with gftools; compiles sources into TTF/variable fonts
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "Building font (via Makefile)..."
make build

echo "Done."
