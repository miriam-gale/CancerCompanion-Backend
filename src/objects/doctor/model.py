from typing import Optional
from uuid import UUID
from datetime import datetime

from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.dialects.postgresql import UUID as pgUUID
from sqlalchemy import String, Boolean

from src.models.base import UUIDModel, TimestampedModel


##DoctorModel

class Doctor(UUIDModel, TimestampedModel):
    __tablename__ = "doctors"
    full_name: Mapped[str] = mapped_column(String, nullable = False)
    email: Mapped[str] = mapped_column(String, unique = True, nullable = False)
    password: Mapped[str] = mapped_column(String, nullable = False)
    is_active: Mapped[bool] = mapped_column(default=True, nullable = False) 
    specialization: Mapped[Optional[str]] = mapped_column(String, nullable = True)