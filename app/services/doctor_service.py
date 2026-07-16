from sqlalchemy.orm import Session
from models.doctor_model import Doctor
from schemas.doctor_schemas import DoctorUpdate, DoctorCreate
from fastapi import HTTPException, status

def update_doctor_service(db: Session, doctor_id: int, doctor_update: DoctorUpdate):
    doctor = db.query(Doctor).filter(Doctor.id == doctor_id).first()
    if not doctor:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Không tìm thấy bác sĩ")
    
    try:
        update_data = doctor_update.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(doctor, key, value)
        
        db.commit()
        db.refresh(doctor)
        return doctor
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"Lỗi hệ thống: {str(e)}")

def create_doctor_services(db: Session, doctor: DoctorCreate):
    new_doctor = Doctor(**doctor.model_dump())
    db.add(new_doctor)
    db.commit()
    db.refresh(new_doctor)
    return new_doctor