import asyncio


async def guarded(gate, fetch, seconds):
    async with gate:
        try:
            return await asyncio.wait_for(fetch(), timeout=seconds)
        except TimeoutError:
            return "timeout"
