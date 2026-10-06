from fastapi import APIRouter, Depends, Request
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from app.api.deps import get_current_user
from app.core.security import decode_jwt
from app.models.user import User
from app.db.session import get_db
from app.schemas.user import GetMeResponse


router = APIRouter(prefix="/users")


@router.get('/me', response_model=GetMeResponse)
def get_me(user: User = Depends(get_current_user)):
    return user
