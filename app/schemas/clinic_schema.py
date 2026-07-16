from pydantic import BaseModel
from enum import Enum
from schemas.doctor_schemas import DoctorDetailResponse

class ClinicType(str, Enum):
    INTERNAL_MEDICINE = 'Nội khoa'
    SURGERY = 'Ngoại khoa'
    PEDIATRICS = "Nhi khoa"
    OTHER = "Khác"

class ClinicBase(BaseModel):
    clinic_name: str
    specialty: ClinicType

class ClinicCreate(ClinicBase):
    pass

class ClinicDetailResponse(ClinicBase):
    id: int
    doctors: list[DoctorDetailResponse] = []

    class Config:
        from_attributes = True