# Reverse a reference image into a mother prompt

Use this workflow when the user uploads a target reference image and asks to reverse-engineer, save, or reuse its prompt structure.

## 1. Register the image as context

Place or preserve the source image under `项目文件/04_生成参考图/`. Add it to `.agent/项目上下文.md` with its intended use. Never treat the reference image as an untracked chat attachment.

## 2. Extract structure before wording

Inspect and record the diagram purpose, ratio, composition, visual centre, reading order, layers, drawing/model language, annotation grammar, palette roles, negative constraints, information density, whitespace ratio, element count, relative scale, relative position, bilingual text treatment, and the complete set of small icons, callouts, arrows, legends and connectors. The candidate must reproduce the reference image's graphic effect as closely as possible, not merely summarize its style. Separate transferable structure from source-project facts and uncertain details.

## 3. Derive a typed variable contract

Keep composition, hierarchy, line language, diagram grammar, palette roles and annotation logic fixed. Variables are not broad labels such as “analysis points”. Derive only the smallest reusable inputs the image needs, then state their type, whether required, item schema, evidence requirement and allowed graphic role.

- Source geometry is an `inputs.*` image/document field and states what may not be invented.
- Repeated callouts are a typed list (`analysis.evidence_items`, `diagram.annotation_items`, `diagram.relationship_items`, or `analysis.scenario_items`); every item has a short label, target, graphic role and evidence/source.
- Titles, bilingual labels, dates, places and quantities are separate scalar/object fields only when genuinely variable. Every reusable mother exposes `visual.palette` and `visual.typography`, but they may change only literal colors and text styling within the fixed visual roles.
- Never make ratio, composition, visual anchors, palette roles, annotation grammar or negative constraints into variables.
- Missing project evidence never licenses invented facts. Preserve the reference image's visual layer and graphic role; bind its project-specific content to a variable, use a clearly labelled hypothesis, or leave the content slot empty while keeping the layer's position and density. Do not silently delete a key visual layer merely because its project content is unknown.

## 4. Create a candidate

Write one candidate Markdown file under `.agent/提示词库/候选母版/` using this structure:

```markdown
---
schema_version: "1.0"
id: CANDIDATE-<short-name>
title: "<母版名称>"
section: "<分类>"
tags: ["<标签>"]
provenance: user
status: candidate
source:
  reference_images: ["项目文件/04_生成参考图/<文件名>"]
output:
  type: "<图面类型>"
  ratio: "<比例>"
required_inputs:
  - id: inputs.primary_evidence
    type: image_or_document
    required: true
    rule: "<几何与事实边界>"
  - id: diagram.annotation_items
    type: list
    required: true
    min_items: 3
    item_schema:
      label_zh: 图上短标签
      target_area: 对应空间或图像区域
      graphic_role: 定位/连线/图例等
      evidence: 资料或可见依据
optional_inputs: []
variable_policy:
  allowed: [project.title, diagram.title, inputs.*, analysis.*, design.*, visual.palette, visual.typography]
  forbidden: [output.ratio, fixed_structure, palette_roles, annotation_grammar, negative_constraints]
---

# <ID>｜<母版名称>
## 用途
## 输入契约
## 固定图面结构
## 完整母提示词
## 审核规则
```

The complete mother prompt must name the same `{{variables}}` declared in YAML and be directly reusable after binding them. It must be a natural-language image-generation prompt, not a keyword list or a summary. It must explicitly preserve the reference's ratio, 1:1 graphic effect, information density, whitespace ratio, element count, relative scale and placement, bilingual text treatment, label hierarchy, small graphic details, connection logic and negative constraints. It must instruct the model to stop for missing required evidence. Do not copy source-project facts into fixed structure.

Before saving the candidate, run this visual-fidelity checklist:

- Can every major and minor graphic element in the reference be located in the candidate prompt?
- Are the visual centre, margins, whitespace, scale relationships and information density stated?
- Are label count, language, hierarchy, placement, arrows, legends and connector grammar stated?
- Is the result directly copyable into the image model without another interpretation step?
- Are uncertain facts separated from fixed visual structure without deleting the corresponding visual layer?

## 5. Check for duplication

Search the unified catalog by diagram type, composition, purpose and input contract. If an existing mother already provides the same structure, keep the new item as a visual variant or merge only genuinely new constraints.

## 6. Promote only on request

When the user explicitly asks to save the candidate as a reusable mother prompt:

1. Assign a readable `USER-` ID.
2. Copy the candidate into `references/prompt-library/mothers/`.
3. Add one row to `references/prompt-library/catalog.psv` with `provenance=user`.
4. Change its status from `candidate` to `official`.

Do not create prompt versions. Update the same user mother prompt when the user requests a correction.
The promoted file, catalog row and any preview image are stored inside this Skill. Do not register a path in a workspace knowledge base or require that external source to remain available.
