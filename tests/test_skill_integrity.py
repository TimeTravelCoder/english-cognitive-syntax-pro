import hashlib
import json
import re
import subprocess
import sys
import unittest
import zipfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = REPO_ROOT / "skills" / "english-cognitive-syntax"
QUERY_SCRIPT = SKILL_DIR / "scripts" / "query_theory.py"
ZIP_PATH = REPO_ROOT / "english-cognitive-syntax.zip"


def run_query(*args: str) -> str:
    return subprocess.check_output(
        [sys.executable, str(QUERY_SCRIPT), *args], text=True
    )


class SkillIntegrityTests(unittest.TestCase):
    def test_query_theory_modes(self):
        sec_out = run_query("--section", "5.2")
        self.assertIn("5.2", sec_out)
        self.assertIn("D0", sec_out)

        word_out = run_query("--word", "explain")
        self.assertIn("explain", word_out)

        search_out = run_query("--search", "独立主格 伴随", "--limit", "5")
        self.assertIn("独立主格", search_out)

        toc_out = run_query("--toc", "介词")
        self.assertIn("介词", toc_out)

    def test_relative_links_and_module_limits(self):
        sj = json.loads((REPO_ROOT / ".agents" / "skills.json").read_text(encoding="utf-8"))
        self.assertTrue((REPO_ROOT / sj["entries"][0]["path"] / "english-cognitive-syntax" / "SKILL.md").exists())

        for doc in (
            REPO_ROOT / "README.md",
            SKILL_DIR / "SKILL.md",
            SKILL_DIR / "references" / "00_全局导航与章节索引.md",
        ):
            txt = doc.read_text(encoding="utf-8")
            for m in re.finditer(r"\]\((\./[^)#]+)\)", txt):
                target = (doc.parent / m.group(1)).resolve()
                self.assertTrue(target.exists(), f"Broken link in {doc.name}: {m.group(1)}")

        ref_files = sorted((SKILL_DIR / "references").glob("*.md"))
        self.assertEqual(len(ref_files), 32)
        for rf in ref_files:
            raw = rf.read_bytes()
            self.assertLessEqual(len(raw), 46080, f"{rf.name} exceeds 46080 bytes")
            self.assertLessEqual(len(raw.decode("utf-8").splitlines()), 800, f"{rf.name} exceeds 800 lines")

    def test_zip_matches_skill_directory(self):
        self.assertTrue(ZIP_PATH.exists())
        with zipfile.ZipFile(ZIP_PATH, "r") as zf:
            zmap = {name: hashlib.sha256(zf.read(name)).hexdigest() for name in zf.namelist()}

        expected = {}
        for p in sorted(SKILL_DIR.rglob("*")):
            if p.is_file() and p.name != ".DS_Store" and "__pycache__" not in p.parts and p.suffix not in (".pyc", ".pyo"):
                arc = f"english-cognitive-syntax/{p.relative_to(SKILL_DIR).as_posix()}"
                expected[arc] = hashlib.sha256(p.read_bytes()).hexdigest()

        self.assertEqual(zmap, expected)


if __name__ == "__main__":
    unittest.main()
