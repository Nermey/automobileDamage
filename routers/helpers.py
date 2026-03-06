"""Файл содержит вспомогательные функции для сервера приложения"""
from config import settings
from jose import jwt, JWTError
from datetime import datetime, timedelta, UTC
from fastapi import Request, HTTPException


def create_access_token(user_id: int, is_admin: bool):
    """Создать access token

    Args:
        user_id: id пользователя
        is_admin: является ли пользователь админом
    """
    expire = datetime.now(UTC) + timedelta(
        minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
    )

    payload = {
        "user_id": user_id,
        "is_admin": is_admin,
        "exp": expire
    }

    return jwt.encode(
        payload,
        settings.SECRET_KEY,
        algorithm=settings.ALGORITHM,
    )

async def check_access_token(request: Request) -> int:
    """Проверить токен на актуальность

    Args:
        request: запрос
    """
    token = request.cookies.get("access_token")

    if not token:
        raise HTTPException(
            status_code=401,
            detail="Not authenticated"
        )

    try:
        payload = jwt.decode( # автоматически проверяет актуальность
            token,
            settings.SECRET_KEY,
            algorithms=[settings.ALGORITHM]
        )

        user_id = payload.get("user_id")

        if user_id is None:
            raise HTTPException(
                status_code=401,
                detail="Invalid token"
            )

        return user_id

    except JWTError:
        raise HTTPException(
            status_code=401,
            detail="Token invalid or expired"
        )


def open_file(path):
    with open(path, "rb") as file:
        yield from file