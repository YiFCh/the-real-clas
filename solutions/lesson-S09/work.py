from workbench.cache import key


def distinct(a,b):
    return key(*a)!=key(*b)
