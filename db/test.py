from db.orm import UserORM
from schemas.user import User
import asyncio

user = User(email="adidas@mail.ru", password="Qwerty1234", is_admin=False)
# # create user
# asyncio.run(
# UserORM.add_new_user(User(email="adidas@mail.ru", password="Qwerty1234", is_admin=False))
# )

# # auntificate
# user_id = asyncio.run(
#     UserORM.authenticate(email=user.email, password=user.password)
# )
# print(user_id)


# import asyncio
#
# async def main():
#
#     # authenticate
#     user_id = await UserORM.authenticate(
#         email=user.email,
#         password=user.password
#     )
#     print(user_id)
#
#     # refresh data
#     user.email = "new_email@mail.ru"
#
#     await UserORM.update_user_data(
#         user_id=user_id,
#         email=user.email
#     )
#
# asyncio.run(main())


#delete user
asyncio.run(UserORM.delete_user(4))