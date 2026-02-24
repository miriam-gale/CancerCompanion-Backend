from typing import Optional
from uuid import UUID
from datetime import datetime

from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.dialects.postgresql import UUID as pgUUID
from sqlalchemy import String, Boolean

from src.models.base import UUIDModel, TimestampedModel

##PatientModel
class Patient (UUIDModel, TimestampedModel):
    __tablename__ =  "patients"
    full_name: Mapped[str] = mapped_column(String, nullable = False)
    email: Mapped[str] = mapped_column(String, unique = True, nullable = False)
    password: Mapped[str] = mapped_column(String, nullable = False)
    phone_number: Mapped[Optional[str]] = mapped_column(String, nullable = True)
