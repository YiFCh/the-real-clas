from uuid import uuid4
from contextlib import closing
import sqlite3

print(len(uuid4().hex))
with closing(sqlite3.connect(":memory:")) as db:
    print(db.execute("select 1").fetchone())
