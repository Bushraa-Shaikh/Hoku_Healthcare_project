from pydantic import BaseModel
from typing import Optional

class ReviewBase(BaseModel):
    rating: int
    comment: Optional[str] = None

class ReviewCreate(ReviewBase):
    doctor_id: int

class Review(ReviewBase):
    id: int
    patient_id: int
    doctor_id: int
    sentiment: Optional[str] = None
    is_approved: bool
    class Config:
        orm_mode = True
