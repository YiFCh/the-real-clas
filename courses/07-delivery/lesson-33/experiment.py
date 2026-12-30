from contextvars import ContextVar

label = ContextVar("label", default="空")
token = label.set("本次")
print(label.get())
label.reset(token)
print(label.get())
