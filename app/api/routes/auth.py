from fastapi import APIRouter, Depends, status, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.core.security import create_access_token, hash_password, verify_password
from app.db.session import get_db
from app.models.user import User
from app.schemas.auth import LoginResponse, RegisterRequest, RegisterResponse


router = APIRouter(prefix="/auth")


@router.post('/login', response_model=LoginResponse)
def login(form: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user_exists = db.scalar(select(User).where(User.username == form.username))
    if not user_exists:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Incorrect your username or password")

    verified_pass = verify_password(form.password, user_exists.hashed_password)
    if not verified_pass:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Incorrect your username or password")

    token = create_access_token(user_exists.id)

    return {
        "token": token,
        "token_type": "BEARER"
    }


@router.post('/register', response_model=RegisterResponse, status_code=status.HTTP_201_CREATED)
def register(user_data: RegisterRequest, db: Session = Depends(get_db)):
    stmt = select(User).where(User.username == user_data.username)
    user_exists = db.scalar(stmt)
    if user_exists:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="This username already exists")

    hashed_password = hash_password(user_data.password)

    new_user = User(username=user_data.username, hashed_password=hashed_password, full_name=user_data.full_name)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user
