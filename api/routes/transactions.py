from fastapi import APIRouter, Depends
from schemas.transaction import TransactionCreate, TransactionResponse
from services.transactions import create_transaction
from db.session import SessionLocal
from sqlalchemy.orm import Session

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/", response_model=TransactionResponse)
def register_transation(trx: TransactionCreate, db: Session = Depends(get_db)):
    return create_transaction(db, trx)