from mcp.server import MCPServer

server=MCPServer("试验")

@server.tool()
def color(code:str)->str:
    """返回颜色。"""
    return code

print(color("蓝"))
