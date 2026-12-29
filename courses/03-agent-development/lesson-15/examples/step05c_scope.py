def checked_order(arguments, allowed_order):
    if not isinstance(arguments, dict):
        raise ValueError("只接受 order_id")
    if len(arguments) != 1:
        raise ValueError("只接受 order_id")
    if "order_id" not in arguments:
        raise ValueError("只接受 order_id")
    order_id = arguments["order_id"]
    if not isinstance(order_id, str):
        raise ValueError("订单号需为非空文本")
    if not order_id.strip():
        raise ValueError("订单号需为非空文本")
    if order_id != allowed_order:
        raise ValueError("不在本次授权范围")
    return order_id


if __name__ == "__main__":
    print(checked_order({"order_id": "A7"}, "A7"))
