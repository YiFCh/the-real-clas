import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE prefs(k TEXT PRIMARY KEY,v TEXT)")
for value in ["长","短"]:
    db.execute("INSERT INTO prefs VALUES(?,?) ON CONFLICT(k) DO UPDATE SET v=excluded.v", ("a",value))
print(db.execute("SELECT * FROM prefs").fetchall())
db.close()
