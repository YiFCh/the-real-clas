from typing import Literal
from pydantic import BaseModel, ConfigDict, ValidationError


class Label(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")
    tag: Literal["红", "蓝"]
    note: str | None


item = Label.model_validate({"tag": "蓝", "note": None})
print(item.model_dump())
try:
    Label.model_validate({"tag": "绿", "note": 1})
except ValidationError as error:
    for issue in error.errors():
        print(issue["loc"][0])
