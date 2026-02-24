from typing import Optional
from uuid import UUID
from datetime import datetime

from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.dialects.postgresql import UUID as pgUUID
from sqlalchemy import String, Boolean
from enum import Enum, PyEnum
from src.models.base import UUIDModel, TimestampedModel

##TreatmentEventModel

class TreatmentEventType(PyEnum):
    CONSULTATION = "Consultation"
    CHEMOTHERAPY = "Chemotherapy"
    RADIATION_THERAPY = "Radiation Therapy"
    SURGERY = "Surgery"
    FOLLOW_UP = "Follow-up"
    
class TreatmentStatus(PyEnum):
        SCHEDULED = "Scheduled"
        COMPLETED = "Completed"
        CANCELED = "Canceled"

    
class TreatmentEvent(UUIDModel, TimestampedModel):
    __tablename__ = "treatment_events"
    event_type: Mapped[TreatmentEventType] = mapped_column(Enum(TreatmentEventType), nullable = False)
    location: Mapped[Optional[str]] = mapped_column(String, nullable = True)
    scheduled_at: Mapped[datetime] = mapped_column(nullable = False)
    status: Mapped[TreatmentStatus] = mapped_column(Enum(TreatmentStatus), nullable = False)
