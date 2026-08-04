#!/usr/bin/env python3
"""Explicitly import an external prompt library into this self-contained skill."""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", required=True, help="One-time import source containing catalog.psv and mothers/*.md")
    parser.add_argument(
        "--target",
        default=str(Path(__file__).resolve().parents[1] / "references" / "prompt-library"),
        help="Skill prompt-library directory",
    )
    parser.add_argument(
        "--confirm-replace",
        action="store_true",
        help="Confirm replacing the skill's authoritative internal catalog and mother prompts",
    )
    args = parser.parse_args()
    if not args.confirm_replace:
        raise SystemExit(
            "Import would replace the skill's authoritative internal prompt library. "
            "Re-run with --confirm-replace only when the user explicitly requested this migration."
        )
    source = Path(args.source).expanduser().resolve()
    target = Path(args.target).expanduser().resolve()
    catalog = source / "catalog.psv"
    mothers = source / "mothers"
    if not catalog.is_file() or not mothers.is_dir():
        raise SystemExit("Source must contain catalog.psv and mothers/.")

    target.mkdir(parents=True, exist_ok=True)
    shutil.copy2(catalog, target / "catalog.psv")
    target_mothers = target / "mothers"
    if target_mothers.exists():
        shutil.rmtree(target_mothers)
    shutil.copytree(mothers, target_mothers)
    source_previews = source / "preview_images"
    target_previews = target / "preview_images"
    if target_previews.exists():
        shutil.rmtree(target_previews)
    if source_previews.is_dir():
        shutil.copytree(source_previews, target_previews)
    else:
        target_previews.mkdir()
    print(
        f"Imported {len(list(target_mothers.glob('*.md')))} Markdown mother prompts into {target}. "
        "The imported internal copy is now authoritative and has no runtime dependency on the source."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
