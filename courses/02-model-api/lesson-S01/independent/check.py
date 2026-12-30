import asyncio
from secrets import token_hex
from unittest.mock import AsyncMock
import pytest


def test_overlap(w):
    async def trial():
        key = token_hex(5)
        seen = []
        a, b = asyncio.Event(), asyncio.Event()

        async def stock(k):
            seen.append(("stock", k))
            a.set()
            await b.wait()
            return "S"+k

        async def parcel(k):
            seen.append(("parcel", k))
            b.set()
            await a.wait()
            return "P"+k

        try:
            got = await asyncio.wait_for(w.pair(key,True,stock,parcel), 2)
        except TimeoutError:
            pytest.fail("两路未重叠")
        assert got == {"stock":"S"+key, "parcel":"P"+key}
        assert sorted(seen) == [("parcel",key),("stock",key)]
    asyncio.run(trial())


def test_failure(w):
    async def trial():
        for left, right in [(None,"到站"), ("有货",None), (None,None)]:
            a = AsyncMock(return_value=left, side_effect=None if left else TimeoutError)
            b = AsyncMock(return_value=right, side_effect=None if right else TimeoutError)
            assert await w.pair("B1",True,a,b) == {"stock":left,"parcel":right}
            a.assert_awaited_once_with("B1")
            b.assert_awaited_once_with("B1")
        with pytest.raises(ValueError):
            await w.pair("B1",True,AsyncMock(side_effect=ValueError),AsyncMock(return_value="ok"))
    asyncio.run(trial())


def test_access(w):
    async def trial():
        reader = AsyncMock()
        for permit in [False,1,None,"yes"]:
            with pytest.raises(PermissionError):
                await w.pair("X", permit, reader, reader)
        reader.assert_not_called()
    asyncio.run(trial())


def test_cancel(w):
    async def trial():
        both = asyncio.Event()
        opened, closed = [], []
        async def wait(k):
            opened.append(k)
            if len(opened) == 2:
                both.set()
            try:
                await asyncio.Event().wait()
            finally:
                closed.append(k)
        job = asyncio.create_task(w.pair("T",True,wait,wait))
        await asyncio.wait_for(both.wait(),2)
        job.cancel()
        with pytest.raises(asyncio.CancelledError):
            await asyncio.wait_for(job, 2)
        assert closed == ["T","T"]
    asyncio.run(trial())
