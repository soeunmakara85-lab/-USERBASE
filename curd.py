
from sqlalchemy.orm import Session

import model
import schemas


# CREATE USER
def create_user(db: Session, user: schemas.UserCreate):
    db_user = model.UserDB(
        name=user.name,
        email=user.email
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user


# GET ALL USERS
def get_users(db: Session):
    users = db.query(model.UserDB).all()
    return users


# GET USER BY ID
def get_user(db: Session, user_id: int):
    user = db.query(model.UserDB).filter(
        model.UserDB.id == user_id
    ).first()

    return user


# UPDATE USER
def update_user(db: Session, user_id: int, user: schemas.UpdateUser):
    db_user = get_user(db, user_id)

    if db_user is None:
        return None

    db_user.name = user.name
    db_user.email = user.email

    db.commit()
    db.refresh(db_user)

    return db_user


# DELETE USER
def delete_user(db: Session, user_id: int):
    user = get_user(db, user_id)

    if user is None:
        return None

    db.delete(user)
    db.commit()

    return user
