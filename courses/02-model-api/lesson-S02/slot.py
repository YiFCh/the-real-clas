import asyncio


async def demo():
    gate = asyncio.Semaphore(1)
    await gate.acquire()
    try:
        print(gate.locked())
    finally:
        gate.release()
    print(gate.locked())
    async with gate:
        print(gate.locked())
    print(gate.locked())


asyncio.run(demo())
