from sqlalchemy.orm import Session
from models.transaction import Transaction
from datetime import datetime, timezone
import hashlib

current_time = datetime.now(timezone.utc)

def get_trx_by_id(db: Session, id: str):
    return db.query(Transaction).filter(Transaction.id == id).first()


def delete_trx_by_id(db: Session, trx):
    trx = db.query(Transaction).filter(Transaction.id == trx.id).first()
    if trx:
        db.delete(trx)
        db.commit()
    return {'message': f'Transaction {trx.id} Deleted Successfully'}


def trx_id_generator(current_time:str, user_id:str) -> str:
    raw_trx_id = f"{user_id}|{current_time.isoformat()}"
    raw_hash = hashlib.sha256(raw_trx_id.encode()).hexdigest()
    trx_id = f"{raw_hash[:4]}-{raw_hash[4:8]}-{raw_hash[8:12]}-{raw_hash[12:16]}"
    return trx_id


def create_transaction_in_db(db: Session, trx):
    global current_time

    if get_trx_by_id(db, trx.user_id):
        return {'message': 'Transaction Exists'}

    trx_id = trx_id_generator(current_time, trx.user_id)
    db_trx = Transaction(
        created_date = current_time,
        id = trx_id,
        user_id = trx.user_id,
        amount = trx.amount,
        direction = trx.direction,
        category = trx.category,
        note = trx.note,
        currency = trx.currency
    )

    db.add(db_trx)
    db.commit()
    db.refresh(db_trx)

    return {'message': f'Transaction {trx_id} Registered Successfully'}

