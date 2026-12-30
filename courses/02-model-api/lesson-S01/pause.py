import asyncio


async def one():
    print("开始")
    await asyncio.sleep(0)
    print("继续")
    return 7


job = one()
print("只得到协程")
print(asyncio.run(job))
