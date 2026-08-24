---
schema_version: "1.0"
id: USER-PPTCOVER-01
title: "实体设计要素陈列式项目汇报封面"
section: "项目汇报与表达"
tags:
  - "PPT封面"
  - "实体陈列"
  - "设计要素"
provenance: user
status: official
source:
  origin: "user"
  reference_images:
    - preview_images/实体要素陈列式PPT封面参考.png
output:
  type: "项目汇报PPT首页图"
  ratio: "16:9"
required_inputs:
  - id: project.name
    type: text
    required: true
    rule: 用于封面主信息，不替代正式PPT文字层。
  - id: diagram.title
    type: object
    required: true
    fields: [zh, en]
  - id: design.element_items
    type: list
    required: true
    min_items: 3
    max_items: 6
    item_schema:
      name: 设计要素名
      source: 任务书或已完成分析的依据
      tangible_translation: 可转译的纸张、模型或文具化对象
      graphic_role: 左侧归档物/中央线索/右侧陈列物
  - id: palette.accent_color
    type: text
    required: true
    rule: 仅可作为线绳与局部强调色。
optional_inputs:
  - id: palette.archive_color
    type: text
    purpose: 左侧归档载体色彩；未提供时使用深墨绿。
variable_policy:
  allowed:
    - project.name
    - diagram.title
    - design.element_items
    - palette.accent_color
    - palette.archive_color
    - visual.palette
    - visual.typography
  forbidden:
    - output.ratio
    - fixed_structure
    - palette_roles
    - annotation_grammar
    - negative_constraints
---

# USER-PPTCOVER-01｜实体设计要素陈列式项目汇报封面

## 用途

将任务书标题和已确认的设计输入转译为 16:9 项目汇报首页图；表达设计要素，不展示具体建筑方案。

## 输入契约

每个 `{{design.element_items}}` 都须有任务书或已完成分析作为 `source`，并明确其物件化方式。没有证据的元素不进入画面；不得将未来塔楼、裙房、立面、材料方案或未定设计结论包装成实体物件。

## 固定图面结构

- 暖白或浅米色桌面背景，俯视略偏侧的微缩静物摄影构图，柔和长阴影和浅景深。
- 左侧为一个主归档载体，可见三层标签页；中左为主标题卡。
- 右侧松散陈列 3–6 个项目要素，中央以一根单色细线贯穿，形成视觉路径。
- 标题卡是唯一主要文字信息，保留充足暖白留白。
- 纸张、磨砂卡纸、木质、金属夹、线绳和小型抽象模型组成材质语言；真实但克制。

## 完整母提示词

Create a premium 16:9 architectural or urban-design project presentation cover for `{{project.name}}`. The main title card reads `{{diagram.title.zh}}` with optional small `{{diagram.title.en}}`. Translate the 3–6 typed `{{design.element_items}}` into only their declared `tangible_translation`; each object must communicate a confirmed design input or analysis theme, not a finished building.

Use a warm ivory tabletop, top-down three-quarter miniature still-life photography and generous clean negative space. Place a large `{{palette.archive_color}}` archive folder or drawing case at left with three layered tabs and one crisp mounted title card. Across the centre and right, arrange the design-element objects with folded plan fragments, translucent abstract strips, paper terrain layers, blank dashed-boundary cards, brass clips and neutral note cards as supporting props. A single `{{palette.accent_color}}` thread travels through the objects as the narrative line. Keep a stable left object mass, centre title card and right loose elements reading order.

Use tactile editorial still life, soft daylight, paper and brass textures, subtle depth of field, quiet warm atmosphere. Palette: ivory, warm paper white, muted graphite and light wood/brass; archive and accent colors are the only chromatic accents. Text must be clear and horizontal. Do not include logos, app icons, brands, unrelated text, people, a specific finished building, tower, podium, façade, material proposal, watermark, UI dashboard, neon, cartoon illustration or generic corporate stock-photo styling.

If a required variable or an element `source` is missing, stop and request it; do not invent an object or project fact.

## 项目视觉母版覆盖

- 配色输入：`{{visual.palette}}`。只替换既有配色角色的具体色值，不改变角色分工、信息语义或图层关系；具有规范、危险、水体、交通等事实含义的颜色优先保持准确。
- 文字风格输入：`{{visual.typography}}`。只替换字体气质、字体族、允许的字重与文字色，不改变文字内容、层级、数量、位置或标注语法。
- 除以上两类替换外，构图、版式、阅读顺序、线条语言、线宽与线型、元素与图层、引线逻辑和负面约束必须严格执行本母提示词。
## 审核规则

- 标题、项目名、3–6 个要素及每个要素的来源齐全。
- 每个物件可回指至一个输入要素；无建筑设计成果、立面或材料方案。
- 固定的左—中—右阅读顺序、实体静物语言与 16:9 比例未被变量改变。
