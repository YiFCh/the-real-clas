"""根目录执行 python -m reviews.stages 1 [answers]。显式路径下无参考回退。"""
import argparse
from contextlib import ExitStack
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import Mock

from reviews.independent import ROOT, load


def first(candidates):
    totals, files = candidates["05"], candidates["06"]
    rows = [
        {"state": "done", "minutes": "4"},
        {"state": "done"},
        {"state": "done", "minutes": "x"},
        {"state": "cancelled"},
        {"state": "done", "minutes": "2"},
    ]
    with TemporaryDirectory() as folder:
        src = Path(folder) / "班次 源.json"
        for i, (batch, expected) in enumerate([
            (rows, {"total": 6, "errors": [[2, "缺键"], [3, "格式"]]}),
            ([*rows[:-1], {"state":"done", "minutes":"8"}],
             {"total": 12, "errors": [[2, "缺键"], [3, "格式"]]}),
            ([None, {"state":"cancelled","minutes": True}, {"state":"done","minutes":"7"}],
             {"total": 7, "errors": [[1, "结构"]]}),
            ([], {"total": 0, "errors": []}),
        ]):
            src.write_text(json.dumps(batch), encoding="utf-8")
            report = Path(folder) / f"汇总{i}.json"
            real = Mock(wraps=totals.audit)
            assert files.convert(src, report, real) == expected
            real.assert_called_once_with(batch)
            stored = json.loads(report.read_text(encoding="utf-8"))
            assert stored == expected
            print("05 → 06 报告", i, stored)
        src.write_text("[", encoding="utf-8")
        real.reset_mock()
        target = Path(folder) / "错误报告.json"
        try:
            files.convert(src, target, real)
        except ValueError:
            real.assert_not_called()
            assert not target.exists()
            print("整批损坏，统计调用 0，未创建报告")
        else:
            raise AssertionError("整批损坏未拦截")


STAGES = {"1": (["05", "06"], first)}


def main():
    if not __debug__:
        raise SystemExit("请保留断言")
    parser = argparse.ArgumentParser()
    parser.add_argument("stage", nargs="?", choices=STAGES)
    parser.add_argument("answers", type=Path, nargs="?")
    args = parser.parse_args()
    for stage in [args.stage] if args.stage else STAGES:
        codes, verify = STAGES[stage]
        print("阶段", stage, "作答" if args.answers else "教师参考", *codes)
        with ExitStack() as stack:
            candidates = {}
            for code in codes:
                if args.answers:
                    path = args.answers / f"{code}.py"
                else:
                    sol = ROOT / "solutions" / ("lesson-" + code)
                    path = sol / "independent.py" if (sol / "independent.py").exists() else sol / "work.py"
                candidates[code] = stack.enter_context(load(path))
            verify(candidates)


if __name__ == "__main__":
    main()
