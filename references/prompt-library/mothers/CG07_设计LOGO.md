---
schema_version: "1.0"
id: CG07
title: "设计LOGO"
section: "概念生成与策略推演"
tags:
  - "CG"
  - "设计LOGO"
provenance: builtin
status: official
source:
  feishu_doc: "https://yvi5how7bqt.feishu.cn/docx/SvScdY8TUoAsZZxi3pLczkYmn1b#L5tSd5K04otrHhxOFJUcbYFQnLc"
  reference_images:
    - preview_images/CG07_设计LOGO_preview_01.png
    - preview_images/CG07_设计LOGO_preview_02.png
output:
  type: "设计LOGO"
  ratio: "1:1"
required_inputs:
  - id: design.drivers
    type: list
    required: true
    min_items: 3
    item_schema: {name: 要素名, source: 任务书或分析依据, intended_effect: 希望表达的影响}
    rule: 只使用已确认的设计输入，不把未形成的建筑方案当作既定事实。
optional_inputs:
  - id: inputs.visual_references
    type: image_list
    purpose: 用户提供的氛围或表达参考。
variable_policy:
  allowed:
    - project.title
    - diagram.title
    - inputs.*
    - analysis.*
    - design.*
    - visual.palette
    - visual.typography
  forbidden:
    - output.ratio
    - fixed_structure
    - palette_roles
    - annotation_grammar
    - negative_constraints
---

# CG07｜设计LOGO

## 用途

将已提供、可追溯的项目证据转译为“设计LOGO”图解。该母版不替代调研、测绘、模拟或方案设计。

## 输入契约

概念是项目输入的提炼，不得借图像模型虚构项目背景或完成方案。

所有可变内容均通过上方 YAML 中定义的变量传入。若某字段未提供，先标记为缺失或删除相应图层；不得用看似合理的内容填补。

## 固定图面结构

- 输出比例、阅读顺序、主元素类别、图层关系、标注语法、配色角色与否定约束以“完整母提示词”为准。
- 项目化时只替换变量，不得借变量改写上述固定结构。

## 完整母提示词

在执行下列原始母版前，先绑定 `{project.title}`、YAML 中的必填证据和对应条目。凡原文提到“上传图”“分析要点”“项目资料”之处，均只能引用已绑定变量；不满足输入契约时停止生成并报告缺失项。

请基于上传的建筑参考图，生成一个现代、极简、黑白的建筑品牌 LOGO。这个 LOGO 需要从建筑本身提取最有识别性的视觉特征，例如体量轮廓、屋顶线条、立面节奏、入口开口、结构网格、庭院关系、层次错动或空间切割关系，并将这些建筑特征转译为一个简洁、有辨识度、适合品牌使用的几何图形符号。图形必须遵循类似 Adobe Illustrator 的矢量制图逻辑进行构成，整体建立在清晰的几何约束之上，使用规整的圆、矩形、直线、标准弧线、90 度或 45 度转折、统一的线宽、精准的对齐关系、平衡的比例和明确的留白系统，体现严格的网格感与几何秩序。  最终结果应是一个纯平面的 LOGO 图形，而不是建筑插画、建筑效果图、海报或品牌展示样机。画面只保留单独的 LOGO 图形，居中放置在纯白背景上，整体仅使用黑白两色，不使用渐变、阴影、纹理、材质、透视、三维体积感、复杂装饰或手绘笔触。图形风格应当现代、克制、专业、清晰，具有较强的品牌识别性与可缩放性，适合用于建筑事务所、项目标识、作品集封面、网站头像、名片和导视系统。需要保留建筑形象的核心特征，但必须高度提炼和抽象，确保其首先是一个成熟的现代 LOGO，而不是对建筑外观的直接描摹。不要添加任何文字、字母、标题、口号、UI 元素、人物、树木、天空、场景背景或其他无关内容。  附加限制： 比例为 1:1 方形画幅；黑白单色；平面矢量风格；无文字；无样机；无透视；符合现代 LOGO 审美。

## 项目视觉母版覆盖

- 配色输入：`{{visual.palette}}`。只替换既有配色角色的具体色值，不改变角色分工、信息语义或图层关系；具有规范、危险、水体、交通等事实含义的颜色优先保持准确。
- 文字风格输入：`{{visual.typography}}`。只替换字体气质、字体族、允许的字重与文字色，不改变文字内容、层级、数量、位置或标注语法。
- 除以上两类替换外，构图、版式、阅读顺序、线条语言、线宽与线型、元素与图层、引线逻辑和负面约束必须严格执行本母提示词。
## 审核规则

- 必填变量齐全，且每条分析/标注/关系均有证据来源。
- 图面仅表现输入支持的事实、清晰标注的推断或明确假设。
- 输出比例与固定结构一致；没有用项目变量偷换构图、图层或表达语法。
