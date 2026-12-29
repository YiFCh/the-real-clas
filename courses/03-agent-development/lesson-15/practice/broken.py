"""故障练习。只改本地副本，每次修一处，记录新的现象。"""
import json


def query_order(order_id):
    print("进入查询函数", order_id)
    return {"A7": "未发货"}[order_id]


call = {"id": "c17", "arguments": '{"order_id":"A7"}'}
arguments = call["arguments"]
order_id = arguments["order_id"]
status = query_order(order_id)

reply = {"role": "tool", "tool_call_id": order_id, "content": status}
print(reply)
if reply["tool_call_id"] != call["id"]:
    raise ValueError("回传的编号和本次请求对不上")
