from pydantic import BaseModel
from typing import Optional

class UserCreate(BaseModel):
    user_id: Optional[str] = None
    user_name: str
    nickname: str
    source: str
    phone_number: Optional[str] = None
    currency: str = "EUR"


class UserResponse(BaseModel):
    id: str
    user_id: str
    user_name: str
    nickname: str
    source: str
    phone_number: Optional[str] = None
    currency: str