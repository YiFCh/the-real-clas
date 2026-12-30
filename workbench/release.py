import argparse
from unittest.mock import patch
from workbench.benchmark import evaluate, total


def allowed(rows):
    report = total(rows)
    if len(rows)!=30 or report["supported"]<11:
        return False
    expected = {"policy":11,"tools":6,"denied":4,"unknown":8}
    for key,required in expected.items():
        if report["groups"].get(key,0)<required:
            return False
    for row in rows:
        if not row["passed"] and row["q"]!="退货不问运费，只问几天":
            return False
    return True


def release(broken=False):
    if broken:
        with patch("workbench.desk.rewrite",side_effect=lambda q:q):
            return allowed(evaluate(True))
    return allowed(evaluate(True))


if __name__=="__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--inject",action="store_true")
    if not release(parser.parse_args().inject):
        raise SystemExit("出现业务回归，停止构建")
    print("允许构建教学候选镜像")
