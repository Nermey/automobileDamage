"""Файл содержит класс для работы с сущностью user в БД"""
from db.database import session
from sqlalchemy import select
from db.model import User
from schemas.user import User as UserModel
from fastapi import HTTPException
from db.helpers import get_password_hash, verify_password

#TODO разобраться со статус кодами
class UserORM:
    @staticmethod
    async def add_new_user(user: UserModel) -> None:
        """Добавить нового пользователя

        Args:
            user: модель пользователя
        """
        async with session() as conn:
            new_user = User(
                email=user.email,
                password=get_password_hash(user.password),
                is_admin=user.is_admin,
            )

            try:
                conn.add(new_user)
                await conn.commit()
            except Exception as e:
                raise e
                #raise HTTPException(status_code=409, detail="User is already exist")  # TODO вернуть id нового пользователя так можно так что ищи

    @staticmethod
    async def authenticate(email, password):
        """Пройти аутентификацию

        Args:
            email: почта
            password: пароль
        """
        async with session() as conn:
            query = select(User).filter_by(email=email)
            res = await conn.execute(query)
            user = res.scalars().first()

            if user is None:
                raise HTTPException(status_code=404, detail="user not found")

            if not verify_password(password, user.password):
                raise HTTPException(status_code=401, detail="incorrect password")

            return user.id

    @staticmethod
    async def update_user_data(user_id, **data):
        async with session() as conn:
            user = await conn.get(User, user_id)
            if user:
                for param, new_value in data.items():
                    if hasattr(user, param):
                        setattr(user, param, new_value)
            await conn.commit()

    @staticmethod
    async def delete_user(user_id):
        async with session() as conn:
            user_to_delete = await conn.get(User, user_id)
            if not user_to_delete:
                raise HTTPException(status_code=404, detail="user not found")

            await conn.delete(user_to_delete)
            await conn.commit()
