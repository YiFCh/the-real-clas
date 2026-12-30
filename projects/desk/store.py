"""授权、订单、政策和写操作的最终校验都在数据库边界内。"""
from contextlib import contextmanager
from pathlib import Path
import sqlite3
from uuid import uuid4

from workbench.policy import DAY, DOCS

SCHEMA = """
CREATE TABLE IF NOT EXISTS members(
  actor TEXT PRIMARY KEY, shop TEXT NOT NULL, enabled INTEGER NOT NULL,
  can_submit INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS orders(
  shop TEXT, code TEXT, owner TEXT NOT NULL,
  status TEXT NOT NULL CHECK(status IN ('未发货','已发货')), PRIMARY KEY(shop, code));
CREATE TABLE IF NOT EXISTS policies(
  ref TEXT PRIMARY KEY, shop TEXT, topic TEXT, start TEXT, end TEXT, body TEXT);
CREATE TABLE IF NOT EXISTS events(
  seq INTEGER PRIMARY KEY, trace TEXT, stage TEXT, outcome TEXT, quantity INTEGER,
  created INTEGER DEFAULT(unixepoch()));
CREATE TABLE IF NOT EXISTS drafts(
  id TEXT PRIMARY KEY, actor TEXT NOT NULL, shop TEXT NOT NULL, code TEXT NOT NULL,
  snapshot TEXT NOT NULL, expires INTEGER NOT NULL, decision TEXT NOT NULL,
  trace TEXT NOT NULL UNIQUE);
CREATE TABLE IF NOT EXISTS tickets(
  draft TEXT PRIMARY KEY REFERENCES drafts(id),
  actor TEXT, shop TEXT, code TEXT, action TEXT CHECK(action='人工复核'));
"""


class Invisible(Exception):
    """对外统一隐藏不存在、无权和已撤销。"""


class Conflict(Exception):
    """过期、已改变或已有相反决定，需要重新发起。"""


class Store:
    def __init__(self, directory):
        self.root = Path(directory)
        self.path = self.root / "desk.sqlite3"

    @contextmanager
    def connection(self, *, write=False):
        db = sqlite3.connect(self.path, timeout=5)
        db.row_factory = sqlite3.Row
        try:
            db.execute("PRAGMA foreign_keys = ON")
            with db:
                db.execute("BEGIN IMMEDIATE" if write else "BEGIN")
                yield db
        finally:
            db.close()

    def setup(self, *, seed=False):
        self.root.mkdir(exist_ok=True, parents=True)
        with self.connection(write=True) as db:
            for statement in SCHEMA.split(";"):
                if statement.strip():
                    db.execute(statement)
            if seed:
                # 明确的教学初始化，禁止每次服务启动时重新授予已撤销的权限。
                if db.execute("SELECT 1 FROM members").fetchone():
                    raise Conflict("已有数据")
                db.executemany("INSERT INTO members VALUES(?,?,?,?)", [
                    ("lin", "north", 1, 1), ("mei", "north", 1, 0), ("yan", "south", 1, 1)])
                db.executemany("INSERT INTO orders VALUES(?,?,?,?)", [
                    ("north", "A7", "lin", "未发货"), ("north", "B2", "mei", "已发货"),
                    ("north", "D41", "lin", "已发货"), ("north", "R82", "mei", "未发货"),
                    ("south", "A7", "yan", "已发货")])
                db.executemany("INSERT INTO policies VALUES(:id,:shop,:topic,:start,:end,:text)", DOCS)

    @staticmethod
    def _shop(db, actor, *, submit=False):
        row = db.execute("SELECT shop,can_submit FROM members WHERE actor=? AND enabled=1",
                         (actor,)).fetchone()
        if not row or (submit and not row["can_submit"]):
            raise Invisible
        return row["shop"]

    def authorize(self, actor, *, submit=False):
        with self.connection() as db:
            return self._shop(db, actor, submit=submit)

    @staticmethod
    def _order(db, shop, actor, code):
        row = db.execute("SELECT status FROM orders WHERE shop=? AND owner=? AND code=?",
                         (shop, actor, code)).fetchone()
        if not row:
            raise Invisible
        return row["status"]

    def shipping(self, actor, code):
        with self.connection() as db:
            return self._order(db, self._shop(db, actor), actor, code)

    def policy(self, actor, tool):
        topic = {"returns": "退货", "freight": "运费"}[tool]
        with self.connection() as db:
            rows = db.execute(
                """SELECT ref AS id, body AS text FROM policies
                   WHERE shop=? AND topic=? AND start<=? AND end>? LIMIT 2""",
                (self._shop(db, actor), topic, DAY, DAY)).fetchall()
        # 同一主题两个版本同时生效同样不能凭顺序猜测。
        return dict(rows[0]) if len(rows) == 1 else None

    @staticmethod
    def _event(db, trace, stage, outcome, quantity=0):
        db.execute("INSERT INTO events(trace,stage,outcome,quantity) VALUES(?,?,?,?)",
                   (trace, stage, outcome, quantity))

    def event(self, *args):
        with self.connection(write=True) as db:
            self._event(db, *args)

    def draft(self, actor, code, snapshot, trace, now):
        key = uuid4().hex
        with self.connection(write=True) as db:
            shop = self._shop(db, actor, submit=True)
            if self._order(db, shop, actor, code) != snapshot:
                raise Conflict
            db.execute("INSERT INTO drafts VALUES(?,?,?,?,?,?,'pending',?)",
                       (key, actor, shop, code, snapshot, now + 300, trace))
            self._event(db, trace, "draft", "pending")
        return key

    def _checked(self, db, actor, key, now):
        shop = self._shop(db, actor, submit=True)
        row = db.execute("SELECT * FROM drafts WHERE actor=? AND shop=? AND id=?",
                         (actor, shop, key)).fetchone()
        if not row:
            raise Invisible
        status = self._order(db, shop, actor, row["code"])
        if row["decision"] == "pending" and (now >= row["expires"] or status != row["snapshot"]):
            raise Conflict
        return row

    def inspect(self, actor, key, now):
        with self.connection() as db:
            return dict(self._checked(db, actor, key, now))

    def decide(self, actor, key, agree, now):
        if type(agree) is not bool:
            raise ValueError("需要明确的布尔值")
        decision = "submitted" if agree else "rejected"
        with self.connection(write=True) as db:
            row = self._checked(db, actor, key, now)
            if row["decision"] != "pending":
                if row["decision"] != decision:
                    raise Conflict
                return decision
            if agree:
                db.execute("INSERT INTO tickets VALUES(?,?,?,?,'人工复核')",
                           (key, actor, row["shop"], row["code"]))
            db.execute("UPDATE drafts SET decision=? WHERE id=?", (decision, key))
            self._event(db, row["trace"], "approval", decision)
        return decision
