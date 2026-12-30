"""仓库根运行 python ci/check.py，追加 --build 才生成镜像。"""
import argparse
from pathlib import Path
import subprocess
import sys


def check(*args):
    subprocess.run(args,cwd=Path(__file__).resolve().parents[1],check=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--build",action="store_true")
    parser.add_argument("--inject",action="store_true")
    args=parser.parse_args()
    check(sys.executable,"-m","pip","check")
    check(sys.executable,"reviews/verify.py")
    check(sys.executable,"-m","pytest","-q","workbench/test_contract.py")
    flags=["--inject"] if args.inject else []
    check(sys.executable,"-m","workbench.release",*flags)
    if args.build:
        check("docker","build","-t","course-desk:candidate",".")
