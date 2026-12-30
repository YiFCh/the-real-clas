import pytest
from workbench.test_contract import test_preview as exercise
from workbench.orders import lookup
from unittest.mock import Mock


def test_reads(w):
    for status in [200,404,422]:
        spy=Mock(wraps=lookup)
        body={200:{"code":"A7"},404:{"code":"Z9"},422:{}}[status]
        exercise(spy,body,status)
        assert spy.call_count==w.expected_reads(status)


def test_invalid(w):
    with pytest.raises(ValueError):
        w.expected_reads(500)
