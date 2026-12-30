# 只计量两路本地模拟等待，不含模型调用。
import asyncio
import time
from support.lookups import serial, parallel


async def measure(action):
    times = []
    for attempt in range(3):
        start = time.perf_counter()
        result = await action("A7")
        times.append(round((time.perf_counter() - start) * 1000, 2))
    print(result, times)


async def main():
    await measure(serial)
    await measure(parallel)


if __name__ == "__main__":
    asyncio.run(main())
