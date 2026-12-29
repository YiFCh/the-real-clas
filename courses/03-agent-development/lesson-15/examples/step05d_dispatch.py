def query_order(order_id):
    print("执行工具 query_order", order_id)
    orders = {"A7": "未发货", "B2": "已发货"}
    return orders[order_id]


def query_eta(order_id):
    print("执行工具 query_eta", order_id)
    estimates = {"A7": "待发货后更新", "B2": "预计明日送达"}
    return estimates[order_id]


tools = {"query_order": query_order, "query_eta": query_eta}


def run_tool(name, order_id):
    # 调用方已核对工具名和授权。
    selected = tools[name]
    try:
        return selected(order_id)
    except KeyError:
        return "查询失败：没有可用记录"


if __name__ == "__main__":
    print(run_tool("query_order", "A7"))
