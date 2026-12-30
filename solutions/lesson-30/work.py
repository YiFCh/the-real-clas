from workbench.api import Approval
from pydantic import ValidationError


def accepted(data):
    try:
        return Approval.model_validate(data).yes
    except ValidationError:
        return False
