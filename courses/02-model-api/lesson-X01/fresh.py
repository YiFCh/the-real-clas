def new_session():
    return {"messages": []}


a = new_session()
b = new_session()
a["messages"].append("A7")
print(a["messages"])
print(b["messages"])
