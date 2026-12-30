import sqlite3
from contextlib import closing


def preference(path, actor, now, action="read", style=None, consent=False):
    user, shop = actor
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("""CREATE TABLE IF NOT EXISTS prefs(
            owner TEXT, shop TEXT, style TEXT, origin TEXT, expires INTEGER,
            PRIMARY KEY(owner,shop))""")
        db.execute("DELETE FROM prefs WHERE expires<=?", (now,))
        if action == "forget":
            db.execute("DELETE FROM prefs WHERE owner=? AND shop=?", actor)
        elif action == "save":
            if consent is not True:
                raise ValueError("未同意")
            if style not in ("简短", "详细"):
                raise ValueError("不保存自由文本")
            db.execute("""INSERT INTO prefs VALUES(?,?,?,?,?)
                ON CONFLICT(owner,shop) DO UPDATE SET style=excluded.style,
                origin=excluded.origin, expires=excluded.expires""",
                (user,shop,style,"本人设置",now+86400))
        elif action != "read":
            raise ValueError("未知动作")
        return db.execute("SELECT style,origin,expires FROM prefs WHERE owner=? AND shop=?",
                          actor).fetchone()


if __name__ == "__main__":
    from tempfile import TemporaryDirectory
    with TemporaryDirectory() as root:
        path = root + "/prefs.db"
        for op in ("save","read","forget"):
            print(preference(path, ("lin","north"), 10, op, "简短", True))
