# Project layout

Use this exact default structure:

```text
<项目名称>/
├── CLAUDE.md
├── 项目文件/
│   ├── 01_任务书与说明/
│   ├── 02_场地与地形/
│   ├── 03_模型与图纸/
│   └── 04_生成参考图/
├── 最终成果/
│   ├── 结果图/
│   ├── 最终提示词.md
│   └── 生成记录.md
└── .agent/
    ├── 项目上下文.md
    ├── 项目偏好.md
    ├── 当前任务.md
    ├── 提示词库/
    │   └── 候选母版/
    └── tmp/
```

## Human-facing area

- `项目文件/` contains all durable project inputs. Keep the original files and use human-readable names.
- `01_任务书与说明/` stores task books, requirements, policies, design descriptions, and user notes.
- `02_场地与地形/` stores terrain maps, site maps, satellite images, red-line drawings, and site photographs.
- `03_模型与图纸/` stores model screenshots, plans, sections, diagrams, and other design-state inputs used for generation.
- `04_生成参考图/` stores target style or composition references used for a specific or recurring image task.
- `最终成果/结果图/` contains accepted result images only.
- `最终成果/最终提示词.md` contains the full verbatim execution prompt for every current accepted image, grouped by result filename.
- `最终成果/生成记录.md` contains the matching mother source, adaptation contract, and fixed-structure acceptance check. It is the durable audit record; do not use `.agent/当前任务.md` as its replacement.

## AI-only area

- `.agent/项目上下文.md` is the single current context summary and asset index.
- `.agent/项目偏好.md` is the only persistent project memory file. Its visual-master section contains only palette values and typography style; it does not store layout, composition, line, layer or annotation rules.
- `.agent/当前任务.md` is overwritten for each active task and may contain only transient routing notes.
- `.agent/提示词库/候选母版/` stores prompts reverse-engineered from project reference images before promotion.
- `.agent/tmp/` stores disposable intermediate work and must be cleaned after acceptance.

Do not create additional history, diagnosis, memory, or prompt-version folders for the MVP.

## Initialize or check

```powershell
python <skill-dir>\scripts\init_project.py --path <absolute-project-path>
python <skill-dir>\scripts\init_project.py --path <absolute-project-path> --check
```
