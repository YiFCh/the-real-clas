import sqlite3

db = sqlite3.connect(":memory:")
db.execute("create table events(id text primary key)")
for i in range(2):
    db.execute("insert or ignore into events values (?)", ("a",))
db.commit()
print(db.execute("select count(*) from events").fetchone()[0])
db.close()
