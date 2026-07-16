from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base


class License(Base):
    __tablename__ = "licenses_table"
    id = Column(Integer, primary_key=True)
    license_number = Column(String(100), nullable=False, unique=True)
    issue_by = Column(String(100), nullable=False)
    doctor_id = Column(Integer, ForeignKey("doctors_table.id"), unique=True)

    doctor = relationship("Doctor", back_populates="license")
