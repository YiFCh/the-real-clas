import asyncio


async def join(left, right):
    return await asyncio.gather(left(), right())
