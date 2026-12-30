import sqlite3, subprocess, sys, tempfile
from workbench.pause import prepare,submit


def test_restart(w):
    with tempfile.TemporaryDirectory() as d:
        p=d+"/state.db"
        a=prepare("lin","north","A7","创建工单",10)
        for thread in ["one","two"]:
            assert "__interrupt__" in submit(p,thread,a,"lin",True,1)
        subprocess.run([sys.executable,"-c","from workbench.pause import submit; import sys; assert submit(sys.argv[1],'one',None,'lin',True,2,True)['result']=='已登记'",p],check=True)
        assert submit(p,"one",None,"lin",True,3,True)["result"]=="已登记"
        assert submit(p,"two",None,"lin",False,3,True)["result"]=="拒绝"
        db=sqlite3.connect(p)
        assert db.execute("select * from receipts").fetchall()==[("one","A7")]
        db.close()


def test_withdraw(w):
    a=prepare("lin","north","A7","创建工单",10)
    assert w.allowed(a,"lin",True,1)
    assert not w.allowed(a,"lin",False,2)
    assert not w.allowed(a,"lin",True,10)
