from sqlalchemy import create_engine,select
from sqlalchemy.orm import DeclarativeBase,Mapped,mapped_column,Session


class Base(DeclarativeBase):
    pass


class Ticket(Base):
    __tablename__="tickets"
    id: Mapped[str]=mapped_column(primary_key=True)
    owner: Mapped[str]
    code: Mapped[str]


def codes(engine,user):
    stmt=select(Ticket.code).where(Ticket.owner==user).order_by(Ticket.id)
    with Session(engine) as session:
        return list(session.scalars(stmt))


def example():
    engine=create_engine("sqlite://")
    Base.metadata.create_all(engine)
    with Session(engine) as s:
        with s.begin():
            s.add(Ticket(id="d1",owner="lin",code="A7"))
    return engine


if __name__=="__main__":
    print(codes(example(),"lin"))
