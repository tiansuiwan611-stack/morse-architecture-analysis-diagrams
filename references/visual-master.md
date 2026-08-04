# Project visual master boundary

The project visual master is a narrow substitution layer shared by a project's diagrams. It contains only palette values and typography style. The selected mother prompt still owns every structural and graphic decision.

## Allowed substitutions

- `visual.palette`: literal color values mapped onto the mother prompt's existing roles, such as background, base drawing, primary accent, secondary accent and text.
- `visual.typography`: font family or visual character, permitted weights, case treatment and text color within the mother prompt's existing hierarchy.

Store the current values in `.agent/项目偏好.md`. Use a value only when the user has explicitly confirmed it or when it is copied from uploaded project identity material. Do not infer a permanent project preference from one generated image.

## Fixed by the mother prompt

The visual master never changes output ratio, composition, layout, reading order, visual anchors, element categories, element count or placement, line language, line weights or styles, layers, annotation grammar, leader-line logic, text content or hierarchy, palette roles, or negative constraints.

A color role is structural even when its literal color is variable. For example, the visual master may change the primary accent from red to blue; it may not decide that all base drawings become the accent layer. Regulatory, hazard, water, traffic or other semantically fixed colors remain unchanged when changing them would distort factual meaning.

## Conflict order

1. Project facts, source geometry and semantically required colors.
2. Explicit current user instructions.
3. Mother-prompt fixed structure and visual roles.
4. Project `visual.palette` and `visual.typography` values.

If a requested visual change crosses this boundary, select another eligible mother prompt or report the conflict. Do not silently rewrite the mother prompt.
