def make_reply(call_id, content):
    return {"role": "tool", "tool_call_id": call_id, "content": content}


if __name__ == "__main__":
    print(make_reply("c17", "未发货"))
