def total(db):
    return [db.execute("SELECT count(*) FROM tickets").fetchone()[0],
            db.execute("SELECT count(*) FROM audits").fetchone()[0]]
