def query_order(order_id):
    print("进入查询函数", order_id)
    orders = {"A7": "未发货", "B2": "已发货"}
    return orders[order_id]


# 手写的模型建议，暂时只保留两个字段。
suggestion = {"name": "query_order", "order_id": "A7"}
print("收到建议", suggestion["name"])

if suggestion["name"] == "query_order":
    status = query_order(suggestion["order_id"])
    print("查询结果", status)
else:
    print("拒绝未知工具")
