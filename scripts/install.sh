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
required_resources=(
  "SKILL.md"
  "CLAUDE.md"
  "agents/openai.yaml"
  "references/project-workflow.md"
  "references/reverse-workflow.md"
  "references/visual-master.md"
  "references/prompt-library/catalog.psv"
  "references/prompt-library/mothers"
  "references/prompt-library/preview_images"
)
for item in "${required_resources[@]}"; do
  if [[ ! -e "$DESTINATION/$item" ]]; then
    echo "Skill installation incomplete. Missing bundled resource: $DESTINATION/$item" >&2
    exit 1
  fi
done
if command -v python3 >/dev/null 2>&1; then
  python3 "$DESTINATION/scripts/quick_validate.py" || {
    echo "Skill installation validation failed under $DESTINATION" >&2
    exit 1
  }
elif command -v python >/dev/null 2>&1; then
  python "$DESTINATION/scripts/quick_validate.py" || {
    echo "Skill installation validation failed under $DESTINATION" >&2
    exit 1
  }
fi
echo "Installed and validated at $DESTINATION"
