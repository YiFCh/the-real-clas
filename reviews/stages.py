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


def second(candidates):
    """仅限回环地址，真的发出 HTTP。模型内容为手编固定回复。"""
    import asyncio
    import http.client
    from http.server import BaseHTTPRequestHandler, HTTPServer
    from threading import Thread
    from time import perf_counter

    config, wire, api, context, schema, flow, pair, limited = (
        candidates[k] for k in ("07","08","09","10","11","12","S01","S02"))
    requests = []
    prompt = context.compose([
        dict(user="宋",ticket="B",role="user",text="不可见的内容"),
        dict(user="陈",ticket="B",role="user",text="Z19"),
    ], "陈", "B", "这单是否已发货？请回电", 24)
    assert [p["content"] for p in prompt[1:]] == ["Z19", "这单是否已发货？请回电"]
    draft = dict(order_id="Z19", intent="shipment", needs_callback=True)
    simulated = [
        ("待确认", json.dumps(draft)),
        ("字段非法", json.dumps(dict(draft, order_id="null"))),
        ("范围不符", json.dumps(dict(draft, order_id="X77"))),
        ("待澄清", json.dumps(dict(draft, order_id=None))),
        ("重复键", '{"intent":"return","intent":"shipment"}'),
    ]

    class LocalModel(BaseHTTPRequestHandler):
        def do_POST(self):
            raw = self.rfile.read(int(self.headers["Content-Length"]))
            requests.append(json.loads(raw))
            index = len(requests)-1
            data = {"model":"classroom-replay", "choices":[{"finish_reason":"stop",
                    "message":{"role":"assistant","content":simulated[index][1]}}],
                    "usage":{"total_tokens":12}}
            body = json.dumps(data).encode()
            self.send_response(200)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *args):
            pass

    with HTTPServer(("127.0.0.1",0), LocalModel) as server:
        worker = Thread(target=server.serve_forever, kwargs={"poll_interval":0.01}, daemon=True)
        worker.start()
        try:
            def construct(model, key, timeout):
                assert (model,key,timeout) == ("teaching","dummy",3)
                return http.client.HTTPConnection("127.0.0.1", server.server_port, timeout=timeout)

            def send(packet):
                # 09 做单轮，适配器将当前位置的 user 前面补上 10 提供的上下文。
                assert packet["messages"] == prompt[-1:]
                body = dict(packet, messages=prompt[:-1] + packet["messages"])
                conn = config.prepare(dict(MODE="local", MODEL="teaching", KEY="dummy", TIMEOUT="3"), construct)
                return wire.exchange(conn, "/model", body, 2048)

            def fetch():
                result = api.ask("teaching", prompt[-1]["content"], send, perf_counter)
                assert result["tokens"] == 12 and result["model"] == "classroom-replay"
                return {"status":200, "text":result["text"]}

            for expected, _ in simulated:
                events = []
                got = flow.route(fetch,schema.parse,"Z19",1,events)
                want = {"state":expected}
                if expected == "待确认":
                    want["draft"] = draft
                assert got == want and events == [{"attempt":1,"code":200}]
                assert requests[-1]["messages"] == prompt and "dummy" not in str(requests[-1])
                print("回环 POST，固定模型，程序状态", got["state"], events)
            assert len(requests) == len(simulated)
            events = []
            assert flow.route(fetch, schema.parse, "Z19", True, events) == {"state":"预算无效"}
            assert len(requests) == len(simulated) and not events
            print("布尔预算被拒绝，额外发送 0")
        finally:
            server.shutdown()
            worker.join(3)

    async def refresh():
        async def first(code):
            return code

        async def second(code):
            if code == "X8":
                raise TimeoutError
            return "ok"

        async def fetch_two(code):
            return await pair.pair(code, True, first, second)

        got = await limited.batch(["Z19","X8","Z19"],fetch_two,2,1)
        assert got == [{"stock":"Z19","parcel":"ok"}, {"stock":"X8","parcel":None},
                       {"stock":"Z19","parcel":"ok"}]
        print("限 2 个并行订单，每笔 2 个独立读取，保留一路失败", got)
    asyncio.run(refresh())


STAGES = {
    "2": (['07', '08', '09', '10', '11', '12', 'S01', 'S02'], second),
    "1": (["05", "06"], first)}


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
