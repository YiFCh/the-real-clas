def query_order(order_id):
    print("执行工具 query_order", order_id)
    orders = {"A7": "未发货", "B2": "已发货"}
    return orders[order_id]


def query_eta(order_id):
    print("执行工具 query_eta", order_id)
    estimates = {"A7": "待发货后更新", "B2": "预计明日送达"}
    return estimates[order_id]


# 只允许这两个只读函数。这里保存函数本身，暂时不执行。
tools = {"query_order": query_order, "query_eta": query_eta}

# 只做分发实验，暂时假定参数可靠。
name = "query_eta"
if name in tools:
    selected = tools[name]
    result = selected("A7")
    print("查询结果", result)
else:
    print("拒绝未知工具")
