import asyncio
import time


async def slow():
    print("占用")
    time.sleep(0.01)
    print("释放")


async def other():
    print("另一条")


async def main():
    await asyncio.gather(slow(), other())


asyncio.run(main())
