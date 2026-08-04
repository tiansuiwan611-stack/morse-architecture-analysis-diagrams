# Project prompt workflow

## 1. Collect context

Inspect every supported file under `项目文件/`. Update `.agent/项目上下文.md` using the existing section headings. Cite source filenames beside consequential facts; keep facts, inferences and missing information separate.

Read `.agent/项目偏好.md`. Use only explicit, stable palette and typography preferences. Do not infer composition, layout or line-style preferences from it. Apply [visual-master.md](visual-master.md) as the boundary contract.

## 2. Route an eligible mother prompt

Search `references/prompt-library/catalog.psv`. Resolve the selected row to `references/prompt-library/mothers/<prompt_file>` and read its YAML input contract and Markdown body.

A mother prompt is eligible only when all four checks pass:

1. It answers the same analysis judgment.
2. It accepts the available evidence type.
3. Its core composition, reading order and main element categories match the requested diagram.
4. Its fixed structure does not conflict with project hard constraints.

Topic similarity alone is not enough. Do not use a nearest-template fallback. If no row passes all checks, write the gap and rejected candidates to `.agent/当前任务.md`, tell the user that no eligible mother prompt exists, and do not generate.

Read one eligible primary mother and at most two alternatives. Run `scripts/validate_mother_catalog.py --id <ID>` before generation. Bind every required YAML variable, including evidence fields in each item schema, before generation.

## 3. Write the adaptation contract before generating

For every proposed image, create one entry in `最终成果/生成记录.md` before generation:

```markdown
## <结果图文件名>
- 母版 ID：
- 母版文件：
- 选择理由：
- 结果图文件：

### 固定结构（不得改动）
### 允许替换变量
### 本次项目化替换
### 禁止改动
### 结构验收清单
```

Fixed structure includes ratio, reading order, composition skeleton, visual anchor, main element categories, line language, line weights and styles, layer relationships, annotation grammar, label count and placement, palette roles and explicit prohibitions. Only fields declared by the selected mother’s YAML contract are variable. `visual.palette` changes literal colors assigned to existing roles; `visual.typography` changes font family, weight and permitted text treatment. Neither field creates permission to change structure. Every analytical conclusion, historical fact, scenario or graphic annotation keeps its contract-required evidence/source field.

If a change alters fixed structure, stop and report that the selected mother prompt is ineligible. Do not silently reinterpret it as a project variable.

## 4. Assemble and save the exact execution prompt

Use this precedence:

1. Task-book facts and uploaded source geometry.
2. Explicit current user instructions.
3. Fixed mother-prompt structure.
4. Bound project variables and approved palette/typography settings.

Copy the full, verbatim prompt actually sent to the image model into the matching entry in `最终成果/最终提示词.md` before generation. Do not replace it with a summary.

For historical, cultural, policy or factual diagrams, research public primary or authoritative sources first. Inject source-backed events, dates and relationships into the prompt. The image model may visualize these facts, but may not become the source of new facts.

## 5. Generate, inspect and accept

Inspect the generated image against the contract. Mark every fixed item pass/fail in `生成记录.md`.

- If any fixed item fails, do not save it to `最终成果/结果图/`; revise only variables or stop if the required change would alter fixed structure.
- If all items pass, save the image with a human-readable filename in `最终成果/结果图/`.

Keep only accepted images and their current records. `.agent/当前任务.md` may hold transient routing notes, but never the only copy of accepted-image provenance.
