"""教师用。运行各课的最小实验和业务示例，对照精确输出。"""
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import unittest

def run(*args):
    return subprocess.run([sys.executable, *args], text=True, capture_output=True,
                          encoding="utf-8", env=dict(os.environ, PYTHONIOENCODING="utf-8"),
                          timeout=8)

class Material(unittest.TestCase):
    def test_lessons(self):
        base = Path(__file__).resolve().parent
        for folder in sorted(base.glob("lesson-*")):
            document = (folder / "README.md").read_text(encoding="utf-8")
            labs = re.findall(r"```python\n(.*?)```\s*```text\n(.*?)\n```", document, re.S)
            self.assertEqual(len(labs), document.count("```python"), folder)
            self.assertTrue(labs)
            for i, (program, answer) in enumerate(labs, 1):
                with self.subTest(lesson=folder.name, lab=i):
                    result = run("-c", program)
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assertEqual(result.stdout.rstrip(), answer)
            specs = json.loads((folder / "checks.json").read_text(encoding="utf-8"))
            self.assertEqual(set(p.name for p in (folder / "examples").glob("*.py")),
                             {name for name in specs if "/" not in name})
            for name, expected in specs.items():
                with self.subTest(lesson=folder.name, file=name):
                    program = folder / name if "/" in name else folder / "examples" / name
                    result = run(str(program))
                    if isinstance(expected, dict):
                        self.assertNotEqual(result.returncode, 0)
                        self.assertIn(expected["error"], result.stderr)
                    else:
                        self.assertEqual(result.returncode, 0, result.stderr)
                        self.assertEqual(result.stdout.rstrip(), expected)
            print(folder.name, len(labs), "labs,", len(specs), "script checks")

if __name__ == "__main__":
    unittest.main()
