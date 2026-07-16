from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from database import get_db
from typing import Annotated
from services.clinic_service import create_clinic_services, get_clinic_by_id_services
from schemas.clinic_schema import ClinicCreate, ClinicDetailResponse

db_dependency = Annotated[Session, Depends(get_db)]
router = APIRouter()


@router.post("/clinics", status_code=status.HTTP_201_CREATED)
def create_clinic(db:db_dependency, clinic:ClinicCreate):
    data = create_clinic_services(db, clinic)
    return {"message": "Tạo phòng khám thành công", "data": data}
    
@router.get("/clinics/{clinic_id}", status_code=status.HTTP_200_OK, response_model=ClinicDetailResponse)
def get_clinic_by_id(db:db_dependency, clinic_id: int):
    data = get_clinic_by_id_services(db, clinic_id)
    return data
