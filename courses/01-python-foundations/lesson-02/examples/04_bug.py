event = "skip"
left = 2
if (event == "ok" or "error") and left > 0:
    left = left - 1
print(left)
