from sqlalchemy.orm import Session
from models.clinic_model import Clinic
from schemas.clinic_schema import ClinicCreate
from fastapi import HTTPException, status
    

def create_clinic_services(db:Session, clinic: ClinicCreate):
    try:
        new_clinic = Clinic(**clinic.model_dump())
        db.add(new_clinic)
        db.commit()
        db.refresh(new_clinic)
        return new_clinic
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"Lỗi hệ thống: {str(e)}")

def get_clinic_by_id_services(db:Session, clinic_id:int):
    data = db.query(Clinic).filter(Clinic.id == clinic_id).first()
    if not data:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Không tìm thấy phòng khám")
    return data