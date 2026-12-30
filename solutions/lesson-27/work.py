from pydantic import ValidationError
from workbench.web import Input


def valid(data):
    try:
        Input.model_validate(data)
        return True
    except ValidationError:
        return False
