from sqlalchemy import select
from sqlalchemy.orm import Session
from workbench.orm import Ticket


def ids(engine,user):
    with Session(engine) as s:
        return list(s.scalars(select(Ticket.id).where(Ticket.owner==user).order_by(Ticket.id)))
