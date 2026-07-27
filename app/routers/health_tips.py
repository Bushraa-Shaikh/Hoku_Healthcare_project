from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/api/healthtips", tags=["Health Tips"])

class TipRequest(BaseModel):
    query: str

class TipResponse(BaseModel):
    advice: str

@router.post("/", response_model=TipResponse)
def get_health_tip(request: TipRequest):
    user_query = request.query.lower()

    if "diet" in user_query:
        return {"advice": "Eat more fruits, vegetables, and whole grains. Avoid processed foods and sugary drinks."}
    elif "exercise" in user_query:
        return {"advice": "Aim for at least 30 minutes of moderate exercise daily, like walking or cycling."}
    elif "sleep" in user_query:
        return {"advice": "Maintain a regular sleep schedule and aim for 7-8 hours of rest each night."}
    elif "stress" in user_query:
        return {"advice": "Practice deep breathing, meditation, or yoga to reduce stress levels."}
    else:
        return {"advice": "Stay hydrated, eat balanced meals, and maintain a healthy lifestyle."}
