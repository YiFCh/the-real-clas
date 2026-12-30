from unittest.mock import Mock
from workbench.web import TestClient,create,lookup


def test_before(w):
    spy=Mock(wraps=lookup)
    with TestClient(create(spy)) as c:
        for data in [{"code":7},{"code":"A7","owner":"mei"},{"code":" "},{}]:
            assert not w.valid(data)
            assert c.post("/preview",json=data).status_code==422
        spy.assert_not_called()


def test_access(w):
    assert w.valid({"code":"A7"})
    with TestClient(create(lookup)) as c:
        assert c.post("/preview",json={"code":"A7"}).json()=={"status":"未发货"}
        assert c.post("/preview",json={"code":"B2"}).status_code==404
