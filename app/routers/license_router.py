from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from database import get_db
from typing import Annotated
from services.license_service import delete_license_service, create_license_service
from schemas.license_schemas import LicenseCreate, LicenseResponse

db_dependency = Annotated[Session, Depends(get_db)]
router = APIRouter()

@router.delete("/licenses/{license_id}", status_code=status.HTTP_200_OK)
def delete_license(db: db_dependency, license_id: int):
    delete_license_service(db, license_id)
    return {"message": "Xóa chứng chỉ hành nghề thành công"}

@router.post("/licenses", status_code=status.HTTP_201_CREATED, response_model=LicenseResponse)
def create_license(db: db_dependency, license: LicenseCreate):
    data = create_license_service(db, license)
    return data