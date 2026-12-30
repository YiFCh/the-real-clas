"""检查逐课证据入口和本地链接，复跑离线教材。不会给教学效果打分。"""
import argparse
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
FOUNDATION = ROOT / "courses/01-python-foundations"
MODEL = ROOT / "courses/02-model-api"
AGENT = ROOT / "courses/03-agent-development/lesson-15"
REVIEWS = ROOT / "reviews"
CRITERIA = ["可理解性", "技术正确性", "代码与运行", "知识衔接", "独立实践", "就业与面试", "文档完整性"]


def check_links():
    count = 0
    for doc in ROOT.rglob("*.md"):
        if any(part.startswith(".") or part == "answers" for part in doc.relative_to(ROOT).parts):
            continue
        prose = re.sub(r"```.*?```|`[^`\n]*`", "", doc.read_text(encoding="utf-8"), flags=re.S)
        for target in re.findall(r"\]\(([^)\s]+)\)", prose):
            if target.startswith(("https://", "http://", "#", "mailto:")):
                continue
            dest = (doc.parent / target.split("#")[0]).resolve()
            if not dest.is_relative_to(ROOT) or not dest.exists():
                raise SystemExit(f"无效相对链接 {doc.relative_to(ROOT)} {target}")
            count += 1
    print("相对链接", count, flush=True)


def check_reviews(release):
    lessons = sorted((ROOT / "courses").glob("*/lesson-*"))
    if not lessons:
        raise SystemExit("没有找到课目录")
    for lesson in lessons:
        review = REVIEWS / (lesson.name + ".md")
        if not (lesson / "README.md").is_file() or not review.is_file():
            raise SystemExit(f"{lesson.name} 缺课程入口或审查页")
        content = review.read_text(encoding="utf-8")
        for field in ["学生视角", "工程视角", "讲师视角", "面试官视角", *CRITERIA,
                      "试学复测", "关键技术验收", "复核分数"]:
            if field not in content:
                raise SystemExit(f"{review.name} 缺少 {field}")
        if release == lesson.name or "旗舰通过" in content:
            score = re.search(r"^复核分数 +(\d+)/100 +\[(.+?)\]\(([^)]+)\)", content, re.M)
            if not score or not 95 <= int(score[1]) <= 100:
                raise SystemExit(f"{lesson.name} 缺少至少 95 分的复核证据")
            for field in ("试学复测", "关键技术验收"):
                if not re.search(rf"^{field} +通过 +\[.+?\]\([^)]+\)", content, re.M):
                    raise SystemExit(f"{lesson.name} 缺少 {field} 通过证据")
    if release and release not in {p.name for p in lessons}:
        raise SystemExit(f"课号不存在 {release}")
    print("逐课审查入口", len(lessons), flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--release", help="额外核对指定课号的旗舰验收记录，如 lesson-04")
    args = parser.parse_args()
    check_links()
    check_reviews(args.release)
    try:
        import pydantic
    except ImportError:
        raise SystemExit("请先按 courses/02-model-api/README.md 安装 requirements.txt")
    if pydantic.__version__ != "2.13.4":
        raise SystemExit("请切换到按课程 requirements.txt 安装的虚拟环境")
    for directory, command in (
        (FOUNDATION, ["check_examples.py"]),
        (FOUNDATION, ["test_transfer.py"]),
        (MODEL, ["check.py"]),
        (MODEL, ["stage_check.py"]),
        (ROOT, ["-m", "reviews.workshop"]),
        (ROOT, ["-m", "reviews.independent"]),
        (ROOT, ["-m", "reviews.stages"]),
        (AGENT, ["-m", "unittest", "discover", "-s", "tests", "-b"]),
        (AGENT, ["practice/check.py", "../../../solutions/lesson-15/reference.py"]),
    ):
        subprocess.run([sys.executable, *command], cwd=directory, check=True)
    print("离线检查完成。试学与评分须按原始证据人工核验。")


if __name__ == "__main__":
    main()
