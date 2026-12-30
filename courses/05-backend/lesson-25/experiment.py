import sqlite3
db=sqlite3.connect(":memory:")
print(db.execute("select ? + ?",(3,5)).fetchone())
db.close()
