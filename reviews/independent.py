"""独立题验收。只执行已核实的本地作答，绝非不可信代码沙箱。"""
import argparse
import ast
from contextlib import contextmanager, redirect_stdout
from io import StringIO
import json
from pathlib import Path
import runpy
import sys
from types import ModuleType
from unittest.mock import patch

import pytest

ROOT = Path(__file__).resolve().parents[1]


def guard(source, path):
    """挡住常见的直接导入代答。能否脱离示例独写仍须现场换题。"""
    tree = ast.parse(source, filename=str(path))
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imports = [alias.name for alias in node.names]
        elif isinstance(node, ast.ImportFrom):
            imports = [node.module or ""]
        else:
            continue
        for dotted in imports:
            if dotted.split(".")[0] in {"workbench", "solutions", "reviews", "courses", "support"}:
                raise ValueError(f"{path}:{node.lineno} 独立题须自己实现，不可导入 {dotted} 代答")


@contextmanager
def load(path, source=None, *, script=False):
    """按模块加载，以便 dataclass、类型注解和图节点能查到自己的定义。"""
    if source is None:
        source = path.read_text(encoding="utf-8-sig")
    guard(source, path)
    if script:
        # 01–03 还没教 def。替换作答中输入变量的首次赋值，保留之后的计算。
        def run(**inputs):
            tree = ast.parse(source, filename=str(path))
            for node in tree.body:
                if isinstance(node, ast.Assign) and len(node.targets) == 1:
                    target = node.targets[0]
                    if isinstance(target, ast.Name) and target.id in inputs:
                        expression = ast.parse(repr(inputs.pop(target.id)), mode="eval").body
                        node.value = ast.copy_location(expression, node.value)
            if inputs:
                raise AssertionError(f"请在脚本顶层为这些输入分别赋初值 {list(inputs)}")
            scope = {"__name__": "__main__", "__file__": str(path)}
            with redirect_stdout(StringIO()) as out:
                exec(compile(tree, str(path), "exec"), scope)
            return scope, out.getvalue().splitlines()
        wrapper = ModuleType("script_answer")
        wrapper.run = run
        yield wrapper
        return
    module = ModuleType(f"_independent_answer_{id(path)}")
    module.__file__ = str(path)
    sys.modules[module.__name__] = module
    try:
        exec(compile(source, str(path), "exec"), module.__dict__)
        yield module
    finally:
        sys.modules.pop(module.__name__, None)


def check_steps(folder):
    steps = folder / "steps.py"
    expected = json.loads((folder / "steps.json").read_text(encoding="utf-8"))
    if len(expected) < 2:
        raise AssertionError("至少需要两个可各自运行的演进步骤")
    for arg, wanted in expected.items():
        with patch.object(sys, "argv", [str(steps), arg]), redirect_stdout(StringIO()) as out:
            runpy.run_path(str(steps), run_name="__main__")
        if out.getvalue().strip() != wanted:
            raise AssertionError((steps, arg, wanted, out.getvalue()))
    return len(expected)


def tests_for(path):
    namespace = runpy.run_path(str(path))
    tests = {k: v for k, v in namespace.items() if k.startswith("test_") and callable(v)}
    if len(tests) < 2:
        raise AssertionError(f"{path} 缺少独立验收")
    for node in ast.parse(path.read_text(encoding="utf-8")).body:
        if isinstance(node, ast.FunctionDef) and node.name in tests:
            if not any(isinstance(n, ast.Name) and n.id == 'w' and isinstance(n.ctx, ast.Load)
                       for n in ast.walk(node)):
                raise AssertionError(f"{path} {node.name} 未读取学员作答")
    return tests


def check_mutations(solution, tests, script):
    """原实现先全过。每个变异必须被指定断言拒绝，不能用语法或导入错误充数。"""
    original = solution.read_text(encoding="utf-8")
    changes = runpy.run_path(str(solution.with_name("mutations.py")))["CHANGES"]
    if len(changes) < 2:
        raise AssertionError("缺少独立负对照")
    for label, name, before, after in changes:
        if before == after or original.count(before) != 1:
            raise AssertionError(f"变异位置不唯一 {label}")
        with load(solution, original.replace(before, after), script=script) as mutant:
            try:
                tests[name](mutant)
            except (AssertionError, pytest.fail.Exception):
                print(f"  已拦截 {label} ← {name}")
            else:
                raise AssertionError(f"漏检 {label}，检查 {name}")
    return len(changes)


def verify(lesson, path=None):
    code = lesson.name[7:]
    nested = lesson / "independent"
    folder = nested if nested.is_dir() else lesson
    solution = ROOT / "solutions" / lesson.name / ("independent.py" if folder == nested else "work.py")
    target = Path(path).resolve() if path else solution
    tests = tests_for(folder / "check.py")
    script = code in {"01", "02", "03"}
    with load(target, script=script) as work:
        for name, test in tests.items():
            try:
                test(work)
            except Exception as error:
                error.add_note(f"{code} {name} 未通过，核对题面中的输入、调用次数和返回值。")
                raise
    if path:
        print(f"{code} 作答行为检查 {len(tests)} 组通过，独写与现场变更另验。", flush=True)
        return
    steps = check_steps(folder)
    rejected = check_mutations(solution, tests, script)
    print(f"{code} 参考行为 {len(tests)} 组，演进 {steps} 步，负对照 {rejected} 个", flush=True)


def main():
    if not __debug__:
        raise SystemExit("请去掉 -O，保留断言")
    parser = argparse.ArgumentParser()
    parser.add_argument("code", nargs="?")
    parser.add_argument("answer", nargs="?")
    args = parser.parse_args()
    lessons = {p.name[7:]: p for p in sorted(ROOT.glob("courses/*/lesson-*"))}
    if args.code:
        if args.code not in lessons:
            parser.error("请按大纲输入完整课号，如 01、G01")
        verify(lessons[args.code], args.answer)
    else:
        # 工作台格式的课由 workshop 负责，避免默认 CI 重复计算。
        for lesson in lessons.values():
            if (lesson / "independent").is_dir():
                verify(lesson)


if __name__ == "__main__":
    main()
