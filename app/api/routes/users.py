from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.user import ResponseUser, CreateUser
from app.db.session import get_db


router = APIRouter(prefix="/users")


@router.post("", response_model=ResponseUser)
def postUser(user_data: CreateUser, db: Session = Depends(get_db)):
    new_user = User(
        username=user_data.username,
        full_name=user_data.full_name
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user
