from datetime import datetime
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Index, ForeignKey, ARRAY, String
from db.database import Base


class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str]
    password: Mapped[str]
    is_admin: Mapped[bool]


class Cars(Base): # шаблон, все зависит от мл модели
    __tablename__ = "cars"
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    image_path: Mapped[str]
    damage_type: Mapped[list[str]] = mapped_column(ARRAY(String))
    date: Mapped[datetime]

    __table_args__ = (
        Index("user_idx", "user_id"),
    )