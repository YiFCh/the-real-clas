import json
import re
from typing import Literal

from pydantic import BaseModel, ConfigDict, ValidationError


class Draft(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    order_id: str | None
    intent: Literal["shipment", "return", "unknown"]
    needs_callback: bool


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("重复键")
        result[key] = value
    return result


def reject(number):
    raise ValueError("格式")


def parse(text):
    if not isinstance(text, str):
        raise ValueError("格式")
    try:
        data = json.loads(text, object_pairs_hook=unique, parse_constant=reject)
    except json.JSONDecodeError:
        raise ValueError("格式") from None
    if not isinstance(data, dict):
        raise ValueError("字段非法")
    for key in ["order_id", "intent", "needs_callback"]:
        if key not in data:
            raise ValueError("缺字段")
    try:
        draft = Draft.model_validate(data)
    except ValidationError:
        raise ValueError("字段非法") from None
    code = draft.order_id
    if code is not None and re.fullmatch(r"[A-Z][0-9]{1,5}", code) is None:
        raise ValueError("字段非法")
    return draft.model_dump()
