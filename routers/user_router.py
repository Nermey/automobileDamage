"""В файле хранятся эндпоинты для сущности пользователь"""
from fastapi import APIRouter, Response, Depends
from schemas.user import User
from db.orm import UserORM
from routers.helpers import create_access_token, check_access_token


router = APIRouter(prefix="/users", tags=["users"])


@router.post("/register")
async def register_user(user: User, response: Response):
    user_id, is_admin = await UserORM.add_new_user(user=user)
    access_token = create_access_token(user_id=user_id, is_admin=is_admin)
    response.set_cookie('access_token', access_token)
    response.status_code = 201

    return response


@router.post("/login")
async def login_user(user: User, response: Response):
    user_id, is_admin = await UserORM.authenticate(email=user.email, password=user.password)
    access_token = create_access_token(user_id=user_id, is_admin=is_admin)
    response.set_cookie('access_token', access_token)
    response.status_code = 200

    return response


@router.delete("/delete")
async def delete_user(user_id=Depends(check_access_token)):
    await UserORM.delete_user(user_id=user_id)

    return Response(status_code=204)


@router.put("/me")
async def update_user(user: User, user_id=Depends(check_access_token)):
    await UserORM.update_user_data(user_id=user_id, **user.model_dump())

    return Response(status_code=204)