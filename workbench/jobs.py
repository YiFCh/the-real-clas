import sqlite3


def enqueue(db,key,text):
    with db:
        db.execute("CREATE TABLE IF NOT EXISTS jobs(id TEXT PRIMARY KEY, body TEXT, state TEXT)")
        db.execute("CREATE TABLE IF NOT EXISTS articles(id TEXT PRIMARY KEY, body TEXT)")
        db.execute("INSERT OR IGNORE INTO jobs VALUES(?,?,'queued')",(key,text))
        if db.execute("SELECT body FROM jobs WHERE id=?",(key,)).fetchone()[0]!=text:
            raise ValueError("版本冲突")


def status(db,key):
    return db.execute("SELECT state FROM jobs WHERE id=?",(key,)).fetchone()[0]


def worker(db,key,parse):
    with db:
        claimed=db.execute("""UPDATE jobs SET state='running'
            WHERE id=? AND state IN ('queued','failed')""",(key,))
        if not claimed.rowcount:
            return
    text=db.execute("SELECT body FROM jobs WHERE id=?",(key,)).fetchone()[0]
    try:
        clean=parse(text)
        if not clean:
            raise ValueError("空内容")
        with db:
            db.execute("INSERT INTO articles VALUES(?,?)",(key,clean))
            db.execute("UPDATE jobs SET state='done' WHERE id=?",(key,))
    except Exception:
        with db:
            db.execute("UPDATE jobs SET state='failed' WHERE id=?",(key,))
        raise


if __name__=="__main__":
    db=sqlite3.connect(":memory:")
    enqueue(db,"north:N2"," 退货说明 ")
    print(status(db,"north:N2"))
    worker(db,"north:N2",str.strip)
    print(status(db,"north:N2"))
    db.close()
