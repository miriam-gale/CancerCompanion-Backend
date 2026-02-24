from typing import Optional
from uuid import UUID
from datetime import datetime

from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.dialects.postgresql import UUID as pgUUID
from sqlalchemy import String, Boolean

from src.models.base import UUIDModel, TimestampedModel

##NotificationModel
class Notification(UUIDModel, TimestampedModel):
    __tablename__ = "notifications"
    title: Mapped[str] = mapped_column(String, nullable = False)
    message: Mapped[str] = mapped_column(String, nullable = False)
    recipient_type : Mapped[str] = mapped_column(String, nullable = False)
    is_read: Mapped[bool] = mapped_column(default = False, nullable = False)
    scheduled_at: Mapped[Optional[datetime]] = mapped_column(nullable = True)