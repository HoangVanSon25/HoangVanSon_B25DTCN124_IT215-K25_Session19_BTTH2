from database import Base
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship


class Clinic(Base):
    __tablename__ = "clinics_table"
    id = Column(Integer, primary_key=True)
    clinic_name = Column(String(255), nullable=False)
    specialty = Column(String(100), nullable=False)

    doctors = relationship("Doctor", back_populates="clinic")