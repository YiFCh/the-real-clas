from workbench.pgsearch import baseline


def first(shop,day,v):
    rows=baseline(shop,day,v)
    return rows[0] if rows else None
