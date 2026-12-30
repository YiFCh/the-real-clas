from mcp import Client


async def view(server,name,code):
    async with Client(server,read_timeout_seconds=10) as client:
        listing=await client.list_tools()
        for tool in listing.tools:
            if tool.name==name:
                response=await client.call_tool(name,{"order_id":code})
                if response.is_error:
                    raise ValueError("调用失败")
                return {"schema":tool.input_schema,"value":response.structured_content["result"]}
        raise ValueError("未登记")
