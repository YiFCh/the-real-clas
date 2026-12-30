from workbench.orders import lookup, public


def visible(user, shop, code):
    return public(lookup(user, shop, code, "status"))
