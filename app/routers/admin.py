from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app import models, schemas

router = APIRouter(prefix="/api/admin", tags=["Admin"])

# Manage Doctors
@router.get("/doctors")
def get_all_doctors(db: Session = Depends(get_db)):
    return db.query(models.Doctor).all()

@router.delete("/doctors/{id}")
def delete_doctor(id: int, db: Session = Depends(get_db)):
    doctor = db.query(models.Doctor).filter(models.Doctor.id == id).first()
    db.delete(doctor)
    db.commit()
    return {"message": "Doctor deleted"}

# Manage Patients
@router.get("/patients")
def get_all_patients(db: Session = Depends(get_db)):
    return db.query(models.User).filter(models.User.role == "patient").all()

# Manage Appointments
@router.get("/appointments")
def get_all_appointments(db: Session = Depends(get_db)):
    return db.query(models.Appointment).all()

# Manage Services
@router.get("/services")
def get_all_services(db: Session = Depends(get_db)):
    return db.query(models.Service).all()

# Manage Reviews
@router.get("/reviews")
def get_all_reviews(db: Session = Depends(get_db)):
    return db.query(models.Review).all()
