#!/usr/bin/env python3
"""Create or validate the minimal project workspace used by this skill."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


DIRECTORIES = (
    "项目文件/01_任务书与说明",
    "项目文件/02_场地与地形",
    "项目文件/03_模型与图纸",
    "项目文件/04_生成参考图",
    "最终成果/结果图",
    ".agent/提示词库/候选母版",
    ".agent/tmp",
)

FILES = {
    "CLAUDE.md": """# 建筑分析图项目规则

## 目录边界

- `项目文件/` 和 `最终成果/` 是人看区。
- `.agent/` 是 AI 看区，不向用户展示内部工作文件，除非用户明确要求。
- 所有任务书、说明文本、场地地形图、模型截图、设计图纸和生成参考图都属于项目上下文。

## 工作规则

- 每次任务开始先刷新 `.agent/项目上下文.md`。
- 项目偏好只写入 `.agent/项目偏好.md`，不创建分轮次记忆。
- 母提示词原文不得被项目化提示词覆盖。
- 视觉母版只控制配色值和文字风格；版面、构图、线条、图层、标注与其他内容要素严格服从母提示词。
- `最终成果/` 只保留当前接受的最终提示词和结果图。
- 临时文件放 `.agent/tmp/`，完成后清理。
- 中文文件使用 UTF-8，无 BOM。
""",
    "最终成果/最终提示词.md": """# 最终提示词

> 每张当前接受的结果图必须保留实际发送给图像模型的完整提示词，不得仅保存摘要。
""",
    "最终成果/生成记录.md": """# 生成记录

> 每张当前接受的结果图必须记录母版 ID、母版文件、选择理由、固定结构、允许变量、项目化替换、禁止改动和结构验收。
""",
    ".agent/项目上下文.md": """# 项目上下文

## 项目身份与当前阶段

## 任务书与硬性约束

## 场地、地形与周边事实

## 设计方案与模型图纸

## 当前参考图与目标效果

## 用户已经确认的设计判断

## 合理推断

## 缺失但会影响结果的信息

## 文件清单
""",
    ".agent/项目偏好.md": """# 项目偏好

## 视觉母版

### 配色

> 只记录色值以及它们对应的既有配色角色，不改变母提示词规定的角色分工。

### 文字风格

> 只记录字体气质、字重与文字处理偏好，不改变母提示词规定的文字内容、层级、数量和位置。

## 明确避免

## 仍待确认
""",
    ".agent/当前任务.md": """# 当前任务

- 状态：尚未开始
""",
}


def write_new_file(path: Path, content: str) -> None:
    if not path.exists():
        path.write_text(content, encoding="utf-8", newline="\n")


def initialize(root: Path) -> None:
    root.mkdir(parents=True, exist_ok=True)
    write_new_file(root / "CLAUDE.md", FILES["CLAUDE.md"])
    for relative in DIRECTORIES:
        (root / relative).mkdir(parents=True, exist_ok=True)
    for relative, content in FILES.items():
        if relative != "CLAUDE.md":
            write_new_file(root / relative, content)


def check(root: Path) -> list[str]:
    missing: list[str] = []
    for relative in DIRECTORIES:
        if not (root / relative).is_dir():
            missing.append(f"directory:{relative}")
    for relative in FILES:
        if not (root / relative).is_file():
            missing.append(f"file:{relative}")
    return missing


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--path", required=True, help="Absolute project directory")
    parser.add_argument("--check", action="store_true", help="Validate without writing")
    args = parser.parse_args()

    requested_root = Path(args.path).expanduser()
    if not requested_root.is_absolute():
        print("Project path must be absolute.", file=sys.stderr)
        return 2
    root = requested_root.resolve()

    if not args.check:
        initialize(root)

    missing = check(root)
    if missing:
        print("Project structure is incomplete:")
        for item in missing:
            print(f"- {item}")
        return 1

    print(f"Project structure is valid: {root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
