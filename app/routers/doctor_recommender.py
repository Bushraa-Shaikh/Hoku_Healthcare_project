from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List
from app.database import get_db
from app import models

router = APIRouter(prefix="/api/recommender", tags=["Doctor Recommender"])

class RecommendRequest(BaseModel):
    specialization: str

class DoctorResponse(BaseModel):
    id: int
    name: str
    specialization: str
    experience: int
    rating: float

    class Config:
        orm_mode = True

@router.post("/", response_model=List[DoctorResponse])
def recommend_doctors(request: RecommendRequest, db: Session = Depends(get_db)):
    doctors = db.query(models.Doctor).filter(
        models.Doctor.specialization.ilike(f"%{request.specialization}%")
    ).all()
    return doctors
