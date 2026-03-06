"""файл содержит описание модели "Машина"""
from pydantic import BaseModel, Field
from datetime import datetime


class Car(BaseModel):
    damage_type: str = Field(description='Тип повреждения')
    confidence: float = Field(description='Порог уверенности модели')
    date: datetime = Field(description='Дата записи', default=datetime.now())