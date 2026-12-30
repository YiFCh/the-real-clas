import sqlite3
c=sqlite3.connect(":memory:")
c.execute("create table t(x int)")
c.execute("insert into t values(1)")
c.rollback()
print(c.execute("select count(*) from t").fetchone())
c.close()
