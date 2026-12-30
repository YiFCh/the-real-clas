from workbench.policy import visible,DOCS


def ids(shop,day):
    result=[]
    for d in visible(DOCS,shop,day):
        result.append(d["id"])
    return result
