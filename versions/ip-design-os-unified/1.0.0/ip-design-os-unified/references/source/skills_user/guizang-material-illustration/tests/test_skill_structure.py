"""guizang-material-illustration 包结构测试（SEH 标准）。

运行方式：
    python3 -m unittest discover -s tests
    # 或 pytest tests/
"""
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIRED_FILES = {"tests", "SKILL.md", "workflow", "VERSION", "examples",
                  "README.md", "manifest.yaml", "CHANGELOG.md", "knowledge"}
REQUIRED_REFS = ["visual-style.md", "prompt-patterns.md", "chart-beautify.md",
                 "use-cases-and-routing.md", "reference-gathering.md",
                 "qa-checklist.md", "style-library.md",
                 "visual-style-standardization.md"]


class TestPackageStructure(unittest.TestCase):
    def test_required_files_exist(self):
        missing = [f for f in sorted(REQUIRED_FILES) if not (ROOT / f).exists()]
        self.assertEqual(missing, [], f"缺失 SEH 必需文件: {missing}")

    def test_skill_md_frontmatter(self):
        text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertIsNotNone(re.search(r"^name:\s*.+$", text, re.M), "SKILL.md 缺 name")
        self.assertIsNotNone(re.search(r"^description:\s*.+$", text, re.M), "SKILL.md 缺 description")

    def test_references_complete(self):
        missing = [f for f in REQUIRED_REFS if not (ROOT / "references" / f).exists()]
        self.assertEqual(missing, [], f"references 缺失: {missing}")

    def test_version_matches_manifest(self):
        version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
        manifest = (ROOT / "manifest.yaml").read_text(encoding="utf-8")
        m = re.search(r"^version:\s*(\S+)", manifest, re.M)
        self.assertIsNotNone(m, "manifest.yaml 缺 version")
        self.assertEqual(version, m.group(1), "VERSION 与 manifest.yaml 不一致")

    def test_style_library_has_diorama(self):
        lib = (ROOT / "references" / "style-library.md").read_text(encoding="utf-8")
        self.assertIn("guizang-3d-diorama", lib, "风格库缺少 guizang-3d-diorama")


if __name__ == "__main__":
    unittest.main(verbosity=2)
