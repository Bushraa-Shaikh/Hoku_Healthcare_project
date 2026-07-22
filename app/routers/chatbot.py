from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/api/chatbot", tags=["Chatbot"])

class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    reply: str

@router.post("/", response_model=ChatResponse)
def chatbot_reply(request: ChatRequest):
    # Simple rule-based chatbot for now
    user_message = request.message.lower()

    if "hello" in user_message:
        return {"reply": "Hello! How can I help you with your health today?"}
    elif "doctor" in user_message:
        return {"reply": "We have many doctors available. Would you like me to recommend one?"}
    elif "appointment" in user_message:
        return {"reply": "You can book an appointment through our services API."}
    else:
        return {"reply": "I'm still learning! Please ask about doctors, services, or appointments."}
