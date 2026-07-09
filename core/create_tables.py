from core.database import engine, Base
from models import Match


def create_tables():
    Base.metadata.create_all(bind=engine)
    print("✅ Tables SQLAlchemy créées.")


if __name__ == "__main__":
    create_tables()