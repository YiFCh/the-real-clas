CHANGES = [
    ("把布尔值当作一次额度", "test_budget", "type(left) is not int", "not isinstance(left, int)"),
    ("同一次执行扣两次", "test_nodes", 'state["left"] - 1', 'state["left"] - 2'),
    ("伪造回执编号", "test_graph", 'tool_call_id=call["id"]', 'tool_call_id="c1"'),
    ("忽略被篡改的订单", "test_tamper", 'if call["args"] != {"code": state["code"]}:', 'if False:'),
    ("故障未扣额度", "test_failure", 'except TimeoutError:', 'except TimeoutError:\n        remaining += 1'),
    ("按样例写死状态", "test_reuse", 'value = lookup(state["code"])', 'value = "未发货"'),
]
