from openai.types.chat import ChatCompletionMessage

msg = ChatCompletionMessage(role="assistant", content="蓝")
print(msg.content)
print(msg.model_dump(exclude_none=True)["role"])
print(msg.tool_calls)
