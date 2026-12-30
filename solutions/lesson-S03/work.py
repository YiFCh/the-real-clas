from workbench.router import build


def run(s, queue):
    return build().invoke({"session":s,"queue":queue})["session"]
