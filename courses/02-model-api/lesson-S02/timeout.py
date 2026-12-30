import asyncio


async def demo():
    try:
        await asyncio.wait_for(asyncio.sleep(2), timeout=0.01)
    except TimeoutError:
        print("超时")


asyncio.run(demo())
