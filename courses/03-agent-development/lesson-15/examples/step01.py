def query_order(order_id):
    # 先用两条虚构记录代替数据库。
    orders = {"A7": "未发货", "B2": "已发货"}
    return orders[order_id]


status = query_order("A7")
print(status)
