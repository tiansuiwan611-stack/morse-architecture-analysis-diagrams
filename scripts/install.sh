#!/usr/bin/env bash
set -euo pipefail

SOURCE_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TARGET_ROOT="${1:-${CODEX_HOME:-$HOME/.codex}/skills}"
DESTINATION="$TARGET_ROOT/morse-architecture-analysis-diagrams"

mkdir -p "$DESTINATION"
for item in SKILL.md CLAUDE.md agents references scripts; do
  cp -R "$SOURCE_ROOT/$item" "$DESTINATION/"
done
rm -f "$DESTINATION/scripts/install.ps1" "$DESTINATION/scripts/install.sh"
echo "Installed to $DESTINATION"
