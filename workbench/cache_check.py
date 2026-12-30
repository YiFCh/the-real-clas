from uuid import uuid4
from workbench.cache import cached, key, local


def check():
    version = uuid4().hex
    calls = []
    who = {"shop":"north", "user":"lin"}

    def read():
        calls.append("source")
        return "合成条款"

    def permit(actor):
        return actor["shop"] == "north"

    with local() as client:
        for user,rev in [("lin",version),("lin",version),("mei",version),("lin",version+"2")]:
            who["user"] = user
            assert cached(client,who,rev,"退货",permit,read) == "合成条款"
            assert 0 < client.ttl(key("north",user,rev,"退货")) <= 30
        assert len(calls) == 3
        try:
            cached(client,who,version,"退货",lambda user:False,read)
        except PermissionError:
            print("四次查询回源三次，换人换版隔离，撤权拒绝")
        else:
            raise AssertionError("未检查权限")


if __name__ == "__main__":
    check()
