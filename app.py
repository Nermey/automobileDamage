from fastapi import FastAPI
from routers.user_router import router as user_router
from routers.data_router import router as data_router

app = FastAPI()

app.include_router(user_router)
app.include_router(data_router)