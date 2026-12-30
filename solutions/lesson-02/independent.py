role = "editor"
pages = "03"
paused = False
left = int(pages)
eligible = role == "owner" or role == "editor"
allowed = eligible and paused == False and left > 0
if allowed:
    left = left - 1
print(allowed)
print(left)
