"""从仓库根执行 python -m reviews.workshop 13 [answers/13.py]。"""
import argparse
import contextlib
import io
from pathlib import Path
import runpy
import sys
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]


def verify(folder, path=None):
    code = folder.name.removeprefix("lesson-")
    solution = ROOT / "solutions" / folder.name / "work.py"
    old = folder / "regression.py"
    if old.exists():
        from reviews.independent import verify as independent
        if path:
            # 指定作答时只运行针对作答的行为检查。原演示回归完全分开。
            independent(folder, path)
            return
        solution = solution.with_name("legacy.py")
    target = Path(path) if path else solution
    lab = folder / "experiment.py"
    with contextlib.redirect_stdout(io.StringIO()) as lines:
        runpy.run_path(str(lab), run_name="__main__")
    expected = (folder / "output.txt").read_text(encoding="utf-8").strip()
    if lines.getvalue().strip() != expected:
        raise AssertionError((code, expected, lines.getvalue()))
    work = SimpleNamespace(**runpy.run_path(str(target)))
    checks = runpy.run_path(str(old if old.exists() else folder / "check.py"))
    tested = 0
    for name, fn in checks.items():
        if name.startswith("test_"):
            fn(work)
            tested += 1
    if tested < 2:
        raise AssertionError(code)
    if old.exists():
        print(code, "首版示例回归", tested, flush=True)
        independent(folder)
    else:
        print(code, "实验通过，行为检查", tested, "作答" if path else "参考", flush=True)


def main():
    if not __debug__:
        raise SystemExit("请去掉 -O，保留断言")
    parser = argparse.ArgumentParser()
    parser.add_argument("code", nargs="?")
    parser.add_argument("answer", nargs="?")
    args = parser.parse_args()
    folders = {p.parent.name[7:]:p.parent for p in sorted(
        ROOT.glob("courses/*/lesson-*/experiment.py"))}
    if args.code:
        if args.code not in folders:
            parser.error("该课请用 python -m reviews.independent 课号 [作答路径]")
        verify(folders[args.code], args.answer)
    else:
        for folder in folders.values():
            verify(folder)


if __name__ == "__main__":
    main()
