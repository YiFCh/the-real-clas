from pathlib import PurePosixPath


def deployable(path):
    p=PurePosixPath(path)
    if str(p)!=path or p.parent!=PurePosixPath("/data"):
        return False
    return p.suffix==".db"
