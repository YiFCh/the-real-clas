from workbench.api_demo import drive
from workbench.api import make_app


def test_contract(w):
    assert w.accepted({"yes":True})
    for data in [{"yes":1},{"yes":True,"code":"B2"},{"yes":False},{}]:
        assert not w.accepted(data)


def test_restart(w):
    assert drive(make_app)==[401,200,404,"N2",201,404,409,True,False,1]
