import asyncio


async def limited(gate, fetch, code, seconds, stats):
    async with gate:
        stats["active"] = stats["active"] + 1
        if stats["active"] > stats["peak"]:
            stats["peak"] = stats["active"]
        try:
            return await asyncio.wait_for(fetch(code), timeout=seconds)
        except TimeoutError:
            return "超时"
        finally:
            stats["active"] = stats["active"] - 1


async def demo():
    from support.lookups import order
    gate = asyncio.Semaphore(2)
    stats = {"active": 0, "peak": 0}
    first = limited(gate, order, "A7", 1, stats)
    second = limited(gate, order, "B2", 1, stats)
    third = limited(gate, order, "C3", 1, stats)
    print(await asyncio.gather(first, second, third))
    print(stats)


if __name__ == "__main__":
    asyncio.run(demo())
