"""每次只运行一个独立实验，在命令末尾给出步骤名。"""
import sys



def step_overlap():
    import asyncio
    async def read():
        print("执行")
        return 3
    async def demo():
        pending = read()
        print("已创建")
        print(await pending)
    asyncio.run(demo())


def step_event():
    import asyncio
    async def demo():
        ready = asyncio.Event()
        async def first():
            await ready.wait()
            return "第一路"
        async def second():
            ready.set()
            return "第二路"
        print(await asyncio.gather(first(), second()))
    asyncio.run(demo())


def step_partial():
    import asyncio
    async def slow():
        raise TimeoutError
    async def visible(read):
        try:
            return await read()
        except TimeoutError:
            return None
    print(asyncio.run(visible(slow)))


if __name__ == "__main__":
    steps = {'overlap': step_overlap, 'event': step_event, 'partial': step_partial}
    steps[sys.argv[1]]()
