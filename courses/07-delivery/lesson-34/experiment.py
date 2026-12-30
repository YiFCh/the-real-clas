from pathlib import PurePosixPath

p = PurePosixPath("/data") / "desk.db"
print(p.is_absolute(), p.parent, p.name)
