import asyncio
import sys


async def probe():
    child = await asyncio.create_subprocess_exec(
        sys.executable, "-c", "print(7)", stdout=asyncio.subprocess.PIPE)
    output, _ = await child.communicate()
    print(int(output), child.returncode)


asyncio.run(probe())
