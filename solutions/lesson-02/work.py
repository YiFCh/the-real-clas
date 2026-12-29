role = "editor"
pages = int("2")
paused = False
allowed = role == "owner" or role == "editor"
if allowed:
    if pages > 0:
        if paused == False:
            pages = pages - 1
print(pages)
