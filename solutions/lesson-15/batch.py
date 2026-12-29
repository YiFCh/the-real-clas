from reference import respond


def batch(calls, allowed_order):
    seen = []
    for call in calls:
        call_id = call.get("id")
        if not isinstance(call_id, str):
            raise ValueError("调用编号缺失或重复")
        if not call_id.strip():
            raise ValueError("调用编号缺失或重复")
        if call_id in seen:
            raise ValueError("调用编号缺失或重复")
        seen.append(call_id)

    replies = []
    for call in calls:
        replies.append(respond(call, allowed_order))
    return replies


if __name__ == "__main__":
    first = {"id": "x1", "name": "query_carrier", "arguments": '{"order_id":"A7"}'}
    second = {"id": "x2", "name": "query_pickup", "arguments": '{"order_id":"A7"}'}
    print(batch([first, second], "A7"))
    try:
        batch([first, second, first], "A7")
    except ValueError as error:
        print(error)
