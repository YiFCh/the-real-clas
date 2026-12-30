import sqlite3


def setup(db):
    db.execute("CREATE TABLE users(id TEXT PRIMARY KEY, name TEXT NOT NULL)")
    db.execute("CREATE TABLE actions(uid TEXT REFERENCES users(id), ts INTEGER, action TEXT)")
    db.execute("CREATE INDEX timeline ON actions(uid,ts)")
    db.execute("INSERT INTO users VALUES (?,?)",("u","林"))
    db.executemany("INSERT INTO actions VALUES (?,?,?)",[
        ("u",10,"查询"),("u",20,"转人工")])


def history(db,uid,since):
    return db.execute("""
        SELECT users.name, actions.ts, actions.action
        FROM users JOIN actions ON users.id=actions.uid
        WHERE users.id=? AND actions.ts>=?
        ORDER BY actions.ts
    """,(uid,since)).fetchall()


if __name__=="__main__":
    db=sqlite3.connect(":memory:")
    setup(db)
    print(history(db,"u",15))
    db.close()
