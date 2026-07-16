from sqlalchemy import Column, Integer, Float, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base


class Doctor(Base):
    __tablename__ = "doctors_table"
    id = Column(Integer, primary_key=True)
    doctor_code = Column(String(100), nullable=False, unique=True)
    salary = Column(Float, nullable=False)
    clinic_id = Column(Integer, ForeignKey("clinics_table.id"))

    clinic = relationship("Clinic", back_populates="doctors")
    license = relationship("License", back_populates="doctor", uselist=False)
