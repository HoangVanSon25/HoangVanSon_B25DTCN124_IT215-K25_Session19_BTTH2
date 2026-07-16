from pydantic import BaseModel

class LicenseBase(BaseModel):
    license_number: str
    issue_by: str
    doctor_id: int

class LicenseCreate(LicenseBase):
    pass

class LicenseResponse(LicenseBase):
    id: int

    class Config:
        from_attributes = True
