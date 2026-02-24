from typing import Optional
from uuid import UUID
from datetime import datetime

from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.dialects.postgresql import UUID as pgUUID
from sqlalchemy import String, Boolean
from enum import Enum, PyEnum
from src.models.base import UUIDModel, TimestampedModel

##TreatmentPlanModel

class TreatmentPlanStatus(PyEnum):
    PLANNED = "Planned"
    ACTIVE = "Active"
    PAUSED = "Paused"
    COMPLETED = "Completed"

class TreatmentPlan(UUIDModel, TimestampedModel):
    __tablename__ = "treatment_plans"
    
    diagnosis: Mapped[str] = mapped_column(String,  nullable = False)
    cancer_stage: Mapped[Optional[str]] = mapped_column(String, nullable = True)
    status: Mapped[TreatmentPlanStatus] = mapped_column(Enum(TreatmentPlanStatus, name = "treatment_plan_status"), nullable = False)
    notes: Mapped[str] = mapped_column(String, nullable  = True)
    started_at: Mapped[datetime] = mapped_column(nullable = True)