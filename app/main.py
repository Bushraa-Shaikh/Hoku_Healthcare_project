from fastapi import FastAPI
from app.routers import services
app = FastAPI()
app.include_router(services.router)
app.include_router(reviews.router)
@app.get("/")
def root():
    return {"message": "Hoku Health Care Backend Running"}
