from mcp.server import MCPServer
from workbench.orders import lookup,public

server=MCPServer("客服只读实验")


@server.tool()
def query_order(order_id:str)->str:
    """查询发货状态。"""
    return public(lookup("lin","north",order_id,"status"))


@server.tool()
def query_eta(order_id:str)->str:
    """查询预计送达时间。"""
    return public(lookup("lin","north",order_id,"eta"))


if __name__=="__main__":
    import sys
    if sys.argv[1:]==["--stdio"]:
        server.run(transport="stdio")
    else:
        import asyncio
        from workbench.discovery import view
        print(asyncio.run(view(server,"query_order","A7")))
