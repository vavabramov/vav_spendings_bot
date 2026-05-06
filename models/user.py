from sqlalchemy import Column, Integer, String, DateTime
from db.base import Base
from core.config import data_base_tables

class User(Base):
    __tablename__ = data_base_tables['users']

    created_date = Column(DateTime(timezone=True), nullable=False)
    id = Column(String, unique=True, primary_key=True, index=True)
    user_id = Column(String, unique=True, index=True, nullable=True)
    user_name = Column(String, nullable=True)
    nickname = Column(String, nullable=True)
    source = Column(String, default="Telegram")
    phone_number = Column(String, nullable=True)
    currency = Column(String, default="EUR")