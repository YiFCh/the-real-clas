"""X02 单变量对照。仅在 --local 下连接课程回环地址，最多 12 次生成。"""
import json
import sys
import time

from openai import APIError

from workbench.sdk import connect


CASES = [("只想知道多久可以退回，不查货到哪了", "退货"),
         ("我问的是货寄出来没有，不是退的事", "发货")]


def measure(client):
    for q, expected in CASES:
        for seed in (11, 23, 51):
            for temperature in (0.2, 1.0):
                start = time.perf_counter()
                row = dict(question=q, seed=seed, temperature=temperature, top_p=0.95,
                           expected=expected, text=None, tokens=None, error=None)
                try:
                    response = client.chat.completions.create(
                        model="qwen-local", temperature=temperature, seed=seed,
                        top_p=0.95, max_tokens=16,
                        messages=[
                            {"role":"system","content":"只输出最符合诉求的一个标签，发货、退货、其他。"},
                            {"role":"user","content":q},
                        ])
                    choice = response.choices[0]
                    row.update(model=response.model, text=choice.message.content,
                               finish=choice.finish_reason,
                               tokens=response.usage.total_tokens if response.usage else None)
                except (APIError, IndexError, ValueError) as exc:
                    row["error"] = type(exc).__name__
                row["ok"] = (row.get("finish") == "stop" and row["text"] == expected)
                row["ms"] = round((time.perf_counter() - start)*1000, 1)
                yield row


if __name__ == "__main__":
    if sys.argv[1:] != ["--local"]:
        raise SystemExit("需显式指定 --local，仅连接本机演示模型")
    with connect("local") as api:
        for sample in measure(api):
            print(json.dumps(sample, ensure_ascii=False), flush=True)
