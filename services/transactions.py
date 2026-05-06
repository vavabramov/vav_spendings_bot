from sqlalchemy.orm import Session
from repositories.transactions import create_transaction_in_db

def create_transaction(db: Session, user):
    # existing = get_user_by_external_id(db, user.external_id)
    # if existing:
    #     return existing  # or raise error

    return create_transaction_in_db(db, user)