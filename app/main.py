from fastapi import FastAPI
from app.routers import services
from app.routers import reviews
from app.routers import admin
from app.routers import chatbot
from app.routers import doctor_recommender

app = FastAPI()
app.include_router(services.router)
app.include_router(reviews.router)
app.include_router(admin.router)
app.include_router(chatbot.router)
app.include_router(doctor_recommender.router)
@app.get("/")
def root():
    return {"message": "Hoku Health Care Backend Running"}
