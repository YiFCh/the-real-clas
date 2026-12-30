import asyncio
from secrets import token_hex
from unittest.mock import AsyncMock
import pytest


def test_peak(w):
    async def trial():
        for capacity in (1, 2, 3):
            go = asyncio.Event()
            active, peak, calls = [], [], []
            codes = [token_hex(3) for _ in range(5)]
            codes.append(codes[0])
            snapshot = codes.copy()

            async def fetch(code):
                active.append(code)
                calls.append(code)
                peak.append(len(active))
                if len(active) == capacity:
                    go.set()
                try:
                    await go.wait()
                    await asyncio.sleep(0)
                    return "回执"+code
                finally:
                    active.remove(code)

            result = await asyncio.wait_for(w.batch(codes,fetch,capacity,1), 4)
            assert max(peak) == capacity
            assert not active and snapshot == codes and sorted(calls) == sorted(snapshot)
            assert result == ["回执"+code for code in snapshot]
    asyncio.run(trial())


def test_release(w):
    async def trial():
        done = []
        async def query(code):
            try:
                if code == "slow":
                    await asyncio.Event().wait()
                return code
            finally:
                done.append(code)
        got = await asyncio.wait_for(w.batch(["slow","ok"],query,1,0.05), 2)
        assert got == [None,"ok"]
        assert sorted(done) == ["ok","slow"]
        with pytest.raises(ValueError):
            await w.batch(["x"], AsyncMock(side_effect=ValueError), 1, 1)
    asyncio.run(trial())


def test_config(w):
    async def trial():
        fetch = AsyncMock(return_value=1)
        for n,t in [(0,1),(9,1),(True,1),(1,False),(1,0),(1,float("nan")),(2,-0.5)]:
            with pytest.raises(ValueError):
                await w.batch(["a"],fetch,n,t)
        assert await w.batch([],fetch,2,1) == []
        fetch.assert_not_called()
    asyncio.run(trial())


def test_cancel(w):
    async def trial():
        ready = asyncio.Event()
        opened, closed = [], []
        async def fetch(code):
            opened.append(code)
            ready.set()
            try:
                await asyncio.Event().wait()
            finally:
                closed.append(code)
        outer = asyncio.create_task(w.batch(["a","b","c"],fetch,1,8))
        await asyncio.wait_for(ready.wait(),2)
        outer.cancel()
        with pytest.raises(asyncio.CancelledError):
            await asyncio.wait_for(outer, 2)
        assert len(opened) == 1 and closed == opened
    asyncio.run(trial())
