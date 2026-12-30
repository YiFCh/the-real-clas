from unittest.mock import Mock
import pytest,redis
from workbench.cache import cached


def test_isolation(w):
    a=["north","lin","v1","退货"]
    assert not w.distinct(a,a)
    for i in range(4):
        b=a.copy()
        b[i]="other"
        assert w.distinct(a,b)


def test_withdraw(w):
    client=Mock()
    who={"user":"lin","shop":"north"}
    read=Mock(return_value="fresh")
    with pytest.raises(PermissionError):
        cached(client,who,"1","fee",lambda u:False,read)
    client.get.assert_not_called()
    client.get.side_effect=redis.ConnectionError()
    assert cached(client,who,"1","fee",lambda u:True,read)=="fresh"
