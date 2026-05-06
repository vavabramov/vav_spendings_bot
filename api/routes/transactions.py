from fastapi import APIRouter, Depends
from schemas.transaction import TransactionCreate, TransactionDelete, TransactionResponse
from services.transactions import create_transaction, delete_transaction
from db.session import SessionLocal
from sqlalchemy.orm import Session

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/create", response_model=TransactionResponse)
def register_transation(trx: TransactionCreate, db: Session = Depends(get_db)):
    return create_transaction(db, trx)


@router.post("/delete", response_model=TransactionResponse)
def drop_transation(trx: TransactionDelete, db: Session = Depends(get_db)):
    return delete_transaction(db, trx)