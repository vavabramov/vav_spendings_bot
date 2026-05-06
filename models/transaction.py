from sqlalchemy import Column, Integer, String, DateTime, Double
from db.base import Base
from core.config import data_base_tables

class Transaction(Base):
    __tablename__ = data_base_tables['trx']

    created_date = Column(DateTime(timezone=True), nullable=False)
    id = Column(String, unique=True, primary_key=True, index=True)
    user_id = Column(String, index=True, nullable=True)
    amount = Column(Double, default=0)
    currency = Column(String, default="EUR")
    direction = Column(String, default="IN")
    category = Column(String, default="Other")
    note= Column(String, nullable=True)
  