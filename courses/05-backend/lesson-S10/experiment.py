import sqlite3
db=sqlite3.connect(":memory:")
db.execute("create table jobs(id text primary key)")
for i in range(2):
    cur=db.execute("insert or ignore into jobs values (?)",("v1",))
    print(cur.rowcount)
db.close()
