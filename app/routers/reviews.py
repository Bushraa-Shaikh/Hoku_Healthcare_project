from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app import models, schemas

router = APIRouter(prefix="/api/reviews", tags=["Reviews"])

@router.post("/", response_model=schemas.Review)
def create_review(review: schemas.ReviewCreate, db: Session = Depends(get_db)):
    new_review = models.Review(**review.dict(), patient_id=1)  # temporary patient_id
    db.add(new_review)
    db.commit()
    db.refresh(new_review)
    return new_review

@router.get("/", response_model=list[schemas.Review])
def get_reviews(db: Session = Depends(get_db)):
    return db.query(models.Review).all()

@router.put("/{id}/approve", response_model=schemas.Review)
def approve_review(id: int, db: Session = Depends(get_db)):
    review = db.query(models.Review).filter(models.Review.id == id).first()
    review.is_approved = True
    db.commit()
    db.refresh(review)
    return review
