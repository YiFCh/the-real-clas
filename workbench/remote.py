import asyncio
import sys
from mcp import StdioServerParameters
from workbench.discovery import view
from workbench.dispatch import parse_call
from workbench.protocol import proposal

SERVER = StdioServerParameters(command=sys.executable,
                               args=["-m", "workbench.mcp_tools", "--stdio"])


async def dispatch(msg, who, budget, server=SERVER, timeout=15):
    if who != ("lin", "north"):
        return "拒绝"
    try:
        item = parse_call(msg)
    except ValueError:
        return "参数错误"
    key = item["id"]
    if key in budget["seen"]:
        return "重复"
    if budget["left"] <= 0:
        return "耗尽"
    budget["seen"].add(key)
    budget["left"] -= 1
    try:
        reply = await asyncio.wait_for(view(server, item["name"], item["code"]), timeout)
    except TimeoutError:
        return "超时"
    except Exception:
        # 在进程边界隐藏 SDK 传输错误，禁止回退到越权的本地查询。
        return "工具不可用"
    return {"role":"tool", "tool_call_id":key, "content":reply["value"]}


if __name__ == "__main__":
    msg = proposal("query_order", "A7", "c1")
    print(asyncio.run(dispatch(msg, ("lin", "north"), {"left":1,"seen":set()})))
