from step05a_request import read_call
from step05b_decode import decode
from step05c_scope import checked_order
from step05d_dispatch import tools, run_tool, query_order, query_eta
from step05e_reply import make_reply


def execute(name, raw, allowed_order):
    if not isinstance(name, str) or name not in tools:
        return "拒绝：工具未开放"
    try:
        arguments = decode(raw)
        order_id = checked_order(arguments, allowed_order)
    except ValueError as error:
        return "拒绝：" + str(error)
    return run_tool(name, order_id)


def handle_one(message, allowed_order):
    call = read_call(message)
    function = call["function"]
    content = execute(function.get("name"), function.get("arguments"), allowed_order)
    return make_reply(call["id"], content)


if __name__ == "__main__":
    user = {"role": "user", "content": "A7 发货了吗？"}
    function = {"name": "query_order", "arguments": '{"order_id":"A7"}'}
    call = {"id": "c17", "type": "function", "function": function}
    assistant = {"role": "assistant", "tool_calls": [call]}
    messages = [user, assistant]
    reply = handle_one(assistant, "A7")
    messages.append(reply)
    print("待回传", messages[2])
    print("消息条数", len(messages))
