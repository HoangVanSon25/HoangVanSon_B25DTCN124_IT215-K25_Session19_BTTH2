from sqlalchemy.orm import Session
from models.license_model import License
from fastapi import HTTPException, status
from schemas.license_schemas import LicenseCreate

def delete_license_service(db: Session, license_id: int):
    license_obj = db.query(License).filter(License.id == license_id).first()
    if not license_obj:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Không tìm thấy chứng chỉ hành nghề")
    
    try:
        db.delete(license_obj)
        db.commit()
        return True
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"Lỗi hệ thống: {str(e)}")

def create_license_service(db: Session, license: LicenseCreate):
    try:
        new_license = License(**license.model_dump())
        db.add(new_license)
        db.commit()
        db.refresh(new_license)
        return new_license
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"Lỗi hệ thống: {str(e)}")
        