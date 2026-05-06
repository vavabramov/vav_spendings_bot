from sqlalchemy.orm import Session
from repositories.transactions import create_transaction_in_db, delete_trx_by_id

def create_transaction(db: Session, user):
    return create_transaction_in_db(db, user)


def delete_transaction(db: Session, trx):
    return delete_trx_by_id(db, trx)