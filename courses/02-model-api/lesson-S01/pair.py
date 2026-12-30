import asyncio


async def read(label, trace):
    trace.append("进" + label)
    await asyncio.sleep(0)
    trace.append("出" + label)
    return label


async def main():
    trace = []
    await read("甲", trace)
    await read("乙", trace)
    print(trace)
    trace = []
    result = await asyncio.gather(read("甲", trace), read("乙", trace))
    print(trace)
    print(result)


asyncio.run(main())
