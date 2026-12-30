import asyncio


async def order(code):
    await asyncio.sleep(0.02)
    return "订单 " + code


async def shipping(code):
    await asyncio.sleep(0.01)
    return "物流 " + code


async def serial(code):
    left = await order(code)
    right = await shipping(code)
    return [left, right]


async def parallel(code):
    return await asyncio.gather(order(code), shipping(code))


async def demo():
    print(await serial("A7"))
    print(await parallel("A7"))


if __name__ == "__main__":
    asyncio.run(demo())
