#!/usr/bin/env python3
"""Validate the single MD mother-prompt catalog and its typed input contracts."""

from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path


SKILL_ROOT = Path(__file__).resolve().parents[1]
LIBRARY = SKILL_ROOT / "references" / "prompt-library"
REQUIRED_METADATA = ("schema_version:", "id:", "title:", "section:", "provenance:", "status:", "output:", "required_inputs:", "variable_policy:")
REQUIRED_HEADINGS = ("# ", "## 用途", "## 输入契约", "## 固定图面结构", "## 完整母提示词", "## 审核规则")
REQUIRED_VISUAL_VARIABLES = ("visual.palette", "visual.typography")
REQUIRED_FIXED_FIELDS = ("output.ratio", "fixed_structure", "palette_roles", "annotation_grammar", "negative_constraints")


def front_matter(text: str) -> str | None:
    match = re.match(r"\A---\n(.*?)\n---\n", text, flags=re.DOTALL)
    return match.group(1) if match else None


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--id", dest="prompt_id")
    args = parser.parse_args()
    catalog = LIBRARY / "catalog.psv"
    with catalog.open("r", encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle, delimiter="|"))
    expected_columns = {"prompt_id", "section", "category_name", "ratio", "prompt_file", "provenance", "status", "reference_images"}
    if not rows or not expected_columns.issubset(rows[0]):
        print("Catalog validation failed: missing required columns or rows.")
        return 1
    if args.prompt_id:
        rows = [row for row in rows if row["prompt_id"] == args.prompt_id]
        if not rows:
            print(f"Unknown mother-prompt ID: {args.prompt_id}")
            return 1
    errors: list[str] = []
    ids: set[str] = set()
    for row in rows:
        prompt_id = row["prompt_id"]
        if prompt_id in ids:
            errors.append(f"duplicate catalog ID: {prompt_id}")
        ids.add(prompt_id)
        path = LIBRARY / "mothers" / row["prompt_file"]
        if path.suffix != ".md" or not path.is_file():
            errors.append(f"{prompt_id}: missing Markdown mother file: {path}")
            continue
        text = path.read_text(encoding="utf-8")
        for raw_preview in row["reference_images"].split(";"):
            preview_name = Path(raw_preview.strip()).name
            if preview_name and not (LIBRARY / "preview_images" / preview_name).is_file():
                errors.append(f"{prompt_id}: catalog references missing bundled preview image: {preview_name}")
        front = front_matter(text)
        if front is None:
            errors.append(f"{prompt_id}: missing YAML front matter")
            continue
        for key in REQUIRED_METADATA:
            if key not in front:
                errors.append(f"{prompt_id}: missing YAML field {key}")
        for heading in REQUIRED_HEADINGS:
            if heading not in text:
                errors.append(f"{prompt_id}: missing Markdown section {heading}")
        id_match = re.search(r"^id:\s*([^\n]+)", front, re.MULTILINE)
        if not id_match or id_match.group(1).strip().strip('"') != prompt_id:
            errors.append(f"{prompt_id}: YAML id does not match catalog")
        if "evidence:" not in front and "source:" not in front and prompt_id not in {"META01", "META02"}:
            errors.append(f"{prompt_id}: input contract has no evidence/source field")
        for variable in REQUIRED_VISUAL_VARIABLES:
            if variable not in front:
                errors.append(f"{prompt_id}: visual variable is not declared: {variable}")
            if "{{" + variable + "}}" not in text:
                errors.append(f"{prompt_id}: complete mother prompt does not bind: {variable}")
        for field in REQUIRED_FIXED_FIELDS:
            if field not in front:
                errors.append(f"{prompt_id}: fixed structural field is not protected: {field}")
        for preview_name in re.findall(r"([^/;\"'\[\]\n]+\.(?:png|jpe?g|webp))", front, flags=re.IGNORECASE):
            preview_name = preview_name.strip().lstrip("- ")
            if "preview_images" in preview_name:
                preview_name = preview_name.split("preview_images/", 1)[-1]
            preview_path = LIBRARY / "preview_images" / preview_name
            if not preview_path.is_file():
                errors.append(f"{prompt_id}: missing bundled preview image: {preview_name}")
    if errors:
        print("Catalog validation failed:\n" + "\n".join(f"- {x}" for x in errors))
        return 1
    print(f"Validated {len(rows)} unified Markdown mother-prompt catalog entries.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
