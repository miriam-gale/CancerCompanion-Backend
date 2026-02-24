from typing import Optional
from uuid import UUID
from datetime import datetime

from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.dialects.postgresql import UUID as pgUUID
from sqlalchemy import String, Boolean

from src.models.base import UUIDModel, TimestampedModel

##careGiverModel
class CareGiver(UUIDModel, TimestampedModel):
    __tablename__ = "caregivers"
    full_name: Mapped[str] = mapped_column(String, nullable = False)
    phone_number: Mapped[str] = mapped_column(String, nullable = False)
    email: Mapped[Optional[str]] = mapped_column(String, nullable = True)
    relationship_to_patient: Mapped[str] = mapped_column(String, nullable = False)
    is_available: Mapped[bool] = mapped_column(default = True, nullable = False)