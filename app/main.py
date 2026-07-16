from fastapi import FastAPI, Depends
from database import Base, engine
import models
from routers.clinic_router import router as clinic_router
from routers.doctor_router import router as doctor_router
from routers.license_router import router as license_router

Base.metadata.create_all(bind=engine)
app = FastAPI()

app.include_router(clinic_router)
app.include_router(doctor_router)
app.include_router(license_router)
