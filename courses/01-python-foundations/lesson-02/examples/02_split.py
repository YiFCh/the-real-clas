event = "error"
left = 2
# 先看事件，再决定余额能不能扣。
counts = False
if event == "ok":
    counts = True
if event == "error":
    counts = True
print(counts)
if counts:
    if left > 0:
        left = left - 1
print(left)
