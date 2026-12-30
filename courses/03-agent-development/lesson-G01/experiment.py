from typing_extensions import TypedDict
from langchain_core.messages import HumanMessage


class Note(TypedDict):
    text: str


n = Note(text="蓝")
print(n["text"])
print(HumanMessage(content=n["text"]).type)
