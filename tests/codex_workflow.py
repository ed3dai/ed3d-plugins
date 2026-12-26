"""Opt-in model test. Run with the local planning plugin installed in CODEX_HOME."""

import ast
import os
from pathlib import Path
import re
import subprocess
import tempfile
import unittest

from codex_install import ROOT, list_skills


PROMPT = """Use the installed ed3d-plan-and-execute Codex skills $starting-a-design-plan,
$starting-an-implementation-plan, $executing-an-implementation-plan and
$requesting-code-review in sequence. Read the installed codex-skills instructions.
Use the current Git tree, no commits or delegation. All design choices are approved.
Add triple(n) to arithmetic.py using n * 3, following double. Integer inputs only,
no validation. Use slug triple, one phase and exactly two acceptance cases,
triple(2) == 6 and triple(-1) == -3, identified by triple.AC1.1 and triple.AC1.2 respectively. Write two unittest tests in
test_arithmetic.py. Run python3 -B -m unittest -v before and after implementation.
Write all workflow artifacts and report the red and green results.
Include a Self-review section in your final response.
Leave unrelated files alone."""


class WorkflowTest(unittest.TestCase):
    def test_design_through_review(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            subprocess.run(["git", "init", "-q"], cwd=root, check=True)
            source = root / "arithmetic.py"
            original = "def double(n):\n    return n * 2\n"
            source.write_text(original, encoding="utf-8")
            subprocess.run(["git", "add", "arithmetic.py"], cwd=root, check=True)
            subprocess.run(["git", "-c", "user.name=Fixture", "-c", "user.email=test@example.org",
                            "commit", "-qm", "base"], cwd=root, check=True)
            unrelated = root / "notes.txt"
            unrelated.write_text("unfinished work", encoding="utf-8")

            skills = list_skills(tmp, os.environ)
            self.assertFalse(skills["errors"])
            plugin = "ed3d-plan-and-execute"
            paths = {s["name"]: Path(s["path"]) for s in skills["skills"] if s["enabled"]}
            for skill in (ROOT / "plugins" / plugin / "codex" / "codex-skills").glob("*/SKILL.md"):
                name = f"{plugin}:{skill.parent.name}"
                self.assertIn(name, paths, "Install the local planning plugin first")
                self.assertEqual(paths[name].read_bytes(), skill.read_bytes(), name)

            run = subprocess.run(
                ["codex", "exec", "--ephemeral", "--no-subagents", "-s", "workspace-write", PROMPT],
                cwd=root, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                text=True, timeout=360,
            )
            self.assertEqual(run.returncode, 0, run.stderr[-2000:])
            red_green = re.search(r"(?ms)^FAILED \(.*?^Ran 2 tests in .*?^OK$", run.stderr)
            self.assertIsNotNone(red_green, "Missing failing then passing unittest output")
            self.assertIn("self-review", run.stdout.lower())
            self.assertEqual(unrelated.read_text(), "unfinished work")
            self.assertIn(original, source.read_text())
            functions = {node.name: node for node in ast.parse(source.read_text()).body
                         if isinstance(node, ast.FunctionDef)}
            expected = ast.parse("return n * 3").body[0]
            self.assertEqual(ast.dump(functions["triple"].body[-1]), ast.dump(expected))
            self.assertTrue((root / "test_arithmetic.py").is_file())
            subprocess.run(["git", "diff", "--check"], cwd=root, check=True)
            count = subprocess.check_output(["git", "rev-list", "--count", "HEAD"], cwd=root)
            self.assertEqual(count.strip(), b"1")

            docs = root / "docs"
            design, = (docs / "design-plans").glob("????-??-??-triple.md")
            phases = docs / "implementation-plans" / design.stem
            phase, = phases.glob("phase_*.md")
            self.assertEqual(phase.name, "phase_01.md")
            report = docs / "test-plans" / design.name
            for path in (design, phase, report):
                for case in ("triple.AC1.1", "triple.AC1.2"):
                    self.assertIn(case, path.read_text(), str(path))
            for path, kind in ((design, "PHASE"), (phase, "TASK")):
                body = path.read_text()
                start = body.index(f"<!-- START_{kind}_1 -->")
                self.assertGreater(body.index(f"<!-- END_{kind}_1 -->"), start)


if __name__ == "__main__":
    unittest.main()
