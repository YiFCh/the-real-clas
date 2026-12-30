routes={}
def remember(fn):
    routes["page"]=fn
    return fn

@remember
def hello():
    return "收到"

print(routes["page"]())
