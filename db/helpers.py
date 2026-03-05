"""файл содержит вспомогательные функции для работы с БД"""
from passlib.context import CryptContext


pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

def get_password_hash(password: str) -> str:
    """Захэшировать пароль

    Args:
        password: пароль
    """
    return pwd_context.hash(password)


def verify_password(password: str, hashed: str) -> bool:
    """Сравнить пароли

    Args:
        password: пароль
        hashed: захэшированный пароль
    """
    return pwd_context.verify(password, hashed)
