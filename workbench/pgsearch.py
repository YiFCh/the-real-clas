from pgvector.psycopg import register_vector
from pgvector import Vector
from workbench.policy import visible, DOCS, DAY
from workbench.vectors import cosine


def fixture():
    rows=[]
    for d in DOCS:
        v=[1,0] if d["topic"]=="退货" else [0,1]
        rows.append(dict(d, v=v))
    return rows


def baseline(shop,day,query):
    allowed=visible(fixture(),shop,day)
    pairs=[(1-cosine(query,x["v"]),x["id"]) for x in allowed]
    return [key for dist,key in sorted(pairs)]


def install(db):
    db.execute("CREATE EXTENSION IF NOT EXISTS vector")
    register_vector(db)
    db.execute("""CREATE TEMP TABLE policies(
        id text primary key, shop text, begins date, ends date, v vector(2))""")
    for row in fixture():
        db.execute("INSERT INTO policies VALUES(%s,%s,%s,%s,%s)",
            (row["id"],row["shop"],row["start"],row["end"],Vector(row["v"])))


def search(db,shop,day,query):
    sql = """SELECT id FROM policies
             WHERE shop=%s AND begins<=%s AND ends>%s
             ORDER BY v <=> %s, id"""
    return [row[0] for row in db.execute(sql,(shop,day,day,Vector(query)))]


if __name__=="__main__":
    print(baseline("north",DAY,[1,0]))
