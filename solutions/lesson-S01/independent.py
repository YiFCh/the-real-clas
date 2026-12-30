import asyncio


async def safe_read(read, code):
    try:
        return await read(code)
    except TimeoutError:
        return None


async def pair(code, allowed, stock, parcel):
    if allowed is not True:
        raise PermissionError
    results = await asyncio.gather(safe_read(stock, code), safe_read(parcel, code))
    return {"stock": results[0], "parcel": results[1]}
