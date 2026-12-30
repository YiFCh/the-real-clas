import json
from typing import Literal
from pydantic import BaseModel, ConfigDict


class Draft(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")
    order_id: str | None
    intent: Literal["shipment", "return", "unknown"]


def parse(text):
    data = json.loads(text)
    draft = Draft.model_validate(data)
    if isinstance(draft.order_id, str):
        if not draft.order_id.strip():
            raise ValueError("空白订单号")
    return draft.model_dump()


if __name__ == "__main__":
    print(parse('{"order_id":"A7","intent":"shipment"}'))
