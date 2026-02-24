from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from src.objects.doctor.model import Doctor
from src.shared.services.db_service import DatabaseService

class DoctorOperations:
    """Doctor-specific database operations."""

    def __init__(self, session: AsyncSession):
        self.db = DatabaseService(session=session)
    
    async def create_doctor(
            self,
            full_name: str,
            email:str,
            password: str,
            is_active: bool = True,
            specialization: Optional[str] = None,
    ) -> Doctor:
        doctor = Doctor(
            full_name=full_name,
            email=email,
            password=password,
            is_active=is_active,
            specialization=specialization,
        )
        return await self.db.create(doctor)
    
    async def get_doctor_by_email(self, email:str):
        return await self.db.get_by_field(Doctor, "email", email
    )

