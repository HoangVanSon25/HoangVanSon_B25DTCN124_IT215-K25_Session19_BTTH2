from pydantic import BaseModel
from typing import Optional

class DoctorBase(BaseModel):
    doctor_code: str
    salary: float
    clinic_id: int

class DoctorCreate(DoctorBase):
    pass

class DoctorUpdate(BaseModel):
    doctor_code: Optional[str] = None
    salary: Optional[float] = None
    clinic_id: Optional[int] = None

class DoctorDetailResponse(DoctorBase):
    id: int

    class Config:
        from_attributes = True