from workbench.first_graph import build


def show(code):
    result = build().invoke({"code":code,"left":1})
    return [result["reply"].tool_call_id, result["reply"].content, result["left"]]
