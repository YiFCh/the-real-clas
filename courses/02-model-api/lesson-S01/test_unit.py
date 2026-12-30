import unittest
from check import load_work

work = load_work("lesson-S01")


import asyncio
from support.lookups import parallel, serial


class Waits(unittest.IsolatedAsyncioTestCase):
    async def test_equivalent(self):
        self.assertEqual(await serial("B2"), await parallel("B2"))

    async def test_overlap_and_order(self):
        ready = asyncio.Event()
        async def left():
            await ready.wait()
            return "left"
        async def right():
            ready.set()
            return "right"
        result = await asyncio.wait_for(work.join(left,right), 2)
        self.assertEqual(result, ["left","right"])

    async def test_error(self):
        async def bad():
            raise ValueError("missing")
        with self.assertRaises(ValueError):
            await work.join(bad,bad)
