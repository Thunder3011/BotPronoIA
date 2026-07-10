from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func

from core.database import Base


class ImportLog(Base):
    __tablename__ = "import_logs"

    id = Column(Integer, primary_key=True, index=True)

    source = Column(String, nullable=False)
    competition = Column(String, nullable=True)
    season = Column(String, nullable=True)
    file_path = Column(String, nullable=True)

    status = Column(String, nullable=False, default="PENDING")
    rows_count = Column(Integer, default=0)
    error_message = Column(String, nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    finished_at = Column(DateTime(timezone=True), nullable=True)