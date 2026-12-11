from sqlalchemy import Column, Integer, String
from app.database.connection import Base


class Repository(Base):
    __tablename__ = "repositories"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    github_url = Column(String(2048), nullable=False)
