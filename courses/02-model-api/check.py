"""教师工具。给课号时验单课，可选第二参数为已核对过的作答路径。"""
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parent


def load_work(lesson):
    default = ROOT.parents[1] / "solutions" / lesson / "work.py"
    path = Path(os.environ.get("COURSE_WORK", default))
    spec = importlib.util.spec_from_file_location("work", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def verify(folder, custom):
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    for name in ("DASHSCOPE_API_KEY", "DASHSCOPE_MODEL", "COURSE_WORK"):
        env.pop(name, None)
    checks = json.loads((folder / "checks.json").read_text(encoding="utf-8"))
    # 环境诊断课在全局解释器运行应如实显示 False。
    if folder.name == "lesson-07" and sys.prefix == sys.base_prefix:
        checks["env.py"] = "False"
        print("提示：当前未隔离环境，正式复现请按 07 建立虚拟环境。", flush=True)
    scripts = {p.name for p in folder.glob("*.py") if p.name != "test_unit.py"}
    if scripts != {k for k in checks if not k.startswith("-m ")}:
        raise SystemExit(f"漏测脚本 {folder}")
    for name, expected in checks.items():
        args = name.split() if name.startswith("-m ") else [str(folder / name)]
        result = subprocess.run([sys.executable, *args], cwd=ROOT, env=env,
                                text=True, capture_output=True, encoding="utf-8", timeout=15)
        if result.returncode or result.stdout.strip() != expected:
            raise SystemExit(f"{folder.name} {name} 输出不符 {result.stdout} {result.stderr}")
    if custom:
        env["COURSE_WORK"] = str(Path(custom).resolve())
    print(folder.name, len(checks), "程序输出通过", flush=True)
    subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", folder.name,
                    "-p", "test_unit.py", "-v", "-b"], cwd=ROOT, env=env, timeout=40, check=True)


if __name__ == "__main__":
    if len(sys.argv) == 1:
        for lesson in sorted(ROOT.glob("lesson-*")):
            verify(lesson, None)
    else:
        verify(ROOT / ("lesson-" + sys.argv[1]), sys.argv[2] if len(sys.argv) == 3 else None)
