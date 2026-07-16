from services.doctor_service import create_doctor_services
from schemas.doctor_schemas import DoctorCreate
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from database import get_db
from typing import Annotated
from services.doctor_service import update_doctor_service
from schemas.doctor_schemas import DoctorUpdate, DoctorDetailResponse

db_dependency = Annotated[Session, Depends(get_db)]
router = APIRouter()

@router.patch("/doctors/{doctor_id}", status_code=status.HTTP_200_OK, response_model=DoctorDetailResponse)
def update_doctor(db: db_dependency, doctor_id: int, doctor_update: DoctorUpdate):
    data = update_doctor_service(db, doctor_id, doctor_update)
    return data

@router.post("/doctors", status_code=status.HTTP_201_CREATED)
def create_doctor(db: db_dependency, doctor: DoctorCreate):
    data = create_doctor_services(db, doctor)
    return {"message": "Tạo bác sĩ thành công", "data": data}
