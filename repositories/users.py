from sqlalchemy.orm import Session
from models.user import User
from datetime import datetime, timezone
import hashlib

current_time = datetime.now(timezone.utc)

# def get_user_by_external_id(db: Session, external_id: str):
#     return db.query(User).filter(User.external_id == external_id).first()


def user_id_generator(current_time:str, user_name:str) -> str:
    raw_user_id = f"{user_name}|{current_time.isoformat()}"
    raw_hash = hashlib.sha256(raw_user_id.encode()).hexdigest()
    user_id = f"{raw_hash[:4]}-{raw_hash[4:8]}-{raw_hash[8:12]}-{raw_hash[12:16]}"
    return user_id


def create_user_in_db(db: Session, user):
    global current_time

    new_user = {
        "created_date": current_time,
        "id": user_id_generator(current_time, user.user_name),
        "user_id": user.user_id,
        "user_name": user.user_name,
        "nickname": user.nickname,
        "source": user.source,
        "phone_number": user.phone_number,
        "currency": user.currency
    }

    db_user = User(
        created_date = current_time,
        id = user_id_generator(current_time, user.user_name),
        user_id = user.user_id,
        user_name = user.user_name,
        nickname = user.nickname,
        source = user.source,
        phone_number = user.phone_number,
        currency = user.currency
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return new_user

