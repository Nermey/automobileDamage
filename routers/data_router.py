"""В файле находятся эндпоинты для работы с данными"""
import shutil

from fastapi import (
    APIRouter,
    UploadFile,
    File,
    Response,
)
from fastapi.responses import StreamingResponse
from schemas.car import Car
from routers.helpers import open_file


router = APIRouter(prefix="/cars", tags=["cars"])


@router.get("/", response_model=Car)
async def get_cars():
    return Response(
        status_code=200,
        content=Car(damage_type='царапина', confidence=0.87).model_dump_json(),
    )


@router.post("/analise")
async def analise_car(photo: UploadFile = File(...)):
    file_path = 'images/' + photo.filename

    with open(file_path, 'wb') as buffer:
        shutil.copyfileobj(photo.file, buffer)

    return StreamingResponse(
        open_file(file_path),
        media_type=photo.content_type,
    )