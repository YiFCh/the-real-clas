"""第15课工程拆分版：先看 step05_simple.py 的单文件流程，再读本文件。"""

# 每个导入的函数只负责一个步骤，函数定义本身不会执行。
from step05a_request import read_call           # 取出并验证一次工具请求
from step05b_decode import decode               # 将 JSON 参数文本转换为 Python 值
from step05c_scope import checked_order         # 校验参数形状、订单号、授权范围
from step05d_dispatch import tools, run_tool, query_order, query_eta  # 工具白名单及查询
from step05e_reply import make_reply           # 构造带原调用编号的 tool 消息


def execute(name, raw, allowed_order):
    """接收工具名、参数 JSON、服务端允许的订单号，返回公开的处理结果。"""
    # 不信任模型建议；工具必须是字符串，而且必须在白名单中。
    if not isinstance(name, str) or name not in tools:
        return "拒绝：工具未开放"
    try:
        arguments = decode(raw)  # JSON 字符串 -> Python 对象
        order_id = checked_order(arguments, allowed_order)  # 校验后得到订单号
    except ValueError as error:
        return "拒绝：" + str(error)  # 参数/权限错误：没有执行工具
    return run_tool(name, order_id)  # 各项检查成功，才真正执行查询


def handle_one(message, allowed_order):
    """处理一条模型助手消息（模拟 API 返回），输出一条配对的工具消息。"""
    call = read_call(message)   # 从 tool_calls 列表取出有效的唯一调用
    function = call["function"]  # 内层字典，包含工具名称和 JSON 参数
    # execute 的返回值就是准备回传给模型的公开内容。
    content = execute(function.get("name"), function.get("arguments"), allowed_order)
    # 使用模型本次请求的编号配对结果，不要用订单号代替编号。
    return make_reply(call["id"], content)


# 直接运行此文件时，从下面的演示开始；被别的模块导入时不运行演示。
if __name__ == "__main__":
    user = {"role": "user", "content": "A7 发货了吗？"}  # 用户的原始消息

    # 模拟大模型 API 生成的工具建议。function 是字典，而非 Python 函数。
    function = {"name": "query_order", "arguments": '{"order_id":"A7"}'}
    # c17 是这次工具调用的编号；function 对应上一行定义的字典。
    call = {"id": "c17", "type": "function", "function": function}
    # 模型可以提出多次工具调用，所以 tool_calls 是列表；本课限定只处理一次调用。
    assistant = {"role": "assistant", "tool_calls": [call]}
    messages = [user, assistant]  # 已有的两条对话消息（未执行工具）

    # 处理模型建议，"A7" 是应用提供的可信授权范围，不是模型决定的。
    reply = handle_one(assistant, "A7")
    messages.append(reply)  # 增加第三条消息：工具执行结果或拒绝回执
    print("待回传", messages[2])  # 第三条消息的列表下标为 2
    print("消息条数", len(messages))  # 实际应用会把这些消息再发送给模型
