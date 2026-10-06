from fastapi import HTTPException, status
from pwdlib import PasswordHash
import jwt
from datetime import datetime, timedelta
from app.core.config import setting


password_hash = PasswordHash.recommended()


def hash_password(password):
    return password_hash.hash(password)


def verify_password(password, hashed_password):
    return password_hash.verify(password, hashed_password)


def create_access_token(user_id):
    expiration = datetime.now()+timedelta(days=1)
    payload = {
        "sub": str(user_id),
        "exp": expiration
    }

    return jwt.encode(payload, setting.jwt_secret_key, setting.jwt_algorithm)


def decode_jwt(token):
    try:
        return jwt.decode(token, key=setting.jwt_secret_key, algorithms=[setting.jwt_algorithm])
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token has expired.please login again.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
