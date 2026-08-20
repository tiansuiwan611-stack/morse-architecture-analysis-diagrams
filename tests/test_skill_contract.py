from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MOTHERS = ROOT / "references" / "prompt-library" / "mothers"


class SkillContractTests(unittest.TestCase):
    def test_catalog_contracts_validate(self) -> None:
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "validate_mother_catalog.py")],
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_ct10_keeps_collage_grammar(self) -> None:
        text = (MOTHERS / "CT10_历史演变分析.md").read_text(encoding="utf-8")
        for phrase in ("横向历史时间轴拼贴", "核心视觉中心", "横向虚线时间轴"):
            self.assertIn(phrase, text)

    def test_ct06_is_not_a_plan_flow_template(self) -> None:
        text = (MOTHERS / "CT06_交通可达性分析.md").read_text(encoding="utf-8")
        for phrase in ("白模城市轴测", "淡粉色半透明块面", "明亮洋红色"):
            self.assertIn(phrase, text)

    def test_route_cases_document_stop_conditions(self) -> None:
        cases = json.loads((ROOT / "tests" / "route-cases.json").read_text(encoding="utf-8"))
        stopped = [case for case in cases if case["decision"] == "stop"]
        self.assertEqual(len(stopped), 2)
        self.assertTrue(all("reason" in case for case in stopped))

    def test_first_use_requires_project_material_before_generation(self) -> None:
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        for phrase in ("首次使用：先收资料，不生成", "任务书／设计要求（必需）", "场地区位图、卫星图、总图或红线范围", "不要初始化空项目、检索母版或生成图像"):
            self.assertIn(phrase, skill)

    def test_bundled_resources_resolve_from_skill_root(self) -> None:
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        validator = (ROOT / "scripts" / "quick_validate.py").read_text(encoding="utf-8")
        self.assertIn("SKILL_ROOT", skill)
        self.assertIn("Do not substitute a project-level", skill)
        self.assertIn("Skill bundle incomplete", validator)
        self.assertIn('delimiter="|"', validator)

    def test_reverse_workflow_preserves_visual_fidelity(self) -> None:
        workflow = (ROOT / "references" / "reverse-workflow.md").read_text(encoding="utf-8")
        for phrase in ("1:1 graphic effect", "information density", "relative scale", "bilingual text treatment", "directly copyable into the image model"):
            self.assertIn(phrase, workflow)


if __name__ == "__main__":
    unittest.main()
