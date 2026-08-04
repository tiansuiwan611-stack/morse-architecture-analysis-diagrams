#!/usr/bin/env python3
"""Quick structural check for the installed analysis-diagram skill."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
required = [
    ROOT / "SKILL.md",
    ROOT / "references" / "project-workflow.md",
    ROOT / "references" / "reverse-workflow.md",
    ROOT / "references" / "visual-master.md",
    ROOT / "references" / "prompt-library" / "catalog.psv",
]


def main() -> int:
    missing = [str(path) for path in required if not path.is_file()]
    if missing:
        print("Missing required files:\n- " + "\n- ".join(missing))
        return 1
    preview_dir = ROOT / "references" / "prompt-library" / "preview_images"
    if not preview_dir.is_dir():
        print(f"Missing bundled preview-image directory: {preview_dir}")
        return 1
    command = [sys.executable, str(ROOT / "scripts" / "validate_mother_catalog.py")]
    return subprocess.run(command, check=False).returncode


if __name__ == "__main__":
    raise SystemExit(main())
