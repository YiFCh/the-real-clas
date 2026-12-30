from fastapi import HTTPException
from workbench.identity import identity


def shop(header):
    try:
        return identity(header)["shop"]
    except HTTPException:
        return None
