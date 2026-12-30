import unittest
from check import load_work

work = load_work("lesson-S02")


import asyncio
from support.limited import limited


async def slow():
    await asyncio.sleep(5)


async def ok():
    return 7


class Limits(unittest.IsolatedAsyncioTestCase):
    async def test_peak(self):
        stats = {"active":0,"peak":0}
        gate = asyncio.Semaphore(2)
        results = await asyncio.gather(*(limited(gate,asyncio.sleep,0.01,1,stats) for _ in range(5)))
        self.assertEqual(len(results),5)
        self.assertEqual(stats,{"active":0,"peak":2})

    async def test_timeout_then_next(self):
        gate = asyncio.Semaphore(1)
        stats = {"active":0,"peak":0}
        self.assertEqual(await limited(gate,asyncio.sleep,4,0.01,stats),"超时")
        self.assertEqual(stats["active"],0)
        self.assertEqual(await work.guarded(gate,slow,0.01),"timeout")
        self.assertEqual(await asyncio.wait_for(work.guarded(gate,ok,1),1),7)

    async def test_cancel(self):
        for sample in [True,False]:
            gate = asyncio.Semaphore(1)
            stats = {"active":0,"peak":0}
            started = asyncio.Event()
            async def waiting(*args):
                started.set()
                await slow()
            job = limited(gate,waiting,"X",3,stats) if sample else work.guarded(gate,waiting,3)
            task = asyncio.create_task(job)
            await asyncio.wait_for(started.wait(),1)
            task.cancel()
            with self.assertRaises(asyncio.CancelledError):
                await task
            self.assertFalse(gate.locked())
            self.assertEqual(stats["active"],0)

    async def test_cancel_in_queue(self):
        gate = asyncio.Semaphore(1)
        async with gate:
            task = asyncio.create_task(work.guarded(gate,ok,1))
            await asyncio.sleep(0)
            task.cancel()
            with self.assertRaises(asyncio.CancelledError):
                await task
            self.assertTrue(gate.locked())
        self.assertFalse(gate.locked())

    async def test_error(self):
        async def bad():
            raise ValueError
        gate = asyncio.Semaphore(1)
        with self.assertRaises(ValueError):
            await work.guarded(gate,bad,1)
        self.assertFalse(gate.locked())
