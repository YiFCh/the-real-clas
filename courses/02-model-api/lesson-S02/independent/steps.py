"""每次只运行一个独立实验，在命令末尾给出步骤名。"""
import sys



def step_gate():
    import asyncio
    async def demo():
        gate = asyncio.Semaphore(1)
        async with gate:
            print(gate.locked())
            print(asyncio.Semaphore(1).locked())
        print(gate.locked())
    asyncio.run(demo())


def step_batch():
    import asyncio
    async def value(n):
        await asyncio.sleep(0)
        return n + 1
    async def demo():
        jobs = []
        for n in [4, 7, 4]:
            jobs.append(value(n))
        print(await asyncio.gather(*jobs))
    asyncio.run(demo())


def step_timeout():
    import asyncio
    async def demo():
        gate = asyncio.Semaphore(1)
        async with gate:
            try:
                await asyncio.wait_for(asyncio.Event().wait(), 0.01)
            except TimeoutError:
                print("超时", gate.locked())
        print("退出", gate.locked())
    asyncio.run(demo())


if __name__ == "__main__":
    steps = {'gate': step_gate, 'batch': step_batch, 'timeout': step_timeout}
    steps[sys.argv[1]]()
