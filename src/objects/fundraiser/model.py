from typing import Optional
from uuid import UUID
from datetime import datetime

from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.dialects.postgresql import UUID as pgUUID
from sqlalchemy import String, Boolean

from src.models.base import UUIDModel, TimestampedModel

##fundraiserModel
class Fundraiser(UUIDModel, TimestampedModel):
    __tablename__ = "fundraisers"
    title:Mapped[str] = mapped_column(String, nullable = False)
    description: Mapped[str] = mapped_column(String, nullable = False)
    target_amount: Mapped[float] = mapped_column(nullable = False)
    amount_raised: Mapped[float] = mapped_column(default = 0.0, nullable = False)
    payment_link: Mapped[str] = mapped_column(String, nullable = False)
    is_active: Mapped[bool] = mapped_column(default = True, nullable = False)
