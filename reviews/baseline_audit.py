"""只读历史快照。静态线索用于安排人工复查，不用来评定学习表现。"""
import ast
import subprocess
from collections import Counter

BASE = "ce587c7783c862c8335663c23a1e33cc6b091ac0"


def git(*args):
    return subprocess.check_output(["git", *args]).decode("utf-8")


def source(path):
    return git("show", BASE + ":" + path)


def scan():
    files = git("ls-tree", "-r", "--name-only", BASE, "courses").splitlines()
    for lab in (f for f in files if f.endswith("/experiment.py")):
        directory = lab.rsplit("/", 1)[0]
        lesson = directory.split("/")[-1]
        check = ast.parse(source(directory + "/check.py"))
        solution = ast.parse(source("solutions/" + lesson + "/work.py"))
        tests = [node for node in check.body
                 if isinstance(node, ast.FunctionDef) and node.name.startswith("test_")]
        missing = [node.name for node in tests if not any(
            isinstance(n, ast.Name) and n.id == "w" and isinstance(n.ctx, ast.Load)
            for n in ast.walk(node))]
        imports = sorted({n.module for n in ast.walk(solution)
                          if isinstance(n, ast.ImportFrom) and (n.module or "").startswith("workbench.")})
        yield lesson[7:], len(tests), missing, imports


if __name__ == "__main__":
    counts = Counter()
    print("基线", BASE)
    print("课号\t检查函数总数\t没有读取 w 的函数\t旧参考直接导入的工作台模块")
    for code, total, missing, imports in scan():
        print(code, total, ",".join(missing) or "-", ",".join(imports) or "-", sep="\t")
        counts.update(单元=1, 函数=total, 未读取作答的函数=len(missing),
                      涉及单元=bool(missing), 依赖工作台的参考=bool(imports))
    print(dict(counts))
    print("仅覆盖 reviews.workshop 格式。读取过 w 仍可能漏测，导入模块也可能是正常复用。")
