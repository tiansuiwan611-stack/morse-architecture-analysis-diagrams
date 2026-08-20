#!/usr/bin/env python3
"""Quick structural check for the installed analysis-diagram skill."""

from __future__ import annotations

import csv
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LIBRARY = ROOT / "references" / "prompt-library"
required = [
    ROOT / "SKILL.md",
    ROOT / "references" / "project-workflow.md",
    ROOT / "references" / "reverse-workflow.md",
    ROOT / "references" / "visual-master.md",
    LIBRARY / "catalog.psv",
]


def _read_text_checked(path: Path) -> str:
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError(f"{path}: invalid UTF-8 text") from exc
    if "\x00" in text:
        raise ValueError(f"{path}: contains NUL bytes")
    return text


def main() -> int:
    missing = [str(path) for path in required if not path.is_file()]
    preview_dir = LIBRARY / "preview_images"
    mothers_dir = LIBRARY / "mothers"
    if not preview_dir.is_dir():
        missing.append(str(preview_dir))
    if not mothers_dir.is_dir():
        missing.append(str(mothers_dir))
    if missing:
        print("Skill bundle incomplete. Resolve paths relative to:")
        print(f"- SKILL_ROOT: {ROOT}")
        print("Missing required resources:")
        print("\n".join(f"- {path}" for path in missing))
        return 1

    try:
        for path in required:
            _read_text_checked(path)
        catalog_rows = list(csv.DictReader((LIBRARY / "catalog.psv").open("r", encoding="utf-8", newline=""), delimiter="|"))
        for row in catalog_rows:
            _read_text_checked(mothers_dir / row["prompt_file"])
    except (OSError, KeyError, ValueError) as exc:
        print(f"Bundled resource validation failed: {exc}")
        return 1

    command = [sys.executable, str(ROOT / "scripts" / "validate_mother_catalog.py")]
    return subprocess.run(command, check=False).returncode


if __name__ == "__main__":
    raise SystemExit(main())
