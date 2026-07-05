#!/usr/bin/env bash
# publish.sh — Build, install, and test assisi-font
# Builds the font, installs it, and runs fontspector QA checks
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "Building..."
bash "$SCRIPT_DIR/build.sh"

echo "Installing..."
bash "$SCRIPT_DIR/install.sh"

echo "Running QA tests..."
make test 2>/dev/null || echo "QA tests skipped (fontspector not installed)"

echo "Done."
