from pydantic import BaseModel
from typing import Optional

class TransactionCreate(BaseModel):
    user_id: str
    amount: int|float
    currency: str = "EUR"
    direction: str = "IN"
    category: str
    note: Optional[str] = None


class TransactionResponse(BaseModel):
    message: str

class TransactionDelete(BaseModel):
    id: str