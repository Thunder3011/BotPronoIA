from sqlalchemy.orm import Session


class BaseRepository:

    def __init__(self, session: Session):
        self.session = session

    def add(self, entity):
        self.session.add(entity)
        return entity

    def commit(self):
        self.session.commit()

    def refresh(self, entity):
        self.session.refresh(entity)

    def delete(self, entity):
        self.session.delete(entity)

    def rollback(self):
        self.session.rollback()