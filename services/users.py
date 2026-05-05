from repositories.users import register_user
from sqlalchemy.orm import Session
from repositories.users import create_user_in_db

def create_user(db: Session, user):
    # existing = get_user_by_external_id(db, user.external_id)
    # if existing:
    #     return existing  # or raise error

    return create_user_in_db(db, user)