from sqlalchemy import create_engine,text
engine=create_engine("sqlite://")
with engine.connect() as c:
    print(c.execute(text("select 1")).scalar())
