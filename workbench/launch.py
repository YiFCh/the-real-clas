import os
from pathlib import Path
from workbench.identity import secret
from workbench.harden import create


def application():
    secret()
    path = Path(os.environ["DESK_PATH"])
    if not path.is_absolute() or not path.parent.is_dir():
        raise ValueError("需要绝对路径和已创建的数据目录")
    app = create(path)

    @app.get("/health")
    def health():
        return {"ready":True,"version":"v5"}
    return app


if __name__=="__main__":
    import secrets
    from tempfile import TemporaryDirectory
    from unittest.mock import patch
    from fastapi.testclient import TestClient
    with TemporaryDirectory() as d:
        with patch.dict(os.environ,DESK_SECRET=secrets.token_hex(32),DESK_PATH=d+"/desk.db"):
            with TestClient(application()) as c:
                print(c.get("/health").json())
