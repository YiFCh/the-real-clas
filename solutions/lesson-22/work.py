from workbench.index import search, snapshot, DOCS


def candidates(shop,day,q):
    return [key for score,key in search(snapshot(DOCS),shop,day,q)]
