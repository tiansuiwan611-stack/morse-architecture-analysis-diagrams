---
name: morse-architecture-analysis-diagrams
description: 摩斯建筑分析图 Skill：先收集建筑、城市设计、景观或空间分析项目的任务书、区位与场地资料、图纸、截图和参考图，再按可追溯的母版生成分析图提示词。用于项目首次启动或持续推进、上传任务书/总图/卫星图/模型截图/参考图、请求前期分析图或提示词、反推参考图为可复用母版，或维护项目视觉偏好时。首次使用且尚未提供项目资料时，先发送资料上传引导，不生成内容。
---

# 摩斯建筑分析图 Skill

Build project-specific architectural analysis-diagram prompts from persistent project context and reusable mother prompts. Keep the user-facing project area clean while storing AI working state in `.agent/`.

The skill is self-contained. Use only the catalog, mother prompts, and preview images under `references/prompt-library/`; never look for a workspace prompt library or another local prompt source.

## Resolve bundled resources before using the workflow

Treat the directory containing this `SKILL.md` as `SKILL_ROOT`. Resolve every relative reference in this file from `SKILL_ROOT`, never from the project root, the current working directory, or a user's project files.

Before initializing or routing any project, verify these bundled paths under `SKILL_ROOT`:

- `references/prompt-library/catalog.psv`
- `references/prompt-library/mothers/`
- `references/prompt-library/preview_images/`

If any required path is missing, stop and report the exact resolved `SKILL_ROOT` and the missing paths as an incomplete Skill installation. Do not substitute a project-level `references/` directory or treat project files such as CT01/CT02/SF02/SF03 as the bundled mother library.

## 首次使用：先收资料，不生成

若用户第一次调用本 Skill，且当前对话和项目目录中没有可读取的项目材料，立即发送下列引导，并等待用户上传；不要初始化空项目、检索母版或生成图像：

```text
先把项目资料发给我，我会先建立分析边界，再只用匹配的母版出图。

优先上传：
1. 任务书／设计要求（必需）
2. 场地区位图、卫星图、总图或红线范围（至少一项）
3. 已有图纸、模型截图、现状照片或汇报页（有则上传）
4. 想靠近的分析图参考图（有则上传）

也请补一句：这轮想分析什么，例如区位、历史、人群、交通、生态或界面。资料到位后，我会先告诉你哪些图有精确母版可用；没有母版的内容不会硬生成。
```

把用户随后上传的所有材料视作项目上下文。任务书和区位/场地信息是开始生成的最低门槛；若缺其中任一项，只请求缺失项，不生成。

## Choose the workflow

- For a new project, initialize the default project structure with `scripts/init_project.py`, then follow [project-workflow.md](references/project-workflow.md).
- For an existing project, inspect its `CLAUDE.md`, refresh its context from all files under `项目文件/`, then follow [project-workflow.md](references/project-workflow.md).
- For an uploaded target reference image that should become a reusable template, follow [reverse-workflow.md](references/reverse-workflow.md).
- For folder meanings and write boundaries, read [project-layout.md](references/project-layout.md).
- For the exact boundary between project visual settings and fixed mother-prompt structure, read [visual-master.md](references/visual-master.md).

## Execute the core loop

1. Locate or initialize the project root.
2. Treat every brief, explanatory text, terrain or site image, drawing, model screenshot, and generation reference image as project context.
3. Refresh `.agent/项目上下文.md`; separate source facts, user decisions, visual evidence, reasonable inference, and missing information.
4. Read `.agent/项目偏好.md`; use only current, explicit palette and typography preferences from its visual-master section.
5. Search the single mother-prompt catalog and resolve one exact ID to an existing Markdown file. Read its YAML input contract and full prompt before drafting. If no exact source exists, report the gap and do not generate.
6. Write a mother-prompt adaptation contract: fixed structure, allowed variables, project substitutions, and forbidden changes. Preserve every fixed item.
7. Save the exact execution prompt and source record before generating. Generate only after the record is complete.
8. Compare the image against the adaptation contract. Save only a passing image to `最终成果/结果图/`; overwrite `.agent/当前任务.md` with the current state.

## Apply write rules

- Treat `references/prompt-library/mothers/` as one unified library. `provenance` records whether an item is built-in or user-added; it does not create a separate retrieval path.
- Save a reverse-engineered prompt to `.agent/提示词库/候选母版/` first.
- Promote a candidate into `references/prompt-library/mothers/` only when the user explicitly asks to save it as a reusable mother prompt, then register it in the same `catalog.psv`.
- Never overwrite a mother prompt with a project-specific prompt.
- Never invent a mother-prompt ID, path, or source claim. A similar topic is not an eligible source.
- Do not use a nearest-template fallback. If purpose, required input, core composition, or hard constraints do not all match, stop and report that the library has no eligible mother prompt.
- Replace only variables declared in the mother file’s YAML contract. `visual.palette` may replace literal color values while preserving the mother prompt's color roles; `visual.typography` may replace text styling while preserving text hierarchy, content, count and placement. Each analysis item must use the item schema and carry a source/evidence field; project facts, labels, dates, locations, and quantitative values are not free-form substitutions. Do not replace the mother prompt's ratio, reading order, composition skeleton, visual anchor, main element categories, line language, layer relationships, annotation grammar, label placement or negative constraints.
- Persist each accepted image's mother ID/path, adaptation contract, exact execution prompt, result filename, and structure check in `最终成果/生成记录.md` and `最终成果/最终提示词.md`.
- Maintain only one project memory file: `.agent/项目偏好.md`.
- Store only stable palette and typography preferences, not conversation summaries or inferred layout rules. Replace obsolete preferences instead of appending versions.
- Let explicit current instructions override stored preferences. Never let preferences override project facts, source-image geometry, or task-book constraints.
- Keep temporary work in `.agent/tmp/` and clear it after the deliverable is accepted.

## Preserve the user-facing experience

- Show users only project files, final prompts, and final images unless they request internal details.
- Avoid exposing internal hashes, routing logs, test records, or version numbers in normal delivery. Mother sources remain available in the project record for audit.
- Ask only for missing information that would materially change the diagram. Otherwise proceed with clearly labeled assumptions.
