import asyncio


async def wait():
    try:
        await asyncio.sleep(2)
    finally:
        print("清理")


async def demo():
    task = asyncio.create_task(wait())
    await asyncio.sleep(0)
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        print("调用者收到取消")


asyncio.run(demo())
