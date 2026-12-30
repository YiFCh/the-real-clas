import os
import sqlite3


def pg():
    import psycopg
    return psycopg.connect(host=os.getenv("DESK_DB","127.0.0.1"),
        port=int(os.getenv("DESK_PORT","15439")), dbname="desk",user="desk",
        password=os.environ["DESK_PASSWORD"],connect_timeout=5)


def setup(db):
    db.execute("""CREATE TABLE IF NOT EXISTS tickets (
        id TEXT PRIMARY KEY, owner TEXT NOT NULL, code TEXT NOT NULL)""")
    db.execute("CREATE TABLE IF NOT EXISTS audits (id TEXT PRIMARY KEY REFERENCES tickets(id))")
    db.commit()


def submit(db,key,owner,code,fail=False):
    mark = "?" if isinstance(db,sqlite3.Connection) else "%s"
    try:
        sql = "INSERT INTO tickets VALUES (@,@,@) ON CONFLICT(id) DO NOTHING"
        added = db.execute(sql.replace("@",mark),(key,owner,code)).rowcount
        if fail:
            raise RuntimeError("中断")
        if added:
            db.execute("INSERT INTO audits VALUES ("+mark+")",(key,))
        current = db.execute("SELECT owner,code FROM tickets WHERE id="+mark,(key,)).fetchone()
        if current != (owner,code):
            raise ValueError("幂等键冲突")
        db.commit()
        return added
    except Exception:
        db.rollback()
        raise


if __name__=="__main__":
    db=sqlite3.connect(":memory:")
    setup(db)
    print(submit(db,"d1","lin","A7"),submit(db,"d1","lin","A7"))
    db.close()
