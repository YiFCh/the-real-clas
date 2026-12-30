import asyncio
import math


async def batch(codes, fetch, capacity, seconds):
    if type(capacity) is not int or not 1 <= capacity <= 8:
        raise ValueError("容量")
    if type(seconds) not in (int, float) or not math.isfinite(seconds) or seconds <= 0:
        raise ValueError("时限")
    shared = asyncio.Semaphore(capacity)

    async def one(code):
        async with shared:
            try:
                return await asyncio.wait_for(fetch(code), timeout=seconds)
            except TimeoutError:
                return None

    jobs = []
    for code in codes:
        jobs.append(one(code))
    return await asyncio.gather(*jobs)
