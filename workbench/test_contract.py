import pytest
from unittest.mock import Mock
from workbench.web import TestClient,create
from workbench.orders import lookup


@pytest.fixture
def reader():
    return Mock(wraps=lookup)


@pytest.mark.parametrize("body,expected",[
    ({"code":"A7"},200), ({"code":"B2"},404), ({"code":1},422)])
def test_preview(reader,body,expected):
    with TestClient(create(reader)) as client:
        response=client.post("/preview",json=body)
    assert response.status_code==expected
    if expected==422:
        reader.assert_not_called()
    else:
        reader.assert_called_once()


if __name__=="__main__":
    raise SystemExit(pytest.main([__file__,"-q"]))
