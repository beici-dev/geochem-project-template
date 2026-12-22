"""create_project.py 的行为测试。"""
from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "create_project.py"


def run(*args):
    return subprocess.run([sys.executable, str(SCRIPT), *args],
                          capture_output=True, text=True, timeout=60)


class CreateTest(unittest.TestCase):
    def test_scaffold(self):
        with tempfile.TemporaryDirectory() as td:
            target = Path(td) / "demo"
            r = run("demo", str(target))
            self.assertEqual(r.returncode, 0, r.stderr)
            for rel in (
                "README.md", "Makefile", "environment.yml", "CITATION.cff", "LICENSE",
                "data/DATA-DICTIONARY.md", "docs/log.md", "docs/decisions.md",
                "results/tables/example.csv", "code/make_figures.py",
                "tests/test_smoke.py", ".github/workflows/test.yml",
            ):
                self.assertTrue((target / rel).is_file(), rel)
            readme = (target / "README.md").read_text(encoding="utf-8")
            self.assertIn("demo", readme)
            self.assertNotIn("{{PROJECT_NAME}}", readme)

    def test_refuses_non_empty(self):
        with tempfile.TemporaryDirectory() as td:
            target = Path(td) / "demo"
            target.mkdir()
            (target / "x").write_text("x", encoding="utf-8")
            r = run("demo", str(target))
            self.assertEqual(r.returncode, 2)

    def test_needs_name(self):
        r = run()
        self.assertEqual(r.returncode, 2)

    def test_rejects_unsafe_name(self):
        for name in ("../escape", "a/b", "..", ".hidden"):
            with self.subTest(name=name):
                r = run(name)
                self.assertEqual(r.returncode, 2)
                self.assertIn("项目名不合法", r.stderr)


if __name__ == "__main__":
    unittest.main()
