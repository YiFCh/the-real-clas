import asyncio,pytest
from workbench.stream import events


def test_frames(w):
    assert w.frame("x")=="data: x\n\n"
    for x in [None,"\n","\r"]:
        with pytest.raises(ValueError):
            w.frame(x)


def test_disconnect(w):
    async def run(stop):
        closed=[]
        async def source():
            try:
                yield "a"
                raise ValueError()
            finally:
                closed.append(True)
        async def gone():
            return stop
        result=[x async for x in events(source(),gone)]
        assert closed==[True]
        return result
    assert not asyncio.run(run(True))
    assert "failed" in asyncio.run(run(False))[-1]
