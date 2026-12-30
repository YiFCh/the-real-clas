from pydantic import ValidationError
from support.schema import Draft


class CallbackDraft(Draft):
    needs_callback: bool


def callback(data):
    try:
        draft = CallbackDraft.model_validate(data)
    except ValidationError:
        return None
    if isinstance(draft.order_id, str):
        if not draft.order_id.strip():
            return None
    return draft.model_dump()
