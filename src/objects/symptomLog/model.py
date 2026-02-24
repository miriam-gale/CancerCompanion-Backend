from typing import Optional
from uuid import UUID
from datetime import datetime

from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.dialects.postgresql import UUID as pgUUID
from sqlalchemy import String, Boolean

from src.models.base import UUIDModel, TimestampedModel


##SymptomLogModel
class SymptomLog(UUIDModel, TimestampedModel):
    __tablename__ = "symptom_logs"
    symptom_name: Mapped[str] = mapped_column(String, nullable = False)
    symptom_description: Mapped[Optional[str]] = mapped_column(String, nullable = False)
    severity: Mapped[int] = mapped_column(nullable = False)
    triage_level: Mapped[str] = mapped_column(String, nullable = False)